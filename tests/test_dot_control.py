import importlib.util
import json
from datetime import date
from pathlib import Path
import subprocess
from unittest.mock import patch


spec = importlib.util.spec_from_file_location(
    "dot_control", Path(__file__).resolve().parents[1] / ".agents/skills/harness-dot/scripts/control.py"
)
control = importlib.util.module_from_spec(spec)
spec.loader.exec_module(control)


def test_private_question_is_stdin_and_transport_does_not_retry():
    calls = []
    question = "private question $(touch /tmp/should-never-exist); `whoami`"

    def runner(argv, **kwargs):
        calls.append((argv, kwargs))
        return subprocess.CompletedProcess(argv, 0, '{"ok":true}', "")

    with patch.object(control.socket, "gethostname", return_value="development-mac"):
        assert control.execute({"action": "saju", "question": question, "timeout": 240}, control.HOSTS[0], runner=runner)["ok"]
    assert len(calls) == 1
    argv, kwargs = calls[0]
    assert question not in " ".join(argv)
    assert json.loads(kwargs["input"])["question"] == question
    assert "BatchMode=yes" in argv


def test_transport_timeout_is_ambiguous_and_never_retried():
    calls = []

    def runner(argv, **kwargs):
        calls.append(argv)
        raise subprocess.TimeoutExpired(argv, kwargs["timeout"])

    result = control.execute({"action": "inventory"}, control.HOSTS[0], runner=runner)
    assert result == {"ok": False, "error": "transport_timeout", "retry_safe": False}
    assert len(calls) == 1


def test_nonzero_transport_cannot_claim_success():
    def runner(argv, **kwargs):
        return subprocess.CompletedProcess(argv, 255, '{"ok":true}', "secret stderr")

    result = control.execute({"action": "inventory"}, control.HOSTS[0], runner=runner)
    assert result["ok"] is False
    assert "secret" not in json.dumps(result)


def test_wrong_host_worker_fails_before_any_operation():
    result = subprocess.run(
        [control.sys.executable, "-c", control.WORKER],
        input=json.dumps({"action": "snapshot"}), text=True, capture_output=True, timeout=10,
    )
    assert result.returncode == 2
    assert json.loads(result.stdout) == {"ok": False, "error": "wrong_host"}


def test_unverified_or_stale_daily_evidence_is_rejected():
    assert control.validate_saju({"ok": True, "delivery_text": "unsupported"}, date(2026, 12, 26))["ok"] is False
    evidence = {"sources_used": ["source-1"], "allowed_source_ids": ["source-1"],
                "source_catalog": [{"id":"source-1","title":"Identifiable source"}],
                "citation_data": {"citations":{"1":"source-1"},
                                  "references":[{"citation_number":1,"source_id":"source-1","cited_text":"actual excerpt"}]}}
    base = {"ok": True, "delivery_text": "grounded [1]", "delivery_contract_passed": True, "evidence":evidence,
            "daily_history": {"target_date": "2026-12-25"}}
    assert control.validate_saju(base, date(2026, 12, 26)) == {"ok": False, "error": "daily_target_unverified"}
    base["daily_history"]["target_date"] = "2026-12-26"
    assert control.validate_saju(base, date(2026, 12, 26)) == base


def test_daily_request_preserves_exact_birth_target_and_priority_context():
    question = control.daily_question(date(2026, 12, 27))
    assert "1974년 2월 2일 18:37 KST" in question
    assert "서울 출생" in question
    assert "2026년 12월 27일" in question
    assert "대상일 기준 시각 06:05 KST" in question
    assert "운세" in question
    assert "인연의 흐름" in question
    assert "10년 대운" in question


def test_explicit_target_is_not_replaced_by_relative_today():
    from core.saju_calendar import normalize_relative_saju_dates

    question = control.daily_question(date(2026, 12, 27))
    assert normalize_relative_saju_dates(question, today=date(2026, 12, 26)) == question


def test_malformed_history_and_answer_fail_closed():
    payload = {"ok": True, "delivery_contract_passed": True, "delivery_text": "grounded", "daily_history": None}
    assert control.validate_saju(payload, date(2026, 12, 26))["ok"] is False
    payload["delivery_text"] = {"untrusted": "object"}
    assert control.validate_saju(payload, None)["ok"] is False


def test_unknown_citations_and_unselected_sources_cannot_pass():
    evidence = {"sources_used":["a"], "allowed_source_ids":["a"],
                "source_catalog":[{"id":"a","title":"Actual source"}],
                "citation_data":{"citations":{"1":"a","2":"a"},"references":[
                    {"citation_number":1,"source_id":"a","cited_text":"excerpt"},
                    {"citation_number":2,"source_id":"a","cited_text":"another excerpt"}]}}
    assert control.audit_citations("supported [1-2]",evidence)["ok"] is True
    assert control.audit_citations("unsupported [1, 112]",evidence)["unresolved"] == ["112"]
    assert control.audit_citations("no evidence",evidence)["ok"] is False
    evidence["sources_used"] = ["unselected"]
    assert control.audit_citations("unsupported [1]",evidence)["reason"] == "source_selection_unverified"

#!/usr/bin/env python3
"""Bounded DOT access to the existing Mac mini bridge; no sends or actuation."""
from __future__ import annotations

import argparse
from datetime import date, datetime
import json
from pathlib import Path
import re
import shlex
import socket
import subprocess
import sys
from zoneinfo import ZoneInfo

ROOT = "/Users/juntaepark/projects/harness-platform"
HOSTS = ("juntaepark@192.168.0.203", "macmini")

# Fixed operations only. Sensitive questions travel over stdin, never argv.
WORKER = r'''
import hashlib, json, os, socket, subprocess, sys, uuid
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path("/Users/juntaepark/projects/harness-platform")
os.environ["PATH"] = "/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin:"+os.environ.get("PATH", "")

def invoke(argv, timeout=40, stdin=None):
    try:
        p = subprocess.run(argv, input=stdin, text=True, capture_output=True,
                           timeout=timeout, cwd=ROOT)
    except subprocess.TimeoutExpired:
        return {"ok": False, "error": "child_timeout"}
    try:
        data = json.loads(p.stdout)
    except (ValueError, TypeError):
        return {"ok": False, "error": "child_invalid_json", "exit_code": p.returncode}
    if not isinstance(data, dict):
        return {"ok": False, "error": "child_invalid_shape"}
    if p.returncode and data.get("ok") is not False:
        return {"ok": False, "error": "child_failed", "exit_code": p.returncode}
    return data

def main(req):
    host = socket.gethostname().lower()
    if not ("macmini" in host or "mac-mini" in host) or Path.home() != Path("/Users/juntaepark"):
        return {"ok": False, "error": "wrong_host"}
    if not ROOT.is_dir():
        return {"ok": False, "error": "workspace_missing"}
    action = req.get("action")
    if action in ("inventory", "snapshot"):
        cron = invoke(["/opt/homebrew/bin/openclaw", "cron", "list", "--all", "--json"])
        if "jobs" not in cron or cron.get("hasMore") is not False:
            return {"ok": False, "error": "cron_inventory_incomplete"}
        if action == "snapshot":
            directory = Path.home()/".local/state/harness-dot/backups"
            directory.mkdir(parents=True, exist_ok=True, mode=0o700)
            os.chmod(directory, 0o700)
            path = directory/(datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")+"-"+uuid.uuid4().hex+".json")
            content = json.dumps(cron, ensure_ascii=False, indent=2).encode()
            fd = os.open(path, os.O_WRONLY|os.O_CREAT|os.O_EXCL, 0o600)
            with os.fdopen(fd, "wb") as stream:
                stream.write(content)
            return {"ok": True, "backup_path": str(path), "sha256": hashlib.sha256(content).hexdigest(),
                    "jobs": len(cron["jobs"]), "mutated_services": False}
        health = invoke(["/opt/homebrew/bin/openclaw", "health", "--json"])
        disk = os.statvfs(ROOT)
        jobs = [{"id": j.get("id"), "name": j.get("name"), "enabled": j.get("enabled"),
                 "schedule": j.get("schedule"), "state": j.get("state"),
                 "delivery": j.get("delivery")} for j in cron["jobs"]]
        return {"ok": True, "observed_at": datetime.now(timezone.utc).isoformat(), "host": host,
                "free_bytes": disk.f_bavail*disk.f_frsize, "jobs": jobs,
                "health": {"ok": health.get("ok"), "coreReady": health.get("coreReady"),
                           "error": health.get("error"), "plugins": health.get("plugins"),
                           "discord": {k: health.get("channels", {}).get("discord", {}).get(k)
                                       for k in ("running", "connected", "lastError")}}}
    bridge = [str(ROOT/".venv/bin/python"), str(ROOT/"scripts/openclaw_codex_bridge.py")]
    if action == "saju-status":
        return invoke(bridge+["saju-notebook-status"], timeout=85)
    if action == "saju":
        question = req.get("question")
        timeout = req.get("timeout")
        if not isinstance(question, str) or not question.strip() or len(question) > 4000:
            return {"ok": False, "error": "invalid_question"}
        if not isinstance(timeout, int) or not 30 <= timeout <= 300:
            return {"ok": False, "error": "invalid_timeout"}
        # The legacy expert cache normalizes away additional personal context.
        # Scope its existing versioned key to this exact DOT request so a change
        # in birthplace, priorities or relationship question cannot reuse it.
        entry = """
import hashlib, json, os, subprocess, sys
from pathlib import Path
from scripts import openclaw_codex_bridge as bridge
request = json.load(sys.stdin)
question = request["question"]
# These are identifiable lecture/academic texts, not a certification of their
# predictive validity or bibliographic completeness. No cafe/wiki/news fallback.
source_ids = ["22bb9419-0501-47fd-8d58-d8473e1bdc52", "5643b9ae-8b51-4ce7-96c8-029e8f591897",
              "6c95e4e3-c6d2-427a-88f4-16bc3c6891de", "e30cebeb-094e-4a07-86ed-f9c2cfbe3b6e"]
bridge.NOTEBOOKLM_CACHE_VERSION = "dot-curated-v2:"+hashlib.sha256(json.dumps([question, source_ids], ensure_ascii=False).encode()).hexdigest()
def limited_query(notebook_id, grounded_question, *, timeout_s):
    detected = bridge._detect_nlm()
    if not detected.get("path"):
        raise RuntimeError("source runtime unavailable")
    interpreter = Path(detected["path"]).resolve().parent/"python"
    helper = 'import json,sys; from notebooklm_tools.cli.utils import get_client; from notebooklm_tools.services import chat; r=json.load(sys.stdin); c=get_client(None); result=chat.query(c,r["notebook_id"],r["question"],source_ids=r["source_ids"],timeout=r["timeout"]); result.pop("question",None); print(json.dumps(result,ensure_ascii=False))'
    env = {k:v for k,v in os.environ.items() if k in {"PATH","HOME","LANG","LC_ALL","TMPDIR","NO_COLOR"} or k.startswith(("NLM_","NOTEBOOKLM_"))}
    p = subprocess.run([str(interpreter), "-c", helper],
                       input=json.dumps({"notebook_id":notebook_id,"question":grounded_question,
                                         "source_ids":source_ids,"timeout":timeout_s},ensure_ascii=False),
                       text=True, capture_output=True, timeout=timeout_s+10, env=env)
    if p.returncode:
        raise RuntimeError("curated source query failed")
    data = json.loads(p.stdout)
    used = data.get("sources_used")
    if not isinstance(used,list) or not used or set(used)-set(source_ids):
        raise RuntimeError("curated source selection unverified")
    return {"binary":detected["path"],"payload":data}
# Keep the existing calendar enrichment, answer contract, audit, cache and history;
# replace only the transport to pass supported explicit source_ids.
bridge._run_nlm_private_query = limited_query
payload = bridge.query_saju_notebook(question, timeout_s=request["timeout"])
payload["dot_allowed_source_ids"] = source_ids
print(json.dumps(payload,ensure_ascii=False))
raise SystemExit(0 if payload.get("ok") is True else 2)
"""
        raw = invoke([bridge[0], "-c", entry], timeout=timeout+45,
                     stdin=json.dumps({"question": question, "timeout": timeout}, ensure_ascii=False))
        if raw.get("ok") is not True:
            return raw
        answer = raw.get("result") or {}
        catalog = invoke(bridge+["saju-notebook-sources"], timeout=85)
        used = answer.get("sources_used") or []
        return {"ok": True, "delivery_text": answer.get("answer"),
                "delivery_contract_passed": raw.get("query_plan", {}).get("delivery_contract_passed"),
                "daily_history": raw.get("daily_history"), "query_id": raw.get("query_id"),
                "latency_ms": raw.get("latency_ms"), "cache_hit": raw.get("cache", {}).get("hit"),
                "evidence": {"notebook": raw.get("notebook"),
                             "sources_used": answer.get("sources_used"),
                             "source_catalog": [item for item in catalog.get("matches", []) if item.get("id") in used],
                             "allowed_source_ids": raw.get("dot_allowed_source_ids"),
                             "citation_data": {k: v for k, v in answer.items()
                                               if k not in ("answer", "question", "sources_used")},
                             "trust": raw.get("trust"), "instruction_policy": raw.get("instruction_policy")},
                "report_release": {"approved": False,
                                   "reason": "requires_calendar_and_source_claim_review"}}
    return {"ok": False, "error": "unsupported_action"}

try:
    result = main(json.load(sys.stdin))
except Exception as exc:
    result = {"ok": False, "error": type(exc).__name__}
print(json.dumps(result, ensure_ascii=False))
sys.exit(0 if result.get("ok") is True else 2)
'''


def daily_question(target: date) -> str:
    return (
        f"서울 출생, 1974년 2월 2일 18:37 KST 출생 남자의 {target.year}년 {target.month}월 "
        f"{target.day}일 일일 사주 운세를 분석해 주세요. 대상일 기준 시각 06:05 KST. "
        "10년 대운, 세운, 월운을 먼저 고려하되 장기 배경은 합쳐 2문장 이내로 쓰세요. "
        "대상일만 달라진 점을 구체적인 간지 작용과 출처로 설명하세요. "
        "관심 영역은 사업·일의 방향, 돈·지출, 가족·관계, 체력·생활 리듬, 인연의 흐름입니다. "
        "인연은 새로운 만남과 기존 관계의 연결을 포함하며 혼인·연애 상태를 가정하지 마세요. "
        "시절 인연을 별도로 자세히 분석하세요. 명리 자료가 뒷받침하는 범위에서 관계의 때와 "
        "다가갈 관계·지켜볼 관계·거리 조절할 관계, 사업 파트너·가족·친구·새로운 만남의 "
        "맥락을 설명하되 실제 상대나 만남의 발생·속마음을 단정하지 마세요. "
        "해석에 대응하는 관찰 신호와 대화·행동 예시를 제안하고, 원문 근거가 없으면 밝혀 주세요. "
        "출생지는 서울로 확인됐습니다. 입력 출생 시각은 KST 원시각 그대로 유지하며, "
        "현재 보강 계산이 경도 보정을 적용하지 않는 한 임의의 30분 보정이나 가짜 절입 시각을 만들지 마세요. "
        "신뢰성이 최우선입니다. 핵심 결론마다 실제 선택된 자료의 문서명과 인용을 붙이고 "
        "계산 사실·전통 해석·일반적 행동 제안을 구분하세요. 자료에 없는 저자·쪽수는 만들지 마세요. "
        "절반 시각 이동을 채택하는 교안과 현재 KST 계산이 충돌하면 그 차이를 밝히고 "
        "검증되지 않은 정확한 길흉 시간대를 확정하지 마세요. "
        "각 영역에서 명리학적 해석과 현실적 행동 제안을 구분하고 실제 일정이나 사건을 만들지 마세요. "
        "전날의 성공한 실제 도구 결과와 같은 요소를 비교할 때만 전날 대비를 설명하고, "
        "비교 자료가 없으면 정확히 '전날 대비: 비교 자료 부족'이라고 하세요. "
        "오전·오후·저녁 모두의 근거가 있을 때만 '해당일 시간 흐름:' 한 문장으로 설명하고, "
        "없으면 '해당일 시간 흐름: 비교 자료 부족'이라고 하세요. "
        "기존 도구 계약 때문에 시간대 항목이 필요하더라도, 적용한 계산 관례와 미검증 한계를 "
        "명시하고 이를 확정된 예측이라고 쓰지 마세요. 마지막에 행동 요령 한 문장. "
        "보고서를 작성할 DOT이 검토할 수 있도록 출처와 추정, 대운 확정 한계를 구분하세요. "
        "특정 사고·질환·수익·만남의 발생을 예언하지 마세요. 출생 시각은 18:37 KST로 유지하세요."
    )


def execute(request: dict, host: str, *, runner=subprocess.run) -> dict:
    command = [sys.executable, "-c", WORKER]
    if not ("macmini" in socket.gethostname().lower() or "mac-mini" in socket.gethostname().lower()):
        command = ["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=10",
                   "-o", "ServerAliveInterval=15", "-o", "ServerAliveCountMax=2", host,
                   "/usr/bin/python3 -c "+shlex.quote(WORKER)]
    try:
        result = runner(command, input=json.dumps(request, ensure_ascii=False), text=True,
                        capture_output=True, timeout=int(request.get("timeout", 80))+70)
    except subprocess.TimeoutExpired:
        return {"ok": False, "error": "transport_timeout", "retry_safe": False}
    except OSError as exc:
        return {"ok": False, "error": type(exc).__name__}
    try:
        payload = json.loads(result.stdout)
    except (ValueError, TypeError):
        return {"ok": False, "error": "transport_or_invalid_json", "exit_code": result.returncode}
    if not isinstance(payload, dict) or (result.returncode and payload.get("ok") is not False):
        return {"ok": False, "error": "transport_failed", "exit_code": result.returncode}
    return payload


def validate_saju(payload: dict, target: date | None) -> dict:
    if payload.get("ok") is not True:
        return payload
    text = payload.get("delivery_text")
    if payload.get("delivery_contract_passed") is not True or not isinstance(text, str) or not text.strip():
        return {"ok": False, "error": "delivery_contract_unverified"}
    history = payload.get("daily_history")
    if target and (not isinstance(history, dict) or history.get("target_date") != target.isoformat()):
        return {"ok": False, "error": "daily_target_unverified"}
    audit = audit_citations(text, payload.get("evidence"))
    if audit["ok"] is not True:
        return {"ok": False, "error": "citation_evidence_unverified", "citation_audit": audit,
                "query_id": payload.get("query_id")}
    payload["citation_audit"] = audit
    return payload


def audit_citations(text: str, evidence: object) -> dict:
    if not isinstance(evidence, dict):
        return {"ok": False, "reason": "evidence_missing"}
    data = evidence.get("citation_data")
    if not isinstance(data, dict) or not isinstance(data.get("citations"), dict) or not isinstance(data.get("references"), list):
        return {"ok": False, "reason": "citation_map_missing"}
    used = evidence.get("sources_used")
    allowed = evidence.get("allowed_source_ids")
    if not isinstance(used, list) or not used or not isinstance(allowed, list) or set(used)-set(allowed):
        return {"ok": False, "reason": "source_selection_unverified"}
    catalog = {x.get("id"): x.get("title") for x in evidence.get("source_catalog", []) if isinstance(x, dict)}
    numbers = set()
    for group in re.findall(r"\[([0-9,\-\s]+)\]", text):
        for part in group.split(","):
            if "-" in part:
                pair = part.strip().split("-")
                if len(pair)!=2 or not all(x.strip().isdigit() for x in pair):
                    return {"ok": False, "reason": "invalid_citation_range"}
                first,last = map(int,pair)
                if first>last or last-first>1000:
                    return {"ok": False, "reason": "invalid_citation_range"}
                numbers.update(str(x) for x in range(first,last+1))
            elif part.strip().isdigit():
                numbers.add(str(int(part)))
    if not numbers:
        return {"ok": False, "reason": "no_inline_citations"}
    refs = {(str(r.get("citation_number")),r.get("source_id")) for r in data["references"]
            if isinstance(r,dict) and isinstance(r.get("cited_text"),str) and r["cited_text"].strip()}
    unresolved = [n for n in numbers if data["citations"].get(n) not in used
                  or not catalog.get(data["citations"].get(n)) or (n,data["citations"].get(n)) not in refs]
    return {"ok": not unresolved, "scope": "citation_identity_and_excerpt_presence_only",
            "unresolved": sorted(unresolved,key=int), "semantic_claim_review": "not_verified"}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("inventory", "snapshot", "saju-status", "saju"))
    parser.add_argument("--host", choices=HOSTS, default=HOSTS[0])
    parser.add_argument("--date", type=date.fromisoformat)
    parser.add_argument("--timeout", type=int, choices=range(30, 301), default=240, metavar="30..300")
    parser.add_argument("--question-stdin", action="store_true")
    args = parser.parse_args()
    request = {"action": args.action}
    target = None
    if args.action == "saju":
        if args.question_stdin and args.date:
            parser.error("--date and --question-stdin cannot be combined")
        if not args.question_stdin:
            target = args.date or datetime.now(ZoneInfo("Asia/Seoul")).date()
        request["question"] = sys.stdin.read(4001) if args.question_stdin else daily_question(target)
        request["timeout"] = args.timeout
    payload = execute(request, args.host)
    if args.action == "saju":
        payload = validate_saju(payload, target)
    print(json.dumps(payload, ensure_ascii=False, indent=2))
    return 0 if payload.get("ok") is True else 2


if __name__ == "__main__":
    raise SystemExit(main())

---
name: harness-dot
description: Operate the Harness Mac mini from DOT during the OpenClaw migration, inspect live automation health, and run the existing grounded daily Saju bridge without sending external messages.
---

# Harness DOT

Read `AGENTS.md`, `CLAUDE.md`, and `docs/governance/LLM_GROUND_RULES.md` before operating the project. This skill does not grant deployment, payment, trading, pump actuation, external-message, or arbitrary shell authority.

Run `python3 .agents/skills/harness-dot/scripts/control.py <action>` from the project. On the Mac mini it runs locally; on the development Mac it uses SSH to `juntaepark@192.168.0.203`. `--host macmini` selects the configured Tailscale alias instead. An inherited laptop environment still depends on the laptop being awake; it is not a verified always-on Mac mini DOT environment.

- `inventory`: inspect live OpenClaw health, disk, and all enabled/disabled cron jobs. A successful inventory read does not mean all jobs are healthy. Inspect `health` and each job's `state` separately.
- `snapshot`: save a private, unique cron rollback snapshot on the Mac mini. This does not change jobs or services.
- `saju-status`: verify notebook `d3fe3696-ff81-4810-94a8-9584c329c440`, title `사주명리학자료`, and its sources.
- `saju --date YYYY-MM-DD`: run the existing bridge for the exact male birth baseline `1974-02-02 18:37 KST`, target date in Asia/Seoul, and target time `06:05 KST`. Omitting the date resolves today's date in Asia/Seoul. Use `--question-stdin` for another authorized Saju question; never put private questions on argv.

Saju continues to use the existing deterministic calendar, notebook identity/source checks, answer contract, private cache, daily history, and audit log. Do not replace it with ungrounded model memory or query the native NotebookLM tool as an unnoticed fallback. Only use `delivery_text` when `ok` and `delivery_contract_passed` are both true. Preserve source uncertainty and history comparisons when formatting to the user's requested length. An unsuccessful run is blocked, not a fortune report. No unbounded retry loop; a transport timeout may leave a remote process running, so verify state before another attempt.

The DOT adapter scopes the existing bridge's cache version to the full question and explicit selected source IDs. It passes those IDs through the supported NotebookLM query API, preserving the existing calendar, answer contract, history and audit. It retains source titles, citation mapping and excerpts, and checks their identity/structure. These checks do not certify that a traditional interpretation is valid or that an excerpt supports a particular inference. `report_release.approved=false` means the answer is research evidence only, not a cleared report.

Accuracy takes priority over readability and length. Read the accuracy section in the daily report contract before interpreting. The optional `scripts/verify_calendar.py` audits independent calendar calculations; it does not test fortune prediction. Install its pinned optional requirements in an isolated environment, provide a recorded JPL DE440s ephemeris file, and keep the actual target-date audit artifact. Never infer an always-on installation from a local audit.

For the user's daily life-oriented Saju report, read [references/daily-saju.md](references/daily-saju.md). The user requested DOT delivery and practical interpretation across five life priorities, not a copy of the old expert report.

During shadow verification, return results only in the DOT task/chat. Do not post to Discord, Slack, Notion, change cron jobs, or stop OpenClaw. Test output is not proof of notification delivery. Gmail's existing disabled schedule remains disabled until separately reactivated by the user.

Before cutover, require a successful source query, the intended connected execution host, a real scheduled DOT run, its result/delivery evidence, and a private rollback snapshot. Disable only the verified corresponding old schedule, then read back both sides. Keep OpenClaw Discord ingress and its recovery path until replacement ingress/delivery and dependent callers have been verified. OpenClaw memory internals are not a business schedule to clone; import only reviewed relevant context into DOT.

Preserve existing owner checks, approval types, trading locks, pump interlocks, source validation, and audit records. Keep deterministic launchd monitoring independent of the reasoning agent.

Codex CLI 사용 시 caveman full 응답 규칙을 적용하되, 코드 변경 요약은 정확하게 유지한다.

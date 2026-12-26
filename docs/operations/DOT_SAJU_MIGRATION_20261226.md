# DOT daily Saju migration — 2026-12-26

Status: **in progress; cutover not approved as complete**. CEO request: start OpenClaw → DOT migration, then prioritize a better daily personal Saju service. Delivery: DOT. Existing time: 06:05 Asia/Seoul.

## User outcome

The old reading was repetitive, superficial, difficult to use, and unreliable. The replacement must address business/work, money/spending, family/relationships, stamina/life rhythm, and connections, with a detailed 시절 인연 section. Baseline confirmed in this conversation: male, Seoul, 1974-02-02 18:37 KST. Keep the input time exact and disclose the calendar's uncorrected KST method instead of silently subtracting 30 minutes.

Use [.agents/skills/harness-dot/SKILL.md](../../.agents/skills/harness-dot/SKILL.md) and its [daily report contract](../../.agents/skills/harness-dot/references/daily-saju.md). The source-analysis layer remains the verified notebook/calendar bridge; DOT owns the useful, readable interpretation. Do not invent actual events or treat Saju as a medical, investment, or hidden-motive diagnosis.

## Live baseline

- SSH works at `juntaepark@192.168.0.203`; configured Tailscale alias timed out.
- OpenClaw version: 2026.12.1. Health and Discord connection passed at inspection.
- Cron inventory, including disabled jobs: 4 jobs. Heartbeat and memory promotion enabled; daily Saju enabled with five consecutive failures; hourly Gmail disabled after repeated failures.
- Today's old Saju run started 06:05 and timed out at 06:35; result delivery unknown. This is not evidence that the reading was delivered.
- Existing Mac mini worktree is substantially dirty and older than the development checkout. Preserve it; selective deployment only.
- Notebook `d3fe3696-ff81-4810-94a8-9584c329c440`, title `사주명리학자료`, 35 sources verified on the Mac mini. This session's native NotebookLM connector instead returned expired authentication; do not silently use it as a replacement source.

## Changes prepared

- A standard-library DOT controller offers only inventory, private rollback snapshot, source status, and bounded Saju query. No external sends, financial actions, pumps, cron mutation, or gateway restart are exposed.
- Full private cron snapshot saved on the Mac mini under `~/.local/state/harness-dot/backups/`, mode 0600 in a mode-0700 directory. Filename/hash are recorded in completion evidence; no credentials were copied into this repository.
- Daily source identity/contract must match the actual Asia/Seoul target date. Failed or ambiguous transport is not retried automatically.
- The legacy expert cache ignores some added personal context. The DOT adapter namespaces its existing versioned cache key with the complete question hash. Source checks, retention, audit, and daily history remain intact.
- Daily DOT schedule created for 06:05 Asia/Seoul; next recorded run is 2026-12-27 06:05. A separate one-time rehearsal was saved. Saved environment metadata is `inherited` with details unavailable, so host binding and unattended operation are not yet proven.
- Official signed ChatGPT app version 26.1218.51550 copied from the existing development installation into `~/Applications/ChatGPT.app` on the Mac mini, signature verified, process started. Account sign-in, DOT computer access, and always-on scheduling remain unverified. No account tokens were transferred.

## Verification and cutover

| Requirement | Current evidence/state |
| --- | --- |
| Exact baseline, five priorities, detailed 시절 인연 | Stored in skill and saved DOT prompt |
| Existing source bridge usable outside OpenClaw agent turns | Real direct queries succeeded; daily history saved with matching date |
| Updated context not hidden by the legacy cache | Fresh contextual query succeeded, cache hit false |
| Controller invariants | 8 targeted tests and skill validation pass |
| Saved DOT recurring task | Read back active with next occurrence and exact timezone |
| Real scheduled DOT run and visible useful report | Pending rehearsal result |
| Intended always-on execution host | Unverified; app installation alone is insufficient |
| Old Saju schedule retired without losing delivery | Pending replacement verification; old schedule remains enabled |

After a successful real DOT scheduled run and host confirmation, verify its actual visible report rather than only a completed status. Then disable only `daily-saju-briefing-6am`, read the old schedule back, and record the change. Keep Discord ingress, other OpenClaw jobs, deterministic monitoring, trading locks, and hardware interlocks in place. Do not revive disabled Gmail as a side effect.

Rollback: pause the new DOT Saju schedule, re-enable the existing Saju job if cutover disabled it, verify both states, and use the private snapshot for its original configuration. Do not overwrite the full scheduler database or delete audit/session history.

## Review gap

No `red_team_clear` is claimed. `agy models` listed available Gemini Neon/Carbon/Hydrogen/Helium and Claude models but did not list the requested default Antigravity Gemini Flash Low. No paid API fallback was used. Independent Codex/default-pair review remains unverified; do not count author self-check as an independent reviewer.

Ready review brief: inspect the controller, skill/report contract, tests, saved-task prompt, and completion evidence for private-question leakage, unsafe sends/actuation, wrong-host/date acceptance, stale context reuse, schedule/environment mismatch, fabricated relationship predictions, and premature cutover. Return clear/block with exact findings, model identity, and prompt/output artifact paths. Review does not authorize cron mutation.

Codex CLI 사용 시 caveman full 응답 규칙을 적용하되, 코드 변경 요약은 정확하게 유지한다.

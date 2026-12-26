# DOT daily Saju migration — 2026-12-26

Status: **blocked on DOT execution binding and remaining accuracy checks; cutover not complete**. CEO request: start OpenClaw → DOT migration, then prioritize a better daily personal Saju service. Delivery: DOT. Existing time: 06:05 Asia/Seoul.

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
- Daily DOT schedule saved for 06:05 Asia/Seoul and now paused. The actual one-time rehearsal ran in cloud host `d24da11418a1`, could not access either project path, and generated no reading. Its recorded completed status is not source execution or delivery success. Host binding must be fixed before re-enabling.
- Official signed ChatGPT app version 26.1218.51550 copied from the existing development installation into `~/Applications/ChatGPT.app` on the Mac mini, signature verified, process started. Account sign-in, DOT computer access, and always-on scheduling remain unverified. No account tokens were transferred.

## Verification and cutover

| Requirement | Current evidence/state |
| --- | --- |
| Exact baseline, five priorities, detailed 시절 인연 | Stored in skill and saved DOT prompt |
| Existing source bridge usable outside OpenClaw agent turns | Real direct queries succeeded; daily history saved with matching date |
| Updated context not hidden by the legacy cache | Fresh contextual query succeeded, cache hit false |
| Controller invariants | 9 targeted tests and skill validation pass |
| Saved DOT recurring task | Read back active with next occurrence and exact timezone |
| Real scheduled DOT run and visible useful report | Rehearsal failed the actual goal: cloud host had no project; no source query/reading |
| Intended always-on execution host | Not bound; daily schedule paused; app installation alone is insufficient |
| Old Saju schedule retired without losing delivery | Pending replacement verification; old schedule remains enabled |

After a successful real DOT scheduled run and host confirmation, verify its actual visible report rather than only a completed status. Then disable only `daily-saju-briefing-6am`, read the old schedule back, and record the change. Keep Discord ingress, other OpenClaw jobs, deterministic monitoring, trading locks, and hardware interlocks in place. Do not revive disabled Gmail as a side effect.

Rollback: pause the new DOT Saju schedule, re-enable the existing Saju job if cutover disabled it, verify both states, and use the private snapshot for its original configuration. Do not overwrite the full scheduler database or delete audit/session history.

## Accuracy update and current blocker

The user confirmed the Gregorian date and exact recorded birth time, requested evidence for every conclusion, and described major changes in long-standing relationships during 2026. Calendar-only cross-check: JPL DE440s/Skyfield 1.55, sxtwl 2.0.7 and korean-lunar-calendar 0.4.0 agree on birth/target four pillars. Four solar-term differences are 0.12–18.52 seconds; see `docs/reports/saju_calendar_audit_20261226.json`. This is not a predictive-accuracy claim. Optional packages were installed only in an isolated development verification environment, not silently in production.

The controller now selects identifiable lecture/academic sources explicitly, retains titles/citation mapping/excerpts, and rejects unmapped citations or unselected sources. Full source-claim semantics and solar-time conventions still need review; `report_release.approved=false` prevents calling research output a cleared report. Earlier time-window interpretation mixed uncorrected KST with a half-hour-shift teaching convention. The older preview is superseded. A reviewed, explicitly conditional relationship answer and excerpt ledger are saved under `output/dot_saju/relationship_2026_review.md` and `docs/reports/saju_relationship_evidence_20261226.json`.

The source runtime works on the Mac mini. The DOT scheduled cloud runtime cannot see that computer’s project. User-facing setup still needed: sign in to the installed Mac mini ChatGPT app, allow that computer in the DOT profile, and confirm the intended execution host. Re-run the actual scheduled test before any old-cron cutover. The current API exposes no execution-computer selector.

## Review gap

No `red_team_clear` is claimed. `agy models` listed available Gemini Neon/Carbon/Hydrogen/Helium and Claude models but did not list the requested default Antigravity Gemini Flash Low. No paid API fallback was used. Independent Codex/default-pair review remains unverified; do not count author self-check as an independent reviewer.

Ready review brief: inspect the controller, skill/report contract, tests, saved-task prompt, and completion evidence for private-question leakage, unsafe sends/actuation, wrong-host/date acceptance, stale context reuse, schedule/environment mismatch, fabricated relationship predictions, and premature cutover. Return clear/block with exact findings, model identity, and prompt/output artifact paths. Review does not authorize cron mutation.

Codex CLI 사용 시 caveman full 응답 규칙을 적용하되, 코드 변경 요약은 정확하게 유지한다.

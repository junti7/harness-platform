# DOT daily Saju brief

Confirmed user instructions, 2026-12-26:

- Deliver in DOT, replacing the old OpenClaw daily Saju service. Keep 06:05 Asia/Seoul unless the user changes it.
- Birth baseline: male, Seoul, 1974-02-02 18:37 KST. Never round to 18:00 or silently apply a longitude correction. Seoul was explicitly confirmed by the user. Distinguish a known birthplace from the existing calendar engine's uncorrected KST method; do not call the birthplace missing or invent an exact solar-term calculation.
- Cover business/work direction, money/spending, family/relationships, stamina/life rhythm, and the flow of connections (인연). Do not infer marital/romantic status or imminent events from those category names.
- All four old problems matter: repetitive output, shallow impractical interpretation, poor readability, and failed/timed-out delivery.
- The user additionally requested a detailed `시절 인연` analysis, not just a short lucky-encounter sentence.
- Highest priority: reliability, the best supportable calculation/source basis, and an explicit explanation of why every key conclusion follows. The user confirmed the Gregorian birth date and exact recorded time. Brevity never overrides evidence.
- The user reported major changes in 2026: many long-standing relationships have become worse than relationships with strangers. They ask whether this is inevitable in the chart, what lies ahead, and how best to respond. This is an actual user concern; do not invent what the other people did or why.

## Accuracy and explanations — required before report release

Astronomical/calendar precision is not demonstrated predictive accuracy. Do not advertise an engine, a classical text, a degree thesis, or agreement between LLMs as a guarantee that a relationship, income, or health prediction is true.

Use the verified civil-time baseline, historical Asia/Seoul offset/DST, declared day/year/month boundaries, and an explicitly chosen solar-time policy. The current policy is uncorrected civil KST. The source library includes a half-hour-shift teaching convention; do not mix its 09:30–11:30 labels with an uncorrected KST hour calculation or publish exact favorable/caution times until the convention is reconciled.

`scripts/verify_calendar.py` independently compares the sxtwl baseline with JPL DE440s/Skyfield solar terms and four-pillar rules plus an independent Korean calendar day. Run it using the pinned optional requirements and a known ephemeris file. Save engine versions, the data hash, target date, differences, and scope. The initial audit covers the birth and 2026-12-26, not every future date or all boundary conventions. A passing 60-second event-comparison threshold is not a guarantee of absolute accuracy. Do not label unresolved 대운起算 or mean/apparent-solar-time choices verified.

The source query now explicitly selects four identifiable lecture/academic texts. Cafe posts, wiki summaries, newspaper columns, AI summaries, and uncertain reuploads are not an unnoticed substitute. These selected texts are still secondary sources; full author/edition/page provenance and individual interpretive claims need review. Query success, citation identity matching, and a nonempty excerpt do not prove the excerpt supports the claim.

For every substantial interpretation include a compact evidence chain:

- Calculation fact: which exact verified chart/date relationship is used, with the calculation artifact/method.
- Traditional rule: identifiable source title, actual author/edition/page only when available, and a short verified quotation or faithful paraphrase. Name competing conventions when relevant. Never fabricate page numbers or call a secondary explanation an original classical edition.
- Inference: why applying that rule to these facts yields this tentative interpretation; state what could change it.
- Practical suggestion: a separate ordinary-life proposal grounded in the user's real situation, not a prediction proved by the chart.

Keep source references adjacent to conclusions, with a short source list. The `evidence` payload retains source IDs/titles, excerpts, and the citation map. `citation_audit` validates identity/structure only. `report_release.approved=false` requires further review and forbids treating the raw answer as a cleared daily report. Missing or conflicting evidence blocks the affected claim; do not replace it with a vague reassuring or frightening story. The older preview is a superseded draft pending this stronger standard.

## Produce a useful report

1. Resolve the target date in Asia/Seoul at run time. Use the grounded Saju bridge through `scripts/control.py saju`. Require `ok=true`, `delivery_contract_passed=true`, and `daily_history.target_date` matching the target date. Read `daily_history.comparison_available`; missing previous evidence must remain missing.
2. Read the user's latest explicit priorities, decisions, and schedules in the task's available conversation. A category name is not evidence of an actual problem, payment, argument, deadline, exhaustion, or meeting. Do not invent personal details. For unknown circumstances use a specific conditional example rather than pretending it occurred.
3. Interpret in this order: 10-year 대운, 세운, 월운, 일진. Explain those as 10-year background, this year, this month, and today in everyday Korean. The stable background normally takes 1–2 sentences. If the current 대운 cannot be established from the actual evidence, say that concisely; do not describe a generic decade as the user's verified current 대운.
4. Lead with what deserves attention today and why that differs from the available previous day. If actual comparable evidence is missing, say `전날 대비: 비교 자료 부족`. Repetition alone is not a new trend. A similar day may honestly get a similar interpretation; change the application only when the user's context or grounded daily evidence changes.
5. For the five priorities, connect `grounded interpretation -> practical implication -> one observable, feasible action`. Prefer the user's real decision when supplied. For example, specify what to check before agreeing, how to phrase a question, or what to watch in the person's response. Label ordinary planning advice as a practical suggestion rather than a prediction proved by the chart. Do not turn Saju into an investment, medical, or relationship diagnosis.
6. Explain morning, afternoon, and evening only when each has supporting analysis. Use exact favorable/caution windows only if the source actually supports them; show the time-zone/method uncertainty when relevant. Never invent numerical luck scores, accident warnings, meeting predictions, guaranteed income, or an exact outcome time.
7. Use natural Korean and short paragraphs. The core life brief can start around 700–1,000 Korean characters, but do not truncate the required explanations/sources or separately requested detailed `시절 인연` section to fit that length. Avoid long raw charts, unexplained Chinese characters, and boilerplate warnings. This is a new life-oriented report, not the old raw NotebookLM report pasted back to the user. Preserve all relevant uncertainty when rewriting. Include the calculation basis and source trail in readable form, not merely a claim that a notebook was checked.
8. Close with the single most useful action for today. On the next run, compare any prior report available in the existing task conversation; do not claim retention/comparison if it is not available.

Suggested shape: today's focus; short background; five priority paragraphs; supported daily rhythm; one action. Shape is subordinate to clarity and evidence, not an exact sentence-count test.

## Detailed 시절 인연

Explain the relationship between circumstances, timing, and the user's own response without presenting `시절 인연` as a proven prediction of who will arrive or leave. Use the source's relationship/timing interpretation only to the extent it actually supports it; do not manufacture a Buddhist or Saju source attribution.

Cover who/what kind of relationship may deserve active engagement, patient observation, or better boundaries. Apply this to business partners/collaborators, family, friends, and new connections without inventing specific people or presuming romantic circumstances. For each useful distinction include observable signals (reciprocity, consistency between words and actions, respect for boundaries, compatible pace), an example question or action, and what new evidence would change the judgment. These observation criteria are ordinary relationship guidance, not information discovered from the chart.

Use long-term/annual/monthly/daily layers only when grounded; do not derive a ten-year relationship forecast from a single daily chart. If no actual person or event has been supplied, write conditional scenarios instead of claiming an ongoing family conflict, upcoming partner, breakup, reconciliation, or hidden motive. Do not tell the user to end a relationship based on divination. Give a few substantial paragraphs when useful, and avoid repeating an unchanged long-term essay every morning.

## Delivery and failures

Return the report in the DOT task/chat. Do not send to Discord, Slack, email, or Notion. Do not revive Gmail or migrate trading/pump controls as part of this Saju change.

Make one bounded bridge attempt. Do not repeat the old 30-minute retry loop. On failure, issue a short truthful operational notice in DOT: today's source query failed, no interpretation generated, and the concise reason. Do not fabricate a reading to meet the schedule. A completed agent run alone does not prove the report was delivered; verify the scheduled run and visible result before retiring the matching OpenClaw cron.

The Mac mini is the intended always-on executor. A task inherited on the development Mac is a transitional setup and needs that Mac online with the app running. Never describe it as an always-on deployment. Keep the old service until the replacement schedule, host, and report have been verified and the cutover is recorded.

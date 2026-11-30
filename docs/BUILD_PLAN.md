# Build plan and scaffold coverage
| Phase | Work | Status |
|---|---|---|
| 0 | Environment, DB, API, worker, simple UI | scaffold implemented, unexecuted |
| 1 | Synthetic sources, structured planner, local notification, schedule and timer | scaffold implemented, unexecuted |
| 2 | Google Calendar + GitHub adapters, MCP tool discovery, OAuth vault | interfaces only |
| 3 | Incremental sync, meeting prep, brief templates, evidence dedupe, risk lifecycle | planned |
| 4 | task update/cancel, reconciliation, approvals and durable action dispatcher | planned; schema starter |
| 5 | Gmail draft/send and Teams/Telegram channel, webhook ingress | planned |
| 6 | history UI, settings, controls, tracing/metrics, evaluation and fault injection | planned |
## Implementation tickets
P0: verify dependency versions and lock; start local services; run unit and Temporal time-skipping tests. P1: replace fake snapshot with paginated read-only connectors; normalize source IDs and timestamps; model read-only tool calling rather than snapshot-only. P2: add evidence verification, notification budgets and persistent fingerprints; deterministic meeting windows and timezone tests. P3: add transactional outbox, approval checks, provider receipts, uncertain state, reconciliation and cancellation. P4: signed webhooks and event dedupe; cursor persistence. P5: conversation retrieval, UI approval and pause controls, OpenTelemetry and evaluation dataset. P6: secure deployment and backup/restore.
## Definition of done
Every R1–R12 in SPEC has a passing integration or acceptance test. Test worker crash during timer, crash after provider write, API timeout, duplicate event, cancelled meeting, malicious email instruction, wrong recipient, DST, no-op and model malformed output. No real send until approval and idempotency gate pass.
## Known gaps
No real OAuth/MCP integration, no email/Teams writes, no live webhook, no full chat history endpoint, no approval implementation, no production migrations or tracing. Demo decisions are deterministic, not general-purpose intelligence. Generic task execution currently suppresses recursive scheduling. Schedule registration is create-only. No dependency lock generated. Source was syntax checked only; no services or test suite run.

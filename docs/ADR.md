# Architecture decision records
Status: proposed for personal prototype; revisit after experiments.
| ADR | Decision and rationale | Alternatives / trade-off |
|---|---|---|
| 001 | Python modular monolith; separate API and worker | Microservices add deployment overhead |
| 002 | Agno for planner; structured output and policy outside model | Raw SDK simpler but less agent practice |
| 003 | Temporal for durable scheduling and execution | Celery/cron simpler for short jobs; Temporal adds service and replay constraints |
| 004 | PostgreSQL for operational memory | Graph/vector store unnecessary until retrieval needs demonstrated |
| 005 | Adapter interfaces, MCP or direct APIs behind them | Direct APIs often simpler for OAuth and precise permissions |
| 006 | Read-only tools plus explicit action dispatcher | Unrestricted agent writes are difficult to audit and retry |
| 007 | Generic task workflow plus bounded capabilities | Hardcoded workflows for everything reduce flexibility; generic objectives require strict policy |
| 008 | Local inbox before real messaging | Teams bot and OAuth require setup; local inbox makes learning safe |
| 009 | Fake integrations first, real providers incrementally | Real-first makes debugging credentials and orchestration harder |
| 010 | OpenTelemetry instrumentation target, optional Langfuse | Vendor-specific tracing can be added after baseline |
| 011 | Local HTML console first, React/Next.js optional later | Full SPA early distracts from architecture |
| 012 | No separate queue or Redis initially | Temporal already provides task queues; durable app state in Postgres |
| 013 | No autonomous deployment or recursive unlimited scheduling | Cap one follow-up per cycle in prototype, enforce budgets later |

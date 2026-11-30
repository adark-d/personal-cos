# Product and system specification
## Purpose
A single-owner digital chief of staff that identifies worthwhile work, handles routine commitments and responds interactively. It must be able to choose no action.
## Requirements and acceptance
| ID | Requirement | Acceptance |
|---|---|---|
| R1 | Chat and history | Ask a question, show evidence, persist conversation and reload it |
| R2 | Proactive discovery | Every 30 minutes inspect changes and propose evidence-backed action or none |
| R3 | Daily/weekly brief | Local-time schedules, consolidated priorities, no duplicate notification |
| R4 | Meeting prep | Detect relevant upcoming meeting, gather sources, deliver before start, cancel if meeting cancelled |
| R5 | Follow-ups | Create objective and due time, durable timer, recheck relevance and complete/cancel |
| R6 | Risks | Correlate blockers and dependencies, cite evidence, deduplicate and track resolution |
| R7 | Integrations | Calendar, email, GitHub, project tracker and messaging; read-only first |
| R8 | Approvals | Exact recipient/body/action approval, expiry, one-time execution, deny by default |
| R9 | Recovery | Kill worker while waiting; restart and complete without repeating recorded steps |
| R10 | Audit | Correlate task/workflow/action IDs, trace model and tool usage; no tokens or secrets in logs |
| R11 | Events | Verify webhook signatures, persist event IDs, deduplicate and trigger scoped cycle |
| R12 | UI | Chat, inbox, tasks, approvals, settings, traces and pause control |
## Non-functional
Single owner, UTC persistence and configurable local timezone; bounded tool calls and token spend; least privilege; no external writes by default; measurable latency and task success. Target initial 30-minute monitoring cadence, maximum 30-day self-scheduling horizon, daily notifications capped at configurable limit. These are proposed defaults, not validated performance claims.
## Out of scope initially
Multi-tenant SaaS, unrestricted autonomous actions, always-listening audio, vector memory, production Teams deployment.

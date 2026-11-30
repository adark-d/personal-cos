# Architecture
The diagrams describe the target architecture unless explicitly labelled local development. Authentication, live messaging, full approvals, observability and several data entities remain planned. In local development Temporal persists to its own SQLite file, not application PostgreSQL.

### System Architecture
![01-system-architecture](diagrams/01-system-architecture.svg)

### Autonomous Reasoning
![02-autonomous-reasoning](diagrams/02-autonomous-reasoning.svg)

### Durable Execution
![03-durable-execution](diagrams/03-durable-execution.svg)

### Integration Security
![04-integration-security](diagrams/04-integration-security.svg)

### Proactive Orchestration
![05-proactive-orchestration](diagrams/05-proactive-orchestration.svg)

### Data Architecture
![06-data-architecture](diagrams/06-data-architecture.svg)

### Deployment Architecture
![07-deployment-architecture](diagrams/07-deployment-architecture.svg)

### Observability
![08-observability](diagrams/08-observability.svg)

### Approval Lifecycle
![09-approval-lifecycle](diagrams/09-approval-lifecycle.svg)


API and worker share one codebase but run separately. Temporal owns execution history, timers and retries; PostgreSQL owns business records. Never perform external I/O inside workflow definitions. Activities return small results or references; real sensitive payloads require encrypted storage and history minimization.
## Sequences
Monitoring: schedule -> CycleWorkflow -> plan activity -> read source snapshots -> structured decision -> policy -> local inbox or child task. Child workflow uses ABANDON so parent completion does not terminate its timer. Delayed task: persist -> durable sleep -> fresh observation -> policy -> result. Chat is synchronous in prototype; production history/context retrieval and streaming are planned.
## State and consistency
Task states pending, running, waiting approval, completed, failed, cancelled (prototype implements pending/completed/failed only). Decision persisted by workflow ID, inbox idempotent by unique key. Workflow start is authoritative; DB projection can lag. Production requires reconciliation for crashes, cancellation, reschedule and outbox delivery. External writes need provider idempotency or manual reconciliation for uncertain outcomes, never blind retry.
## Security boundaries
Only localhost in prototype. Separate reader credentials, OAuth vault, allowlisted tools and recipient policy for live mode. Treat email, issue text and MCP outputs as untrusted; never grant them instruction authority. Store only necessary source references. Human approval must bind exact payload and expiry. No live external writes implemented.

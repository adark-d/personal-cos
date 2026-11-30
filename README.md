# Personal COS
Local-first, single-owner proactive assistant. Development scaffold, not a production deployment.

## Quick start
Install Python 3.12, uv, Docker Compose and Temporal CLI. From the repository root:

```bash
uv sync --extra dev
uv run dev
```

In another terminal: `uv run smoke`, `uv run health`, `uv run test`. Open http://127.0.0.1:8000. Temporal UI: http://localhost:8233. Ctrl-C stops foreground API, worker and Temporal; `uv run stop` stops Docker services without deleting data.

| Command | Purpose |
|---|---|
| `uv run setup` | Create env and initialise DB |
| `uv run dev` | Start local stack |
| `uv run stop` | Stop Docker services |
| `uv run api` | Start API |
| `uv run worker` | Start worker |
| `uv run test` | Run pytest |
| `uv run smoke` | Run live smoke test |
| `uv run lint` | Check Ruff lint |
| `uv run format` | Format with Ruff |
| `uv run migrate` | Initialise schema; not versioned migrations |
| `uv run health` | Check API readiness |
| `uv run logs` | Show Docker logs |
| `uv run schedules` | Register recurring schedules |

See [architecture](docs/ARCHITECTURE.md), [specification](docs/SPEC.md), [ADR](docs/ADR.md), [verification](docs/VERIFICATION.md). Demo mode uses synthetic data. Never expose the unauthenticated API publicly. Live integrations and production hardening remain outstanding.


Stage 2: [implementation increment and next milestone](docs/STAGE-2.md).

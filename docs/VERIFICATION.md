# Verification and release gates

## Executed in the review environment
- Python compilation of src, tests and scripts: passed.
- Six pytest tests: passed (demo observation, planning, chat and validation).
- Dependency installation attempted; network retries prevented completion.
- Docker, Temporal CLI and PostgreSQL binaries unavailable. Live workflow replay, database transactions, migrations, and HTTP end-to-end execution were not verified.

## Local release gate
Follow README setup, then run `uv run python scripts/smoke.py`. Stop and restart the worker while a task is waiting; verify completion and exactly one local inbox record. Repeat with the server restarted using its persistent database. Verify recurring schedules produce distinct decisions. Do not deploy publicly: authentication, external action approval, migration versioning, secret storage, load testing and live connectors remain required. The existing schema initializer is not a versioned migration system.

## CLI and diagram revision
Python compilation passed. Nine SVGs parsed as XML. CLI entry points added; live execution remains unverified because Docker and Temporal CLI are unavailable. The diagrams recreate the approved design, with minor typography and geometry differences.

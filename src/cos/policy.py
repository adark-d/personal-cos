from datetime import UTC, datetime, timedelta

from cos.domain import Decision


def validate(decision: Decision):
    if len(decision.evidence) > 50:
        raise ValueError("Too many evidence references")
    if decision.kind != "none" and (
        not decision.evidence or not decision.objective.strip()
    ):
        raise ValueError("Action requires evidence and objective")
    if decision.kind == "schedule":
        now = datetime.now(UTC)
        if not decision.execute_at or not now < decision.execute_at < now + timedelta(
            days=30
        ):
            raise ValueError("Schedule must be within the next 30 days")
    return decision


def validate_batch(decisions):
    """Validate all proposals before any side effect; reject duplicate actions."""
    seen = set()
    for d in decisions:
        validate(d)
        key = (d.kind, d.objective, d.execute_at)
        if d.kind != "none" and key in seen:
            raise ValueError("duplicate action")
        seen.add(key)
    return decisions

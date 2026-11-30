import pytest
from pydantic import ValidationError

from cos.agent import chat, decide, observe
from cos.domain import TaskRequest
from cos.policy import validate


@pytest.mark.asyncio
async def test_demo_cycle():
    snapshot = await observe()
    assert snapshot["issues"][0]["status"] == "blocked"
    decision = validate(await decide(snapshot, "monitor"))
    assert decision.kind == "schedule"
    assert decision.execute_at is not None
    assert validate(await decide(snapshot, decision.objective)).kind == "notify"


@pytest.mark.asyncio
async def test_demo_chat():
    assert "DEMO-12" in await chat("What is blocked?")


def test_naive_datetime_rejected():
    with pytest.raises(ValidationError):
        TaskRequest(objective="test", execute_at="2027-01-01T10:00:00")

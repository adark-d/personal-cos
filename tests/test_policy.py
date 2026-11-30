import pytest

from cos.domain import Decision
from cos.policy import validate


def test_no_action():
    assert validate(Decision()).kind == "none"


def test_missing_evidence():
    with pytest.raises(ValueError):
        validate(Decision(kind="notify", objective="hello"))


def test_schedule_requires_time():
    with pytest.raises(ValueError):
        validate(Decision(kind="schedule", objective="follow up", evidence=["x"]))

import pytest

from cos.domain import Decision
from cos.policy import validate_batch


def test_batch():
    d = Decision(kind="notify", objective="review", evidence=["ticket"])
    assert validate_batch([d]) == [d]
    with pytest.raises(ValueError):
        validate_batch([d, d])

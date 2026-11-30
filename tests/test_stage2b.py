import pytest

from cos.domain import Decision
from cos.policy import validate_batch


def test_contract():
    with pytest.raises(ValueError):
        validate_batch(
            [Decision(kind="notify", objective="review", evidence=["x"])] * 2
        )

from cos.goals import load_goals


def test_load_goals():
    goals = load_goals()

    assert goals.objectives
    assert goals.policy.external_writes is False
    assert goals.policy.require_evidence is True
    assert goals.policy.max_followup_depth == 1

from pathlib import Path

import yaml
from pydantic import BaseModel, Field


class GoalPolicy(BaseModel):
    external_writes: bool = False
    max_followup_depth: int = Field(default=1, ge=0)
    require_evidence: bool = True


class AgentGoals(BaseModel):
    objectives: list[str] = Field(min_length=1)
    policy: GoalPolicy


def load_goals() -> AgentGoals:
    path = Path("config/goals.yaml")

    with path.open(encoding="utf-8") as file:
        return AgentGoals.model_validate(yaml.safe_load(file))

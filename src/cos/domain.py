from typing import Literal

from pydantic import AwareDatetime, BaseModel, Field


class TaskRequest(BaseModel):
    objective: str = Field(min_length=1, max_length=2000)
    execute_at: AwareDatetime


class Decision(BaseModel):
    kind: Literal["none", "notify", "schedule"] = "none"
    objective: str = Field(default="", max_length=2000)
    evidence: list[str] = Field(default_factory=list, max_length=50)
    execute_at: AwareDatetime | None = None


class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=4000)

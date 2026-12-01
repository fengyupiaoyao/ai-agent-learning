from datetime import datetime, timezone
from enum import Enum
from typing import Any

from pydantic import BaseModel, Field


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


class TaskStatus(str, Enum):
    PENDING = "pending"
    RUNNING = "running"
    SUCCEEDED = "succeeded"
    FAILED = "failed"
    CANCELLED = "cancelled"


class TaskEventType(str, Enum):
    TASK_CREATED = "task_created"
    TASK_STARTED = "task_started"
    PROGRESS = "progress"
    STEP_COMPLETED = "step_completed"
    TASK_COMPLETED = "task_completed"
    TASK_FAILED = "task_failed"


class TaskCreate(BaseModel):
    question: str = Field(min_length=3, max_length=2000)


class TaskProgress(BaseModel):
    step: str
    progress: int = Field(ge=0, le=100)
    message: str


class TaskRecord(BaseModel):
    id: str
    question: str
    status: TaskStatus
    progress: int = 0
    current_step: str | None = None
    result: str | None = None
    error: str | None = None
    created_at: datetime
    updated_at: datetime
    finished_at: datetime | None = None


class TaskEvent(BaseModel):
    id: int
    task_id: str
    event_type: TaskEventType
    payload: dict[str, Any]
    created_at: datetime


class TaskListResponse(BaseModel):
    items: list[TaskRecord]
    total: int

from typing import Any, Dict
from pydantic import BaseModel, Field


class Event(BaseModel):
    event_id: str = Field(..., description="Unique event id used for idempotency")
    event_type: str = Field(..., description="Business event type")
    payload: Dict[str, Any] = Field(default_factory=dict)

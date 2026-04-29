from datetime import datetime, timezone
from enum import StrEnum
from typing import Any

from pydantic import BaseModel, Field


class AuditEventType(StrEnum):
    CASE_CREATED = "case_created"
    OCR_NORMALIZED = "ocr_normalized"
    STRUCTURE_EXTRACTED = "structure_extracted"
    RULES_EVALUATED = "rules_evaluated"
    REPORT_GENERATED = "report_generated"
    HUMAN_REVIEW_REQUESTED = "human_review_requested"


class AuditEvent(BaseModel):
    event_id: str
    case_id: str
    event_type: AuditEventType
    actor: str = "system"
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    payload: dict[str, Any] = Field(default_factory=dict)

from datetime import datetime
from typing import Any
from uuid import UUID
from pydantic import BaseModel, Field, ValidationError


class TelemetryRecord(BaseModel):
    event_id: UUID
    source_system: str = Field(..., min_length=2, max_length=64)
    event_timestamp: datetime
    latency_ms: float = Field(..., ge=0.0)
    status_code: int = Field(..., ge=100, le=599)
    payload: dict[str, Any] = Field(default_factory=dict)


def clean_and_validate_batch(raw_records: list[dict[str, Any]]) -> tuple[list[TelemetryRecord], int]:
    """Deduplicates records by event_id and validates types via Pydantic."""
    seen_ids: set[UUID] = set()
    valid_records: list[TelemetryRecord] = []
    rejected_count = 0

    for item in raw_records:
        try:
            record = TelemetryRecord.model_validate(item)
            if record.event_id in seen_ids:
                rejected_count += 1
                continue
            seen_ids.add(record.event_id)
            valid_records.append(record)
        except ValidationError:
            rejected_count += 1

    return valid_records, rejected_count

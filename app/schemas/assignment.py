
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class AssignmentCreate(BaseModel):
    employee_id: int = Field(gt=0)
    asset_id: int = Field(gt=0)
    notes: str | None = None


# Request body for returning an asset (not an API response)
class AssignmentReturn(BaseModel):
    notes: str | None = None


class AssignmentResponse(BaseModel):
    id: int
    employee_id: int
    asset_id: int
    assigned_at: datetime
    returned_at: datetime | None
    notes: str | None

    model_config = ConfigDict(from_attributes=True)

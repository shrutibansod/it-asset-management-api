
from app.core.enums import AssetStatus
from datetime import date, datetime

from pydantic import BaseModel, ConfigDict, Field

class AssetCreate(BaseModel):
    asset_name: str = Field(min_length=2, max_length=150)
    asset_type: str = Field(min_length=2, max_length=50)
    serial_number: str = Field(min_length=2, max_length=100)
    purchase_date: date | None = None


class AssetUpdate(BaseModel):
    asset_name: str = Field(min_length=2, max_length=150)
    asset_type: str = Field(min_length=2, max_length=50)
    serial_number: str = Field(min_length=2, max_length=100)
    purchase_date: date | None = None


class AssetStatusUpdate(BaseModel):
    status: AssetStatus


class AssetResponse(BaseModel):
    id: int
    asset_name: str
    asset_type: str
    serial_number: str
    status: AssetStatus
    purchase_date: date | None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr, Field, field_validator


class EmployeeInput(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    email: EmailStr
    department: str = Field(min_length=2, max_length=100)

    # Emails are compared case-insensitively, so store them in one form
    @field_validator("email")
    @classmethod
    def normalize_email(cls, value: str) -> str:
        return value.lower()


class EmployeeCreate(EmployeeInput):
    pass


class EmployeeUpdate(EmployeeInput):
    pass


class EmployeeResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    department: str
    is_active: bool
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)

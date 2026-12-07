
from sqlalchemy import Column, Integer, String, Boolean, DateTime, Index, func
from sqlalchemy.orm import relationship
from datetime import datetime, timezone

from app.database import Base


class Employee(Base):
    __tablename__ = "employees"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String(100), nullable=False)

    email = Column(String(255), unique=True, nullable=False)

    department = Column(String(100), nullable=False)

    is_active = Column(Boolean, default=True, nullable=False)

    created_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False
    )

    assignments = relationship(
        "AssetAssignment",
        back_populates="employee"
    )

    __table_args__ = (
        Index("uq_employees_email_lower", func.lower(email), unique=True),
    )

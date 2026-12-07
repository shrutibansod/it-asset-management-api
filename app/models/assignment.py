
from sqlalchemy import (
    Column,
    Integer,
    ForeignKey,
    DateTime,
    Text,
    CheckConstraint,
    Index,
    text
)
from sqlalchemy.orm import relationship
from datetime import datetime, timezone

from app.database import Base


class AssetAssignment(Base):
    __tablename__ = "asset_assignments"

    id = Column(Integer, primary_key=True, index=True)

    employee_id = Column(
        Integer,
        ForeignKey("employees.id", ondelete="RESTRICT"),
        nullable=False
    )

    asset_id = Column(
        Integer,
        ForeignKey("assets.id", ondelete="RESTRICT"),
        nullable=False
    )

    assigned_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False
    )

    returned_at = Column(DateTime(timezone=True), nullable=True)

    notes = Column(Text, nullable=True)

    employee = relationship(
        "Employee",
        back_populates="assignments"
    )

    asset = relationship(
        "Asset",
        back_populates="assignments"
    )

    __table_args__ = (
        CheckConstraint(
            "returned_at IS NULL OR returned_at >= assigned_at",
            name="check_assignment_return_date"
        ),

        Index(
            "uq_active_asset_assignment",
            "asset_id",
            unique=True,
            postgresql_where=text("returned_at IS NULL")
        ),
    )

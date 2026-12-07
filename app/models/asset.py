
from sqlalchemy import (
    Column,
    Integer,
    String,
    Date,
    DateTime,
    CheckConstraint
)
from sqlalchemy.orm import relationship
from datetime import datetime, timezone

from app.database import Base
from app.core.enums import AssetStatus

_STATUS_VALUES = ", ".join(f"'{s.value}'" for s in AssetStatus)


class Asset(Base):
    __tablename__ = "assets"

    id = Column(Integer, primary_key=True, index=True)

    asset_name = Column(String(150), nullable=False)

    asset_type = Column(String(50), nullable=False)

    serial_number = Column(
        String(100),
        unique=True,
        nullable=False
    )

    status = Column(
        String(20),
        default=AssetStatus.AVAILABLE,
        nullable=False
    )

    purchase_date = Column(Date, nullable=True)

    created_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False
    )

    assignments = relationship(
        "AssetAssignment",
        back_populates="asset"
    )

    __table_args__ = (
        CheckConstraint(
            f"status IN ({_STATUS_VALUES})",
            name="check_asset_status"
        ),
    )

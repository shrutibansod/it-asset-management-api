from sqlalchemy.orm import Session

from app.models.asset import Asset
from app.schemas.asset import AssetCreate, AssetUpdate
from app.models.assignment import AssetAssignment
from app.core.enums import AssetStatus


class AssetRepository:

    def __init__(self, db: Session):
        self.db = db

    def create(self, asset_data: AssetCreate) -> Asset:

        asset = Asset(
            asset_name=asset_data.asset_name,
            asset_type=asset_data.asset_type,
            serial_number=asset_data.serial_number,
            purchase_date=asset_data.purchase_date
        )

        self.db.add(asset)
        self.db.flush()

        return asset

    def get_by_id(self, asset_id: int) -> Asset | None:

        return self.db.query(Asset).filter(
            Asset.id == asset_id
        ).first()

    def get_by_serial_number(self, serial_number: str) -> Asset | None:

        return self.db.query(Asset).filter(
            Asset.serial_number == serial_number
        ).first()

    def get_all(self) -> list[Asset]:

        return self.db.query(Asset).order_by(
            Asset.id
        ).all()

    def update(
        self,
        asset: Asset,
        asset_data: AssetUpdate
    ) -> Asset:

        asset.asset_name = asset_data.asset_name
        asset.asset_type = asset_data.asset_type
        asset.serial_number = asset_data.serial_number
        asset.purchase_date = asset_data.purchase_date

        self.db.flush()

        return asset

    def update_status(self, asset: Asset, new_status: AssetStatus) -> Asset:

        asset.status = new_status

        self.db.flush()

        return asset

    def has_assignment_history(self, asset_id: int) -> bool:
        return (
            self.db.query(AssetAssignment.id)
            .filter(AssetAssignment.asset_id == asset_id)
            .first()
            is not None
        )

    def delete(self, asset: Asset) -> None:

        self.db.delete(asset)
        self.db.flush()

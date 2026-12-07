from sqlalchemy.orm import Session

from app.core.enums import AssetStatus, ALLOWED_STATUS_TRANSITIONS
from app.core.exceptions import ConflictError, NotFoundError
from app.core.transaction import transaction
from app.repositories.asset_repository import AssetRepository
from app.schemas.asset import AssetCreate, AssetUpdate

ASSET_CONFLICT_MESSAGE = "Asset data conflicts with an existing database record"


class AssetService:

    def __init__(self, db: Session):
        self.db = db
        self.repository = AssetRepository(db)

    def create_asset(self, asset_data: AssetCreate):
        with transaction(self.db, ASSET_CONFLICT_MESSAGE):
            existing_asset = self.repository.get_by_serial_number(
                asset_data.serial_number
            )

            if existing_asset:
                raise ConflictError("An asset with this serial number already exists")

            asset = self.repository.create(asset_data)

        self.db.refresh(asset)
        return asset

    def get_asset(self, asset_id: int):
        asset = self.repository.get_by_id(asset_id)

        if not asset:
            raise NotFoundError("Asset not found")

        return asset

    def get_all_assets(self):
        return self.repository.get_all()

    def update_asset(self, asset_id: int, asset_data: AssetUpdate):
        with transaction(self.db, ASSET_CONFLICT_MESSAGE):
            asset = self.repository.get_by_id(asset_id)

            if not asset:
                raise NotFoundError("Asset not found")

            existing_asset = self.repository.get_by_serial_number(
                asset_data.serial_number
            )

            if existing_asset and existing_asset.id != asset_id:
                raise ConflictError("This serial number is already used by another asset")

            asset = self.repository.update(asset, asset_data)

        self.db.refresh(asset)
        return asset

    def update_asset_status(self, asset_id: int, new_status: AssetStatus):
        with transaction(self.db):
            asset = self.repository.get_by_id(asset_id)

            if not asset:
                raise NotFoundError("Asset not found")

            current_status = AssetStatus(asset.status)

            if new_status not in ALLOWED_STATUS_TRANSITIONS[current_status]:
                raise ConflictError(
                    f"Cannot change asset status from {current_status} to {new_status}"
                )

            asset = self.repository.update_status(asset, new_status)

        self.db.refresh(asset)
        return asset

    def delete_asset(self, asset_id: int):
        with transaction(self.db):
            asset = self.repository.get_by_id(asset_id)

            if not asset:
                raise NotFoundError("Asset not found")

            if self.repository.has_assignment_history(asset_id):
                raise ConflictError(
                    "Cannot delete an asset with assignment history"
                )

            self.repository.delete(asset)

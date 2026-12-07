
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.dependencies import get_db
from app.schemas.asset import (
    AssetCreate,
    AssetUpdate,
    AssetStatusUpdate,
    AssetResponse
)
from app.services.asset_service import AssetService


router = APIRouter(
    prefix="/api/v1/assets",
    tags=["Assets"]
)


@router.post(
    "",
    response_model=AssetResponse,
    status_code=status.HTTP_201_CREATED
)
def create_asset(
    asset_data: AssetCreate,
    db: Session = Depends(get_db)
):
    return AssetService(db).create_asset(asset_data)


@router.get(
    "",
    response_model=list[AssetResponse]
)
def get_all_assets(
    db: Session = Depends(get_db)
):
    return AssetService(db).get_all_assets()


@router.get(
    "/{asset_id}",
    response_model=AssetResponse
)
def get_asset(
    asset_id: int,
    db: Session = Depends(get_db)
):
    return AssetService(db).get_asset(asset_id)


@router.put(
    "/{asset_id}",
    response_model=AssetResponse
)
def update_asset(
    asset_id: int,
    asset_data: AssetUpdate,
    db: Session = Depends(get_db)
):
    return AssetService(db).update_asset(asset_id, asset_data)


@router.patch(
    "/{asset_id}/status",
    response_model=AssetResponse
)
def update_asset_status(
    asset_id: int,
    status_data: AssetStatusUpdate,
    db: Session = Depends(get_db)
):
    return AssetService(db).update_asset_status(asset_id, status_data.status)


@router.delete(
    "/{asset_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_asset(
    asset_id: int,
    db: Session = Depends(get_db)
):
    AssetService(db).delete_asset(asset_id)

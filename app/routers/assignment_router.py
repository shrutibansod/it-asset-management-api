
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.dependencies import get_db
from app.schemas.assignment import (
    AssignmentCreate,
    AssignmentReturn,
    AssignmentResponse
)
from app.services.assignment_service import AssignmentService


router = APIRouter(
    prefix="/api/v1/assignments",
    tags=["Assignments"]
)


@router.post(
    "",
    response_model=AssignmentResponse,
    status_code=status.HTTP_201_CREATED
)
def assign_asset(
    assignment_data: AssignmentCreate,
    db: Session = Depends(get_db)
):
    return AssignmentService(db).assign_asset(assignment_data)


@router.get(
    "",
    response_model=list[AssignmentResponse]
)
def get_all_assignments(
    db: Session = Depends(get_db)
):
    return AssignmentService(db).get_all_assignments()


@router.get(
    "/{assignment_id}",
    response_model=AssignmentResponse
)
def get_assignment(
    assignment_id: int,
    db: Session = Depends(get_db)
):
    return AssignmentService(db).get_assignment(assignment_id)


@router.get(
    "/employees/{employee_id}/history",
    response_model=list[AssignmentResponse]
)
def get_employee_assignment_history(
    employee_id: int,
    db: Session = Depends(get_db)
):
    return AssignmentService(db).get_employee_assignment_history(employee_id)


@router.get(
    "/assets/{asset_id}/history",
    response_model=list[AssignmentResponse]
)
def get_asset_assignment_history(
    asset_id: int,
    db: Session = Depends(get_db)
):
    return AssignmentService(db).get_asset_assignment_history(asset_id)


@router.patch(
    "/{assignment_id}/return",
    response_model=AssignmentResponse
)
def return_asset(
    assignment_id: int,
    return_data: AssignmentReturn | None = None,
    db: Session = Depends(get_db)
):
    notes = return_data.notes if return_data else None
    return AssignmentService(db).return_asset(assignment_id, notes)

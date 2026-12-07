
from datetime import datetime, timezone

from sqlalchemy.orm import Session

from app.models.assignment import AssetAssignment
from app.schemas.assignment import AssignmentCreate


class AssignmentRepository:

    def __init__(self, db: Session):
        self.db = db

    def create(self, assignment_data: AssignmentCreate) -> AssetAssignment:
        assignment = AssetAssignment(
            employee_id=assignment_data.employee_id,
            asset_id=assignment_data.asset_id,
            notes=assignment_data.notes
        )

        self.db.add(assignment)
        self.db.flush()

        return assignment

    def get_by_id(self, assignment_id: int) -> AssetAssignment | None:
        return (
            self.db.query(AssetAssignment)
            .filter(AssetAssignment.id == assignment_id)
            .first()
        )

    def get_active_by_asset_id(
        self,
        asset_id: int
    ) -> AssetAssignment | None:
        return (
            self.db.query(AssetAssignment)
            .filter(
                AssetAssignment.asset_id == asset_id,
                AssetAssignment.returned_at.is_(None)
            )
            .first()
        )

    def has_active_assignments(self, employee_id: int) -> bool:
        return (
            self.db.query(AssetAssignment.id)
            .filter(
                AssetAssignment.employee_id == employee_id,
                AssetAssignment.returned_at.is_(None)
            )
            .first()
            is not None
        )

    def get_all(self) -> list[AssetAssignment]:
        return (
            self.db.query(AssetAssignment)
            .order_by(AssetAssignment.assigned_at.desc())
            .all()
        )

    def get_by_employee_id(
        self,
        employee_id: int
    ) -> list[AssetAssignment]:
        return (
            self.db.query(AssetAssignment)
            .filter(AssetAssignment.employee_id == employee_id)
            .order_by(AssetAssignment.assigned_at.desc())
            .all()
        )

    def get_by_asset_id(
        self,
        asset_id: int
    ) -> list[AssetAssignment]:
        return (
            self.db.query(AssetAssignment)
            .filter(AssetAssignment.asset_id == asset_id)
            .order_by(AssetAssignment.assigned_at.desc())
            .all()
        )

    def return_assignment(
        self,
        assignment: AssetAssignment,
        return_notes: str | None = None
    ) -> AssetAssignment:

        assignment.returned_at = datetime.now(timezone.utc)

        if return_notes:
            if assignment.notes:
                assignment.notes += f"\nReturn: {return_notes}"
            else:
                assignment.notes = f"Return: {return_notes}"

        self.db.flush()

        return assignment

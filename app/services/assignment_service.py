
from sqlalchemy.orm import Session

from app.core.enums import AssetStatus
from app.core.exceptions import NotFoundError, ConflictError
from app.core.transaction import transaction
from app.repositories.assignment_repository import AssignmentRepository
from app.repositories.employee_repository import EmployeeRepository
from app.repositories.asset_repository import AssetRepository
from app.schemas.assignment import AssignmentCreate

ASSIGNMENT_CONFLICT_MESSAGE = (
    "Asset is already assigned or the assignment conflicts with existing data"
)


class AssignmentService:

    def __init__(self, db: Session):
        self.db = db

        self.assignment_repository = AssignmentRepository(db)
        self.employee_repository = EmployeeRepository(db)
        self.asset_repository = AssetRepository(db)

    def assign_asset(self, assignment_data: AssignmentCreate):

        # Creating the assignment and updating the asset status
        # commit together, or neither is saved
        with transaction(self.db, ASSIGNMENT_CONFLICT_MESSAGE):
            employee = self.employee_repository.get_by_id(
                assignment_data.employee_id
            )

            if not employee:
                raise NotFoundError("Employee not found")

            if not employee.is_active:
                raise ConflictError(
                    "Cannot assign an asset to an inactive employee"
                )

            asset = self.asset_repository.get_by_id(
                assignment_data.asset_id
            )

            if not asset:
                raise NotFoundError("Asset not found")

            if asset.status != AssetStatus.AVAILABLE:
                raise ConflictError(
                    f"Asset is not available. Current status: {asset.status}"
                )

            assignment = self.assignment_repository.create(
                assignment_data
            )

            self.asset_repository.update_status(asset, AssetStatus.ASSIGNED)

        self.db.refresh(assignment)
        return assignment

    def get_assignment(self, assignment_id: int):

        assignment = self.assignment_repository.get_by_id(
            assignment_id
        )

        if not assignment:
            raise NotFoundError("Assignment not found")

        return assignment

    def get_all_assignments(self):

        return self.assignment_repository.get_all()

    def get_employee_assignment_history(self, employee_id: int):

        employee = self.employee_repository.get_by_id(employee_id)

        if not employee:
            raise NotFoundError("Employee not found")

        return self.assignment_repository.get_by_employee_id(
            employee_id
        )

    def get_asset_assignment_history(self, asset_id: int):

        asset = self.asset_repository.get_by_id(asset_id)

        if not asset:
            raise NotFoundError("Asset not found")

        return self.assignment_repository.get_by_asset_id(
            asset_id
        )

    def return_asset(
        self,
        assignment_id: int,
        return_notes: str | None = None
    ):

        # Closing the assignment and freeing the asset
        # commit together, or neither is saved
        with transaction(self.db):
            assignment = self.assignment_repository.get_by_id(
                assignment_id
            )

            if not assignment:
                raise NotFoundError("Assignment not found")

            if assignment.returned_at is not None:
                raise ConflictError(
                    "This asset has already been returned"
                )

            asset = self.asset_repository.get_by_id(
                assignment.asset_id
            )

            if not asset:
                raise NotFoundError("Associated asset not found")

            assignment = self.assignment_repository.return_assignment(
                assignment,
                return_notes
            )

            self.asset_repository.update_status(asset, AssetStatus.AVAILABLE)

        self.db.refresh(assignment)
        return assignment

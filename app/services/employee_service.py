
from sqlalchemy.orm import Session

from app.core.exceptions import NotFoundError, ConflictError
from app.core.transaction import transaction
from app.repositories.assignment_repository import AssignmentRepository
from app.repositories.employee_repository import EmployeeRepository
from app.schemas.employee import EmployeeCreate, EmployeeUpdate

EMPLOYEE_EMAIL_CONFLICT_MESSAGE = "Employee email already exists"


class EmployeeService:

    def __init__(self, db: Session):
        self.db = db
        self.repository = EmployeeRepository(db)
        self.assignment_repository = AssignmentRepository(db)

    def create_employee(self, employee_data: EmployeeCreate):

        with transaction(self.db, EMPLOYEE_EMAIL_CONFLICT_MESSAGE):
            existing_employee = self.repository.get_by_email(
                employee_data.email
            )

            if existing_employee:
                raise ConflictError("An employee with this email already exists")

            employee = self.repository.create(employee_data)

        # Reload database-generated values (id, created_at)
        self.db.refresh(employee)
        return employee

    def get_employee(self, employee_id: int):

        employee = self.repository.get_by_id(employee_id)

        if not employee:
            raise NotFoundError("Employee not found")

        return employee

    def get_all_employees(self):

        return self.repository.get_all()

    def update_employee(
        self,
        employee_id: int,
        employee_data: EmployeeUpdate
    ):

        with transaction(self.db, EMPLOYEE_EMAIL_CONFLICT_MESSAGE):
            employee = self.repository.get_by_id(employee_id)

            if not employee:
                raise NotFoundError("Employee not found")

            existing_employee = self.repository.get_by_email(
                employee_data.email
            )

            if existing_employee and existing_employee.id != employee_id:
                raise ConflictError("This email is already used by another employee")

            employee = self.repository.update(employee, employee_data)

        self.db.refresh(employee)
        return employee

    def deactivate_employee(self, employee_id: int):

        with transaction(self.db):
            employee = self.repository.get_by_id(employee_id)

            if not employee:
                raise NotFoundError("Employee not found")

            if not employee.is_active:
                raise ConflictError("Employee is already deactivated")

            if self.assignment_repository.has_active_assignments(employee_id):
                raise ConflictError(
                    "Employee still has assigned assets; return them before deactivating"
                )

            employee = self.repository.deactivate(employee)

        self.db.refresh(employee)
        return employee

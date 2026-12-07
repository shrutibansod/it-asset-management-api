
from sqlalchemy.orm import Session

from app.models.employee import Employee
from app.schemas.employee import EmployeeCreate, EmployeeUpdate


class EmployeeRepository:

    def __init__(self, db: Session):
        self.db = db

    def create(self, employee_data: EmployeeCreate) -> Employee:
        employee = Employee(
            name=employee_data.name,
            email=employee_data.email,
            department=employee_data.department
        )

        self.db.add(employee)
        self.db.flush()

        return employee

    def get_by_id(self, employee_id: int) -> Employee | None:
        return self.db.query(Employee).filter(
            Employee.id == employee_id
        ).first()

    def get_by_email(self, email: str) -> Employee | None:
        return self.db.query(Employee).filter(
            Employee.email == email
        ).first()

    def get_all(self) -> list[Employee]:
        return self.db.query(Employee).order_by(
            Employee.id
        ).all()

    def update(
        self,
        employee: Employee,
        employee_data: EmployeeUpdate
    ) -> Employee:

        employee.name = employee_data.name
        employee.email = employee_data.email
        employee.department = employee_data.department

        self.db.flush()

        return employee

    def deactivate(self, employee: Employee) -> Employee:
        employee.is_active = False

        self.db.flush()

        return employee

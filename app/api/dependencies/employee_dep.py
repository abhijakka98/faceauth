from fastapi import Depends
from app.core.database import get_db
from app.api.repository.employee_repo import EmployeeRepository
from app.api.service.employee_service import EmployeeService

def get_employee_service(
    db = Depends(get_db)) -> EmployeeService:
    emp_repo = EmployeeRepository(db)
    return EmployeeService(emp_repo)
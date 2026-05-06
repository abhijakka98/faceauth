from fastapi import APIRouter, Depends, UploadFile, File, Form
from app.api.service.employee_service import EmployeeService
from app.api.dependencies.employee_dep import get_employee_service

router = APIRouter()

router = APIRouter(
    prefix="/employee",
    tags=["Employee"]   # 👈 TAG NAME
)
# ---------------------------
# REGISTER EMPLOYEE (store face)
# ---------------------------
@router.post("/register")
def register_employee(
    name: str = Form(...),
    file: UploadFile = File(...),
    service: EmployeeService = Depends(get_employee_service)
):
    return service.register_employee(name, file)


# ---------------------------
# VERIFY FACE (match employee)
# ---------------------------
@router.post("/verify")
def verify_employee(
    file: UploadFile = File(...),
    service: EmployeeService = Depends(get_employee_service)
):
    return service.verify_face(file)
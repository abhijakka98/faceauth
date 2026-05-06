from pydantic import BaseModel

class EmployeeBase(BaseModel):
    name: str

class EmployeeCreate(EmployeeBase):
    pass

class EmployeeResponse(BaseModel):
    employee_id: str
    employee_number: int
    name: str
    image_path: str
    image_hash: str
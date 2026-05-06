from pydantic import BaseModel

class Employee(BaseModel):
    employee_id: str
    employee_number: int
    name: str
    image_path: str
    image_hash: str
class EmployeeRepository:
    def __init__(self, db):
        self.collection = db["employees"]

    # ---------------------------
    # INSERT DATA
    # ---------------------------
    def insert(self, data):
        return self.collection.insert_one(data)

    # ---------------------------
    # GET LAST EMPLOYEE (for ID)
    # ---------------------------
    def get_last(self):
        return self.collection.find_one(sort=[("employee_number", -1)])

    # ---------------------------
    # GET ALL EMPLOYEES (for face matching)
    # ---------------------------
    def get_all(self):
        return list(self.collection.find())

    # ---------------------------
    # OPTIONAL: FIND BY EMPLOYEE ID
    # ---------------------------
    def find_by_employee_id(self, emp_id):
        return self.collection.find_one({"employee_id": emp_id})
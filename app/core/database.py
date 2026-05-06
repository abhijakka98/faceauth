from pymongo import MongoClient

# -------------------------
# MongoDB connection
# -------------------------
MONGO_URL = "mongodb://localhost:27017/"

client = MongoClient(MONGO_URL)

# -------------------------
# Database
# -------------------------
db = client["employee_db"]

# -------------------------
# Dependency (IMPORTANT)
# -------------------------
def get_db():
    return db
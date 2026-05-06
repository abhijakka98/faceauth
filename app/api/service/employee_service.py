import os
import numpy as np
import cv2
from deepface import DeepFace

FACE_DB = "faces_db"
os.makedirs(FACE_DB, exist_ok=True)

class EmployeeService:
    def __init__(self, repo):
        self.repo = repo
    # ---------------------------
    # REGISTER (save image + embedding)
    # ---------------------------
    def register_employee(self, name, file):

        # Read image
        file_bytes = np.frombuffer(file.file.read(), np.uint8)
        img = cv2.imdecode(file_bytes, cv2.IMREAD_COLOR)

        if img is None:
            return {"message": "Invalid image"}

        # Generate embedding first
        embedding = DeepFace.represent(
            img_path=img,
            model_name="ArcFace",
            detector_backend="opencv",
            enforce_detection=False
        )[0]["embedding"]

        embedding = np.array(embedding)

        # 🔍 CHECK IF FACE ALREADY EXISTS
        employees = list(self.repo.collection.find())

        for emp in employees:
            db_embedding = np.array(emp["embedding"])

            similarity = np.dot(embedding, db_embedding) / (
                np.linalg.norm(embedding) * np.linalg.norm(db_embedding)
            )

            # 🔥 threshold for same person
            if similarity > 0.75:
                return {
                    "message": "Employee already registered",
                    "employee_id": emp["employee_id"],
                    "similarity": float(similarity)
                }

        # If not found → create new employee
        last = self.repo.get_last()
        next_num = last["employee_number"] + 1 if last else 1
        emp_id = f"EMP{next_num:05d}"

        # Save image
        file_path = os.path.join(FACE_DB, f"{emp_id}.jpg")
        cv2.imwrite(file_path, img)

        data = {
            "employee_id": emp_id,
            "employee_number": next_num,
            "name": name,
            "image_path": file_path,
            "embedding": embedding.tolist()
        }

        self.repo.insert(data)

        return {
            "message": "Employee registered Successfully",
            "employee_id": emp_id
        }
    # ---------------------------
    # VERIFY (compare embeddings)
    # ---------------------------
    def verify_face(self, file):

        # Read image in memory (FAST)
        content = file.file.read()
        file_bytes = np.frombuffer(content, np.uint8)
        img = cv2.imdecode(file_bytes, cv2.IMREAD_COLOR)

        if img is None:
            return {"message": "Invalid image"}

        # Get embedding (no disk I/O)
        test_embedding = DeepFace.represent(
            img_path=img,
            model_name="ArcFace",
            enforce_detection=False
        )[0]["embedding"]

        test_embedding = np.array(test_embedding)

        # Load DB embeddings in batch
        employees = list(self.repo.collection.find())

        if not employees:
            return {"message": "No employees in database"}

        db_embeddings = np.array([emp["embedding"] for emp in employees])

        # Vectorized cosine similarity (FAST ⚡)
        test_norm = np.linalg.norm(test_embedding)
        db_norms = np.linalg.norm(db_embeddings, axis=1)

        similarities = np.dot(db_embeddings, test_embedding) / (db_norms * test_norm)

        # Best match
        best_idx = np.argmax(similarities)
        max_similarity = similarities[best_idx]
        best_match = employees[best_idx]

        # Threshold
        if max_similarity > 0.6:
            return {
                "match": True,
                "employee_id": best_match["employee_id"],
                "name": best_match["name"],
                "similarity": float(max_similarity),
                "image_path": best_match["image_path"],
                "message": "verified successfully"
            }

        return {"message": "employee not registered"}
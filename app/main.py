from fastapi import FastAPI
import os
from app.api.employee_api import router
from fastapi.middleware.cors import CORSMiddleware
# os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'
app = FastAPI()

app.include_router(router)


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # React dev server
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
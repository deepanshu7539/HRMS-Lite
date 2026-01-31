from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .database import engine, Base
from .routers.employees import router as employees_router
from .routers.attendance import router as attendance_router

# Database URL - replace with your MySQL credentials
DATABASE_URL = "sqlite:///./hrms_lite.db"

Base.metadata.create_all(bind=engine)

app = FastAPI(title="HRMS Lite API")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # React dev server
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(employees_router, prefix="/api/employees", tags=["employees"])
app.include_router(attendance_router, prefix="/api/attendance", tags=["attendance"])

@app.get("/")
def read_root():
    return {"message": "HRMS Lite API"}
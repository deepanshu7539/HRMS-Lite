from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import Attendance, Employee
from pydantic import BaseModel
from typing import List
from datetime import date

router = APIRouter()

class AttendanceCreate(BaseModel):
    employee_id: str
    date: date
    status: str  # Present or Absent

class AttendanceResponse(BaseModel):
    id: int
    employee_id: str
    date: date
    status: str

@router.post("/", response_model=AttendanceResponse)
def mark_attendance(attendance: AttendanceCreate, db: Session = Depends(get_db)):
    # Check if employee exists
    db_employee = db.query(Employee).filter(Employee.employee_id == attendance.employee_id).first()
    if not db_employee:
        raise HTTPException(status_code=404, detail="Employee not found")
    # Check if attendance already marked for that date
    db_attendance = db.query(Attendance).filter(
        Attendance.employee_id == attendance.employee_id,
        Attendance.date == attendance.date
    ).first()
    if db_attendance:
        raise HTTPException(status_code=400, detail="Attendance already marked for this date")
    db_attendance = Attendance(**attendance.dict())
    db.add(db_attendance)
    db.commit()
    db.refresh(db_attendance)
    return db_attendance

@router.get("/{employee_id}", response_model=List[AttendanceResponse])
def get_attendance(employee_id: str, db: Session = Depends(get_db)):
    attendances = db.query(Attendance).filter(Attendance.employee_id == employee_id).all()
    return attendances
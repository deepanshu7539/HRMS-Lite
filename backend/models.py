from sqlalchemy import Column, Integer, String, Date, Boolean
from .database import Base

class Employee(Base):
    __tablename__ = "employees"

    id = Column(Integer, primary_key=True, index=True)
    employee_id = Column(String(50), unique=True, index=True)
    full_name = Column(String(100))
    email = Column(String(100), unique=True)
    department = Column(String(100))

class Attendance(Base):
    __tablename__ = "attendance"

    id = Column(Integer, primary_key=True, index=True)
    employee_id = Column(String(50), index=True)
    date = Column(Date)
    status = Column(String(10))  # Present or Absent
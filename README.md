# HRMS Lite

A lightweight Human Resource Management System built with React frontend and FastAPI backend, using MySQL database.

## Features

- Employee Management: Add, view, and delete employees
- Attendance Management: Mark attendance and view records

## Tech Stack

- Frontend: React
- Backend: FastAPI
- Database: MySQL

## Setup

### Prerequisites

- Node.js
- Python 3.8+
- MySQL

### Backend Setup

1. Create a MySQL database named `hrms_lite`
2. Update `backend/database.py` with your MySQL credentials
3. Install dependencies:
   ```
   cd backend
   venv\Scripts\activate
   pip install -r requirements.txt
   ```
4. Run the server:
   ```
   uvicorn main:app --reload
   ```

### Frontend Setup

1. Install dependencies:
   ```
   cd frontend
   npm install
   ```
2. Start the development server:
   ```
   npm start
   ```



## API Endpoints

- GET /api/employees - Get all employees
- POST /api/employees - Add new employee
- DELETE /api/employees/{employee_id} - Delete employee
- POST /api/attendance - Mark attendance
- GET /api/attendance/{employee_id} - Get attendance for employee
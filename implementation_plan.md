# Implementation Plan - Student Analytics System

## Goal Description
Build a "Machine learning based intelligent system for academic and skill analytics for student career and scholarship prediction".
The system will serve four distinct user roles: Admin, Faculty, Student, and Placement Officer.
It will utilize Machine Learning to provide three key predictions:
1.  **At-Risk Detection**: Early warning for students likely to fail or drop out.
2.  **Career/Placement Prediction**: Predicting likely placement outcomes based on skills and grades.
3.  **Scholarship Eligibility**: Identifying candidates for scholarships.

## User Review Required
> [!IMPORTANT]
> **Tech Stack Selection**:
> - **Frontend**: React (Vite) + Tailwind CSS (for modern, responsive UI).
> - **Backend**: FastAPI (Python). Chosen because it natively supports Python AI/ML libraries and is high-performance.
> - **Database**: SQLite (for ease of local setup/demo). Can be easily switched to PostgreSQL later if needed.
> - **ML Engine**: Scikit-Learn (for the predictive models).

> [!NOTE]
> **Data Strategy**: Since we don't have historical university data, I will generate **synthetic data** to train the initial models so the system is functional for the demo.

## Proposed Changes

### Project Structure
Root Directory: `student_analytics_system/`

### 1. Backend (FastAPI)
#### [NEW] `backend/`
- `main.py`: Entry point for the application.
- `database.py`: DB connection and session management.
- `models.py`: SQLAlchemy database models (Users, AcademicRecords, Skills, etc.).
- `schemas.py`: Pydantic models for API validation.
- `auth.py`: JWT authentication logic.
- `ml_engine/`: Directory for ML logic.
    - `predictor.py`: Classes to handle loading models and making predictions.
    - `training.py`: Script to generate synthetic data and train the models.
- `routers/`: API route handlers.
    - `auth_routes.py`
    - `student_routes.py`
    - `faculty_routes.py`
    - `analytics_routes.py`

### 2. Frontend (React + Vite)
#### [NEW] `frontend/`
- Standard Vite + React structure.
- `src/components/`: Reusable UI components (Cards, Tables, Charts).
- `src/pages/`:
    - `Login.jsx`
    - `Dashboard/StudentDashboard.jsx`
    - `Dashboard/AdminDashboard.jsx`
    - `Dashboard/FacultyDashboard.jsx`
    - `Dashboard/PlacementDashboard.jsx`
- `src/api/`: Axios setup for backend communication.

### 3. Machine Learning Models
Three separate models (or a multi-output model) will be trained on synthetic data:
1.  **Risk Model**: Binary classification (Risk / Safe). Input: CGPA, Attendance, Backlogs.
2.  **Placement Model**: Multi-class classification (Product / Service / Core / None). Input: CGPA, Skills (coding, communication), Certifications.
3.  **Scholarship Model**: Binary classification (Eligible / Not Eligible). Input: Income, CGPA, Merit details.

## Verification Plan

### Automated Tests
- Run backend tests (Pytest) to verify API endpoints.
- Basic frontend rendering tests.

### Manual Verification
1.  **Register/Login** as a Student.
2.  **Input Data**: Enter grades and skills.
3.  **Verify Prediction**: Check if the dashboard shows the correct Risk/Placement predictions.
4.  **Admin View**: Login as admin and verify the aggregated data view.

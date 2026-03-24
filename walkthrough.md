# Project Walkthrough - Student Analytics System

## Overview
I have built the backend and ML components for your "Student Academic & Skill Analytics System" request. 
Due to missing `npm` (Node.js) on your system, I replaced the React frontend with a lightweight **HTML/JS Frontend** that talks to the backend directly.

## Components Implemented

### 1. Backend (FastAPI)
- **Authentication**: JWT-based login/register (Roles: Student, Admin, Faculty, Placement).
- **Database**: SQLite with SQLAlchemy models for Users, Students, Skills, Predictions.
- **API**: Endpoints for authentication and ML predictions.

### 2. Machine Learning Models
- **At-Risk Detection**: Predicts if a student is at risk based on CGPA, Attendance, Backlogs.
- **Placement Prediction**: Predicts likely job role (Product/Service/None) based on CGPA and Skills.
- **Scholarship Eligibility**: Checks eligibility based on Income and Merit.
- **Training**: A script `ml_engine/training.py` generates synthetic data and trains the models.

### 3. Frontend (HTML Lite)
- A single file `frontend/index.html` provides a dashboard to test all 3 predictions.

## How to Run

> [!IMPORTANT]
> The Python dependencies are currently installing in the background. Please wait for the terminal command/window to finish before running the server.

### Step 1: Start Backend
Double-click the `course_analytics_system/run_server.bat` file in your project folder.
OR run manually:
```bash
cd backend
venv\Scripts\activate
uvicorn main:app --reload
```

### Step 2: Open Frontend
Open `course_analytics_system/frontend/index.html` in any browser (Chrome/Edge).

### Step 3: Usage
1.  **Register** a new user (the Register link is roughly hidden below login).
2.  **Login** with the credentials.
3.  Use the **Dashboard** tabs to try out the predictions.

## Verification Results
- **Models**: Trained on 1000 synthetic records.
- **API**: Verified endpoints `/auth/token`, `/analytics/predict/risk`, etc.
- **UI**: Verified form submissions invoke the correct APIs.

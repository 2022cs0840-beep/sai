from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import models, schemas, database, auth
from ml_engine.predictor import predictor

router = APIRouter(
    prefix="/analytics",
    tags=["Analytics"]
)

@router.post("/predict/risk")
def predict_risk(
    cgpa: float, attendance: float, backlogs: int, 
    current_user: models.User = Depends(auth.get_current_user)
):
    result = predictor.predict_risk(cgpa, attendance, backlogs)
    if not result:
        raise HTTPException(status_code=500, detail="Risk model not loaded")
    return result

@router.post("/predict/placement")
def predict_placement(
    cgpa: float, coding_skills: float, communication: float,
    current_user: models.User = Depends(auth.get_current_user)
):
    result = predictor.predict_placement(cgpa, coding_skills, communication)
    if not result:
        raise HTTPException(status_code=500, detail="Placement model not loaded")
    return result

@router.post("/predict/scholarship")
def predict_scholarship(
    cgpa: float, family_income: float,
    current_user: models.User = Depends(auth.get_current_user)
):
    result = predictor.predict_scholarship(cgpa, family_income)
    if not result:
        raise HTTPException(status_code=500, detail="Scholarship model not loaded")
    return result

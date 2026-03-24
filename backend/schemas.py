from pydantic import BaseModel
from typing import List, Optional

class UserBase(BaseModel):
    username: str
    email: str
    role: str

class UserCreate(UserBase):
    password: str

class UserResponse(UserBase):
    id: int
    class Config:
        from_attributes = True

class StudentProfileBase(BaseModel):
    full_name: str
    roll_number: str
    branch: str
    current_year: int
    cgpa: float
    attendance_percentage: float
    backlogs: int
    family_income: float

class StudentProfileCreate(StudentProfileBase):
    pass

class StudentProfileResponse(StudentProfileBase):
    id: int
    user_id: int
    class Config:
        from_attributes = True

class SkillBase(BaseModel):
    skill_name: str
    proficiency: str
    is_certified: bool

class SkillCreate(SkillBase):
    pass

class PredictionResponse(BaseModel):
    prediction_type: str
    predicted_value: str
    confidence_score: float
    class Config:
        from_attributes = True

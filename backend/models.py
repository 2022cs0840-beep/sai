from sqlalchemy import Column, Integer, String, Float, ForeignKey, Boolean, Enum
from sqlalchemy.orm import relationship
import enum
from database import Base

class UserRole(str, enum.Enum):
    ADMIN = "admin"
    FACULTY = "faculty"
    STUDENT = "student"
    PLACEMENT = "placement"

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    email = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    role = Column(String)  # Stored as string, validated as Enum in Pydantic

    student_profile = relationship("StudentProfile", back_populates="user", uselist=False)

class StudentProfile(Base):
    __tablename__ = "student_profiles"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    full_name = Column(String)
    roll_number = Column(String, unique=True, index=True)
    branch = Column(String)
    current_year = Column(Integer)
    cgpa = Column(Float)
    attendance_percentage = Column(Float)
    backlogs = Column(Integer, default=0)
    family_income = Column(Float)
    
    user = relationship("User", back_populates="student_profile")
    skills = relationship("Skill", back_populates="student")
    predictions = relationship("Prediction", back_populates="student")

class Skill(Base):
    __tablename__ = "skills"

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("student_profiles.id"))
    skill_name = Column(String)
    proficiency = Column(String) # Beginner, Intermediate, Advanced
    is_certified = Column(Boolean, default=False)
    
    student = relationship("StudentProfile", back_populates="skills")

class Prediction(Base):
    __tablename__ = "predictions"

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("student_profiles.id"))
    prediction_type = Column(String) # RISK, CAREER, SCHOLARSHIP
    predicted_value = Column(String)
    confidence_score = Column(Float)
    timestamp = Column(String)

    student = relationship("StudentProfile", back_populates="predictions")

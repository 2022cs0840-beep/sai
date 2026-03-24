import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
import pickle
import os

# Create directory if not exists
current_dir = os.path.dirname(os.path.abspath(__file__))
# Back up one level from ml_engine to backend, then into models
models_dir = os.path.join(os.path.dirname(current_dir), "models")
os.makedirs(models_dir, exist_ok=True)

def generate_synthetic_data(n_samples=1000):
    np.random.seed(42)
    
    # Features
    cgpa = np.random.uniform(5.0, 10.0, n_samples)
    attendance = np.random.uniform(60, 100, n_samples)
    backlogs = np.random.choice([0, 1, 2, 3], size=n_samples, p=[0.7, 0.2, 0.08, 0.02])
    
    # Skills (0-10 scale)
    coding_skills = np.random.uniform(1, 10, n_samples)
    communication = np.random.uniform(1, 10, n_samples)
    projects = np.random.randint(0, 5, n_samples)
    
    # Family Income (in LPA)
    income = np.random.uniform(1, 20, n_samples)
    
    df = pd.DataFrame({
        'cgpa': cgpa,
        'attendance': attendance,
        'backlogs': backlogs,
        'coding_skills': coding_skills,
        'communication': communication,
        'projects': projects,
        'family_income': income
    })
    
    # Target 1: At Risk (If CGPA < 6.0 OR Attendance < 75 OR Backlogs > 2)
    df['risk'] = ((df['cgpa'] < 6.0) | (df['attendance'] < 75) | (df['backlogs'] > 1)).astype(int)
    
    # Target 2: Placement Status
    # Logic: High CGPA + High Skills -> Product; medium -> Service; Low -> None
    conditions = [
        (df['cgpa'] > 8.0) & (df['coding_skills'] > 7),
        (df['cgpa'] > 6.5) & (df['coding_skills'] > 4),
        (df['cgpa'] >= 0)
    ]
    choices = ['Product', 'Service', 'None']
    df['placement'] = np.select(conditions, choices, default='None')
    
    # Target 3: Scholarship Eligibility
    # Logic: Low Income + High Merit
    df['scholarship'] = ((df['family_income'] < 5.0) & (df['cgpa'] > 7.5)).astype(int)
    
    return df

def train_models():
    print("Generating data...")
    df = generate_synthetic_data()
    
    # 1. Risk Model
    X_risk = df[['cgpa', 'attendance', 'backlogs']]
    y_risk = df['risk']
    risk_model = RandomForestClassifier(n_estimators=100)
    risk_model.fit(X_risk, y_risk)
    pickle.dump(risk_model, open(os.path.join(models_dir, "risk_model.pkl"), "wb"))
    print("Risk model trained.")

    # 2. Placement Model
    X_place = df[['cgpa', 'coding_skills', 'communication']]
    y_place = df['placement']
    place_model = RandomForestClassifier(n_estimators=100)
    place_model.fit(X_place, y_place)
    pickle.dump(place_model, open(os.path.join(models_dir, "placement_model.pkl"), "wb"))
    print("Placement model trained.")
    
    # 3. Scholarship Model
    X_schol = df[['cgpa', 'family_income']]
    y_schol = df['scholarship']
    schol_model = LogisticRegression()
    schol_model.fit(X_schol, y_schol)
    pickle.dump(schol_model, open(os.path.join(models_dir, "scholarship_model.pkl"), "wb"))
    print("Scholarship model trained.")

if __name__ == "__main__":
    train_models()

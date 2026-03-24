import pickle
import os
import pandas as pd
import numpy as np

class Predictor:
    def __init__(self):
        self.risk_model = None
        self.placement_model = None
        self.scholarship_model = None
        self.load_models()

    def load_models(self):
        try:
            current_dir = os.path.dirname(os.path.abspath(__file__))
            models_dir = os.path.join(os.path.dirname(current_dir), "models")
                 
            self.risk_model = pickle.load(open(os.path.join(models_dir, "risk_model.pkl"), "rb"))
            self.placement_model = pickle.load(open(os.path.join(models_dir, "placement_model.pkl"), "rb"))
            self.scholarship_model = pickle.load(open(os.path.join(models_dir, "scholarship_model.pkl"), "rb"))
            print("Models loaded successfully.")
        except Exception as e:
            print(f"Error loading models: {e}")

    def predict_risk(self, cgpa, attendance, backlogs):
        if not self.risk_model: return None
        # Input format must match training: ['cgpa', 'attendance', 'backlogs']
        input_data = pd.DataFrame([[cgpa, attendance, backlogs]], columns=['cgpa', 'attendance', 'backlogs'])
        prediction = self.risk_model.predict(input_data)[0]
        prob = self.risk_model.predict_proba(input_data)[0][1] # Probability of being at risk (class 1)
        return {"is_at_risk": bool(prediction), "risk_probability": float(prob)}

    def predict_placement(self, cgpa, coding_skills, communication):
        if not self.placement_model: return None
        # ['cgpa', 'coding_skills', 'communication']
        input_data = pd.DataFrame([[cgpa, coding_skills, communication]], columns=['cgpa', 'coding_skills', 'communication'])
        prediction = self.placement_model.predict(input_data)[0]
        return {"predicted_role": prediction}

    def predict_scholarship(self, cgpa, income):
        if not self.scholarship_model: return None
        # ['cgpa', 'family_income']
        input_data = pd.DataFrame([[cgpa, income]], columns=['cgpa', 'family_income'])
        prediction = self.scholarship_model.predict(input_data)[0]
        return {"is_eligible": bool(prediction)}

predictor = Predictor()

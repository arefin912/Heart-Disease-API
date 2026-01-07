# app/schemas.py

from pydantic import BaseModel
from typing import List

# Input schema for /predict
class HeartInput(BaseModel):
    age: int
    sex: int
    chest_pain_type: int
    resting_bp: int
    cholesterol: int
    fasting_blood_sugar: int
    resting_ecg: int
    max_heart_rate: int
    exercise_angina: int
    oldpeak: float
    slope: int
    ca: int
    thal: int
# Output schema for /predict
class PredictionOutput(BaseModel):
    predicted_class: str

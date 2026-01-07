# app/main.py
from fastapi import FastAPI
from app.schemas import HeartInput, PredictionOutput
import joblib
import numpy as np

# Load the model once at startup
model = joblib.load("model/heart_disease_model.joblib")


# Heart disease class names for readability
class_names = ['False', 'True']


# Create FastAPI app
app = FastAPI(
    title="Heart Disease Predictor API",
    description="API for predicting heart disease using FastAPI",
    version="1.0"
)


@app.get("/health")
def health_check():
    """Health check endpoint"""
    return {"status": "API is running"}


@app.get("/info")
def model_info():
    """Basic model info"""
    return {
        "model_type": "RandomForestClassifier",
        "classes": class_names
    }


@app.post("/predict", response_model=PredictionOutput)
def predict_heart_disease(data: HeartInput):
    """Make prediction from input features"""
    features = np.array([[data.age, data.sex, data.chest_pain_type, data.resting_bp, data.cholesterol, data.fasting_blood_sugar, data.resting_ecg, data.max_heart_rate, data.exercise_angina, data.oldpeak, data.slope, data.ca, data.thal]])
    prediction = model.predict(features)[0]
    predicted_class = class_names[prediction]
    return {"predicted_class": predicted_class}


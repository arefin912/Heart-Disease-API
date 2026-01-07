Heart Disease Prediction API (FastAPI + ML + Docker)

A production-ready machine learning API built with FastAPI that predicts the likelihood of heart disease based on patient health metrics.
The trained scikit-learn model is serialized using joblib and served via a RESTful API.
The project also includes Docker support for easy deployment and portability.

🌟 Features

❤️ Heart Disease Prediction using a trained ML model

🤖 Scikit-learn + Joblib model loading

⚡ FastAPI for high-performance REST APIs

📦 Dockerized Deployment

🔒 Pydantic Validation for request/response schemas

📄 Auto-generated API Docs (Swagger & ReDoc)

🧪 Easy local testing and deployment

🛠 Tech Stack

Python 3.9+

FastAPI

Uvicorn

Scikit-learn

Pandas & NumPy

Joblib

Docker

📁 Project Structure
heart-disease-api/
├── app/
│   ├── main.py              # FastAPI application
│   ├── schemas.py           # Pydantic request/response models
├── model/
│   ├── heart_model.py       # Model training script
│   └── heart_disease_model.joblib   # Trained ML model
├── Dockerfile               # Docker configuration
├── requirements.txt         # Python dependencies
├── README.md                # Project documentation
└── .gitignore

🚀 Quick Start (Local)
Prerequisites

Python 3.9+

pip

Git

1️⃣ Clone the Repository
git clone https://github.com/arefin912/heart-disease-api.git
cd heart-disease-api

2️⃣ Create & Activate Virtual Environment
# macOS / Linux
python -m venv heart_env
source heart_env/bin/activate

# Windows
python -m venv heart_env
heart_env\Scripts\activate

3️⃣ Install Dependencies
pip install -r requirements.txt

4️⃣ Train the Model (if not already trained)
python model/train_model.py


This will generate:

model/heart_model.joblib

5️⃣ Run the FastAPI Server
uvicorn app.main:app --reload

6️⃣ Open in Browser

API Root → http://127.0.0.1:8000

Swagger UI → http://127.0.0.1:8000/docs

ReDoc → http://127.0.0.1:8000/redoc

📖 API Endpoints
🔍 Health Check
Method	Endpoint	Description
GET	/health	API health check
❤️ Heart Disease Prediction
Method	Endpoint	Description
POST	/predict	Predict heart disease risk
Request Body (JSON)
{
  "age": 52,
  "sex": 1,
  "cp": 0,
  "trestbps": 130,
  "chol": 240,
  "fbs": 0,
  "restecg": 1,
  "thalach": 150,
  "exang": 0,
  "oldpeak": 1.2,
  "slope": 2,
  "ca": 0,
  "thal": 2
}

Response
{
  "prediction": "True"
}

🧠 Model Details

Algorithm: Machine Learning Classifier (e.g., Random Forest)

Dataset: UCI Heart Disease Dataset

Target Classes:

0 → No Heart Disease

1 → Heart Disease

Model Storage: joblib

Input: Clinical and diagnostic patient data

🐳 Docker Deployment
Build Docker Image
docker build -t heart-disease-api .

Run Docker Container
docker run -p 8000:8000 heart-disease-api

Access API (Docker)

http://localhost:8000/docs

✔️ No Python installation needed
✔️ Works on any machine with Docker

📦 Dependencies

fastapi

uvicorn

scikit-learn

pandas

numpy

joblib

pydantic

🧪 Development Notes

Update schemas in app/schemas.py if features change

Retrain model after dataset updates

Always regenerate heart_model.joblib after model changes

🤝 Contributing

Fork the repository

Create a feature branch

Commit changes

Push and open a Pull Request

📝 License

This project is licensed under the MIT License.

👤 Author

Md Shams Arefin
AI & ML Enthusiast | FastAPI | Docker
GitHub: https://github.com/arefin912

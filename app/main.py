from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import pickle
import pandas as pd
import os
app = FastAPI()

# Load model


BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

with open(os.path.join(BASE_DIR, "models", "model.pkl"), "rb") as f:
    model = pickle.load(f)

with open(os.path.join(BASE_DIR, "models", "columns.pkl"), "rb") as f:
    columns = pickle.load(f)

@app.get("/")
def home():
    return {"message": "Loan Default Predictor API running 🚀"}


@app.post("/predict")
def predict(data: dict):
    try:
        df = pd.DataFrame([data])

        df = pd.get_dummies(df)
        df = df.reindex(columns=columns, fill_value=0)

        prob = model.predict_proba(df)[0][1]
        prediction = int(prob > 0.35)

        return {
            "default_probability": round(float(prob), 3),
            "prediction": prediction,
            "risk_level": "HIGH" if prediction == 1 else "LOW"
        }

    except Exception as e:
        return {"error": str(e)}
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
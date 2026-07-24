from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import joblib
import pandas as pd

# Load model
model = joblib.load("disease_prediction_model.pkl")

# Create FastAPI app
app = FastAPI()


@app.get("/")
def home():
    return {
        "message": "FastAPI web application for vitamin deficiency prediction."
    }


class Input(BaseModel):
    age: int
    gender: int
    bmi: float

    smoking_status: str
    alcohol_consumption: str
    exercise_level: str

    diet_type: str
    sun_exposure: str
    income_level: str
    latitude_region: str

    vitamin_a_percent_rda: float
    vitamin_c_percent_rda: float
    vitamin_d_percent_rda: float
    vitamin_e_percent_rda: float
    vitamin_b12_percent_rda: float
    folate_percent_rda: float
    calcium_percent_rda: float
    iron_percent_rda: float
    hemoglobin_g_dl: float
    serum_vitamin_d_ng_ml: float
    serum_vitamin_b12_pg_ml: float
    serum_folate_ng_ml: float

    has_night_blindness: int
    has_fatigue: int
    has_bleeding_gums: int
    has_bone_pain: int
    has_muscle_weakness: int
    has_numbness_tingling: int
    has_memory_problems: int
    has_pale_skin: int


@app.post("/predict")
def predict(data: Input):
    try:
        # Convert input to DataFrame
        df = pd.DataFrame([data.model_dump()])

        # Predict
        prediction = model.predict(df)[0]

        return {
            "prediction": str(prediction)
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )
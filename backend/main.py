from fastapi import FastAPI
from pydantic import BaseModel
from backend.predictor import CropPredictor

app = FastAPI(title="Crop Recommendation API")

predictor = CropPredictor()

class CropInput(BaseModel):
    N: float
    P: float
    K: float
    temperature: float
    humidity: float
    ph: float
    rainfall: float

@app.get("/health")
def health():
    return {"status": "running"}

@app.post("/predict")
def predict(data: CropInput):
    results, time_ms = predictor.predict(
        data.N, data.P, data.K,
        data.temperature, data.humidity,
        data.ph, data.rainfall
    )

    return {
        "success": True,
        "top_predictions": results,
        "processing_time_ms": round(time_ms, 2)
    }

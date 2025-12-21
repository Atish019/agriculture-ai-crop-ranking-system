from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from backend.predictor import CropPredictor

app = FastAPI(title="Crop Recommendation API")

# 🔴 CLEAR NAME – NO CONFLICT
model_predictor = CropPredictor()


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
    return {
        "status": "running",
        "accuracy": model_predictor.accuracy
    }


@app.post("/predict")
def predict_api(data: CropInput):
    try:
        results, time_ms = model_predictor.predict(data.model_dump())
        return {
            "success": True,
            "predictions": results,
            "processing_time_ms": round(time_ms, 2)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

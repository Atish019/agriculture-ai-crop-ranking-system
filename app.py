from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from backend.main import app as api_app

app = FastAPI(title="Crop Recommendation System")

app.mount("/api", api_app)
app.mount("/", StaticFiles(directory="frontend", html=True), name="frontend")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=7860)

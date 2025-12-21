from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from backend.main import app as backend_app

app = FastAPI(title="Crop Recommendation System")

app.mount("/api", backend_app)
app.mount("/", StaticFiles(directory="frontend", html=True), name="frontend")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

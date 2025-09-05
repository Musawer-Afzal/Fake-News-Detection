from fastapi import FastAPI
from .inference import predict

app = FastAPI(title="Fake News Detection API")

@app.get("/")
def root():
    return {"message": "Fake News Detection API is running!"}

@app.post("/predict/")
def get_prediction(text: str, model: str = "rf"):
    result = predict(text, model)
    return {
        "model": model,
        "prediction": "FAKE" if result == 1 else "REAL"
    }
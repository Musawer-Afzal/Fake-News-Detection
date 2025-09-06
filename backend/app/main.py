from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from .inference import predict

app = FastAPI(title="Fake News Detection API")

# CORS setup so frontend (3000) can talk to backend (8080)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # React dev server
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Request body model
class NewsRequest(BaseModel):
    text: str
    model:str = "rf"


@app.get("/")
def root():
    return {"message": "Fake News Detection API is running!"}

@app.post("/predict/")
def get_prediction(req: NewsRequest):
    print("Received request:", req.dict())
    result = predict(req.text, req.model)
    return {
        "model": req.model,
        "prediction": "FAKE" if result == 1 else "REAL"
    }
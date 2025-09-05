import joblib
from .preprocessing import preprocess_text
import os

# Load vectorizer & models
BASE_DIR = os.path.dirname(__file__)
MODELS_DIR = os.path.join(BASE_DIR, "models")

vectorizer = joblib.load(os.path.join(MODELS_DIR, "vectorizer.pkl"))
rf_model = joblib.load(os.path.join(MODELS_DIR, "rf_model.pkl"))
nb_model = joblib.load(os.path.join(MODELS_DIR, "nb_classifier.pkl"))

def predict(text: str, model: str = "rf") -> int:
    cleaned = preprocess_text(text)
    X = vectorizer.transform([cleaned])

    if model == "nb":
        pred = nb_model.predict(X)[0]
    else:
        pred = rf_model.predict(X)[0]

    return int(pred)
import joblib
import pandas as pd
from pathlib import Path

from src.feature_extraction import extract_features


# Project root directory
BASE_DIR = Path(__file__).resolve().parent.parent


# Load trained model
MODEL_PATH = BASE_DIR / "model" / "phishing_model.pkl"

model = joblib.load(MODEL_PATH)


def predict_url(url):

    # Extract features from URL
    features = extract_features(url)

    # Convert features into DataFrame
    X = pd.DataFrame([features])

    # Predict class
    prediction = model.predict(X)[0]

    # Get phishing probability
    probability = model.predict_proba(X)[0][1]

    if prediction == 1:
        result = "PHISHING"
    else:
        result = "SAFE"

    return result, probability
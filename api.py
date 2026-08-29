from flask import Flask, request, jsonify
from flask_cors import CORS

from src.predict import predict_url

app = Flask(__name__)
CORS(app)


@app.route("/")
def home():
    return jsonify({
        "message": "AI Phishing Detection API is running!"
    })


@app.route("/predict", methods=["POST"])
def predict():

    data = request.get_json()

    if not data or "url" not in data:
        return jsonify({
            "error": "URL is required"
        }), 400

    url = data["url"]

    try:
        result, probability = predict_url(url)

        return jsonify({
            "url": url,
            "prediction": result,
            "phishing_probability": round(probability, 4),
            "phishing_percentage": round(probability * 100, 2)
        })

    except Exception as e:
        return jsonify({
            "error": str(e)
        }), 500
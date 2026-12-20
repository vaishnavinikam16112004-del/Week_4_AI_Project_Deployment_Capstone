from flask import Flask, request, jsonify, render_template
import joblib
import pandas as pd
from pathlib import Path

app = Flask(__name__)
MODEL_PATH = Path("models/house_price_model.joblib")
model = joblib.load(MODEL_PATH) if MODEL_PATH.exists() else None

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    if model is None:
        return jsonify({"error": "Model not found. Run train_model.py first."}), 500
    try:
        payload = request.get_json(silent=True) or request.form
        features = {
            "area_sqft": float(payload["area_sqft"]),
            "bedrooms": int(payload["bedrooms"]),
            "bathrooms": int(payload["bathrooms"]),
            "age_years": float(payload["age_years"]),
            "location": str(payload["location"])
        }
        df = pd.DataFrame([features])
        prediction = float(model.predict(df)[0])
        result = {"predicted_price_lakh": round(prediction, 2)}
        if request.is_json:
            return jsonify(result)
        return render_template("index.html", prediction=result["predicted_price_lakh"])
    except (KeyError, ValueError, TypeError) as exc:
        return jsonify({"error": f"Invalid or missing input: {exc}"}), 400

@app.route("/health")
def health():
    return jsonify({"status": "ok", "model_loaded": model is not None})

if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000)

from flask import Flask, request, jsonify
from flask_cors import CORS
from tensorflow.keras.models import load_model
from PIL import Image
import numpy as np
import os

from utils.preprocess import preprocess_image

app = Flask(__name__)
CORS(app)


MODEL_PATH = os.path.join("model", "early_caries_mobilenet.h5")

model = load_model(MODEL_PATH)

@app.route("/", methods=["GET"])
def home():
    return jsonify({"message": "Early Caries Detection API Running"})

@app.route("/predict", methods=["POST"])
def predict():
    if "image" not in request.files:
        return jsonify({"error": "No image uploaded"}), 400

    file = request.files["image"]
    image = Image.open(file).convert("RGB")

    x = preprocess_image(image)

    pred = model.predict(x)[0][0]

    if pred < 0.5:
        result = "Caries Detected"
        confidence = (1 - pred) * 100
    else:
        result = "Healthy"
        confidence = pred * 100

    return jsonify({
        "prediction": result,
        "confidence": round(float(confidence), 2)
    })

if __name__ == "__main__":
    app.run(debug=True, port=5000)

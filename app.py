"""
Password Strength Classifier - Web App
Loads the trained model (model.pkl) and serves an HTML/CSS frontend.

Run:  python app.py   then open http://127.0.0.1:5000
"""
import pickle

from flask import Flask, jsonify, render_template, request

app = Flask(__name__)

# 1) Read the .pkl file once when the app starts
with open("model.pkl", "rb") as f:
    model = pickle.load(f)

LABELS = {0: "Weak", 1: "Medium", 2: "Strong"}


def extract_features(password):
    """Turn a password into the 8 numbers the model was trained on.

    IMPORTANT: the order and meaning must match your Colab notebook exactly.
    Compare this with the feature code in Colab and fix any difference.
    """
    length = len(password)
    uppercase = sum(c.isupper() for c in password)
    lowercase = sum(c.islower() for c in password)
    digits = sum(c.isdigit() for c in password)
    special = length - uppercase - lowercase - digits

    # How many of the 4 character types are used (1 to 4)
    char_types = sum(x > 0 for x in (uppercase, lowercase, digits, special))
    # Number of different characters
    unique_chars = len(set(password))
    # Yes/No feature (0 or 1) - CHECK this against your Colab notebook
    only_digits = 1 if password.isdigit() else 0

    return [length, uppercase, lowercase, digits, special,
            char_types, unique_chars, only_digits]


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    password = request.get_json().get("password", "")
    if not password:
        return jsonify({"error": "Please enter a password."}), 400

    # 2) Extract features  3) Send to the .pkl model  4) Get result
    features = extract_features(password)
    prediction = int(model.predict([features])[0])
    confidence = float(max(model.predict_proba([features])[0])) * 100

    names = ["Length", "Uppercase", "Lowercase", "Digits", "Special"]
    # 5) Send result back to the page
    return jsonify({
        "strength": LABELS[prediction],
        "confidence": round(confidence, 1),
        "features": dict(zip(names, features[:5])),
    })


if __name__ == "__main__":
    app.run(debug=True)

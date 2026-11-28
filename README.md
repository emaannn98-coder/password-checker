# Password Strength Classifier (Machine Learning)

Classifies a password as **Weak**, **Medium** or **Strong** using a Random Forest model trained in Google Colab on the Kaggle Password Strength dataset, served through a Flask web app with an HTML/CSS frontend.

## Project structure

```
password-app/
├── app.py              # Flask backend: loads model.pkl, extracts features, predicts
├── model.pkl           # Trained Random Forest model (from Colab)
├── requirements.txt
├── templates/
│   └── index.html      # Frontend form
└── static/
    └── style.css       # Styling
```

## How it works

1. User enters a password in the form.
2. Features are extracted: length, uppercase, lowercase, digits, special characters (plus character-type count, unique characters and a yes/no flag).
3. Features are sent to the `.pkl` model.
4. The model returns 0, 1 or 2.
5. The page displays Weak / Medium / Strong.

## Run it (VS Code)

```bash
python -m venv venv
venv\Scripts\activate          # Windows  (Mac/Linux: source venv/bin/activate)
pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000 in your browser.

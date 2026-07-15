from flask import Flask, render_template, request
import joblib
from feature import extract_features

app = Flask(__name__)

# ML model load
model = joblib.load("model.pkl")

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    if request.method == "POST":
        url = request.form["url"]
        features = extract_features(url)
        prediction = model.predict([features])[0]
        result = "⚠️ Phishing URL Detected!" if prediction == 1 else "✅ Legit URL"
    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)

import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib
from feature import extract_features

# CSV dataset load karo
data = pd.read_csv("phishing_dataset.csv")

# URL ko features me convert karo
X = data['url'].apply(extract_features).tolist()
y = data['label']

# ML model
model = RandomForestClassifier(n_estimators=50)
model.fit(X, y)

# Model save karo
joblib.dump(model, "model.pkl")

print("Model trained and saved!")

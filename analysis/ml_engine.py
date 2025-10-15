import numpy as np
from sklearn.ensemble import IsolationForest

# Basic placeholder model
model = IsolationForest(contamination=0.05)
trained = False
X_data = []

def detect_anomalies(log):
    global trained
    features = extract_features(log)
    X_data.append(features)
    if len(X_data) > 50 and not trained:
        model.fit(X_data)
        trained = True
    if trained:
        result = model.predict([features])
        return result[0] == -1
    return False

def extract_features(log):
    # Convert log into numeric vector (very basic)
    length = len(log.get("log", ""))
    src = hash(log.get("source", "")) % 1000
    return [length, src]

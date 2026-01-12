import pandas as pd
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import MinMaxScaler
import joblib

# -----------------------------
# LOAD NORMAL DATA
# -----------------------------
data = pd.read_csv("normal_behavior.csv")

# -----------------------------
# SCALE FEATURES
# -----------------------------
scaler = MinMaxScaler()
scaled_data = scaler.fit_transform(data)

# -----------------------------
# TRAIN MODEL
# -----------------------------
model = IsolationForest(
    n_estimators=100,
    contamination=0.1,
    random_state=42
)

model.fit(scaled_data)

# -----------------------------
# SAVE MODEL + SCALER
# -----------------------------
joblib.dump(model, "behavior_model.pkl")
joblib.dump(scaler, "scaler.pkl")

print("Model and scaler saved")

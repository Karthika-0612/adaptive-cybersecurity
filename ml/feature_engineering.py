import pandas as pd
from sklearn.preprocessing import LabelEncoder, MinMaxScaler

# Load logs
data = pd.read_csv("../data/logs.csv")

print("Raw Logs:")
print(data)

# -----------------------------
# HANDLE MISSING VALUES
# -----------------------------
data["actions_count"] = data["actions_count"].fillna(0)
data["session_duration"] = data["session_duration"].fillna(0)

# -----------------------------
# ENCODE DEVICE
# -----------------------------
device_encoder = LabelEncoder()
data["device_encoded"] = device_encoder.fit_transform(data["device"])

# -----------------------------
# ENCODE LOCATION
# -----------------------------
location_encoder = LabelEncoder()
data["location_encoded"] = location_encoder.fit_transform(data["location"])

# -----------------------------
# SELECT ML FEATURES
# -----------------------------
features = data[
    ["login_hour", "actions_count", "session_duration", "device_encoded", "location_encoded"]
]

# -----------------------------
# NORMALIZE FEATURES
# -----------------------------
scaler = MinMaxScaler()
normalized = scaler.fit_transform(features)

processed_data = pd.DataFrame(
    normalized,
    columns=[
        "login_hour",
        "actions_count",
        "session_duration",
        "device_encoded",
        "location_encoded"
    ]
)

# -----------------------------
# SAVE OUTPUT
# -----------------------------
processed_data.to_csv("processed_data.csv", index=False)

print("\nProcessed ML-ready data:")
print(processed_data)
print("\nSaved as ml/processed_data.csv")

import pandas as pd
import joblib

# -----------------------------
# LOAD MODEL & DATA
# -----------------------------
model = joblib.load("behavior_model.pkl")
data = pd.read_csv("processed_data.csv")

# -----------------------------
# GET ANOMALY SCORES
# -----------------------------
scores = model.decision_function(data)

results = data.copy()
results["anomaly_score"] = scores

# -----------------------------
# DEFINE THRESHOLDS
# -----------------------------
def classify_risk(score):
    if score < -0.25:
        return "HIGH RISK"
    elif score < 0:
        return "SUSPICIOUS"
    else:
        return "NORMAL"

results["risk_level"] = results["anomaly_score"].apply(classify_risk)

print("\nAnomaly Detection Results:")
print(results)

# Save results
results.to_csv("anomaly_results.csv", index=False)
print("\nSaved as anomaly_results.csv")

import pandas as pd
import joblib
from sklearn.ensemble import IsolationForest

df = pd.read_csv("training_buffer.csv")

if len(df) < 200:
    print("Not enough data to retrain")
    exit()

model = IsolationForest(
    n_estimators=200,
    contamination=0.03,
    random_state=42
)

model.fit(df)

joblib.dump(model, "behavior_model.pkl")
print("Model retrained successfully")

import pandas as pd
import os

LOG_FILE = "../data/logs.csv"

def log_behavior(user_id, login_time, device, location, actions_count, session_duration):
    data = {
        "user_id": user_id,
        "login_time": login_time.hour,
        "device": device,
        "location": location,
        "actions_count": actions_count,
        "session_duration": session_duration
    }

    df = pd.DataFrame([data])

    if not os.path.exists(LOG_FILE):
        df.to_csv(LOG_FILE, index=False)
    else:
        df.to_csv(LOG_FILE, mode="a", header=False, index=False)

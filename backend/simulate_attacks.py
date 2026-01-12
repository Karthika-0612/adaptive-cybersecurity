import requests
import time

API_URL = "http://127.0.0.1:8000/user-action"

# -----------------------------
# ATTACK SCENARIOS
# -----------------------------
attacks = [
    {
        "name": "Midnight Login",
        "data": {
            "user_id": "U777",
            "action": "login",
            "login_hour": 2,
            "actions_count": 1,
            "session_duration": 30,
            "device_encoded": 1,
            "location_encoded": 0
        }
    },
    {
        "name": "New Device + Location",
        "data": {
            "user_id": "U777",
            "action": "view",
            "login_hour": 14,
            "actions_count": 2,
            "session_duration": 60,
            "device_encoded": 4,
            "location_encoded": 5
        }
    },
    {
        "name": "Massive Downloads",
        "data": {
            "user_id": "U777",
            "action": "download",
            "login_hour": 11,
            "actions_count": 100,
            "session_duration": 600,
            "device_encoded": 1,
            "location_encoded": 0
        }
    },
    {
        "name": "Very Long Session",
        "data": {
            "user_id": "U777",
            "action": "update",
            "login_hour": 10,
            "actions_count": 5,
            "session_duration": 3000,
            "device_encoded": 1,
            "location_encoded": 0
        }
    }
]

# -----------------------------
# RUN ATTACKS
# -----------------------------
for attack in attacks:
    print(f"\nSimulating: {attack['name']}")
    response = requests.post(API_URL, json=attack["data"])
    print("Response:", response.json())
    time.sleep(1)

# attack_simulator.py

from security_engine import evaluate_behavior
from datetime import datetime

def simulate_attack():
    events = []

    attacker = "INSIDER_007"

    for i in range(5):
        features = {
            "login_hour": 2,
            "actions_count": 25 + i,
            "session_duration": 1800,
            "device_encoded": 99,
            "location_encoded": i
        }

        result = evaluate_behavior(
            user_id=attacker,
            features=features,
            action="download"
        )

        events.append({
            "timestamp": datetime.utcnow().isoformat(),
            "user_id": attacker,
            "action": "download",
            "decision": result["decision"],
            "score": result["score"],
            "reasons": result["reasons"]
        })

    return events

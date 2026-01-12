# risk_engine.py
import random

def calculate_risk(user_id: str, action: str) -> float:
    """
    Simulated risk score (0.0 → 1.0)
    """
    if action == "download":
        return round(random.uniform(0.4, 0.95), 2)

    if action == "login":
        return round(random.uniform(0.2, 0.7), 2)

    return round(random.uniform(0.1, 0.5), 2)

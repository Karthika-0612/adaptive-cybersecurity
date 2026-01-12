# data_store.py
from datetime import datetime

EVENTS = []

def log_event(user_id, action, decision, score, reasons):
    EVENTS.append({
        "time": datetime.now().strftime("%m/%d/%Y, %I:%M:%S %p"),
        "user_id": user_id,
        "action": action,
        "decision": decision,
        "score": score,
        "reasons": reasons
    })

# =================================================
# Adaptive Cybersecurity Engine — Main API
# =================================================

# -----------------------------
# ENVIRONMENT
# -----------------------------
from dotenv import load_dotenv
import os

load_dotenv()

APP_NAME = os.getenv("APP_NAME", "Adaptive Cybersecurity Engine")
LOG_FILE = os.getenv("LOG_PATH", "security_logs.csv")

# Ensure log directory exists
log_dir = os.path.dirname(LOG_FILE)
if log_dir and not os.path.exists(log_dir):
    os.makedirs(log_dir)

# -----------------------------
# IMPORTS
# -----------------------------
from fastapi import FastAPI
from fastapi.responses import FileResponse, JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from datetime import datetime
import pandas as pd
import json

from security_engine import evaluate_behavior

# -----------------------------
# APP INIT (🔥 MUST BE FIRST)
# -----------------------------
app = FastAPI(title=APP_NAME)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/static", StaticFiles(directory="static"), name="static")

# -----------------------------
# LOG FILE INIT
# -----------------------------
if not os.path.exists(LOG_FILE):
    pd.DataFrame(columns=[
        "timestamp",
        "user_id",
        "action",
        "risk_score",
        "status",
        "reasons"
    ]).to_csv(LOG_FILE, index=False)

# -----------------------------
# DASHBOARD
# -----------------------------
@app.get("/")
def dashboard():
    return FileResponse("static/dashboard.html")

# -----------------------------
# REQUEST MODEL
# -----------------------------
class ActionRequest(BaseModel):
    user_id: str
    action: str
    device_encoded: int
    location_encoded: int

# -----------------------------
# ACTION NORMALIZATION
# -----------------------------
def normalize_action(action: str) -> str:
    return (
        action
        .replace("_attempt", "")
        .replace("exfiltration", "download")
        .replace("api_spam", "download")
        .lower()
    )

# -----------------------------
# USER ACTION API (CORE)
# -----------------------------
@app.post("/user-action")
def user_action(data: ActionRequest):

    action = normalize_action(data.action)

    result = evaluate_behavior(
        user_id=data.user_id,
        action=action,
        device=data.device_encoded,
        location=data.location_encoded
    )

    pd.DataFrame([{
        "timestamp": datetime.utcnow().isoformat(),
        "user_id": data.user_id,
        "action": action,
        "risk_score": result["score"],
        "status": result["decision"],
        "reasons": json.dumps(result["reasons"])
    }]).to_csv(LOG_FILE, mode="a", header=False, index=False)

    if result["decision"] == "BLOCK":
        return JSONResponse(status_code=403, content=result)

    return result

# -----------------------------
# DASHBOARD DATA
# -----------------------------
@app.get("/dashboard-data")
def dashboard_data():
    df = pd.read_csv(LOG_FILE)
    df["status"] = df["status"].str.upper()

    return {
        "total_requests": len(df),
        "allowed": int((df["status"] == "ALLOW").sum()),
        "warning": int((df["status"] == "WARN").sum()),
        "blocked": int((df["status"] == "BLOCK").sum()),
        "avg_risk": round(df["risk_score"].mean(), 2) if len(df) else 0,
        "recent_events": df.tail(20).to_dict(orient="records")
    }

# -----------------------------
# INCIDENT VIEW
# -----------------------------
@app.get("/incident/{user_id}")
def incident_history(user_id: str):
    df = pd.read_csv(LOG_FILE)
    return df[df["user_id"] == user_id].tail(10).to_dict(orient="records")

# -----------------------------
# SIMULATED ATTACK
# -----------------------------
@app.post("/simulate-attack")
def simulate_attack():
    demo_actions = [
        ("login", 1, 10),
        ("download", 1, 11),
        ("download", 1, 12),
        ("download", 2, 13),
    ]

    for action, device, location in demo_actions:
        evaluate_behavior(
            user_id="attacker_demo",
            action=action,
            device=device,
            location=location
        )

    return {"status": "Attack simulation executed"}

# -----------------------------
# EXPORT REPORT
# -----------------------------
@app.get("/export-report")
def export_report():
    if not os.path.exists(LOG_FILE):
        return JSONResponse(status_code=404, content={"error": "No report found"})

    return FileResponse(
        path=LOG_FILE,
        filename="security_report.csv",
        media_type="text/csv"
    )

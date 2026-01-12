# ==========================================================
# Adaptive Cybersecurity Engine — 5 Tier Hybrid AI System
# ==========================================================

from dotenv import load_dotenv
import os
import time
import math
import joblib
import numpy as np
from collections import Counter
from sklearn.ensemble import IsolationForest

# ----------------------------------------------------------
# ENV CONFIG
# ----------------------------------------------------------
load_dotenv()

WARN_THRESHOLD = float(os.getenv("WARN_THRESHOLD", 0.6))
BLOCK_THRESHOLD = float(os.getenv("BLOCK_THRESHOLD", 0.8))
MAX_WARNINGS = int(os.getenv("MAX_WARNINGS", 3))

SESSION_TIMEOUT = 600  # 10 minutes

# ----------------------------------------------------------
# GLOBAL STATE (IN-MEMORY SOC CONTEXT)
# ----------------------------------------------------------
USER_SESSIONS = {}
USER_RISK_HISTORY = {}
USER_LOCATIONS = {}
USER_WARNINGS = {}
BLOCKED_USERS = set()

# ----------------------------------------------------------
# ML MODEL (Tier-4)
# ----------------------------------------------------------
MODEL_PATH = "behavior_model.pkl"

try:
    model = joblib.load(MODEL_PATH)
except:
    X = np.random.normal(0, 1, (500, 6))
    model = IsolationForest(contamination=0.08, random_state=42)
    model.fit(X)
    joblib.dump(model, MODEL_PATH)

# ----------------------------------------------------------
# SESSION MANAGEMENT (Tier-2)
# ----------------------------------------------------------
def get_session(user_id):
    now = time.time()

    session = USER_SESSIONS.setdefault(user_id, {
        "start": now,
        "last": now,
        "actions": [],
        "count": 0
    })

    if now - session["last"] > SESSION_TIMEOUT:
        session.update({
            "start": now,
            "actions": [],
            "count": 0
        })

    session["last"] = now
    return session

# ----------------------------------------------------------
# FEATURE ENGINEERING (Tier-4)
# ----------------------------------------------------------
def action_entropy(actions):
    if not actions:
        return 0.0
    counts = Counter(actions)
    total = len(actions)
    return round(-sum((c / total) * math.log2(c / total) for c in counts.values()), 3)

def geo_velocity(user_id, location):
    now = time.time()

    if user_id not in USER_LOCATIONS:
        USER_LOCATIONS[user_id] = (location, now)
        return 0.0, None

    last_loc, last_time = USER_LOCATIONS[user_id]
    USER_LOCATIONS[user_id] = (location, now)

    if last_loc != location and (now - last_time) < 300:
        return 0.25, "Impossible travel detected"

    return 0.0, None

# ----------------------------------------------------------
# SEQUENCE ANALYSIS (Tier-3)
# ----------------------------------------------------------
def sequence_score(actions):
    score = 0.0
    reasons = []

    if len(actions) >= 2 and actions[-2:] == ["login", "download"]:
        score += 0.25
        reasons.append("Immediate download after login")

    if actions.count("download") >= 3:
        score += 0.35
        reasons.append("Repeated downloads in short session")

    return score, reasons

# ----------------------------------------------------------
# CORE ENGINE (ALL 5 TIERS)
# ----------------------------------------------------------
def evaluate_behavior(user_id, action, device, location):

    # -------- Tier-5: Hard Block --------
    if user_id in BLOCKED_USERS:
        return {
            "decision": "BLOCK",
            "score": 1.0,
            "reasons": ["User isolated by Tier-5 enforcement"]
        }

    USER_WARNINGS.setdefault(user_id, 0)

    session = get_session(user_id)
    session["count"] += 1
    session["actions"].append(action)
    session["actions"] = session["actions"][-10:]

    score = 0.0
    reasons = []

    # -------- Tier-1: Rules --------
    if action == "download" and session["count"] >= 3:
        score += 0.25
        reasons.append("Rapid sensitive actions")

    # -------- Tier-3: Sequence --------
    seq_score, seq_reasons = sequence_score(session["actions"])
    score += seq_score
    reasons.extend(seq_reasons)

    # -------- Tier-4: Geo --------
    geo_score, geo_reason = geo_velocity(user_id, location)
    score += geo_score
    if geo_reason:
        reasons.append(geo_reason)

    # -------- Tier-4: ML --------
    entropy = action_entropy(session["actions"])

    X = np.array([[
        float(session["count"]),
        float(time.time() - session["start"]),
        float(device),
        float(location),
        entropy,
        geo_score
    ]])

    ml_score = float(-model.score_samples(X)[0])
    if ml_score > 0.65:
        score += 0.3
        reasons.append("ML anomaly detected")

    # -------- Tier-2: Risk History --------
    USER_RISK_HISTORY[user_id] = USER_RISK_HISTORY.get(user_id, 0) * 0.6 + score
    score = round(min(score + USER_RISK_HISTORY[user_id], 1.0), 2)

    # --------------------------------------------------
    # 🔐 CRITICAL FIX — WARN BEFORE BLOCK
    # --------------------------------------------------
    if score >= BLOCK_THRESHOLD and USER_WARNINGS[user_id] == 0:
        score = WARN_THRESHOLD + 0.01

    # -------- Tier-5: Enforcement --------
    if score >= BLOCK_THRESHOLD and USER_WARNINGS[user_id] >= 1:
        BLOCKED_USERS.add(user_id)
        decision = "BLOCK"

    elif score >= WARN_THRESHOLD:
        USER_WARNINGS[user_id] += 1
        decision = "WARN"

        if USER_WARNINGS[user_id] >= MAX_WARNINGS:
            BLOCKED_USERS.add(user_id)
            decision = "BLOCK"

    else:
        decision = "ALLOW"

    if not reasons:
        reasons = ["Behavior consistent with learned baseline"]

    return {
        "decision": decision,
        "score": score,
        "reasons": reasons
    }

print("WARN_THRESHOLD:", WARN_THRESHOLD)
print("BLOCK_THRESHOLD:", BLOCK_THRESHOLD)

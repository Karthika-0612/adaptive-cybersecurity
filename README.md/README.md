🛡️ Adaptive Cybersecurity Engine
AI-Driven 5-Tier Behavioral Threat Detection System

An advanced adaptive cybersecurity system that continuously evaluates user behavior using rules, session context, sequence analysis, machine learning, and autonomous enforcement to prevent insider threats, account misuse, and anomalous activity in real time.

🚀 Key Highlights

🔐 5-Tier Hybrid Security Architecture

🤖 Machine Learning–based anomaly detection

📊 Live SOC Dashboard

⚠️ Graduated enforcement (ALLOW → WARN → BLOCK)

🧪 Attack simulation engine

📁 CSV-based security reports

🔧 Configurable thresholds via .env

🧠 5-Tier Security Architecture
Tier Name Description
Tier 1 Rule Engine Detects suspicious actions using static rules
Tier 2 Session & History Tracks session behavior and historical risk
Tier 3 Sequence Analysis Detects abnormal action sequences
Tier 4 ML Engine Isolation Forest detects anomalies
Tier 5 Enforcement Applies ALLOW / WARN / BLOCK decisions
🔄 Decision Logic
Risk Score Decision
< WARN_THRESHOLD ✅ ALLOW
≥ WARN_THRESHOLD ⚠️ WARN
≥ BLOCK_THRESHOLD ⛔ BLOCK

⚠️ Repeated WARNs automatically escalate to BLOCK.

📁 Project Structure
adaptive-cybersecurity-engine/
│
├── main.py
├── security_engine.py
├── requirements.txt
├── README.md
├── .gitignore
├── .env.example
│
├── models/
│ └── behavior_model.pkl
│
├── logs/
│ └── security_logs.csv
│
├── static/
│ └── dashboard.html

🛠️ Technologies Used

Backend: FastAPI

ML: Scikit-learn (Isolation Forest)

Data Handling: Pandas, NumPy

Dashboard: HTML + JS

Environment Management: python-dotenv

Server: Uvicorn

⚙️ Setup Instructions
1️⃣ Clone the Repository
git clone <your-repo-url>
cd adaptive-cybersecurity-engine

2️⃣ Install Dependencies
pip install -r requirements.txt

3️⃣ Create Environment File

Create .env (DO NOT commit this file):

APP_NAME=Adaptive Cybersecurity Engine
ENV=development

WARN_THRESHOLD=0.55
BLOCK_THRESHOLD=0.85
MAX_WARNINGS=3

LOG_PATH=logs/security_logs.csv
MODEL_PATH=models/behavior_model.pkl

4️⃣ Run the Application
uvicorn main:app --reload

5️⃣ Open Dashboard
http://127.0.0.1:8000

📡 API Endpoints
▶️ Evaluate User Action
POST /user-action

Sample Request

{
"user_id": "user_101",
"action": "download",
"device_encoded": 1,
"location_encoded": 100
}

Sample Response

{
"decision": "WARN",
"score": 0.72,
"reasons": [
"Immediate download after login",
"Repeated sensitive actions"
]
}

▶️ Dashboard Metrics
GET /dashboard-data

Returns real-time SOC analytics.

▶️ Export Security Report
GET /export-report

Downloads CSV containing all security events.

▶️ Simulate Attack
POST /simulate-attack

Automatically triggers high-risk behavior sequences.

⚠️ WARN Action Examples

These actions typically trigger WARN before BLOCK:

Login → Download → Download

Multiple downloads in one session

Rapid sensitive actions

Unusual behavior but below block threshold

🔐 Security Notes

.env, logs, and ML model files are excluded from GitHub

Thresholds can be adjusted without code changes

In-memory enforcement prevents repeated attacks

📈 Use Cases

Insider threat detection

Zero-trust access enforcement

SOC training simulation

Adaptive access control systems

Academic cybersecurity projects

🏁 Final Status

✅ Fully functional
✅ GitHub ready
✅ Industry-aligned architecture
✅ Configurable & extensible

📌 Author

Adaptive Cybersecurity Engine
Developed for advanced behavioral security research and real-time threat prevention.

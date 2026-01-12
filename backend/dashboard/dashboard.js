// ===============================
// LOAD DASHBOARD DATA
// ===============================
async function loadDashboard() {
  try {
    const res = await fetch("http://localhost:8000/dashboard");
    const data = await res.json();

    drawRiskChart(data.recent_events);
    drawDistribution(data);
    drawTopUsers(data.recent_events);
    fillTable(data.recent_events);
    updateThreatBanner(data);
  } catch (err) {
    console.error("Dashboard failed to load:", err);
  }
}

loadDashboard();

// ===============================
// RISK SCORE OVER TIME
// ===============================
function drawRiskChart(events) {
  const ctx = document.getElementById("riskChart");

  const scores = events.map((e) => e.score);

  new Chart(ctx, {
    type: "line",
    data: {
      labels: scores.map((_, i) => `Event ${i + 1}`),
      datasets: [
        {
          label: "Risk Score Over Time",
          data: scores,
          borderColor: "#f85149",
          fill: false,
        },
      ],
    },
  });
}

// ===============================
// NORMAL vs ABNORMAL DISTRIBUTION
// ===============================
function drawDistribution(data) {
  const ctx = document.getElementById("distributionChart");

  new Chart(ctx, {
    type: "pie",
    data: {
      labels: ["Allowed", "Warned", "Blocked"],
      datasets: [
        {
          data: [data.allowed || 0, data.warning || 0, data.blocked || 0],
          backgroundColor: ["#238636", "#d29922", "#f85149"],
        },
      ],
    },
  });
}

// ===============================
// TOP RISKY USERS
// ===============================
function drawTopUsers(events) {
  const riskMap = {};

  events.forEach((e) => {
    riskMap[e.user_id] = (riskMap[e.user_id] || 0) + e.score;
  });

  const users = Object.keys(riskMap);
  const risks = Object.values(riskMap);

  new Chart(document.getElementById("userChart"), {
    type: "bar",
    data: {
      labels: users,
      datasets: [
        {
          label: "User Risk Index",
          data: risks,
          backgroundColor: "#58a6ff",
        },
      ],
    },
  });
}

// ===============================
// INCIDENT TABLE + DRILL DOWN
// ===============================
function fillTable(events) {
  const tbody = document.querySelector("#incidentTable tbody");
  tbody.innerHTML = "";

  events.forEach((event) => {
    const row = document.createElement("tr");

    row.innerHTML = `
      <td>${event.user_id}</td>
      <td>${event.decision}</td>
      <td>${event.score}</td>
      <td><button>View</button></td>
    `;

    row.querySelector("button").onclick = () => showModal(event);
    tbody.appendChild(row);
  });
}

function showModal(event) {
  document.getElementById("modal").style.display = "block";
  document.getElementById("modalData").textContent = JSON.stringify(
    event,
    null,
    2
  );
}

document.getElementById("close").onclick = () => {
  document.getElementById("modal").style.display = "none";
};

// ===============================
// SIMULATED THREAT INTELLIGENCE
// ===============================
function updateThreatBanner(data) {
  const banner = document.getElementById("threatBanner");

  if (data.blocked > 3 || data.avg_risk > 0.8) {
    banner.textContent = "Threat Level: HIGH (Simulated Intel Feed)";
    banner.style.background = "#f85149";
  } else {
    banner.textContent = "Threat Level: NORMAL";
    banner.style.background = "#238636";
  }
}

function simulateAttack() {
  fetch("/simulate-attack", { method: "POST" }).then(() => {
    alert("Attack simulation triggered!");
    loadDashboard();
  });
}

fetch("/dashboard-data", {
  headers: { "X-USER": "admin" },
});

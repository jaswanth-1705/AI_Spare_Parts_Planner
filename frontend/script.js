const API = "http://127.0.0.1:5000";

// Chart instances
let demandChart = null;
let failureChart = null;

// Store API data for filtering
let inventoryData = [];
let machineSparePartsData = [];

// ==========================================
// 1. COMMON FUNCTIONS
// ==========================================

function escapeHTML(value) {
  return String(value ?? "")
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;")
    .replaceAll("'", "&#039;");
}

async function fetchAPI(endpoint) {
  const response = await fetch(`${API}${endpoint}`);

  if (!response.ok) {
    throw new Error(`API Error: ${response.status} - ${endpoint}`);
  }

  return await response.json();
}

function showTableError(tableId, message) {
  const table = document.getElementById(tableId);

  if (table) {
    table.innerHTML = `
            <tr>
                <td colspan="12">
                    ${escapeHTML(message)}
                </td>
            </tr>
        `;
  }
}

function getStatusClass(level) {
  const value = String(level ?? "").toLowerCase();

  if (value.includes("high")) return "status-high";

  if (value.includes("medium")) return "status-medium";

  if (value.includes("reorder")) return "status-reorder";

  if (value.includes("sufficient")) return "status-sufficient";

  return "status-low";
}

function statusBadge(level) {
  return `
        <span class="status ${getStatusClass(level)}">
            ${escapeHTML(level || "Unknown")}
        </span>
    `;
}

// ==========================================
// 2. DASHBOARD OVERVIEW
// ==========================================

async function loadDashboard() {
  try {
    const data = await fetchAPI("/api/dashboard");

    document.getElementById("totalParts").textContent = data.total_parts ?? 0;

    document.getElementById("totalMachines").textContent =
      data.total_machines ?? 0;

    document.getElementById("lowStock").textContent = data.low_stock_items ?? 0;

    document.getElementById("maintenanceRecords").textContent =
      data.maintenance_records ?? 0;
  } catch (error) {
    console.error("Dashboard error:", error);
  }
}

// ==========================================
// 3. INVENTORY MANAGEMENT
// ==========================================

async function loadInventory() {
  try {
    inventoryData = await fetchAPI("/api/inventory");

    displayInventory(inventoryData);
  } catch (error) {
    console.error("Inventory error:", error);

    showTableError("inventoryTable", "Unable to load inventory.");
  }
}

function displayInventory(data) {
  const table = document.getElementById("inventoryTable");

  table.innerHTML = "";

  if (data.length === 0) {
    table.innerHTML = `
            <tr>
                <td colspan="7">No spare parts found.</td>
            </tr>
        `;

    return;
  }

  data.forEach((part) => {
    table.innerHTML += `
            <tr>
                <td>${escapeHTML(part.part_id)}</td>
                <td>${escapeHTML(part.part_name)}</td>
                <td>${escapeHTML(part.category)}</td>
                <td>${escapeHTML(part.available_stock)}</td>
                <td>₹${escapeHTML(part.unit_price)}</td>
                <td>${escapeHTML(part.monthly_usage)}</td>
                <td>${escapeHTML(part.lead_time_days)} days</td>
            </tr>
        `;
  });
}

function filterInventory() {
  const search = document.getElementById("inventorySearch").value.toLowerCase();

  const category = document.getElementById("categoryFilter").value;

  const filteredData = inventoryData.filter((part) => {
    const matchesName = String(part.part_name ?? "")
      .toLowerCase()
      .includes(search);

    const matchesCategory = category === "All" || part.category === category;

    return matchesName && matchesCategory;
  });

  displayInventory(filteredData);
}

// ==========================================
// 4. DEMAND PREDICTION
// ==========================================

async function loadDemand() {
  try {
    const data = await fetchAPI("/api/demand");

    const table = document.getElementById("demandTable");

    table.innerHTML = "";

    data.forEach((item) => {
      table.innerHTML += `
                <tr>
                    <td>${escapeHTML(item.part_id)}</td>
                    <td>${escapeHTML(item.predicted_demand)}</td>
                </tr>
            `;
    });

    if (data.length === 0) {
      table.innerHTML = `
                <tr>
                    <td colspan="2">No demand data available.</td>
                </tr>
            `;
    }

    createDemandChart(data);
  } catch (error) {
    console.error("Demand prediction error:", error);

    showTableError("demandTable", "Unable to load demand predictions.");
  }
}

function createDemandChart(data) {
  const canvas = document.getElementById("demandChart");

  if (!canvas) return;

  if (demandChart) {
    demandChart.destroy();
  }

  demandChart = new Chart(canvas, {
    type: "bar",

    data: {
      labels: data.map((item) => item.part_id),

      datasets: [
        {
          label: "Predicted Demand",

          data: data.map((item) => Number(item.predicted_demand) || 0),

          backgroundColor: "#3b82f6",

          borderRadius: 5,
        },
      ],
    },

    options: {
      responsive: true,

      scales: {
        y: {
          beginAtZero: true,
        },
      },
    },
  });
}

// ==========================================
// 5. MACHINE FAILURE RISK
// ==========================================

async function loadMachineRisk() {
  try {
    const data = await fetchAPI("/api/failure-risk");

    const table = document.getElementById("machineTable");

    table.innerHTML = "";

    data.forEach((machine) => {
      const risk = Number(machine.failure_risk) || 0;

      table.innerHTML += `
                <tr>
                    <td>${escapeHTML(machine.machine_id)}</td>
                    <td>${escapeHTML(machine.machine_name)}</td>
                    <td>${risk.toFixed(1)}%</td>
                    <td>${statusBadge(machine.risk_level)}</td>
                </tr>
            `;
    });

    createFailureChart(data);
  } catch (error) {
    console.error("Machine risk error:", error);

    showTableError("machineTable", "Unable to load machine risk data.");
  }
}

function createFailureChart(data) {
  const canvas = document.getElementById("failureChart");

  if (!canvas) return;

  if (failureChart) {
    failureChart.destroy();
  }

  failureChart = new Chart(canvas, {
    type: "bar",

    data: {
      labels: data.map((item) => item.machine_id),

      datasets: [
        {
          label: "Failure Risk (%)",

          data: data.map((item) => Number(item.failure_risk) || 0),

          backgroundColor: "#ef4444",

          borderRadius: 5,
        },
      ],
    },

    options: {
      responsive: true,

      scales: {
        y: {
          beginAtZero: true,
          max: 100,
        },
      },
    },
  });
}

// ==========================================
// 6. MAINTENANCE PRIORITY
// ==========================================

async function loadPriority() {
  try {
    const data = await fetchAPI("/api/maintenance-priority");

    const table = document.getElementById("priorityTable");

    table.innerHTML = "";

    data.forEach((machine) => {
      const score =
        machine.priority_score ?? machine.priority ?? machine.score ?? 0;

      const level =
        machine.priority_level ??
        machine.urgency ??
        machine.priority_status ??
        "Unknown";

      table.innerHTML += `
                <tr>
                    <td>${escapeHTML(machine.machine_id)}</td>
                    <td>${escapeHTML(machine.machine_name)}</td>
                    <td>${escapeHTML(score)}</td>
                    <td>${statusBadge(level)}</td>
                </tr>
            `;
    });
  } catch (error) {
    console.error("Maintenance priority error:", error);

    showTableError("priorityTable", "Unable to load maintenance priorities.");
  }
}

// ==========================================
// 7. REORDER RECOMMENDATIONS
// ==========================================

async function loadReorderRecommendations() {
  try {
    const data = await fetchAPI("/api/reorder-recommendations");

    const table = document.getElementById("reorderTable");

    table.innerHTML = "";

    data.forEach((item) => {
      const partName = item.part_name ?? item.name ?? "Unknown";

      const stock = item.available_stock ?? item.current_stock ?? 0;

      const reorderPoint = item.reorder_point ?? 0;

      const targetStock = item.target_stock ?? 0;

      const orderQuantity =
        item.suggested_order_quantity ?? item.order_quantity ?? 0;

      const stockStatus =
        item.stock_status ??
        item.status ??
        (Number(orderQuantity) > 0 ? "Reorder Required" : "Sufficient Stock");

      table.innerHTML += `
                <tr>
                    <td>${escapeHTML(partName)}</td>
                    <td>${escapeHTML(stock)}</td>
                    <td>${escapeHTML(reorderPoint)}</td>
                    <td>${escapeHTML(targetStock)}</td>
                    <td>${escapeHTML(orderQuantity)}</td>
                    <td>${statusBadge(stockStatus)}</td>
                </tr>
            `;
    });
  } catch (error) {
    console.error("Reorder error:", error);

    showTableError("reorderTable", "Unable to load reorder recommendations.");
  }
}

// ==========================================
// 8. MAINTENANCE EXPLANATIONS
// ==========================================

async function loadMaintenanceExplanations() {
  try {
    const data = await fetchAPI("/api/maintenance-explanations");

    const table = document.getElementById("explanationTable");

    table.innerHTML = "";

    data.forEach((item) => {
      const machineName = item.machine_name ?? item.machine_id ?? "Unknown";

      const risk = Number(item.failure_risk) || 0;

      const urgency = item.urgency ?? item.risk_level ?? "Unknown";

      const recommendation =
        item.recommendation ?? "No recommendation available";

      const explanation = Array.isArray(item.explanation)
        ? item.explanation.join("; ")
        : Array.isArray(item.reasons)
          ? item.reasons.join("; ")
          : (item.explanation ?? "No explanation available");

      table.innerHTML += `
                <tr>
                    <td>${escapeHTML(machineName)}</td>
                    <td>${risk.toFixed(1)}%</td>
                    <td>${statusBadge(urgency)}</td>
                    <td>${escapeHTML(recommendation)}</td>
                    <td>${escapeHTML(explanation)}</td>
                </tr>
            `;
    });
  } catch (error) {
    console.error("Maintenance explanation error:", error);

    showTableError(
      "explanationTable",
      "Unable to load maintenance explanations.",
    );
  }
}

// ==========================================
// 9. MACHINE-WISE SPARE PARTS
// ==========================================

async function loadMachineSpareParts() {
  try {
    machineSparePartsData = await fetchAPI("/api/machine-spare-parts");

    displayMachineSpareParts(machineSparePartsData);
  } catch (error) {
    console.error("Machine spare parts error:", error);

    showTableError(
      "machineSparePartsTable",
      "Unable to load machine-wise spare parts data.",
    );
  }
}

function displayMachineSpareParts(data) {
  const table = document.getElementById("machineSparePartsTable");

  table.innerHTML = "";

  if (data.length === 0) {
    table.innerHTML = `
            <tr>
                <td colspan="9">No machines found.</td>
            </tr>
        `;

    return;
  }

  data.forEach((item) => {
    const risk = Number(item.failure_risk) || 0;

    table.innerHTML += `
            <tr>

                <td>
                    ${escapeHTML(item.machine_name)}
                    <br>
                    <small>${escapeHTML(item.machine_id)}</small>
                </td>

                <td>${risk.toFixed(1)}%</td>

                <td>${statusBadge(item.risk_level)}</td>

                <td>${escapeHTML(item.part_name)}</td>

                <td>${escapeHTML(item.available_stock)}</td>

                <td>${escapeHTML(item.monthly_usage)}</td>

                <td>${escapeHTML(item.reorder_point)}</td>

                <td>${escapeHTML(item.suggested_order_quantity)}</td>

                <td>${statusBadge(item.stock_status)}</td>

            </tr>
        `;
  });
}

function filterMachineSpareParts() {
  const search = document.getElementById("machineSearch").value.toLowerCase();

  const risk = document.getElementById("riskFilter").value.toLowerCase();

  const filteredData = machineSparePartsData.filter((item) => {
    const machineName = String(item.machine_name ?? "").toLowerCase();

    const machineId = String(item.machine_id ?? "").toLowerCase();

    const matchesMachine =
      machineName.includes(search) || machineId.includes(search);

    const matchesRisk =
      risk === "all" || String(item.risk_level ?? "").toLowerCase() === risk;

    return matchesMachine && matchesRisk;
  });

  displayMachineSpareParts(filteredData);
}

// ==========================================
// 10. EVENT LISTENERS
// ==========================================

function setupEventListeners() {
  const inventorySearch = document.getElementById("inventorySearch");

  const categoryFilter = document.getElementById("categoryFilter");

  const machineSearch = document.getElementById("machineSearch");

  const riskFilter = document.getElementById("riskFilter");

  if (inventorySearch) {
    inventorySearch.addEventListener("input", filterInventory);
  }

  if (categoryFilter) {
    categoryFilter.addEventListener("change", filterInventory);
  }

  if (machineSearch) {
    machineSearch.addEventListener("input", filterMachineSpareParts);
  }

  if (riskFilter) {
    riskFilter.addEventListener("change", filterMachineSpareParts);
  }
}

// ==========================================
// 11. AI SPARE PARTS CHATBOT
// ==========================================

function addChatMessage(message, sender) {
  const chatMessages = document.getElementById("chatMessages");

  const messageDiv = document.createElement("div");

  messageDiv.className =
    sender === "user"
      ? "chat-message user-message"
      : "chat-message assistant-message";

  const label = document.createElement("div");

  label.className = "message-label";

  label.textContent = sender === "user" ? "You" : "Assistant";

  const content = document.createElement("div");

  content.className = "message-content";

  content.textContent = message;

  messageDiv.appendChild(label);

  messageDiv.appendChild(content);

  chatMessages.appendChild(messageDiv);

  chatMessages.scrollTop = chatMessages.scrollHeight;
}

async function sendChatMessage(event) {
  event.preventDefault();

  const chatInput = document.getElementById("chatInput");

  const sendButton = document.getElementById("chatSendButton");

  const chatStatus = document.getElementById("chatStatus");

  const question = chatInput.value.trim();

  if (!question) {
    return;
  }

  addChatMessage(question, "user");

  chatInput.value = "";

  sendButton.disabled = true;

  sendButton.textContent = "Sending...";

  chatStatus.textContent = "Assistant is processing your question...";

  try {
    const response = await fetch(`${API}/api/ai-assistant`, {
      method: "POST",

      headers: {
        "Content-Type": "application/json",
      },

      body: JSON.stringify({
        question: question,
      }),
    });

    const data = await response.json();

    if (!response.ok) {
      throw new Error(data.error || "Unable to process your question.");
    }

    addChatMessage(data.answer, "assistant");

    chatStatus.textContent =
      data.mode === "mock" ? "Connected | Mock Assistant Mode" : "Connected";
  } catch (error) {
    console.error("Chatbot error:", error);

    addChatMessage(
      "Sorry, I couldn't process your question. Please check whether the Flask backend is running.",
      "assistant",
    );

    chatStatus.textContent = "Connection error.";
  } finally {
    sendButton.disabled = false;

    sendButton.textContent = "Send";

    chatInput.focus();
  }
}

function setupChatbot() {
  const chatForm = document.getElementById("chatForm");

  if (chatForm) {
    chatForm.addEventListener("submit", sendChatMessage);
  }
}

// ==========================================
// 12. INITIALIZE DASHBOARD
// ==========================================

async function initializeDashboard() {
  setupEventListeners();

  setupChatbot();

  await Promise.all([
    loadDashboard(),

    loadInventory(),

    loadDemand(),

    loadMachineRisk(),

    loadPriority(),

    loadReorderRecommendations(),

    loadMaintenanceExplanations(),

    loadMachineSpareParts(),
  ]);

  console.log("AI Spare Parts Planner initialized successfully.");
}

// Start dashboard after HTML loads
document.addEventListener("DOMContentLoaded", initializeDashboard);

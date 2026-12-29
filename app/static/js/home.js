function setPill(id, ok, label) {
  const el = document.getElementById(id);
  el.textContent = label;
  el.className = "pill " + (ok ? "ok" : "bad");
}

async function checkHealth() {
  try {
    const res = await fetch("/api/health");
    const data = await res.json();
    setPill("app-status", true, "running");
    setPill("db-status", data.database === "ok", data.database === "ok" ? "connected" : "not connected");
    if (data.cafe) document.getElementById("cafe-name").textContent = data.cafe;
    document.getElementById("detail").textContent = data.detail || "";
  } catch (err) {
    setPill("app-status", false, "down");
    setPill("db-status", false, "unknown");
  }
}

checkHealth();

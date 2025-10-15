
// Notification API
async function loadNotifications(params={}) {
  const q = new URLSearchParams(params).toString();
  const res = await fetch(`${API_BASE}/notification/list${q ? "?" + q : ""}`);
  return res.json();
}

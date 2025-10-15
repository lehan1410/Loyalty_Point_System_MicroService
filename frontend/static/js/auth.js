
// Basic auth flows
async function login(username, password) {
  const res = await fetch(`${API_BASE}/user/login`, {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({username, password})
  });
  return res.json();
}

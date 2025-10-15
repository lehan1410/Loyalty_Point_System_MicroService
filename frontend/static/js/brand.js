
async function listBrandCampaigns() {
  const res = await fetch(`${API_BASE}/campaign/list`);
  return res.json();
}


document.addEventListener("DOMContentLoaded", async () => {
  try {
    const data = await loadNotifications({role:"mall"});
    console.log("Mall notifications:", data);
  } catch (e) { console.error(e); }
});

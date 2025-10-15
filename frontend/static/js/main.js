
// Shared helpers & auto API base
window.API_BASE = window.location.origin + "/api";
document.addEventListener("click", (e) => {
  const btn = e.target.closest("#notificationBtn");
  const drop = document.querySelector("#notificationDropdown");
  if (btn && drop) drop.classList.toggle("hidden");
});

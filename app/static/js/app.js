function toggleTheme() {
  const html = document.documentElement;
  const current = html.getAttribute("data-bs-theme") || "dark";
  const next = current === "dark" ? "light" : "dark";
  html.setAttribute("data-bs-theme", next);
  localStorage.setItem("etl_theme", next);
}

(function initTheme() {
  const saved = localStorage.getItem("etl_theme");
  if (saved) document.documentElement.setAttribute("data-bs-theme", saved);
})();

(function sidebarToggle() {
  const btn = document.getElementById("sidebarToggle");
  const side = document.getElementById("sidebar");
  if (!btn || !side) return;
  btn.addEventListener("click", () => side.classList.toggle("collapsed"));
})();

(function globalSearchFilter() {
  const input = document.getElementById("globalSearch");
  if (!input) return;
  input.addEventListener("input", () => {
    const q = input.value.toLowerCase().trim();
    document.querySelectorAll("[data-search]").forEach((el) => {
      el.style.display = el.dataset.search.includes(q) ? "" : "none";
    });
  });
})();

function showToast(message, level = "info") {
  const area = document.getElementById("toastArea");
  if (!area) return;
  const el = document.createElement("div");
  el.className = "toast align-items-center text-bg-" + level + " border-0";
  el.role = "alert";
  el.innerHTML = '<div class="d-flex"><div class="toast-body">' + message + '</div><button type="button" class="btn-close btn-close-white me-2 m-auto" data-bs-dismiss="toast"></button></div>';
  area.appendChild(el);
  const toast = new bootstrap.Toast(el, { delay: 2600 });
  toast.show();
}

(function notifyPulse() {
  const n = document.getElementById("notifyBtn");
  if (!n) return;
  n.addEventListener("click", () => showToast("Live notifier connected. Spark events streaming.", "primary"));
})();

function animateCounters() {
  document.querySelectorAll("[data-counter]").forEach((el) => {
    const target = Number(el.dataset.counter || 0);
    let n = 0;
    const step = Math.max(1, Math.floor(target / 30));
    const t = setInterval(() => {
      n += step;
      if (n >= target) { n = target; clearInterval(t); }
      el.textContent = n.toLocaleString();
    }, 20);
  });
}

function enableDragDrop() {
  const zone = document.getElementById("pipelineDropZone");
  if (!zone) return;
  document.querySelectorAll(".node").forEach((n) => {
    n.draggable = true;
    n.addEventListener("dragstart", (e) => e.dataTransfer.setData("text/plain", n.textContent));
  });
  zone.addEventListener("dragover", (e) => e.preventDefault());
  zone.addEventListener("drop", (e) => {
    e.preventDefault();
    const text = e.dataTransfer.getData("text/plain");
    const chip = document.createElement("span");
    chip.className = "badge text-bg-primary m-1 p-2";
    chip.textContent = text;
    zone.appendChild(chip);
    showToast("Node added to pipeline canvas", "success");
  });
}

async function testConnectionAjax(connId) {
  showToast("Testing connection...", "info");
  window.location.href = `/connections/test/${connId}`;
}

setInterval(() => {
  fetch("/health").catch(() => null);
}, 15000);

document.addEventListener("DOMContentLoaded", () => {
  animateCounters();
  enableDragDrop();
});

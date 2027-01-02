// Bridge day pages: switch between the plans for 5 to 30 days of leave. All plans are in the HTML; this only shows one.
const buttons = [...document.querySelectorAll("[data-budget]")];
const panels = [...document.querySelectorAll("[data-plan]")];
const days = [...document.querySelectorAll("[data-b]")];

function show(n) {
  for (const b of buttons) b.setAttribute("aria-pressed", String(b.dataset.budget === n));
  for (const p of panels) p.hidden = p.dataset.plan !== n;
  for (const d of days) d.classList.toggle("leave", d.dataset.b.split(" ").includes(n));
}

for (const b of buttons) b.addEventListener("click", () => show(b.dataset.budget));

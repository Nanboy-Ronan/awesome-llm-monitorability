"use strict";

const form = document.querySelector("#filters");
const controls = [...form.querySelectorAll("[name]")];
const cards = [...document.querySelectorAll(".card")].map(card => ({
  element: card,
  text: (card.textContent + " " + Object.values(card.dataset).join(" ")).toLowerCase()
}));
const result = document.querySelector("#result-count");

function applyFilters() {
  const filters = new URLSearchParams();
  for (const control of controls) {
    if (control.value.trim()) filters.set(control.name, control.value.trim());
  }

  const terms = (filters.get("q") || "").toLowerCase().split(/\s+/).filter(Boolean);
  const exact = [...filters].filter(([name]) => name !== "q");
  let total = 0;
  for (const {element, text} of cards) {
    const visible = terms.every(term => text.includes(term)) &&
      exact.every(([name, value]) => element.dataset[name].split("|").includes(value));
    element.hidden = !visible;
    if (visible) total += 1;
  }
  result.textContent = total ? `${total} of ${cards.length} resources` : "No resources match these filters.";
  const query = filters.size ? `?${filters}` : "";
  history.replaceState(null, "", location.pathname + query + location.hash);
}

const initial = new URLSearchParams(location.search);
for (const control of controls) {
  const saved = initial.get(control.name);
  if (saved && (control.matches("input") || [...control.options].some(option => option.value === saved))) {
    control.value = saved;
  }
}
form.hidden = false;
form.addEventListener("input", applyFilters);
form.addEventListener("change", applyFilters);
form.addEventListener("submit", event => {
  event.preventDefault();
  applyFilters();
});
form.addEventListener("reset", () => setTimeout(applyFilters, 0));
applyFilters();

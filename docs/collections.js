(() => {
  const hub = document.querySelector(".rw-hub");
  if (!hub) return;
  const search = hub.querySelector("#hub-search");
  const input = search.querySelector("input");
  const find = hub.querySelector(".hub-actions button");
  const reset = hub.querySelector(".hub-reset");
  const status = hub.querySelector('[role="status"]');
  const filters = hub.querySelector(".hub-filters");
  const buttons = [...hub.querySelectorAll(".hub-filters button")];
  const cards = [...hub.querySelectorAll(".hub-card")].map(node => {
    const group = node.querySelector("h3").textContent;
    const rows = [...node.querySelectorAll("li a, .hub-guide a")].map(link => {
      const row = link.closest("li") || link;
      const key = [group, row.dataset.scope, link.title, link.textContent].join(" ").toLowerCase();
      return {row, key};
    });
    return {node, rows, more: node.querySelector(".hub-more"), open: false};
  });
  let active = 0;

  function render() {
    const words = input.value.toLowerCase().trim().split(/\s+/).filter(Boolean);
    let count = 0;
    buttons.forEach((button, i) => button.setAttribute("aria-pressed", i === active));
    cards.forEach((card, i) => {
      const {node, rows, more, open} = card;
      const compact = more && !active && !words.length;
      let hits = 0;
      for (const {key, row} of rows) {
        const match = (!active || active === i + 1) && words.every(word => key.includes(word));
        // A MalDev paragraph links related readings. Keep its sentences intact.
        if (row.tagName === "LI") row.hidden = !match || (compact && !open && hits >= 3);
        if (match) hits++;
      }
      node.hidden = !hits;
      count += hits;
      if (more) {
        more.hidden = !compact;
        more.setAttribute("aria-expanded", open);
        more.textContent = open ? "Show fewer ↑" : "Show all " + rows.length + " ↓";
      }
    });
    hub.classList.toggle("hub-single", cards.filter(card => !card.node.hidden).length === 1);
    reset.hidden = count > 0;
    const unit = status.dataset.unit;
    status.textContent = count + " " + (count === 1 ? unit.slice(0, -1) : unit);
  }

  buttons.forEach((button, i) => button.addEventListener("click", () => {
    active = i;
    render();
  }));
  cards.forEach(card => card.more?.addEventListener("click", () => {
    card.open = !card.open;
    render();
    if (card.open) card.rows[3].row.querySelector("a").focus();
    else card.node.scrollIntoView({block: "nearest"});
  }));

  function toggleSearch(open) {
    search.hidden = !open;
    find.setAttribute("aria-expanded", open);
    if (open) input.focus();
    else {
      input.value = "";
      render();
      find.focus();
    }
  }

  find.addEventListener("click", () => toggleSearch(search.hidden));
  search.querySelector("button").addEventListener("click", () => toggleSearch(false));
  input.addEventListener("input", render);
  input.addEventListener("keydown", event => {
    if (event.key === "Escape") {
      event.preventDefault();
      toggleSearch(false);
    }
  });
  reset.addEventListener("click", () => {
    active = 0;
    input.value = "";
    render();
    input.focus();
  });
  window.addEventListener("hashchange", () => {
    if (hub.querySelector(".hub-card:target")) {
      active = 0;
      input.value = "";
      render();
      hub.querySelector(".hub-card:target").scrollIntoView();
    }
  });
  if (filters) filters.hidden = false;
  find.hidden = false;
  render();
})();

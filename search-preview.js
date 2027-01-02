// Use Material's ranked, highlighted results. No second index or per-page fetch.
(() => {
  const native = document.querySelector('[data-md-component="search-result"]');
  const input = document.querySelector('[data-md-component="search-query"]');
  const home = document.querySelector(".rw-brand");
  if (!native || !input || !home || !window.component$) return;

  const pageSize = 8;
  const topics = {
    Redteaming: ["Red Teaming", "red"],
    maldev: ["MalDev", "cyan"],
    cheatsheets: ["Cheat Sheets", "purple"],
    "social-engineering": ["Social Engineering", "amber"],
    "black-teaming": ["Black Teaming", "mint"]
  };
  const panel = document.createElement("div");
  panel.className = "rw-results";
  panel.hidden = true;
  panel.innerHTML = `
    <div class="rw-filters" role="group" aria-label="Filter by topic"></div>
    <div class="rw-status" role="status"></div>
    <ol id="rw-matches"></ol>
    <button class="rw-more" type="button">Show more ↓</button>`;
  native.before(panel);
  const filters = panel.querySelector(".rw-filters");
  const status = panel.querySelector(".rw-status");
  const list = panel.querySelector("ol");
  const more = panel.querySelector(".rw-more");
  let selected = "All";
  let results = [];
  let matches = [];

  // Decode the index's escaped text, preserving only its search highlights.
  function highlighted(html) {
    const template = document.createElement("template");
    template.innerHTML = html.replace(/<\/(p|li|pre|td|th|tr)>/gi, " ");
    for (const node of template.content.querySelectorAll("*")) {
      if (node.localName !== "mark") node.replaceWith(...node.childNodes);
      else node.replaceWith(Object.assign(document.createElement("mark"), { textContent: node.textContent }));
    }
    return template.content;
  }

  function resultCard({ docs, topic, tone }) {
    const [best] = docs;
    const page = docs.find(doc => !doc.location.includes("#")) || best;
    const row = document.createElement("li");
    row.className = "rw-" + tone;
    row.innerHTML = `
      <a class="rw-hit">
        <span class="rw-art" aria-hidden="true"></span>
        <span class="rw-preview"><small></small><strong></strong></span>
      </a>`;
    const link = row.querySelector("a");
    link.href = new URL(best.location, home.href);
    const preview = row.querySelector(".rw-preview");
    preview.querySelector("small").textContent = topic;
    preview.querySelector("strong").append(highlighted(page.title));
    if (best !== page) {
      const section = document.createElement("span");
      section.className = "rw-section";
      section.append(highlighted(best.title));
      preview.append(section);
    }
    const snippet = docs.find(doc => doc.text.trim());
    if (snippet) {
      const excerpt = document.createElement("span");
      excerpt.className = "rw-excerpt";
      excerpt.append(highlighted(snippet.text));
      preview.append(excerpt);
    }
    // Keep direct links to other matching sections within the article.
    if (docs.length > 1) {
      const details = document.createElement("details");
      const summary = document.createElement("summary");
      summary.textContent = docs.length === 2 ? "1 more link" : (docs.length - 1) + " more links";
      details.append(summary);
      for (const doc of docs.slice(1)) {
        const anchor = document.createElement("a");
        anchor.href = new URL(doc.location, home.href);
        anchor.append(highlighted(doc.title));
        details.append(anchor);
      }
      row.append(details);
    }
    return row;
  }

  function appendPage() {
    const start = list.childElementCount;
    for (const result of matches.slice(start, start + pageSize)) list.append(resultCard(result));
    more.hidden = list.childElementCount >= matches.length;
  }

  function render() {
    matches = results.filter(hit => selected === "All" || hit.topic === selected);
    for (const button of filters.children) {
      button.setAttribute("aria-pressed", String(button.value === selected));
    }
    status.textContent = matches.length
      ? matches.length + (matches.length === 1 ? " result" : " results")
      : "No results. Try a different keyword or topic.";
    list.replaceChildren();
    appendPage();
    panel.parentElement.scrollTop = 0;
  }

  more.onclick = () => {
    const start = list.childElementCount;
    appendPage();
    list.children[start].querySelector("a").focus();
  };

  window.component$.subscribe(({ ref, items }) => {
    if (ref !== native || !Array.isArray(items)) return;
    if (!input.value.trim()) {
      selected = "All";
      panel.hidden = true;
      panel.parentElement.tabIndex = 0;
      input.removeAttribute("aria-controls");
      return;
    }
    results = items.map(docs => {
      const folder = docs[0].location.split("/")[0];
      const [topic, tone] = Object.hasOwn(topics, folder) ? topics[folder] : ["Site", "cyan"];
      return { docs, topic, tone };
    });
    const labels = new Set(["All", ...results.map(hit => hit.topic)]);
    if (!labels.has(selected)) selected = "All";
    filters.replaceChildren();
    for (const label of ["All", ...Object.values(topics).map(([name]) => name), "Site"]) {
      if (!labels.has(label)) continue;
      const button = document.createElement("button");
      button.type = "button";
      button.value = button.textContent = label;
      button.onclick = () => {
        selected = label;
        render();
      };
      filters.append(button);
    }
    filters.hidden = !results.length;
    render();
    panel.hidden = false;
    panel.parentElement.tabIndex = -1;
    input.setAttribute("aria-controls", list.id);
  });

  // Material listens for keyup. Also search on paste, dictation and mobile input.
  input.addEventListener("input", event => {
    if (!event.isComposing) input.dispatchEvent(new KeyboardEvent("keyup"));
  });

  // Material's shortcuts target its own list. Use the filtered links instead.
  input.closest(".md-search").addEventListener("keydown", event => {
    if (panel.hidden || event.isComposing || event.ctrlKey || event.metaKey) return;
    const { key, target } = event;
    if (key === "ArrowDown" || key === "ArrowUp") {
      const links = [input, ...panel.querySelectorAll(".rw-hit, details[open] a")];
      if (!more.hidden) links.push(more);
      const step = key === "ArrowDown" ? 1 : -1;
      links[(Math.max(0, links.indexOf(target)) + step + links.length) % links.length].focus();
      event.preventDefault();
      event.stopPropagation();
    } else if (key === "Enter" && target === input) {
      event.preventDefault();
      event.stopPropagation();
      list.querySelector("a")?.click();
    } else if (key === "Tab") {
      const controls = panel.querySelectorAll("button:not([hidden]), .rw-hit, summary, details[open] a");
      if (!controls.length || (target === input && event.shiftKey) ||
          (target === controls[controls.length - 1] && !event.shiftKey)) {
        input.focus();
        return;
      }
      event.stopPropagation();
    } else if (key === "Enter" || (key === " " && target !== input)) {
      event.stopPropagation();
    }
  });
})();

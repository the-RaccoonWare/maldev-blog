(() => {
  const make = (tag, cls, label) => {
    const node = document.createElement(tag);
    if (cls) node.className = cls;
    if (label) node.textContent = label;
    return node;
  };

  // Reuse the Material tree, including its shortened titles and relative URLs.
  // Leave the original category links intact if the tree is unavailable.
  function enhance(panel) {
    const root = document.getElementById(panel.dataset.tree)?.closest(".rw-root");
    const groups = [...panel.querySelectorAll("a[data-category]")];
    if (!root || !groups.length) return;
    const sections = [...root.querySelectorAll('nav[data-md-level="2"]')];
    const records = [];
    const filters = make("div", "rw-filters");
    const pages = make("div", "rw-pages");
    const search = make("input", "rw-find");
    const status = make("div", "rw-total");
    status.setAttribute("role", "status");
    search.type = "search";
    search.placeholder = "Filter articles…";
    search.setAttribute("aria-label", "Filter articles in this topic");
    const choices = make("div", "rw-choices");
    let selected = null;

    for (const group of groups) {
      const title = group.dataset.category;
      const section = sections.find(s => s.querySelector(".md-nav__title")?.textContent.trim() === title);
      const links = section?.querySelectorAll('a.md-nav__link:not([href^="#"])');
      if (!links?.length) return;
      const filter = make("button", "rw-filter");
      filter.type = "button";
      filter.append(group.querySelector(".rw-glyph").cloneNode(true), title, make("small", "", links.length));
      filter.addEventListener("click", () => {
        selected = selected === filter ? null : filter;
        search.value = "";
        refresh();
      });
      filters.append(filter);
      const heading = make("a", "rw-category", title + " ↗");
      heading.href = group.href;
      choices.append(heading);
      for (const link of links) {
        const name = link.textContent.trim();
        const article = make("a", "", name);
        article.href = link.href;
        if (link.classList.contains("md-nav__link--active")) {
          article.setAttribute("aria-current", "page");
          selected = filter;
        }
        choices.append(article);
        records.push({ article, heading, filter, key: (title + " " + name).toLowerCase() });
      }
    }

    function refresh() {
      const query = search.value.toLowerCase().trim();
      const shown = new Set();
      let count = 0;
      for (const row of records) {
        const visible = (!selected || selected === row.filter) && row.key.includes(query);
        row.article.hidden = !visible;
        if (visible) {
          shown.add(row.heading);
          count++;
        }
      }
      for (const heading of choices.querySelectorAll(".rw-category")) heading.hidden = !shown.has(heading);
      for (const filter of filters.children) filter.setAttribute("aria-pressed", String(filter === selected));
      status.textContent = count ? count + (count === 1 ? " article" : " articles") : "No matching articles";
      choices.scrollTop = 0;
    }

    search.addEventListener("input", () => {
      selected = null;
      refresh();
    });
    search.addEventListener("keydown", event => {
      if (event.key === "ArrowDown" || event.key === "Enter") {
        event.preventDefault();
        choices.querySelector("a:not(.rw-category):not([hidden])")?.focus();
      }
    });
    pages.append(search, status, choices);
    groups.forEach(group => group.remove());
    filters.prepend(panel.querySelector(".rw-all"));
    panel.prepend(filters, pages);
    panel.classList.add("rw-browser");
    refresh();
  }

  for (const panel of document.querySelectorAll(".rw-pop[data-tree]")) {
    const disclosure = panel.closest("details");
    disclosure.addEventListener("toggle", () => {
      if (disclosure.open && !panel.classList.contains("rw-browser")) enhance(panel);
    });
  }

  // Match chapter numbers by fragment, even when an article skips a heading level.
  const article = document.querySelector("article.md-typeset");
  const headings = article?.querySelectorAll(":scope > h2[id]");
  if (!headings?.length) return;
  const outline = make("details", "rw-outline");
  const summary = make("summary", "", "In this article");
  summary.append(make("span", "", String(headings.length).padStart(2, "0")));
  outline.append(summary);
  const links = new Map([...document.querySelectorAll(".md-sidebar--secondary a.md-nav__link")]
    .map(link => [link.hash.slice(1), link]));
  headings.forEach((heading, i) => {
    const number = String(i + 1).padStart(2, "0");
    const entry = make("a", "", heading.textContent.trim());
    entry.href = "#" + encodeURIComponent(heading.id);
    entry.dataset.chapter = heading.dataset.chapter = number;
    const toc = links.get(heading.id) || links.get(encodeURIComponent(heading.id));
    if (toc) toc.dataset.chapter = number;
    outline.append(entry);
  });
  outline.addEventListener("click", event => {
    if (event.target.closest("a")) outline.open = false;
  });
  const title = article.querySelector(":scope > h1");
  if (title) title.after(outline);
  else headings[0].before(outline);
})();

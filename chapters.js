(() => {
  const make = (tag, cls, label) => {
    const node = document.createElement(tag);
    if (cls) node.className = cls;
    if (label) node.textContent = label;
    return node;
  };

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

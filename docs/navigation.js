(() => {
  // Existing homepage links can point into a collapsed directory.
  const reveal = () => {
    const section = document.getElementById(location.hash.slice(1));
    if (section?.matches(".rw-index > details")) {
      section.open = true;
      section.scrollIntoView({ block: "start" });
    }
  };
  window.addEventListener("hashchange", reveal);
  reveal();

  const drawer = document.getElementById("rw-drawer");
  const trigger = document.querySelector(".rw-trigger");
  if (!drawer || !trigger) return;
  if (!drawer.showModal) {
    trigger.hidden = false;
    trigger.onclick = () => location.assign(drawer.querySelector(".rw-home-link").href + "#topics");
    return;
  }
  const stack = drawer.querySelector(".rw-stack");
  const root = drawer.querySelector("#rw-start");
  const back = drawer.querySelector(".rw-back");
  const search = drawer.querySelector("input");
  const matches = drawer.querySelector("#rw-drawer-matches");
  const hits = matches.querySelector(".rw-hits");
  const history = [];
  let level = root;

  // Index the nested MkDocs links once. Keep the scope of each filter.
  const articles = [...root.querySelectorAll(".rw-entry")].map(link => {
    const parents = [];
    for (let node = link.parentElement; node !== root; node = node.parentElement) {
      parents.unshift(node);
    }
    const label = parents.map(node => node.dataset.title).join(" / ");
    return {link, parents, label, key: (label + " " + link.textContent).toLowerCase()};
  });
  const panels = [...root.querySelectorAll(".rw-level")];
  for (const panel of panels) {
    panel.previousElementSibling.querySelector("small").textContent = panel.querySelectorAll(".rw-entry").length;
  }
  // Sibling panels keep inactive branches out of the tab order.
  stack.append(...panels);

  function filter() {
    const query = search.value.toLowerCase().trim();
    level.hidden = Boolean(query);
    matches.hidden = !query;
    stack.scrollTop = 0;
    hits.replaceChildren();
    if (!query) return;
    const words = query.split(/\s+/);
    for (const item of articles) {
      if (level !== root && !item.parents.includes(level)) continue;
      if (!words.every(word => item.key.includes(word))) continue;
      const link = item.link.cloneNode(true);
      const path = document.createElement("small");
      path.textContent = item.label;
      link.prepend(path);
      hits.append(link);
    }
    const n = hits.childElementCount;
    matches.querySelector("h2").textContent = n ? n + (n === 1 ? " match" : " matches") : "No matching articles";
  }

  function show(next) {
    level.hidden = true;
    level = next;
    back.hidden = level === root;
    back.lastElementChild.textContent = level.dataset.title;
    back.setAttribute("aria-label", "Back to " + (history.at(-1)?.level.dataset.title || "menu"));
    search.value = "";
    search.placeholder = level === root ? "Filter all articles…" : "Filter this section…";
    filter();
  }

  trigger.hidden = false;
  trigger.addEventListener("click", () => {
    history.length = 0;
    show(root);
    drawer.showModal();
    trigger.setAttribute("aria-expanded", "true");
  });
  drawer.addEventListener("close", () => {
    trigger.setAttribute("aria-expanded", "false");
    trigger.focus({preventScroll: true});
  });
  drawer.querySelector(".rw-close").addEventListener("click", () => drawer.close());
  drawer.addEventListener("click", event => {
    if (event.target === drawer && event.clientX >= drawer.getBoundingClientRect().right) drawer.close();
    const button = event.target.closest(".rw-branch");
    if (button) {
      history.push({level, button, top: stack.scrollTop});
      show(document.getElementById(button.getAttribute("aria-controls")));
      back.focus();
    }
    const link = event.target.closest("a");
    if (link) {
      drawer.close();
      if (link.href === location.href) reveal();
    }
  });
  back.addEventListener("click", () => {
    const previous = history.pop();
    show(previous.level);
    stack.scrollTop = previous.top;
    previous.button.focus({preventScroll: true});
  });
  search.addEventListener("input", filter);
  drawer.addEventListener("keydown", event => {
    // Keep MkDocs search shortcuts from taking over while the drawer is open.
    event.stopPropagation();
    if (event.key === "Escape" && search.value) {
      event.preventDefault();
      search.value = "";
      filter();
      search.focus();
    }
    if (event.target === search && ["ArrowDown", "Enter"].includes(event.key)) {
      event.preventDefault();
      (matches.hidden ? level : hits).querySelector("a, button")?.focus();
    }
  });
})();

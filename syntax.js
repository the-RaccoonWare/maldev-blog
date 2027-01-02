// Keep the original text, line anchors and Material copy button intact.
document$.subscribe(() => {
  const mobile = window.matchMedia("(max-width: 45em)").matches;
  for (const title of document.querySelectorAll(".md-typeset div.highlight > .filename")) {
    const block = title.parentElement;
    if (!block.querySelector(":scope > pre > code") || title.querySelector(".rw-wrap-code")) continue;
    if (block.matches(".language-vb, .language-vba") && title.textContent === "VB.net") {
      title.textContent = "VBA";
    }
    const toggle = document.createElement("button");
    toggle.type = "button";
    toggle.className = "rw-wrap-code";
    toggle.title = "Wrap lines";
    toggle.setAttribute("aria-label", toggle.title);
    toggle.innerHTML = '<svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M3 5h18M3 11h13a3.5 3.5 0 0 1 0 7h-5m3-3-3 3 3 3M3 18h3"/></svg>';
    function wrap(enabled) {
      block.classList.toggle("rw-wrapped", enabled);
      toggle.setAttribute("aria-pressed", String(enabled));
    }
    wrap(mobile);
    toggle.addEventListener("click", () => wrap(!block.classList.contains("rw-wrapped")));
    title.append(toggle);
  }
});

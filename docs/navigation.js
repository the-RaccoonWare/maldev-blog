// The same navigation also appears on article pages without an index.
(() => {
  const menu = document.querySelector(".rw-sections");
  if (!menu) return;

  const closeExcept = (target) => {
    menu.querySelectorAll("details[open]").forEach((panel) => {
      if (!panel.contains(target)) panel.open = false;
    });
  };
  document.addEventListener("click", (event) => {
    closeExcept(event.target.closest("a") ? null : event.target);
  });
  document.addEventListener("focusin", (event) => closeExcept(event.target));
  menu.addEventListener("keydown", (event) => {
    const panel = event.target.closest("details[open]");
    if (event.key === "Escape" && panel) {
      panel.open = false;
      panel.querySelector("summary").focus();
    }
  });

  // Header shortcuts can point inside a collapsed topic directory.
  const reveal = () => {
    const section = document.getElementById(location.hash.slice(1));
    if (section?.matches(".rw-index > details")) {
      section.open = true;
      section.scrollIntoView({ block: "start" });
    }
  };
  menu.addEventListener("click", (event) => {
    const link = event.target.closest("a");
    if (link && link.href === location.href) reveal();
  });
  window.addEventListener("hashchange", reveal);
  reveal();
})();

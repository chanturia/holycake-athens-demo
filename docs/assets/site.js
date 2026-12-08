(() => {
  const menu = document.querySelector(".mobile-nav");
  const toggle = document.getElementById("menu-button");
  function describeMenu() {
    toggle.setAttribute("aria-expanded", String(menu.open));
    toggle.setAttribute("aria-label", menu.open ? "Κλείσιμο μενού" : "Άνοιγμα μενού");
  }
  describeMenu();
  menu.addEventListener("toggle", describeMenu);
  document.addEventListener("keydown", event => {
    if (event.key === "Escape" && menu.open) {
      menu.open = false;
      toggle.focus();
    }
  });
  function closeOutside(event) {
    if (menu.open && !menu.contains(event.target)) menu.open = false;
  }
  document.addEventListener("click", closeOutside);
  document.addEventListener("focusin", closeOutside);
  window.matchMedia("(min-width:831px)").addEventListener("change", () => { menu.open = false; });
})();

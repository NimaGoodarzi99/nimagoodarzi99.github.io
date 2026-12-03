// Split-screen layout: palette switcher, light/dark toggle, and the
// "current section" highlight in the panel navigation.
// The saved palette and mode are applied by an inline script in <head>,
// so there is no flash. Storage keys are separate from the main layout's.
(function () {
  var root = document.documentElement;
  var darkQuery = window.matchMedia("(prefers-color-scheme: dark)");

  function store(key, value) {
    try { localStorage.setItem(key, value); } catch (e) {}
  }

  // Let every color fade together for a moment when the palette or mode changes.
  var fadeTimer = 0;
  function fade() {
    root.classList.add("theme-switching");
    window.clearTimeout(fadeTimer);
    fadeTimer = window.setTimeout(function () { root.classList.remove("theme-switching"); }, 220);
  }

  // ----- Palette -----
  var swatches = document.querySelectorAll("[data-set-theme]");
  function showTheme() {
    var current = root.getAttribute("data-theme");
    swatches.forEach(function (b) {
      b.setAttribute("aria-pressed", b.getAttribute("data-set-theme") === current ? "true" : "false");
    });
  }
  swatches.forEach(function (b) {
    b.addEventListener("click", function () {
      var theme = b.getAttribute("data-set-theme");
      fade();
      root.setAttribute("data-theme", theme);
      store("split-theme", theme);
      showTheme();
    });
  });
  showTheme();

  // ----- Light / dark -----
  var toggle = document.querySelector(".mode-toggle");
  function effectiveMode() {
    var chosen = root.getAttribute("data-mode");
    if (chosen === "light" || chosen === "dark") return chosen;
    return darkQuery.matches ? "dark" : "light";
  }
  function showMode() {
    var mode = effectiveMode();
    root.setAttribute("data-effective-mode", mode);
    if (toggle) {
      var next = mode === "dark" ? "light" : "dark";
      toggle.setAttribute("aria-label", "Switch to " + next + " mode");
      toggle.setAttribute("title", "Switch to " + next + " mode");
    }
  }
  if (toggle) {
    toggle.addEventListener("click", function () {
      var next = effectiveMode() === "dark" ? "light" : "dark";
      fade();
      root.setAttribute("data-mode", next);
      store("split-mode", next);
      showMode();
    });
  }
  if (darkQuery.addEventListener) darkQuery.addEventListener("change", showMode);
  showMode();

  // ----- Current section in the panel nav -----
  var links = {};
  document.querySelectorAll(".panel-nav a[href^='#']").forEach(function (a) {
    links[a.getAttribute("href").slice(1)] = a;
  });
  var ids = Object.keys(links);
  if ("IntersectionObserver" in window && ids.length) {
    var observer = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        ids.forEach(function (id) { links[id].removeAttribute("aria-current"); });
        links[entry.target.id].setAttribute("aria-current", "true");
      });
    }, { rootMargin: "-20% 0px -70% 0px" });
    ids.forEach(function (id) {
      var el = document.getElementById(id);
      if (el) observer.observe(el);
    });
  }
})();

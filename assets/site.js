// Theme toggle, header shadow on scroll, and scroll reveal. The initial theme is set by an inline
// script in each page's <head> so there is no flash of the wrong theme.
(function () {
  var root = document.documentElement;
  var btn = document.querySelector(".theme-toggle");
  var switchTimer = 0;

  function current() {
    return root.getAttribute("data-theme") === "dark" ? "dark" : "light";
  }
  function label() {
    if (!btn) return;
    var next = current() === "dark" ? "light" : "dark";
    btn.setAttribute("aria-label", "Switch to " + next + " mode");
    btn.setAttribute("title", "Switch to " + next + " mode");
  }

  if (btn) {
    label();
    btn.addEventListener("click", function () {
      var next = current() === "dark" ? "light" : "dark";
      // Fade every color together, then drop the helper class.
      root.classList.add("theme-switching");
      window.clearTimeout(switchTimer);
      switchTimer = window.setTimeout(function () { root.classList.remove("theme-switching"); }, 450);
      root.setAttribute("data-theme", next);
      try { localStorage.setItem("theme", next); } catch (e) {}
      label();
    });
  }

  // Follow OS changes unless the visitor picked a theme explicitly.
  var mq = window.matchMedia("(prefers-color-scheme: dark)");
  var onChange = function (e) {
    var stored = null;
    try { stored = localStorage.getItem("theme"); } catch (err) {}
    if (!stored) { root.setAttribute("data-theme", e.matches ? "dark" : "light"); label(); }
  };
  if (mq.addEventListener) mq.addEventListener("change", onChange);

  // The header gains a shadow once the page has been scrolled.
  var header = document.querySelector(".site-header");
  if (header) {
    var onScroll = function () { header.classList.toggle("scrolled", window.scrollY > 8); };
    window.addEventListener("scroll", onScroll, { passive: true });
    onScroll();
  }

  // Gentle reveal of sections as they scroll into view.
  var items = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window) {
    root.classList.add("reveal-ready");
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add("in"); io.unobserve(en.target); }
      });
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0.05 });
    items.forEach(function (el) { io.observe(el); });
  } else {
    items.forEach(function (el) { el.classList.add("in"); });
  }
})();

(function () {
  var header = document.querySelector(".site-header");
  var onScroll = function () { header.classList.toggle("scrolled", window.scrollY > 24); };
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();
  var toggle = document.getElementById("nav-toggle"), menu = document.getElementById("nav-menu");
  function closeMenu() { menu.classList.remove("active"); toggle.classList.remove("active"); toggle.setAttribute("aria-expanded", "false"); }
  if (toggle && menu) {
    toggle.addEventListener("click", function () {
      var open = menu.classList.toggle("active");
      toggle.classList.toggle("active", open);
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
    });
    menu.querySelectorAll("a").forEach(function (a) { a.addEventListener("click", closeMenu); });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape" && menu.classList.contains("active")) closeMenu(); });
    window.addEventListener("resize", function () { if (window.innerWidth > 960) closeMenu(); });
  }
  if (window.matchMedia("(pointer: fine)").matches) {
    var raf = 0;
    document.addEventListener("pointermove", function (e) {
      var card = e.target.closest && e.target.closest(".card5");
      if (!card || raf) return;
      raf = requestAnimationFrame(function () {
        var r = card.getBoundingClientRect();
        card.style.setProperty("--mx", (e.clientX - r.left) + "px");
        card.style.setProperty("--my", (e.clientY - r.top) + "px");
        raf = 0;
      });
    }, { passive: true });
  }
})();

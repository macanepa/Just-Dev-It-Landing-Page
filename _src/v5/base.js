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
  // Inclinación 3D sutil (.tilt) y botones magnéticos (.magnetic): solo puntero fino y sin "menos movimiento"
  var fino = window.matchMedia("(pointer: fine)").matches && !window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (fino) {
    document.querySelectorAll(".tilt").forEach(function (el) {
      var f = 0;
      el.addEventListener("pointermove", function (e) {
        if (f) return;
        f = requestAnimationFrame(function () {
          var r = el.getBoundingClientRect(), x = (e.clientX - r.left) / r.width - .5, y = (e.clientY - r.top) / r.height - .5;
          el.style.transform = "perspective(1000px) rotateX(" + (-y * 5).toFixed(2) + "deg) rotateY(" + (x * 5).toFixed(2) + "deg)";
          f = 0;
        });
      });
      el.addEventListener("pointerleave", function () { el.style.transform = ""; });
    });
    document.querySelectorAll(".magnetic").forEach(function (el) {
      el.addEventListener("pointermove", function (e) {
        var r = el.getBoundingClientRect();
        el.style.translate = ((e.clientX - r.left - r.width / 2) * .18).toFixed(1) + "px " + ((e.clientY - r.top - r.height / 2) * .28).toFixed(1) + "px";
      });
      el.addEventListener("pointerleave", function () { el.style.translate = ""; });
    });
  }
})();

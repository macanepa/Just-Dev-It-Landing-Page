(function () {
  var header = document.querySelector(".site-header");
  var onScroll = function () { header.classList.toggle("scrolled", window.scrollY > 24); };
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();
  // Sobre una sección clara (hero blanco o .sec-claro) el encabezado pasa a su versión clara
  var claras = document.querySelectorAll("[data-claro], .sec-claro");
  if (claras.length && "IntersectionObserver" in window) {
    var bajo = new Set();
    var obsClaro = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) bajo.add(e.target); else bajo.delete(e.target); });
      header.classList.toggle("sobre-claro", bajo.size > 0);
    }, { rootMargin: "-36px 0px -94% 0px" });
    claras.forEach(function (c) { obsClaro.observe(c); });
  }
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
  // Apariciones: lo que está bajo el pliegue espera y aparece al entrar en pantalla, con su propio tiempo
  var quieto = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (!quieto && "IntersectionObserver" in window) {
    var rvs = document.querySelectorAll(".rv, .rv-t, .sec-title");
    var io = new IntersectionObserver(function (es) {
      var nuevos = es.filter(function (e) { return e.isIntersecting; }).map(function (e) { return e.target; });
      nuevos.forEach(function (el, i) {
        el.style.setProperty("--rd", (Math.min(i, 5) * .09).toFixed(2) + "s");
        el.classList.remove("rv-espera"); el.classList.add("rv-in"); io.unobserve(el);
      });
    }, { rootMargin: "0px 0px -10% 0px" });
    var alto = window.innerHeight;
    rvs.forEach(function (el) { if (el.getBoundingClientRect().top > alto * .9) { el.classList.add("rv-espera"); io.observe(el); } });
  }
  // Botones magnéticos (.magnetic): solo puntero fino y sin "menos movimiento"
  var fino = window.matchMedia("(pointer: fine)").matches && !quieto;
  if (fino) {
    document.querySelectorAll(".magnetic").forEach(function (el) {
      el.addEventListener("pointermove", function (e) {
        var r = el.getBoundingClientRect();
        el.style.translate = ((e.clientX - r.left - r.width / 2) * .18).toFixed(1) + "px " + ((e.clientY - r.top - r.height / 2) * .28).toFixed(1) + "px";
      });
      el.addEventListener("pointerleave", function () { el.style.translate = ""; });
    });
  }
})();

(function () {
  // Luz del hero que sigue al cursor
  var hero = document.querySelector(".h5-hero");
  if (hero && window.matchMedia("(pointer: fine)").matches && !window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
    var hf = 0;
    hero.addEventListener("pointermove", function (e) {
      if (hf) return;
      hf = requestAnimationFrame(function () {
        var r = hero.getBoundingClientRect();
        hero.style.setProperty("--hx", ((e.clientX - r.left) / r.width * 100).toFixed(1) + "%");
        hero.style.setProperty("--hy", ((e.clientY - r.top) / r.height * 100).toFixed(1) + "%");
        hf = 0;
      });
    }, { passive: true });
  }

  // Sección activa en el menú
  if ("IntersectionObserver" in window) {
    var links = {};
    document.querySelectorAll('.nav-link[href^="#"]').forEach(function (a) { links[a.getAttribute("href").slice(1)] = a; });
    var spy = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (!e.isIntersecting) return;
        var link = links[e.target.id];
        document.querySelectorAll(".nav-link.active").forEach(function (l) { l.classList.remove("active"); });
        if (link) link.classList.add("active");
      });
    }, { rootMargin: "-45% 0px -50% 0px" });
    document.querySelectorAll("main section[id]").forEach(function (s) { spy.observe(s); });
  }

  // Agenda (modal de Google Calendar)
  var modal = document.getElementById("gcal-modal");
  var AGENDA = "https://calendar.google.com/calendar/appointments/schedules/AcZssZ2KXV5NlhC7coafOvqG3LWGuziupBn6XFbri7fEMF72sPPKa-Y7Pa1zogtosHY0CG2nU4zdIhB_?gv=true";
  var lastFocus = null;
  function openAgenda() {
    window.dataLayer = window.dataLayer || [];
    window.dataLayer.push({ event: "gcal_booking_open", category: "lead_generation" });
    lastFocus = document.activeElement;
    var iframe = modal.querySelector("iframe");
    if (iframe.src === "about:blank") iframe.src = AGENDA;
    modal.classList.add("gcal-modal--open");
    modal.querySelector("[data-gcal-close]").focus();
  }
  function closeAgenda() {
    modal.classList.remove("gcal-modal--open");
    modal.querySelector("iframe").src = "about:blank";
    if (lastFocus) lastFocus.focus();
  }
  document.querySelectorAll("[data-gcal-open]").forEach(function (b) { b.addEventListener("click", openAgenda); });
  modal.querySelector("[data-gcal-close]").addEventListener("click", closeAgenda);
  modal.addEventListener("click", function (e) { if (e.target === modal) closeAgenda(); });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape" && modal.classList.contains("gcal-modal--open")) closeAgenda(); });

  // Formulario: validación, envío a Formspree y evento de conversión
  var form = document.getElementById("contact-form");
  function msg(key, fallback) {
    var v = window.i18n && window.i18n.t && window.i18n.t("contact.form.messages." + key);
    return v || fallback;
  }
  function setErr(input, text) {
    var g = input.closest(".form-group");
    g.classList.add("error");
    input.setAttribute("aria-invalid", "true");
    var e = g.querySelector(".form-error");
    if (!e) { e = document.createElement("p"); e.className = "form-error"; e.id = input.id + "-err"; g.appendChild(e); input.setAttribute("aria-describedby", e.id); }
    e.textContent = text;
  }
  function clearErr(input) {
    var g = input.closest(".form-group");
    g.classList.remove("error");
    input.removeAttribute("aria-invalid");
    var e = g.querySelector(".form-error");
    if (e) e.remove();
  }
  function toast(text, ok) {
    var d = document.createElement("div");
    d.className = "toast" + (ok ? " success" : "");
    d.setAttribute("role", "status");
    d.textContent = text;
    document.body.appendChild(d);
    setTimeout(function () { d.remove(); }, 5000);
  }
  if (form) {
    form.addEventListener("submit", function (ev) {
      ev.preventDefault();
      var name = form.querySelector("#name"), email = form.querySelector("#email"), message = form.querySelector("#message");
      var ok = true;
      if (name.value.trim().length < 2) { setErr(name, msg("nameError", "El nombre debe tener al menos 2 caracteres")); ok = false; } else { clearErr(name); }
      if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email.value)) { setErr(email, msg("emailError", "Por favor ingresa un email válido")); ok = false; } else { clearErr(email); }
      if (message.value.trim().length < 10) { setErr(message, msg("messageError", "El mensaje debe tener al menos 10 caracteres")); ok = false; } else { clearErr(message); }
      if (!ok) { var first = form.querySelector('[aria-invalid="true"]'); if (first) first.focus(); return; }
      var btn = form.querySelector('button[type="submit"]');
      var original = btn.textContent;
      btn.textContent = msg("sending", "Enviando...");
      btn.disabled = true;
      fetch(form.action, { method: "POST", body: new FormData(form), headers: { Accept: "application/json" } })
        .then(function (r) {
          if (r.ok) {
            document.dispatchEvent(new CustomEvent("jdi:lead_submitted"));
            form.reset();
            var listo = document.getElementById("form-success");
            form.hidden = true; listo.hidden = false; listo.focus();
          } else {
            toast(msg("error", "Hubo un error al enviar el mensaje. Por favor intenta nuevamente."), false);
          }
        })
        .catch(function () { toast(msg("connection", "Error de conexión. Por favor verifica tu internet."), false); })
        .finally(function () { btn.textContent = original; btn.disabled = false; });
    });
  }
})();

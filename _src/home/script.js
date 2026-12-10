(function () {
  // Hero: la aurora y la consola siguen levemente al cursor; el menú cambia de tono sobre la hoja blanca
  var hero = document.querySelector(".h6");
  var quieto = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (hero && !quieto && window.matchMedia("(pointer: fine)").matches) {
    var hf = 0;
    hero.addEventListener("pointermove", function (e) {
      if (hf) return;
      hf = requestAnimationFrame(function () {
        var r = hero.getBoundingClientRect();
        hero.style.setProperty("--px", ((e.clientX - r.left) / r.width - .5).toFixed(3));
        hero.style.setProperty("--py", ((e.clientY - r.top) / r.height - .5).toFixed(3));
        hf = 0;
      });
    }, { passive: true });
    hero.addEventListener("pointerleave", function () { hero.style.setProperty("--px", "0"); hero.style.setProperty("--py", "0"); });
  }
  var hoja = document.querySelector(".h6-hoja"), cab = document.querySelector(".site-header");
  if (hoja && cab && "IntersectionObserver" in window) {
    new IntersectionObserver(function (es) { cab.classList.toggle("sobre-claro", es[0].isIntersecting); }, { rootMargin: "0px 0px -92% 0px" }).observe(hoja);
  }

  // La consola de la demo se anima recién cuando el visitante llega a ella
  var demo = document.querySelector(".dem5 .h5-console");
  if (demo) {
    if ("IntersectionObserver" in window && !quieto) {
      var od = new IntersectionObserver(function (es) { if (es[0].isIntersecting) { demo.classList.add("ver"); od.disconnect(); } }, { threshold: .35 });
      od.observe(demo);
    } else { demo.classList.add("ver"); }
  }

  // Asterisco de Just Dev It hecho de puntos de datos: se arma al cargar, reacciona al cursor y se deshace al bajar
  var lienzo = document.querySelector(".h6-iso");
  if (lienzo && lienzo.getContext && hero) {
    var iniciar = function () {
      var caja = lienzo.parentNode, ctx = lienzo.getContext("2d"), dpr = Math.min(window.devicePixelRatio || 1, 1.5);
      var W = 0, H = 0, P = [], t0 = performance.now(), vis = true, vivo = true, raf = 0, ptr = { x: -1e4, y: -1e4 };
      var POLI = [[14.65,12.01,0,26.67,28.43,55.09,38.68,65.34,28.43,75.89,0,104.32,14.65,118.97,43.08,90.55,53.33,79.99,57.73,75.89,63.88,69.74,67.98,65.34,63.88,61.24,57.73,55.09,53.33,50.69,43.08,40.44],
        [72.67,0,51.87,0,51.87,40.44,62.12,50.69,66.52,55.09,72.67,61.24,76.77,65.34,72.67,69.74,66.52,75.89,62.12,79.99,51.87,90.55,51.87,130.98,72.67,130.98,72.67,90.55,101.1,118.97,115.75,104.32,87.33,75.89,127.76,75.89,127.76,55.09,87.33,55.09,115.75,26.67,101.1,12.01,72.67,40.44]];
      var TONOS = ["76,29,149", "109,40,217", "155,97,164", "14,116,144", "4,150,130"];
      function preparar() {
        var r = caja.getBoundingClientRect();
        W = r.width; H = r.height;
        lienzo.width = Math.round(W * dpr); lienzo.height = Math.round(H * dpr);
        ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
        var lado = Math.min(W, H) * .86, esc = lado / 131, ox = (W - 128 * esc) / 2, oy = (H - 131 * esc) / 2;
        var off = document.createElement("canvas"), oc = off.getContext("2d"), S = Math.ceil(lado) + 4;
        off.width = S; off.height = S;
        oc.fillStyle = "#000";
        POLI.forEach(function (p) { oc.beginPath(); oc.moveTo(p[0] * esc, p[1] * esc); for (var i = 2; i < p.length; i += 2) oc.lineTo(p[i] * esc, p[i + 1] * esc); oc.closePath(); oc.fill(); });
        var dat = oc.getImageData(0, 0, S, S).data, cand = [], paso = Math.max(2, Math.round(lado / (W < 600 ? 78 : 118)));
        for (var y = 0; y < S; y += paso) for (var x = 0; x < S; x += paso) if (dat[(y * S + x) * 4 + 3] > 120) cand.push([x, y]);
        var max = W < 600 ? 1500 : 3400;
        while (cand.length > max) cand.splice(Math.floor(Math.random() * cand.length), 1);
        P = cand.map(function (c, i) {
          var tx = ox + c[0] + (Math.random() - .5) * paso * .8, ty = oy + c[1] + (Math.random() - .5) * paso * .8;
          var ang = Math.random() * 6.2832, dist = (.6 + Math.random()) * Math.max(W, H);
          return { x: W / 2 + Math.cos(ang) * dist, y: H / 2 + Math.sin(ang) * dist, vx: 0, vy: 0, tx: tx, ty: ty,
            dx: Math.cos(ang), dy: Math.sin(ang), f: Math.random() * 6.28, s: Math.random() * 1.1 + 1.7, k: Math.min(4, Math.floor((c[0] / S) * 5)), d: Math.random() * .5 };
        });
      }
      function dibujar(ahora) {
        raf = 0;
        if (!vis || !vivo) return;
        var t = (ahora - t0) / 1000, rh = hero.getBoundingClientRect();
        var avance = Math.min(1, Math.max(0, -rh.top / (rh.height * .75)));
        ctx.clearRect(0, 0, W, H);
        var lotes = [[], [], [], [], []], i, p, ax, ay, ddx, ddy, d2, gx, gy;
        for (i = 0; i < P.length; i++) {
          p = P[i];
          if (t < p.d && !quieto) continue;
          gx = p.tx + Math.sin(t * 1.3 + p.f) * .7 + p.dx * avance * W * .9;
          gy = p.ty + Math.cos(t * 1.1 + p.f) * .7 + p.dy * avance * H * .9;
          ax = (gx - p.x) * .045; ay = (gy - p.y) * .045;
          ddx = p.x - ptr.x; ddy = p.y - ptr.y; d2 = ddx * ddx + ddy * ddy;
          if (d2 < 8100) { var fz = (1 - Math.sqrt(d2) / 90) * 2.6; var dn = Math.sqrt(d2) || 1; ax += ddx / dn * fz; ay += ddy / dn * fz; }
          p.vx = (p.vx + ax) * .84; p.vy = (p.vy + ay) * .84;
          p.x += p.vx; p.y += p.vy;
          lotes[p.k].push(p);
        }
        var alfa = (.95 * (1 - avance * .85)).toFixed(3);
        for (var k = 0; k < 5; k++) {
          ctx.fillStyle = "rgba(" + TONOS[k] + "," + alfa + ")";
          var L = lotes[k];
          for (i = 0; i < L.length; i++) ctx.fillRect(L[i].x, L[i].y, L[i].s, L[i].s);
        }
        if (!quieto) raf = requestAnimationFrame(dibujar);
      }
      function seguir() { if (!raf && vis && vivo) raf = requestAnimationFrame(dibujar); }
      preparar();
      if (quieto) { P.forEach(function (p) { p.x = p.tx; p.y = p.ty; p.d = 0; }); }
      caja.classList.add("on");
      if (window.matchMedia("(pointer: fine)").matches && !quieto) {
        caja.addEventListener("pointermove", function (e) { var r = lienzo.getBoundingClientRect(); ptr.x = e.clientX - r.left; ptr.y = e.clientY - r.top; }, { passive: true });
        caja.addEventListener("pointerleave", function () { ptr.x = ptr.y = -1e4; });
      }
      new IntersectionObserver(function (es) { vis = es[0].isIntersecting; seguir(); }).observe(caja);
      document.addEventListener("visibilitychange", function () { vivo = !document.hidden; seguir(); });
      var rt = 0;
      window.addEventListener("resize", function () { clearTimeout(rt); rt = setTimeout(function () { preparar(); P.forEach(function (p) { p.x = p.tx; p.y = p.ty; p.d = 0; }); seguir(); }, 200); });
      seguir();
    };
    if ("requestIdleCallback" in window) requestIdleCallback(iniciar, { timeout: 900 }); else setTimeout(iniciar, 400);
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

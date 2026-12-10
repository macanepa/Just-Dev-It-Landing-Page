(function () {
  // Hero inmersivo: red de datos que converge hacia la consola, luz y profundidad con el cursor
  var hero = document.querySelector(".h5-hero");
  var quieto = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var fino = window.matchMedia("(pointer: fine)").matches;
  var cursor = { x: -9999, y: -9999, activo: false };
  if (hero && !quieto) {
    var hf = 0;
    hero.addEventListener("pointermove", function (e) {
      var r = hero.getBoundingClientRect();
      cursor.x = e.clientX - r.left; cursor.y = e.clientY - r.top; cursor.activo = true;
      if (hf || !fino) return;
      hf = requestAnimationFrame(function () {
        var px = cursor.x / r.width, py = cursor.y / r.height;
        hero.style.setProperty("--hx", (px * 100).toFixed(1) + "%");
        hero.style.setProperty("--hy", (py * 100).toFixed(1) + "%");
        hero.style.setProperty("--px", (px - .5).toFixed(3));
        hero.style.setProperty("--py", (py - .5).toFixed(3));
        hf = 0;
      });
    }, { passive: true });
    hero.addEventListener("pointerleave", function () {
      cursor.activo = false; cursor.x = cursor.y = -9999;
      hero.style.setProperty("--px", "0"); hero.style.setProperty("--py", "0");
    });
  }

  var lienzo = document.querySelector(".h5-net");
  if (hero && lienzo && !quieto && lienzo.getContext) {
    var arrancar = function () {
      var ctx = lienzo.getContext("2d"), dpr = Math.min(window.devicePixelRatio || 1, 1.5);
      var W = 0, H = 0, puntos = [], t0 = performance.now(), vivo = true, visible = true, foco = { x: 0, y: 0 }, estallo = false;
      var COLORES = ["196,139,208", "38,224,192", "179,123,191", "226,232,240"];
      function medir() {
        var r = hero.getBoundingClientRect();
        W = r.width; H = r.height;
        lienzo.width = Math.round(W * dpr); lienzo.height = Math.round(H * dpr);
        lienzo.style.width = W + "px"; lienzo.style.height = H + "px";
        ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
        var c = document.querySelector(".h5-console"), rc = c ? c.getBoundingClientRect() : null;
        foco.x = rc ? rc.left - r.left - 10 : W * .55;
        foco.y = rc ? rc.top - r.top + rc.height * .45 : H * .4;
      }
      function sembrar() {
        var n = Math.round(Math.min(110, Math.max(36, W * H / 14000)));
        puntos = [];
        for (var i = 0; i < n; i++) {
          puntos.push({ x: Math.random() * W, y: Math.random() * H, vx: 0, vy: 0, hx: Math.random() * W, hy: Math.random() * H,
            fase: Math.random() * 6.28, r: Math.random() * 1.7 + .7, c: COLORES[i % COLORES.length] });
        }
      }
      medir(); sembrar();
      var raf = 0;
      function cuadro(ahora) {
        raf = 0;
        if (!vivo || !visible) return;
        var t = (ahora - t0) / 1000;
        ctx.clearRect(0, 0, W, H);
        var converge = t < 1.35, i, j, p, q, dx, dy, d2, ang, vel;
        if (!converge && !estallo) {
          estallo = true;
          for (i = 0; i < puntos.length; i++) {
            ang = Math.random() * 6.2832; vel = 4 + Math.random() * 9;
            puntos[i].vx = Math.cos(ang) * vel; puntos[i].vy = Math.sin(ang) * vel;
          }
        }
        for (i = 0; i < puntos.length; i++) {
          p = puntos[i];
          if (converge) {
            p.vx += (foco.x - p.x) * .0012; p.vy += (foco.y - p.y) * .0012;
            p.vx *= .9; p.vy *= .9;
          } else {
            var ox = p.hx + Math.sin(t * .35 + p.fase) * 26, oy = p.hy + Math.cos(t * .3 + p.fase) * 20;
            p.vx += (ox - p.x) * .0016; p.vy += (oy - p.y) * .0016;
            if (cursor.activo) {
              dx = cursor.x - p.x; dy = cursor.y - p.y; d2 = dx * dx + dy * dy;
              if (d2 < 40000) { p.vx += dx * .00045; p.vy += dy * .00045; }
            }
            p.vx *= .93; p.vy *= .93;
          }
          p.x += p.vx; p.y += p.vy;
        }
        var lim = converge ? 9000 : 15000;
        for (i = 0; i < puntos.length; i++) {
          p = puntos[i];
          for (j = i + 1; j < puntos.length; j++) {
            q = puntos[j]; dx = p.x - q.x; dy = p.y - q.y; d2 = dx * dx + dy * dy;
            if (d2 < lim) {
              ctx.strokeStyle = "rgba(" + p.c + "," + (.3 * (1 - d2 / lim)).toFixed(3) + ")";
              ctx.lineWidth = .7; ctx.beginPath(); ctx.moveTo(p.x, p.y); ctx.lineTo(q.x, q.y); ctx.stroke();
            }
          }
          if (cursor.activo) {
            dx = p.x - cursor.x; dy = p.y - cursor.y; d2 = dx * dx + dy * dy;
            if (d2 < 26000) {
              ctx.strokeStyle = "rgba(38,224,192," + (.45 * (1 - d2 / 26000)).toFixed(3) + ")";
              ctx.lineWidth = .9; ctx.beginPath(); ctx.moveTo(p.x, p.y); ctx.lineTo(cursor.x, cursor.y); ctx.stroke();
            }
          }
          ctx.fillStyle = "rgba(" + p.c + ",.9)";
          ctx.beginPath(); ctx.arc(p.x, p.y, p.r, 0, 6.2832); ctx.fill();
        }
        raf = requestAnimationFrame(cuadro);
      }
      function seguir() { if (!raf && vivo && visible) raf = requestAnimationFrame(cuadro); }
      new IntersectionObserver(function (es) { visible = es[0].isIntersecting; seguir(); }).observe(hero);
      document.addEventListener("visibilitychange", function () { vivo = !document.hidden; seguir(); });
      var rt = 0;
      window.addEventListener("resize", function () { clearTimeout(rt); rt = setTimeout(function () { medir(); sembrar(); estallo = true; }, 200); });
      lienzo.classList.add("on");
      seguir();
    };
    if ("requestIdleCallback" in window) requestIdleCallback(arrancar, { timeout: 1200 }); else setTimeout(arrancar, 600);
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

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

  // La demo (pasos y consola) parte recién cuando el visitante llega a ella, y termina sola
  var demo = document.querySelector(".dem5");
  if (demo) {
    var escena = demo.querySelector(".dem5-stage") || demo;
    if ("IntersectionObserver" in window && !quieto) {
      var od = new IntersectionObserver(function (es) { if (es[0].isIntersecting) { demo.classList.add("ver"); od.disconnect(); } }, { threshold: .4 });
      od.observe(escena);
    } else { demo.classList.add("ver"); }
  }

  // Manifiesto: al entrar, las palabras se encienden en orden por tiempo (no por scroll)
  var man = document.querySelector(".man5");
  if (man && "IntersectionObserver" in window && !quieto && man.getBoundingClientRect().top > window.innerHeight * .6) {
    man.querySelectorAll(".man5-text .w").forEach(function (w, i) { w.style.setProperty("--i", i); });
    man.classList.add("espera");
    var om = new IntersectionObserver(function (es) { if (es[0].isIntersecting) { man.classList.remove("espera"); om.disconnect(); } }, { rootMargin: "0px 0px -30% 0px" });
    om.observe(man);
  }

  // Asterisco de Just Dev It hecho de puntos de datos: se arma al cargar, recibe datos desde las fuentes y reacciona al cursor.
  // Nunca depende del scroll: quieto o en movimiento, siempre se lee el asterisco.
  var lienzo = document.querySelector(".h6-iso");
  if (lienzo && lienzo.getContext && hero) {
    var iniciar = function () {
      var caja = lienzo.parentNode, ctx = lienzo.getContext("2d"), dpr = Math.min(window.devicePixelRatio || 1, 1.5);
      var W = 0, H = 0, P = [], F = [], FU = [], t0 = performance.now(), ult = 0, vis = true, vivo = true, raf = 0, ptr = { x: -1e4, y: -1e4 };
      var POLI = [[14.65,12.01,0,26.67,28.43,55.09,38.68,65.34,28.43,75.89,0,104.32,14.65,118.97,43.08,90.55,53.33,79.99,57.73,75.89,63.88,69.74,67.98,65.34,63.88,61.24,57.73,55.09,53.33,50.69,43.08,40.44],
        [72.67,0,51.87,0,51.87,40.44,62.12,50.69,66.52,55.09,72.67,61.24,76.77,65.34,72.67,69.74,66.52,75.89,62.12,79.99,51.87,90.55,51.87,130.98,72.67,130.98,72.67,90.55,101.1,118.97,115.75,104.32,87.33,75.89,127.76,75.89,127.76,55.09,87.33,55.09,115.75,26.67,101.1,12.01,72.67,40.44]];
      var TONOS = ["76,29,149", "109,40,217", "155,97,164", "14,116,144", "4,150,130"];
      function preparar() {
        var r = caja.getBoundingClientRect();
        W = r.width; H = r.height;
        lienzo.width = Math.round(W * dpr); lienzo.height = Math.round(H * dpr);
        ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
        var lado = Math.min(W, H) * .8, esc = lado / 131, ox = (W - 128 * esc) / 2, oy = (H - 131 * esc) / 2;
        var off = document.createElement("canvas"), oc = off.getContext("2d"), S = Math.ceil(lado) + 4;
        off.width = S; off.height = S;
        oc.fillStyle = "#000";
        POLI.forEach(function (p) { oc.beginPath(); oc.moveTo(p[0] * esc, p[1] * esc); for (var i = 2; i < p.length; i += 2) oc.lineTo(p[i] * esc, p[i + 1] * esc); oc.closePath(); oc.fill(); });
        var dat = oc.getImageData(0, 0, S, S).data, cand = [], paso = Math.max(2, Math.round(lado / (W < 600 ? 78 : 112)));
        for (var y = 0; y < S; y += paso) for (var x = 0; x < S; x += paso) if (dat[(y * S + x) * 4 + 3] > 120) cand.push([x, y]);
        var max = W < 600 ? 1500 : 3200;
        while (cand.length > max) cand.splice(Math.floor(Math.random() * cand.length), 1);
        P = cand.map(function (c) {
          var tx = ox + c[0] + (Math.random() - .5) * paso * .8, ty = oy + c[1] + (Math.random() - .5) * paso * .8;
          var ang = Math.random() * 6.2832, dist = (.6 + Math.random()) * Math.max(W, H);
          return { x: W / 2 + Math.cos(ang) * dist, y: H / 2 + Math.sin(ang) * dist, vx: 0, vy: 0, tx: tx, ty: ty,
            f: Math.random() * 6.28, s: Math.random() * 1.1 + 1.7, k: Math.min(4, Math.floor((c[0] / S) * 5)), d: Math.random() * .5 };
        });
        // fuentes: el centro de cada etiqueta, en coordenadas del lienzo
        F = [].map.call(caja.querySelectorAll(".h6-src"), function (e) { var q = e.getBoundingClientRect(); return [q.left - r.left + q.width / 2, q.top - r.top + q.height / 2]; });
        FU = [];
      }
      function dibujar(ahora) {
        raf = 0;
        if (!vis || !vivo) return;
        var t = (ahora - t0) / 1000, dt = Math.min(.05, ult ? (ahora - ult) / 1000 : .016); ult = ahora;
        ctx.clearRect(0, 0, W, H);
        // onda de luz lenta que recorre el asterisco: le da vida sin moverlo de su forma
        var onda = (t * .32) % 1.6 - .3, lotes = [[], [], [], [], []], vivos = [], i, p, ax, ay, ddx, ddy, d2;
        for (i = 0; i < P.length; i++) {
          p = P[i];
          if (t < p.d && !quieto) continue;
          ax = (p.tx + Math.sin(t * 1.3 + p.f) * 1.4 - p.x) * .045; ay = (p.ty + Math.cos(t * 1.1 + p.f) * 1.4 - p.y) * .045;
          ddx = p.x - ptr.x; ddy = p.y - ptr.y; d2 = ddx * ddx + ddy * ddy;
          if (d2 < 8100) { var dn = Math.sqrt(d2) || 1, fz = (1 - dn / 90) * 2.6; ax += ddx / dn * fz; ay += ddy / dn * fz; }
          p.vx = (p.vx + ax) * .84; p.vy = (p.vy + ay) * .84;
          p.x += p.vx; p.y += p.vy;
          if (Math.abs((p.tx + p.ty) / (W + H) - onda) < .045) vivos.push(p); else lotes[p.k].push(p);
        }
        for (var k = 0; k < 5; k++) {
          ctx.fillStyle = "rgba(" + TONOS[k] + ",.92)";
          var L = lotes[k];
          for (i = 0; i < L.length; i++) ctx.fillRect(L[i].x, L[i].y, L[i].s, L[i].s);
        }
        ctx.fillStyle = "rgba(4,199,170,.95)";
        for (i = 0; i < vivos.length; i++) ctx.fillRect(vivos[i].x - .6, vivos[i].y - .6, vivos[i].s + 1.2, vivos[i].s + 1.2);
        // datos que viajan desde cada fuente hasta un punto del asterisco
        if (F.length && t > 1.4 && !quieto) {
          if (FU.length < 60 && Math.random() < dt * 22) {
            var o = F[Math.floor(Math.random() * F.length)], dest = P[Math.floor(Math.random() * P.length)];
            FU.push({ x0: o[0], y0: o[1], x1: dest.tx, y1: dest.ty, cx: (o[0] + dest.tx) / 2 + (Math.random() - .5) * W * .25, cy: (o[1] + dest.ty) / 2 + (Math.random() - .5) * H * .25, u: 0, v: .45 + Math.random() * .35, k: dest.k });
          }
          for (i = FU.length - 1; i >= 0; i--) {
            var q = FU[i]; q.u += dt * q.v;
            if (q.u >= 1) { FU.splice(i, 1); continue; }
            var e = q.u < .5 ? 2 * q.u * q.u : 1 - Math.pow(-2 * q.u + 2, 2) / 2, m = 1 - e;
            var x = m * m * q.x0 + 2 * m * e * q.cx + e * e * q.x1, y = m * m * q.y0 + 2 * m * e * q.cy + e * e * q.y1;
            ctx.fillStyle = "rgba(" + TONOS[q.k] + "," + (Math.sin(q.u * Math.PI) * .9).toFixed(2) + ")";
            ctx.fillRect(x, y, 2.4, 2.4);
          }
        }
        if (!quieto) raf = requestAnimationFrame(dibujar);
      }
      function seguir() { if (!raf && vis && vivo) { ult = 0; raf = requestAnimationFrame(dibujar); } }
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

  // Servicios: el índice marca el servicio en pantalla y los puntos cambian de forma (asterisco, código, datos, ciclo, chat, documento)
  var sv = document.querySelector(".sv6");
  if (sv && "IntersectionObserver" in window) {
    var items = [].slice.call(sv.querySelectorAll(".sv6-item")), enlaces = [].slice.call(sv.querySelectorAll(".sv6-index a"));
    var activo = -1, alCambiar = null;
    function marcar(n) {
      if (n === activo) return;
      activo = n;
      items.forEach(function (it, i) { it.classList.toggle("activo", i === n); });
      enlaces.forEach(function (a, i) { if (i === n) a.setAttribute("aria-current", "true"); else a.removeAttribute("aria-current"); });
      if (alCambiar) alCambiar(items[n].getAttribute("data-forma"));
    }
    document.documentElement.classList.add("sv6-js");
    marcar(0);
    var osv = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) marcar(items.indexOf(e.target)); });
    }, { rootMargin: "-46% 0px -46% 0px" });
    items.forEach(function (it) { osv.observe(it); });

    var cv = sv.querySelector(".sv6-canvas");
    if (cv && cv.getContext && cv.offsetParent !== null) {
      var arrancar = function () {
        var cx = cv.getContext("2d"), dp = Math.min(window.devicePixelRatio || 1, 1.5), L = 0, N = 1300, PT = [], FORMAS = {}, verlo = false, rf = 0, tt0 = performance.now(), pm = { x: -1e4, y: -1e4 };
        var COL = ["196,139,208", "170,120,200", "140,140,210", "60,200,190", "38,224,192"];
        var POL = POLI_JDI();
        function dibujarForma(nombre, c, S) {
          c.fillStyle = c.strokeStyle = "#000"; c.lineJoin = "miter"; c.lineCap = "butt";
          var u = function (v) { return v * S; };
          c.beginPath();
          if (nombre === "asterisco") {
            var e = S * .82 / 131, ox = (S - 128 * e) / 2, oy = (S - 131 * e) / 2;
            POL.forEach(function (p) { c.moveTo(ox + p[0] * e, oy + p[1] * e); for (var i = 2; i < p.length; i += 2) c.lineTo(ox + p[i] * e, oy + p[i + 1] * e); c.closePath(); });
            c.fill(); return;
          }
          if (nombre === "codigo") {
            c.lineWidth = u(.11);
            c.moveTo(u(.42), u(.2)); c.lineTo(u(.14), u(.5)); c.lineTo(u(.42), u(.8));
            c.moveTo(u(.58), u(.2)); c.lineTo(u(.86), u(.5)); c.lineTo(u(.58), u(.8));
            c.stroke(); return;
          }
          if (nombre === "datos") {
            c.lineWidth = u(.075);
            c.ellipse(u(.5), u(.24), u(.31), u(.1), 0, 0, Math.PI * 2);
            c.moveTo(u(.19), u(.24)); c.lineTo(u(.19), u(.76));
            c.moveTo(u(.81), u(.24)); c.lineTo(u(.81), u(.76));
            c.moveTo(u(.81), u(.76)); c.ellipse(u(.5), u(.76), u(.31), u(.1), 0, 0, Math.PI);
            c.moveTo(u(.81), u(.5)); c.ellipse(u(.5), u(.5), u(.31), u(.1), 0, 0, Math.PI);
            c.stroke(); return;
          }
          if (nombre === "ciclo") {
            c.lineWidth = u(.085);
            var R = u(.3), C = u(.5), flecha = function (th) {
              var ex = C + R * Math.cos(th), ey = C + R * Math.sin(th), tx = -Math.sin(th), ty = Math.cos(th), nx = Math.cos(th), ny = Math.sin(th);
              c.moveTo(ex + tx * u(.1), ey + ty * u(.1)); c.lineTo(ex + nx * u(.1) - tx * u(.02), ey + ny * u(.1) - ty * u(.02)); c.lineTo(ex - nx * u(.1) - tx * u(.02), ey - ny * u(.1) - ty * u(.02)); c.closePath();
            };
            c.arc(C, C, R, Math.PI * 1.08, Math.PI * 1.82); c.stroke();
            c.beginPath(); c.arc(C, C, R, Math.PI * .08, Math.PI * .82); c.stroke();
            c.beginPath(); flecha(Math.PI * 1.82); flecha(Math.PI * .82); c.fill(); return;
          }
          if (nombre === "chat") {
            c.lineWidth = u(.07);
            if (c.roundRect) c.roundRect(u(.13), u(.18), u(.74), u(.5), u(.12)); else c.rect(u(.13), u(.18), u(.74), u(.5));
            c.stroke();
            c.beginPath(); c.moveTo(u(.28), u(.64)); c.lineTo(u(.28), u(.86)); c.lineTo(u(.48), u(.66)); c.closePath(); c.fill();
            c.beginPath(); [.33, .5, .67].forEach(function (x) { c.moveTo(u(x + .06), u(.43)); c.arc(u(x), u(.43), u(.06), 0, Math.PI * 2); }); c.fill(); return;
          }
          if (nombre === "documento") {
            c.lineWidth = u(.065);
            c.moveTo(u(.24), u(.1)); c.lineTo(u(.6), u(.1)); c.lineTo(u(.78), u(.28)); c.lineTo(u(.78), u(.9)); c.lineTo(u(.24), u(.9)); c.closePath();
            c.moveTo(u(.6), u(.1)); c.lineTo(u(.6), u(.28)); c.lineTo(u(.78), u(.28));
            c.stroke();
            c.beginPath(); c.lineWidth = u(.05);
            c.moveTo(u(.35), u(.47)); c.lineTo(u(.67), u(.47)); c.moveTo(u(.35), u(.6)); c.lineTo(u(.67), u(.6)); c.moveTo(u(.35), u(.73)); c.lineTo(u(.56), u(.73));
            c.stroke();
          }
        }
        function muestrear(nombre) {
          var S = 220, off = document.createElement("canvas"); off.width = off.height = S;
          var c = off.getContext("2d"); dibujarForma(nombre, c, S);
          var d = c.getImageData(0, 0, S, S).data, cand = [];
          for (var y = 0; y < S; y += 2) for (var x = 0; x < S; x += 2) if (d[(y * S + x) * 4 + 3] > 120) cand.push([x / S, y / S]);
          for (var i = cand.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)), tmp = cand[i]; cand[i] = cand[j]; cand[j] = tmp; }
          var out = [];
          for (i = 0; i < N; i++) { var b = cand[i % cand.length]; out.push([b[0] + (Math.random() - .5) * .008, b[1] + (Math.random() - .5) * .008]); }
          return out;
        }
        function medir() {
          var r = cv.getBoundingClientRect(); L = r.width;
          cv.width = Math.round(L * dp); cv.height = Math.round(L * dp); cx.setTransform(dp, 0, 0, dp, 0, 0);
        }
        function aForma(nombre) {
          var f = FORMAS[nombre] || (FORMAS[nombre] = muestrear(nombre));
          PT.forEach(function (p, i) {
            p.tx = f[i][0]; p.ty = f[i][1];
            if (!quieto) { var a = Math.random() * 6.28, z = .004 + Math.random() * .012; p.vx += Math.cos(a) * z; p.vy += Math.sin(a) * z; }
            else { p.x = p.tx; p.y = p.ty; }
          });
          seguir2();
        }
        function pintar(ahora) {
          rf = 0;
          if (!verlo) return;
          var t = (ahora - tt0) / 1000, quietos = 0;
          cx.clearRect(0, 0, L, L);
          var lotes = [[], [], [], [], []];
          for (var i = 0; i < PT.length; i++) {
            var p = PT[i], ax = (p.tx + Math.sin(t * 1.2 + p.f) * .003 - p.x) * .05, ay = (p.ty + Math.cos(t + p.f) * .003 - p.y) * .05;
            var dx = p.x * L - pm.x, dy = p.y * L - pm.y, d2 = dx * dx + dy * dy;
            if (d2 < 6400) { var dn = Math.sqrt(d2) || 1, fz = (1 - dn / 80) * .006; ax += dx / dn * fz; ay += dy / dn * fz; }
            p.vx = (p.vx + ax) * .86; p.vy = (p.vy + ay) * .86; p.x += p.vx; p.y += p.vy;
            lotes[Math.max(0, Math.min(4, Math.floor(p.x * 5)))].push(p);
          }
          for (var k = 0; k < 5; k++) { cx.fillStyle = "rgba(" + COL[k] + ",.9)"; var Lk = lotes[k]; for (i = 0; i < Lk.length; i++) cx.fillRect(Lk[i].x * L, Lk[i].y * L, Lk[i].s, Lk[i].s); }
          if (!quieto) rf = requestAnimationFrame(pintar);
        }
        function seguir2() { if (!rf && verlo) rf = requestAnimationFrame(pintar); }
        medir();
        if (window.innerWidth < 1200) N = 1000;
        var ini = muestrear("asterisco");
        for (var i = 0; i < N; i++) { var a = Math.random() * 6.28, rr = .5 + Math.random() * .5; PT.push({ x: .5 + Math.cos(a) * rr, y: .5 + Math.sin(a) * rr, vx: 0, vy: 0, tx: ini[i][0], ty: ini[i][1], f: Math.random() * 6.28, s: Math.random() * .9 + 1.5 }); }
        FORMAS.asterisco = ini;
        alCambiar = aForma;
        if (activo > 0) aForma(items[activo].getAttribute("data-forma"));
        if (quieto) PT.forEach(function (p) { p.x = p.tx; p.y = p.ty; });
        new IntersectionObserver(function (es) { verlo = es[0].isIntersecting; seguir2(); }).observe(cv);
        if (window.matchMedia("(pointer: fine)").matches && !quieto) {
          cv.parentNode.addEventListener("pointermove", function (e) { var r = cv.getBoundingClientRect(); pm.x = e.clientX - r.left; pm.y = e.clientY - r.top; }, { passive: true });
          cv.parentNode.addEventListener("pointerleave", function () { pm.x = pm.y = -1e4; });
        }
        var rz = 0;
        window.addEventListener("resize", function () { clearTimeout(rz); rz = setTimeout(function () { medir(); seguir2(); }, 200); });
      };
      if ("requestIdleCallback" in window) requestIdleCallback(arrancar, { timeout: 1500 }); else setTimeout(arrancar, 600);
    }
  }
  function POLI_JDI() {
    return [[14.65,12.01,0,26.67,28.43,55.09,38.68,65.34,28.43,75.89,0,104.32,14.65,118.97,43.08,90.55,53.33,79.99,57.73,75.89,63.88,69.74,67.98,65.34,63.88,61.24,57.73,55.09,53.33,50.69,43.08,40.44],
      [72.67,0,51.87,0,51.87,40.44,62.12,50.69,66.52,55.09,72.67,61.24,76.77,65.34,72.67,69.74,66.52,75.89,62.12,79.99,51.87,90.55,51.87,130.98,72.67,130.98,72.67,90.55,101.1,118.97,115.75,104.32,87.33,75.89,127.76,75.89,127.76,55.09,87.33,55.09,115.75,26.67,101.1,12.01,72.67,40.44]];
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

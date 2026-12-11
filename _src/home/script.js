(function () {
  var quieto = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  // Hero: la consola de Claude responde, una tras otra, tres preguntas de una empresa (textos traducibles en .h8-esc)
  var chat = document.querySelector(".h8-chat");
  if (chat) {
    var qEl = chat.querySelector(".h8-q"), tEl = chat.querySelector(".h8-tools"), aEl = chat.querySelector(".h8-a");
    var fuentes = document.querySelectorAll(".h8-src span"), esc = document.querySelectorAll(".h8-esc > div"), timers = [], corriendo = false;
    var leer = function (n) {
      var d = esc[n % esc.length], v = [].map.call(d.querySelectorAll("span"), function (x) { return x.textContent; });
      return { q: v[0], t: [[d.getAttribute("data-s1"), v[1], v[2]], [d.getAttribute("data-s2"), v[3], v[4]]], a: v[5], c: [v[6], v[7]] };
    };
    var luz = function (k) { fuentes.forEach(function (f) { f.classList.toggle("on", f.getAttribute("data-s") === k); }); };
    var luego = function (ms, f) { timers.push(setTimeout(f, ms)); };
    var span = function (cls, txt) { var e = document.createElement("span"); if (cls) e.className = cls; e.textContent = txt; return e; };
    var citas = function (e) { var c = document.createElement("div"); c.className = "h8-c"; e.c.forEach(function (x) { c.appendChild(span("", x)); }); return c; };
    var herr = function (x) { var e = span("h8-tool", ""), em = document.createElement("em"); e.appendChild(document.createElement("i")); e.appendChild(document.createTextNode(x[1] + " ")); em.textContent = x[2]; e.appendChild(em); return e; };
    var correr = function (n, primera) {
      var e = leer(n), t = 0;
      chat.classList.remove("sale"); tEl.textContent = ""; aEl.textContent = ""; luz("");
      if (primera) { qEl.textContent = e.q; t = 300; }
      else {
        var k = 0, cur = span("cur", "");
        (function tipear() { k++; qEl.textContent = e.q.slice(0, k); qEl.appendChild(cur); if (k < e.q.length) luego(24, tipear); })();
        t = e.q.length * 24 + 350;
      }
      luego(t, function () { qEl.textContent = e.q; });
      e.t.forEach(function (x, j) {
        luego(t + j * 650, function () { luz(x[0]); var h = herr(x); tEl.appendChild(h); luego(520, function () { h.classList.add("ok"); }); });
      });
      t += e.t.length * 650 + 300;
      var pal = e.a.split(" ");
      luego(t, function () {
        luz(""); var k2 = 0;
        (function fluir() { k2++; aEl.textContent = pal.slice(0, k2).join(" "); if (k2 < pal.length) luego(32, fluir); else aEl.appendChild(citas(e)); })();
      });
      t += pal.length * 32 + 4400;
      luego(t, function () { chat.classList.add("sale"); });
      luego(t + 450, function () { correr(n + 1, false); });
    };
    var parar = function () { timers.forEach(clearTimeout); timers = []; corriendo = false; };
    var partir = function () { if (!corriendo) { corriendo = true; correr(0, true); } };
    if (!quieto && esc.length) {
      // parte cuando la consola está en pantalla y se detiene fuera de ella o con la pestaña oculta
      if ("IntersectionObserver" in window) {
        new IntersectionObserver(function (es) { if (es[0].isIntersecting && !document.hidden) partir(); else parar(); }).observe(chat);
      } else { partir(); }
      document.addEventListener("visibilitychange", function () { if (document.hidden) parar(); });
    }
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
        var COL = sv.classList.contains("sec-claro") ? ["109,40,217", "124,58,237", "155,97,164", "8,145,178", "4,150,130"] : ["196,139,208", "170,120,200", "140,140,210", "60,200,190", "38,224,192"];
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

  // Data Inmobiliaria: recorrido guiado por capturas reales (la página baja y se acerca a cada capacidad)
  (function(){
  var r=document.querySelector("[data-dvc]");if(!r)return;
  var modo=r.getAttribute("data-modo"),visor=r.querySelector(".dvc-visor"),foco=r.querySelector(".dvc-foco"),url=r.querySelector(".dvc-url"),desc=r.querySelector(".dvc-desc");
  var tabs=[].slice.call(r.querySelectorAll(".dvc-tab")),grupos=[].slice.call(r.querySelectorAll(".dvc-grupo")),capas={};
  [].forEach.call(r.querySelectorAll(".dvc-capa"),function(c){capas[c.getAttribute("data-capa")]=c});
  var quieto=matchMedia("(prefers-reduced-motion: reduce)").matches,s=0,v=0,tm=0,ver=false,DUR=modo==="mezcla"?6400:5600,cerca=false;
  r.style.setProperty("--dur",DUR/1000+"s");
  // La versión liviana carga primero; en pantallas grandes, la de alta resolución la reemplaza para los zoom
  function cargar(c){var im=c.querySelector("img[data-src]");if(im){im.src=im.getAttribute("data-src");im.removeAttribute("data-src");var hd=im.getAttribute("data-hd");
    if(hd&&visor.clientWidth*(window.devicePixelRatio||1)>900){var h=new Image();h.onload=function(){im.src=hd};h.src=hd}}}
  function caps(){return [].slice.call(grupos[s].querySelectorAll(".dvc-cap"))}
  function encuadrar(){
    var cap=caps()[v],f=JSON.parse(cap.getAttribute("data-f")),c=capas[f[0]],img=c.querySelector("img");
    for(var k in capas)capas[k].classList.toggle("activa",k===f[0]);
    url.textContent=c.getAttribute("data-url");
    if(!img){foco.classList.remove("on");return}
    var W=visor.clientWidth,H=visor.clientHeight,ar=img.getAttribute("height")/img.getAttribute("width"),iw=W,ih=W*ar;
    var x=f[1],y=f[2],w=f[3],h=f[4],sc,tx,ty;
    if(w>=.999){sc=Math.min(W/iw,H/(h*ih))}  // vista general: cabe completa, sin anillo
    else if(modo==="pagina"){sc=Math.max(1,H/ih);}
    else if(modo==="mezcla"){var base=Math.max(1,H/ih),fit=Math.min(W*.92/(w*iw),H*.88/(h*ih)),tope=f.length>5?f[5]:1.4;sc=Math.max(base,Math.min(fit,base*tope));}
    else{sc=Math.min(W*.9/(w*iw),H*.86/(h*ih));sc=Math.max(Math.min(sc,2.1),H/ih>1?H/ih:1)}
    tx=W/2-(x+w/2)*iw*sc;ty=H/2-(y+h/2)*ih*sc;
    var aw=iw*sc,ah=ih*sc;
    tx=aw<=W?(W-aw)/2:Math.min(0,Math.max(W-aw,tx));ty=ah<=H?(H-ah)/2:Math.min(0,Math.max(H-ah,ty));
    img.style.transform="translate("+tx.toFixed(1)+"px,"+ty.toFixed(1)+"px) scale("+sc.toFixed(4)+")";
    var entero=w>=.999;
    foco.classList.toggle("on",!entero);
    if(!entero){var p=6;foco.style.left=(tx+x*aw-p).toFixed(1)+"px";foco.style.top=(ty+y*ah-p).toFixed(1)+"px";foco.style.width=(w*aw+2*p).toFixed(1)+"px";foco.style.height=(h*ah+2*p).toFixed(1)+"px"}
  }
  function mostrar(ns,nv){s=ns;v=nv;
    tabs.forEach(function(t,i){t.setAttribute("aria-selected",i===s?"true":"false")});
    grupos.forEach(function(g,i){g.hidden=i!==s});
    caps().forEach(function(c,i){c.classList.remove("activo");void c.offsetWidth;c.classList.toggle("activo",i===v)});
    var act=caps()[v];if(desc)desc.textContent=act.querySelector(".d").textContent;
    // En el celular las opciones van en una fila que se desliza: la activa queda a la vista sin mover la página
    var fila=act.closest("ol");if(fila&&fila.scrollWidth>fila.clientWidth+4){var x=act.getBoundingClientRect().left-fila.getBoundingClientRect().left+fila.scrollLeft-20;fila.scrollTo({left:Math.max(0,x),behavior:quieto?"auto":"smooth"})}
    if(cerca)caps().forEach(function(c){cargar(capas[JSON.parse(c.getAttribute("data-f"))[0]])});
    encuadrar();
    clearTimeout(tm);if(!quieto&&ver&&!r.classList.contains("pausa"))tm=setTimeout(sig,DUR)}
  function sig(){var cs=caps();if(v+1<cs.length)mostrar(s,v+1);else mostrar((s+1)%grupos.length,0)}
  function ant(){if(v>0)mostrar(s,v-1);else{var g=(s-1+grupos.length)%grupos.length;mostrar(g,grupos[g].querySelectorAll(".dvc-cap").length-1)}}
  // Con el mouse sobre la imagen, la rueda recorre las secciones dentro de ella, además del avance solo.
  // Para no atrapar a quien solo va bajando: un gesto de rueda que partió moviendo la página la sigue moviendo,
  // la imagen tiene que verse casi entera, y en el primer o el último paso la rueda vuelve a mover la página.
  var acum=0,bloqueo=0,ultima=0,gesto="",tx0=null,ty0=0,apagar;
  visor.setAttribute("tabindex","0");visor.setAttribute("aria-label","Recorrido por Data Inmobiliaria: usa la rueda o las flechas para avanzar");
  function visible(){var b=visor.getBoundingClientRect();return (Math.min(b.bottom,innerHeight)-Math.max(b.top,0))/b.height>.8}
  function guiar(on){clearTimeout(apagar);r.classList.toggle("guiado",on);if(on)apagar=setTimeout(function(){r.classList.remove("guiado")},1400)}
  visor.addEventListener("wheel",function(e){
    var ahora=Date.now(),d=Math.abs(e.deltaY)>=Math.abs(e.deltaX)?e.deltaY:e.deltaX;
    if(ahora-ultima>300)gesto=visible()?"visor":"pagina";
    ultima=ahora;
    if(gesto!=="visor")return;
    var primero=s===0&&v===0,ultimo=s===grupos.length-1&&v===caps().length-1;
    if((d>0&&ultimo)||(d<0&&primero)){gesto="pagina";guiar(false);return}
    // Tras cada paso la rueda queda tomada hasta que se calma: la inercia de un trackpad no salta varios pasos
    e.preventDefault();guiar(true);if(ahora<bloqueo){bloqueo=Math.max(bloqueo,ahora+140);return}
    acum+=d;if(Math.abs(acum)<40)return;
    (acum>0?sig:ant)();acum=0;bloqueo=ahora+450},{passive:false});
  visor.addEventListener("pointerleave",function(){gesto="";acum=0;guiar(false)});
  // La rueda fuera de la imagen también cuenta: si la página venía bajando, el gesto sigue siendo de la página
  addEventListener("wheel",function(e){if(!visor.contains(e.target)){ultima=Date.now();gesto="pagina"}},{passive:true,capture:true});
  visor.addEventListener("keydown",function(e){
    if(e.key==="ArrowDown"||e.key==="ArrowRight"){e.preventDefault();sig()}
    else if(e.key==="ArrowUp"||e.key==="ArrowLeft"){e.preventDefault();ant()}});
  // En el celular, deslizar la imagen de lado avanza o retrocede
  visor.addEventListener("touchstart",function(e){tx0=e.touches[0].clientX;ty0=e.touches[0].clientY},{passive:true});
  visor.addEventListener("touchend",function(e){if(tx0===null)return;var dx=e.changedTouches[0].clientX-tx0,dy=e.changedTouches[0].clientY-ty0;
    if(Math.abs(dx)>45&&Math.abs(dx)>Math.abs(dy)*1.5)(dx<0?sig:ant)();tx0=null},{passive:true});
  tabs.forEach(function(t,i){t.addEventListener("click",function(){mostrar(i,0)})});
  grupos.forEach(function(g,i){[].forEach.call(g.querySelectorAll(".dvc-cap"),function(c,j){c.addEventListener("click",function(){mostrar(i,j)})})});
  r.addEventListener("pointerenter",function(){r.classList.add("pausa");clearTimeout(tm)});
  r.addEventListener("pointerleave",function(){r.classList.remove("pausa");mostrar(s,v)});
  var rz;addEventListener("resize",function(){clearTimeout(rz);rz=setTimeout(encuadrar,150)});
  [].forEach.call(r.querySelectorAll(".dvc-capa img"),function(im){im.addEventListener("load",function(){if(im.closest(".dvc-capa").classList.contains("activa"))encuadrar()})});
  new IntersectionObserver(function(e){ver=e[0].isIntersecting;if(ver)mostrar(s,v);else clearTimeout(tm)},{threshold:.3}).observe(r);
  new IntersectionObserver(function(e){if(e[0].isIntersecting&&!cerca){cerca=true;caps().forEach(function(c){cargar(capas[JSON.parse(c.getAttribute("data-f"))[0]])})}},{rootMargin:"600px"}).observe(r);
  mostrar(0,0);
})();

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

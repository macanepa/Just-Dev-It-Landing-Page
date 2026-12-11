"""Tres formas de mostrar Data Inmobiliaria en tres partes: ficha, mapa y chat (10-12-2026, para elegir).

    uv run --no-project --with fonttools --with brotli python -I _src/preview/construir_di_v9.py

Escribe en _preview/ (no se publica):
  di1.html  Pestañas y lista de capacidades: cada capacidad cambia la vista de la derecha; avanza sola.
  di2.html  Carrusel horizontal de tres paneles, cada uno con un mosaico de sus vistas; se desliza.
  di3.html  Galería grande con tira de miniaturas agrupadas por parte; avanza sola.
Las capturas salen de la Propuesta Comercial de DI (assets/images/di/v9), con dirección y rol desenfocados.
La normativa va rotulada "En desarrollo", igual que en la plataforma.
"""
import html
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "v5"))
import comun  # noqa: E402

RAIZ = comun.RAIZ
SAL = RAIZ / "_preview"
BASE_JS = (RAIZ / "_src" / "v5" / "base.js").read_text(encoding="utf-8")
IMG = "/assets/images/di/v9/"
ISO = ('<svg viewBox="0 0 128 131" aria-hidden="true" focusable="false"><polygon points="14.65 12.01 0 26.67 28.43 55.09 38.68 65.34 28.43 75.89 0 104.32 14.65 118.97 43.08 90.55 53.33 79.99 57.73 75.89 63.88 69.74 67.98 65.34 63.88 61.24 57.73 55.09 53.33 50.69 43.08 40.44 14.65 12.01"/>'
       '<polygon points="72.67 0 51.87 0 51.87 40.44 62.12 50.69 66.52 55.09 72.67 61.24 76.77 65.34 72.67 69.74 66.52 75.89 62.12 79.99 51.87 90.55 51.87 130.98 72.67 130.98 72.67 90.55 101.1 118.97 115.75 104.32 87.33 75.89 127.76 75.89 127.76 55.09 87.33 55.09 115.75 26.67 101.1 12.01 72.67 40.44 72.67 0"/></svg>')

# vista: (id, título, descripción, tipo, ajuste, ancho, alto, en_desarrollo)
VISTAS = {
    "ficha-general": ("Información general", "Avalúo fiscal, contribuciones, superficie, año y material de construcción.", "img", "contain", 900, 697, False),
    "ficha-ventas": ("Ventas históricas", "Cada compraventa inscrita de la propiedad, con su precio y su UF/m².", "img", "contain", 1000, 209, False),
    "ficha-copropiedad": ("Copropiedad", "Todas las unidades del edificio y su distribución por destino.", "img", "contain", 1000, 442, False),
    "ficha-normativa": ("Normativa del terreno", "Zona, altura máxima y lo que se puede construir según el plan regulador.", "img", "contain", 1000, 304, True),
    "ficha-mercado": ("Mercado de la zona", "Cómo se ha movido el UF/m² alrededor de la propiedad.", "img", "contain", 1000, 319, False),
    "ficha-publicacion": ("Historial del aviso", "Cada cambio de precio de la publicación, con su fecha.", "img", "contain", 640, 577, False),
    "mapa-isocrona": ("Isócronas y estadísticas", "Lo que queda a 10 minutos caminando, con promedio, mediana y dispersión del UF/m².", "img", "cover", 1400, 802, False),
    "mapa-zonas": ("Zonas comparadas", "Dos sectores lado a lado, cada uno con su distribución de precios.", "img", "cover", 1400, 573, False),
    "mapa-normativa": ("Normativa en el mapa", "Las zonas del plan regulador sobre cada predio.", "img", "cover", 1300, 652, True),
    "mapa-poligonos": ("Mi espacio", "Tus zonas y favoritos guardados, para volver a ellos.", "img", "cover", 1100, 724, False),
    "chat": ("Chat de Data Inmobiliaria", "Le escribes como a un colega y responde con las compraventas inscritas.", "chat", "", 0, 0, False),
    "conector": ("Conector de IA", "Claude, ChatGPT o Gemini conectados a los datos: un Context Core inmobiliario.", "conector", "", 0, 0, False),
}
PARTES = [
    ("ficha", "Ficha de la propiedad", "Todo lo de una propiedad, en una ficha",
     "Buscas una dirección y ves lo que dicen el SII, los Conservadores y los portales sobre ella, junto al mercado de la zona.",
     ["ficha-general", "ficha-ventas", "ficha-copropiedad", "ficha-normativa", "ficha-mercado", "ficha-publicacion"]),
    ("mapa", "Mapa", "El mercado, sobre el mapa",
     "Marcas una zona o una isócrona y tienes sus estadísticas al instante, con la nube de ventas, oferta y catastro.",
     ["mapa-isocrona", "mapa-zonas", "mapa-normativa", "mapa-poligonos"]),
    ("chat", "Chat e IA", "Pregúntale en tus palabras",
     "El chat de la plataforma y el conector para Claude, ChatGPT o Gemini. Responde con los datos y dice de dónde salen.",
     ["chat", "conector"]),
]

CHAT = f'''<div class="di8-chat dv-chat">
  <div class="di8-chat-top">{ISO}<span>Chat de Data Inmobiliaria</span></div>
  <div class="di8-q">¿Cuánto ha subido el m² de los departamentos en Providencia desde el 2000?</div>
  <div class="di8-paso"><i></i><span>Revisando compraventas inscritas</span></div>
  <div class="di8-a"><strong>+153%</strong><p>en UF/m², o sea, descontada la inflación: la mediana pasó de <b>29,7 a 75,0 UF/m²</b> entre 2000 y 2025.</p>
  <small>Departamentos vendidos en Providencia con compraventas inscritas: 323 ventas en 2000 y 1.929 en 2025.</small></div>
</div>'''
CONECTOR = f'''<div class="dv-con">
  <div class="di8-flujo">
    <div class="di8-col"><span>Claude</span><span>ChatGPT</span><span>Gemini</span></div><i class="di8-linea"></i>
    <div class="di8-nodo">{ISO}<b>Data Inmobiliaria</b><small>Context Core inmobiliario</small></div><i class="di8-linea"></i>
    <div class="di8-col"><span>SII</span><span>Conservadores</span><span>Portales</span></div>
  </div>
  <img src="/assets/images/di/di-conector-ia-720.webp" srcset="/assets/images/di/di-conector-ia-720.webp 720w, /assets/images/di/di-conector-ia.webp 1440w" sizes="760px" alt="Página del conector de IA de Data Inmobiliaria" width="720" height="430" loading="lazy" decoding="async" />
</div>'''


def vista(vid: str, clase: str = "dv-vista", extra: str = "") -> str:
    t, d, tipo, ajuste, w, h, dev = VISTAS[vid]
    marca = '<span class="dv-dev">En desarrollo</span>' if dev else ""
    if tipo == "chat":
        cuerpo = CHAT
    elif tipo == "conector":
        cuerpo = CONECTOR
    else:
        cuerpo = f'<img src="{IMG}{vid}.webp" alt="{html.escape(t)}: {html.escape(d)}" width="{w}" height="{h}" loading="lazy" decoding="async" />'
    return f'<figure class="{clase} dv-{tipo} dv-{ajuste or "html"}" data-v="{vid}"{extra}>{cuerpo}{marca}</figure>'


def miniatura(vid: str) -> str:
    t, d, tipo, ajuste, w, h, dev = VISTAS[vid]
    if tipo == "img":
        return f'<img src="{IMG}{vid}.webp" alt="" width="{w}" height="{h}" loading="lazy" decoding="async" />'
    return f'<span class="dv-mini-ic">{ISO}</span>'


CABEZA = '''<div class="sec-head">
            <div>
              <p class="kicker"><b>02</b><span>Producto propio</span></p>
              <h2 class="sec-title">Data Inmobiliaria, <span class="grad">la prueba en producción</span></h2>
            </div>
            <p class="sec-sub">Nuestra plataforma de datos del mercado inmobiliario chileno. La diseñamos, la construimos y la operamos: es lo mismo que hacemos para tu empresa.</p>
          </div>'''

CSS_COMUN = '''
.dv { overflow: hidden; }
.dv::before { content: ""; position: absolute; left: 50%; top: 14%; width: 1300px; height: 900px; transform: translateX(-50%); background: radial-gradient(closest-side, rgba(91, 124, 153, .24), transparent 70%); pointer-events: none; }
.dv-vista { margin: 0; position: relative; overflow: hidden; border-radius: 16px; }
.dv-img.dv-contain { display: grid; grid-template-rows: minmax(0, 1fr); grid-template-columns: minmax(0, 1fr); place-items: center; padding: clamp(14px, 2.4vw, 34px); background: #EEF2F6; }
.dv-img.dv-contain img { max-width: 100%; max-height: 100%; min-height: 0; width: auto; height: auto; border-radius: 12px; box-shadow: 0 14px 40px -18px rgba(15, 23, 42, .35); }
.dv-img.dv-cover { background: #E9EEF3; }
.dv-img.dv-cover img { width: 100%; height: 100%; object-fit: cover; object-position: left top; }
.dv-chat { display: grid; place-items: center; padding: clamp(16px, 3vw, 40px); background: radial-gradient(80% 90% at 70% 20%, #24375A, #14213A 70%); }
.dv-chat .di8-chat { width: min(100%, 560px); }
.dv-conector { background: radial-gradient(80% 90% at 30% 10%, #1F3150, #111B30 70%); padding: clamp(16px, 2.6vw, 34px) clamp(16px, 2.6vw, 34px) 0; }
.dv-con { display: flex; flex-direction: column; height: 100%; gap: 18px; }
.dv-con .di8-flujo { margin: 0 auto; width: min(100%, 560px); }
.dv-con img { width: 100%; height: auto; border-radius: 12px 12px 0 0; margin-top: auto; }
.dv-dev { position: absolute; top: 12px; right: 12px; font: 600 .68rem var(--font); letter-spacing: .02em; padding: 5px 10px; border-radius: 999px; color: #7A3A12; background: #FDE7D4; border: 1px solid #F5C9A3; }
.dv-mini-ic svg { width: 28px; height: 28px; fill: #8FAAC4; }
.etiqueta { position: fixed; left: 16px; bottom: 16px; z-index: 80; padding: 8px 14px; border-radius: 999px; background: #fff; color: #0B0B14; font: 600 .78rem var(--font); box-shadow: 0 10px 30px -10px rgba(0, 0, 0, .5); }
.espacio { height: 40vh; }
@keyframes entra { from { opacity: 0; transform: translateY(12px); } to { opacity: 1; transform: none; } }
'''

# ---------------------------------------------------------------- 1: pestañas y lista de capacidades
def opcion1() -> tuple[str, str, str]:
    tabs = "".join(f'<button class="dv1-tab" role="tab" type="button" data-s="{i}" aria-selected="{"true" if i == 0 else "false"}"><b>0{i + 1}</b>{p[1]}</button>' for i, p in enumerate(PARTES))
    grupos, visor = [], []
    for i, (pid, nom, tit, txt, vids) in enumerate(PARTES):
        items = "".join(f'<li><button type="button" class="dv1-cap" data-v="{v}"><span class="t">{VISTAS[v][0]}{"<em>En desarrollo</em>" if VISTAS[v][6] else ""}</span><span class="d">{VISTAS[v][1]}</span><i></i></button></li>' for v in vids)
        grupos.append(f'<div class="dv1-grupo" data-s="{i}"{"" if i == 0 else " hidden"}><h3>{tit}</h3><p>{txt}</p><ol role="list">{items}</ol></div>')
        visor += [vista(v) for v in vids]
    cuerpo = f'''<div class="dv1" data-dv1>
            <div class="dv1-tabs" role="tablist" aria-label="Partes de Data Inmobiliaria">{tabs}</div>
            <div class="dv1-cuerpo">
              <div class="dv1-lista">{"".join(grupos)}</div>
              <div class="dv1-visor">{"".join(visor)}</div>
            </div>
          </div>'''
    css = '''
.dv1-tabs { display: inline-flex; gap: 6px; padding: 6px; border-radius: 999px; border: 1px solid var(--line-2); background: rgba(255, 255, 255, .03); margin-bottom: 28px; max-width: 100%; overflow-x: auto; scrollbar-width: none; }
.dv1-tab { flex: none; }
.dv1-tab { display: inline-flex; align-items: center; gap: 10px; padding: 10px 18px; border-radius: 999px; border: 0; background: transparent; color: var(--ink-3); font-weight: 500; font-size: .92rem; cursor: pointer; transition: background-color .3s, color .3s; }
.dv1-tab b { font: 500 .68rem var(--mono); letter-spacing: .1em; color: var(--ink-4); }
.dv1-tab[aria-selected="true"] { background: #fff; color: #0B0B14; }
.dv1-tab[aria-selected="true"] b { color: #5B7C99; }
.dv1-cuerpo { display: grid; grid-template-columns: minmax(0, .72fr) minmax(0, 1.28fr); gap: clamp(24px, 4vw, 56px); align-items: start; }
.dv1-grupo h3 { font-size: clamp(1.3rem, 1.8vw, 1.6rem); margin-bottom: .6rem; }
.dv1-grupo > p { font-size: .96rem; color: var(--ink-2); margin-bottom: 1.2rem; }
.dv1-grupo ol { display: grid; gap: 4px; }
.dv1-cap { position: relative; display: grid; gap: 3px; width: 100%; text-align: left; padding: 12px 14px; border-radius: 14px; border: 1px solid transparent; background: transparent; color: inherit; cursor: pointer; overflow: hidden; transition: background-color .3s, border-color .3s; }
.dv1-cap .t { font-weight: 600; font-size: .96rem; color: var(--ink-2); display: flex; align-items: center; gap: 8px; }
.dv1-cap .t em { font-style: normal; font-size: .62rem; font-weight: 600; padding: 2px 8px; border-radius: 999px; color: #7A3A12; background: #FDE7D4; }
.dv1-cap .d { font-size: .84rem; color: var(--ink-4); display: none; }
.dv1-cap i { position: absolute; left: 14px; right: 14px; bottom: 6px; height: 2px; border-radius: 2px; background: rgba(255, 255, 255, .08); overflow: hidden; display: none; }
.dv1-cap i::after { content: ""; position: absolute; inset: 0; background: linear-gradient(90deg, #8FAAC4, #04C7AA); transform-origin: left; transform: scaleX(0); }
.dv1-cap.activo { background: rgba(255, 255, 255, .05); border-color: var(--line-2); padding-bottom: 18px; }
.dv1-cap.activo .t { color: var(--ink); }
.dv1-cap.activo .d, .dv1-cap.activo i { display: block; }
.dv1-cap.activo i::after { animation: llena var(--dur, 5s) linear forwards; }
.dv1.pausa .dv1-cap.activo i::after { animation-play-state: paused; }
@keyframes llena { to { transform: scaleX(1); } }
.dv1-visor { position: relative; aspect-ratio: 16 / 10.5; border-radius: 20px; overflow: hidden; border: 1px solid var(--line-2); box-shadow: 0 50px 120px -50px rgba(0, 0, 0, .9), 0 0 80px -40px rgba(91, 124, 153, .5); background: #0F1626; }
.dv1-visor .dv-vista { position: absolute; inset: 0; border-radius: 0; opacity: 0; visibility: hidden; transition: opacity .6s var(--ease), visibility .6s; }
.dv1-visor .dv-vista.activa { opacity: 1; visibility: visible; }
@media (max-width: 960px) { .dv1-cuerpo { grid-template-columns: 1fr; } .dv1-visor { order: -1; } .dv1-tab { padding: 9px 13px; font-size: .84rem; } }
'''
    js = '''(function(){
  var r=document.querySelector("[data-dv1]");if(!r)return;
  var tabs=[].slice.call(r.querySelectorAll(".dv1-tab")),grupos=[].slice.call(r.querySelectorAll(".dv1-grupo")),vistas=[].slice.call(r.querySelectorAll(".dv1-visor .dv-vista"));
  var quieto=matchMedia("(prefers-reduced-motion: reduce)").matches,s=0,v=0,tm=0,ver=false,DUR=5200;
  function caps(){return [].slice.call(grupos[s].querySelectorAll(".dv1-cap"))}
  function mostrar(ns,nv,auto){s=ns;v=nv;
    tabs.forEach(function(t,i){t.setAttribute("aria-selected",i===s?"true":"false")});
    grupos.forEach(function(g,i){g.hidden=i!==s});
    var cs=caps();cs.forEach(function(c,i){c.classList.remove("activo");void c.offsetWidth;c.classList.toggle("activo",i===v)});
    var id=cs[v].getAttribute("data-v");vistas.forEach(function(x){x.classList.toggle("activa",x.getAttribute("data-v")===id)});
    clearTimeout(tm);if(!quieto&&ver&&!r.classList.contains("pausa"))tm=setTimeout(sig,DUR)}
  function sig(){var cs=caps();if(v+1<cs.length)mostrar(s,v+1);else mostrar((s+1)%grupos.length,0)}
  r.style.setProperty("--dur",DUR/1000+"s");
  tabs.forEach(function(t,i){t.addEventListener("click",function(){mostrar(i,0)})});
  grupos.forEach(function(g,i){[].forEach.call(g.querySelectorAll(".dv1-cap"),function(c,j){c.addEventListener("click",function(){mostrar(i,j)})})});
  r.addEventListener("pointerenter",function(){r.classList.add("pausa");clearTimeout(tm)});
  r.addEventListener("pointerleave",function(){r.classList.remove("pausa");mostrar(s,v)});
  new IntersectionObserver(function(e){ver=e[0].isIntersecting;if(ver)mostrar(s,v);else clearTimeout(tm)},{threshold:.35}).observe(r);
  mostrar(0,0);
})();'''
    return cuerpo, css, js


# ---------------------------------------------------------------- 2: carrusel horizontal de paneles
def opcion2() -> tuple[str, str, str]:
    slides = []
    for i, (pid, nom, tit, txt, vids) in enumerate(PARTES):
        tiles = "".join(f'<div class="dv2-tile dv2-t{j}">{vista(v, "dv-vista")}<p><b>{VISTAS[v][0]}</b>{VISTAS[v][1]}</p></div>' for j, v in enumerate(vids))
        slides.append(f'''<article class="dv2-slide dv2-{pid}" aria-roledescription="diapositiva" aria-label="{i + 1} de 3: {nom}">
              <header><p class="dv2-n"><b>0{i + 1}</b> / 03 · {nom}</p><h3>{tit}</h3><p>{txt}</p></header>
              <div class="dv2-mosaico">{tiles}</div>
            </article>''')
    puntos = "".join(f'<button type="button" class="dv2-punto" data-i="{i}" aria-label="Ir a {p[1]}"><span>{p[1]}</span></button>' for i, p in enumerate(PARTES))
    cuerpo = f'''<div class="dv2" data-dv2>
            <div class="dv2-pista" tabindex="0" aria-label="Carrusel de Data Inmobiliaria">{"".join(slides)}</div>
            <div class="dv2-ctrl">
              <div class="dv2-puntos">{puntos}</div>
              <div class="dv2-flechas"><button type="button" class="dv2-ant" aria-label="Anterior">&larr;</button><button type="button" class="dv2-sig" aria-label="Siguiente">&rarr;</button></div>
            </div>
          </div>'''
    css = '''
.dv2-pista { display: grid; grid-auto-flow: column; grid-auto-columns: 88%; gap: 18px; overflow-x: auto; scroll-snap-type: x mandatory; scroll-behavior: smooth; padding-bottom: 6px; scrollbar-width: none; }
.dv2-pista::-webkit-scrollbar { display: none; }
.dv2-slide { scroll-snap-align: start; display: grid; grid-template-columns: minmax(0, .5fr) minmax(0, 1.5fr); gap: clamp(20px, 3vw, 44px); padding: clamp(22px, 3vw, 40px); border-radius: 26px; border: 1px solid var(--line); background: linear-gradient(180deg, rgba(255, 255, 255, .045), rgba(255, 255, 255, .012)); }
.dv2-slide header h3 { font-size: clamp(1.3rem, 1.8vw, 1.6rem); margin: .2rem 0 .7rem; }
.dv2-slide header > p:last-child { font-size: .95rem; color: var(--ink-2); }
.dv2-n { font: 500 .7rem var(--mono); letter-spacing: .12em; text-transform: uppercase; color: #9DB7CF; }
.dv2-n b { color: var(--gr-l); font-weight: 500; }
.dv2-mosaico { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); grid-auto-rows: minmax(120px, auto); gap: 12px; }
.dv2-tile { display: flex; flex-direction: column; gap: 8px; }
.dv2-tile .dv-vista { flex: 1; min-height: 150px; border: 1px solid var(--line-2); }
.dv2-tile .dv-img.dv-contain { padding: 10px; }
.dv2-tile .dv-img.dv-contain img { box-shadow: 0 8px 20px -12px rgba(15, 23, 42, .35); border-radius: 8px; }
.dv2-tile p { font-size: .78rem; color: var(--ink-4); line-height: 1.45; }
.dv2-tile p b { display: block; color: var(--ink); font-weight: 600; font-size: .86rem; }
.dv2-t0 { grid-column: span 2; grid-row: span 2; }
.dv2-t0 .dv-vista { min-height: 300px; }
.dv2-mapa .dv2-mosaico { grid-template-columns: minmax(0, 1.7fr) minmax(0, 1fr); }
.dv2-mapa .dv2-t0 { grid-column: 1; grid-row: span 3; }
.dv2-mapa .dv2-t0 .dv-vista { min-height: 420px; }
.dv2-chat .dv2-mosaico { grid-template-columns: repeat(2, minmax(0, 1fr)); }
.dv2-chat .dv2-t0 { grid-column: span 1; grid-row: auto; }
.dv2-chat .dv-vista { min-height: 440px; }
.dv2-ctrl { display: flex; align-items: center; justify-content: space-between; gap: 16px; margin-top: 20px; }
.dv2-puntos { display: flex; gap: 8px; flex-wrap: wrap; }
.dv2-punto { position: relative; padding: 8px 14px; border-radius: 999px; border: 1px solid var(--line-2); background: transparent; color: var(--ink-3); font-size: .84rem; cursor: pointer; transition: background-color .3s, color .3s; }
.dv2-punto.activo { background: #fff; color: #0B0B14; }
.dv2-flechas { display: flex; gap: 8px; }
.dv2-flechas button { width: 46px; height: 46px; border-radius: 50%; border: 1px solid var(--line-2); background: rgba(255, 255, 255, .03); color: var(--ink); font-size: 1.1rem; cursor: pointer; transition: background-color .25s, border-color .25s; }
.dv2-flechas button:hover { border-color: #8FAAC4; background: rgba(143, 170, 196, .12); }
@media (max-width: 960px) { .dv2-pista { grid-auto-columns: 92%; } .dv2-slide { grid-template-columns: 1fr; } .dv2-mosaico, .dv2-mapa .dv2-mosaico { grid-template-columns: 1fr 1fr; } .dv2-t0, .dv2-mapa .dv2-t0 { grid-column: span 2; grid-row: auto; } .dv2-mapa .dv2-t0 .dv-vista { min-height: 220px; } .dv2-chat .dv2-mosaico { grid-template-columns: 1fr; } .dv2-chat .dv2-t0 { grid-column: auto; } }
'''
    js = '''(function(){
  var r=document.querySelector("[data-dv2]");if(!r)return;
  var p=r.querySelector(".dv2-pista"),sl=[].slice.call(p.children),pts=[].slice.call(r.querySelectorAll(".dv2-punto")),act=0;
  function ir(i){act=(i+sl.length)%sl.length;p.scrollTo({left:sl[act].offsetLeft-p.offsetLeft,behavior:"smooth"})}
  r.querySelector(".dv2-ant").addEventListener("click",function(){ir(act-1)});
  r.querySelector(".dv2-sig").addEventListener("click",function(){ir(act+1)});
  pts.forEach(function(b,i){b.addEventListener("click",function(){ir(i)})});
  var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting&&e.intersectionRatio>.6){act=sl.indexOf(e.target);pts.forEach(function(b,i){b.classList.toggle("activo",i===act)})}})},{root:p,threshold:[.6]});
  sl.forEach(function(s){io.observe(s)});pts[0].classList.add("activo");
})();'''
    return cuerpo, css, js


# ---------------------------------------------------------------- 3: galería grande con tira de miniaturas
def opcion3() -> tuple[str, str, str]:
    todas = [(i, v) for i, p in enumerate(PARTES) for v in p[4]]
    visor = "".join(vista(v) for _, v in todas)
    grupos = []
    for i, (pid, nom, tit, txt, vids) in enumerate(PARTES):
        mins = "".join(f'<button type="button" class="dv3-mini" data-v="{v}" aria-label="{VISTAS[v][0]}">{miniatura(v)}<span>{VISTAS[v][0]}</span></button>' for v in vids)
        grupos.append(f'<div class="dv3-grupo"><p class="dv3-gn"><b>0{i + 1}</b> {nom}</p><div class="dv3-mins">{mins}</div></div>')
    datos = "".join(f'<span data-v="{v}" data-p="{PARTES[i][1]}" data-t="{html.escape(VISTAS[v][0])}" data-d="{html.escape(VISTAS[v][1])}"></span>' for i, v in todas)
    cuerpo = f'''<div class="dv3" data-dv3>
            <div class="dv3-visor">{visor}
              <div class="dv3-pie"><p class="dv3-p"></p><h3 class="dv3-t"></h3><p class="dv3-d"></p><i class="dv3-barra"></i></div>
            </div>
            <div class="dv3-tira">{"".join(grupos)}</div>
            <div hidden>{datos}</div>
          </div>'''
    css = '''
.dv3-visor { position: relative; aspect-ratio: 16 / 8.2; border-radius: 24px; overflow: hidden; border: 1px solid var(--line-2); background: #0F1626; box-shadow: 0 60px 140px -60px rgba(0, 0, 0, .95), 0 0 90px -40px rgba(91, 124, 153, .5); }
.dv3-visor .dv-vista { position: absolute; inset: 0; border-radius: 0; opacity: 0; visibility: hidden; transition: opacity .7s var(--ease), visibility .7s; }
.dv3-visor .dv-vista.activa { opacity: 1; visibility: visible; }
.dv3-visor .dv-img.dv-contain { padding-bottom: 120px; }
.dv3-pie { position: absolute; left: 0; right: 0; bottom: 0; padding: 70px clamp(20px, 3vw, 36px) 22px; background: linear-gradient(180deg, transparent, rgba(10, 14, 26, .92) 55%); pointer-events: none; }
.dv3-p { font: 500 .7rem var(--mono); letter-spacing: .12em; text-transform: uppercase; color: #9DB7CF; }
.dv3-t { font-size: clamp(1.15rem, 1.6vw, 1.45rem); margin: .2rem 0 .3rem; color: #fff; }
.dv3-d { font-size: .92rem; color: #CBD5E1; max-width: 40rem; }
.dv3-barra { position: absolute; left: 0; bottom: 0; height: 3px; width: 100%; background: rgba(255, 255, 255, .08); }
.dv3-barra::after { content: ""; position: absolute; inset: 0; background: linear-gradient(90deg, #8FAAC4, #04C7AA); transform-origin: left; transform: scaleX(0); }
.dv3-barra.corre::after { animation: llena var(--dur, 5s) linear forwards; }
.dv3.pausa .dv3-barra::after { animation-play-state: paused; }
@keyframes llena { to { transform: scaleX(1); } }
.dv3-tira { display: grid; grid-template-columns: 6fr 4fr 2fr; gap: 18px; margin-top: 18px; }
.dv3-gn { font: 500 .7rem var(--mono); letter-spacing: .12em; text-transform: uppercase; color: var(--ink-3); margin-bottom: 8px; }
.dv3-gn b { color: var(--gr-l); font-weight: 500; }
.dv3-mins { display: grid; grid-auto-flow: column; grid-auto-columns: 1fr; gap: 8px; }
.dv3-mini { display: grid; gap: 6px; padding: 0; border: 0; background: none; color: var(--ink-4); text-align: left; cursor: pointer; font-size: .72rem; }
.dv3-mini img, .dv3-mini .dv-mini-ic { display: grid; place-items: center; width: 100%; height: auto; aspect-ratio: 16 / 10; object-fit: cover; object-position: left top; border-radius: 10px; border: 1px solid var(--line-2); background: #EEF2F6; opacity: .55; transition: opacity .3s, border-color .3s, box-shadow .3s; }
.dv3-mini .dv-mini-ic { background: #1C2B42; }
.dv3-mini span { white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.dv3-mini:hover img, .dv3-mini:hover .dv-mini-ic { opacity: .85; }
.dv3-mini.activo img, .dv3-mini.activo .dv-mini-ic { opacity: 1; border-color: #8FAAC4; box-shadow: 0 0 0 2px rgba(143, 170, 196, .45); }
.dv3-mini.activo span { color: var(--ink); }
@media (max-width: 960px) { .dv3-visor { aspect-ratio: 4 / 3.4; } .dv3-tira { grid-template-columns: 1fr; } .dv3-mins { overflow-x: auto; grid-auto-columns: 120px; } }
'''
    js = '''(function(){
  var r=document.querySelector("[data-dv3]");if(!r)return;
  var vs=[].slice.call(r.querySelectorAll(".dv3-visor .dv-vista")),ms=[].slice.call(r.querySelectorAll(".dv3-mini")),ds=[].slice.call(r.querySelectorAll("[hidden] span[data-v]"));
  var P=r.querySelector(".dv3-p"),T=r.querySelector(".dv3-t"),D=r.querySelector(".dv3-d"),B=r.querySelector(".dv3-barra");
  var quieto=matchMedia("(prefers-reduced-motion: reduce)").matches,i=0,tm=0,ver=false,DUR=5200;
  r.style.setProperty("--dur",DUR/1000+"s");
  function ir(n){i=(n+ds.length)%ds.length;var d=ds[i],id=d.getAttribute("data-v");
    vs.forEach(function(x){x.classList.toggle("activa",x.getAttribute("data-v")===id)});
    ms.forEach(function(m){m.classList.toggle("activo",m.getAttribute("data-v")===id)});
    P.textContent=d.getAttribute("data-p");T.textContent=d.getAttribute("data-t");D.textContent=d.getAttribute("data-d");
    B.classList.remove("corre");void B.offsetWidth;
    clearTimeout(tm);if(!quieto&&ver&&!r.classList.contains("pausa")){B.classList.add("corre");tm=setTimeout(function(){ir(i+1)},DUR)}}
  ms.forEach(function(m){m.addEventListener("click",function(){ir(ds.findIndex(function(d){return d.getAttribute("data-v")===m.getAttribute("data-v")}))})});
  r.addEventListener("pointerenter",function(){r.classList.add("pausa");clearTimeout(tm)});
  r.addEventListener("pointerleave",function(){r.classList.remove("pausa");ir(i)});
  new IntersectionObserver(function(e){ver=e[0].isIntersecting;if(ver)ir(i);else clearTimeout(tm)},{threshold:.35}).observe(r);
  ir(0);
})();'''
    return cuerpo, css, js


def pagina(nombre: str, titulo: str, cuerpo: str, css: str, js: str) -> None:
    seccion = f'''    <main id="main-content">
      <section class="sec dv" id="data-inmobiliaria">
        <div class="wrap">
          {CABEZA}
          {cuerpo}
        </div>
      </section>
      <div class="espacio"></div>
    </main>'''
    texto = seccion + titulo + "".join(v[0] + v[1] for v in VISTAS.values()) + "".join(p[1] + p[2] + p[3] for p in PARTES)
    estilos = (comun.caras_poppins(texto) + comun.css("v5/base.css", "home/home.css") + comun.minificar_css(CSS_COMUN + css))
    doc = f'''<!DOCTYPE html>
<html lang="es-CL">
  <head>
    <meta charset="UTF-8" /><meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <meta name="robots" content="noindex" /><title>{titulo} · Data Inmobiliaria</title>
    <style>{estilos}</style>
  </head>
  <body>
{comun.encabezado("")}
{seccion}
    <p class="etiqueta">{titulo}</p>
    <script>{BASE_JS}
{js}</script>
  </body>
</html>
'''
    (SAL / f"{nombre}.html").write_text(doc, encoding="utf-8")
    print(f"_preview/{nombre}.html  {len(doc.encode()) // 1024} KB")


if __name__ == "__main__":
    pagina("di1", "Opción 1 · Pestañas con lista de capacidades", *opcion1())
    pagina("di2", "Opción 2 · Carrusel de tres paneles", *opcion2())
    pagina("di3", "Opción 3 · Galería con miniaturas", *opcion3())

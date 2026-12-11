"""Data Inmobiliaria como recorrido guiado sobre capturas reales (10-12-2026, sobre la opción 1 elegida).

    uv run --no-project --with fonttools --with brotli python -I _src/preview/construir_di_v10.py

Escribe en _preview/ (no se publica):
  di4.html  Recorrido con zoom: la cámara se acerca a cada parte de la página real y la marca.
  di6.html  Mezcla: la página se desplaza y se acerca 1,4 veces como máximo, lento, con el resto oscurecido.
  di5.html  Página que se desplaza: la página se ve completa a lo ancho, baja hasta cada parte y
            oscurece el resto.
Las capturas son las de página completa de la Presentación Comercial de DI (assets/images/di/v10),
sin el menú de usuario y con dirección, rol, direcciones de unidades e ID del aviso desenfocados.
"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "v5"))
import comun  # noqa: E402

RAIZ = comun.RAIZ
SAL = RAIZ / "_preview"
BASE_JS = (RAIZ / "_src" / "v5" / "base.js").read_text(encoding="utf-8")
IMG = "/assets/images/di/v10/"
ISO = ('<svg viewBox="0 0 128 131" aria-hidden="true" focusable="false"><polygon points="14.65 12.01 0 26.67 28.43 55.09 38.68 65.34 28.43 75.89 0 104.32 14.65 118.97 43.08 90.55 53.33 79.99 57.73 75.89 63.88 69.74 67.98 65.34 63.88 61.24 57.73 55.09 53.33 50.69 43.08 40.44 14.65 12.01"/>'
       '<polygon points="72.67 0 51.87 0 51.87 40.44 62.12 50.69 66.52 55.09 72.67 61.24 76.77 65.34 72.67 69.74 66.52 75.89 62.12 79.99 51.87 90.55 51.87 130.98 72.67 130.98 72.67 90.55 101.1 118.97 115.75 104.32 87.33 75.89 127.76 75.89 127.76 55.09 87.33 55.09 115.75 26.67 101.1 12.01 72.67 40.44 72.67 0"/></svg>')

# capas: imagen de página completa (o html) con su ruta en la barra del navegador
CAPAS = {
    "ficha": ("img", "ficha.webp", 1600, 2132, "datainmobiliaria.cl/reports/detalle_propiedad"),
    "copropiedad": ("img", "copropiedad.webp", 1600, 1651, "datainmobiliaria.cl/reports/detalle_propiedad · copropiedad"),
    "mercado": ("img", "mercado.webp", 1600, 1899, "datainmobiliaria.cl/reports/detalle_propiedad · mercado"),
    "normativa": ("img", "normativa.webp", 1648, 1165, "datainmobiliaria.cl/reports/detalle_propiedad · normativa"),
    "isocrona": ("img", "isocrona.webp", 1568, 898, "datainmobiliaria.cl/reports/mapa"),
    "zonas": ("img", "zonas.webp", 1600, 936, "datainmobiliaria.cl/reports/mapa"),
    "normamapa": ("img", "normativa-mapa.webp", 1562, 784, "datainmobiliaria.cl/reports/mapa · capas"),
    "poligonos": ("img", "poligonos.webp", 1600, 1140, "datainmobiliaria.cl/mi-espacio"),
    "chat": ("chat", "", 0, 0, "datainmobiliaria.cl · chat"),
    "conector": ("img", "conector.webp", 1600, 1333, "datainmobiliaria.cl/conector-ia"),
}
# (capa, x, y, ancho, alto) en fracciones de la imagen; None = la capa completa
PARTES = [
    ("ficha", "Ficha de la propiedad", "Todo lo de una propiedad, en una ficha",
     "Buscas por dirección o por rol y ves lo que dicen el SII, los Conservadores y los portales sobre ella, junto al mercado de la zona.", [
         ("Búsqueda por dirección o rol", "Comuna, manzana y predio, o directamente la dirección.", ("ficha", .06, .062, .88, .114)),
         ("Información general", "Avalúo fiscal, contribuciones, superficie, año, material y la vista satelital.", ("ficha", .064, .18, .872, .296)),
         ("Ventas históricas", "Cada compraventa inscrita de la propiedad, con su precio y su UF/m².", ("ficha", .064, .482, .872, .142)),
         ("Copropiedad", "Todas las unidades del edificio, su distribución por destino y sus ventas.", ("copropiedad", .064, .232, .872, .382)),
         ("Normativa del terreno", "Zona, altura máxima, lo que se puede construir y lo que ya está construido.", ("normativa", .015, .02, .97, .42)),
         ("Normas para tasar", "Lo que pide un informe de tasación según la ordenanza, listo para copiar.", ("normativa", .015, .43, .97, .55)),
         ("Mercado de la zona", "Cómo se ha movido el UF/m² alrededor y las ventas recientes.", ("mercado", .064, .42, .872, .238)),
     ]),
    ("mapa", "Mapa", "El mercado, sobre el mapa",
     "Marcas una zona o una isócrona y tienes sus estadísticas al instante, con la nube de ventas, oferta y catastro.", [
         ("Isócronas", "Lo que queda a 10 minutos caminando, con cada propiedad marcada.", ("isocrona", .25, .07, .44, .63)),
         ("Estadísticas al instante", "Promedio, mediana, cuartiles y dispersión del UF/m² de la zona.", ("zonas", .77, .045, .23, .68)),
         ("Zonas comparadas", "Dos sectores lado a lado, cada uno con su distribución de precios.", ("zonas", .17, .15, .58, .49)),
         ("Normativa en el mapa", "Las zonas del plan regulador sobre cada predio.", ("normamapa", 0, 0, 1, 1)),
         ("Mi espacio", "Tus zonas y favoritos guardados, para volver a ellos.", ("poligonos", .03, .18, .94, .8)),
     ]),
    ("chat", "Chat e IA", "Pregúntale en tus palabras",
     "El chat de la plataforma y el conector para Claude, ChatGPT o Gemini: un Context Core inmobiliario.", [
         ("Chat de Data Inmobiliaria", "Le escribes como a un colega y responde con las compraventas inscritas.", ("chat", 0, 0, 1, 1)),
         ("Conector de IA", "Conectas Claude, ChatGPT o Gemini y le preguntas por tasaciones, precios y comparables.", ("conector", .2, .04, .6, .44)),
         ("Cada cifra con su fuente", "Responde con los datos oficiales y dice de dónde salen.", ("conector", .25, .43, .5, .13)),
     ]),
]

CHAT = f'''<div class="dvc-chatbg"><div class="di8-chat dvc-chat">
  <div class="di8-chat-top">{ISO}<span>Chat de Data Inmobiliaria</span></div>
  <div class="di8-q">¿Cuánto ha subido el m² de los departamentos en Providencia desde el 2000?</div>
  <div class="di8-paso"><i></i><span>Revisando compraventas inscritas</span></div>
  <div class="di8-a"><strong>+153%</strong><p>en UF/m², o sea, descontada la inflación: la mediana pasó de <b>29,7 a 75,0 UF/m²</b> entre 2000 y 2025.</p>
  <small>Departamentos vendidos en Providencia con compraventas inscritas: 323 ventas en 2000 y 1.929 en 2025.</small></div>
</div></div>'''

CABEZA = '''<div class="sec-head">
            <div>
              <p class="kicker"><b>02</b><span>Producto propio</span></p>
              <h2 class="sec-title">Data Inmobiliaria, <span class="grad">la prueba en producción</span></h2>
            </div>
            <p class="sec-sub">Nuestra plataforma de datos del mercado inmobiliario chileno. La diseñamos, la construimos y la operamos: es lo mismo que hacemos para tu empresa.</p>
          </div>'''

CSS = '''
.dv { overflow: hidden; }
.dv::before { content: ""; position: absolute; left: 50%; top: 14%; width: 1300px; height: 900px; transform: translateX(-50%); background: radial-gradient(closest-side, rgba(91, 124, 153, .24), transparent 70%); pointer-events: none; }
.dvc-tabs { display: inline-flex; gap: 6px; padding: 6px; border-radius: 999px; border: 1px solid var(--line-2); background: rgba(255, 255, 255, .03); margin-bottom: 28px; max-width: 100%; overflow-x: auto; scrollbar-width: none; }
.dvc-tab { flex: none; display: inline-flex; align-items: center; gap: 10px; padding: 10px 18px; border-radius: 999px; border: 0; background: transparent; color: var(--ink-3); font-weight: 500; font-size: .92rem; cursor: pointer; transition: background-color .3s, color .3s; }
.dvc-tab b { font: 500 .68rem var(--mono); letter-spacing: .1em; color: var(--ink-4); }
.dvc-tab[aria-selected="true"] { background: #fff; color: #0B0B14; }
.dvc-tab[aria-selected="true"] b { color: #5B7C99; }
.dvc-cuerpo { display: grid; grid-template-columns: minmax(0, .68fr) minmax(0, 1.32fr); gap: clamp(24px, 4vw, 56px); align-items: start; }
.dvc-grupo h3 { font-size: clamp(1.3rem, 1.8vw, 1.6rem); margin-bottom: .6rem; }
.dvc-grupo > p { font-size: .96rem; color: var(--ink-2); margin-bottom: 1.2rem; }
.dvc-grupo ol { display: grid; gap: 4px; }
.dvc-cap { position: relative; display: grid; gap: 3px; width: 100%; text-align: left; padding: 11px 14px; border-radius: 14px; border: 1px solid transparent; background: transparent; color: inherit; cursor: pointer; overflow: hidden; transition: background-color .3s, border-color .3s; }
.dvc-cap .t { font-weight: 600; font-size: .95rem; color: var(--ink-3); }
.dvc-cap .d { font-size: .84rem; color: var(--ink-4); display: none; }
.dvc-cap i { position: absolute; left: 14px; right: 14px; bottom: 6px; height: 2px; border-radius: 2px; background: rgba(255, 255, 255, .08); overflow: hidden; display: none; }
.dvc-cap i::after { content: ""; position: absolute; inset: 0; background: linear-gradient(90deg, #8FAAC4, #04C7AA); transform-origin: left; transform: scaleX(0); }
.dvc-cap:hover .t { color: var(--ink-2); }
.dvc-cap.activo { background: rgba(255, 255, 255, .05); border-color: var(--line-2); padding-bottom: 18px; }
.dvc-cap.activo .t { color: var(--ink); }
.dvc-cap.activo .d, .dvc-cap.activo i { display: block; }
.dvc-cap.activo i::after { animation: llena var(--dur, 5s) linear forwards; }
.dvc.pausa .dvc-cap.activo i::after { animation-play-state: paused; }
@keyframes llena { to { transform: scaleX(1); } }
/* el navegador y su cámara */
.dvc-nav { border-radius: 18px; overflow: hidden; border: 1px solid var(--line-2); background: #0F1626; box-shadow: 0 50px 120px -50px rgba(0, 0, 0, .9), 0 0 90px -40px rgba(91, 124, 153, .55); }
.dvc-bar { display: flex; align-items: center; gap: 7px; height: 36px; padding: 0 14px; background: #121A2B; border-bottom: 1px solid var(--line); }
.dvc-bar i { width: 9px; height: 9px; border-radius: 50%; background: rgba(255, 255, 255, .14); }
.dvc-url { margin-left: 10px; font-size: .72rem; color: var(--ink-3); padding: 3px 12px; border-radius: 6px; background: rgba(255, 255, 255, .05); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.dvc-visor { position: relative; aspect-ratio: 16 / 10; overflow: hidden; background: #F2F5F8; }
.dvc-capa { position: absolute; inset: 0; opacity: 0; visibility: hidden; transition: opacity .55s var(--ease), visibility .55s; }
.dvc-capa.activa { opacity: 1; visibility: visible; }
.dvc-capa img { position: absolute; left: 0; top: 0; width: 100%; height: auto; max-width: none; transform-origin: 0 0; will-change: transform; transition: transform 1.1s cubic-bezier(.65, 0, .25, 1); }
.dvc-foco { position: absolute; z-index: 2; border-radius: 14px; pointer-events: none; opacity: 0; box-shadow: 0 0 0 2px #04C7AA, 0 0 0 7px rgba(4, 199, 170, .18);
  transition: left 1.1s cubic-bezier(.65, 0, .25, 1), top 1.1s cubic-bezier(.65, 0, .25, 1), width 1.1s cubic-bezier(.65, 0, .25, 1), height 1.1s cubic-bezier(.65, 0, .25, 1), opacity .4s; }
.dvc-foco.on { opacity: 1; }
.dvc[data-modo="mezcla"] .dvc-capa img, .dvc[data-modo="mezcla"] .dvc-foco { transition-duration: 1.6s; transition-timing-function: cubic-bezier(.4, 0, .2, 1); }
.dvc[data-modo="mezcla"] .dvc-foco { box-shadow: 0 0 0 2px #04C7AA, 0 0 0 7px rgba(4, 199, 170, .18), 0 0 0 4000px rgba(10, 14, 26, .34); }
.dvc[data-modo="pagina"] .dvc-foco { box-shadow: 0 0 0 2px #04C7AA, 0 0 0 7px rgba(4, 199, 170, .18), 0 0 0 4000px rgba(10, 14, 26, .38); }
.dvc-chatbg { position: absolute; inset: 0; display: grid; place-items: center; padding: clamp(16px, 3vw, 40px); background: radial-gradient(80% 90% at 70% 20%, #24375A, #14213A 70%); }
.dvc-chat { width: min(100%, 560px); }
.dvc-chatbg .di8-q, .dvc-chatbg .di8-paso, .dvc-chatbg .di8-a { opacity: 0; }
.dvc-capa.activa .di8-q { animation: sube .5s var(--ease) .3s both; }
.dvc-capa.activa .di8-paso { animation: sube .4s var(--ease) 1s both; }
.dvc-capa.activa .di8-a { animation: sube .6s var(--ease) 1.9s both; }
.etiqueta { position: fixed; left: 16px; bottom: 16px; z-index: 80; padding: 8px 14px; border-radius: 999px; background: #fff; color: #0B0B14; font: 600 .78rem var(--font); box-shadow: 0 10px 30px -10px rgba(0, 0, 0, .5); }
.espacio { height: 40vh; }
@media (max-width: 960px) { .dvc-cuerpo { grid-template-columns: 1fr; } .dvc-visual { order: -1; } .dvc-visor { aspect-ratio: 4 / 3.3; } .dvc-tab { padding: 9px 13px; font-size: .84rem; } }
@media (prefers-reduced-motion: reduce) { .dvc-capa img, .dvc-foco { transition: none; } .dvc-chatbg .di8-q, .dvc-chatbg .di8-paso, .dvc-chatbg .di8-a { opacity: 1; animation: none !important; } }
'''

JS = '''(function(){
  var r=document.querySelector("[data-dvc]");if(!r)return;
  var modo=r.getAttribute("data-modo"),visor=r.querySelector(".dvc-visor"),foco=r.querySelector(".dvc-foco"),url=r.querySelector(".dvc-url");
  var tabs=[].slice.call(r.querySelectorAll(".dvc-tab")),grupos=[].slice.call(r.querySelectorAll(".dvc-grupo")),capas={};
  [].forEach.call(r.querySelectorAll(".dvc-capa"),function(c){capas[c.getAttribute("data-capa")]=c});
  var quieto=matchMedia("(prefers-reduced-motion: reduce)").matches,s=0,v=0,tm=0,ver=false,DUR=modo==="mezcla"?6400:5600,cerca=false;
  r.style.setProperty("--dur",DUR/1000+"s");
  function cargar(c){var im=c.querySelector("img[data-src]");if(im){im.src=im.getAttribute("data-src");im.removeAttribute("data-src")}}
  function caps(){return [].slice.call(grupos[s].querySelectorAll(".dvc-cap"))}
  function encuadrar(){
    var cap=caps()[v],f=JSON.parse(cap.getAttribute("data-f")),c=capas[f[0]],img=c.querySelector("img");
    for(var k in capas)capas[k].classList.toggle("activa",k===f[0]);
    url.textContent=c.getAttribute("data-url");
    if(!img){foco.classList.remove("on");return}
    var W=visor.clientWidth,H=visor.clientHeight,ar=img.getAttribute("height")/img.getAttribute("width"),iw=W,ih=W*ar;
    var x=f[1],y=f[2],w=f[3],h=f[4],sc,tx,ty;
    if(w>=.999&&h>=.999){sc=Math.min(W/iw,H/ih)}
    else if(modo==="pagina"){sc=Math.max(1,H/ih);}
    else if(modo==="mezcla"){var base=Math.max(1,H/ih),fit=Math.min(W*.92/(w*iw),H*.88/(h*ih));sc=Math.max(base,Math.min(fit,base*1.4));}
    else{sc=Math.min(W*.9/(w*iw),H*.86/(h*ih));sc=Math.max(Math.min(sc,2.1),H/ih>1?H/ih:1)}
    tx=W/2-(x+w/2)*iw*sc;ty=H/2-(y+h/2)*ih*sc;
    var aw=iw*sc,ah=ih*sc;
    tx=aw<=W?(W-aw)/2:Math.min(0,Math.max(W-aw,tx));ty=ah<=H?(H-ah)/2:Math.min(0,Math.max(H-ah,ty));
    img.style.transform="translate("+tx.toFixed(1)+"px,"+ty.toFixed(1)+"px) scale("+sc.toFixed(4)+")";
    var entero=w>=.999&&h>=.999;
    foco.classList.toggle("on",!entero);
    if(!entero){var p=6;foco.style.left=(tx+x*aw-p).toFixed(1)+"px";foco.style.top=(ty+y*ah-p).toFixed(1)+"px";foco.style.width=(w*aw+2*p).toFixed(1)+"px";foco.style.height=(h*ah+2*p).toFixed(1)+"px"}
  }
  function mostrar(ns,nv){s=ns;v=nv;
    tabs.forEach(function(t,i){t.setAttribute("aria-selected",i===s?"true":"false")});
    grupos.forEach(function(g,i){g.hidden=i!==s});
    caps().forEach(function(c,i){c.classList.remove("activo");void c.offsetWidth;c.classList.toggle("activo",i===v)});
    if(cerca)caps().forEach(function(c){cargar(capas[JSON.parse(c.getAttribute("data-f"))[0]])});
    encuadrar();
    clearTimeout(tm);if(!quieto&&ver&&!r.classList.contains("pausa"))tm=setTimeout(sig,DUR)}
  function sig(){var cs=caps();if(v+1<cs.length)mostrar(s,v+1);else mostrar((s+1)%grupos.length,0)}
  tabs.forEach(function(t,i){t.addEventListener("click",function(){mostrar(i,0)})});
  grupos.forEach(function(g,i){[].forEach.call(g.querySelectorAll(".dvc-cap"),function(c,j){c.addEventListener("click",function(){mostrar(i,j)})})});
  r.addEventListener("pointerenter",function(){r.classList.add("pausa");clearTimeout(tm)});
  r.addEventListener("pointerleave",function(){r.classList.remove("pausa");mostrar(s,v)});
  var rz;addEventListener("resize",function(){clearTimeout(rz);rz=setTimeout(encuadrar,150)});
  [].forEach.call(r.querySelectorAll(".dvc-capa img"),function(im){im.addEventListener("load",function(){if(im.closest(".dvc-capa").classList.contains("activa"))encuadrar()})});
  new IntersectionObserver(function(e){ver=e[0].isIntersecting;if(ver)mostrar(s,v);else clearTimeout(tm)},{threshold:.3}).observe(r);
  new IntersectionObserver(function(e){if(e[0].isIntersecting&&!cerca){cerca=true;caps().forEach(function(c){cargar(capas[JSON.parse(c.getAttribute("data-f"))[0]])})}},{rootMargin:"600px"}).observe(r);
  mostrar(0,0);
})();'''


def cuerpo(modo: str) -> str:
    tabs = "".join(f'<button class="dvc-tab" role="tab" type="button" aria-selected="{"true" if i == 0 else "false"}"><b>0{i + 1}</b>{p[1]}</button>' for i, p in enumerate(PARTES))
    grupos = []
    for i, (pid, nom, tit, txt, caps) in enumerate(PARTES):
        items = "".join(f'<li><button type="button" class="dvc-cap" data-f=\'{json.dumps(list(f))}\'><span class="t">{t}</span><span class="d">{d}</span><i></i></button></li>' for t, d, f in caps)
        grupos.append(f'<div class="dvc-grupo"{"" if i == 0 else " hidden"}><h3>{tit}</h3><p>{txt}</p><ol role="list">{items}</ol></div>')
    capas = []
    for cid, (tipo, arch, w, h, ruta) in CAPAS.items():
        if tipo == "chat":
            capas.append(f'<div class="dvc-capa" data-capa="{cid}" data-url="{ruta}">{CHAT}</div>')
        else:
            capas.append(f'<div class="dvc-capa" data-capa="{cid}" data-url="{ruta}"><img data-src="{IMG}{arch}" alt="" width="{w}" height="{h}" decoding="async" /></div>')
    return f'''<div class="dvc" data-dvc data-modo="{modo}">
            <div class="dvc-tabs" role="tablist" aria-label="Partes de Data Inmobiliaria">{tabs}</div>
            <div class="dvc-cuerpo">
              <div class="dvc-lista">{"".join(grupos)}</div>
              <div class="dvc-visual"><div class="dvc-nav" role="img" aria-label="Capturas reales de Data Inmobiliaria">
                <div class="dvc-bar" aria-hidden="true"><i></i><i></i><i></i><span class="dvc-url">datainmobiliaria.cl</span></div>
                <div class="dvc-visor">{"".join(capas)}<span class="dvc-foco" aria-hidden="true"></span></div>
              </div></div>
            </div>
          </div>'''


def pagina(nombre: str, titulo: str, modo: str) -> None:
    seccion = f'''    <main id="main-content">
      <section class="sec dv" id="data-inmobiliaria">
        <div class="wrap">
          {CABEZA}
          {cuerpo(modo)}
        </div>
      </section>
      <div class="espacio"></div>
    </main>'''
    texto = seccion + titulo
    estilos = comun.caras_poppins(texto) + comun.css("v5/base.css", "home/home.css") + comun.minificar_css(CSS)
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
{JS}</script>
  </body>
</html>
'''
    (SAL / f"{nombre}.html").write_text(doc, encoding="utf-8")
    print(f"_preview/{nombre}.html  {len(doc.encode()) // 1024} KB")


if __name__ == "__main__":
    pagina("di4", "Recorrido con zoom", "zoom")
    pagina("di5", "Página que se desplaza", "pagina")
    pagina("di6", "Mezcla: página que se desplaza con acercamiento suave", "mezcla")

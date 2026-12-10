"""Tres propuestas de hero para que Joaquín elija (no se publican: _preview/ no lo publica Jekyll).

    uv run --no-project --with fonttools --with brotli python -I _src/preview/construir_previews.py

Escribe _preview/a.html (del blanco a la profundidad), b.html (linterna de contexto) y
c.html (del caos al orden). Cada una: hero + el manifiesto, con la base v5.
"""
import pathlib
import random
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "v5"))
import comun  # noqa: E402

RAIZ = comun.RAIZ
SAL = RAIZ / "_preview"
SAL.mkdir(exist_ok=True)
BASE_JS = (RAIZ / "_src" / "v5" / "base.js").read_text(encoding="utf-8")

H1A, H1B = "Consultora de software,", "datos e IA en Chile"
LEAD = "Construimos software a medida y la capa de contexto que conecta la IA con los datos de tu empresa. Trabajas directo con quienes lo programan."
MAN = ("Hoy la IA es un experto que no sabe nada de tu empresa. Nosotros le damos el contexto: tus datos, tus documentos y tus procesos, "
       "con los permisos que cada persona ya tiene.")

CONSOLA = '''<div class="pc">
  <div class="pc-bar"><i></i><i></i><i></i><span>Claude · conectado a tu Context Core</span></div>
  <div class="pc-q">¿Qué contratos con proveedores vencen este trimestre y quién es el responsable de cada uno?</div>
  <div class="pc-t"><span>Consultando el ERP</span><span>Leyendo contratos en Drive</span><span>Cruzando con el CRM</span></div>
  <div class="pc-a">Encontré los contratos que vencen este trimestre. Te los dejo con su responsable y la cláusula de renovación de cada uno.<div class="pc-c"><span>[1] Contrato marco de proveedores</span><span>[2] ERP · maestro de proveedores</span></div></div>
</div>'''

CONSOLA_CSS = '''
.pc{border-radius:22px;padding:18px;display:flex;flex-direction:column;gap:12px;font-size:.88rem;line-height:1.5}
.pc-bar{display:flex;align-items:center;gap:7px;padding-bottom:10px;border-bottom:1px solid var(--pc-line);font-size:.74rem;color:var(--pc-mut)}
.pc-bar i{width:9px;height:9px;border-radius:50%;background:var(--pc-dot)}.pc-bar span{margin-left:8px}
.pc-q{align-self:flex-end;max-width:90%;padding:11px 13px;border-radius:16px 16px 6px 16px;background:var(--pc-q);color:var(--pc-qt);opacity:0;animation:pop .5s var(--ease) .9s forwards}
.pc-t{display:flex;flex-direction:column;gap:7px}.pc-t span{align-self:flex-start;padding:7px 11px;border-radius:10px;font-size:.78rem;border:1px solid var(--pc-line);color:var(--pc-mut);opacity:0;animation:pop .4s var(--ease) forwards}
.pc-t span::before{content:"✓ ";color:#04C7AA;font-weight:700}
.pc-t span:nth-child(1){animation-delay:1.6s}.pc-t span:nth-child(2){animation-delay:2.1s}.pc-t span:nth-child(3){animation-delay:2.6s}
.pc-a{max-width:94%;padding:12px 14px;border-radius:16px 16px 16px 6px;border:1px solid var(--pc-line);color:var(--pc-at);opacity:0;animation:pop .5s var(--ease) 3.2s forwards}
.pc-c{display:flex;flex-wrap:wrap;gap:6px;margin-top:9px}.pc-c span{font-size:.7rem;padding:3px 9px;border-radius:999px;color:#05806F;background:rgba(4,199,170,.1);border:1px solid rgba(4,199,170,.3)}
@keyframes pop{from{opacity:0;transform:translateY(10px) scale(.98)}to{opacity:1;transform:none}}
'''


def pagina(nombre: str, titulo: str, css: str, cuerpo: str, js: str = "", clase: str = "") -> None:
    texto = cuerpo + titulo + MAN
    estilos = comun.caras_poppins(texto) + comun.css("v5/base.css") + comun.minificar_css(css)
    html = f'''<!DOCTYPE html>
<html lang="es-CL">
  <head>
    <meta charset="UTF-8" /><meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <meta name="robots" content="noindex" /><title>{titulo} · propuesta de hero</title>
    <style>{estilos}</style>
  </head>
  <body class="{clase}">
{cuerpo}
    <script>{BASE_JS}
{js}</script>
  </body>
</html>
'''
    (SAL / f"{nombre}.html").write_text(html, encoding="utf-8")
    print(f"_preview/{nombre}.html  {len(html.encode()) // 1024} KB")


def manifiesto(clase=""):
    return f'''    <section class="pman {clase}"><div class="wrap"><p class="kicker">Por qué Context Core</p><h2 class="pman-t">{MAN}</h2></div></section>
    <section class="pfill"><div class="wrap"><p class="kicker">01 Qué hacemos</p><h2 class="sec-title">Software, datos e IA <span class="grad">que se usan todos los días</span></h2></div></section>
'''


# ---------------------------------------------------------------- A: del blanco a la profundidad
CSS_A = CONSOLA_CSS + '''
@property --fondo{syntax:'<color>';inherits:true;initial-value:#F6F5F1}
@property --tinta{syntax:'<color>';inherits:true;initial-value:#0B0B14}
@property --tinta2{syntax:'<color>';inherits:true;initial-value:#3F4354}
html{--fondo:#F6F5F1;--tinta:#0B0B14;--tinta2:#3F4354}
body{background:var(--fondo);color:var(--tinta2)}
body::before{opacity:.06;mix-blend-mode:multiply}
@supports (animation-timeline: scroll()){
  html{animation:inmersion linear both;animation-timeline:scroll(root);animation-range:30vh 130vh}
  @keyframes inmersion{to{--fondo:#0A0E1A;--tinta:#F1F5F9;--tinta2:#94A3B8}}
}
.site-header .nav-container{background:color-mix(in srgb,var(--fondo) 70%,transparent);border-color:color-mix(in srgb,var(--tinta) 12%,transparent)}
.nav-link{color:var(--tinta2)}.nav-link:hover,.nav-link.active{color:var(--tinta);background:color-mix(in srgb,var(--tinta) 7%,transparent)}
.nav-brand a{display:grid}.nav-brand img{grid-area:1/1}.nav-brand .oscuro{opacity:1}.nav-brand .claro{opacity:0}
@supports (animation-timeline: scroll()){.nav-brand .oscuro{animation:logo-sale linear both;animation-timeline:scroll(root);animation-range:30vh 130vh}.nav-brand .claro{animation:logo-entra linear both;animation-timeline:scroll(root);animation-range:30vh 130vh}@keyframes logo-sale{to{opacity:0}}@keyframes logo-entra{to{opacity:1}}}
.ah{position:relative;min-height:100svh;display:flex;align-items:center;padding:140px 0 80px;overflow:hidden}
.ah-blobs{position:absolute;inset:0;z-index:0;pointer-events:none;filter:blur(60px) saturate(140%)}
.ah-blobs i{position:absolute;border-radius:50%;mix-blend-mode:multiply;opacity:.75}
.ah-blobs i:nth-child(1){width:46vw;height:46vw;right:-6vw;top:-8vw;background:#B794F6;animation:b1 16s ease-in-out infinite alternate}
.ah-blobs i:nth-child(2){width:38vw;height:38vw;right:12vw;top:18vw;background:#5EEAD4;animation:b2 19s ease-in-out infinite alternate}
.ah-blobs i:nth-child(3){width:30vw;height:30vw;right:-4vw;top:24vw;background:#F9A8D4;animation:b3 14s ease-in-out infinite alternate}
@keyframes b1{to{transform:translate(-8vw,6vw) scale(1.15)}}@keyframes b2{to{transform:translate(6vw,-5vw) scale(.9)}}@keyframes b3{to{transform:translate(-10vw,-4vw) scale(1.2)}}
.ah .wrap{position:relative;z-index:1;display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,.75fr);gap:48px;align-items:end}
.ah h1{font-size:clamp(3.2rem,8.4vw,8.6rem);line-height:.92;letter-spacing:-.055em;color:var(--tinta)}
.ah h1 span{display:block;animation:sube 1.1s var(--ease) both}.ah h1 span+span{animation-delay:.12s}
.ah h1 .grad{background:linear-gradient(100deg,#7C3AED 0%,#9B61A4 40%,#06B6D4 75%,#04C7AA 100%);-webkit-background-clip:text;background-clip:text;color:transparent}
@keyframes sube{from{opacity:0;transform:translateY(.5em) skewY(4deg)}to{opacity:1;transform:none}}
.ah-lead{font-size:1.15rem;line-height:1.6;color:var(--tinta2);max-width:34rem;margin:28px 0 30px;animation:sube 1s var(--ease) .3s both}
.ah-ctas{display:flex;gap:12px;flex-wrap:wrap;animation:sube 1s var(--ease) .4s both}
.ah .btn5--ghost{color:var(--tinta);border-color:color-mix(in srgb,var(--tinta) 20%,transparent);background:transparent}
.ah-side{animation:sube 1.2s var(--ease) .5s both}
.ah .pc{--pc-line:rgba(11,11,20,.08);--pc-mut:#5B6172;--pc-dot:rgba(11,11,20,.15);--pc-q:#0B0B14;--pc-qt:#fff;--pc-at:#262A38;background:rgba(255,255,255,.72);backdrop-filter:blur(18px) saturate(160%);-webkit-backdrop-filter:blur(18px) saturate(160%);border:1px solid rgba(255,255,255,.8);box-shadow:0 30px 80px -30px rgba(76,29,149,.35),0 10px 30px -15px rgba(0,0,0,.15)}
.ah-scroll{position:absolute;left:var(--pad);bottom:28px;z-index:1;font-size:.78rem;letter-spacing:.14em;text-transform:uppercase;color:var(--tinta2)}
.pman{padding:22vh 0 12vh}.pman .kicker{color:#04C7AA}
.pman-t{font-size:clamp(2rem,4.6vw,4.2rem);line-height:1.1;letter-spacing:-.032em;color:var(--tinta);max-width:1120px}
.pfill{padding:10vh 0 60vh}.pfill .sec-title{color:var(--tinta)}
@media (max-width:960px){.ah .wrap{grid-template-columns:1fr}.ah h1{font-size:clamp(2.8rem,13vw,4.4rem)}}
@media (prefers-reduced-motion:reduce){.ah-blobs i,.ah h1 span,.ah-lead,.ah-ctas,.ah-side{animation:none!important}}
'''
LOGOS = '<img class="claro" src="/assets/images/Desktop/logo-principal-blanco.svg" alt="Logo Just Dev It" width="140" height="50" /><img class="oscuro" src="/assets/images/Desktop/logo-principal-negro.svg" alt="" width="140" height="50" />'
ENC_CLARO = comun.encabezado("").replace('<img src="/assets/images/Desktop/logo-principal-blanco.svg" alt="Logo Just Dev It" width="140" height="50" />', LOGOS)
CUERPO_A = ENC_CLARO + f'''
    <main id="main-content">
      <section class="ah">
        <div class="ah-blobs" aria-hidden="true"><i></i><i></i><i></i></div>
        <div class="wrap">
          <div>
            <h1><span>{H1A}</span> <span class="grad">{H1B}</span></h1>
            <p class="ah-lead">{LEAD}</p>
            <div class="ah-ctas"><a class="btn5 btn5--primary" href="/#contacto">Cotizar proyecto</a><a class="btn5 btn5--ghost" href="/servicios/capa-de-contexto-ia/">Conoce Context Core</a></div>
          </div>
          <div class="ah-side">{CONSOLA}</div>
        </div>
        <p class="ah-scroll">Baja para sumergirte</p>
      </section>
{manifiesto()}    </main>'''

# ---------------------------------------------------------------- B: linterna de contexto
PALABRAS = ["ERP", "CRM", "Drive", "BigQuery", "contrato_marco.pdf", "maestro_proveedores", "cartola", "presupuesto",
            "ventas por sociedad", "RUT", "SII", "CMF", "orden de compra", "cotización", "política de crédito", "acta de directorio",
            "inventario", "remuneraciones", "facturas", "SharePoint", "correo", "planilla", "KPI", "flujo de caja", "Excel",
            "pedidos", "despachos", "reclamos", "minuta", "anexo", "boleta", "cliente activo", "margen", "stock", "licitación"]
random.seed(7)
muro = " ".join(f'<span class="s{random.randint(1, 4)}">{random.choice(PALABRAS)}</span>' for _ in range(420))
CSS_B = CONSOLA_CSS + '''
@property --lx{syntax:'<percentage>';inherits:true;initial-value:20%}
@property --ly{syntax:'<percentage>';inherits:true;initial-value:30%}
.bh{position:relative;min-height:100svh;display:grid;place-items:center;padding:140px 0 80px;overflow:hidden;text-align:center;
  --lx:20%;--ly:30%;animation:barrido 4.2s cubic-bezier(.45,0,.2,1) .4s both}
@keyframes barrido{0%{--lx:8%;--ly:20%}35%{--lx:85%;--ly:35%}70%{--lx:30%;--ly:75%}100%{--lx:50%;--ly:42%}}
.bh.manual{animation:none}
.bh-muro{position:absolute;inset:-20px;z-index:0;padding:20px;font:500 15px/2.1 var(--mono);color:#1E2640;text-align:justify;word-spacing:14px;overflow:hidden;user-select:none}
.bh-muro .s1{font-size:12px}.bh-muro .s2{font-size:15px}.bh-muro .s3{font-size:19px;font-weight:700}.bh-muro .s4{font-size:13px;opacity:.7}
.bh-muro--luz{color:transparent;background:linear-gradient(120deg,#C48BD0,#26E0C0 60%,#F9A8D4);-webkit-background-clip:text;background-clip:text;
  -webkit-mask-image:radial-gradient(260px circle at var(--lx) var(--ly),#000 0%,rgba(0,0,0,.55) 45%,transparent 72%);mask-image:radial-gradient(260px circle at var(--lx) var(--ly),#000 0%,rgba(0,0,0,.55) 45%,transparent 72%)}
.bh-halo{position:absolute;inset:0;z-index:0;pointer-events:none;background:radial-gradient(340px circle at var(--lx) var(--ly),rgba(155,97,164,.22),transparent 70%)}
.bh-in{position:relative;z-index:1;max-width:1000px;padding:0 var(--pad)}
.bh-pill{display:inline-flex;gap:8px;align-items:center;padding:6px 14px;border-radius:999px;border:1px solid var(--line-2);background:rgba(10,14,26,.7);color:var(--ink-2);font-size:.82rem;margin-bottom:26px;backdrop-filter:blur(8px)}
.bh h1{font-size:clamp(3rem,7.4vw,7.4rem);line-height:.95;letter-spacing:-.05em;text-shadow:0 10px 60px rgba(10,14,26,.9)}
.bh h1 span{display:block}
.bh-lead{margin:26px auto 30px;max-width:40rem;font-size:1.15rem;color:var(--ink-2);text-shadow:0 2px 20px #0A0E1A}
.bh-ctas{display:flex;gap:12px;justify-content:center;flex-wrap:wrap}
.bh-hint{margin-top:34px;font-size:.78rem;letter-spacing:.14em;text-transform:uppercase;color:var(--ink-4)}
.pman{padding:16vh 0 10vh}.pman-t{font-size:clamp(2rem,4.6vw,4.2rem);line-height:1.1;letter-spacing:-.032em;max-width:1120px}
.pfill{padding:10vh 0 60vh}
@media (hover:none){.bh{animation:barrido 9s ease-in-out infinite alternate}}
@media (prefers-reduced-motion:reduce){.bh{animation:none}}
'''
CUERPO_B = comun.encabezado("") + f'''
    <main id="main-content">
      <section class="bh" id="linterna">
        <div class="bh-muro" aria-hidden="true">{muro}</div>
        <div class="bh-muro bh-muro--luz" aria-hidden="true">{muro}</div>
        <div class="bh-halo" aria-hidden="true"></div>
        <div class="bh-in">
          <span class="bh-pill">✳ Context Core · IA conectada a tus datos</span>
          <h1><span>{H1A}</span> <span class="grad">{H1B}</span></h1>
          <p class="bh-lead">{LEAD}</p>
          <div class="bh-ctas"><a class="btn5 btn5--primary magnetic" href="/#contacto">Cotizar proyecto</a><a class="btn5 btn5--ghost" href="/servicios/capa-de-contexto-ia/">Conoce Context Core</a></div>
          <p class="bh-hint">Mueve el cursor: así se ve tu empresa para una IA sin contexto</p>
        </div>
      </section>
{manifiesto()}    </main>'''
JS_B = '''(function(){var h=document.getElementById("linterna");if(!h||matchMedia("(hover:none)").matches)return;var f=0;
h.addEventListener("pointermove",function(e){if(f)return;f=requestAnimationFrame(function(){var r=h.getBoundingClientRect();h.classList.add("manual");
h.style.setProperty("--lx",((e.clientX-r.left)/r.width*100).toFixed(1)+"%");h.style.setProperty("--ly",((e.clientY-r.top)/r.height*100).toFixed(1)+"%");f=0;});},{passive:true});})();'''

# ---------------------------------------------------------------- C: del caos al orden
def letras(texto, base_i=0, clase=""):
    """Cada letra en su span (para la animación) y cada palabra en un span que no se corta."""
    palabras, i = [], base_i
    for palabra in texto.split(" "):
        spans = []
        for ch in palabra:
            x = random.randint(-420, 420); y = random.randint(-260, 260); r = random.randint(-90, 90)
            spans.append(f'<span class="l{clase}" style="--x:{x}px;--y:{y}px;--r:{r}deg;--i:{i}">{ch}</span>')
            i += 1
        palabras.append('<span class="pw">' + "".join(spans) + "</span>")
        i += 1
    return " ".join(palabras)
random.seed(11)
pal_a = letras(H1A)
pal_b = letras(H1B, len(H1A), "")
CSS_C = CONSOLA_CSS + '''
body{background:#FBFAF7;color:#3F4354}
body::before{opacity:.05;mix-blend-mode:multiply}
.site-header .nav-container{background:rgba(251,250,247,.75);border-color:rgba(11,11,20,.08)}
.nav-link{color:#3F4354}.nav-link:hover,.nav-link.active{color:#0B0B14;background:rgba(11,11,20,.05)}
.nav-brand .claro{display:none}
.ch{position:relative;min-height:100svh;display:flex;align-items:center;padding:140px 0 80px;overflow:hidden;
  background-image:radial-gradient(rgba(11,11,20,.09) 1px,transparent 1px);background-size:22px 22px}
.ch .wrap{display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,.7fr);gap:48px;align-items:center}
.ch h1{font-size:clamp(2.8rem,6.4vw,6.6rem);line-height:.98;letter-spacing:-.05em;color:#0B0B14}
.ch h1 .ln{display:block}.ch .pw{display:inline-block;white-space:nowrap}
.ch .l{display:inline-block;will-change:transform;animation:orden 1.25s cubic-bezier(.2,.9,.2,1) both;animation-delay:calc(var(--i) * 22ms + .15s);transition:translate .35s cubic-bezier(.2,.9,.2,1)}
@keyframes orden{0%{opacity:0;transform:translate(var(--x),var(--y)) rotate(var(--r)) scale(.6);color:#9B61A4}60%{opacity:1;color:#04C7AA}100%{transform:none;color:inherit}}
.ch .marca{background:linear-gradient(#DFFF4F,#DFFF4F) no-repeat 0 88%/0% .42em;-webkit-box-decoration-break:clone;box-decoration-break:clone;animation:marcador .8s cubic-bezier(.6,0,.2,1) 1.9s forwards}
@keyframes marcador{to{background-size:100% .42em}}
.ch-lead{font-size:1.15rem;line-height:1.6;max-width:34rem;margin:28px 0 30px;opacity:0;animation:aparece .8s ease 1.6s forwards}
.ch-ctas{display:flex;gap:12px;flex-wrap:wrap;opacity:0;animation:aparece .8s ease 1.8s forwards}
.ch .btn5--ghost{color:#0B0B14;border-color:rgba(11,11,20,.18);background:transparent}
@keyframes aparece{to{opacity:1}}
.ch .pc{--pc-line:rgba(11,11,20,.08);--pc-mut:#5B6172;--pc-dot:rgba(11,11,20,.15);--pc-q:#0B0B14;--pc-qt:#fff;--pc-at:#262A38;background:#fff;border:1px solid rgba(11,11,20,.08);box-shadow:0 30px 70px -30px rgba(11,11,20,.25);transform:rotate(-2deg)}
.pman{padding:18vh 0 10vh;background:#0A0E1A}.pman-t{font-size:clamp(2rem,4.6vw,4.2rem);line-height:1.1;letter-spacing:-.032em;max-width:1120px}
.pfill{padding:10vh 0 60vh;background:#0A0E1A}
@media (max-width:960px){.ch .wrap{grid-template-columns:1fr}.ch h1{font-size:clamp(2.5rem,11vw,4rem)}}
@media (prefers-reduced-motion:reduce){.ch .l,.ch-lead,.ch-ctas,.ch .marca{animation:none!important;opacity:1;transform:none}.ch .marca{background-size:100% .42em}}
'''
CUERPO_C = ENC_CLARO + f'''
    <main id="main-content">
      <section class="ch" id="caos">
        <div class="wrap">
          <div>
            <h1 aria-label="{H1A} {H1B}"><span class="ln" aria-hidden="true">{pal_a}</span><span class="ln" aria-hidden="true"><span class="marca">{pal_b}</span></span></h1>
            <p class="ch-lead">{LEAD}</p>
            <div class="ch-ctas"><a class="btn5 btn5--primary magnetic" href="/#contacto">Cotizar proyecto</a><a class="btn5 btn5--ghost" href="/servicios/capa-de-contexto-ia/">Conoce Context Core</a></div>
          </div>
          <div>{CONSOLA}</div>
        </div>
      </section>
{manifiesto()}    </main>'''
JS_C = '''(function(){if(!matchMedia("(pointer:fine)").matches||matchMedia("(prefers-reduced-motion:reduce)").matches)return;
var L=[].slice.call(document.querySelectorAll("#caos .l")),f=0;document.getElementById("caos").addEventListener("pointermove",function(e){if(f)return;f=requestAnimationFrame(function(){
L.forEach(function(l){var r=l.getBoundingClientRect(),dx=r.left+r.width/2-e.clientX,dy=r.top+r.height/2-e.clientY,d=Math.sqrt(dx*dx+dy*dy);
if(d<140){var k=(140-d)/140*22;l.style.translate=(dx/d*k).toFixed(1)+"px "+(dy/d*k).toFixed(1)+"px";}else if(l.style.translate)l.style.translate="";});f=0;});},{passive:true});})();'''

pagina("a", "Del blanco a la profundidad", CSS_A, CUERPO_A)
pagina("b", "Linterna de contexto", CSS_B, CUERPO_B, JS_B)
pagina("c", "Del caos al orden", CSS_C, CUERPO_C, JS_C)

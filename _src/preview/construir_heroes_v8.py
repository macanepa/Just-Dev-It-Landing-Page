"""Tres heros para que Joaquín elija (10-12-2026, ronda 8). No se publican: _preview/ no lo publica Jekyll.

    uv run --no-project --with fonttools --with brotli python -I _src/preview/construir_heroes_v8.py

Cada opción cambia la idea, no la terminación:
  h1.html  El producto en primer plano: hoja blanca, titular y una consola que responde preguntas reales
           de una empresa, una tras otra, consultando ERP, Drive, CRM, planillas y correo.
  h2.html  Tipográfico y centrado, sin partículas: titular grande, una línea que rota los sistemas que se
           conectan y un horizonte oscuro con borde de luz donde empieza el resto del sitio.
  h3.html  El asterisco como protagonista, en oscuro y centrado: miles de puntos de datos que llegan y
           arman el isotipo detrás del titular (los puntos bajo el texto se atenúan para que se lea).
Las tres: titular real, legible sin tocar nada, sin inclinaciones ni estados a medio camino por scroll,
con versión para "menos movimiento" y el lienzo cargado después de la primera pintura.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "v5"))
import comun  # noqa: E402

RAIZ = comun.RAIZ
SAL = RAIZ / "_preview"
SAL.mkdir(exist_ok=True)
BASE_JS = (RAIZ / "_src" / "v5" / "base.js").read_text(encoding="utf-8")

H1A, H1B = "Consultora de software,", "datos e IA en Chile"
LEAD = ("Construimos software a medida y la capa de contexto que conecta la IA con los datos de tu empresa. "
        "<strong>Trabajas directo con quienes lo programan.</strong>")
MAN = ("Hoy la IA es un experto que no sabe nada de tu empresa. Nosotros le damos el contexto: tus datos, tus documentos y tus procesos, "
       "con los permisos que cada persona ya tiene.")
POLI = ("[[14.65,12.01,0,26.67,28.43,55.09,38.68,65.34,28.43,75.89,0,104.32,14.65,118.97,43.08,90.55,53.33,79.99,57.73,75.89,63.88,69.74,67.98,65.34,63.88,61.24,57.73,55.09,53.33,50.69,43.08,40.44],"
        "[72.67,0,51.87,0,51.87,40.44,62.12,50.69,66.52,55.09,72.67,61.24,76.77,65.34,72.67,69.74,66.52,75.89,62.12,79.99,51.87,90.55,51.87,130.98,72.67,130.98,72.67,90.55,101.1,118.97,115.75,104.32,87.33,75.89,127.76,75.89,127.76,55.09,87.33,55.09,115.75,26.67,101.1,12.01,72.67,40.44]]")

CLIENTES = '''<ul class="cl" role="list">
  <li><img class="l-phc" src="/assets/images/Desktop/logo-phc-blanco.webp" alt="Pacific Hydro Chile" width="104" height="40" /></li>
  <li><img class="l-contego" src="/assets/images/Desktop/logo-contego-blanco.webp" alt="Contego" width="129" height="24" /></li>
  <li><img class="l-macal" src="/assets/images/Desktop/macal.svg" alt="Macal" width="104" height="21" /></li>
  <li><img class="l-ese" src="/assets/images/Desktop/ese.png" alt="ESE Business School, Universidad de los Andes" width="30" height="34" /></li>
</ul>'''

LOGOS = ('<img class="logo-claro" src="/assets/images/Desktop/logo-principal-blanco.svg" alt="Logo Just Dev It" width="140" height="50" />'
         '<img class="logo-oscuro" src="/assets/images/Desktop/logo-principal-negro.svg" alt="" width="140" height="50" />')
ENC = comun.encabezado("")
ENC_CLARO = ENC.replace('<img src="/assets/images/Desktop/logo-principal-blanco.svg" alt="Logo Just Dev It" width="140" height="50" />', LOGOS) \
               .replace('<header class="site-header" role="banner">', '<header class="site-header sobre-claro" role="banner">')

COMUN_CSS = '''
.cl{display:flex;align-items:center;gap:22px 48px;flex-wrap:wrap}
.cl img{width:auto;opacity:.6;transition:opacity .25s}.cl li:hover img{opacity:.95}
.cl .l-phc{height:36px}.cl .l-contego{height:21px}.cl .l-macal{height:19px}.cl .l-ese{height:34px;border-radius:5px}
.claro .cl img{filter:brightness(0);opacity:.55}.claro .cl .l-ese{filter:grayscale(1) contrast(1.2);opacity:.75}
.eyebrow{display:inline-flex;align-items:center;gap:.6rem;padding:.36rem .6rem .36rem .4rem;border-radius:999px;font-size:.84rem;font-weight:500}
.eyebrow b{padding:.16rem .58rem;border-radius:999px;font-size:.72rem;font-weight:600}
.lead strong{font-weight:600}
@keyframes sube{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}
@keyframes linea{from{transform:translateY(105%)}to{transform:none}}
.ln{display:block;overflow:hidden;padding-bottom:.08em;margin-bottom:-.08em}.ln>span{display:inline-block;animation:linea 1.1s cubic-bezier(.2,.9,.1,1) both}
.ln+.ln>span{animation-delay:.1s}
.g6{background:linear-gradient(100deg,#6D28D9 0%,#9B61A4 38%,#0891B2 72%,#04C7AA 100%);-webkit-background-clip:text;background-clip:text;color:transparent;-webkit-text-fill-color:transparent}
.g6d{background:linear-gradient(100deg,#E9D5FF 0%,#D8A6E4 30%,#8FB8F0 65%,#5EEAD4 100%);-webkit-background-clip:text;background-clip:text;color:transparent;-webkit-text-fill-color:transparent}
.nav-brand a{display:grid}.nav-brand img{grid-area:1/1;transition:opacity .35s}.nav-brand .logo-oscuro{opacity:0}
.site-header.sobre-claro .nav-brand .logo-claro{opacity:0}.site-header.sobre-claro .nav-brand .logo-oscuro{opacity:1}
.site-header.sobre-claro .nav-container{background:rgba(255,255,255,.66);border-color:rgba(11,11,20,.08);box-shadow:0 10px 30px -18px rgba(11,11,20,.25)}
.site-header.sobre-claro .nav-link{color:#3F4354}.site-header.sobre-claro .nav-link:hover{color:#0B0B14;background:rgba(11,11,20,.06)}
.site-header.sobre-claro .hamburger-line{background:#0B0B14}.site-header.sobre-claro .nav-toggle{border-color:rgba(11,11,20,.18)}
.site-header .nav-container,.site-header .nav-link{transition:background-color .35s,border-color .35s,color .35s,box-shadow .35s}
.pman{padding:clamp(96px,14vh,150px) 0 18vh}.pman .kicker{color:var(--gr-l)}
.pman-t{font-size:clamp(2rem,4.4vw,4rem);line-height:1.1;letter-spacing:-.032em;max-width:1120px;color:var(--ink)}
.pman-t em{font-style:normal;background:var(--grad);-webkit-background-clip:text;background-clip:text;color:transparent}
.etiqueta{position:fixed;left:16px;bottom:16px;z-index:80;padding:8px 14px;border-radius:999px;background:#0B0B14;color:#fff;font:600 .78rem var(--font);box-shadow:0 10px 30px -10px rgba(0,0,0,.5)}
@media (prefers-reduced-motion:reduce){.ln>span{animation:none}}
'''

MANIFIESTO = ('    <section class="pman"><div class="wrap"><p class="kicker">Por qué Context Core</p><h2 class="pman-t">'
              'Hoy la IA es un experto que no sabe nada de tu empresa. Nosotros le <em>damos el contexto:</em> tus datos, tus documentos '
              'y tus procesos, con los permisos que cada persona ya tiene.</h2></div></section>\n')

JS_CLARO = '''(function(){var h=document.querySelector("[data-hoja]"),c=document.querySelector(".site-header");
if(h&&c&&"IntersectionObserver" in window){new IntersectionObserver(function(e){c.classList.toggle("sobre-claro",e[0].isIntersecting)},{rootMargin:"0px 0px -92% 0px"}).observe(h)}})();'''


def pagina(nombre: str, titulo: str, css: str, cuerpo: str, js: str = "") -> None:
    texto = cuerpo + titulo + MAN + "Opción 123 · ¿?¡!áéíóúñÁÉÍÓÚÑ→✓"
    estilos = comun.caras_poppins(texto) + comun.css("v5/base.css") + comun.minificar_css(COMUN_CSS + css)
    html = f'''<!DOCTYPE html>
<html lang="es-CL">
  <head>
    <meta charset="UTF-8" /><meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <meta name="robots" content="noindex" /><title>{titulo} · opción de hero</title>
    <style>{estilos}</style>
  </head>
  <body>
{cuerpo}
    <p class="etiqueta">{titulo}</p>
    <script>{BASE_JS}
{js}</script>
  </body>
</html>
'''
    (SAL / f"{nombre}.html").write_text(html, encoding="utf-8")
    print(f"_preview/{nombre}.html  {len(html.encode()) // 1024} KB")


def titular(clase_acento: str) -> str:
    return (f'<h1 class="tt"><span class="ln"><span>{H1A}</span></span> '
            f'<span class="ln"><span class="{clase_acento}">{H1B}</span></span></h1>')


# ------------------------------------------------------------------ 1: el producto en primer plano
CSS1 = '''
.o1{position:relative;background:var(--bg)}
.o1-hoja{position:relative;min-height:100svh;display:flex;flex-direction:column;justify-content:center;overflow:hidden;
  padding:clamp(108px,13vh,140px) 0 clamp(24px,3.5vh,36px);background:#F6F5F1;color:#3F4354;border-radius:0 0 44px 44px}
.o1-hoja::before{content:"";position:absolute;inset:0;pointer-events:none;background-image:radial-gradient(rgba(11,11,20,.07) 1px,transparent 1px);background-size:24px 24px;
  -webkit-mask-image:linear-gradient(180deg,#000,transparent 80%);mask-image:linear-gradient(180deg,#000,transparent 80%)}
.o1-aura{position:absolute;inset:-10%;pointer-events:none;filter:blur(90px) saturate(130%)}
.o1-aura i{position:absolute;border-radius:50%;mix-blend-mode:multiply;opacity:.4}
.o1-aura i:nth-child(1){width:40vw;height:40vw;right:0;top:0;background:#B794F6;animation:a1 18s ease-in-out infinite alternate}
.o1-aura i:nth-child(2){width:32vw;height:32vw;right:20vw;top:20vw;background:#5EEAD4;animation:a2 21s ease-in-out infinite alternate}
.o1-aura i:nth-child(3){width:24vw;height:24vw;right:2vw;top:26vw;background:#F9A8D4;animation:a1 16s ease-in-out infinite alternate-reverse}
@keyframes a1{to{transform:translate(-7vw,5vw) scale(1.12)}}@keyframes a2{to{transform:translate(6vw,-5vw) scale(.9)}}
.o1-grid{position:relative;display:grid;grid-template-columns:minmax(0,1.04fr) minmax(0,.96fr);gap:clamp(32px,4.5vw,80px);align-items:center}
.o1 .eyebrow{border:1px solid rgba(11,11,20,.1);background:rgba(255,255,255,.65);color:#3F4354;margin-bottom:1.5rem;animation:sube .9s var(--ease) both}
.o1 .eyebrow b{background:#0B0B14;color:#fff}
.o1 .tt{font-size:clamp(2.6rem,min(5.6vw,9.4vh),6.3rem);line-height:.94;letter-spacing:-.052em;color:#0B0B14;margin-bottom:1.5rem}
.o1 .tt .ln>span{text-wrap:balance}
.o1 .lead{font-size:clamp(1.02rem,1.25vw,1.16rem);line-height:1.62;max-width:33rem;margin-bottom:1.9rem;animation:sube 1s var(--ease) .3s both}
.o1 .lead strong{color:#0B0B14}
.o1-ctas{display:flex;gap:.8rem;flex-wrap:wrap;animation:sube 1s var(--ease) .4s both}
.o1-ghost{color:#0B0B14;border:1px solid rgba(11,11,20,.16);background:rgba(255,255,255,.6)}.o1-ghost:hover{border-color:#0B0B14;background:#fff}
/* consola */
.o1-demo{animation:sube 1.1s var(--ease) .2s both}
.o1-con{position:relative;border-radius:26px;padding:1px;background:linear-gradient(150deg,rgba(255,255,255,.95),rgba(255,255,255,.45) 50%,rgba(196,181,253,.9));
  box-shadow:0 50px 120px -40px rgba(76,29,149,.42),0 16px 40px -20px rgba(11,11,20,.22)}
.o1-in{border-radius:25px;background:rgba(255,255,255,.74);backdrop-filter:blur(22px) saturate(170%);-webkit-backdrop-filter:blur(22px) saturate(170%);
  padding:18px 20px 16px;height:clamp(380px,50vh,452px);display:flex;flex-direction:column}
.o1-bar{display:flex;align-items:center;gap:8px;padding-bottom:12px;border-bottom:1px solid rgba(11,11,20,.08);font-size:.78rem;color:#5B6172}
.o1-bar i{width:10px;height:10px;border-radius:50%;background:rgba(11,11,20,.13)}
.o1-bar span{margin-left:6px;display:inline-flex;align-items:center;gap:8px}
.o1-bar span::before{content:"";width:7px;height:7px;border-radius:50%;background:#04C7AA;box-shadow:0 0 0 4px rgba(4,199,170,.18)}
.o1-chat{flex:1;display:flex;flex-direction:column;gap:12px;padding-top:16px;transition:opacity .4s}
.o1-chat.sale{opacity:0}
.o1-q{align-self:flex-end;max-width:88%;padding:12px 15px;border-radius:18px 18px 6px 18px;background:#0B0B14;color:#fff;font-size:.95rem;line-height:1.45;min-height:2.9em}
.o1-q .cur{display:inline-block;width:2px;height:1em;margin-left:2px;vertical-align:-2px;background:#26E0C0;animation:parp 1s steps(1) infinite}
@keyframes parp{50%{opacity:0}}
.o1-tools{display:flex;flex-direction:column;gap:7px}
.o1-tool{align-self:flex-start;display:inline-flex;align-items:center;gap:10px;padding:7px 12px;border-radius:12px;font-size:.82rem;color:#262A38;background:rgba(255,255,255,.8);border:1px solid rgba(11,11,20,.08);animation:sube .35s var(--ease) both}
.o1-tool em{font-style:normal;color:#6B7280;font-size:.75rem}
.o1-tool i{width:16px;height:16px;border-radius:50%;flex:none;border:2px solid rgba(4,199,170,.25);border-top-color:#04C7AA;animation:gira .8s linear infinite}
.o1-tool.ok i{border:0;animation:none;background:#04C7AA url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 16 16'%3E%3Cpath d='M4 8.5l2.5 2.5L12 5.5' fill='none' stroke='%23fff' stroke-width='2.4' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E") center/11px no-repeat}
@keyframes gira{to{transform:rotate(360deg)}}
.o1-a{max-width:94%;padding:12px 15px;border-radius:18px 18px 18px 6px;background:#fff;border:1px solid rgba(11,11,20,.08);color:#262A38;font-size:.93rem;line-height:1.55}
.o1-a:empty{display:none}
.o1-c{display:flex;flex-wrap:wrap;gap:6px;margin-top:9px}
.o1-c span{font-size:.72rem;padding:3px 9px;border-radius:999px;color:#05806F;background:rgba(4,199,170,.1);border:1px solid rgba(4,199,170,.3);animation:sube .3s var(--ease) both}
.o1-foot{display:flex;align-items:center;justify-content:space-between;gap:10px;padding-top:11px;border-top:1px solid rgba(11,11,20,.08);font-size:.74rem;color:#5B6172}
.o1-foot b{font-weight:500;font-family:var(--mono);font-size:.66rem;letter-spacing:.1em;text-transform:uppercase;color:#8A8FA0}
/* sistemas que se consultan */
.o1-src{display:flex;flex-wrap:wrap;justify-content:center;gap:8px;margin-top:16px}
.o1-src span{display:inline-flex;align-items:center;gap:7px;padding:6px 12px;border-radius:999px;font:500 .7rem var(--mono);letter-spacing:.12em;text-transform:uppercase;color:#6B7280;
  background:rgba(255,255,255,.6);border:1px solid rgba(11,11,20,.08);transition:color .3s,border-color .3s,background-color .3s,box-shadow .3s}
.o1-src span::before{content:"";width:6px;height:6px;border-radius:50%;background:#CBD5E1;transition:background-color .3s,box-shadow .3s}
.o1-src span.on{color:#05806F;border-color:rgba(4,199,170,.45);background:#fff;box-shadow:0 8px 20px -10px rgba(4,199,170,.6)}
.o1-src span.on::before{background:#04C7AA;box-shadow:0 0 0 4px rgba(4,199,170,.18)}
.o1-trust{position:relative;display:flex;align-items:center;gap:20px 48px;flex-wrap:wrap;margin-top:clamp(28px,5vh,56px);padding-top:22px;border-top:1px solid rgba(11,11,20,.1);animation:sube 1s var(--ease) .55s both}
.o1-trust p{font-size:.74rem;font-weight:600;letter-spacing:.14em;text-transform:uppercase;color:#6B7280}.o1-trust .cl{margin-left:auto}
@media (max-width:960px){.o1-grid{grid-template-columns:1fr}.o1-in{height:420px}.o1-hoja{border-radius:0 0 28px 28px}}
@media (max-width:640px){.o1 .tt{font-size:clamp(2.5rem,11.4vw,3.3rem)}.o1-ctas .btn5{width:100%}.o1-trust{flex-direction:column;align-items:flex-start}.o1-trust .cl{margin-left:0;gap:20px 30px}
  .o1-in{height:440px;padding:16px}.o1-q,.o1-a{font-size:.88rem}}
@media (prefers-reduced-motion:reduce){.o1-aura i,.o1 .eyebrow,.o1 .lead,.o1-ctas,.o1-demo,.o1-trust{animation:none}}
'''
CUERPO1 = ENC_CLARO + f'''
    <main id="main-content">
      <section class="o1 claro">
        <div class="o1-hoja" data-hoja>
          <div class="o1-aura" aria-hidden="true"><i></i><i></i><i></i></div>
          <div class="wrap o1-grid">
            <div>
              <a class="eyebrow" href="/servicios/capa-de-contexto-ia/"><b>Nuevo</b>IA conectada a tus datos &rarr;</a>
              {titular("g6")}
              <p class="lead">{LEAD}</p>
              <div class="o1-ctas"><a class="btn5 btn5--primary magnetic" href="/#contacto">Cotizar proyecto <span class="arr" aria-hidden="true">&rarr;</span></a><a class="btn5 o1-ghost" href="/servicios/capa-de-contexto-ia/">Conoce Context Core</a></div>
            </div>
            <div class="o1-demo" aria-label="Ejemplo de Claude conectado a Context Core">
              <div class="o1-con"><div class="o1-in">
                <div class="o1-bar"><i></i><i></i><i></i><span>Claude · conectado a tu Context Core</span></div>
                <div class="o1-chat" aria-live="off"><div class="o1-q"></div><div class="o1-tools"></div><div class="o1-a"></div></div>
                <div class="o1-foot"><span>Solo lectura, con los permisos de cada persona</span><b>Ejemplo</b></div>
              </div></div>
              <div class="o1-src" aria-hidden="true"><span data-s="ERP">ERP</span><span data-s="Drive">Drive</span><span data-s="CRM">CRM</span><span data-s="Planillas">Planillas</span><span data-s="Correo">Correo</span></div>
            </div>
          </div>
          <div class="wrap"><div class="o1-trust"><p>Han confiado en nosotros</p>{CLIENTES}</div></div>
        </div>
      </section>
{MANIFIESTO}    </main>'''
JS1 = JS_CLARO + '''
(function(){
  var ESC=[
    {q:"¿Qué contratos con proveedores vencen este trimestre?",t:[["ERP","Consultando el ERP","proveedores"],["Drive","Leyendo contratos en Drive","cláusulas"]],
     a:"Vencen cuatro contratos este trimestre. Te dejo el responsable y la cláusula de renovación de cada uno.",c:["[1] Contrato marco · Drive","[2] Maestro de proveedores · ERP"]},
    {q:"¿Cómo cerró el mes la sociedad 2 contra el presupuesto?",t:[["ERP","Leyendo el cierre contable","sociedad 2"],["Planillas","Cruzando con el presupuesto","2026"]],
     a:"Las ventas quedaron sobre el presupuesto y los gastos bajo lo planificado. Te dejo el detalle por cuenta.",c:["[1] Cierre contable · ERP","[2] Presupuesto 2026 · Planillas"]},
    {q:"¿Qué clientes no han respondido la última cotización?",t:[["CRM","Revisando oportunidades abiertas","ventas"],["Correo","Buscando la última respuesta","hilos"]],
     a:"Son seis clientes. Te los ordeno por monto y te dejo el último correo de cada uno.",c:["[1] Oportunidades · CRM","[2] Correo de ventas"]}
  ];
  var chat=document.querySelector(".o1-chat");if(!chat)return;
  var q=chat.querySelector(".o1-q"),tl=chat.querySelector(".o1-tools"),an=chat.querySelector(".o1-a"),src=document.querySelectorAll(".o1-src span");
  var quieto=matchMedia("(prefers-reduced-motion: reduce)").matches,timers=[];
  function luz(n){src.forEach(function(s){s.classList.toggle("on",s.getAttribute("data-s")===n)})}
  function cita(e){return '<div class="o1-c">'+e.c.map(function(x){return "<span>"+x+"</span>"}).join("")+"</div>"}
  function completo(e){q.textContent=e.q;tl.innerHTML=e.t.map(function(t){return '<span class="o1-tool ok"><i></i>'+t[1]+" <em>"+t[2]+"</em></span>"}).join("");an.innerHTML=e.a+cita(e)}
  if(quieto){completo(ESC[0]);return}
  function luego(ms,f){timers.push(setTimeout(f,ms))}
  function correr(i,primera){
    var e=ESC[i%ESC.length],t=0;chat.classList.remove("sale");tl.innerHTML="";an.innerHTML="";luz("");
    if(primera){q.textContent=e.q;t=300}else{q.innerHTML='<span class="cur"></span>';var k=0;
      (function tipear(){k++;q.innerHTML=e.q.slice(0,k)+'<span class="cur"></span>';if(k<e.q.length)luego(26,tipear)})();t=e.q.length*26+350}
    luego(t,function(){q.textContent=e.q});
    e.t.forEach(function(x,j){
      luego(t+j*650,function(){luz(x[0]);var s=document.createElement("span");s.className="o1-tool";s.innerHTML="<i></i>"+x[1]+" <em>"+x[2]+"</em>";tl.appendChild(s);
        luego(520,function(){s.classList.add("ok")})})});
    t+=e.t.length*650+300;
    var pal=e.a.split(" ");
    luego(t,function(){luz("");var k=0;(function fluir(){k++;an.textContent=pal.slice(0,k).join(" ");if(k<pal.length)luego(34,fluir);else an.innerHTML=e.a+cita(e)})()});
    t+=pal.length*34+4200;
    luego(t,function(){chat.classList.add("sale")});
    luego(t+450,function(){correr(i+1,false)});
  }
  correr(0,true);
  document.addEventListener("visibilitychange",function(){if(document.hidden){timers.forEach(clearTimeout);timers=[]}else{correr(0,true)}});
})();'''

# ------------------------------------------------------------------ 2: tipográfico, centrado, sin partículas
CSS2 = '''
.o2{position:relative;background:var(--bg)}
.o2-hoja{position:relative;min-height:100svh;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;overflow:hidden;
  padding:clamp(108px,13vh,140px) 0 clamp(150px,22vh,230px);background:#F7F6F2;color:#3F4354}
.o2-rayos{position:absolute;inset:0;width:100%;height:100%;pointer-events:none}
.o2-rayos line{stroke:rgba(11,11,20,.07);stroke-width:1}
.o2-in{position:relative;z-index:2;display:flex;flex-direction:column;align-items:center}
.o2 .eyebrow{border:1px solid rgba(11,11,20,.1);background:rgba(255,255,255,.7);color:#3F4354;margin-bottom:1.6rem;animation:sube .9s var(--ease) both}
.o2 .eyebrow b{background:#0B0B14;color:#fff}
.o2 .tt{font-size:clamp(2.7rem,min(5.4vw,9.8vh),6.9rem);line-height:.95;letter-spacing:-.055em;color:#0B0B14;max-width:16ch;text-wrap:balance}
.o2 .tt .ln{display:block}
.o2-rot{margin-top:1.6rem;line-height:1.3;font-size:clamp(1.15rem,1.9vw,1.7rem);font-weight:500;letter-spacing:-.02em;color:#0B0B14;animation:sube 1s var(--ease) .3s both}
.o2-win{display:inline-grid;vertical-align:top;overflow:hidden;height:1.3em;text-align:left;padding:0 .08em}
.o2-win span{grid-area:1/1;line-height:1.3;background:linear-gradient(100deg,#6D28D9,#9B61A4 45%,#04C7AA);-webkit-background-clip:text;background-clip:text;color:transparent;
  opacity:0;transform:translateY(100%);animation:rota 12.5s cubic-bezier(.7,0,.2,1) infinite}
.o2-win span:nth-child(2){animation-delay:2.5s}.o2-win span:nth-child(3){animation-delay:5s}.o2-win span:nth-child(4){animation-delay:7.5s}.o2-win span:nth-child(5){animation-delay:10s}
@keyframes rota{0%{opacity:0;transform:translateY(100%)}4%,18%{opacity:1;transform:none}22%,100%{opacity:0;transform:translateY(-100%)}}
.o2 .lead{font-size:clamp(1rem,1.2vw,1.12rem);line-height:1.62;max-width:36rem;margin:1.1rem auto 1.9rem;animation:sube 1s var(--ease) .38s both}
.o2 .lead strong{color:#0B0B14}
.o2-ctas{display:flex;gap:.8rem;flex-wrap:wrap;justify-content:center;animation:sube 1s var(--ease) .46s both}
.o2-ghost{color:#0B0B14;border:1px solid rgba(11,11,20,.16);background:rgba(255,255,255,.6)}.o2-ghost:hover{border-color:#0B0B14;background:#fff}
.o2-trust{margin-top:clamp(28px,4.5vh,48px);display:flex;flex-direction:column;align-items:center;gap:14px;animation:sube 1s var(--ease) .6s both}
.o2-trust p{font-size:.72rem;font-weight:600;letter-spacing:.16em;text-transform:uppercase;color:#6B7280}
/* horizonte: el sitio oscuro asoma como un planeta con borde de luz */
.o2-hz{position:absolute;left:50%;bottom:0;width:max(260vw,2400px);aspect-ratio:1;transform:translate(-50%,calc(100% - clamp(110px,17vh,190px)));border-radius:50%;z-index:1;pointer-events:none}
.o2-hz::before{content:"";position:absolute;inset:-3px;border-radius:50%;background:conic-gradient(from var(--gz,0deg),#C48BD0,#04C7AA,#93C5FD,#F9A8D4,#C48BD0);filter:blur(2px);animation:giro 18s linear infinite}
.o2-hz::after{content:"";position:absolute;inset:0;border-radius:50%;background:radial-gradient(closest-side,#0E1426 92%,#141B33 100%)}
.o2-hz i{position:absolute;inset:-60px;border-radius:50%;background:conic-gradient(from var(--gz,0deg),rgba(196,139,208,.55),rgba(4,199,170,.45),rgba(147,197,253,.4),rgba(249,168,212,.45),rgba(196,139,208,.55));filter:blur(60px);opacity:.55;animation:giro 18s linear infinite}
@property --gz{syntax:'<angle>';inherits:false;initial-value:0deg}
@keyframes giro{to{--gz:360deg}}
.o2-sig{background:var(--bg)}
@media (max-width:640px){.o2 .tt{font-size:clamp(2.45rem,11vw,3.2rem)}.o2-ctas{width:100%}.o2-ctas .btn5{width:100%}.o2 .cl{justify-content:center;gap:18px 28px}
  .o2-hoja{padding-bottom:130px}.o2-hz{transform:translate(-50%,calc(100% - 92px))}}
@media (prefers-reduced-motion:reduce){.o2-win span{animation:none;opacity:0}.o2-win span:first-child{opacity:1;transform:none}.o2-hz::before,.o2-hz i{animation:none}
  .o2 .eyebrow,.o2-rot,.o2 .lead,.o2-ctas,.o2-trust{animation:none}}
'''
rayos = "".join(f'<line x1="800" y1="900" x2="{x}" y2="-60" />' for x in range(-1600, 3300, 260))
CUERPO2 = ENC_CLARO + f'''
    <main id="main-content">
      <section class="o2 claro">
        <div class="o2-hoja" data-hoja>
          <svg class="o2-rayos" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMax slice" aria-hidden="true">{rayos}</svg>
          <div class="wrap o2-in">
            <a class="eyebrow" href="/servicios/capa-de-contexto-ia/"><b>Nuevo</b>IA conectada a tus datos &rarr;</a>
            {titular("g6")}
            <p class="o2-rot">Conectamos la IA con <span class="o2-win" aria-hidden="true"><span>tu ERP.</span><span>tus contratos.</span><span>tu CRM.</span><span>tus planillas.</span><span>tu correo.</span></span><span class="sr-only">los sistemas de tu empresa.</span></p>
            <p class="lead">{LEAD}</p>
            <div class="o2-ctas"><a class="btn5 btn5--primary magnetic" href="/#contacto">Cotizar proyecto <span class="arr" aria-hidden="true">&rarr;</span></a><a class="btn5 o2-ghost" href="/servicios/capa-de-contexto-ia/">Conoce Context Core</a></div>
            <div class="o2-trust"><p>Han confiado en nosotros</p>{CLIENTES}</div>
          </div>
          <div class="o2-hz" aria-hidden="true"><i></i></div>
        </div>
      </section>
{MANIFIESTO}    </main>'''

# ------------------------------------------------------------------ 3: el asterisco protagonista, en oscuro
CSS3 = '''
.o3{position:relative;min-height:100svh;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;overflow:hidden;
  padding:clamp(108px,13vh,140px) 0 clamp(28px,4vh,44px);background:radial-gradient(110% 80% at 50% 46%,#161C34 0%,#0B0F1D 52%,#070910 100%)}
.o3-lienzo{position:absolute;inset:0;width:100%;height:100%}
.o3-in{position:relative;z-index:1;display:flex;flex-direction:column;align-items:center}
.o3 .eyebrow{border:1px solid var(--line-2);background:rgba(10,14,26,.6);color:var(--ink-2);margin-bottom:1.6rem;backdrop-filter:blur(8px);-webkit-backdrop-filter:blur(8px);animation:sube .9s var(--ease) .2s both}
.o3 .eyebrow b{background:var(--grad-cta);color:#fff}
.o3 .tt{font-size:clamp(2.7rem,min(5.6vw,10vh),7rem);line-height:.95;letter-spacing:-.055em;color:#F8FAFC;max-width:15ch;text-wrap:balance}
.o3 .tt .ln{display:block}
.o3 .lead{font-size:clamp(1rem,1.25vw,1.16rem);line-height:1.62;max-width:36rem;margin:1.5rem auto 2rem;color:#CBD5E1;text-shadow:0 2px 24px #070910;animation:sube 1s var(--ease) .4s both}
.o3 .lead strong{color:#fff}
.o3-ctas{display:flex;gap:.8rem;flex-wrap:wrap;justify-content:center;animation:sube 1s var(--ease) .5s both}
.o3-trust{position:relative;z-index:1;margin-top:auto;padding-top:clamp(28px,5vh,56px);display:flex;flex-direction:column;align-items:center;gap:14px;animation:sube 1s var(--ease) .7s both}
.o3-trust p{font-size:.72rem;font-weight:600;letter-spacing:.16em;text-transform:uppercase;color:var(--ink-4)}
.o3-in{margin-top:auto}
@media (max-width:640px){.o3 .tt{font-size:clamp(2.45rem,11vw,3.2rem)}.o3-ctas{width:100%}.o3-ctas .btn5{width:100%}.o3 .cl{justify-content:center;gap:18px 28px}}
@media (prefers-reduced-motion:reduce){.o3 .eyebrow,.o3 .lead,.o3-ctas,.o3-trust{animation:none}}
'''
CUERPO3 = ENC + f'''
    <main id="main-content">
      <section class="o3">
        <canvas class="o3-lienzo" aria-hidden="true"></canvas>
        <div class="wrap o3-in">
          <a class="eyebrow" href="/servicios/capa-de-contexto-ia/"><b>Nuevo</b>IA conectada a tus datos &rarr;</a>
          {titular("g6d")}
          <p class="lead">{LEAD}</p>
          <div class="o3-ctas"><a class="btn5 btn5--primary magnetic" href="/#contacto">Cotizar proyecto <span class="arr" aria-hidden="true">&rarr;</span></a><a class="btn5 btn5--ghost" href="/servicios/capa-de-contexto-ia/">Conoce Context Core</a></div>
        </div>
        <div class="wrap o3-trust"><p>Han confiado en nosotros</p>{CLIENTES}</div>
      </section>
{MANIFIESTO}    </main>'''
JS3 = '''(function(){
  var cv=document.querySelector(".o3-lienzo"),sec=document.querySelector(".o3");if(!cv||!cv.getContext)return;
  var quieto=matchMedia("(prefers-reduced-motion: reduce)").matches;
  function iniciar(){
    var cx=cv.getContext("2d"),dp=Math.min(devicePixelRatio||1,1.5),W,H,P=[],caja,t0=performance.now(),vis=true,rf=0,pm={x:-1e4,y:-1e4};
    var POLI=''' + POLI + ''',COL=["196,139,208","170,120,200","140,140,210","60,200,190","38,224,192"];
    function medir(){
      W=sec.clientWidth;H=sec.clientHeight;cv.width=Math.round(W*dp);cv.height=Math.round(H*dp);cx.setTransform(dp,0,0,dp,0,0);
      var lado=Math.min(W*.7,H*.8),e=lado/131,ox=(W-128*e)/2,oy=(H-131*e)/2-H*.02,S=Math.ceil(lado)+4,off=document.createElement("canvas");off.width=off.height=S;
      var oc=off.getContext("2d");POLI.forEach(function(p){oc.beginPath();oc.moveTo(p[0]*e,p[1]*e);for(var i=2;i<p.length;i+=2)oc.lineTo(p[i]*e,p[i+1]*e);oc.closePath();oc.fill()});
      var d=oc.getImageData(0,0,S,S).data,paso=Math.max(3,Math.round(lado/(W<700?70:120))),c=[];
      for(var y=0;y<S;y+=paso)for(var x=0;x<S;x+=paso)if(d[(y*S+x)*4+3]>120)c.push([ox+x,oy+y]);
      var max=W<700?1700:4600;while(c.length>max)c.splice(Math.floor(Math.random()*c.length),1);
      var r=document.querySelector(".o3-in").getBoundingClientRect(),s=sec.getBoundingClientRect();
      caja={x:(r.left+r.right)/2-s.left,y:(r.top+r.bottom)/2-s.top,rx:r.width/2+40,ry:r.height/2+40};
      P=c.map(function(q){var a=Math.random()*6.283,dd=(.7+Math.random()*.8)*Math.max(W,H);
        return{x:W/2+Math.cos(a)*dd,y:H/2+Math.sin(a)*dd,vx:0,vy:0,tx:q[0]+(Math.random()-.5)*paso*.7,ty:q[1]+(Math.random()-.5)*paso*.7,f:Math.random()*6.28,
          s:Math.random()*1.2+1.4,k:Math.min(4,Math.max(0,Math.floor((q[0]-ox)/lado*5))),d:Math.random()*.9}});
      if(quieto)P.forEach(function(p){p.x=p.tx;p.y=p.ty});
    }
    function pintar(ahora){
      rf=0;if(!vis)return;var t=(ahora-t0)/1000,L=[[],[],[],[],[]],B=[[],[],[],[],[]],onda=((t-2.2)%5.5)*Math.max(W,H)*.32,cxm=W/2,cym=H/2;
      cx.clearRect(0,0,W,H);
      for(var i=0;i<P.length;i++){var p=P[i];if(t<p.d&&!quieto)continue;
        var ax=(p.tx+Math.sin(t*1.1+p.f)*1.2-p.x)*.04,ay=(p.ty+Math.cos(t*.9+p.f)*1.2-p.y)*.04,dx=p.x-pm.x,dy=p.y-pm.y,d2=dx*dx+dy*dy;
        if(d2<14400){var dn=Math.sqrt(d2)||1,fz=(1-dn/120)*3.2;ax+=dx/dn*fz;ay+=dy/dn*fz}
        p.vx=(p.vx+ax)*.85;p.vy=(p.vy+ay)*.85;p.x+=p.vx;p.y+=p.vy;
        var ex=(p.x-caja.x)/caja.rx,ey=(p.y-caja.y)/caja.ry,dd=ex*ex+ey*ey,rr=Math.hypot(p.x-cxm,p.y-cym),brillo=t>2.2&&Math.abs(rr-onda)<14;
        p.z=dd<.55?0:dd<.85?1:dd<1.2?2:3;(brillo&&p.z>1?B:L)[p.k].push(p)}
      for(var k=0;k<5;k++){var A=L[k];
        for(var z=0;z<4;z++){cx.fillStyle="rgba("+COL[k]+","+[.16,.34,.6,.92][z]+")";for(i=0;i<A.length;i++)if(A[i].z===z)cx.fillRect(A[i].x,A[i].y,A[i].s,A[i].s)}
        cx.fillStyle="rgba(255,255,255,.9)";var Bk=B[k];for(i=0;i<Bk.length;i++)cx.fillRect(Bk[i].x,Bk[i].y,Bk[i].s+.6,Bk[i].s+.6)}
      if(!quieto)rf=requestAnimationFrame(pintar)}
    medir();
    new IntersectionObserver(function(e){vis=e[0].isIntersecting;if(vis&&!rf)rf=requestAnimationFrame(pintar)}).observe(sec);
    if(matchMedia("(pointer: fine)").matches&&!quieto){sec.addEventListener("pointermove",function(e){var r=sec.getBoundingClientRect();pm.x=e.clientX-r.left;pm.y=e.clientY-r.top},{passive:true});
      sec.addEventListener("pointerleave",function(){pm.x=pm.y=-1e4})}
    var rz;addEventListener("resize",function(){clearTimeout(rz);rz=setTimeout(function(){medir();if(!rf)rf=requestAnimationFrame(pintar)},200)});
    rf=requestAnimationFrame(pintar);
  }
  if("requestIdleCallback" in window)requestIdleCallback(iniciar,{timeout:700});else setTimeout(iniciar,300);
})();'''

if __name__ == "__main__":
    pagina("h1", "Opción 1 · El producto en primer plano", CSS1, CUERPO1, JS1)
    pagina("h2", "Opción 2 · Tipográfico con horizonte", CSS2, CUERPO2, JS_CLARO)
    pagina("h3", "Opción 3 · El asterisco protagonista", CSS3, CUERPO3, JS3)

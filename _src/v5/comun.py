"""Piezas comunes del sistema v5 de justdev.it: CSS minificado, tipografía subseteada, encabezado,
pie y script base para las páginas interiores y el blog. Lo usan los constructores de _src/."""
import base64
import io
import pathlib
import re

RAIZ = pathlib.Path(__file__).resolve().parents[2]
FALLBACK = "@font-face{font-family:'Poppins Fallback';src:local('Arial'),local('Helvetica Neue'),local('Helvetica');size-adjust:112.16%;ascent-override:93.62%;descent-override:31.21%;line-gap-override:8.92%}"
V5 = RAIZ / "_src" / "v5"
FUENTES = pathlib.Path.home() / ".claude/plugins/cache/justdevit/jdi/1.12.2/skills/just-dev-it-design/assets/fonts"


def minificar_css(css: str) -> str:
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    css = re.sub(r"\s+", " ", css)
    css = re.sub(r"\s*([{};:,>])\s*", r"\1", css)
    return css.replace(";}", "}").strip()


def _subset(ttf: pathlib.Path, texto: str) -> str:
    from fontTools import subset
    from fontTools.ttLib import TTFont
    op = subset.Options()
    op.flavor = "woff2"
    op.layout_features = ["kern", "liga"]
    op.hinting = False
    op.desubroutinize = True
    f = TTFont(str(ttf))
    s = subset.Subsetter(options=op)
    s.populate(text=texto)
    s.subset(f)
    buf = io.BytesIO()
    f.flavor = "woff2"
    f.save(buf)
    return base64.b64encode(buf.getvalue()).decode()


def caras_poppins(texto_pagina: str) -> str:
    """@font-face de Poppins 400/600 con los glifos que usa la página (más un juego básico)."""
    glifos = set(texto_pagina + "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789 .,;:!?¡¿'\"()%+-/&@#*·→←↗×©áéíóúÁÉÍÓÚñÑüÜ")
    texto = "".join(sorted(c for c in glifos if ord(c) >= 32))
    salida = []
    for peso, archivo in [(400, "Poppins-Regular.ttf"), (600, "Poppins-SemiBold.ttf")]:
        salida.append(f"@font-face{{font-family:'Poppins';font-style:normal;font-weight:{peso};font-display:swap;src:url(data:font/woff2;base64,{_subset(FUENTES / archivo, texto)}) format('woff2')}}")
    # Respaldo con las medidas de Poppins: el cambio de fuente (swap) no mueve el diseño
    salida.append(FALLBACK)
    return "".join(salida)


def css(*hojas: str) -> str:
    return "".join(minificar_css((RAIZ / "_src" / h).read_text(encoding="utf-8")) for h in hojas)


def encabezado(activo: str = "") -> str:
    """Encabezado de las páginas interiores y el blog (solo español, enlaces absolutos)."""
    def li(href, txt, clave):
        cls = "nav-link active" if clave == activo else "nav-link"
        return f'<li><a href="{href}" class="{cls}">{txt}</a></li>'
    items = "".join([li("/#servicios", "Servicios", "servicios"), li("/servicios/capa-de-contexto-ia/", "Context Core", "cc"),
                     li("/#portafolio", "Proyectos", "proyectos"), li("/blog/", "Blog", "blog"), li("/#nosotros", "Nosotros", "nosotros")])
    return f'''    <a class="skip" href="#main-content">Saltar al contenido</a>
    <div class="scroll-progress" aria-hidden="true"><i></i></div>
    <header class="site-header" role="banner">
      <nav class="main-nav" role="navigation" aria-label="Navegación principal">
        <div class="nav-container">
          <div class="nav-brand"><a href="/" aria-label="Just Dev It - Inicio"><img src="/assets/images/Desktop/logo-principal-blanco.svg" alt="Logo Just Dev It" width="140" height="50" /></a></div>
          <div class="nav-menu" id="nav-menu">
            <ul class="nav-list" role="list">{items}</ul>
            <a href="/#contacto" class="btn5 btn5--primary">Cotizar proyecto</a>
          </div>
          <a href="/#contacto" class="btn5 btn5--primary nav-cta-mobile">Cotizar</a>
          <button class="nav-toggle" id="nav-toggle" type="button" aria-label="Abrir menú de navegación" aria-expanded="false" aria-controls="nav-menu"><span class="hamburger-line"></span><span class="hamburger-line"></span><span class="hamburger-line"></span></button>
        </div>
      </nav>
    </header>
'''


PIE = '''    <footer class="site-footer" role="contentinfo">
      <div class="footer-top">
        <div class="footer-brand">
          <img src="/assets/images/Desktop/logo-principal-blanco.svg" alt="Just Dev It" width="150" height="54" loading="lazy" />
          <p>Consultora de software, datos e IA en Santiago de Chile. Conectamos la IA con los datos de tu empresa.</p>
        </div>
        <div class="footer-cols">
          <div><h3>Servicios</h3><ul role="list">
            <li><a href="/servicios/capa-de-contexto-ia/">Capa de contexto para IA</a></li>
            <li><a href="/servicios/desarrollo-de-software-a-medida/">Desarrollo de software a medida</a></li>
            <li><a href="/servicios/automatizacion-rpa/">Automatización RPA</a></li>
            <li><a href="/servicios/data-engineering/">Data Engineering</a></li>
            <li><a href="/servicios/inteligencia-artificial/">Inteligencia artificial</a></li>
            <li><a href="/servicios/agentes-ia/">Agentes de IA</a></li></ul></div>
          <div><h3>Industrias</h3><ul role="list">
            <li><a href="/industrias/energia-renovable/">Energía renovable</a></li>
            <li><a href="/industrias/legaltech/">LegalTech</a></li>
            <li><a href="/industrias/mineria/">Minería</a></li>
            <li><a href="/industrias/finanzas/">Finanzas</a></li></ul></div>
          <div><h3>Empresa</h3><ul role="list">
            <li><a href="/#nosotros">Nosotros</a></li>
            <li><a href="/#portafolio">Proyectos</a></li>
            <li><a href="/casos/data-inmobiliaria/">Caso: Data Inmobiliaria</a></li>
            <li><a href="/blog/">Blog</a></li>
            <li><a href="/#contacto">Contacto</a></li></ul></div>
          <div><h3>Contacto</h3><ul role="list">
            <li>Las Condes, Santiago, Chile</li>
            <li><a href="mailto:joaquin@justdev.it">Correo</a></li>
            <li><a href="https://datainmobiliaria.cl" target="_blank" rel="noopener">datainmobiliaria.cl</a></li>
            <li><a href="https://www.linkedin.com/company/just-dev-it" target="_blank" rel="noopener noreferrer">LinkedIn</a></li>
            <li><a href="https://github.com/JustDev-It" target="_blank" rel="noopener noreferrer">GitHub</a></li></ul></div>
        </div>
      </div>
      <div class="footer-bottom">
        <p>&copy; 2026 Just Dev It SpA · RUT 77.868.183-8 · Las Condes, Santiago, Chile. Todos los derechos reservados.</p>
        <p class="footer-legal"><a href="/privacidad/">Privacidad</a> · <a href="/cookies/">Cookies</a> · <a href="/terminos/">Términos</a></p>
        <p>Hecho con 💜 en Chile</p>
      </div>
    </footer>
'''

SCRIPT_BASE = (V5 / "base.js")


# Video explicativo de Context Core (38 s, sin voz; versión 2 del 10-12-2026). Lo usan el home y la página de Context Core.
VIDEO_TEXTOS = ["Tu equipo ya usa IA.", "Pero la IA no conoce tu empresa.", "Tus datos están en tus sistemas.",
                "Context Core los conecta a la IA.", "Ahora responde con tus datos y cita la fuente.",
                "Solo lectura: no modifica tus sistemas.", "Cada persona ve solo lo que ya puede ver.",
                "Funciona dentro de Claude, ChatGPT o Gemini.", "A la IA no le falta inteligencia. Le falta contexto.",
                "Context Core by Just Dev It."]


def video_cc(i18n: bool = False) -> str:
    """Figura con el video, el botón de sonido y el texto del video (para quien no lo ve y para buscadores)."""
    k = (lambda clave: f' data-i18n="home5.vid.{clave}"') if i18n else (lambda clave: "")
    lineas = "".join(f"<li{k(f't{i}')}>{t}</li>" for i, t in enumerate(VIDEO_TEXTOS, 1))
    return (f'<figure class="vid5 rv" data-vid>'
            f'<div class="vid5-marco"><video class="vid5-v" muted loop playsinline preload="none" data-poster="/assets/video/context-core-v2-poster.webp" width="1920" height="1080" aria-label="Video de 38 segundos: qué es Context Core">'
            f'<source src="/assets/video/context-core-v2.webm" type="video/webm"><source src="/assets/video/context-core-v2.mp4" type="video/mp4"></video>'
            f'</div><figcaption class="vid5-pie"><button class="vid5-son" type="button" aria-pressed="false" data-on="Activar sonido" data-off="Silenciar"><span{k("son")}>Activar sonido</span></button>'
            f'<div class="vid5-txt"><p{k("cap")}>Context Core en 38 segundos: de dónde salen las respuestas y qué no puede hacer la IA.</p>'
            f'<details><summary{k("ver")}>Ver el texto del video</summary><ol>{lineas}</ol></details></div></figcaption></figure>')

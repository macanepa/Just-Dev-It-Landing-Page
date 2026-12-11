"""Arma las páginas interiores v5 (servicios, industrias, caso Data Inmobiliaria y 404).

Idempotente: cada página se regenera desde su fuente de contenido, el HTML de la rama
`origin/diseno/v4-interiores` (be72aef), que trae los textos sin guiones largos como conector y los
visuales SVG de cada hero. Conserva el <head> (metas, schema, GTM) sin sus <style>, cambia encabezado y
pie por los de _src/v5/comun.py, rearma el hero, el cierre y un bloque de páginas relacionadas, e
incrusta Poppins subseteada + base.css + interior.css y _src/v5/base.js.

    uv run --no-project --with fonttools --with brotli python -I _src/v5/construir_interiores.py
"""
import html
import re
import subprocess
import sys

sys.path.insert(0, __import__("os").path.dirname(__file__))
import comun  # noqa: E402

RAIZ = comun.RAIZ
FUENTE = "be72aef"

# slug: (ruta, activo del menú, sección de la miga, nombre corto, acento del H1, relacionadas)
PAGINAS = {
    "capa-de-contexto-ia": ("servicios/capa-de-contexto-ia", "cc", "servicios", "Context Core", "conecta la IA con los datos de tu empresa", ["agentes", "data", "caso"]),
    "desarrollo-de-software-a-medida": ("servicios/desarrollo-de-software-a-medida", "servicios", "servicios", "Software a medida", "resolvemos tu problema", ["cc", "rpa", "data"]),
    "automatizacion-rpa": ("servicios/automatizacion-rpa", "servicios", "servicios", "Automatización RPA", "eliminar el trabajo manual repetitivo", ["medida", "data", "energia"]),
    "data-engineering": ("servicios/data-engineering", "servicios", "servicios", "Ingeniería de datos", "unificadas y consultables con IA", ["cc", "ia", "finanzas"]),
    "inteligencia-artificial": ("servicios/inteligencia-artificial", "servicios", "servicios", "Inteligencia artificial", "procesos reales de tu empresa", ["agentes", "cc", "data"]),
    "agentes-ia": ("servicios/agentes-ia", "servicios", "servicios", "Agentes de IA", "de forma simple y segura", ["cc", "ia", "finanzas"]),
    "energia-renovable": ("industrias/energia-renovable", "proyectos", "industrias", "Energía renovable", "energía renovable en Chile", ["rpa", "data", "mineria"]),
    "finanzas": ("industrias/finanzas", "proyectos", "industrias", "Finanzas", "consolidación, monitoreo e IA", ["data", "agentes", "cc"]),
    "legaltech": ("industrias/legaltech", "proyectos", "industrias", "LegalTech", "automatización del Poder Judicial", ["rpa", "medida", "ia"]),
    "mineria": ("industrias/mineria", "proyectos", "industrias", "Minería", "datos de faena, automatización e IA", ["data", "energia", "rpa"]),
    "data-inmobiliaria": ("casos/data-inmobiliaria", "proyectos", "casos", "Data Inmobiliaria", "con IA que construimos", ["cc", "data", "medida"]),
}
MIGA = {"servicios": ("Servicios", "/#servicios"), "industrias": ("Industrias", "/#portafolio"), "casos": ("Casos", "/#portafolio")}
TARJETAS = {
    "cc": ("/servicios/capa-de-contexto-ia/", "Servicio", "Context Core", "La capa que conecta Claude o ChatGPT con tus datos, con los permisos que cada persona ya tiene."),
    "medida": ("/servicios/desarrollo-de-software-a-medida/", "Servicio", "Software a medida", "Aplicaciones, APIs e integraciones hechas para tu proceso, no una plataforma genérica."),
    "rpa": ("/servicios/automatizacion-rpa/", "Servicio", "Automatización RPA", "Robots que hacen el trabajo manual repetitivo: portales, reportería y documentos."),
    "data": ("/servicios/data-engineering/", "Servicio", "Ingeniería de datos", "Fuentes dispersas unificadas en una base consultable, con pipelines y reportería."),
    "ia": ("/servicios/inteligencia-artificial/", "Servicio", "IA aplicada", "Modelos de lenguaje en procesos reales: clasificar, extraer y resumir documentos."),
    "agentes": ("/servicios/agentes-ia/", "Servicio", "Agentes de IA", "Asistentes que responden con tus datos, de solo lectura y citando la fuente."),
    "energia": ("/industrias/energia-renovable/", "Industria", "Energía renovable", "Reportería al Coordinador Eléctrico Nacional y datos de operación para generadoras."),
    "finanzas": ("/industrias/finanzas/", "Industria", "Finanzas y fondos", "Consolidación multi-sociedad, monitoreo de carteras y reporting trazable."),
    "legaltech": ("/industrias/legaltech/", "Industria", "LegalTech", "Automatización del Poder Judicial y del back-office legal."),
    "mineria": ("/industrias/mineria/", "Industria", "Minería", "Datos de faena, automatización de reportes e integración de sistemas."),
    "caso": ("/casos/data-inmobiliaria/", "Caso", "Data Inmobiliaria", "Nuestra plataforma de datos inmobiliarios con IA, en producción."),
}

# Cifras que no se sostienen en las fichas de justdevit.context-core: salen del texto y del schema.
CORRECCIONES = {
    "data-inmobiliaria": [
        ("Se usa gratis con registro, en un plan de uso personal. Lo que se paga es la escala y el uso de la IA: chat, conector y API. El detalle está en la página de planes de datainmobiliaria.cl.",
         "Tiene un plan gratuito y planes pagados. El detalle está en la página de planes de datainmobiliaria.cl."),
        ("con un plan gratis de uso personal en datainmobiliaria.cl.", "con un plan gratuito y planes pagados en datainmobiliaria.cl."),
    ],
    "legaltech": [
        ("Los procesos corren desatendidos, con 98% de efectividad sobre los escenarios definidos en el procesamiento de datos judiciales y trazabilidad completa de cada paso.",
         "Los procesos corren desatendidos sobre los escenarios definidos, con trazabilidad completa de cada paso."),
    ],
    "finanzas": [
        (" y comprime el tiempo de detección de eventos críticos de meses a un día", ""),
        (", y el tiempo de detección de un evento crítico baja de meses a un día", ""),
        (", y comprimes el tiempo de detección de un evento crítico de meses a un día", ""),
    ],
    "energia-renovable": [("reportes que tomaban cerca de 4 horas de trabajo manual diario hoy se generan", "reportes que se armaban a mano todos los días hoy se generan")],
    "automatizacion-rpa": [
        ("reportes que tomaban cerca de 4 horas de trabajo manual diario hoy se generan", "reportes que se armaban a mano todos los días hoy se generan"),
        # precio publicado: Joaquín decidió no publicar precios (10-12)
        ("contratos de mantención con tarifa pre-acordada de UF 1,1 por hora.", "contratos de mantención con tarifa acordada por escrito."),
    ],
    "data-engineering": [
        ("Datos oficiales abiertos: 5,5 millones de registros estructurados", "Datos oficiales abiertos, estructurados y consultables"),
        ("la ingesta y normalización de 5,5 millones de registros oficiales en 88 tablas y de un dataset abierto con cerca de un millón de empresas",
         "la ingesta y normalización de registros oficiales en tablas consultables y de un dataset abierto de empresas"),
    ],
    "mineria": [
        (" (por ejemplo 20% a 40%)", ""),
        ("9,5 millones de propiedades", "9,6 millones de roles"),
    ],
    "inteligencia-artificial": [("9,5 millones de propiedades indexadas", "9,6 millones de roles indexados")],
}
# Cifras de la banda que se quitan (texto exacto del valor)
CIFRAS_FUERA = {"legaltech": ["98%"], "finanzas": ["1 día"]}


def bloque(texto: str, inicio: int, etiqueta: str) -> tuple[int, int]:
    """Desde un <etiqueta ...> en `inicio`, devuelve (inicio, fin) del elemento con sus anidados."""
    patron = re.compile(rf"<(/?){etiqueta}\b[^>]*>", re.I)
    prof = 0
    for m in patron.finditer(texto, inicio):
        prof += -1 if m.group(1) else 1
        if prof == 0:
            return inicio, m.end()
    raise ValueError(f"{etiqueta} sin cierre")


def extraer(texto: str, abre: str, etiqueta: str) -> tuple[str, str]:
    """Saca el primer elemento que empieza con `abre`; devuelve (elemento, texto sin él)."""
    i = texto.find(abre)
    if i < 0:
        return "", texto
    a, b = bloque(texto, i, etiqueta)
    return texto[a:b], texto[:a] + texto[b:]


def interno(elemento: str) -> str:
    return elemento[elemento.index(">") + 1: elemento.rindex("<")]


def plano(h: str) -> str:
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", h))).strip()


def botones(h: str) -> str:
    h = h.replace('class="btn btn-primary"', 'class="btn5 btn5--primary"').replace('class="btn btn-secondary"', 'class="btn5 btn5--ghost"')
    return re.sub(r'(<a [^>]*class="btn5[^"]*")\s+style="[^"]*"', r"\1", h)


def acento(h1: str, frase: str) -> str:
    texto = plano(h1)
    if frase not in texto:
        raise SystemExit(f"el acento «{frase}» no está en el H1 «{texto}»")
    i = texto.index(frase)
    return html.escape(texto[:i]) + f'<span class="grad">{html.escape(frase)}</span>' + html.escape(texto[i + len(frase):])


def relacionadas(claves: list[str]) -> str:
    tarjetas = []
    for k in claves:
        href, tag, tit, desc = TARJETAS[k]
        tarjetas.append(f'<a class="card5 rv" href="{href}"><span class="tag">{tag}</span><h3>{tit}</h3><p>{desc}</p><span class="lnk">Ver más<span class="arr" aria-hidden="true">&rarr;</span></span></a>')
    return ('      <section class="rel5" aria-labelledby="rel5-titulo">\n        <div class="rel5-head"><div><p class="kicker">Sigue explorando</p>'
            '<h2 id="rel5-titulo">Relacionado con esta página</h2></div></div>\n        <div class="rel5-grid">' + "".join(tarjetas) + "</div>\n      </section>\n")


def cierre(final_cta: str) -> str:
    h2 = re.search(r"<h2[^>]*>(.*?)</h2>", final_cta, re.S).group(1).strip()
    ps = "".join(f"<p>{p.strip()}</p>" for p in re.findall(r"<p[^>]*>(.*?)</p>", final_cta, re.S))
    m = re.search(r'<div class="hero-ctas">(.*?)</div>', final_cta, re.S)
    ctas = botones(m.group(1).strip()) if m else '<a href="/#contacto" class="btn5 btn5--primary">Cotizar proyecto</a>'
    return (f'      <section class="cta5" aria-labelledby="cta5-titulo">\n        <div class="cta5-in"><div><p class="kicker">Conversemos</p>'
            f'<h2 id="cta5-titulo">{h2}</h2>{ps}</div><div class="cta5-ctas">{ctas}</div></div>\n      </section>\n')


def cabeza(fuente: str) -> str:
    h = fuente[: fuente.index("</head>")]
    return re.sub(r"\s*<style[^>]*>.*?</style>", "", h, flags=re.S).rstrip()


def noscript(fuente: str) -> str:
    m = re.search(r"<!-- Google Tag Manager \(noscript\) -->.*?<!-- End Google Tag Manager \(noscript\) -->", fuente, re.S)
    return m.group(0) if m else ""


def capa_comun() -> str:
    """El bloque <style id="v4-base"> (transiciones entre páginas, foco, menos movimiento), solo en estas páginas."""
    sys.path.insert(0, str(RAIZ / "_src"))
    import inyectar_v4
    return f'<style id="v4-base">{inyectar_v4.minificar((RAIZ / "_src" / "v4-base.css").read_text(encoding="utf-8"))}</style>'


def armar(cabeza_html: str, clase_body: str, cuerpo: str, texto_glifos: str) -> str:
    css = comun.caras_poppins(texto_glifos) + comun.css("v5/base.css", "v5/interior.css")
    script = comun.SCRIPT_BASE.read_text(encoding="utf-8").rstrip()
    return ("\ufeff" + cabeza_html + "\n    " + capa_comun() + f'\n    <style id="int-v5">{css}</style>\n  </head>\n  <body class="{clase_body}">\n'
            + cuerpo.rstrip() + "\n" + comun.PIE
            + '    <script defer src="/js/conversion-tracking.js"></script>\n    <script>\n' + script + "\n    </script>\n  </body>\n</html>\n")


def construir(slug: str) -> None:
    ruta, activo, seccion, corto, frase, rel = PAGINAS[slug]
    fuente = subprocess.run(["git", "show", f"{FUENTE}:{ruta}/index.html"], cwd=RAIZ, capture_output=True, check=True).stdout.decode("utf-8-sig")
    fuente = fuente.replace("\r\n", "\n")
    fuente = re.sub(r'\n\s*"taxID": "[^"]*",', "", fuente)  # el RUT de la empresa no va en el sitio (11-12-2026)
    for a, b in CORRECCIONES.get(slug, []):
        patron = re.compile(r"\s+".join(re.escape(w) for w in a.split(" ")))
        fuente, n = patron.subn(lambda m: b, fuente)
        if not n:
            raise SystemExit(f"{slug}: no encontré «{a[:60]}»")
    cuerpo = fuente[fuente.index(">", fuente.index("<body")) + 1: fuente.rindex("</body>")]
    cuerpo = re.sub(r"\s*<style[^>]*>.*?</style>", "", cuerpo, flags=re.S)
    cuerpo = re.sub(r"\s*<script\b[^>]*>.*?</script>", "", cuerpo, flags=re.S)
    _, cuerpo = extraer(cuerpo, '<nav class="subnav"', "nav")
    _, cuerpo = extraer(cuerpo, '<nav class="breadcrumbs"', "nav")
    _, cuerpo = extraer(cuerpo, '<footer class="page-footer"', "footer")
    cuerpo = re.sub(r"<!-- Google Tag Manager \(noscript\) -->.*?<!-- End Google Tag Manager \(noscript\) -->", "", cuerpo, flags=re.S)
    hero, cuerpo = extraer(cuerpo, '<header class="page-hero"', "header")
    final_cta, cuerpo = extraer(cuerpo, '<section class="final-cta"', "section")

    # hero
    copia, _ = extraer(hero, '<div class="page-hero-copy"', "div")
    visual, _ = extraer(hero, '<div class="page-hero-visual"', "div")
    copia = interno(copia)
    eyebrow = plano(re.search(r'class="page-eyebrow"[^>]*>(.*?)</', copia, re.S).group(1))
    h1 = re.search(r"<h1[^>]*>(.*?)</h1>", copia, re.S).group(1)
    lead = re.search(r'<p class="lead">(.*?)</p>', copia, re.S).group(1).strip()
    lead = re.sub(r"\s+", " ", lead)
    ctas = botones(re.search(r'<div class="hero-ctas">(.*?)</div>', copia, re.S).group(1).strip())
    logo = re.search(r'<img\s+class="hero-logo".*?/>', copia, re.S)
    stats = re.search(r'<div class="stats-band">(.*?)</div>\s*$', copia.strip(), re.S)
    if stats:
        s_html = stats.group(1)
        for v in CIFRAS_FUERA.get(slug, []):
            s_html = re.sub(rf'<div class="stat"><span class="stat-n">{re.escape(v)}</span>.*?</div>', "", s_html, flags=re.S)
        stats_html = f'<div class="ih5-stats">{s_html.strip()}</div>'
    else:
        stats_html = ""
    logo_html = re.sub(r'class="hero-logo"', 'class="ih5-logo"', re.sub(r"\s+", " ", logo.group(0))) if logo else ""
    nombre_sec, href_sec = MIGA[seccion]
    miga = (f'<nav class="crumbs5" aria-label="Miga de pan"><ol><li><a href="/">Inicio</a></li>'
            f'<li><a href="{href_sec}">{nombre_sec}</a></li><li aria-current="page">{corto}</li></ol></nav>')
    hero5 = (f'      <header class="ih5" aria-labelledby="ih5-titulo">\n        <div class="ih5-bg" aria-hidden="true"></div>\n'
             f'        <div class="wrap ih5-grid">\n          <div class="ih5-copy">\n            {miga}\n'
             + (f"            {logo_html}\n" if logo_html else "")
             + f'            <p class="kicker">{html.escape(eyebrow)}</p>\n'
             f'            <h1 class="ih5-title" id="ih5-titulo">{acento(h1, frase)}</h1>\n'
             f'            <p class="ih5-lead">{lead}</p>\n            <div class="ih5-ctas">{ctas}</div>\n'
             + (f"            {stats_html}\n" if stats_html else "")
             + f'          </div>\n          <div class="ih5-visual" aria-hidden="true">{interno(visual).replace("<!--v4:visual-->", "").strip()}</div>\n'
             f"        </div>\n      </header>\n")

    # contenido
    cuerpo = botones(cuerpo)
    cuerpo = cuerpo.replace('class="feature-card v4-reveal"', 'class="feature-card card5 rv"')
    cuerpo = cuerpo.replace('class="case-box v4-reveal"', 'class="case-box card5 rv"')
    cuerpo = cuerpo.replace('class="faq v4-reveal"', 'class="faq"')
    cuerpo = cuerpo.replace(" v4-reveal", " rv").replace('class="v4-reveal"', 'class="rv"')
    cuerpo = cuerpo.replace('<div class="stats-band">', '<div class="stats-band rv">')
    for v in CIFRAS_FUERA.get(slug, []):
        cuerpo = re.sub(rf'\s*<div><span class="stat-n">{re.escape(v)}</span><span class="stat-l">[^<]*</span></div>', "", cuerpo)
    cuerpo = re.sub(r'\s+style="margin-top:\s*1\.75rem;"', "", cuerpo)
    cuerpo = cuerpo.replace('<a class="di-frame" href', '<a class="di-frame rv" href')
    # capturas del caso: el marco grande se ve a ~760 px y el chico a ~460 px
    tamanos = iter(['(max-width: 960px) 92vw, 760px', '(max-width: 960px) 92vw, 460px'])
    cuerpo = re.sub(r'sizes="\(max-width: 640px\) calc\(100vw - 3rem\), 27rem"', lambda m: f'sizes="{next(tamanos)}"', cuerpo)
    cuerpo = re.sub(r'<section class="page-section">(\s*<h2>Del blog</h2>)', r'<section class="page-section page-section--blog">\1', cuerpo)
    cuerpo = re.sub(r"<main[^>]*>", "", cuerpo).replace("</main>", "")
    cuerpo = re.sub(r"\n{3,}", "\n\n", cuerpo).strip()

    # Context Core lleva el video explicativo apenas después del hero
    video = (f'      <section class="page-section page-section--video"><h2>Context Core en <span class="accent">38 segundos</span></h2>{comun.video_cc()}</section>\n'
             if slug == "capa-de-contexto-ia" else "")
    pagina = ("    " + noscript(fuente) + "\n" + comun.encabezado(activo)
              + '    <main id="main-content">\n' + hero5 + video + "      " + cuerpo + "\n"
              + relacionadas(rel) + (cierre(final_cta) if final_cta else "") + "    </main>\n")
    salida = armar(cabeza(fuente), f"int5 int5--{seccion}", pagina, plano(pagina) + plano(fuente))
    (RAIZ / ruta / "index.html").write_bytes(salida.encode("utf-8"))
    print(f"{ruta}/index.html  {len(salida.encode()) // 1024} KB")


def construir_404() -> None:
    fuente = subprocess.run(["git", "show", f"{FUENTE}:404.html"], cwd=RAIZ, capture_output=True, check=True).stdout.decode("utf-8-sig").replace("\r\n", "\n")
    enlaces = [("/", "Ir al inicio", True), ("/servicios/capa-de-contexto-ia/", "Context Core", False),
               ("/servicios/desarrollo-de-software-a-medida/", "Software a medida", False),
               ("/casos/data-inmobiliaria/", "Caso Data Inmobiliaria", False), ("/blog/", "Blog", False), ("/#contacto", "Cotizar un proyecto", False)]
    botones_html = "".join(f'<a class="btn5 {"btn5--primary" if p else "btn5--ghost"}" href="{h}">{t}</a>' for h, t, p in enlaces)
    pagina = ("    " + noscript(fuente) + "\n" + comun.encabezado("")
              + '    <main id="main-content">\n      <section class="e404" aria-labelledby="e404-titulo">\n        <div class="ih5-bg" aria-hidden="true"></div>\n'
              '        <div>\n          <svg class="e404-n" viewBox="0 0 400 160" width="400" height="160" aria-hidden="true" focusable="false"><defs><linearGradient id="e404g" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#C48BD0"/><stop offset=".45" stop-color="#9B61A4"/><stop offset="1" stop-color="#04C7AA"/></linearGradient></defs><text x="200" y="138" text-anchor="middle" font-family="Poppins, system-ui, sans-serif" font-weight="800" font-size="176" letter-spacing="-10" fill="url(#e404g)">404</text></svg>\n          <h1 id="e404-titulo">Esta página no existe</h1>\n'
              '          <p>Puede que el enlace haya cambiado. Esto es lo que probablemente buscabas:</p>\n'
              f'          <h2 class="sr-only">Páginas principales</h2>\n          <nav class="e404-links" aria-label="Enlaces principales">{botones_html}</nav>\n        </div>\n      </section>\n    </main>\n')
    cab = cabeza(fuente)
    # GTM diferido, como en las demás páginas (la fuente del 404 lo cargaba de inmediato)
    diferido = re.search(r"    <script>\n      window\.dataLayer = window\.dataLayer \|\| \[\];.*?</script>", (RAIZ / "servicios" / "agentes-ia" / "index.html").read_bytes().decode("utf-8-sig").replace("\r\n", "\n"), re.S).group(0)
    cab = re.sub(r"    <script>\s*\(function \(w, d, s, l, i\).*?</script>", lambda m: diferido, cab, count=1, flags=re.S)
    if 'name="description"' not in cab:
        cab = cab.replace("<title>", '<meta name="description" content="La página que buscas no existe. Vuelve al inicio de Just Dev It o revisa nuestros servicios de software, datos e IA." />\n    <title>', 1)
    salida = armar(cab, "int5 int5--404", pagina, plano(pagina) + "404")
    (RAIZ / "404.html").write_bytes(salida.encode("utf-8"))
    print(f"404.html  {len(salida.encode()) // 1024} KB")


def main() -> None:
    for slug in PAGINAS:
        construir(slug)
    construir_404()
    subprocess.run([sys.executable, "-I", str(RAIZ / "_src" / "og_meta.py")], check=True, cwd=RAIZ)


if __name__ == "__main__":
    main()

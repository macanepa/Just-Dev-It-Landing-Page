"""Arma el blog v5 de justdev.it (índice + artículos) desde los JSON de _src/blog/.

Cada JSON es la fuente de un artículo (slug, title, h1, description, dek, kicker, cover, date,
modified, tema, next, lead, sections, pullquote, pullquote_after, takeaways, faqs, related). Para
sumar un artículo nuevo basta con agregar su JSON y correr:

    uv run --no-project --with fonttools --with brotli python -I _src/v5/construir_blog.py

Idempotente: el <head> se genera completo (mismas metas, GTM diferido y JSON-LD), el diseño sale de
_src/v5/base.css + _src/v5/blog.css y el encabezado y el pie de _src/v5/comun.py.
"""
import html
import json
import math
import pathlib
import re
import subprocess
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import comun  # noqa: E402

RAIZ = comun.RAIZ
SPECS = RAIZ / "_src" / "blog"
BASE = "https://justdev.it"
ORG_ID = f"{BASE}/#organization"
BLOG_ID = f"{BASE}/blog/#blog"
MESES = ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sept", "oct", "nov", "dic"]
DESTACADO = "como-construimos-conector-ia-data-inmobiliaria"
# orden de la grilla: evita dos portadas iguales seguidas
ORDEN = [
    "crear-conector-mcp-claude-python",
    "datos-vertimiento-energia-renovable-chile",
    "politica-uso-ia-empresa-chile-plantilla",
    "api-mercado-publico-python",
    "conectar-claude-power-bi",
    "permisos-edificacion-ine-datos",
    "informacion-continua-fondos-inversion-cmf",
    "chatgpt-claude-sharepoint-permisos",
    "rpa-vs-api-como-decidir",
    "conectar-claude-bigquery-mcp",
    "eliminaciones-intercompania-consolidacion",
    "api-erp-chile-defontana-softland-ia",
    "como-leer-ficha-propiedad-avaluo-fiscal-rol",
    "api-coordinador-electrico-nacional-python",
    "extraer-datos-facturas-xml-dte-ia",
    "cuanto-vale-mi-departamento-comparables-uf-m2",
    "evaluacion-impacto-proteccion-datos-ia",
    "preguntar-ia-propiedad-conector-data-inmobiliaria",
    "conciliar-rcv-sii-cartola-banco",
    "para-que-sirve-data-inmobiliaria-segun-perfil",
    "monitoreo-extracciones-efectivas-dga-api",
    "datos-inmobiliarios-sii-conservador-un-solo-lugar",
    "obligaciones-informacion-pmgd-coordinador",
    "registro-empresas-sociedades-diario-oficial",
    "datos-compraventas-chile",
    "zonificacion-plan-regulador-gis",
    "conectar-chatgpt-claude-datos-empresa",
    "que-es-mcp-conectar-datos-llm-seguro",
    "web-scraping-a-escala-chile",
    "automatizacion-poder-judicial-pjud",
    "cumplir-ley-21719-ia-datos-empresa",
    "automatizacion-generadoras-coordinador-electrico-dga",
    "consolidacion-financiera-multisociedad",
    "extraer-datos-dga-derechos-aprovechamiento-aguas",
    "rag-documentos-internos-empresa",
    "pipeline-datos-sii-conservador-bienes-raices",
]
TEMAS = [("todos", "Todos"), ("ia", "IA y agentes"), ("datos", "Datos"), ("automatizacion", "Automatización")]
SERV = {
    "cc": ("/servicios/capa-de-contexto-ia/", "Context Core", "La capa de contexto que conecta la IA con los datos de tu empresa."),
    "agentes": ("/servicios/agentes-ia/", "Agentes de IA", "Asistentes que consultan tus sistemas con permisos y cada respuesta trazable."),
    "ia": ("/servicios/inteligencia-artificial/", "Inteligencia artificial", "IA aplicada a procesos concretos, sobre tus propios datos."),
    "datos": ("/servicios/data-engineering/", "Ingeniería de datos", "Pipelines que consolidan tus fuentes en una base consultable."),
    "rpa": ("/servicios/automatizacion-rpa/", "Automatización RPA", "Robots de software para reportería, portales y procesos documentales."),
    "medida": ("/servicios/desarrollo-de-software-a-medida/", "Desarrollo de software a medida", "Software construido para tu operación, con alcance cerrado."),
    "energia": ("/industrias/energia-renovable/", "Energía renovable", "Reportería operativa y regulatoria para generadoras."),
    "legal": ("/industrias/legaltech/", "LegalTech", "Automatización del Poder Judicial y del back-office legal."),
    "finanzas": ("/industrias/finanzas/", "Finanzas", "Consolidación, reporting y datos financieros trazables."),
    "mineria": ("/industrias/mineria/", "Minería", "Datos de aguas, concesiones y operación para la industria minera."),
    "caso": ("/casos/data-inmobiliaria/", "Caso Data Inmobiliaria", "Nuestra plataforma de datos inmobiliarios con IA, en producción."),
}
ORG = {"@type": "Organization", "@id": ORG_ID, "name": "Just Dev It", "legalName": "Just Dev It SpA", "taxID": "77.868.183-8",
       "foundingDate": "2023", "url": f"{BASE}/", "logo": f"{BASE}/assets/images/Desktop/logo-principal-blanco.svg",
       "address": {"@type": "PostalAddress", "addressLocality": "Las Condes", "addressRegion": "Región Metropolitana", "addressCountry": "CL"}}
WHATSAPP = "https://wa.me/56994545281?text=Hola%2C%20le%C3%AD%20un%20art%C3%ADculo%20del%20blog%20y%20quiero%20cotizar%20un%20proyecto"
ISOTIPO = ('<svg viewBox="0 0 128 131" width="26" height="27" aria-hidden="true" focusable="false" fill="#fff">'
           '<polygon points="14.65 12.01 0 26.67 28.43 55.09 38.68 65.34 28.43 75.89 0 104.32 14.65 118.97 43.08 90.55 53.33 79.99 57.73 75.89 63.88 69.74 67.98 65.34 63.88 61.24 57.73 55.09 53.33 50.69 43.08 40.44 14.65 12.01"/>'
           '<polygon points="72.67 0 51.87 0 51.87 40.44 62.12 50.69 66.52 55.09 72.67 61.24 76.77 65.34 72.67 69.74 66.52 75.89 62.12 79.99 51.87 90.55 51.87 130.98 72.67 130.98 72.67 90.55 101.1 118.97 115.75 104.32 87.33 75.89 127.76 75.89 127.76 55.09 87.33 55.09 115.75 26.67 101.1 12.01 72.67 40.44 72.67 0"/></svg>')

GTM = """    <!-- Google Tag Manager (mismo contenedor GTM-N67BW2PN, carga diferida) -->
    <!-- GTM se carga en la primera interacción (scroll/touch/click/tecla) o a
         los 8 segundos. Los eventos previos quedan encolados en dataLayer. -->
    <script>
      window.dataLayer = window.dataLayer || [];
      (function (w, d, i) {
        var loaded = false;
        var events = ["pointerdown", "keydown", "scroll", "touchstart"];
        function loadGTM() {
          if (loaded) return;
          loaded = true;
          events.forEach(function (e) { w.removeEventListener(e, loadGTM); });
          w.dataLayer.push({ "gtm.start": new Date().getTime(), event: "gtm.js" });
          var j = d.createElement("script");
          j.async = true;
          j.src = "https://www.googletagmanager.com/gtm.js?id=" + i;
          d.head.appendChild(j);
        }
        events.forEach(function (e) {
          w.addEventListener(e, loadGTM, { once: true, passive: true });
        });
        setTimeout(loadGTM, 8000);
      })(window, document, "GTM-N67BW2PN");
    </script>
    <!-- End Google Tag Manager -->"""
NOSCRIPT = ('    <!-- Google Tag Manager (noscript) -->\n    <noscript><iframe src="https://www.googletagmanager.com/ns.html?id=GTM-N67BW2PN" '
            'height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>\n    <!-- End Google Tag Manager (noscript) -->')
# índice del artículo activo según la sección en pantalla (lo tenía el blog anterior)
TOC_JS = """(function(){var l={};document.querySelectorAll('.bp-toc a[href^="#"]').forEach(function(a){l[a.getAttribute('href').slice(1)]=a;});
var s=[].slice.call(document.querySelectorAll('.bp-sec[id]'));if(!s.length||!('IntersectionObserver' in window))return;
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(!e.isIntersecting)return;var a=l[e.target.id];if(!a)return;
document.querySelectorAll('.bp-toc a.active').forEach(function(x){x.classList.remove('active');});a.classList.add('active');});},{rootMargin:'-35% 0px -55% 0px'});
s.forEach(function(x){io.observe(x);});})();"""

e = lambda x: html.escape(x, quote=True)


def fecha(iso: str) -> str:
    a, m, d = iso.split("-")
    return f"{int(d)} {MESES[int(m) - 1]} {a}"


def utm_por_articulo(html, slug):
    """Cada enlace a Data Inmobiliaria lleva el slug del artículo en utm_content, para que su GA4 sepa qué artículo mandó la visita."""
    return re.sub(r'(href="https://datainmobiliaria\.cl[^"]*utm_campaign=blog)(?![^"]*utm_content)', lambda m: f"{m.group(1)}&amp;utm_content={slug}", html)


def envolver_tablas(html):
    """Toda tabla va en un contenedor con scroll horizontal, para que no ensanche la página en el celular."""
    return re.sub(r'(?<!<div class="bp-tabla">)(<table\b.*?</table>)', r'<div class="bp-tabla">\1</div>', html, flags=re.S)


def plano(h: str) -> str:
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", h))).strip()


def minutos(sp: dict) -> tuple:
    palabras = len(plano(sp["lead"] + "".join(s["html"] for s in sp["sections"])).split())
    return max(3, math.ceil(palabras / 210)), palabras


def cabeza(*, title, desc, url, og_type, jsonld, extra=""):
    return f"""<!DOCTYPE html>
<html lang="es-CL">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />

{GTM}

    <title>{e(title)}</title>
    <meta name="description" content="{e(desc)}" />
    <meta name="robots" content="index, follow, max-image-preview:large" />
    <link rel="canonical" href="{url}" />
    <meta name="geo.region" content="CL-RM" />
    <meta name="geo.placename" content="Las Condes, Santiago, Chile" />
    <meta name="geo.position" content="-33.4103;-70.5680" />
    <meta name="ICBM" content="-33.4103, -70.5680" />

    <meta property="og:type" content="{og_type}" />
    <meta property="og:url" content="{url}" />
    <meta property="og:title" content="{e(title)}" />
    <meta property="og:description" content="{e(desc)}" />
    <meta property="og:image" content="https://justdev.it/assets/images/Desktop/og-image.webp" />
    <meta property="og:site_name" content="Just Dev It" />
    <meta property="og:locale" content="es_CL" />{extra}
    <meta name="twitter:card" content="summary_large_image" />
    <meta name="twitter:title" content="{e(title)}" />
    <meta name="twitter:description" content="{e(desc)}" />
    <meta name="twitter:image" content="https://justdev.it/assets/images/Desktop/og-image.webp" />

    <link rel="icon" type="image/svg+xml" href="/assets/images/Desktop/Isotipo_morado.svg" />

    <script type="application/ld+json">
{json.dumps(jsonld, ensure_ascii=False, indent=2)}
    </script>
"""


def pagina(head: str, cuerpo: str, scripts: str = "") -> str:
    texto = plano(cuerpo) + head
    # swap con respaldo de medidas iguales a Poppins (comun.FALLBACK): siempre Poppins y sin salto de diseño
    estilos = comun.caras_poppins(texto) + comun.css("v5/base.css", "v5/blog.css")
    base_js = comun.SCRIPT_BASE.read_text(encoding="utf-8").strip()
    return (head + f'    <style id="blog-v5">{estilos}</style>\n  </head>\n  <body>\n{NOSCRIPT}\n'
            + comun.encabezado("blog") + cuerpo + comun.PIE
            + f"    <script>\n{base_js}\n{scripts}\n    </script>\n    <script defer src=\"/js/conversion-tracking.js\"></script>\n  </body>\n</html>\n")


def cta(sp=None) -> str:
    extra = ('<a class="lnk" href="/servicios/capa-de-contexto-ia/"><span>Conoce Context Core</span><span class="arr" aria-hidden="true">&rarr;</span></a>'
             if sp and sp.get("tema") == "ia" else "")
    return f"""      <section class="wrap bp-more bp-cta" aria-labelledby="cta-t">
        <div class="bp-cta-in rv">
          <div>
            <p class="kicker"><span>Conversemos</span></p>
            <h2 id="cta-t">¿Tienes un caso parecido <span class="grad">en tu empresa?</span></h2>
            <p>Cuéntanos qué necesitas automatizar, consolidar o consultar con IA. Te entregamos una propuesta con alcance, precio y plazo cerrados.</p>
          </div>
          <div class="bp-cta-acc">
            <a href="/#contacto" class="btn5 btn5--primary"><span>Cotizar proyecto</span><span class="arr" aria-hidden="true">&rarr;</span></a>
            <a href="{WHATSAPP}" target="_blank" rel="noopener" class="btn5 btn5--ghost" data-channel="whatsapp">Hablar por WhatsApp</a>
            {extra}
          </div>
        </div>
      </section>
"""


def articulo(sp: dict, todos: dict) -> None:
    slug = sp["slug"]
    url = f"{BASE}/blog/{slug}/"
    mins, palabras = minutos(sp)
    mod = sp.get("modified", sp["date"])
    img = f"{BASE}/assets/images/blog/{sp['cover']}.svg"
    grafo = {"@context": "https://schema.org", "@graph": [
        ORG,
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Inicio", "item": f"{BASE}/"},
            {"@type": "ListItem", "position": 2, "name": "Blog", "item": f"{BASE}/blog/"},
            {"@type": "ListItem", "position": 3, "name": sp["h1"], "item": url}]},
        {"@type": "BlogPosting", "headline": sp["h1"], "description": sp["description"], "datePublished": sp["date"],
         "dateModified": mod, "inLanguage": "es-CL",
         "image": {"@type": "ImageObject", "url": img, "width": 1200, "height": 675},
         "url": url, "mainEntityOfPage": url, "wordCount": palabras, "timeRequired": f"PT{mins}M",
         "articleSection": sp["kicker"], "isPartOf": {"@id": BLOG_ID}, "author": {"@id": ORG_ID}, "publisher": {"@id": ORG_ID}},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in sp["faqs"]]},
    ]}
    extra = (f'\n    <meta property="article:published_time" content="{sp["date"]}" />'
             f'\n    <meta property="article:modified_time" content="{mod}" />'
             f'\n    <meta property="article:section" content="{e(sp["kicker"])}" />')
    head = cabeza(title=sp["title"], desc=sp["description"], url=url, og_type="article", jsonld=grafo, extra=extra)

    toc = "".join(f'<li><a href="#sec-{i}">{e(s["h2"])}</a></li>' for i, s in enumerate(sp["sections"], 1))
    secs = []
    for i, s in enumerate(sp["sections"], 1):
        secs.append(f'          <section id="sec-{i}" class="bp-sec">\n            <h2>{e(s["h2"])}</h2>\n            {utm_por_articulo(envolver_tablas(s["html"]), slug)}\n          </section>')
        if sp.get("pullquote") and i == sp.get("pullquote_after"):
            secs.append(f'          <blockquote class="bp-quote"><p>{e(sp["pullquote"])}</p></blockquote>')
    resumen = "".join(f"<li>{e(x)}</li>" for x in sp["takeaways"])
    faqs = "".join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in sp["faqs"])
    act = f'<li><time datetime="{sp["date"]}">{fecha(sp["date"])}</time></li>'
    if mod != sp["date"]:
        act += f'<li>Actualizado el <time datetime="{mod}">{fecha(mod)}</time></li>'
    serv = "".join(
        f'<a class="card5 rv" href="{SERV[k][0]}"><strong>{e(SERV[k][1])}</strong><span>{e(SERV[k][2])}</span><i aria-hidden="true">&rarr;</i></a>'
        for k in sp.get("next", []) if k in SERV)
    rel = "".join(
        f'<a class="card5 bp-relc rv" href="/blog/{r}/"><span class="media"><img src="/assets/images/blog/{todos[r]["cover"]}.svg" alt="" width="1200" height="675" loading="lazy" decoding="async" /></span>'
        f'<span class="body"><span class="bk">{e(todos[r]["kicker"])}</span><span class="t">{e(todos[r]["h1"])}</span></span></a>'
        for r in sp.get("related", []) if r in todos)
    cuerpo = f"""    <main id="main-content">
      <article class="bp">
        <header class="bp-hero">
          <div class="bp-bg" aria-hidden="true"></div>
          <div class="wrap">
            <nav class="bp-crumbs" aria-label="Ruta"><a href="/">Inicio</a><span aria-hidden="true">/</span><a href="/blog/">Blog</a></nav>
            <span class="bp-kicker">{e(sp["kicker"])}</span>
            <h1 class="bp-title">{e(sp["h1"])}</h1>
            <p class="bp-dek">{e(sp.get("dek") or sp["description"])}</p>
            <ul class="bp-meta" role="list">{act}<li>{mins} min de lectura</li><li>Just Dev It</li></ul>
          </div>
        </header>
        <figure class="wrap bp-cover"><span class="bp-cover-in"><img src="/assets/images/blog/{sp["cover"]}.svg" alt="Ilustración del artículo: {e(sp["kicker"])}" width="1200" height="675" fetchpriority="high" /></span></figure>
        <div class="wrap bp-zone">
          <aside class="bp-toc" aria-label="Secciones del artículo">
            <p class="bp-toc-t">En este artículo</p>
            <ol>{toc}</ol>
          </aside>
          <div class="bp-body">
            <details class="bp-toc-m"><summary>En este artículo</summary><ol>{toc}</ol></details>
            <div class="bp-lead">
              {utm_por_articulo(sp["lead"], slug)}
            </div>
            <aside class="card5 bp-resumen" aria-label="En resumen"><p class="bp-label">En resumen</p><ul>{resumen}</ul></aside>
{chr(10).join(secs)}
            <section class="bp-faq" aria-labelledby="faq-t">
              <p class="kicker"><span>FAQ</span></p>
              <h2 id="faq-t">Preguntas frecuentes</h2>
              {faqs}
            </section>
            <aside class="card5 bp-autor" aria-label="Sobre el autor">
              <span class="mk">{ISOTIPO}</span>
              <div><p class="bp-label">Escrito por</p><strong>Just Dev It</strong><p>Consultora de software, datos e IA en Santiago de Chile. Construimos Data Inmobiliaria y conectamos la IA con los datos de las empresas.</p></div>
              <a class="lnk" href="/#nosotros"><span>Conoce al equipo</span><span class="arr" aria-hidden="true">&rarr;</span></a>
            </aside>
          </div>
        </div>
      </article>
      <section class="wrap bp-more" aria-labelledby="serv-t">
        <p class="kicker"><span>Siguiente paso</span></p>
        <h2 id="serv-t">Cómo te ayudamos con esto</h2>
        <div class="bp-serv">{serv}</div>
      </section>
      <section class="wrap bp-more" aria-labelledby="rel-t">
        <p class="kicker"><span>Sigue leyendo</span></p>
        <h2 id="rel-t">Artículos relacionados</h2>
        <div class="bp-rel">{rel}</div>
      </section>
{cta(sp)}    </main>
"""
    destino = RAIZ / "blog" / slug / "index.html"
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(pagina(head, cuerpo, TOC_JS), encoding="utf-8")
    print(f"blog/{slug}/  {palabras} palabras, {mins} min")


def indice(todos: dict) -> None:
    url = f"{BASE}/blog/"
    title = "Blog de automatización, datos e IA en Chile | Just Dev It"
    desc = ("Artículos técnicos de automatización, datos, web scraping, agentes de IA (MCP) y LegalTech para empresas en Chile. "
            "Lee los casos reales y cotiza tu proyecto.")
    orden = [DESTACADO] + [s for s in ORDEN if s in todos] + [s for s in todos if s not in ORDEN and s != DESTACADO]
    grafo = {"@context": "https://schema.org", "@graph": [
        ORG,
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Inicio", "item": f"{BASE}/"},
            {"@type": "ListItem", "position": 2, "name": "Blog", "item": url}]},
        {"@type": "Blog", "@id": BLOG_ID, "name": "Blog de Just Dev It", "url": url, "description": desc, "inLanguage": "es-CL",
         "publisher": {"@id": ORG_ID},
         "blogPost": [{"@type": "BlogPosting", "headline": todos[s]["h1"], "url": f"{BASE}/blog/{s}/",
                       "datePublished": todos[s]["date"], "dateModified": todos[s].get("modified", todos[s]["date"])} for s in orden]},
    ]}
    head = cabeza(title=title, desc=desc, url=url, og_type="website", jsonld=grafo)
    f = todos[DESTACADO]
    fm, _ = minutos(f)
    cuenta = {t: sum(1 for s in orden[1:] if t == "todos" or todos[s].get("tema") == t) for t, _ in TEMAS}
    radios = "".join(f'<input type="radio" name="tema" id="t-{t}"{" checked" if t == "todos" else ""} /><label for="t-{t}">{n}<span>{cuenta[t]}</span></label>'
                     for t, n in TEMAS)
    tarjetas = []
    # la primera tarjeta va ancha; si la grilla de 3 columnas queda con un hueco al final, la última también
    n = len(orden) - 1
    anchas = {0} | ({n - 1} if (n + 1) % 3 == 2 else set())
    for i, s in enumerate(orden[1:]):
        sp = todos[s]
        m, _ = minutos(sp)
        tarjetas.append(
            f'<a class="card5 bi-card rv{" bi-card--wide" if i in anchas else ""}" href="/blog/{s}/" data-tema="{sp.get("tema", "")}">'
            f'<span class="media"><img src="/assets/images/blog/{sp["cover"]}.svg" alt="" width="1200" height="675" loading="lazy" decoding="async" /></span>'
            f'<span class="body"><span class="bk">{e(sp["kicker"])}</span><span class="t">{e(sp["h1"])}</span>'
            f'<span class="d">{e(sp.get("dek") or sp["description"])}</span><span class="mt">{m} min de lectura</span></span></a>')
    cuerpo = f"""    <main id="main-content">
      <header class="bp-hero bi-hero">
        <div class="bp-bg" aria-hidden="true"></div>
        <div class="wrap">
          <p class="kicker"><b>Just Dev It</b><span>Notas</span></p>
          <h1 class="bi-title">El <span class="grad">blog</span></h1>
          <p class="bi-lead">Automatización, ingeniería de datos, web scraping, agentes de IA y LegalTech aplicados a empresas en Chile. Casos reales, guías y respuestas a lo que nos preguntan.</p>
        </div>
      </header>
      <section class="wrap bi-feat" aria-label="Artículo destacado">
        <a class="card5 bi-feat-in" href="/blog/{DESTACADO}/">
          <span class="media"><img src="/assets/images/blog/{f["cover"]}.svg" alt="Ilustración: {e(f["kicker"])}" width="1200" height="675" fetchpriority="high" /></span>
          <span class="body">
            <span class="bi-tag">Destacado</span>
            <span class="bk">{e(f["kicker"])}</span>
            <span class="t">{e(f["h1"])}</span>
            <span class="d">{e(f.get("dek") or f["description"])}</span>
            <span class="mt">{fm} min de lectura</span>
            <span class="lnk"><span>Leer el artículo</span><span class="arr" aria-hidden="true">&rarr;</span></span>
          </span>
        </a>
      </section>
      <section class="wrap bi-list" aria-labelledby="lista-t">
        <div class="bi-bar">
          <h2 id="lista-t">Todas las notas</h2>
          <fieldset class="bi-topics"><legend class="sr-only">Filtrar artículos por tema</legend>{radios}</fieldset>
        </div>
        <div class="bi-grid">{"".join(tarjetas)}</div>
      </section>
{cta()}    </main>
"""
    (RAIZ / "blog" / "index.html").write_text(pagina(head, cuerpo), encoding="utf-8")
    print("blog/index.html")


def main() -> None:
    todos = {}
    for p in sorted(SPECS.glob("*.json")):
        sp = json.loads(p.read_text(encoding="utf-8"))
        todos[sp["slug"]] = sp
    for sp in todos.values():
        articulo(sp, todos)
    indice(todos)
    subprocess.run([sys.executable, "-I", str(RAIZ / "_src" / "inyectar_v4.py")], check=True, cwd=RAIZ)
    subprocess.run([sys.executable, "-I", str(RAIZ / "_src" / "og_meta.py")], check=True, cwd=RAIZ)


if __name__ == "__main__":
    main()

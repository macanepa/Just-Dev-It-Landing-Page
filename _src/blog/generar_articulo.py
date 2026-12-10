"""Genera un artículo nuevo del blog desde un JSON (_src/blog/<archivo>.json) clonando la estructura
de blog/que-es-mcp-conectar-datos-llm-seguro/index.html (mismo diseño, GTM y tipografías).

    python -I _src/blog/generar_articulo.py _src/blog/conector-di.json [_src/blog/otro.json ...]

Escribe blog/<slug>/index.html. El índice del blog, el sitemap y llms.txt se actualizan aparte.
"""
import html
import json
import math
import pathlib
import re
import sys

RAIZ = pathlib.Path(__file__).resolve().parents[2]
PLANTILLA = RAIZ / "blog" / "que-es-mcp-conectar-datos-llm-seguro" / "index.html"
BASE = "https://justdev.it"
ORG = "https://justdev.it/#organization"
CATEGORIA = {
    "que-es-mcp-conectar-datos-llm-seguro": ("IA · MCP", "mcp"),
    "web-scraping-a-escala-chile": ("Web scraping · Datos", "scraping"),
    "consolidacion-financiera-multisociedad": ("Finanzas · Datos", "finanzas"),
    "automatizacion-generadoras-coordinador-electrico-dga": ("Energía · RPA", "energia"),
    "automatizacion-poder-judicial-pjud": ("LegalTech · RPA", "legaltech"),
    "cumplir-ley-21719-ia-datos-empresa": ("IA · Cumplimiento", "compliance"),
    "pipeline-datos-sii-conservador-bienes-raices": ("Datos · Ingeniería", "scraping"),
    "extraer-datos-dga-derechos-aprovechamiento-aguas": ("Datos · Minería y energía", "energia"),
    "rag-documentos-internos-empresa": ("IA · RAG", "rag"),
}


def titulo_de(slug: str) -> str:
    s = (RAIZ / "blog" / slug / "index.html").read_bytes().decode("utf-8-sig")
    return html.unescape(re.sub(r"<[^>]+>", "", re.search(r"<h1[^>]*>(.*?)</h1>", s, re.S).group(1))).strip()


def texto_plano(h: str) -> str:
    return html.unescape(re.sub(r"<[^>]+>", " ", h))


def generar(spec: dict, especificaciones: dict) -> None:
    t = PLANTILLA.read_bytes().decode("utf-8-sig")
    crlf = "\r\n" in t
    t = t.replace("\r\n", "\n")
    slug = spec["slug"]
    url = f"{BASE}/blog/{slug}/"
    esc = lambda x: html.escape(x, quote=True)
    CATEGORIA.update({k: (v["kicker"], v["cover"]) for k, v in especificaciones.items()})

    # metas
    t = re.sub(r"<title>.*?</title>", f"<title>{esc(spec['title'])}</title>", t, count=1, flags=re.S)
    for patron, valor in [
        (r'(<meta name="description" content=")[^"]*(")', spec["description"]),
        (r'(<meta property="og:title" content=")[^"]*(")', spec["title"]),
        (r'(<meta property="og:description" content=")[^"]*(")', spec["description"]),
        (r'(<meta property="og:url" content=")[^"]*(")', url),
        (r'(<link rel="canonical" href=")[^"]*(")', url),
        (r'(<meta name="twitter:title" content=")[^"]*(")', spec["title"]),
        (r'(<meta name="twitter:description" content=")[^"]*(")', spec["description"]),
    ]:
        t, n = re.subn(patron, lambda m: m.group(1) + esc(valor) + m.group(2), t, count=1)
    t = re.sub(r'(<meta property="article:published_time" content=")[^"]*(")', lambda m: m.group(1) + spec["date"] + m.group(2), t)
    t = re.sub(r'(<meta property="article:modified_time" content=")[^"]*(")', lambda m: m.group(1) + spec["date"] + m.group(2), t)
    t = re.sub(r'<meta name="keywords" content="[^"]*"\s*/>\s*', "", t)

    # schema
    palabras = len(texto_plano(spec["lead"] + "".join(s["html"] for s in spec["sections"])).split())
    minutos = max(3, math.ceil(palabras / 210))
    grafo = {"@context": "https://schema.org", "@graph": [
        json.loads(re.search(r'"@graph":\s*\[\s*(\{.*?"@id": "https://justdev.it/#organization".*?\})\s*,\s*\{\s*"@type": "BreadcrumbList"', t, re.S).group(1)),
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Inicio", "item": f"{BASE}/"},
            {"@type": "ListItem", "position": 2, "name": "Blog", "item": f"{BASE}/blog/"},
            {"@type": "ListItem", "position": 3, "name": spec["h1"], "item": url}]},
        {"@type": "BlogPosting", "headline": spec["h1"], "description": spec["description"],
         "datePublished": spec["date"], "dateModified": spec["date"], "inLanguage": "es-CL",
         "image": f"{BASE}/assets/images/blog/{spec['cover']}.svg", "url": url, "mainEntityOfPage": url,
         "wordCount": palabras, "timeRequired": f"PT{minutos}M", "articleSection": spec["kicker"],
         "author": {"@id": ORG}, "publisher": {"@id": ORG}},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in spec["faqs"]]},
    ]}
    t = re.sub(r'<script type="application/ld\+json">.*?</script>',
               lambda m: '<script type="application/ld+json">\n' + json.dumps(grafo, ensure_ascii=False, indent=2) + "\n    </script>",
               t, count=1, flags=re.S)

    # cuerpo
    toc = "\n".join(f'          <li><a href="#sec-{i}"><i></i><span>{esc(s["h2"])}</span></a></li>' for i, s in enumerate(spec["sections"], 1))
    secciones = []
    for i, s in enumerate(spec["sections"], 1):
        secciones.append(f'        <section id="sec-{i}" class="reveal">\n          <h2>{esc(s["h2"])}</h2>\n          {s["html"]}\n        </section>')
        if i == spec.get("pullquote_after"):
            secciones.append(f'        <blockquote class="pullquote reveal"><span>{esc(spec["pullquote"])}</span></blockquote>')
    cuerpo = f'        <section class="reveal lead-sec">\n          {spec["lead"]}\n        </section>\n' + "\n".join(secciones)
    t = re.sub(r'(<span class="blog-kicker">)[^<]*(</span>\s*<h1>)', lambda m: m.group(1) + esc(spec["kicker"]) + m.group(2), t, count=1)
    t = re.sub(r"<h1>.*?</h1>", f"<h1>{esc(spec['h1'])}</h1>", t, count=1, flags=re.S)
    t = re.sub(r'(<p class="dek">).*?(</p>)', lambda m: m.group(1) + esc(spec["description"]) + m.group(2), t, count=1, flags=re.S)
    t = re.sub(r'(<div class="article-meta">\s*<span>)[^<]*(</span><span class="dot"></span>\s*<span>)[^<]*(</span>)',
               lambda m: m.group(1) + spec["date"] + m.group(2) + f"{minutos} min de lectura" + m.group(3), t, count=1)
    t = re.sub(r'(<div class="cover reveal"><div class="frame"><img src=")[^"]*(" alt=")[^"]*(")',
               lambda m: m.group(1) + f"/assets/images/blog/{spec['cover']}.svg" + m.group(2) + esc("Ilustración del artículo: " + spec["kicker"]) + m.group(3), t, count=1)
    t = re.sub(r"(<ol>).*?(</ol>\s*</aside>)", lambda m: m.group(1) + "\n" + toc + "\n        " + m.group(2), t, count=1, flags=re.S)
    t = re.sub(r'(<article class="post-body">).*?(</article>)', lambda m: m.group(1) + "\n" + cuerpo + "\n      " + m.group(2), t, count=1, flags=re.S)
    lista = "\n".join(f"            <li>{esc(x)}</li>" for x in spec["takeaways"])
    t = re.sub(r'(<div class="takeaways reveal">.*?<ul>).*?(</ul>)', lambda m: m.group(1) + "\n" + lista + "\n        " + m.group(2), t, count=1, flags=re.S)
    faqs = "\n".join(f'      <details class="q">\n        <summary>{esc(q)}</summary>\n        <p>{esc(a)}</p>\n      </details>' for q, a in spec["faqs"])
    t = re.sub(r'(<h2>Preguntas frecuentes</h2>).*?(\s*</div>\s*<section class="related)', lambda m: m.group(1) + "\n" + faqs + m.group(2), t, count=1, flags=re.S)
    tarjetas = []
    for r in spec["related"]:
        cat, cov = CATEGORIA[r]
        tit = especificaciones[r]["h1"] if r in especificaciones else titulo_de(r)
        tarjetas.append(f'        <a class="rcard" href="/blog/{r}/">\n          <div class="rc-art"><img src="/assets/images/blog/{cov}.svg" alt="" loading="lazy" width="1200" height="675" /></div>\n          <div class="rc-body"><span class="rk">{esc(cat)}</span>\n          <h3>{esc(tit)}</h3></div>\n        </a>')
    t = re.sub(r'(<div class="related-grid">).*?(</div>\s*</section>\s*<section class="final-cta">)', lambda m: m.group(1) + "\n" + "\n".join(tarjetas) + "\n      " + m.group(2), t, count=1, flags=re.S)
    # <main> quedó dentro de la barra superior en la plantilla (error del PR 29): se abre después
    t = t.replace("      </nav>\n    <main>\n    </div>", "      </nav>\n    </div>\n    <main>")

    destino = RAIZ / "blog" / slug / "index.html"
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_bytes(("﻿" + t).encode("utf-8"))
    print(f"blog/{slug}/index.html  {palabras} palabras, {minutos} min")


def main() -> None:
    specs = [json.loads(pathlib.Path(a).read_text(encoding="utf-8")) for a in sys.argv[1:]]
    porslug = {s["slug"]: s for s in specs}
    for s in specs:
        generar(s, porslug)


if __name__ == "__main__":
    main()

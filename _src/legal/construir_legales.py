"""Arma /privacidad/, /cookies/ y /terminos/ con el mismo molde de los artículos del blog (base v5).

    uv run --no-project --with fonttools --with brotli python -I _src/legal/construir_legales.py

El texto vive en contenido.py. Después de cambiarlo, subir VERSION y VIGENCIA allá.
"""
import pathlib
import subprocess
import sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
sys.path.insert(0, str(AQUI.parent / "v5"))
import construir_blog as cb  # noqa: E402
import contenido as c  # noqa: E402


def construir(slug: str, pg: dict) -> None:
    url = f"{cb.BASE}/{slug}/"
    grafo = {"@context": "https://schema.org", "@graph": [
        cb.ORG,
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Inicio", "item": f"{cb.BASE}/"},
            {"@type": "ListItem", "position": 2, "name": pg["h1"], "item": url}]},
        {"@type": "WebPage", "name": pg["h1"], "url": url, "inLanguage": "es-CL", "dateModified": c.VIGENCIA,
         "isPartOf": {"@id": f"{cb.BASE}/#website"}, "publisher": {"@id": cb.ORG_ID}},
    ]}
    head = cb.cabeza(title=pg["title"], desc=pg["desc"], url=url, og_type="website", jsonld=grafo)
    toc = "".join(f'<li><a href="#sec-{i}">{cb.e(h)}</a></li>' for i, (h, _) in enumerate(pg["secciones"], 1))
    secs = "\n".join(f'          <section id="sec-{i}" class="bp-sec">\n            <h2>{cb.e(h)}</h2>\n            {cb.envolver_tablas(html.strip())}\n          </section>'
                     for i, (h, html) in enumerate(pg["secciones"], 1))
    otras = " · ".join(f'<a href="/{s}/">{cb.e(p["h1"])}</a>' for s, p in c.PAGINAS.items() if s != slug)
    cuerpo = f"""    <main id="main-content">
      <article class="bp bp--legal">
        <header class="bp-hero">
          <div class="bp-bg" aria-hidden="true"></div>
          <div class="wrap">
            <nav class="bp-crumbs" aria-label="Ruta"><a href="/">Inicio</a><span aria-hidden="true">/</span><span>Legal</span></nav>
            <span class="bp-kicker">Legal</span>
            <h1 class="bp-title">{cb.e(pg["h1"])}</h1>
            <p class="bp-dek">{cb.e(pg["dek"])}</p>
            <ul class="bp-meta" role="list"><li>Versión {c.VERSION}</li><li>Vigente desde el <time datetime="{c.VIGENCIA}">{c.VIGENCIA_TEXTO}</time></li><li>Just Dev It SpA</li></ul>
          </div>
        </header>
        <div class="wrap bp-zone">
          <aside class="bp-toc" aria-label="Secciones">
            <p class="bp-toc-t">En esta página</p>
            <ol>{toc}</ol>
          </aside>
          <div class="bp-body">
            <details class="bp-toc-m"><summary>En esta página</summary><ol>{toc}</ol></details>
{secs}
            <p class="bp-legal-otras">También: {otras}</p>
          </div>
        </div>
      </article>
    </main>
"""
    destino = cb.RAIZ / slug / "index.html"
    destino.parent.mkdir(parents=True, exist_ok=True)
    html_final = cb.pagina(head, cuerpo).replace('class="nav-link active"', 'class="nav-link"')  # ninguna sección del menú queda marcada
    destino.write_text(html_final, encoding="utf-8")
    print(f"{slug}/  {len(cb.plano(cuerpo).split())} palabras")


def main() -> None:
    for slug, pg in c.PAGINAS.items():
        construir(slug, pg)
    subprocess.run([sys.executable, "-I", str(cb.RAIZ / "_src" / "inyectar_v4.py")], check=True, cwd=cb.RAIZ)


if __name__ == "__main__":
    main()

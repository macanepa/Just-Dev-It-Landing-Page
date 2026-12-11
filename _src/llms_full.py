"""Escribe llms-full.txt: el texto de cada página del sitio en Markdown, para que un modelo de lenguaje
lo lea entero sin cargar HTML (GEO).

    uv run --no-project python -I _src/llms_full.py

Lee las URL del sitemap.xml, toma el <main> de cada página generada y lo pasa a Markdown simple
(títulos, párrafos, listas, tablas como filas). Omite scripts, estilos, SVG, lo marcado como
aria-hidden o hidden y los textos duplicados del carrusel de prensa.
"""
import html
import pathlib
import re
from html.parser import HTMLParser

RAIZ = pathlib.Path(__file__).resolve().parents[1]
BLOQUES = {"p", "li", "h1", "h2", "h3", "h4", "figcaption", "dt", "dd", "summary", "blockquote", "tr"}
SALTAR = {"script", "style", "svg", "noscript", "template", "button", "form", "nav", "header", "footer", "iframe"}


class Texto(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.en_main = 0
        self.saltando = 0
        self.pila = []
        self.salida = []
        self.actual = []
        self.titulo = ""
        self.en_titulo = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "title":
            self.en_titulo = True
        if tag == "main":
            self.en_main += 1
        clases = (a.get("class") or "").split()
        oculto = a.get("aria-hidden") == "true" or ("hidden" in a and "dvc-grupo" not in clases) or "dvc-visual" in clases or "h8-demo" in clases
        if self.en_main and (tag in SALTAR or oculto or self.saltando):
            if tag not in ("br", "img", "input", "meta", "link", "source", "hr"):
                self.saltando += 1
                self.pila.append(("salta", tag))
            return
        if not self.en_main:
            return
        if tag in BLOQUES:
            self._cerrar()
            self.pila.append(("bloque", tag))
        elif tag in ("div", "section", "article", "figure", "ul", "ol"):
            self._cerrar()
        elif tag == "br":
            self.actual.append(" ")
        elif tag == "img" and a.get("alt"):
            self.salida.append(("img", a["alt"]))

    def handle_endtag(self, tag):
        if tag == "title":
            self.en_titulo = False
        if self.pila and self.pila[-1][1] == tag and self.pila[-1][0] == "salta":
            self.pila.pop()
            self.saltando -= 1
            return
        if self.saltando:
            return
        if tag in BLOQUES and self.pila and self.pila[-1] == ("bloque", tag):
            self.pila.pop()
            self._cerrar(tag)
        if tag in ("td", "th"):
            self.actual.append(" | ")
        elif tag in ("strong", "b", "span", "a", "em", "small") and self.actual:
            self.actual.append(" ")
        elif tag in ("div", "section", "article", "figure") and not (self.pila and self.pila[-1][0] == "bloque"):
            self._cerrar()
        if tag == "main":
            self._cerrar()
            self.en_main -= 1

    def handle_data(self, data):
        if self.en_titulo:
            self.titulo += data
        if self.en_main and not self.saltando:
            self.actual.append(data)

    def _cerrar(self, tag="p"):
        t = re.sub(r"\s+", " ", "".join(self.actual)).strip(" |")
        self.actual = []
        if t:
            self.salida.append((tag, t))


def markdown(ruta: pathlib.Path) -> tuple[str, str]:
    p = Texto()
    p.feed(ruta.read_text(encoding="utf-8"))
    lineas, vistos = [], set()
    for tag, t in p.salida:
        clave = (tag, t)
        if clave in vistos and tag in ("li", "p"):
            continue
        vistos.add(clave)
        if tag == "h1":
            lineas.append(f"\n# {t}\n")
        elif tag == "h2":
            lineas.append(f"\n## {t}\n")
        elif tag in ("h3", "h4", "summary", "dt"):
            lineas.append(f"\n### {t}\n")
        elif tag == "li":
            lineas.append(f"- {t}")
        elif tag == "tr":
            lineas.append(f"| {t} |")
        elif tag == "img":
            continue
        else:
            lineas.append(f"\n{t}\n")
    texto = re.sub(r"\n{3,}", "\n\n", "\n".join(lineas)).strip()
    return html.unescape(p.titulo.strip()), texto


def main() -> None:
    urls = re.findall(r"<loc>(https://justdev\.it[^<]*)</loc>", (RAIZ / "sitemap.xml").read_text(encoding="utf-8"))
    partes = ["# Just Dev It · texto completo del sitio",
              "",
              "> Texto de cada página de https://justdev.it, generado desde el HTML publicado. Resumen y "
              "enlaces en https://justdev.it/llms.txt.",
              ""]
    for url in urls:
        rel = url.replace("https://justdev.it/", "")
        archivo = RAIZ / (rel + "index.html" if rel.endswith("/") or rel == "" else rel)
        if not archivo.exists():
            continue
        titulo, texto = markdown(archivo)
        partes += ["", "---", "", f"URL: {url}", f"Título: {titulo}", "", texto]
    salida = "\n".join(partes).strip() + "\n"
    (RAIZ / "llms-full.txt").write_text(salida, encoding="utf-8")
    print(f"llms-full.txt: {len(urls)} páginas, {len(salida.encode()) // 1024} KB")


if __name__ == "__main__":
    main()

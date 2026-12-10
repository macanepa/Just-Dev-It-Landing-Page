"""Diseño v4 de las páginas interiores: hero partido con visual propio, CSS y clases de aparición.

Fuentes (en _src/):
  v4-interior.css            lo común de todas las interiores
  paginas/<página>.css       lo propio de una página (opcional)
  visuales/<página>.svg      el visual del hero (contenido interior del <svg>; si el archivo
                             empieza con <svg se inserta tal cual)
Idempotente: se puede correr las veces que haga falta. Desde la raíz del repo:
    python _src/inyectar_interiores.py
"""
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from inyectar_v4 import minificar  # noqa: E402

RAIZ = pathlib.Path(__file__).resolve().parent.parent
SRC = RAIZ / "_src"
PAGINAS = {
    "servicios/agentes-ia": "v4-int",
    "servicios/automatizacion-rpa": "v4-int",
    "servicios/capa-de-contexto-ia": "v4-int",
    "servicios/data-engineering": "v4-int",
    "servicios/desarrollo-de-software-a-medida": "v4-int",
    "servicios/inteligencia-artificial": "v4-int",
    "industrias/energia-renovable": "v4-int",
    "industrias/finanzas": "v4-int",
    "industrias/legaltech": "v4-int",
    "industrias/mineria": "v4-int",
    "casos/data-inmobiliaria": "v4-caso",
}
DEFS = (
    '<defs>'
    '<radialGradient id="v4-halo" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#9B61A4" stop-opacity=".3"/><stop offset="1" stop-color="#9B61A4" stop-opacity="0"/></radialGradient>'
    '<linearGradient id="v4-linea" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="480" y2="0"><stop offset="0" stop-color="#04C7AA"/><stop offset="1" stop-color="#9B61A4"/></linearGradient>'
    '<linearGradient id="v4-borde" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#B37BBF"/><stop offset="1" stop-color="#04C7AA"/></linearGradient>'
    '<linearGradient id="v4-barra" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#9B61A4"/><stop offset="1" stop-color="#26E0C0"/></linearGradient>'
    '<linearGradient id="v4-barra-h" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#26E0C0"/><stop offset="1" stop-color="#9B61A4"/></linearGradient>'
    '<linearGradient id="v4-area" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#26E0C0" stop-opacity=".28"/><stop offset="1" stop-color="#26E0C0" stop-opacity="0"/></linearGradient>'
    '<linearGradient id="v4-monte" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2A2440"/><stop offset="1" stop-color="#121826"/></linearGradient>'
    '</defs>'
)


def svg_de(slug: str) -> str:
    crudo = (SRC / "visuales" / f"{slug}.svg").read_text(encoding="utf-8").strip()
    crudo = re.sub(r">\s+<", "><", crudo)
    if crudo.startswith("<svg"):
        return crudo
    return ('<svg class="v4-vis" viewBox="0 0 480 380" width="480" height="380" '
            'xmlns="http://www.w3.org/2000/svg" aria-hidden="true" focusable="false">'
            f"{DEFS}{crudo}</svg>")


def css_de(slug: str) -> str:
    css = (SRC / "v4-interior.css").read_text(encoding="utf-8")
    propio = SRC / "paginas" / f"{slug}.css"
    if propio.exists():
        css += "\n" + propio.read_text(encoding="utf-8")
    return minificar(css)


def procesar(ruta: str, cuerpo: str) -> bool:
    p = RAIZ / ruta / "index.html"
    slug = ruta.split("/")[-1]
    s = p.read_bytes().decode("utf-8")
    original = s

    # 1) clase del body
    m = re.search(r"<body([^>]*)>", s)
    attrs = m.group(1)
    if cuerpo not in attrs:
        if 'class="' in attrs:
            nuevo = attrs.replace('class="', f'class="{cuerpo} ', 1)
        else:
            nuevo = f'{attrs} class="{cuerpo}"'
        s = s[: m.start()] + f"<body{nuevo}>" + s[m.end():]

    # 2) hero partido con el visual entre marcadores
    visual = f"<!--v4:visual-->{svg_de(slug)}<!--/v4:visual-->"
    if "<!--v4:visual-->" in s:
        s = re.sub(r"<!--v4:visual-->.*?<!--/v4:visual-->", lambda _: visual, s, count=1, flags=re.S)
    elif "page-hero-inner" in s:  # Context Core: ya venía partido desde el prototipo
        s = s.replace('class="page-hero page-hero--split"', 'class="page-hero"', 1)
        s = re.sub(r'(<div class="page-hero-visual" aria-hidden="true">)\s*<svg.*?</svg>',
                   lambda mm: mm.group(1) + visual, s, count=1, flags=re.S)
    else:
        h = re.search(r'(<header class="page-hero">)(.*?)(\n\s*</header>)', s, flags=re.S)
        interior = h.group(2)
        bloque = (f'{h.group(1)}\n      <div class="page-hero-inner">\n        <div class="page-hero-copy">'
                  f'{interior}\n        </div>\n        <div class="page-hero-visual" aria-hidden="true">'
                  f'{visual}</div>\n      </div>{h.group(3)}')
        s = s[: h.start()] + bloque + s[h.end():]

    # 3) CSS propio de la página
    estilo = f'<style id="diseno-v4">{css_de(slug)}</style>'
    if '<style id="diseno-v4">' in s:
        s = re.sub(r'<style id="diseno-v4">.*?</style>', lambda _: estilo, s, count=1, flags=re.S)
    else:
        s = re.sub(r'(<style id="v4-base">.*?</style>)', lambda mm: mm.group(1) + "\n    " + estilo, s, count=1, flags=re.S)

    # 4) aparición por scroll en tarjetas, cajas y preguntas (no en el hero)
    for viejo, nuevo in (('class="feature-card"', 'class="feature-card v4-reveal"'),
                         ('class="case-box"', 'class="case-box v4-reveal"'),
                         ('<details class="faq">', '<details class="faq v4-reveal">')):
        s = s.replace(viejo, nuevo)

    if s != original:
        p.write_bytes(s.encode("utf-8"))
        return True
    return False


def main() -> None:
    n = 0
    for ruta, cuerpo in PAGINAS.items():
        if procesar(ruta, cuerpo):
            n += 1
            print("v4 interior:", ruta)
    print(f"{n} páginas actualizadas")


if __name__ == "__main__":
    main()

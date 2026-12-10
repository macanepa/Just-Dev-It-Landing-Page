"""Arma index.html del home v5 desde _src/home/ (body.html, home.css, script.js, en.json).

Conserva del index.html actual todo el <head> salvo los <style> (metas, schema, GTM) y el noscript
de GTM. Incrusta Poppins 400/600/800 subseteada a los glifos que usa la página (es y en) y escribe
el bloque home5 de config/translations.js: el español sale del propio HTML (una sola fuente) y el
inglés de en.json. Después corre _src/inyectar_v4.py para la capa común.

    uv run --no-project --with fonttools --with brotli python -I _src/home/construir_home.py
"""
import base64
import io
import json
import pathlib
import re
import subprocess
import sys
from html.parser import HTMLParser

RAIZ = pathlib.Path(__file__).resolve().parents[2]
SRC = RAIZ / "_src" / "home"
FUENTES = pathlib.Path.home() / ".claude/plugins/cache/justdevit/jdi/1.12.2/skills/just-dev-it-design/assets/fonts"


def minificar_css(css: str) -> str:
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    css = re.sub(r"\s+", " ", css)
    css = re.sub(r"\s*([{};:,>])\s*", r"\1", css)
    css = css.replace(";}", "}")
    # recupera espacios necesarios en selectores descendientes tras ':' de pseudo-clases no hace falta;
    # pero sí dentro de valores como "0 0" ya preservados por el reemplazo de \s+ a un espacio.
    return css.strip()


class Extractor(HTMLParser):
    """Devuelve {clave: html interno} para cada elemento con data-i18n o data-i18n-html home5.*"""

    def __init__(self, fuente: str):
        super().__init__(convert_charrefs=False)
        self.fuente = fuente
        self.lineas = [0]
        for ln in fuente.splitlines(keepends=True):
            self.lineas.append(self.lineas[-1] + len(ln))
        self.pila = []
        self.salida = {}

    def _off(self):
        l, c = self.getpos()
        return self.lineas[l - 1] + c

    VACIOS = {"img", "input", "br", "meta", "link", "hr", "source"}

    def handle_starttag(self, tag, attrs):
        if tag in self.VACIOS:
            return
        d = dict(attrs)
        clave = d.get("data-i18n-html") or d.get("data-i18n")
        inicio = self._off() + len(self.get_starttag_text())
        self.pila.append((tag, clave, inicio))

    def handle_endtag(self, tag):
        if tag in self.VACIOS:
            return
        while self.pila:
            t, clave, inicio = self.pila.pop()
            if t == tag:
                if clave and clave.startswith("home5."):
                    self.salida[clave] = self.fuente[inicio:self._off()].strip()
                return


def anidar(plano: dict) -> dict:
    raiz = {}
    for k, v in plano.items():
        partes = k.split(".")[1:]
        nodo = raiz
        for p in partes[:-1]:
            nodo = nodo.setdefault(p, {})
        nodo[partes[-1]] = v
    return raiz


def bloque_js(d: dict, sangria: str) -> str:
    texto = json.dumps(d, ensure_ascii=False, indent=2)
    texto = "\n".join(sangria + ln if i else ln for i, ln in enumerate(texto.splitlines()))
    return f"{sangria}// home5:inicio (lo escribe _src/home/construir_home.py)\n{sangria}home5: {texto},\n{sangria}// home5:fin\n"


def subset_base64(ttf: pathlib.Path, texto: str) -> str:
    from fontTools import subset
    from fontTools.ttLib import TTFont
    opciones = subset.Options()
    opciones.flavor = "woff2"
    opciones.layout_features = ["kern", "liga"]
    opciones.hinting = False
    opciones.desubroutinize = True
    fuente = TTFont(str(ttf))
    sub = subset.Subsetter(options=opciones)
    sub.populate(text=texto)
    sub.subset(fuente)
    buf = io.BytesIO()
    fuente.flavor = "woff2"
    fuente.save(buf)
    return base64.b64encode(buf.getvalue()).decode()


def main() -> None:
    actual = (RAIZ / "index.html").read_bytes().decode("utf-8-sig")
    head = actual[: actual.index("</head>")]
    head = re.sub(r"\s*<style[^>]*>.*?</style>", "", head, flags=re.S).rstrip()
    noscript = re.search(r"<!-- Google Tag Manager \(noscript\) -->\s*<noscript>.*?</noscript>", actual, flags=re.S).group(0)

    cuerpo = (SRC / "body.html").read_text(encoding="utf-8")
    en = json.loads((SRC / "en.json").read_text(encoding="utf-8"))
    ex = Extractor(cuerpo)
    ex.feed(cuerpo)
    es = ex.salida
    faltan = sorted(set(es) - set(en))
    sobran = sorted(set(en) - set(es))
    if faltan or sobran:
        sys.exit(f"claves sin inglés: {faltan}\nclaves en inglés sin uso: {sobran}")

    # translations.js: bloque home5 en es y en
    tp = RAIZ / "config" / "translations.js"
    t = tp.read_bytes().decode("utf-8")
    nl = "\r\n" if "\r\n" in t else "\n"
    t = re.sub(r"[ \t]*// home5:inicio.*?// home5:fin\r?\n", "", t, flags=re.S)
    for lengua, datos in (("es", es), ("en", en)):
        marca = f"  {lengua}: {{{nl}"
        assert t.count(marca) == 1, (lengua, t.count(marca))
        t = t.replace(marca, marca + bloque_js(anidar(datos), "    ").replace("\n", nl), 1)
    tp.write_bytes(t.encode("utf-8"))

    # tipografía subseteada a lo que usa la página (HTML + todas las traducciones)
    glifos = set(cuerpo + t + "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789 .,;:!?¡¿'\"()%+-/&@#*·→←↗×©")
    texto = "".join(sorted(c for c in glifos if ord(c) >= 32))
    caras = []
    for peso, archivo in [(400, "Poppins-Regular.ttf"), (600, "Poppins-SemiBold.ttf"), (800, "Poppins-ExtraBold.ttf")]:
        b64 = subset_base64(FUENTES / archivo, texto)
        caras.append(f"@font-face{{font-family:'Poppins';font-style:normal;font-weight:{peso};font-display:swap;src:url(data:font/woff2;base64,{b64}) format('woff2')}}")
    # 500 se pide en el menú: lo resuelve la de 400 con síntesis desactivada
    caras.append("@font-face{font-family:'Poppins Fallback';src:local('Arial'),local('Helvetica Neue'),local('Helvetica');size-adjust:112.16%;ascent-override:93.62%;descent-override:31.21%;line-gap-override:8.92%}")
    css = "".join(caras) + minificar_css((RAIZ / "_src" / "v5" / "base.css").read_text(encoding="utf-8")) + minificar_css((SRC / "home.css").read_text(encoding="utf-8"))

    script = (RAIZ / "_src" / "v5" / "base.js").read_text(encoding="utf-8") + "\n" + (SRC / "script.js").read_text(encoding="utf-8")
    html = (
        "﻿" + head + f'\n    <style id="home-v5">{css}</style>\n  </head>\n  <body>\n    {noscript}\n\n'
        + cuerpo.rstrip() + "\n\n"
        + '    <script type="module" src="js/i18n.js"></script>\n'
        + '    <script defer src="js/conversion-tracking.js"></script>\n'
        + "    <script>\n" + script.rstrip() + "\n    </script>\n  </body>\n</html>\n"
    )
    (RAIZ / "index.html").write_bytes(html.encode("utf-8"))
    print(f"index.html: {len(html.encode('utf-8')) // 1024} KB, {len(es)} claves home5, {len(texto)} glifos")
    subprocess.run([sys.executable, "-I", str(RAIZ / "_src" / "inyectar_v4.py"), "index.html"], check=True, cwd=RAIZ)
    subprocess.run([sys.executable, "-I", str(RAIZ / "_src" / "og_meta.py")], check=True, cwd=RAIZ)


if __name__ == "__main__":
    main()

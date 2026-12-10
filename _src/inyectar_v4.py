"""Inyecta _src/v4-base.css (minificado) como <style id="v4-base"> en todas las páginas HTML.

Idempotente: si el bloque existe lo reemplaza. Se corre desde la raíz del repo:
    python _src/inyectar_v4.py              # todas las páginas
    python _src/inyectar_v4.py index.html   # solo las rutas indicadas
"""
import pathlib
import re

RAIZ = pathlib.Path(__file__).resolve().parent.parent
FUERA = {"_src", "node_modules", ".git", "sections", "docs", "assets"}


def minificar(css: str) -> str:
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    css = re.sub(r"\s+", " ", css)
    css = re.sub(r"\s*([{};:,>])\s*", r"\1", css)
    return css.replace(";}", "}").strip()


def main() -> None:
    bloque = f'<style id="v4-base">{minificar((RAIZ / "_src" / "v4-base.css").read_text(encoding="utf-8"))}</style>'
    cambiadas = 0
    import sys
    objetivos = [RAIZ / a for a in sys.argv[1:]] or sorted(RAIZ.rglob("*.html"))
    for p in objetivos:
        if FUERA & set(p.relative_to(RAIZ).parts):
            continue
        s = p.read_bytes().decode("utf-8")
        if re.search(r'<style id="v4-base">.*?</style>', s, flags=re.S):
            nuevo = re.sub(r'<style id="v4-base">.*?</style>', lambda m: bloque, s, count=1, flags=re.S)
        elif '<style id="diseno-v4">' in s:
            nuevo = s.replace('<style id="diseno-v4">', bloque + '\n    <style id="diseno-v4">', 1)
        elif "</head>" in s:
            nuevo = s.replace("</head>", bloque + "\n  </head>", 1)
        else:
            continue
        if nuevo != s:
            p.write_bytes(nuevo.encode("utf-8"))
            cambiadas += 1
            print("v4-base:", p.relative_to(RAIZ).as_posix())
    print(f"{cambiadas} páginas actualizadas")


if __name__ == "__main__":
    main()

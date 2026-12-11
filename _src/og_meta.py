"""Apunta og:image, og:image:secure_url, og:image:type y twitter:image de cada página a assets/og/<slug>.jpg.

Uso: python _src/og_meta.py [ruta del repo]   (por defecto, el repo que contiene _src/). Lo corren los
constructores de _src/ al final, para que la imagen por página sobreviva a cada regeneración.
Solo toca páginas cuya imagen existe en assets/og/. Soporta etiquetas de varias líneas y cualquier
orden de atributos.
"""
import pathlib
import re
import sys

RAIZ = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parents[1]


def slug(p: pathlib.Path) -> str:
    rel = p.parent.relative_to(RAIZ).as_posix()
    return "home" if rel == "." else rel.replace("/", "-")


def fijar(html: str, attr: str, nombre: str, valor: str) -> tuple[str, int]:
    patron = re.compile(r'<meta\b[^>]*\b' + attr + r'="' + re.escape(nombre) + r'"[^>]*>', re.S)
    def cambiar(m):
        tag = m.group(0)
        return re.sub(r'content="[^"]*"', f'content="{valor}"', tag, count=1, flags=re.S)
    return patron.subn(cambiar, html)


def main() -> None:
    for p in sorted(RAIZ.rglob("index.html")):
        if {"_src", "node_modules", "assets", "sections", "docs"} & set(p.relative_to(RAIZ).parts):
            continue
        s_ = slug(p)
        img = RAIZ / "assets" / "og" / f"{s_}.jpg"
        if not img.exists():
            print("sin imagen:", s_)
            continue
        url = f"https://justdev.it/assets/og/{s_}.jpg"
        html = p.read_bytes().decode("utf-8")
        total = 0
        for attr, nombre, valor in [("property", "og:image", url), ("property", "og:image:secure_url", url),
                                    ("property", "og:image:type", "image/jpeg"), ("name", "twitter:image", url)]:
            html, n = fijar(html, attr, nombre, valor)
            total += n
        p.write_bytes(html.encode("utf-8"))
        print(f"{s_}: {total} etiquetas")


if __name__ == "__main__":
    main()

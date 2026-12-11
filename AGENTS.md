# AGENTS.md · sitio web justdev.it

Instrucciones para cualquier IA o persona que trabaje en este repo. `CLAUDE.md` solo las importa.
El repo es PÚBLICO: nada sensible en commits, PR ni archivos (cifras internas, clientes no
autorizados, rutas locales, credenciales).

## Qué es la empresa

- Just Dev It SpA (RUT 77.868.183-8), consultora chilena de software, datos e inteligencia
  artificial. Fundada en 2023 en Santiago (Las Condes) por Joaquín Espíldora (CEO) y Matías
  Cánepa (CTO).
- Servicios: Context Core (capa de contexto que conecta Claude, ChatGPT u otra IA compatible con
  MCP a los datos, documentos y procesos de una empresa, de solo lectura y con los permisos de
  cada persona), software a medida, ingeniería de datos, automatización RPA, agentes de IA e IA
  aplicada a documentos. No se ofrece desarrollo web ni e-commerce.
- Industrias con página: energía renovable, legal y cobranza (LegalTech), minería y finanzas.
- Producto propio: Data Inmobiliaria (datainmobiliaria.cl): ficha de cada propiedad, mapa con
  isócronas y estadísticas, chat y conector de IA para Claude, ChatGPT y Gemini. Su cifra pública
  es la del mensaje de marca vigente de DI (al 07-12-2026: 9,6 millones de roles del SII,
  compraventas desde 1998).
- Clientes que se pueden nombrar en público: Copec, Pacific Hydro Chile, Ameris, Contego, Macal,
  Grupo DLC y ESE Business School (UANDES); Copec, Ameris y Grupo DLC, autorizados por Joaquín el
  11-12-2026. Ningún otro sin autorización escrita de Joaquín.

## Cómo se arma el sitio (v5, desde el 10-12-2026)

Sitio estático en GitHub Pages (push a `main` publica; CNAME justdev.it; Cloudflare delante con
redirecciones 301 de `www` y `http`). Las páginas se GENERAN desde `_src/`; no se editan a mano
los `index.html` generados.

| Qué | Fuente | Constructor |
|---|---|---|
| Base común (tokens, encabezado, pie, tarjetas, formularios, apariciones) | `_src/v5/base.css`, `base.js`, `comun.py` | la usan todos |
| Home | `_src/home/body.html`, `home.css`, `script.js`, `en.json` | `uv run --no-project --with fonttools --with brotli python -I _src/home/construir_home.py` |
| Servicios, industrias, caso DI y 404 | `_src/v5/interior.css` + contenido desde git y `_src/visuales/` | `_src/v5/construir_interiores.py` (mismo comando) |
| Blog | un JSON por artículo en `_src/blog/` + `blog.css` | `_src/v5/construir_blog.py` (mismo comando) |
| Imagen para compartir de cada página | `assets/og/` | `_src/og_meta.py` (lo llaman los constructores) |
| Resumen para IA | `llms.txt` (a mano) y `llms-full.txt` | `uv run --no-project python -I _src/llms_full.py` |

- Después de tocar la base común se corren los tres constructores: copian la base en cada página.
- Poppins 400 y 600 va incrustada y recortada a los glifos de cada página, con un respaldo de
  medidas iguales (no mueve el diseño al cargar).
- i18n: el español del HTML es la fuente de verdad para SEO. El inglés del home sale de
  `_src/home/en.json` y el constructor escribe el bloque `home5` de `config/translations.js`.
  `js/i18n.js` traduce solo cuando el visitante lo pide; nunca cambia `<html lang>`, title ni metas.
- `_preview/` guarda propuestas de diseño (Jekyll no publica carpetas con guion bajo).
- Herramientas (Lighthouse, capturas, Bing, Search Console) en `../Just-Dev-It-Landing-tools/`;
  estado y decisiones en `../Just-Dev-It-Landing-docs/estado_seo.md` (fuera de este repo).

## Reglas de diseño (pedidas por Joaquín, no se cambian sin preguntar)

- Letra contenida: títulos en Poppins 600, nunca 800; nada gigante. Hero de unos 60 px en
  escritorio, títulos de sección de unos 40 px, logo del encabezado de 22 px de alto.
- Frases cortas que resalten; nada de párrafos largos en letra grande.
- Secciones claras (`.sec-claro`) y oscuras se alternan; el encabezado cambia de tono solo.
- Nada inclinado ni en perspectiva (marea).
- Ninguna animación que dependa de la posición del scroll y deje contenido a medio camino: las
  apariciones parten al entrar en pantalla y terminan solas (`base.js`). El scroll solo maneja la
  barra de avance y la línea de "Cómo trabajamos".
- El hero muestra el producto (consola de Claude que responde con fuentes). Data Inmobiliaria se
  muestra como recorrido guiado sobre capturas reales de página completa.
- Capturas de Data Inmobiliaria: salen de las presentaciones tipo de DI y van sin el menú de
  usuario, con dirección, rol, direcciones de unidades e ID de avisos desenfocados.
- Cada cambio se revisa en reposo en 1828x912, 1366x768 y 390x844, y Lighthouse queda en 100.

## Reglas SEO y GEO para toda página

- Title único de hasta 60 caracteres (`{Keyword principal} | Just Dev It`); meta description de
  150 a 160 caracteres; canonical absoluto; OG completo con `og:locale es_CL` e imagen propia.
- Sin hreflang (hay una sola URL por página).
- Un solo H1 con la keyword; H2 y H3 en orden.
- JSON-LD: nodo Organization con `@id https://justdev.it/#organization` en el `@graph` de cada
  página; Service, BlogPosting o lo que corresponda; FAQPage solo con preguntas y respuestas que
  están visibles en la página.
- GEO (que la IA pueda citar la página): la primera frase de cada sección responde la pregunta de
  forma directa y completa; definiciones explícitas ("Context Core es…"); listas y tablas con
  datos concretos; fuente y fecha de cada cifra; preguntas frecuentes reales al final.
- `llms.txt` resume la empresa y enlaza cada página; `llms-full.txt` trae el texto de las
  páginas. Se actualizan en el mismo cambio que agrega o cambia una página.
- Mínimo 2 enlaces internos de entrada y de salida por página; toda URL nueva va al
  `sitemap.xml` con `lastmod` real. Si una URL cambia, redirección 301 en Cloudflare.
- Robots permite a los buscadores y a los rastreadores de IA (GPTBot, OAI-SearchBot,
  ClaudeBot, PerplexityBot, Google-Extended y otros).

## Reglas de contenido

- Español de Chile, directo y técnico-comercial B2B; a la persona se le habla de tú. Sin guion
  largo ni medio como conector, sin superlativos vacíos ni promesas absolutas.
- Solo afirmaciones verificables. Métricas y resultados: los publicados en el sitio o los que
  Joaquín entregue por escrito. Si falta un dato, `[CONFIRMAR: …]` y se avisa en el PR.
- Sin precios publicados ni plazos o SLA genéricos: el llamado es cotizar según alcance.
- Nunca relleno, keyword stuffing, contenido duplicado ni schema con datos falsos.
- Fuentes públicas: no se discute en el sitio el estado legal de una fuente ni de qué archivo o
  formulario salen los datos de Data Inmobiliaria (para el origen, solo lo que dice
  datainmobiliaria.cl). Lo que el sitio promete extraer respeta las condiciones de uso y el
  robots.txt de la fuente: el del Diario Oficial excluye casi todas sus publicaciones (10-12-2026).
- Artículos del blog: `_src/blog/<slug>.json`; al sumar uno, va en `ORDEN` de
  `construir_blog.py` (sin dos portadas iguales seguidas), en `sitemap.xml` y en `llms.txt`, y se
  corren `construir_blog.py` y `llms_full.py`. Las tablas se envuelven solas para el celular.

## Trabajo

1. Rama propia y PR; nunca commit directo a `main`. Publicar es mergear a `main` y lo autoriza
   Joaquín cada vez.
2. Commits en español, descriptivos.
3. No tocar el snippet GTM-N67BW2PN sin confirmación.
4. Sin librerías ni frameworks nuevos; imágenes en WebP con carga diferida y alt descriptivo.

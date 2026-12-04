# Cuadernos del Recuerdo (cuadernosdelrecuerdo.pages.dev, sin dominio propio por ahora)

Web de fichas gratis para colorear para personas mayores con láminas del libro KDP de Diego «Colorea y recuerda: la España de antes» (autor: Cuadernos del Recuerdo) y enlaces a sus libros en Amazon.

- `python3 generar.py` crea `dist/` (Cloudflare Pages: build `python3 generar.py`, salida `dist`).
- `fichas.py` genera las fichas (WebP + PDF A4 con título y pregunta + pack ZIP) desde los originales del libro (no están en el repo: carpeta `src/`; en el ordenador de Diego: Descargas/kdp1-espana-de-antes.zip). Las fichas generadas están en `site/static/fichas/`. Textos en `fichas.json`.
- 12 fichas visibles como máximo de este libro y solo 6 descargables (PDF y ZIP); las otras 6 llevan «Está en el libro» (`GRATIS` en generar.py).
- ID de seguimiento propio: `cuadernosrecuerdo-21` (TAG en generar.py).
- Enlaces a Amazon con rel="sponsored nofollow noopener", aviso "Publicidad" arriba, sin precios escritos a mano ni estrellas/opiniones.
- Salud: actividad de ocio y conversación; nunca prometer que mejora la memoria, previene o trata el Alzheimer/demencia.
- Diseño propio, letra grande y alto contraste (público mayor). Sin enlaces a las otras webs de Diego.
- Cada página nueva con contenido propio; nada de páginas en serie de plantilla.

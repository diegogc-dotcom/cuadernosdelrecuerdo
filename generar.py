"""Cuadernos del Recuerdo: web estática. python3 generar.py -> dist/"""
import os, json, shutil, datetime, html

ROOT = os.path.dirname(os.path.abspath(__file__))
DIST = os.path.join(ROOT, "dist")
DOMAIN = "https://cuadernosdelrecuerdo.pages.dev"
TAG = "cuadernosrecuerdo-21"
HOY = datetime.date.today().isoformat()
FICHAS = json.load(open(os.path.join(ROOT, "fichas.json"), encoding="utf-8"))

LIBROS = [
    dict(slug="colorea", titulo="Colorea y recuerda: la España de antes", asin="B0HT7LC9F1",
         sub="50 dibujos grandes y sencillos para colorear, con una pregunta en cada página para recordar y conversar.",
         puntos=["Escenas de la escuela, el pueblo, la casa, los oficios y las fiestas de antes",
                 "Trazo grueso y sin detalles diminutos: fáciles de ver y de colorear",
                 "Una pregunta en letra grande bajo cada dibujo para animar la conversación",
                 "Impreso a una sola cara y en formato grande (21,6 × 27,9 cm)"]),
    dict(slug="sopa", titulo="Sopa de letras y recuerda: la España de antes", asin="B0HTFBHQ1Y",
         sub="50 sopas de letras con letra muy grande, con preguntas para conversar y soluciones al final.",
         puntos=["Temas de antes: la escuela, los oficios, las fiestas, la cocina",
                 "Letra muy grande y cuadrículas despejadas",
                 "Una pregunta en cada página para charlar al terminar",
                 "Soluciones al final del libro"]),
]

def amazon(asin):
    return f"https://www.amazon.es/dp/{asin}?tag={TAG}"

CSS = """
:root{--papel:#fbf6ec;--tinta:#1d2230;--suave:#4a4f5c;--teja:#a63d22;--teja-osc:#7d2c17;--oliva:#3f5a2a;--crema:#fff;--borde:#e3d6bd}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--papel);color:var(--tinta);font:400 1.25rem/1.65 'Atkinson Hyperlegible',system-ui,sans-serif}
a{color:var(--teja-osc);text-underline-offset:3px}a:hover{color:var(--teja)}
h1,h2,h3{font-family:'Fraunces',Georgia,serif;line-height:1.15;color:var(--tinta);margin:0 0 .5em}
h1{font-size:clamp(2.2rem,5vw,3.6rem);font-weight:700;letter-spacing:-.01em}
h2{font-size:clamp(1.7rem,3.4vw,2.4rem);font-weight:700}
h3{font-size:1.4rem;font-weight:700}
.aviso{background:var(--tinta);color:#fff;font-size:.95rem;text-align:center;padding:.45rem 1rem}
.aviso a{color:#ffd9a8}
.wrap{max-width:1120px;margin:0 auto;padding:0 1.25rem}
header.top{display:flex;align-items:center;justify-content:space-between;gap:1rem;padding:1.1rem 0;flex-wrap:wrap}
.marca{display:flex;align-items:center;gap:.6rem;text-decoration:none;color:var(--tinta);font:700 1.45rem 'Fraunces',Georgia,serif}
.marca span.sello{display:inline-grid;place-items:center;width:46px;height:46px;border-radius:50%;background:var(--teja);color:#fff;font-size:1.3rem}
nav.menu{display:flex;gap:1.3rem;flex-wrap:wrap}nav.menu a{color:var(--tinta);text-decoration:none;font-weight:700}
nav.menu a:hover{color:var(--teja)}
.hero{display:grid;grid-template-columns:1.05fr 1fr;gap:2.5rem;align-items:center;padding:2rem 0 3rem}
.hero p.lead{font-size:1.4rem;color:var(--suave);max-width:34ch}
.hero img{width:100%;height:auto;border-radius:22px;box-shadow:0 18px 40px -18px rgba(60,30,10,.45);border:6px solid #fff}
.btn{display:inline-flex;align-items:center;gap:.5rem;background:var(--teja);color:#fff!important;text-decoration:none;font-weight:700;padding:.9rem 1.5rem;border-radius:999px;font-size:1.15rem;border:0;cursor:pointer;min-height:52px}
.btn:hover{background:var(--teja-osc)}
.btn.sec{background:#fff;color:var(--tinta)!important;border:2px solid var(--tinta)}
.btn.sec:hover{background:var(--tinta);color:#fff!important}
.acciones{display:flex;gap:.8rem;flex-wrap:wrap;margin-top:1.4rem}
.chips{display:flex;gap:.6rem;flex-wrap:wrap;margin:1.2rem 0 0;padding:0;list-style:none}
.chips li{background:#fff;border:1px solid var(--borde);border-radius:999px;padding:.35rem .9rem;font-size:1rem;font-weight:700}
section.blk{padding:3rem 0;border-top:1px solid var(--borde)}
.pasos{display:grid;grid-template-columns:repeat(3,1fr);gap:1.2rem;counter-reset:p}
.paso{background:#fff;border:1px solid var(--borde);border-radius:18px;padding:1.4rem;position:relative}
.paso:before{counter-increment:p;content:counter(p);display:grid;place-items:center;width:44px;height:44px;border-radius:50%;background:var(--oliva);color:#fff;font:700 1.3rem 'Fraunces',serif;margin-bottom:.6rem}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:1.4rem}
.ficha{background:#fff;border:1px solid var(--borde);border-radius:18px;overflow:hidden;display:flex;flex-direction:column}
.ficha img{width:100%;height:auto;aspect-ratio:4/5;object-fit:contain;background:#fff;border-bottom:1px solid var(--borde);padding:.6rem}
.ficha .txt{padding:1rem 1.1rem 1.2rem;display:flex;flex-direction:column;gap:.5rem;flex:1}
.ficha h3{margin:0;font-size:1.3rem}
.ficha p{margin:0;color:var(--suave);font-size:1.08rem}
.ficha a.dl{margin-top:auto;align-self:flex-start;font-weight:700;background:var(--tinta);color:#fff;text-decoration:none;padding:.55rem 1rem;border-radius:10px}
.ficha a.dl:hover{background:var(--teja)}
.ficha a.dl.libro{background:var(--teja);display:block;align-self:stretch;text-align:center;white-space:normal;font-size:1rem;padding:.55rem .6rem}.ficha a.dl.libro:hover{background:var(--teja-osc)}
.pack{display:flex;justify-content:space-between;align-items:center;gap:1rem;flex-wrap:wrap;background:var(--oliva);color:#fff;border-radius:20px;padding:1.5rem 1.8rem;margin-top:2rem}
.pack h3{color:#fff;margin:0}.pack p{margin:.2rem 0 0;color:#eef3e6}
.pack .btn{background:#fff;color:var(--oliva)!important}.pack .btn:hover{background:#ffe9c7}
.libro{display:grid;grid-template-columns:320px 1fr;gap:2rem;align-items:center;background:#fff;border:1px solid var(--borde);border-radius:22px;padding:1.8rem;margin-bottom:1.6rem}
.libro img{width:100%;border-radius:14px}
.libro ul{padding-left:1.2rem;margin:.6rem 0 1rem}
.libro .placa{display:grid;place-items:center;aspect-ratio:1;border-radius:14px;background:repeating-linear-gradient(45deg,#f1e6d0 0 14px,#f8f0e0 14px 28px);font:700 1.8rem 'Fraunces',serif;text-align:center;padding:1rem;color:var(--tinta)}
.nota{font-size:1rem;color:var(--suave)}
.faq details{background:#fff;border:1px solid var(--borde);border-radius:14px;padding:1rem 1.2rem;margin-bottom:.8rem}
.faq summary{font-weight:700;cursor:pointer;font-size:1.2rem}
.prose{max-width:760px}.prose li{margin-bottom:.45rem}
.caja{background:#fff;border-left:6px solid var(--teja);border-radius:12px;padding:1.1rem 1.3rem;margin:1.4rem 0}
footer{background:var(--tinta);color:#e9e6df;padding:2.5rem 0;margin-top:3rem;font-size:1rem}
footer a{color:#ffd9a8}
footer .cols{display:flex;justify-content:space-between;gap:1.5rem;flex-wrap:wrap}
@media (max-width:860px){.hero,.libro{grid-template-columns:1fr}.pasos{grid-template-columns:1fr}.hero{padding-top:.5rem}}
@media print{.aviso,header.top,footer,.acciones{display:none}}
"""

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:wght@400;700&family=Fraunces:opsz,wght@9..144,700&display=swap" rel="stylesheet">')

def page(ruta, titulo, desc, cuerpo, jsonld=None):
    url = DOMAIN + ruta
    ld = f'<script type="application/ld+json">{json.dumps(jsonld, ensure_ascii=False)}</script>' if jsonld else ""
    return f"""<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(titulo)}</title><meta name="description" content="{html.escape(desc)}"><link rel="canonical" href="{url}">
<meta property="og:title" content="{html.escape(titulo)}"><meta property="og:description" content="{html.escape(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{DOMAIN}/portada-colorea-y-recuerda.webp"><meta property="og:type" content="website">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">{FONTS}<style>{CSS}</style>{ld}</head><body>
<div class="aviso">Publicidad · Esta web enlaza a nuestros libros en Amazon. Si compras a través de estos enlaces, Amazon nos paga una pequeña comisión. <a href="/aviso-legal/">Más información</a></div>
<div class="wrap"><header class="top"><a class="marca" href="/"><span class="sello">✎</span>Cuadernos del Recuerdo</a>
<nav class="menu"><a href="/#fichas">Fichas gratis</a><a href="/taller-de-memoria-con-fichas/">Taller de memoria</a><a href="/libros/">Libros</a></nav></header></div>
<main>{cuerpo}</main>
<footer><div class="wrap cols"><div><strong>Cuadernos del Recuerdo</strong><br>Fichas y libros para colorear, recordar y conversar.<br>Las fichas son gratuitas para uso personal, en familia, en residencias y centros de día.</div>
<div><a href="/libros/">Nuestros libros</a><br><a href="/aviso-legal/">Aviso legal</a><br><a href="/privacidad/">Privacidad</a></div></div></footer>
</body></html>"""

def libro_cta(l, h="h3"):
    puntos = "".join(f"<li>{p}</li>" for p in l["puntos"])
    img = ('<img src="/portada-colorea-y-recuerda.webp" alt="Ilustración de una pareja de abuelos coloreando juntos un libro en la cocina" width="700" height="612" loading="lazy">'
           if l["slug"] == "colorea" else f'<div class="placa">Sopa de letras<br>y recuerda</div>')
    return f"""<div class="libro">{img}<div><{h}>{l['titulo']}</{h}><p>{l['sub']}</p><ul>{puntos}</ul>
<a class="btn" href="{amazon(l['asin'])}" rel="sponsored nofollow noopener" target="_blank">Ver el libro en Amazon →</a>
<p class="nota">El precio y la disponibilidad los indica Amazon en la ficha del libro.</p></div></div>"""

GRATIS = 6  # fichas descargables; las otras 6 se ven pero están en el libro


def boton(i, f):
    if i < GRATIS:
        return f'<a class="dl" href="/fichas/{f["slug"]}.pdf" download>Descargar PDF</a>'
    return f'<a class="dl libro" href="{amazon(LIBROS[0]["asin"])}" rel="sponsored nofollow noopener" target="_blank">🔒 Está en el libro →</a>'


def inicio():
    tarjetas = "".join(f"""<article class="ficha"><img src="/fichas/{f['slug']}.webp" alt="Dibujo para colorear: {f['titulo'].lower()}" width="600" height="750" loading="lazy">
<div class="txt"><h3>{f['titulo']}</h3><p>{f['pregunta']}</p>{boton(i, f)}</div></article>""" for i, f in enumerate(FICHAS))
    cuerpo = f"""<div class="wrap"><section class="hero"><div><h1>Fichas para colorear para personas mayores</h1>
<p class="lead">Dibujos grandes de la España de antes, con una pregunta en cada ficha para recordar y conversar. Gratis, en PDF y listas para imprimir en A4.</p>
<div class="acciones"><a class="btn" href="#fichas">Ver las fichas gratis</a><a class="btn sec" href="/fichas/fichas-colorear-mayores-espana-de-antes.zip" download>Descargar las 6 gratis</a></div>
<ul class="chips"><li>Trazo grueso</li><li>Letra grande</li><li>Sin registro</li></ul></div>
<img src="/portada-colorea-y-recuerda.webp" alt="Pareja de abuelos coloreando juntos un libro en una cocina antigua" width="700" height="612"></section></div>
<section class="blk"><div class="wrap"><h2>Cómo usarlas</h2><div class="pasos">
<div class="paso"><h3>Imprime</h3><p>En A4, a una cara. Mejor en papel de 100 g o más si vais a usar rotuladores.</p></div>
<div class="paso"><h3>Colorea sin prisas</h3><p>Lápices gruesos o rotuladores de punta ancha. No hay que acabar la ficha en un día.</p></div>
<div class="paso"><h3>Conversa</h3><p>Lee en voz alta la pregunta de abajo y deja que salgan las historias. Esa es la mejor parte.</p></div>
</div></div></section>
<section class="blk" id="fichas"><div class="wrap"><h2>Fichas para colorear: 6 gratis para imprimir</h2><p>Puedes descargar e imprimir gratis las 6 primeras; las otras 6 son una muestra del libro. Todas son láminas de nuestro libro <a href="/libros/">«Colorea y recuerda: la España de antes»</a>: la escuela, la casa, la cocina, la radio, la mesa camilla…</p>
<div class="grid">{tarjetas}</div>
<div class="pack"><div><h3>Las 6 fichas gratis en un solo archivo</h3><p>6 PDF en A4 listos para imprimir, en un ZIP.</p></div><a class="btn" href="/fichas/fichas-colorear-mayores-espana-de-antes.zip" download>Descargar el pack</a></div></div></section>
<section class="blk"><div class="wrap"><h2>¿Quieres las 50 escenas?</h2>{libro_cta(LIBROS[0])}</div></section>
<section class="blk faq"><div class="wrap prose"><h2>Preguntas frecuentes</h2>
<details><summary>¿Puedo usarlas en una residencia o centro de día?</summary><p>Sí. Puedes imprimirlas y fotocopiarlas para tus talleres y grupos. Solo pedimos que no se vendan ni se publiquen en otras webs.</p></details>
<details><summary>¿Sirven para personas con Alzheimer o demencia?</summary><p>Muchas familias y profesionales las usan como actividad tranquila y para charlar sobre recuerdos. No son un tratamiento: si hay un diagnóstico, el equipo que acompaña a la persona es quien mejor puede orientar las actividades.</p></details>
<details><summary>¿Qué lápices van mejor?</summary><p>Lápices de colores gruesos o triangulares, ceras blandas o rotuladores de punta ancha. Se agarran mejor y cansan menos la mano.</p></details>
<details><summary>¿Cada cuánto subís fichas nuevas?</summary><p>Iremos añadiendo temas. Las del libro completo tienen 50 escenas y hay también un libro de sopas de letras con letra muy grande.</p></details>
</div></section>"""
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": "¿Puedo usarlas en una residencia o centro de día?", "acceptedAnswer": {"@type": "Answer", "text": "Sí. Puedes imprimirlas y fotocopiarlas para tus talleres y grupos. Solo pedimos que no se vendan ni se publiquen en otras webs."}},
        {"@type": "Question", "name": "¿Qué lápices van mejor?", "acceptedAnswer": {"@type": "Answer", "text": "Lápices de colores gruesos o triangulares, ceras blandas o rotuladores de punta ancha."}}]}
    return page("/", "Fichas para colorear para personas mayores gratis (PDF) · Cuadernos del Recuerdo",
                "Fichas para colorear para personas mayores, 6 gratis para imprimir: dibujos grandes de la España de antes con una pregunta para recordar y conversar. PDF A4 para imprimir.",
                cuerpo, ld)

def taller():
    lista = "".join(f"<li><strong>{f['titulo']}:</strong> {f['pregunta']}</li>" for f in FICHAS)
    cuerpo = f"""<div class="wrap prose" style="padding:1.5rem 1.25rem 3rem"><h1>Cómo organizar un taller de memoria con fichas para colorear</h1>
<p class="lead" style="font-size:1.35rem;color:var(--suave)">Una guía práctica para residencias, centros de día y familias: cómo preparar una sesión de colorear y conversar sobre la vida de antes, paso a paso.</p>
<div class="caja">Esta guía describe una actividad de ocio y conversación. No sustituye la valoración ni las indicaciones del equipo profesional que acompaña a cada persona.</div>
<h2>Qué se necesita</h2><ul><li>Una ficha impresa por persona (en A4, a una cara). Puedes usar <a href="/#fichas">nuestras fichas gratis</a>.</li>
<li>Lápices gruesos, ceras blandas o rotuladores de punta ancha.</li><li>Una mesa bien iluminada y sillas cómodas con apoyabrazos.</li><li>Entre 40 y 60 minutos, y un grupo pequeño: de 4 a 8 personas funciona bien.</li></ul>
<h2>La sesión, paso a paso</h2><ol>
<li><strong>Bienvenida (5 min).</strong> Presenta el tema del día con una frase sencilla: «Hoy vamos a hablar de la escuela de cuando éramos pequeños».</li>
<li><strong>Elegir ficha (5 min).</strong> Mejor ofrecer dos o tres para elegir que imponer una. Elegir también es participar.</li>
<li><strong>Colorear (15–25 min).</strong> Sin prisas y sin corregir. Si alguien no quiere colorear, puede mirar, opinar de colores o ayudar a otro.</li>
<li><strong>Conversar (15 min).</strong> Lee en voz alta la pregunta de la ficha. Deja silencios, repite lo que te cuentan y haz preguntas abiertas: «¿Y cómo era?», «¿Quién estaba contigo?».</li>
<li><strong>Cierre (5 min).</strong> Pon las fichas juntas en la mesa o en un corcho. Ver el trabajo del grupo da mucha satisfacción.</li></ol>
<h2>Consejos que funcionan</h2><ul>
<li><strong>Adapta la dificultad:</strong> si a alguien le cuesta, recorta la ficha y deja solo el dibujo principal; si le resulta fácil, propón añadir un fondo o escribir un recuerdo debajo.</li>
<li><strong>Respeta los recuerdos tristes:</strong> la escuela o la posguerra pueden traer recuerdos difíciles. Escucha, valida y cambia de tema con suavidad si hace falta.</li>
<li><strong>Implica a la familia:</strong> enviar la ficha coloreada a casa con la pregunta de abajo es una forma fácil de que los nietos pregunten y escuchen.</li>
<li><strong>Repite temas:</strong> volver a la misma escena otra semana no aburre; a menudo salen historias nuevas.</li></ul>
<h2>Las preguntas de las fichas</h2><ul>{lista}</ul>
<h2>Más material</h2><p>En nuestro libro <a href="/libros/">«Colorea y recuerda»</a> hay 50 escenas con su pregunta, y en «Sopa de letras y recuerda» 50 sopas de letras con letra muy grande sobre los mismos temas.</p>
<div class="acciones"><a class="btn" href="/#fichas">Descargar las fichas gratis</a><a class="btn sec" href="/libros/">Ver los libros</a></div></div>"""
    ld = {"@context": "https://schema.org", "@type": "HowTo", "name": "Cómo organizar un taller de memoria con fichas para colorear",
          "totalTime": "PT50M", "step": [{"@type": "HowToStep", "name": n} for n in ["Bienvenida", "Elegir ficha", "Colorear", "Conversar", "Cierre"]]}
    return page("/taller-de-memoria-con-fichas/", "Taller de memoria con fichas para colorear: guía para residencias y centros de día",
                "Cómo organizar una sesión de colorear y conversar con personas mayores: materiales, pasos, tiempos y consejos. Con fichas gratis para imprimir.", cuerpo, ld)

def libros():
    cuerpo = f"""<div class="wrap" style="padding:1.5rem 1.25rem 3rem"><h1>Nuestros libros</h1>
<p class="lead" style="font-size:1.35rem;color:var(--suave);max-width:40ch">Libros de actividades para personas mayores sobre la vida de antes en España, hechos para pasar un buen rato y conversar.</p>
{''.join(libro_cta(l, 'h2') for l in LIBROS)}</div>"""
    return page("/libros/", "Libros para colorear y sopas de letras para personas mayores · Cuadernos del Recuerdo",
                "«Colorea y recuerda» y «Sopa de letras y recuerda»: libros de actividades con letra grande sobre la España de antes, con preguntas para conversar.", cuerpo)

def legal():
    a = page("/aviso-legal/", "Aviso legal · Cuadernos del Recuerdo", "Aviso legal y uso de las fichas de Cuadernos del Recuerdo.",
             """<div class="wrap prose" style="padding:1.5rem 1.25rem 3rem"><h1>Aviso legal</h1>
<p>Cuadernos del Recuerdo es una web informativa que ofrece fichas gratuitas para colorear y enlaza a nuestros libros publicados en Amazon.</p>
<h2>Enlaces de afiliado</h2><p>Participamos en el Programa de Afiliados de Amazon EU, un programa de publicidad para afiliados diseñado para ofrecer a sitios web un modo de obtener comisiones por publicidad, publicitando e incluyendo enlaces a Amazon.es. Como Afiliado de Amazon, obtenemos ingresos por las compras adscritas que cumplen los requisitos aplicables.</p>
<h2>Uso de las fichas</h2><p>Las fichas son de uso libre para uso personal, familiar, educativo y en residencias o centros de día, incluida su fotocopia. No está permitido venderlas ni publicarlas en otras webs.</p></div>""")
    p = page("/privacidad/", "Política de privacidad · Cuadernos del Recuerdo", "Política de privacidad de Cuadernos del Recuerdo.",
             """<div class="wrap prose" style="padding:1.5rem 1.25rem 3rem"><h1>Privacidad</h1>
<p>Esta web no tiene formularios ni registro y no usa cookies propias de seguimiento. Las fuentes tipográficas se cargan desde Google Fonts. Al pulsar un enlace a Amazon, Amazon puede usar cookies según su propia política de privacidad.</p></div>""")
    return a, p

def escribir(ruta, contenido):
    p = os.path.join(DIST, ruta.strip("/"), "index.html") if ruta != "/404" else os.path.join(DIST, "404.html")
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(contenido)

def main():
    if os.path.exists(DIST): shutil.rmtree(DIST)
    shutil.copytree(os.path.join(ROOT, "site", "static"), DIST)
    escribir("/", inicio()); escribir("/taller-de-memoria-con-fichas/", taller()); escribir("/libros/", libros())
    a, p = legal(); escribir("/aviso-legal/", a); escribir("/privacidad/", p)
    escribir("/404", page("/404", "Página no encontrada · Cuadernos del Recuerdo", "Página no encontrada.",
                          '<div class="wrap prose" style="padding:3rem 1.25rem"><h1>No encontramos esta página</h1><p><a class="btn" href="/">Ir a las fichas gratis</a></p></div>'))
    urls = ["/", "/taller-de-memoria-con-fichas/", "/libros/"]
    open(os.path.join(DIST, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' +
        "".join(f"<url><loc>{DOMAIN}{u}</loc><lastmod>{HOY}</lastmod></url>" for u in urls) + "</urlset>")
    open(os.path.join(DIST, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n")
    open(os.path.join(DIST, "_headers"), "w").write("/fichas/*\n  Cache-Control: public, max-age=604800\n/*\n  X-Content-Type-Options: nosniff\n")
    print("dist ok")

if __name__ == "__main__":
    main()


# Herramienta interactiva para una sola página ya generada.
if __name__ == "__main__":
    from pathlib import Path as _ToolPath
    import re as _tool_re
    _target = _ToolPath(DIST) / 'taller-de-memoria-con-fichas' / "index.html"
    if _target.is_file():
        _html = _target.read_text(encoding="utf-8")
        _position = _tool_re.search(r"<h2[^>]*>\s*Qué se necesita", _html)
        _widget = r'''<section id="util-cuadernosdelrecuerdo" aria-label="Organiza tu sesión de colorear"><style>
#util-cuadernosdelrecuerdo{display:block;text-align:left;background:#fff;color:#203238;margin:28px auto;padding:clamp(16px,3vw,30px);border:1px solid #d5dddd;border-top:5px solid #844625;border-radius:16px;box-shadow:0 6px 24px #17272709}
#util-cuadernosdelrecuerdo *{box-sizing:border-box}#util-cuadernosdelrecuerdo h2{color:#844625;font-size:clamp(1.3rem,3vw,1.7rem);margin:0 0 12px;line-height:1.2}
#util-cuadernosdelrecuerdo p{color:#314349;line-height:1.55;margin:10px 0}
#util-cuadernosdelrecuerdo .inputs{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,205px),1fr));gap:14px;margin:18px 0}
#util-cuadernosdelrecuerdo label{display:flex;flex-direction:column;justify-content:space-between;font-size:15px;line-height:1.4;font-weight:600;gap:6px;color:#243640}
#util-cuadernosdelrecuerdo input{display:block;width:100%;min-width:0;padding:10px;border:1px solid #85999f;border-radius:8px;background:white;color:#14282e;font:inherit;font-size:17px}
#util-cuadernosdelrecuerdo output{display:block;background:#844625;color:white;padding:16px;border-radius:12px;white-space:pre-line;line-height:1.6;font-size:16px}
#util-cuadernosdelrecuerdo output::first-line{font-weight:bold;font-size:1.18em}
#util-cuadernosdelrecuerdo button{cursor:pointer;background:white;color:#844625;border:1px solid currentColor;padding:9px 14px;border-radius:9px;font:inherit;font-weight:bold}
#util-cuadernosdelrecuerdo small{color:#41535a;display:block;margin:14px 0;line-height:1.5}
</style><h2>Organiza tu sesión de colorear</h2><p>Calcula el material para el grupo y reparte el tiempo disponible. Incluye las copias de reserva que quieras.</p><div class="inputs"><label>Participantes<input type="number" required min="1" max="500" step="1" value="8"></label><label>Fichas por persona<input type="number" required min="1" max="20" step="1" value="2"></label><label>Copias de reserva<input type="number" required min="0" max="100" step="1" value="2"></label><label>Duración (minutos)<input type="number" required min="15" max="240" step="1" value="45"></label></div>
<output aria-live="polite"></output><small>Propuesta flexible. Imprime una ficha por cara y adapta el ritmo al grupo. Puedes dejar la segunda ficha para otro encuentro. Los valores iniciales son un ejemplo.</small><button type="button">Restablecer ejemplo</button>
<script>(()=>{const box=document.currentScript.parentElement,inputs=[...box.querySelectorAll('input')],out=box.querySelector('output')
const fmt=(v,n=2)=>v.toLocaleString('es-ES',{minimumFractionDigits:n,maximumFractionDigits:n})
function update(){const bad=inputs.find(x=>!x.validity.valid)
out.textContent=bad?'Revisa '+bad.parentElement.textContent+' (de '+bad.min+' a '+bad.max+(bad.step==='1'?', número entero':'')+').':(function([p,f,r,t]){
 const a=Math.round(t*.15),b=Math.round(t*.55)
 return [(p*f+r)+' hojas A4 para '+p+' participantes','Acogida: '+a+' min · Colorear: '+b+' min · Conversar y cerrar: '+(t-a-b)+' min.','Pregunta para abrir la conversación: ¿qué color te recuerda a un lugar especial?']
})(inputs.map(x=>x.valueAsNumber),fmt).join('\n')}
box.addEventListener('input',update);box.querySelector('button').onclick=()=>{inputs.forEach(x=>x.value=x.defaultValue);update()};update()})()</script></section>'''
        if _position and 'id="util-cuadernosdelrecuerdo"' not in _html:
            _target.write_text(_html[:_position.start()] + _widget + _html[_position.start():], encoding="utf-8")

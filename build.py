#!/usr/bin/env python3
"""Genera el sitio estatico en site/ a partir de proyectos.py.

Uso: python3 build.py
"""
from html import escape
from pathlib import Path
from urllib.parse import quote

from PIL import Image

from proyectos import PERFIL, PROCESO, PROYECTOS, SERVICIOS

ROOT = Path(__file__).resolve().parent
SITE = ROOT / "site"
IMG = SITE / "img"
SITE_URL = "https://agustindenicola.netlify.app"
FONTS = (
    '<link rel="preconnect" href="https://fonts.googleapis.com" />'
    '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />'
    '<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&display=swap" rel="stylesheet" />'
)


def size(name):
    with Image.open(IMG / name) as im:
        return im.size


def is_tall(name):
    w, h = size(name)
    return h > w * 1.2


def head(title, description, image, path, depth=0):
    prefix = "../" * depth
    og_image = f"{SITE_URL}/img/{image}" if image else f"{SITE_URL}/img/agencia-panel.webp"
    return f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>{escape(title)}</title>
<meta name="description" content="{escape(description)}" />
<meta property="og:type" content="website" />
<meta property="og:title" content="{escape(title)}" />
<meta property="og:description" content="{escape(description)}" />
<meta property="og:image" content="{og_image}" />
<meta property="og:url" content="{SITE_URL}/{path}" />
<meta name="twitter:card" content="summary_large_image" />
<link rel="icon" href="{prefix}favicon.svg" type="image/svg+xml" />
{FONTS}
<link rel="stylesheet" href="{prefix}styles.css" />
</head>
<body>"""


def nav(depth=0):
    prefix = "../" * depth
    return f"""
<header class="nav">
  <a class="brand" href="{prefix}index.html"><span class="brand-mark">AD</span>{escape(PERFIL['nombre'])}</a>
  <nav class="nav-links">
    <a href="{prefix}index.html#proyectos">Proyectos</a>
    <a href="{prefix}index.html#como-trabajo">Cómo trabajo</a>
    <a class="button button-small" href="{prefix}index.html#contacto">Contacto</a>
  </nav>
</header>"""


def contact_links():
    links = []
    if PERFIL.get("whatsapp"):
        text = quote("Hola Agustín, vi tu portafolio y quería consultarte por un proyecto.")
        links.append(f'<a class="button" href="https://wa.me/{PERFIL["whatsapp"]}?text={text}" target="_blank" rel="noopener">Escribime por WhatsApp</a>')
    if PERFIL.get("email"):
        css = "button button-ghost" if links else "button"
        links.append(f'<a class="{css}" href="mailto:{PERFIL["email"]}?subject={quote("Consulta por un proyecto")}">{escape(PERFIL["email"])}</a>')
    if PERFIL.get("linkedin"):
        links.append(f'<a class="button button-ghost" href="{PERFIL["linkedin"]}" target="_blank" rel="noopener">LinkedIn</a>')
    if PERFIL.get("github"):
        links.append(f'<a class="button button-ghost" href="{PERFIL["github"]}" target="_blank" rel="noopener">GitHub</a>')
    return "\n".join(links)


def footer():
    return f"""
<footer class="footer">
  <span>© 2026 {escape(PERFIL['nombre'])}</span>
  <span>Las capturas usan datos de ejemplo; los nombres de clientes se omiten por confidencialidad.</span>
</footer>
</body>
</html>"""


def cover(p, prefix=""):
    if p.get("portada"):
        foco = f' style="object-position: {p["foco"]}"' if p.get("foco") else ""
        return f'<img src="{prefix}img/{p["portada"]}" alt="{escape(p["titulo"])}" loading="lazy" width="{size(p["portada"])[0]}" height="{size(p["portada"])[1]}"{foco} />'
    return f'<div class="cover-icon"><span>{escape(p.get("icono", "·"))}</span></div>'


def chips(items):
    return "".join(f"<li>{escape(item)}</li>" for item in items)


def project_card(p, featured=False):
    css = "card card-featured" if featured else "card"
    return f"""
  <a class="{css}" href="proyectos/{p['slug']}.html">
    <div class="card-cover">{cover(p)}</div>
    <div class="card-body">
      <p class="eyebrow">{escape(p['tipo'])}</p>
      <h3>{escape(p['titulo'])}</h3>
      <p>{escape(p['resumen'])}</p>
      <ul class="chips">{chips(p['stack'])}</ul>
      <span class="card-link">Ver proyecto →</span>
    </div>
  </a>"""


def index():
    first, rest = PROYECTOS[0], PROYECTOS[1:]
    servicios = "".join(f'<div class="service"><h3>{escape(t)}</h3><p>{escape(d)}</p></div>' for t, d in SERVICIOS)
    proceso = "".join(
        f'<li><span class="step">{i}</span><div><h3>{escape(t)}</h3><p>{escape(d)}</p></div></li>' for i, (t, d) in enumerate(PROCESO, 1)
    )
    html = head(f"{PERFIL['nombre']} · {PERFIL['rol']}", PERFIL["bajada"], first["portada"], "")
    html += nav()
    html += f"""
<main>
<section class="hero">
  <p class="eyebrow">{escape(PERFIL['rol'])}</p>
  <h1>Del Excel desordenado a una app que usa todo el equipo.</h1>
  <p class="lead">{escape(PERFIL['bajada'])}</p>
  <div class="actions">
    <a class="button" href="#proyectos">Ver proyectos</a>
    <a class="button button-ghost" href="#contacto">Contactame</a>
  </div>
  <ul class="facts">
    <li><strong>{len(PROYECTOS)}</strong><span>proyectos</span></li>
    <li><strong>Web y celular</strong><span>diseñado para los dos</span></li>
    <li><strong>De punta a punta</strong><span>idea, desarrollo, publicación y soporte</span></li>
  </ul>
</section>

<section id="proyectos" class="section">
  <div class="section-head">
    <p class="eyebrow">Proyectos</p>
    <h2>Problemas reales, resueltos con software a medida</h2>
  </div>
  {project_card(first, featured=True)}
  <div class="grid">
    {''.join(project_card(p) for p in rest)}
  </div>
</section>

<section class="section">
  <div class="section-head">
    <p class="eyebrow">Qué hago</p>
    <h2>Herramientas para el día a día de un negocio</h2>
  </div>
  <div class="services">{servicios}</div>
</section>

<section id="como-trabajo" class="section">
  <div class="section-head">
    <p class="eyebrow">Cómo trabajo</p>
    <h2>Primero entiendo el problema, después programo</h2>
  </div>
  <ol class="process">{proceso}</ol>
</section>

<section id="contacto" class="section contact">
  <p class="eyebrow">Contacto</p>
  <h2>¿Tenés un proceso que hoy te come tiempo?</h2>
  <p class="lead">Contame cómo lo hacés hoy y te digo cómo lo resolvería.</p>
  <div class="actions">{contact_links()}</div>
</section>
</main>"""
    html += footer()
    (SITE / "index.html").write_text(html, encoding="utf-8")


def project_page(i, p):
    nxt = PROYECTOS[(i + 1) % len(PROYECTOS)]
    gallery = ""
    for name, caption in p["imagenes"]:
        w, h = size(name)
        css = "shot tall" if is_tall(name) else "shot"
        gallery += f"""
    <figure class="{css}">
      <a href="../img/{name}" target="_blank" rel="noopener"><img src="../img/{name}" alt="{escape(caption)}" loading="lazy" width="{w}" height="{h}" /></a>
      <figcaption>{escape(caption)}</figcaption>
    </figure>"""
    html = head(f"{p['titulo']} · {PERFIL['nombre']}", p["resumen"], p.get("portada"), f"proyectos/{p['slug']}.html", depth=1)
    html += nav(depth=1)
    html += f"""
<main class="project">
  <a class="back" href="../index.html#proyectos">← Todos los proyectos</a>
  <p class="eyebrow">{escape(p['tipo'])}</p>
  <h1>{escape(p['titulo'])}</h1>
  <p class="lead">{escape(p['resumen'])}</p>
  <ul class="chips">{chips(p['stack'])}</ul>
  {'' if p.get('portada') else f'<div class="project-icon">{cover(p, "../")}</div>'}
  <div class="project-grid">
    <section>
      <h2>El problema</h2>
      <p>{escape(p['problema'])}</p>
      <h2>Resultado</h2>
      <p>{escape(p['resultado'])}</p>
    </section>
    <section>
      <h2>Lo que hice</h2>
      <ul class="checks">{''.join(f'<li>{escape(item)}</li>' for item in p['solucion'])}</ul>
    </section>
  </div>
  {f'<div class="gallery">{gallery}</div>' if gallery else ''}
  <div class="next">
    <span>Siguiente proyecto</span>
    <a href="{nxt['slug']}.html">{escape(nxt['titulo'])} →</a>
  </div>
</main>"""
    html += footer()
    (SITE / "proyectos" / f"{p['slug']}.html").write_text(html, encoding="utf-8")


def main():
    (SITE / "proyectos").mkdir(parents=True, exist_ok=True)
    for p in PROYECTOS:
        for name in [p.get("portada")] + [n for n, _ in p["imagenes"]]:
            if name and not (IMG / name).exists():
                raise SystemExit(f"Falta la imagen img/{name} ({p['slug']})")
    index()
    for i, p in enumerate(PROYECTOS):
        project_page(i, p)
    print(f"Sitio generado en {SITE}: index + {len(PROYECTOS)} proyectos")


if __name__ == "__main__":
    main()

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
SITE_URL = "https://dglab-ar.netlify.app"
FONTS = (
    '<link rel="preconnect" href="https://fonts.googleapis.com" />'
    '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />'
    '<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,500;9..144,600;9..144,700&family=DM+Sans:opsz,wght@9..40,400;9..40,500;9..40,600;9..40,700&display=swap" rel="stylesheet" />'
)
ICONOS = ["+", "↗", "◇", "⌖"]


def size(name):
    with Image.open(IMG / name) as im:
        return im.size


def is_tall(name):
    w, h = size(name)
    return h > w * 1.2


def head(title, description, path, depth=0):
    prefix = "../" * depth
    return f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>{escape(title)}</title>
<meta name="description" content="{escape(description)}" />
<meta name="theme-color" content="#f5efe6" />
<meta property="og:type" content="website" />
<meta property="og:site_name" content="{PERFIL['marca']}" />
<meta property="og:title" content="{escape(title)}" />
<meta property="og:description" content="{escape(description)}" />
<meta property="og:image" content="{SITE_URL}/img/og-dglab.jpg" />
<meta property="og:url" content="{SITE_URL}/{path}" />
<meta name="twitter:card" content="summary_large_image" />
<link rel="icon" href="{prefix}favicon.png" type="image/png" />
<link rel="apple-touch-icon" href="{prefix}img/dglab-icono.png" />
{FONTS}
<link rel="stylesheet" href="{prefix}styles.css" />
</head>
<body>"""


def nav(depth=0):
    prefix = "../" * depth
    return f"""
<header class="nav">
  <div class="nav-inner">
    <a class="brand" href="{prefix}index.html"><img src="{prefix}img/dglab-logo-tinta.png" alt="{PERFIL['marca']}" width="152" height="40" /></a>
    <nav class="nav-links">
      <a href="{prefix}index.html#proyectos">Proyectos</a>
      <a href="{prefix}index.html#servicios">Servicios</a>
      <a href="{prefix}index.html#como-trabajamos">Cómo trabajamos</a>
      <a class="button button-small" href="{prefix}index.html#contacto">Contacto</a>
    </nav>
  </div>
</header>"""


def titulo_portada():
    # Subrayado a mano en el remate del titulo.
    titulo = escape(PERFIL["titulo"])
    remate = "trabajar mejor"
    if remate not in titulo:
        return titulo
    trazo = (
        '<svg viewBox="0 0 300 18" preserveAspectRatio="none" aria-hidden="true">'
        '<path d="M3 12 C 60 4, 140 3, 297 9" fill="none" stroke="currentColor" stroke-width="5" stroke-linecap="round"/></svg>'
    )
    return titulo.replace(remate, f'<span class="subrayado">{remate}{trazo}</span>')


def whatsapp_url():
    text = quote("Hola, vi la web de DGLab y quería consultar por un proyecto.")
    return f"https://wa.me/{PERFIL['whatsapp']}?text={text}"


def contact_links(dark=False):
    ghost = "button button-ghost-light" if dark else "button button-ghost"
    links = []
    if PERFIL.get("whatsapp"):
        links.append(f'<a class="button" href="{whatsapp_url()}" target="_blank" rel="noopener">Escribinos por WhatsApp</a>')
    if PERFIL.get("email"):
        links.append(f'<a class="{ghost}" href="mailto:{PERFIL["email"]}?subject={quote("Consulta por un proyecto")}">{escape(PERFIL["email"])}</a>')
    if PERFIL.get("linkedin"):
        links.append(f'<a class="{ghost}" href="{PERFIL["linkedin"]}" target="_blank" rel="noopener">LinkedIn</a>')
    if PERFIL.get("github"):
        links.append(f'<a class="{ghost}" href="{PERFIL["github"]}" target="_blank" rel="noopener">GitHub</a>')
    return "\n".join(links)


def footer(depth=0):
    prefix = "../" * depth
    return f"""
<footer class="footer">
  <div class="footer-inner">
    <img src="{prefix}img/dglab-logo-crema.png" alt="{PERFIL['marca']}" width="137" height="36" />
    <p>{escape(PERFIL['fundador'])}</p>
    <p class="footer-note">Las capturas usan datos de ejemplo y los nombres de clientes se omiten por confidencialidad. © 2026 {PERFIL['marca']}.</p>
  </div>
</footer>
</body>
</html>"""


def cover(p, prefix=""):
    if p.get("portada"):
        foco = f' style="object-position: {p["foco"]}"' if p.get("foco") else ""
        w, h = size(p["portada"])
        return f'<img src="{prefix}img/{p["portada"]}" alt="{escape(p["titulo"])}" loading="lazy" width="{w}" height="{h}"{foco} />'
    return f'<div class="cover-icon"><span>{escape(p.get("icono", "·"))}</span></div>'


def chips(items):
    return "".join(f"<li>{escape(item)}</li>" for item in items)


def project_card(p, featured=False):
    css = "card card-featured" if featured else "card"
    return f"""
    <a class="{css}" href="proyectos/{p['slug']}.html">
      <div class="card-cover">{cover(p)}</div>
      <div class="card-body">
        <p class="tag">{escape(p['tipo'])}</p>
        <h3>{escape(p['titulo'])}</h3>
        <p>{escape(p['resumen'])}</p>
        <ul class="chips">{chips(p['stack'])}</ul>
        <span class="card-link">Ver proyecto →</span>
      </div>
    </a>"""


def index():
    first, rest = PROYECTOS[0], PROYECTOS[1:]
    servicios = "".join(
        f'<div class="service"><span class="service-icon">{ICONOS[i % len(ICONOS)]}</span><h3>{escape(t)}</h3><p>{escape(d)}</p></div>'
        for i, (t, d) in enumerate(SERVICIOS)
    )
    proceso = "".join(
        f'<li><span class="step">{i}</span><h3>{escape(t)}</h3><p>{escape(d)}</p></li>' for i, (t, d) in enumerate(PROCESO, 1)
    )
    html = head(f"{PERFIL['marca']} · {PERFIL['rol']}", PERFIL["bajada"], "")
    html += nav()
    html += f"""
<section class="hero">
  <div class="hero-inner">
    <p class="eyebrow">{escape(PERFIL['rol'])}</p>
    <h1>{titulo_portada()}</h1>
    <p class="lead">{escape(PERFIL['bajada'])}</p>
    <div class="actions">
      <a class="button" href="#proyectos">Ver proyectos</a>
      <a class="button button-ghost" href="{whatsapp_url()}" target="_blank" rel="noopener">Hablemos</a>
    </div>
    <ul class="facts">
      <li><strong>{len(PROYECTOS)}</strong><span>proyectos realizados</span></li>
      <li><strong>Web · celular · tablet</strong><span>diseñado para cada pantalla</span></li>
      <li><strong>De la idea al soporte</strong><span>análisis, desarrollo y publicación</span></li>
    </ul>
  </div>
  <div class="hero-shot"><img src="img/agencia-reportes.webp" alt="Reportes del sistema de gestión para agencia de autos" width="1440" height="900" /></div>
</section>

<main>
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

<section id="servicios" class="section">
  <div class="section-head">
    <p class="eyebrow">Servicios</p>
    <h2>¿Cómo podemos ayudarte?</h2>
  </div>
  <div class="services">{servicios}</div>
  <div class="callout">
    <h3>No necesitás tener la solución definida</h3>
    <p>Si tenés una tarea repetitiva, información desordenada, un proceso que podría funcionar mejor o una idea que querés desarrollar, te ayudamos a analizar alternativas y definir el próximo paso.</p>
  </div>
</section>

<section id="como-trabajamos" class="section">
  <div class="section-head">
    <p class="eyebrow">Cómo trabajamos</p>
    <h2>Primero entendemos el problema, después programamos</h2>
  </div>
  <ol class="process">{proceso}</ol>
</section>
</main>

<section id="contacto" class="contact">
  <div class="contact-inner">
    <p class="eyebrow">Contacto</p>
    <h2>Conversemos sobre tu proyecto</h2>
    <p class="lead">Coordiná una primera reunión de asesoramiento, sin compromiso.</p>
    <div class="actions">{contact_links(dark=True)}</div>
  </div>
</section>"""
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
    html = head(f"{p['titulo']} · {PERFIL['marca']}", p["resumen"], f"proyectos/{p['slug']}.html", depth=1)
    html += nav(depth=1)
    html += f"""
<section class="project-hero">
  <div class="hero-inner">
    <a class="back" href="../index.html#proyectos">← Todos los proyectos</a>
    <p class="eyebrow">{escape(p['tipo'])}</p>
    <h1>{escape(p['titulo'])}</h1>
    <p class="lead">{escape(p['resumen'])}</p>
    <ul class="chips">{chips(p['stack'])}</ul>
  </div>
</section>
<main class="project">
  {'' if p.get('portada') else f'<div class="project-icon">{cover(p, "../")}</div>'}
  <div class="project-grid">
    <section>
      <h2>El problema</h2>
      <p>{escape(p['problema'])}</p>
      <h2>Resultado</h2>
      <p>{escape(p['resultado'])}</p>
    </section>
    <section class="panel">
      <h2>Lo que hicimos</h2>
      <ul class="checks">{''.join(f'<li>{escape(item)}</li>' for item in p['solucion'])}</ul>
    </section>
  </div>
  {f'<div class="gallery">{gallery}</div>' if gallery else ''}
  <div class="next">
    <div>
      <span>¿Algo parecido para tu negocio?</span>
      <a class="button" href="{whatsapp_url()}" target="_blank" rel="noopener">Escribinos por WhatsApp</a>
    </div>
    <div class="next-project">
      <span>Siguiente proyecto</span>
      <a href="{nxt['slug']}.html">{escape(nxt['titulo'])} →</a>
    </div>
  </div>
</main>"""
    html += footer(depth=1)
    (SITE / "proyectos" / f"{p['slug']}.html").write_text(html, encoding="utf-8")


def main():
    (SITE / "proyectos").mkdir(parents=True, exist_ok=True)
    for old in (SITE / "proyectos").glob("*.html"):
        old.unlink()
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

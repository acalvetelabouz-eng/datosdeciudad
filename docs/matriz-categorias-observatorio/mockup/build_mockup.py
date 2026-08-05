import base64
from pathlib import Path

import yaml

MIME_TYPES = {
    ".png": "image/png",
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".svg": "image/svg+xml",
}


def encode_image_as_data_uri(path):
    path = Path(path)
    mime = MIME_TYPES[path.suffix.lower()]
    data = path.read_bytes()
    b64 = base64.b64encode(data).decode("ascii")
    return f"data:{mime};base64,{b64}"


def load_yaml(path):
    with open(path, encoding="utf-8") as f:
        return yaml.safe_load(f)


def find_categoria(categorias, name):
    for c in categorias:
        if c["categoria"] == name:
            return c
    raise ValueError(f"No existe la categoría: {name}")


def filter_informes(informes, categoria):
    return [i for i in informes if i["categoria"] == categoria]


CATEGORY_ORDER = [
    "Demografía y Población",
    "Economía y Empleo",
    "Presupuesto y Hacienda Pública",
    "Cultura Ciudadana",
    "Educación",
    "Infancia y Adolescencia",
    "Juventud",
    "Medio Ambiente y Sostenibilidad",
    "Movilidad y Transporte",
    "Mujer y Género",
    "Planeación y Ordenamiento Territorial",
    "Salud",
    "Seguridad y Convivencia Ciudadana",
    "Servicios Públicos",
    "Entes Descentralizados",
    "Vivienda y Hábitat",
    "Otros",
]


def render_sidebar(active_category):
    items = []
    for name in CATEGORY_ORDER:
        css_class = ' class="active"' if name == active_category else ""
        items.append(f'<li{css_class}><a href="#">{name}</a></li>')
    return "\n".join(items)


CATEGORY_SLUGS = {
    "Demografía y Población": "demografia-poblacion",
    "Economía y Empleo": "economia-empleo",
    "Presupuesto y Hacienda Pública": "presupuesto-hacienda",
    "Cultura Ciudadana": "cultura-ciudadana",
    "Educación": "educacion",
    "Infancia y Adolescencia": "infancia-adolescencia",
    "Juventud": "juventud",
    "Medio Ambiente y Sostenibilidad": "medio-ambiente",
    "Movilidad y Transporte": "movilidad-transporte",
    "Mujer y Género": "mujer-genero",
    "Planeación y Ordenamiento Territorial": "planeacion-ordenamiento",
    "Salud": "salud",
    "Seguridad y Convivencia Ciudadana": "seguridad-convivencia",
    "Servicios Públicos": "servicios-publicos",
    "Entes Descentralizados": "entes-descentralizados",
    "Vivienda y Hábitat": "vivienda",
    "Otros": "otros",
}

CATEGORY_COLORS = {
    "Demografía y Población": "#305B75",
    "Economía y Empleo": "#FF8442",
    "Presupuesto y Hacienda Pública": "#CEBA90",
    "Cultura Ciudadana": "#8C7CB8",
    "Educación": "#8B8B84",
    "Infancia y Adolescencia": "#F2A65A",
    "Juventud": "#66A8B3",
    "Medio Ambiente y Sostenibilidad": "#4F9B7A",
    "Movilidad y Transporte": "#006679",
    "Mujer y Género": "#B8869E",
    "Planeación y Ordenamiento Territorial": "#595859",
    "Salud": "#00B57C",
    "Seguridad y Convivencia Ciudadana": "#493289",
    "Servicios Públicos": "#6E8FA3",
    "Entes Descentralizados": "#872AB4",
    "Vivienda y Hábitat": "#C77B4A",
    "Otros": "#A8A8A0",
}


def render_sidebar_linked(active_category, category_slugs):
    items = []
    for name in CATEGORY_ORDER:
        css_class = ' class="active"' if name == active_category else ""
        slug = category_slugs[name]
        items.append(f'<li{css_class}><a href="{slug}.html">{name}</a></li>')
    return "\n".join(items)


def load_all_categorias(data_dir):
    reused = load_yaml(data_dir / "reused_categorias.yml")
    research_dir = data_dir / "research"
    researched = [load_yaml(p) for p in sorted(research_dir.glob("*.yml"))]
    return reused + researched


def render_paragraphs(text):
    paragraphs = [p.strip() for p in text.split("\n") if p.strip()]
    return "\n".join(f"<p>{p}</p>" for p in paragraphs)


def render_paragraphs_with_toggle(text, visible_count=2):
    paragraphs = [p.strip() for p in text.split("\n") if p.strip()]
    visible = paragraphs[:visible_count]
    hidden = paragraphs[visible_count:]
    visible_html = "\n".join(f"<p>{p}</p>" for p in visible)
    if not hidden:
        return visible_html
    hidden_html = "\n".join(f"<p>{p}</p>" for p in hidden)
    return (
        f"{visible_html}\n"
        f'<div class="ver-mas-content" id="que-se-sabe-more">\n{hidden_html}\n</div>\n'
        '<button type="button" class="ver-mas-btn" data-target="que-se-sabe-more" '
        'onclick="toggleVerMas(this)">Ver m&aacute;s &#9662;</button>'
    )


def render_accordion(section_id, title, content_html):
    return (
        '<div class="accordion">\n'
        f'  <button type="button" class="accordion-header" aria-expanded="false" '
        f'data-target="{section_id}" onclick="toggleAccordion(this)">\n'
        f'    <span class="accordion-icon">&#9662;</span> {title}\n'
        "  </button>\n"
        f'  <div class="accordion-body" id="{section_id}" hidden>\n'
        f"{content_html}\n"
        "  </div>\n"
        "</div>"
    )


def render_fuentes(fuentes):
    cards = []
    for f in fuentes:
        cards.append(
            '<div class="fuente-card">\n'
            f'  <h4>{f["nombre"]}</h4>\n'
            f'  <p class="fuente-org">{f["organizacion"]}</p>\n'
            f'  <p>{f["que_ofrece"]}</p>\n'
            f'  <p class="fuente-meta"><a href="{f["url"]}" target="_blank" rel="noopener">Visitar fuente</a> &middot; {f["periodicidad"]}</p>\n'
            "</div>"
        )
    return "\n".join(cards)


def render_informe_cards(informes, color):
    cards = []
    for i in informes:
        cards.append(
            '<article class="post-card">\n'
            f'  <div class="post-thumb" style="background-color:{color};">{i["categoria"]}</div>\n'
            '  <div class="post-body">\n'
            f'    <h3>{i["titulo"]}</h3>\n'
            f'    <p>{i["descripcion"]}</p>\n'
            f'    <a class="read-more" href="{i["enlace"]}" target="_blank" rel="noopener">Leer m&aacute;s &raquo;</a>\n'
            "  </div>\n"
            "</article>"
        )
    return "\n".join(cards)


PAGE_CSS = """
* { box-sizing: border-box; }
body {
  margin: 0;
  font-family: "Roboto", Arial, sans-serif;
  color: #252525;
  background: #F5F5F5;
}
.gov-bar {
  background: #003B70;
  color: #fff;
  font-size: 0.75rem;
  padding: 4px 24px;
}
.site-header {
  background: #fff;
  padding: 16px 24px;
  border-bottom: 1px solid #e0e0e0;
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 16px;
}
.site-header img { height: 48px; }
.site-nav {
  display: flex;
  gap: 20px;
  flex-wrap: wrap;
}
.site-nav a {
  color: #284469;
  text-decoration: none;
  font-size: 0.9rem;
  font-weight: 700;
}
.site-nav a:hover { color: #009A9B; }
.category-banner {
  background: #009A9B;
  color: #fff;
  text-align: center;
  padding: 28px 16px;
}
.category-banner h1 { margin: 0; font-size: 1.75rem; font-weight: 700; }
.page-layout {
  display: flex;
  gap: 32px;
  max-width: 1200px;
  margin: 32px auto;
  padding: 0 24px;
  align-items: flex-start;
}
.sidebar {
  flex: 0 0 260px;
  background: #fff;
  border-radius: 6px;
  padding: 20px;
  box-shadow: 0 1px 4px rgba(0,0,0,0.08);
}
.sidebar h4 {
  color: #284469;
  border-bottom: 2px solid #FFCB39;
  padding-bottom: 8px;
  margin-top: 0;
}
.sidebar ul { list-style: none; margin: 0; padding: 0; }
.sidebar li { border-bottom: 1px solid #eee; }
.sidebar li a {
  display: block;
  padding: 10px 4px;
  color: #2A3D7F;
  text-decoration: none;
  font-size: 0.95rem;
}
.sidebar li.active a { color: #009A9B; font-weight: 700; }
.sidebar li a:hover { color: #009A9B; }
.main-content { flex: 1 1 auto; min-width: 0; }
.narrative-section {
  background: #fff;
  border-radius: 6px;
  padding: 28px;
  margin-bottom: 32px;
  box-shadow: 0 1px 4px rgba(0,0,0,0.08);
}
.pregunta-guia {
  color: #284469;
  font-size: 1.3rem;
  font-weight: 700;
  border-left: 4px solid #FFCB39;
  padding-left: 16px;
  margin-top: 0;
}
.narrative-section h3 { color: #009A9B; margin-top: 28px; }
.fuentes-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(240px, 1fr));
  gap: 16px;
  margin-top: 12px;
}
.fuente-card {
  border: 1px solid #e0e0e0;
  border-radius: 6px;
  padding: 14px;
  background: #FAFAFA;
}
.fuente-card h4 { margin: 0 0 4px 0; color: #2A3D7F; font-size: 0.95rem; }
.fuente-card .fuente-org { color: #666; font-size: 0.8rem; margin: 0 0 6px 0; }
.fuente-card p { font-size: 0.85rem; margin: 4px 0; }
.fuente-card .fuente-meta { font-size: 0.78rem; color: #888; }
.fuente-card a { color: #009A9B; }
.posts-heading { color: #284469; margin-bottom: 8px; }
.posts-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(260px, 1fr));
  gap: 20px;
}
.post-card {
  background: #fff;
  border-radius: 6px;
  overflow: hidden;
  box-shadow: 0 1px 4px rgba(0,0,0,0.08);
}
.post-thumb {
  height: 140px;
  display: flex;
  align-items: center;
  justify-content: center;
  color: #fff;
  font-weight: 700;
  text-align: center;
  padding: 12px;
}
.post-body { padding: 16px; }
.post-body h3 { font-size: 1rem; margin: 0 0 8px 0; color: #252525; }
.post-body p { font-size: 0.85rem; color: #555; margin: 0 0 12px 0; }
.read-more { color: #009A9B; font-weight: 700; text-decoration: none; font-size: 0.85rem; }
.site-footer {
  background: #284469;
  color: #fff;
  padding: 32px 24px;
  text-align: center;
}
.footer-logos {
  display: flex;
  flex-wrap: wrap;
  justify-content: center;
  gap: 20px;
  margin-bottom: 16px;
}
.footer-logos img { height: 40px; background: #fff; padding: 4px; border-radius: 4px; }
"""


INTERACTIVE_CSS = """
.narrative-section p { text-align: justify; }
.fuente-card p { text-align: left; }
.posts-grid { grid-template-columns: repeat(3, 1fr); }
.ver-mas-content { display: none; }
.ver-mas-content.open { display: block; }
.ver-mas-btn {
  background: none;
  border: none;
  color: #009A9B;
  font-weight: 700;
  font-size: 0.9rem;
  cursor: pointer;
  padding: 4px 0;
  margin-bottom: 12px;
}
.ver-mas-btn:hover { text-decoration: underline; }
.accordion { margin-top: 20px; border-top: 1px solid #eee; padding-top: 12px; }
.accordion-header {
  width: 100%;
  text-align: left;
  background: none;
  border: none;
  cursor: pointer;
  font-size: 1.1rem;
  font-weight: 700;
  color: #009A9B;
  padding: 8px 0;
  display: flex;
  align-items: center;
  gap: 8px;
}
.accordion-icon { display: inline-block; transition: transform 0.2s ease; }
.accordion-icon.rotated { transform: rotate(180deg); }
.accordion-body { padding: 12px 0 4px 0; }
.accordion-body[hidden] { display: none; }
"""

INTERACTIVE_JS = """
function toggleVerMas(btn) {
  var target = document.getElementById(btn.dataset.target);
  var isOpen = target.classList.toggle('open');
  btn.innerHTML = isOpen ? 'Ver menos &#9652;' : 'Ver m&aacute;s &#9662;';
}
function toggleAccordion(btn) {
  var target = document.getElementById(btn.dataset.target);
  var isOpen = btn.getAttribute('aria-expanded') === 'true';
  btn.setAttribute('aria-expanded', String(!isOpen));
  if (isOpen) {
    target.setAttribute('hidden', '');
  } else {
    target.removeAttribute('hidden');
  }
  btn.querySelector('.accordion-icon').classList.toggle('rotated');
}
"""


def build_html_interactive(categoria_data, informes, images):
    sidebar_html = render_sidebar(categoria_data["categoria"])
    fuentes_html = render_fuentes(categoria_data.get("fuentes", []))
    informes_html = render_informe_cards(informes, "#FF8442")
    que_se_sabe_html = render_paragraphs_with_toggle(categoria_data["que_se_sabe"], visible_count=2)
    como_se_mide_accordion = render_accordion(
        "como-se-mide", "C&oacute;mo se mide", render_paragraphs(categoria_data["como_se_mide"])
    )
    fuentes_accordion = render_accordion(
        "fuentes-datos",
        "Fuentes de datos",
        f'<div class="fuentes-grid">\n{fuentes_html}\n      </div>',
    )
    informes_accordion = render_accordion(
        "informes-relacionados",
        "Informes relacionados",
        f'<div class="posts-grid">\n{informes_html}\n    </div>',
    )

    footer_logo_keys = [
        "logo_footer",
        "logo_contraloria",
        "logo_personeria",
        "logo_icontec",
        "logo_iqnet",
        "logo_presidencia",
        "logo_archivo_nacion",
        "logo_compra_eficiente",
        "logo_gobierno_digital",
    ]
    footer_logos_html = "\n".join(
        f'<img src="{images[key]}" alt="">' for key in footer_logo_keys if key in images
    )

    body = f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<title>Economía y Empleo — Concejo de Medellín (mockup interactivo)</title>
<style>{PAGE_CSS}
{INTERACTIVE_CSS}</style>
</head>
<body>
<div class="gov-bar">
  <img src="{images.get('logo_gov', '')}" alt="GOV.CO" style="height:16px;vertical-align:middle;"> GOV.CO
</div>
<header class="site-header">
  <img src="{images.get('logo_concejo', '')}" alt="Concejo de Medellín">
  <nav class="site-nav">
    <a href="#">Inicio</a>
    <a href="#">Corporación</a>
    <a href="#">Transparencia</a>
    <a href="#">Atención y servicios a la ciudadanía</a>
    <a href="#">Participa</a>
  </nav>
</header>
<div class="category-banner">
  <h1>{categoria_data["categoria"]}</h1>
</div>
<div class="page-layout">
  <aside class="sidebar">
    <h4>Categorías</h4>
    <ul>
{sidebar_html}
    </ul>
  </aside>
  <main class="main-content">
    <section class="narrative-section">
      <p class="pregunta-guia">{categoria_data["pregunta_guia"]}</p>
      <h3>Qué se sabe</h3>
      {que_se_sabe_html}
      {como_se_mide_accordion}
      {fuentes_accordion}
      {informes_accordion}
    </section>
  </main>
</div>
<footer class="site-footer">
  <div class="footer-logos">
{footer_logos_html}
  </div>
  <p>Observatorio Distrital — Concejo de Medellín (mockup de dise&ntilde;o, no es el sitio oficial)</p>
</footer>
<script>{INTERACTIVE_JS}</script>
</body>
</html>"""
    return body


def build_category_page(categoria_data, informes, images, category_slugs):
    categoria = categoria_data["categoria"]
    color = CATEGORY_COLORS.get(categoria, "#284469")
    sidebar_html = render_sidebar_linked(categoria, category_slugs)

    fuentes = categoria_data.get("fuentes", [])
    if fuentes:
        fuentes_content = f'<div class="fuentes-grid">\n{render_fuentes(fuentes)}\n      </div>'
    else:
        fuentes_content = "<p>No hay fuentes de datos espec&iacute;ficas registradas para esta categor&iacute;a.</p>"
    fuentes_accordion = render_accordion("fuentes-datos", "Fuentes de datos", fuentes_content)

    if informes:
        informes_content = f'<div class="posts-grid">\n{render_informe_cards(informes, color)}\n    </div>'
    else:
        informes_content = "<p>No hay informes hist&oacute;ricos vinculados a esta categor&iacute;a.</p>"
    informes_accordion = render_accordion("informes-relacionados", "Informes relacionados", informes_content)

    que_se_sabe_html = render_paragraphs_with_toggle(categoria_data["que_se_sabe"], visible_count=2)
    como_se_mide_accordion = render_accordion(
        "como-se-mide", "C&oacute;mo se mide", render_paragraphs(categoria_data["como_se_mide"])
    )

    footer_logo_keys = [
        "logo_footer",
        "logo_contraloria",
        "logo_personeria",
        "logo_icontec",
        "logo_iqnet",
        "logo_presidencia",
        "logo_archivo_nacion",
        "logo_compra_eficiente",
        "logo_gobierno_digital",
    ]
    footer_logos_html = "\n".join(
        f'<img src="{images[key]}" alt="">' for key in footer_logo_keys if key in images
    )

    body = f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<title>{categoria} — Concejo de Medellín (mockup interactivo)</title>
<style>{PAGE_CSS}
{INTERACTIVE_CSS}</style>
</head>
<body>
<div class="gov-bar">
  <img src="{images.get('logo_gov', '')}" alt="GOV.CO" style="height:16px;vertical-align:middle;"> GOV.CO
</div>
<header class="site-header">
  <img src="{images.get('logo_concejo', '')}" alt="Concejo de Medellín">
  <nav class="site-nav">
    <a href="#">Inicio</a>
    <a href="#">Corporación</a>
    <a href="#">Transparencia</a>
    <a href="#">Atención y servicios a la ciudadanía</a>
    <a href="#">Participa</a>
  </nav>
</header>
<div class="category-banner">
  <h1>{categoria}</h1>
</div>
<div class="page-layout">
  <aside class="sidebar">
    <h4>Categorías</h4>
    <ul>
{sidebar_html}
    </ul>
  </aside>
  <main class="main-content">
    <section class="narrative-section">
      <p class="pregunta-guia">{categoria_data["pregunta_guia"]}</p>
      <h3>Qué se sabe</h3>
      {que_se_sabe_html}
      {como_se_mide_accordion}
      {fuentes_accordion}
      {informes_accordion}
    </section>
  </main>
</div>
<footer class="site-footer">
  <div class="footer-logos">
{footer_logos_html}
  </div>
  <p>Observatorio Distrital — Concejo de Medellín (mockup de dise&ntilde;o, no es el sitio oficial)</p>
</footer>
<script>{INTERACTIVE_JS}</script>
</body>
</html>"""
    return body


def build_html(categoria_data, informes, images):
    sidebar_html = render_sidebar(categoria_data["categoria"])
    fuentes_html = render_fuentes(categoria_data.get("fuentes", []))
    informes_html = render_informe_cards(informes, "#FF8442")

    footer_logo_keys = [
        "logo_footer",
        "logo_contraloria",
        "logo_personeria",
        "logo_icontec",
        "logo_iqnet",
        "logo_presidencia",
        "logo_archivo_nacion",
        "logo_compra_eficiente",
        "logo_gobierno_digital",
    ]
    footer_logos_html = "\n".join(
        f'<img src="{images[key]}" alt="">' for key in footer_logo_keys if key in images
    )

    body = f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<title>Economía y Empleo — Concejo de Medellín (mockup)</title>
<style>{PAGE_CSS}</style>
</head>
<body>
<div class="gov-bar">
  <img src="{images.get('logo_gov', '')}" alt="GOV.CO" style="height:16px;vertical-align:middle;"> GOV.CO
</div>
<header class="site-header">
  <img src="{images.get('logo_concejo', '')}" alt="Concejo de Medellín">
  <nav class="site-nav">
    <a href="#">Inicio</a>
    <a href="#">Corporación</a>
    <a href="#">Transparencia</a>
    <a href="#">Atención y servicios a la ciudadanía</a>
    <a href="#">Participa</a>
  </nav>
</header>
<div class="category-banner">
  <h1>{categoria_data["categoria"]}</h1>
</div>
<div class="page-layout">
  <aside class="sidebar">
    <h4>Categorías</h4>
    <ul>
{sidebar_html}
    </ul>
  </aside>
  <main class="main-content">
    <section class="narrative-section">
      <p class="pregunta-guia">{categoria_data["pregunta_guia"]}</p>
      <h3>Qué se sabe</h3>
      {render_paragraphs(categoria_data["que_se_sabe"])}
      <h3>Cómo se mide</h3>
      {render_paragraphs(categoria_data["como_se_mide"])}
      <h3>Fuentes de datos</h3>
      <div class="fuentes-grid">
{fuentes_html}
      </div>
    </section>
    <h2 class="posts-heading">Informes relacionados</h2>
    <div class="posts-grid">
{informes_html}
    </div>
  </main>
</div>
<footer class="site-footer">
  <div class="footer-logos">
{footer_logos_html}
  </div>
  <p>Observatorio Distrital — Concejo de Medellín (mockup de dise&ntilde;o, no es el sitio oficial)</p>
</footer>
</body>
</html>"""
    return body


def main():
    base = Path(__file__).parent
    data_dir = base.parent
    categorias = load_yaml(data_dir / "reused_categorias.yml")
    informes_all = load_yaml(data_dir / "informes_relacionados.yml")

    categoria_data = find_categoria(categorias, "Economía y Empleo")
    informes = filter_informes(informes_all, "Economía y Empleo")

    assets_dir = Path(
        r"C:\Users\user\Desktop\Pagina del Observatorio\Empleo y Emprendimiento - Concejo de Medellín_files"
    )
    image_files = {
        "logo_concejo": "CONCEJO-horizontal.png",
        "logo_gov": "image-2.png",
        "logo_footer": "logo-blanco.png",
        "logo_contraloria": "logo-contraloria.png",
        "logo_personeria": "logo-personeria.png",
        "logo_icontec": "logo-icontec-1new.png",
        "logo_iqnet": "logo-iqnet-1-1.png",
        "logo_presidencia": "logo-presidencia-republica.png",
        "logo_archivo_nacion": "logo-archivo-nacion-1.png",
        "logo_compra_eficiente": "logo-compra-eficiente.png",
        "logo_gobierno_digital": "logo-gobierno-digital.png",
    }
    images = {
        key: encode_image_as_data_uri(assets_dir / filename)
        for key, filename in image_files.items()
    }

    html = build_html(categoria_data, informes, images)
    out_path = base / "mockup-economia-empleo.html"
    out_path.write_text(html, encoding="utf-8")
    print(f"Escrito: {out_path} ({len(html)} caracteres, {len(informes)} informes, {len(categoria_data.get('fuentes', []))} fuentes)")

    html_interactive = build_html_interactive(categoria_data, informes, images)
    out_path_interactive = base / "mockup-economia-empleo-interactivo.html"
    out_path_interactive.write_text(html_interactive, encoding="utf-8")
    print(f"Escrito: {out_path_interactive} ({len(html_interactive)} caracteres)")

    all_categorias = load_all_categorias(data_dir)
    pages_dir = base / "paginas"
    pages_dir.mkdir(exist_ok=True)
    for name in CATEGORY_ORDER:
        cat_data = find_categoria(all_categorias, name)
        cat_informes = filter_informes(informes_all, name)
        html_page = build_category_page(cat_data, cat_informes, images, CATEGORY_SLUGS)
        out_page = pages_dir / f"{CATEGORY_SLUGS[name]}.html"
        out_page.write_text(html_page, encoding="utf-8")
    print(f"Escritas {len(CATEGORY_ORDER)} páginas de categoría en {pages_dir}")


if __name__ == "__main__":
    main()

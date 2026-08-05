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

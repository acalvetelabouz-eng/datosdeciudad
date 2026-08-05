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

# Mockup de página de categoría (Concejo) — Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Produce a single, self-contained HTML file that visually replicates the Concejo
de Medellín's live category-page design, populated with the vetted "Economía y Empleo"
content from the category-matrix deliverable, as a mockup to hand to the Concejo's team.

**Architecture:** A Python script reads two already-versioned YAML files (category
narrative + fuentes, and related informes) and a handful of already-saved logo images,
renders HTML fragments with small pure functions (TDD-tested), and assembles everything
into one hand-authored HTML/CSS page with images embedded as base64 `data:` URIs.

**Tech Stack:** Python 3, PyYAML, stdlib `base64`, pytest.

## Global Constraints

- Output is a single file: `docs/matriz-categorias-observatorio/mockup/mockup-economia-empleo.html` —
  no external CSS/JS/image files it depends on.
- Target category is exactly `"Economía y Empleo"`.
- Category placeholder color is exactly `#FF8442` (from `_data/categorias_archivo.yml`,
  "Empleo y Emprendimiento").
- Sidebar lists exactly these 17 categories, in this order, with "Economía y Empleo"
  marked active: Demografía y Población, Economía y Empleo, Presupuesto y Hacienda
  Pública, Cultura Ciudadana, Educación, Infancia y Adolescencia, Juventud, Medio Ambiente
  y Sostenibilidad, Movilidad y Transporte, Mujer y Género, Planeación y Ordenamiento
  Territorial, Salud, Seguridad y Convivencia Ciudadana, Servicios Públicos, Entes
  Descentralizados, Vivienda y Hábitat, Otros.
- Brand colors/fonts (extracted from the Concejo's real saved CSS, `post-5.css`):
  navy `#284469` / `#2A3D7F`, teal `#009A9B`, gold `#FFCB39`, font family Roboto.
- Source data files (already committed, read-only for this plan):
  `docs/matriz-categorias-observatorio/reused_categorias.yml` (list of 9 category dicts)
  and `docs/matriz-categorias-observatorio/informes_relacionados.yml` (list of 124 informe
  dicts).
- Source images (already saved, read-only for this plan), all under
  `C:\Users\user\Desktop\Pagina del Observatorio\Empleo y Emprendimiento - Concejo de
  Medellín_files\`: `CONCEJO-horizontal.png`, `image-2.png`, `logo-blanco.png`,
  `logo-contraloria.png`, `logo-personeria.png`, `logo-icontec-1new.png`,
  `logo-iqnet-1-1.png`, `logo-presidencia-republica.png`, `logo-archivo-nacion-1.png`,
  `logo-compra-eficiente.png`, `logo-gobierno-digital.png`.
- No feature is "functional" — the search box, top nav links, and "Leer más" analytics
  are purely visual/static except the informe links, which point at the real Google Drive
  `enlace` from the data.

---

## File Structure

```
docs/matriz-categorias-observatorio/mockup/
  build_mockup.py            # all rendering + assembly logic, Tasks 1-3
  test_build_mockup.py       # pytest tests, Tasks 1-2
  mockup-economia-empleo.html  # generated output, Task 3
```

---

### Task 1: Asset and data loading functions (TDD)

**Files:**
- Create: `docs/matriz-categorias-observatorio/mockup/build_mockup.py`
- Test: `docs/matriz-categorias-observatorio/mockup/test_build_mockup.py`

**Interfaces:**
- Produces: `encode_image_as_data_uri(path: str | Path) -> str`,
  `load_yaml(path: str | Path) -> list`, `find_categoria(categorias: list, name: str) -> dict`,
  `filter_informes(informes: list, categoria: str) -> list` — all consumed by Task 3's
  `main()`.

- [ ] **Step 1: Write the failing tests**

```python
# docs/matriz-categorias-observatorio/mockup/test_build_mockup.py
import base64
from pathlib import Path

import pytest
import yaml

from build_mockup import (
    encode_image_as_data_uri,
    load_yaml,
    find_categoria,
    filter_informes,
)


def test_encode_image_as_data_uri_png(tmp_path):
    img_path = tmp_path / "tiny.png"
    img_path.write_bytes(b"\x89PNG\r\n\x1a\nFAKE_PNG_BYTES")
    result = encode_image_as_data_uri(img_path)
    assert result.startswith("data:image/png;base64,")
    encoded_part = result.split(",", 1)[1]
    assert base64.b64decode(encoded_part) == b"\x89PNG\r\n\x1a\nFAKE_PNG_BYTES"


def test_encode_image_as_data_uri_jpg(tmp_path):
    img_path = tmp_path / "tiny.jpg"
    img_path.write_bytes(b"FAKE_JPG_BYTES")
    result = encode_image_as_data_uri(img_path)
    assert result.startswith("data:image/jpeg;base64,")


def test_load_yaml_reads_list(tmp_path):
    yml_path = tmp_path / "data.yml"
    yml_path.write_text("- categoria: A\n- categoria: B\n", encoding="utf-8")
    data = load_yaml(yml_path)
    assert data == [{"categoria": "A"}, {"categoria": "B"}]


def test_find_categoria_returns_matching_dict():
    categorias = [
        {"categoria": "Salud", "pregunta_guia": "q1"},
        {"categoria": "Economía y Empleo", "pregunta_guia": "q2"},
    ]
    result = find_categoria(categorias, "Economía y Empleo")
    assert result == {"categoria": "Economía y Empleo", "pregunta_guia": "q2"}


def test_find_categoria_raises_when_missing():
    with pytest.raises(ValueError, match="No existe"):
        find_categoria([{"categoria": "Salud"}], "Economía y Empleo")


def test_filter_informes_keeps_only_matching_category():
    informes = [
        {"categoria": "Salud", "titulo": "T1"},
        {"categoria": "Economía y Empleo", "titulo": "T2"},
        {"categoria": "Economía y Empleo", "titulo": "T3"},
    ]
    result = filter_informes(informes, "Economía y Empleo")
    assert result == [
        {"categoria": "Economía y Empleo", "titulo": "T2"},
        {"categoria": "Economía y Empleo", "titulo": "T3"},
    ]
```

- [ ] **Step 2: Run tests to verify they fail**

Run: `cd "docs/matriz-categorias-observatorio/mockup" && python -m pytest test_build_mockup.py -v`
Expected: FAIL with `ModuleNotFoundError: No module named 'build_mockup'`

- [ ] **Step 3: Write minimal implementation**

```python
# docs/matriz-categorias-observatorio/mockup/build_mockup.py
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
```

- [ ] **Step 4: Run tests to verify they pass**

Run: `cd "docs/matriz-categorias-observatorio/mockup" && python -m pytest test_build_mockup.py -v`
Expected: 6 passed

- [ ] **Step 5: Commit**

```bash
git add docs/matriz-categorias-observatorio/mockup/build_mockup.py docs/matriz-categorias-observatorio/mockup/test_build_mockup.py
git commit -m "Add asset/data loading functions for Concejo mockup (TDD)"
```

---

### Task 2: HTML fragment rendering functions (TDD)

**Files:**
- Modify: `docs/matriz-categorias-observatorio/mockup/build_mockup.py`
- Modify: `docs/matriz-categorias-observatorio/mockup/test_build_mockup.py`

**Interfaces:**
- Consumes: nothing from Task 1 directly (these are independent pure functions), but
  shares the same file.
- Produces: `CATEGORY_ORDER: list[str]` (17 names, in order), `render_sidebar(active_category: str) -> str`,
  `render_fuentes(fuentes: list[dict]) -> str`, `render_informe_cards(informes: list[dict], color: str) -> str` —
  all consumed by Task 3's `build_html()`.

- [ ] **Step 1: Write the failing tests**

```python
# append to docs/matriz-categorias-observatorio/mockup/test_build_mockup.py
from build_mockup import (
    CATEGORY_ORDER,
    render_sidebar,
    render_fuentes,
    render_informe_cards,
)


def test_category_order_has_17_entries_in_expected_order():
    assert len(CATEGORY_ORDER) == 17
    assert CATEGORY_ORDER[0] == "Demografía y Población"
    assert CATEGORY_ORDER[1] == "Economía y Empleo"
    assert CATEGORY_ORDER[-1] == "Otros"


def test_render_sidebar_marks_active_category():
    html = render_sidebar("Economía y Empleo")
    assert html.count("<li") == 17
    assert '<li class="active"><a href="#">Economía y Empleo</a></li>' in html
    assert '<li><a href="#">Salud</a></li>' in html


def test_render_fuentes_produces_one_card_per_fuente():
    fuentes = [
        {
            "nombre": "GEIH",
            "organizacion": "DANE",
            "url": "https://dane.gov.co",
            "que_ofrece": "Tasas de desempleo",
            "periodicidad": "Mensual",
        },
        {
            "nombre": "PIB departamental",
            "organizacion": "DANE",
            "url": "https://dane.gov.co/pib",
            "que_ofrece": "Cuentas departamentales",
            "periodicidad": "Anual",
        },
    ]
    html = render_fuentes(fuentes)
    assert html.count('class="fuente-card"') == 2
    assert "GEIH" in html
    assert 'href="https://dane.gov.co"' in html
    assert "Mensual" in html


def test_render_informe_cards_produces_one_card_per_informe():
    informes = [
        {
            "categoria": "Economía y Empleo",
            "titulo": "Informe A",
            "descripcion": "Descripción A",
            "enlace": "https://drive.google.com/a",
        },
        {
            "categoria": "Economía y Empleo",
            "titulo": "Informe B",
            "descripcion": "Descripción B",
            "enlace": "https://drive.google.com/b",
        },
    ]
    html = render_informe_cards(informes, "#FF8442")
    assert html.count('class="post-card"') == 2
    assert "Informe A" in html
    assert 'href="https://drive.google.com/a"' in html
    assert "background-color:#FF8442" in html
```

- [ ] **Step 2: Run tests to verify they fail**

Run: `cd "docs/matriz-categorias-observatorio/mockup" && python -m pytest test_build_mockup.py -v`
Expected: FAIL with `ImportError: cannot import name 'CATEGORY_ORDER'`

- [ ] **Step 3: Write minimal implementation**

```python
# append to docs/matriz-categorias-observatorio/mockup/build_mockup.py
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
```

- [ ] **Step 4: Run tests to verify they pass**

Run: `cd "docs/matriz-categorias-observatorio/mockup" && python -m pytest test_build_mockup.py -v`
Expected: 10 passed

- [ ] **Step 5: Commit**

```bash
git add docs/matriz-categorias-observatorio/mockup/build_mockup.py docs/matriz-categorias-observatorio/mockup/test_build_mockup.py
git commit -m "Add HTML fragment rendering functions for Concejo mockup (TDD)"
```

---

### Task 3: Full page assembly and real run

**Files:**
- Modify: `docs/matriz-categorias-observatorio/mockup/build_mockup.py`
- Modify: `docs/matriz-categorias-observatorio/mockup/test_build_mockup.py`
- Create (generated, not by hand): `docs/matriz-categorias-observatorio/mockup/mockup-economia-empleo.html`

**Interfaces:**
- Consumes: `encode_image_as_data_uri`, `load_yaml`, `find_categoria`, `filter_informes`
  (Task 1), `CATEGORY_ORDER`, `render_sidebar`, `render_fuentes`, `render_informe_cards`
  (Task 2).
- Produces: `PAGE_CSS: str`, `build_html(categoria_data: dict, informes: list[dict], images: dict[str, str]) -> str`,
  `main()` CLI entry point.

- [ ] **Step 1: Write the failing test**

```python
# append to docs/matriz-categorias-observatorio/mockup/test_build_mockup.py
from build_mockup import build_html


def test_build_html_includes_all_required_pieces():
    categoria_data = {
        "categoria": "Economía y Empleo",
        "pregunta_guia": "¿Pregunta de prueba?",
        "que_se_sabe": "Texto de qué se sabe.",
        "como_se_mide": "Texto de cómo se mide.",
        "fuentes": [
            {
                "nombre": "Fuente X",
                "organizacion": "Org X",
                "url": "https://example.com/x",
                "que_ofrece": "Ofrece X",
                "periodicidad": "Anual",
            }
        ],
    }
    informes = [
        {
            "categoria": "Economía y Empleo",
            "titulo": "Informe de prueba",
            "descripcion": "Descripción de prueba",
            "enlace": "https://drive.google.com/test",
        }
    ]
    images = {"logo_concejo": "data:image/png;base64,AAAA"}

    html = build_html(categoria_data, informes, images)

    assert html.startswith("<!DOCTYPE html>")
    assert "<html" in html and "</html>" in html
    assert "Economía y Empleo" in html
    assert "¿Pregunta de prueba?" in html
    assert "Texto de qué se sabe." in html
    assert "Texto de cómo se mide." in html
    assert "Fuente X" in html
    assert "Informe de prueba" in html
    assert 'href="https://drive.google.com/test"' in html
    assert "data:image/png;base64,AAAA" in html
    assert html.count("<li") == 17
```

- [ ] **Step 2: Run test to verify it fails**

Run: `cd "docs/matriz-categorias-observatorio/mockup" && python -m pytest test_build_mockup.py::test_build_html_includes_all_required_pieces -v`
Expected: FAIL with `ImportError: cannot import name 'build_html'`

- [ ] **Step 3: Write the CSS, page template, and `main()`**

```python
# append to docs/matriz-categorias-observatorio/mockup/build_mockup.py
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
}
.site-header img { height: 48px; }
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
      <p>{categoria_data["que_se_sabe"]}</p>
      <h3>Cómo se mide</h3>
      <p>{categoria_data["como_se_mide"]}</p>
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


if __name__ == "__main__":
    main()
```

- [ ] **Step 4: Run tests to verify they pass**

Run: `cd "docs/matriz-categorias-observatorio/mockup" && python -m pytest test_build_mockup.py -v`
Expected: 11 passed

- [ ] **Step 5: Verify the 11 source image files exist before running for real**

Run:
```bash
python -c "
from pathlib import Path
assets_dir = Path(r'C:\Users\user\Desktop\Pagina del Observatorio\Empleo y Emprendimiento - Concejo de Medellín_files')
files = ['CONCEJO-horizontal.png','image-2.png','logo-blanco.png','logo-contraloria.png','logo-personeria.png','logo-icontec-1new.png','logo-iqnet-1-1.png','logo-presidencia-republica.png','logo-archivo-nacion-1.png','logo-compra-eficiente.png','logo-gobierno-digital.png']
missing = [f for f in files if not (assets_dir / f).exists()]
assert not missing, f'faltan: {missing}'
print('ok, 11 archivos presentes')
"
```
Expected: `ok, 11 archivos presentes`

- [ ] **Step 6: Run the real assembly**

Run: `cd "docs/matriz-categorias-observatorio/mockup" && python build_mockup.py`
Expected: `Escrito: .../mockup-economia-empleo.html (N caracteres, 6 informes, 5 fuentes)`
(N will be a large number, likely 600,000+ characters, due to the embedded base64 images —
that's expected.)

- [ ] **Step 7: Spot-check the generated file**

Run:
```bash
python -c "
html = open('mockup-economia-empleo.html', encoding='utf-8').read()
assert html.startswith('<!DOCTYPE html>')
assert html.count('<li') >= 17
assert 'Economía y Empleo' in html
assert html.count('class=\"post-card\"') == 6
assert html.count('class=\"fuente-card\"') == 5
assert 'data:image/png;base64,' in html
print('ok — spot checks passed')
"
```
Expected: `ok — spot checks passed`

- [ ] **Step 8: Commit**

```bash
git add docs/matriz-categorias-observatorio/mockup/
git commit -m "Assemble Concejo category-page mockup for Economía y Empleo"
```

---

### Task 4: Visual verification in a real browser

**Files:**
- Reference: `docs/matriz-categorias-observatorio/mockup/mockup-economia-empleo.html` (Task 3 output)

**Interfaces:**
- Consumes: the generated HTML file. No other task depends on this one's output.

- [ ] **Step 1: Open the file in a real browser and check it visually**

Use the browser preview tool to navigate directly to the local file path
`docs/matriz-categorias-observatorio/mockup/mockup-economia-empleo.html` (as a `file://`
URL) and take a screenshot. Confirm:
- The GOV.CO bar, Concejo logo, and teal "Economía y Empleo" banner render correctly.
- The sidebar shows all 17 categories with "Economía y Empleo" visually highlighted.
- The narrative section (pregunta guía, qué se sabe, cómo se mide, 5 fuente cards) reads
  correctly with no broken accented characters (á/é/í/ó/ú/ñ must render correctly, not as
  mojibake).
- The 6 informe cards render in a grid with colored placeholder thumbnails, titles,
  descriptions, and working "Leer más »" links.
- The footer shows all 8 partner logos and the Concejo's white logo.
- No layout is broken (overlapping text, images not loading, unstyled raw HTML visible).

- [ ] **Step 2: Fix any visual issues found**

If Step 1 finds a real defect (not a matter of taste — e.g., an accented character
rendering wrong, an image failing to load, a card overflowing its container), fix it
directly in `build_mockup.py`, re-run `python build_mockup.py`, and re-verify in the
browser. Do not proceed to Step 3 until the page renders cleanly.

- [ ] **Step 3: Commit if fixes were made**

```bash
git add docs/matriz-categorias-observatorio/mockup/
git commit -m "Fix visual issues found in browser verification"
```
(Skip this step if Step 1 found no issues — nothing to commit.)

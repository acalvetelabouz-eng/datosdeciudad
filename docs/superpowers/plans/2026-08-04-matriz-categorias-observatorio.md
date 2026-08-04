# Matriz de Categorías para el Observatorio Distrital — Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Produce `matriz-categorias-observatorio.xlsx`, a 2-sheet Excel matrix (17
categories × content/sources, plus related historical reports) that the Concejo de
Medellín's technical team can use directly to build their own "Informes del observatorio"
page, without touching the "Datos de Ciudad" Jekyll site or its data.

**Architecture:** All work happens in the scratchpad (never committed to the site repo, per
spec). Category content is assembled as small YAML files (one per category, uniform
schema) — some ported mechanically from existing site content, some produced by research
subagents. A pure-function Python script (`build_matriz.py`, tested with pytest)
reads all the YAML and writes the final `.xlsx` with `openpyxl`.

**Tech Stack:** Python 3, PyYAML, openpyxl, pytest.

## Global Constraints

- Nothing in this plan is committed to the "Datos de Ciudad" git repository — all files
  live under the scratchpad directory `matriz-categorias/`.
- Final category taxonomy is exactly these 17 names, in this order (see spec):
  Demografía y Población, Economía y Empleo, Presupuesto y Hacienda Pública, Cultura
  Ciudadana, Educación, Infancia y Adolescencia, Juventud, Medio Ambiente y Sostenibilidad,
  Movilidad y Transporte, Mujer y Género, Planeación y Ordenamiento Territorial, Salud,
  Seguridad y Convivencia Ciudadana, Servicios Públicos, Entes Descentralizados, Vivienda y
  Hábitat, Otros.
- Every category YAML file uses this schema:
  ```yaml
  categoria: "<one of the 17 names, exact match>"
  pregunta_guia: "<string>"
  que_se_sabe: "<string, 1-3 paragraphs>"
  como_se_mide: "<string, 1-2 paragraphs>"
  fuentes:
    - nombre: "<string>"
      organizacion: "<string>"
      url: "<https:// URL>"
      que_ofrece: "<string>"
      periodicidad: "<string>"
  ```
- Research categories need real, verifiable Colombian/Medellín official sources — no
  invented URLs or organizations.

---

## File Structure

Scratchpad base directory for this feature:
`C:\Users\user\AppData\Local\Temp\claude\C--Users-user-Desktop-P-gina-Web-Fuentes-de-Ciudad\752e5c0b-87d9-4cc2-b546-5f8a9b834ab2\scratchpad\matriz-categorias\`

```
matriz-categorias/
  build_matriz.py            # pure functions + assembly, Task 1-2
  test_build_matriz.py       # pytest tests, Task 1-2
  reused_categorias.yml      # 9 ported categories, Task 11
  research/
    presupuesto-hacienda.yml       # Task 3
    planeacion-ordenamiento.yml    # Task 4
    cultura-ciudadana.yml          # Task 5
    infancia-adolescencia.yml      # Task 6
    juventud.yml                   # Task 7
    mujer-genero.yml               # Task 8
    entes-descentralizados.yml     # Task 9
    otros.yml                      # Task 10
  informes_relacionados.yml  # Task 12
  matriz-categorias-observatorio.xlsx  # Task 13 output
```

Referenced site files (read-only, not modified):
- `_categorias/*.md` (11 files) — existing category narratives
- `_data/fuentes.yml` — 61 existing sources
- `_data/produccion_academica.yml` — 114 historical reports
- `_data/categorias_archivo.yml` — original archive category names

---

### Task 1: Row-building functions for the matrix (TDD)

**Files:**
- Create: `matriz-categorias/build_matriz.py`
- Test: `matriz-categorias/test_build_matriz.py`

**Interfaces:**
- Produces: `CATEGORY_ORDER: list[str]` (the 17 names, in order), `format_fuentes_cell(fuentes: list[dict]) -> str`, `build_categorias_rows(categorias: list[dict]) -> list[list]`, `build_informes_rows(informes: list[dict]) -> list[list]` — all consumed by Task 2's `write_workbook`.

- [ ] **Step 1: Write the failing tests**

```python
# matriz-categorias/test_build_matriz.py
from build_matriz import (
    CATEGORY_ORDER,
    format_fuentes_cell,
    build_categorias_rows,
    build_informes_rows,
)


def test_format_fuentes_cell_joins_bullets():
    fuentes = [
        {
            "nombre": "DANE",
            "organizacion": "DANE",
            "url": "https://dane.gov.co",
            "que_ofrece": "Censo",
            "periodicidad": "Cada 10 años",
        },
        {
            "nombre": "SISBEN",
            "organizacion": "Alcaldía de Medellín",
            "url": "https://sisben.gov.co",
            "que_ofrece": "Focalización",
            "periodicidad": "Continua",
        },
    ]
    result = format_fuentes_cell(fuentes)
    assert result == (
        "• DANE — DANE — https://dane.gov.co — Censo (Cada 10 años)\n"
        "• SISBEN — Alcaldía de Medellín — https://sisben.gov.co — Focalización (Continua)"
    )


def test_format_fuentes_cell_empty_list():
    assert format_fuentes_cell([]) == ""


def test_build_categorias_rows_orders_by_category_order():
    categorias = [
        {"categoria": name, "pregunta_guia": "q", "que_se_sabe": "s", "como_se_mide": "m", "fuentes": []}
        for name in reversed(CATEGORY_ORDER)
    ]
    rows = build_categorias_rows(categorias)
    assert len(rows) == 17
    assert [row[0] for row in rows] == CATEGORY_ORDER


def test_build_informes_rows_orders_by_category_order():
    informes = [
        {"categoria": "Otros", "titulo": "T2", "descripcion": "D2", "enlace": "https://drive/2"},
        {"categoria": "Educación", "titulo": "T1", "descripcion": "D1", "enlace": "https://drive/1"},
    ]
    rows = build_informes_rows(informes)
    assert rows[0] == ["Educación", "T1", "D1", "https://drive/1"]
    assert rows[1] == ["Otros", "T2", "D2", "https://drive/2"]
```

- [ ] **Step 2: Run tests to verify they fail**

Run: `cd matriz-categorias && python -m pytest test_build_matriz.py -v`
Expected: FAIL with `ModuleNotFoundError: No module named 'build_matriz'`

- [ ] **Step 3: Write minimal implementation**

```python
# matriz-categorias/build_matriz.py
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

CATEGORIAS_HEADERS = ["Categoría", "Pregunta guía", "Qué se sabe", "Cómo se mide", "Fuentes de datos"]
INFORMES_HEADERS = ["Categoría", "Título", "Descripción", "Enlace"]


def format_fuentes_cell(fuentes):
    lines = [
        "• {nombre} — {organizacion} — {url} — {que_ofrece} ({periodicidad})".format(**f)
        for f in fuentes
    ]
    return "\n".join(lines)


def build_categorias_rows(categorias):
    by_name = {c["categoria"]: c for c in categorias}
    rows = []
    for name in CATEGORY_ORDER:
        c = by_name[name]
        rows.append([
            c["categoria"],
            c["pregunta_guia"],
            c["que_se_sabe"],
            c["como_se_mide"],
            format_fuentes_cell(c.get("fuentes", [])),
        ])
    return rows


def build_informes_rows(informes):
    order_index = {name: i for i, name in enumerate(CATEGORY_ORDER)}
    ordered = sorted(informes, key=lambda x: order_index[x["categoria"]])
    return [[i["categoria"], i["titulo"], i["descripcion"], i["enlace"]] for i in ordered]
```

- [ ] **Step 4: Run tests to verify they pass**

Run: `cd matriz-categorias && python -m pytest test_build_matriz.py -v`
Expected: 4 passed

---

### Task 2: Workbook assembly and CLI entry point (TDD)

**Files:**
- Modify: `matriz-categorias/build_matriz.py`
- Modify: `matriz-categorias/test_build_matriz.py`

**Interfaces:**
- Consumes: `CATEGORY_ORDER`, `CATEGORIAS_HEADERS`, `INFORMES_HEADERS`, `build_categorias_rows`, `build_informes_rows` from Task 1.
- Produces: `write_workbook(categorias_rows: list[list], informes_rows: list[list], out_path: Path) -> None`, `main()` CLI entry point that Task 13 runs directly.

- [ ] **Step 1: Write the failing test**

```python
# append to matriz-categorias/test_build_matriz.py
from openpyxl import load_workbook
from build_matriz import write_workbook


def test_write_workbook_creates_expected_sheets(tmp_path):
    categorias_rows = [["Demografía y Población", "q", "s", "m", "f"]]
    informes_rows = [["Educación", "T1", "D1", "https://drive/1"]]
    out_path = tmp_path / "out.xlsx"

    write_workbook(categorias_rows, informes_rows, out_path)

    wb = load_workbook(out_path)
    assert wb.sheetnames == ["Categorías", "Informes relacionados"]

    ws1 = wb["Categorías"]
    assert [c.value for c in ws1[1]] == [
        "Categoría", "Pregunta guía", "Qué se sabe", "Cómo se mide", "Fuentes de datos",
    ]
    assert [c.value for c in ws1[2]] == ["Demografía y Población", "q", "s", "m", "f"]

    ws2 = wb["Informes relacionados"]
    assert [c.value for c in ws2[1]] == ["Categoría", "Título", "Descripción", "Enlace"]
    assert [c.value for c in ws2[2]] == ["Educación", "T1", "D1", "https://drive/1"]
```

- [ ] **Step 2: Run test to verify it fails**

Run: `cd matriz-categorias && python -m pytest test_build_matriz.py::test_write_workbook_creates_expected_sheets -v`
Expected: FAIL with `ImportError: cannot import name 'write_workbook'`

- [ ] **Step 3: Write minimal implementation**

```python
# append to matriz-categorias/build_matriz.py
from pathlib import Path
import yaml
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment


def write_workbook(categorias_rows, informes_rows, out_path):
    wb = Workbook()
    ws1 = wb.active
    ws1.title = "Categorías"
    ws1.append(CATEGORIAS_HEADERS)
    for row in categorias_rows:
        ws1.append(row)

    ws2 = wb.create_sheet("Informes relacionados")
    ws2.append(INFORMES_HEADERS)
    for row in informes_rows:
        ws2.append(row)

    widths = {"Categorías": [28, 40, 60, 50, 70], "Informes relacionados": [28, 50, 60, 50]}
    for ws in (ws1, ws2):
        for cell in ws[1]:
            cell.font = Font(bold=True)
        for row in ws.iter_rows(min_row=2):
            for cell in row:
                cell.alignment = Alignment(wrap_text=True, vertical="top")
        for col_letter, width in zip("ABCDEFG", widths[ws.title]):
            ws.column_dimensions[col_letter].width = width

    wb.save(out_path)


def load_yaml(path):
    with open(path, encoding="utf-8") as f:
        return yaml.safe_load(f)


def main():
    base = Path(__file__).parent
    reused = load_yaml(base / "reused_categorias.yml")
    research_dir = base / "research"
    researched = [load_yaml(p) for p in sorted(research_dir.glob("*.yml"))]
    categorias = reused + researched
    informes = load_yaml(base / "informes_relacionados.yml")

    categorias_rows = build_categorias_rows(categorias)
    informes_rows = build_informes_rows(informes)
    write_workbook(categorias_rows, informes_rows, base / "matriz-categorias-observatorio.xlsx")
    print(f"Categorías: {len(categorias_rows)} filas. Informes: {len(informes_rows)} filas.")


if __name__ == "__main__":
    main()
```

- [ ] **Step 4: Run all tests to verify they pass**

Run: `cd matriz-categorias && python -m pytest test_build_matriz.py -v`
Expected: 5 passed

- [ ] **Step 5: Verify no dependency gaps**

Run: `python -c "import yaml, openpyxl; print('ok')"`
Expected: `ok`. If `ModuleNotFoundError`, run `pip install pyyaml openpyxl` first, then re-run.

---

### Task 3: Research — Presupuesto y Hacienda Pública (expand)

**Files:**
- Create: `matriz-categorias/research/presupuesto-hacienda.yml`

**Interfaces:**
- Produces: a YAML file matching the category schema (Global Constraints), `categoria: "Presupuesto y Hacienda Pública"`, consumed by Task 2's `main()` via `research/*.yml` glob.

- [ ] **Step 1: Read existing content as a starting point**

Read `_categorias/presupuesto-hacienda.md` and the entries in `_data/fuentes.yml` where
`categorias` includes `presupuesto-hacienda` — this is the current Presupuesto Municipal
coverage. It's missing dedicated coverage of **Presupuesto Participativo** (the
Concejo's separate category being folded in here).

- [ ] **Step 2: Research Presupuesto Participativo sources**

Find real, verifiable sources for Medellín's Presupuesto Participativo (expected:
Secretaría de Participación Ciudadana de Medellín, plataforma oficial de Presupuesto
Participativo, informes de ejecución de PP). Confirm each URL is a real, current page
(not a guess).

- [ ] **Step 3: Write `research/presupuesto-hacienda.yml`**

Combine the existing Presupuesto Municipal narrative with new Presupuesto Participativo
content, following the exact schema from Global Constraints:

```yaml
categoria: "Presupuesto y Hacienda Pública"
pregunta_guia: "<escribir, tono ciudadano>"
que_se_sabe: "<narrativa combinando presupuesto municipal + presupuesto participativo>"
como_se_mide: "<narrativa>"
fuentes:
  - nombre: "<fuente existente 1>"
    organizacion: "..."
    url: "..."
    que_ofrece: "..."
    periodicidad: "..."
  # ... resto de fuentes existentes de presupuesto-hacienda.md ...
  - nombre: "<fuente nueva de Presupuesto Participativo>"
    organizacion: "..."
    url: "..."
    que_ofrece: "..."
    periodicidad: "..."
```

- [ ] **Step 4: Validate the YAML**

Run:
```bash
cd matriz-categorias && python -c "
import yaml
d = yaml.safe_load(open('research/presupuesto-hacienda.yml', encoding='utf-8'))
assert d['categoria'] == 'Presupuesto y Hacienda Pública'
for k in ('pregunta_guia', 'que_se_sabe', 'como_se_mide', 'fuentes'):
    assert d.get(k), f'missing {k}'
assert len(d['fuentes']) >= 3
for f in d['fuentes']:
    assert f['url'].startswith('https://') or f['url'].startswith('http://')
print('ok', len(d['fuentes']), 'fuentes')
"
```
Expected: `ok N fuentes` with no assertion errors.

---

### Task 4: Research — Planeación y Ordenamiento Territorial (expand)

**Files:**
- Create: `matriz-categorias/research/planeacion-ordenamiento.yml`

**Interfaces:**
- Produces: YAML matching the category schema, `categoria: "Planeación y Ordenamiento Territorial"`.

- [ ] **Step 1: Read existing content as a starting point**

Read `_categorias/pot-ordenamiento-territorial.md` and its linked entries in
`_data/fuentes.yml` (`categorias` includes `pot-ordenamiento-territorial`) — this covers
the POT itself. Missing: **Renovación Urbana** and **Planes de Desarrollo Municipal**
content (the two Concejo categories being folded in here).

- [ ] **Step 2: Research Renovación Urbana and Planes de Desarrollo Municipal sources**

Find real sources (expected: EDU — Empresa de Desarrollo Urbano de Medellín for
renovación urbana; Departamento Administrativo de Planeación de Medellín and the
Concejo's own acuerdos for Planes de Desarrollo Municipal). Confirm each URL is real.

- [ ] **Step 3: Write `research/planeacion-ordenamiento.yml`**

Same schema as Task 3, combining POT + Renovación Urbana + Planes de Desarrollo content.

- [ ] **Step 4: Validate the YAML**

Run the same validation pattern as Task 3 Step 4, with `categoria` checked against
`'Planeación y Ordenamiento Territorial'` and file path
`research/planeacion-ordenamiento.yml`.
Expected: `ok N fuentes` with no assertion errors, N >= 3.

---

### Task 5: Research — Cultura Ciudadana (new)

**Files:**
- Create: `matriz-categorias/research/cultura-ciudadana.yml`

**Interfaces:**
- Produces: YAML matching the category schema, `categoria: "Cultura Ciudadana"`.

- [ ] **Step 1: Research real sources**

Find real, verifiable sources on civic culture indicators in Medellín (expected starting
points: Medellín Cómo Vamos — encuesta de percepción ciudadana; Secretaría de Cultura
Ciudadana de Medellín; indicadores de convivencia y comportamiento ciudadano). Confirm
each URL is real and current.

- [ ] **Step 2: Write `research/cultura-ciudadana.yml`**

Same schema as Task 3. `pregunta_guia` should read like the other categories'
citizen-facing framing (e.g. "¿Cómo perciben y practican los ciudadanos la convivencia y
las normas de comportamiento en Medellín?").

- [ ] **Step 3: Validate the YAML**

Same validation pattern as Task 3 Step 4, `categoria == 'Cultura Ciudadana'`, path
`research/cultura-ciudadana.yml`, N >= 3.

---

### Task 6: Research — Infancia y Adolescencia (new)

**Files:**
- Create: `matriz-categorias/research/infancia-adolescencia.yml`

**Interfaces:**
- Produces: YAML matching the category schema, `categoria: "Infancia y Adolescencia"`.

- [ ] **Step 1: Research real sources**

Find real sources (expected starting points: ICBF — Instituto Colombiano de Bienestar
Familiar; Secretaría de Inclusión Social, Familia y Derechos Humanos de Medellín;
DANE — estadísticas vitales/mortalidad infantil; Observatorio de Niñez si existe).
Confirm each URL is real and current.

- [ ] **Step 2: Write `research/infancia-adolescencia.yml`**

Same schema as Task 3.

- [ ] **Step 3: Validate the YAML**

Same validation pattern, `categoria == 'Infancia y Adolescencia'`, path
`research/infancia-adolescencia.yml`, N >= 3.

---

### Task 7: Research — Juventud (new)

**Files:**
- Create: `matriz-categorias/research/juventud.yml`

**Interfaces:**
- Produces: YAML matching the category schema, `categoria: "Juventud"`.

- [ ] **Step 1: Research real sources**

Find real sources (expected starting points: Secretaría de la Juventud de Medellín;
Sistema Municipal de Juventud; Política Pública de Juventud de Medellín). Confirm each
URL is real and current.

- [ ] **Step 2: Write `research/juventud.yml`**

Same schema as Task 3.

- [ ] **Step 3: Validate the YAML**

Same validation pattern, `categoria == 'Juventud'`, path `research/juventud.yml`, N >= 3.

---

### Task 8: Research — Mujer y Género (new)

**Files:**
- Create: `matriz-categorias/research/mujer-genero.yml`

**Interfaces:**
- Produces: YAML matching the category schema, `categoria: "Mujer y Género"`.

- [ ] **Step 1: Research real sources**

Find real sources (expected starting points: Secretaría de las Mujeres de Medellín;
Instituto Nacional de Medicina Legal y Ciencias Forenses — violencia de género; Medellín
Cómo Vamos — indicadores de equidad de género). Confirm each URL is real and current.

- [ ] **Step 2: Write `research/mujer-genero.yml`**

Same schema as Task 3.

- [ ] **Step 3: Validate the YAML**

Same validation pattern, `categoria == 'Mujer y Género'`, path `research/mujer-genero.yml`,
N >= 3.

---

### Task 9: Research — Entes Descentralizados (new)

**Files:**
- Create: `matriz-categorias/research/entes-descentralizados.yml`

**Interfaces:**
- Produces: YAML matching the category schema, `categoria: "Entes Descentralizados"`.

- [ ] **Step 1: Research real sources**

Find real sources (expected starting points: EPM, Metro de Medellín, Plaza Mayor,
Metroparques, ISVIMED — informes de gestión y rendición de cuentas de cada ente;
Contraloría General de Medellín — informes de auditoría a entes descentralizados).
Confirm each URL is real and current.

- [ ] **Step 2: Write `research/entes-descentralizados.yml`**

Same schema as Task 3. `que_se_sabe` should explain what a "ente descentralizado" is in
the context of the Distrito de Medellín and name the main ones.

- [ ] **Step 3: Validate the YAML**

Same validation pattern, `categoria == 'Entes Descentralizados'`, path
`research/entes-descentralizados.yml`, N >= 3.

---

### Task 10: Research — Otros (new, lightweight)

**Files:**
- Create: `matriz-categorias/research/otros.yml`

**Interfaces:**
- Produces: YAML matching the category schema, `categoria: "Otros"`.

- [ ] **Step 1: Write `research/otros.yml`**

This is the residual/catch-all category — no dedicated new research needed. Write:

```yaml
categoria: "Otros"
pregunta_guia: "¿Qué otros temas ha documentado el Observatorio que no encajan en las categorías anteriores?"
que_se_sabe: "Esta categoría agrupa informes y estudios del Observatorio que abordan temas puntuales o transversales sin encajar claramente en las demás categorías temáticas — por ejemplo, estudios comparativos entre ciudades, análisis metodológicos, o temas emergentes que aún no justifican una categoría propia. Su contenido varía informe a informe; se recomienda consultar directamente la hoja \"Informes relacionados\" para ver qué cubre en cada caso."
como_se_mide: "No aplica un indicador único — cada informe de esta categoría define su propia metodología según el tema puntual que trata."
fuentes: []
```

- [ ] **Step 2: Validate the YAML**

Run:
```bash
cd matriz-categorias && python -c "
import yaml
d = yaml.safe_load(open('research/otros.yml', encoding='utf-8'))
assert d['categoria'] == 'Otros'
for k in ('pregunta_guia', 'que_se_sabe', 'como_se_mide'):
    assert d.get(k)
assert d['fuentes'] == []
print('ok')
"
```
Expected: `ok`

---

### Task 11: Port the 9 reused categories

**Files:**
- Create: `matriz-categorias/reused_categorias.yml`

**Interfaces:**
- Produces: a YAML **list** of 9 category dicts (schema per Global Constraints), consumed by Task 2's `main()` as `reused_categorias.yml`.

- [ ] **Step 1: Extract source content**

For each of these 9 site categories, read the corresponding `_categorias/*.md` file (front
matter `resumen` plus body "Qué se sabe"/"Cómo se mide" sections) and the matching
entries in `_data/fuentes.yml` (filter by `categorias` containing the slug):

| Nueva categoría | Slug del sitio |
|---|---|
| Demografía y Población | `demografia-poblacion` |
| Economía y Empleo | `economia-empleo` |
| Educación | `educacion` |
| Medio Ambiente y Sostenibilidad | `medio-ambiente` |
| Movilidad y Transporte | `movilidad-transporte` |
| Salud | `salud` |
| Servicios Públicos | `servicios-publicos` |
| Vivienda y Hábitat | `vivienda` |
| Seguridad y Convivencia Ciudadana | `seguridad-convivencia` |

- [ ] **Step 2: Write `reused_categorias.yml`**

One list entry per category, using the exact schema from Global Constraints. Turn each
category's `resumen` into a `pregunta_guia` phrased as a question if it isn't already one
(matching the tone shown in the Concejo's own category page: e.g. "¿Qué tan grande es la
economía de la ciudad...?"). Pull `que_se_sabe` and `como_se_mide` from the article body.
Convert each matching entry in `_data/fuentes.yml` into a `fuentes` list item (`nombre`,
`organizacion`, `url`, `que_ofrece`, `periodicidad` map directly to those field names).

```yaml
- categoria: "Demografía y Población"
  pregunta_guia: "..."
  que_se_sabe: "..."
  como_se_mide: "..."
  fuentes:
    - nombre: "..."
      organizacion: "..."
      url: "..."
      que_ofrece: "..."
      periodicidad: "..."
# ... 8 more entries, one per row of the table above ...
```

- [ ] **Step 3: Validate the YAML**

Run:
```bash
cd matriz-categorias && python -c "
import yaml
data = yaml.safe_load(open('reused_categorias.yml', encoding='utf-8'))
assert isinstance(data, list) and len(data) == 9, len(data)
expected = {
    'Demografía y Población', 'Economía y Empleo', 'Educación',
    'Medio Ambiente y Sostenibilidad', 'Movilidad y Transporte', 'Salud',
    'Servicios Públicos', 'Vivienda y Hábitat', 'Seguridad y Convivencia Ciudadana',
}
assert {d['categoria'] for d in data} == expected
for d in data:
    for k in ('pregunta_guia', 'que_se_sabe', 'como_se_mide', 'fuentes'):
        assert d.get(k) is not None, f\"{d['categoria']} missing {k}\"
print('ok', len(data))
"
```
Expected: `ok 9`

---

### Task 12: Build `informes_relacionados.yml` from the historical archive

**Files:**
- Create: `matriz-categorias/informes_relacionados.yml`
- Reference: `_data/produccion_academica.yml`, `_data/categorias_archivo.yml`

**Interfaces:**
- Produces: a YAML **list** of `{categoria, titulo, descripcion, enlace}` dicts, consumed
  by Task 2's `main()` as `informes_relacionados.yml`.

This task is mechanical (no research) — it applies the mapping table from the spec.

- [ ] **Step 1: Write a one-off mapping script**

```python
# matriz-categorias/_map_informes.py  (throwaway script, not part of build_matriz.py)
import yaml

MAPPING = {
    "Economía y Empleo": ["Empleo y Emprendimiento"],
    "Presupuesto y Hacienda Pública": [
        "Presupuesto Municipal", "Presupuesto Participativo", "Presupuesto Participativo 2",
    ],
    "Cultura Ciudadana": ["Cultura ciudadana"],
    "Educación": ["Educación"],
    "Infancia y Adolescencia": ["Infancia y Adolsecencia"],
    "Juventud": ["Juventud"],
    "Medio Ambiente y Sostenibilidad": ["Medio ambiente y sostenibilidad"],
    "Movilidad y Transporte": ["Movilidad"],
    "Mujer y Género": ["Mujer y Género"],
    "Planeación y Ordenamiento Territorial": [
        "POT", "Planeación y Renovación Urbana", "Planes de Desarrollo Municipal",
    ],
    "Seguridad y Convivencia Ciudadana": ["Seguridad y Convivencia Ciudadana"],
    "Entes Descentralizados": ["Entes descentralizados"],
    "Vivienda y Hábitat": ["Vivienda y Hábitat"],
    "Otros": ["Otros"],
    # Demografía y Población, Salud, Servicios Públicos: no archive category maps here.
}

with open("../_data/produccion_academica.yml", encoding="utf-8") as f:
    docs = yaml.safe_load(f)

archive_to_new = {}
for new_cat, archive_cats in MAPPING.items():
    for archive_cat in archive_cats:
        archive_to_new[archive_cat] = new_cat

result = []
for doc in docs:
    doc_archive_cats = set(doc.get("categorias") or [])
    if doc.get("categoria_principal"):
        doc_archive_cats.add(doc["categoria_principal"])
    matched_new_cats = {archive_to_new[c] for c in doc_archive_cats if c in archive_to_new}
    for new_cat in matched_new_cats:
        result.append({
            "categoria": new_cat,
            "titulo": doc["titulo"],
            "descripcion": doc.get("descripcion") or "",
            "enlace": doc["drive_url"],
        })

with open("informes_relacionados.yml", "w", encoding="utf-8") as f:
    yaml.safe_dump(result, f, allow_unicode=True, sort_keys=False)

print(f"{len(result)} filas escritas")
counts = {}
for r in result:
    counts[r["categoria"]] = counts.get(r["categoria"], 0) + 1
for cat, n in sorted(counts.items()):
    print(f"  {cat}: {n}")
```

- [ ] **Step 2: Run it**

Run: `cd matriz-categorias && python _map_informes.py`
Expected: prints a total row count and a per-category breakdown with no traceback. Every
`categoria` printed must be one of the 14 keys in `MAPPING`.

- [ ] **Step 3: Validate against the spec's expected zero-count categories**

Run:
```bash
cd matriz-categorias && python -c "
import yaml
data = yaml.safe_load(open('informes_relacionados.yml', encoding='utf-8'))
cats = {d['categoria'] for d in data}
assert 'Demografía y Población' not in cats
assert 'Salud' not in cats
assert 'Servicios Públicos' not in cats
for d in data:
    assert d['titulo'] and d['enlace']
print('ok', len(data))
"
```
Expected: `ok N` with no assertion errors.

---

### Task 13: Assemble the final workbook

**Files:**
- Run: `matriz-categorias/build_matriz.py` (from Task 2)
- Output: `matriz-categorias/matriz-categorias-observatorio.xlsx`

**Interfaces:**
- Consumes: `reused_categorias.yml` (Task 11), `research/*.yml` (Tasks 3-10),
  `informes_relacionados.yml` (Task 12), `main()` (Task 2).

- [ ] **Step 1: Confirm all 17 categories are present before assembling**

Run:
```bash
cd matriz-categorias && python -c "
import yaml
from pathlib import Path
from build_matriz import CATEGORY_ORDER

reused = yaml.safe_load(open('reused_categorias.yml', encoding='utf-8'))
researched = [yaml.safe_load(open(p, encoding='utf-8')) for p in sorted(Path('research').glob('*.yml'))]
names = {c['categoria'] for c in reused + researched}
missing = set(CATEGORY_ORDER) - names
extra = names - set(CATEGORY_ORDER)
assert not missing, f'faltan: {missing}'
assert not extra, f'sobran: {extra}'
print('ok', len(names))
"
```
Expected: `ok 17`

- [ ] **Step 2: Run the assembly script**

Run: `cd matriz-categorias && python build_matriz.py`
Expected: prints `Categorías: 17 filas. Informes: N filas.` and creates
`matriz-categorias-observatorio.xlsx` in the current directory.

- [ ] **Step 3: Spot-check the output**

Run:
```bash
cd matriz-categorias && python -c "
from openpyxl import load_workbook
wb = load_workbook('matriz-categorias-observatorio.xlsx')
assert wb.sheetnames == ['Categorías', 'Informes relacionados']
ws1 = wb['Categorías']
assert ws1.max_row == 18  # header + 17 categories
ws2 = wb['Informes relacionados']
print('Categorías filas:', ws1.max_row - 1)
print('Informes filas:', ws2.max_row - 1)
print('Ejemplo categoría fila 2:', [c.value for c in ws1[2]][:2])
"
```
Expected: `Categorías filas: 17`, no assertion errors, and the printed sample row looks like
real content (not `None` or empty strings).

---

### Task 14: Link-check every URL in the final workbook

**Files:**
- Reference: `scripts/check_links.py` (existing pattern in the site repo, read-only)
- Create: `matriz-categorias/check_matrix_links.py`

**Interfaces:**
- Consumes: `matriz-categorias-observatorio.xlsx` (Task 13).
- Produces: a pass/fail console report; no other task depends on this one's output.

- [ ] **Step 1: Write the link checker**

```python
# matriz-categorias/check_matrix_links.py
import re
import sys
import urllib.request
from openpyxl import load_workbook

URL_RE = re.compile(r"https?://\S+")


def extract_urls(path):
    wb = load_workbook(path)
    urls = set()
    ws1 = wb["Categorías"]
    for row in ws1.iter_rows(min_row=2, values_only=True):
        fuentes_cell = row[4] or ""
        urls.update(URL_RE.findall(fuentes_cell))
    ws2 = wb["Informes relacionados"]
    for row in ws2.iter_rows(min_row=2, values_only=True):
        enlace = row[3] or ""
        if enlace:
            urls.update(URL_RE.findall(enlace))
    return sorted(urls)


def check(url):
    req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": "Mozilla/5.0"})
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            return resp.status < 400
    except Exception:
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=10) as resp:
                return resp.status < 400
        except Exception as e:
            print(f"  FAIL {url}: {e}")
            return False


def main():
    urls = extract_urls("matriz-categorias-observatorio.xlsx")
    print(f"Verificando {len(urls)} URLs únicas...")
    failures = [u for u in urls if not check(u)]
    if failures:
        print(f"\n{len(failures)} enlaces rotos:")
        for u in failures:
            print(f"  - {u}")
        sys.exit(1)
    print("Todos los enlaces responden.")


if __name__ == "__main__":
    main()
```

- [ ] **Step 2: Run it**

Run: `cd matriz-categorias && python check_matrix_links.py`
Expected: `Todos los enlaces responden.` and exit code 0. If any link fails, go back to the
task that produced that source/informe and fix the URL (or replace the source if the
original is genuinely dead), then re-run this task.

---

### Task 15: Deliver the workbook

**Files:**
- Reference: `matriz-categorias/matriz-categorias-observatorio.xlsx` (Task 13, verified by Task 14)

**Interfaces:**
- Consumes: verified `.xlsx` from Task 14.

- [ ] **Step 1: Send the file to the user**

Use the file-sending tool with the absolute path to
`matriz-categorias/matriz-categorias-observatorio.xlsx`, with a short caption summarizing
row counts (17 categories, N informes relacionados) and noting it is not committed to the
site repo per the spec.

- [ ] **Step 2: Confirm scope with the user**

Ask whether they also want this matrix (or the design/plan docs) versioned in the site
repo's `docs/` folder, since the spec explicitly left that out by default.

# Red de Conocimiento en 3D Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Replace the existing 2D canvas "Red de Documentos" page with a 3D force-directed graph
(`3d-force-graph`, CDN) connecting the 114 academic documents, the 61 cited data sources, and ~29
category "hub" nodes, all clickable and navigable.

**Architecture:** A Jekyll `layout: null` page (`produccion-academica/red-datos.json`) assembles the graph's
`nodes`/`links` JSON at build time via Liquid, reading directly from the existing `_data/fuentes.yml`,
`_data/produccion_academica.yml`, `_data/cruces_produccion_academica.yml`, `site.categorias`, and one new
small data file `_data/categorias_archivo.yml` (18 archive category names + colors, hand-authored). A
second file, `produccion-academica/red/index.html`, is a self-contained page (own `<style>`/`<script>`,
matching the previous version's pattern) that fetches that JSON and renders it with `3d-force-graph`.

**Tech Stack:** `3d-force-graph@1.73.3` + `three@0.160.0` via unpkg CDN, vanilla JavaScript, Jekyll Liquid
for build-time JSON assembly.

## Global Constraints

- No GitHub Actions, no backend — must build with Jekyll's native GitHub Pages support only.
- Never invent data or relationships. There is no per-document citation of a specific `fuentes.yml` entry
  in the source data — documents and fuentes are connected ONLY through shared categories, exactly as
  the approved spec describes. Do not add any other kind of edge.
- Do not modify `_data/fuentes.yml`, `_data/produccion_academica.yml`, `_data/cruces_produccion_academica.yml`,
  `scripts/check_links.py`, any `_categorias/*.md` file, or `produccion-academica/index.md` — this plan
  only adds two new files and one new small data file.
- Spec: [`docs/superpowers/specs/2026-07-23-red-3d-conocimiento-design.md`](../specs/2026-07-23-red-3d-conocimiento-design.md)
  is the approved source of truth for scope; this plan implements it exactly.
- Ruby 3.3.12 is at `C:\Ruby33-x64`, not on PATH by default in this environment — prefix
  `export PATH="/c/Ruby33-x64/bin:$PATH"` before any `ruby`/`bundle`/`jekyll` command.
- Jekyll's `baseurl` (`/datosdeciudad`) does NOT nest the physical `_site/` output directory — verify
  build output at `_site/produccion-academica/red-datos.json` and `_site/produccion-academica/red/index.html`,
  never under a `_site/datosdeciudad/` subfolder. It DOES apply to served routes under `jekyll serve`
  (e.g. `http://127.0.0.1:4000/datosdeciudad/produccion-academica/red/`).

---

## File Structure

```
_data/
  categorias_archivo.yml          NEW — 18 archive category names + colors (hand-authored)
produccion-academica/
  red-datos.json                  NEW — Jekyll page (layout: null), assembles the graph JSON
  red/
    index.html                    REWRITTEN — was the 2D canvas viz (Task 23 of the prior plan);
                                   this plan replaces its content entirely with the 3D version
```

**Node id scheme** (must be exact and consistent across `red-datos.json` and `red/index.html`):
- Document: `doc-{{ doc.id }}` (e.g. `doc-1`)
- Fuente: `fuente-{{ fuente.id }}` (e.g. `fuente-dane-proyecciones-poblacion-medellin`)
- Site category hub: `cat-site-{{ cat.slug }}` (e.g. `cat-site-demografia-poblacion`)
- Archive category hub: `cat-archivo-{{ cat.nombre | slugify }}` (e.g. `cat-archivo-cultura-ciudadana`) —
  this MUST use Jekyll's `slugify` filter so it matches the anchor ids
  (`id="{{ grupo.name | slugify }}"`) already emitted by the existing, unmodified
  `produccion-academica/index.md`.

**Node fields** every node object carries: `id`, `type` (`"documento"` | `"fuente"` | `"categoria"`),
`label`, `color`, `url`, `val` (relative size — `8` for category hubs, `3` for documents/fuentes).

---

### Task 1: Archive category color data file

**Files:**
- Create: `_data/categorias_archivo.yml`

**Interfaces:**
- Produces: 18 entries, each `{nombre, color}`. **Correction found during Task 2 implementation:** the
  archive category vocabulary is NOT just the 17 distinct `categoria_principal` values — it must also
  cover every name that appears in any document's multi-tag `categorias` list, since Task 2's edges
  iterate over that field, not `categoria_principal`. The multi-tag vocabulary is a strict superset with
  exactly one extra name: `"Presupuesto Participativo 2"` (appears in 14 documents' `categorias` lists and
  in `_data/cruces_produccion_academica.yml`, but never as anyone's `categoria_principal`). This entry
  uses the same color as `"Presupuesto Participativo"` (`#CEBA90`), consistent with treating them as the
  same underlying topic (per the original design's note that these are "el mismo tema duplicado"). 18
  entries total, not 17. Consumed by Task 2 to color document nodes and to emit archive category hub
  nodes.

- [ ] **Step 1: Write `_data/categorias_archivo.yml`**

These colors were chosen to match the corresponding site category's color wherever
`_data/cruces_produccion_academica.yml` already links that archive category to one of the 11 new
categories (reinforcing the visual relationship); the 6 archive categories with no site counterpart get a
new tint from the institutional palette, distinct from all 11 site colors.

```yaml
- nombre: "Cultura ciudadana"
  color: "#8C7CB8"
- nombre: "Educación"
  color: "#8B8B84"
- nombre: "Empleo y Emprendimiento"
  color: "#FF8442"
- nombre: "Entes descentralizados"
  color: "#6E8FA3"
- nombre: "Infancia y Adolsecencia"
  color: "#F2A65A"
- nombre: "Juventud"
  color: "#66A8B3"
- nombre: "Medio ambiente y sostenibilidad"
  color: "#4F9B7A"
- nombre: "Movilidad"
  color: "#006679"
- nombre: "Mujer y Género"
  color: "#B8869E"
- nombre: "Otros"
  color: "#A8A8A0"
- nombre: "POT"
  color: "#595859"
- nombre: "Planeación y Renovación Urbana"
  color: "#595859"
- nombre: "Planes de Desarrollo Municipal"
  color: "#7A9BAE"
- nombre: "Presupuesto Municipal"
  color: "#CEBA90"
- nombre: "Presupuesto Participativo"
  color: "#CEBA90"
- nombre: "Presupuesto Participativo 2"
  color: "#CEBA90"
- nombre: "Seguridad y Convivencia Ciudadana"
  color: "#493289"
- nombre: "Vivienda y Hábitat"
  color: "#C77B4A"
```

- [ ] **Step 2: Verify all 18 names match exactly what's in the data**

This checks against the UNION of `categoria_principal` values AND every name in every document's
multi-tag `categorias` list — not just `categoria_principal` alone — because Task 2 needs a color for
every name that can appear as an edge target, and `"Presupuesto Participativo 2"` only appears in the
multi-tag list, never as a `categoria_principal`.

Run:

```bash
python -c "
import yaml
docs = yaml.safe_load(open('_data/produccion_academica.yml', encoding='utf-8'))
archivo = yaml.safe_load(open('_data/categorias_archivo.yml', encoding='utf-8'))
needed = set(d['categoria_principal'] for d in docs)
for d in docs:
    for c in d['categorias']:
        needed.add(c)
archivo_names = set(a['nombre'] for a in archivo)
missing = needed - archivo_names
extra = archivo_names - needed
assert not missing, f'missing colors for: {missing}'
assert not extra, f'extra entries not used anywhere: {extra}'
assert len(archivo) == 18
print(f'OK: all {len(needed)} archive category names (categoria_principal + multi-tag categorias) have exactly one color entry')
"
```

Expected: prints `OK: all 18 archive category names (categoria_principal + multi-tag categorias) have
exactly one color entry`. If it fails on `missing`/`extra`, the exact strings (accents matter) don't
match — fix the yaml, don't change the assertion.

- [ ] **Step 3: Commit**

```bash
git add _data/categorias_archivo.yml
git commit -m "Add archive category color lookup for the 3D knowledge network"
```

---

### Task 2: Graph data assembly (`red-datos.json`)

**Files:**
- Create: `produccion-academica/red-datos.json`

**Interfaces:**
- Consumes: `site.data.produccion_academica` (114 docs, fields `id`, `titulo`, `categoria_principal`,
  `categorias` (list)), `site.data.fuentes` (61 entries, fields `id`, `nombre`, `categorias` (list)),
  `site.categorias` (11 entries, front matter `slug`, `title`, `color`), `site.data.categorias_archivo`
  (Task 1, 18 entries `{nombre, color}`), `site.data.cruces_produccion_academica` (site slug → list of
  archive category names).
- Produces: `GET {baseurl}/produccion-academica/red-datos.json` → `{ "nodes": [...], "links": [...] }`.
  This exact shape (and the node id scheme from the File Structure section above) is what Task 3's
  `red/index.html` will fetch and render — do not change field names without updating both files.

- [ ] **Step 1: Write `produccion-academica/red-datos.json`**

The comma-handling pattern below (`first_item` flag, checked and toggled before every single emitted
node/link across all four/three loops) is deliberate: it is the only way to concatenate multiple Liquid
`for` loops of different, data-dependent lengths into one JSON array without a trailing-comma or
missing-comma bug — do not simplify it to a per-loop `forloop.last` check, that breaks when the loops are
concatenated (this exact class of bug is why `search-index.json` earlier in this project needed a
similar guard, but that file only had one loop; this one has four).

```
---
layout: null
permalink: /produccion-academica/red-datos.json
---
{
"nodes": [
{% assign first_item = true %}
{% for doc in site.data.produccion_academica %}
{% assign doc_color_entry = site.data.categorias_archivo | where: "nombre", doc.categoria_principal | first %}
{% unless first_item %},{% endunless %}
{% assign first_item = false %}
{"id": {{ "doc-" | append: doc.id | jsonify }}, "type": "documento", "label": {{ doc.titulo | jsonify }}, "color": {{ doc_color_entry.color | jsonify }}, "url": {{ "/produccion-academica/documento.html?id=" | append: doc.id | relative_url | jsonify }}, "val": 3}
{% endfor %}
{% for fuente in site.data.fuentes %}
{% assign primer_slug = fuente.categorias | first %}
{% assign fuente_cat_page = site.categorias | where: "slug", primer_slug | first %}
{% unless first_item %},{% endunless %}
{% assign first_item = false %}
{"id": {{ "fuente-" | append: fuente.id | jsonify }}, "type": "fuente", "label": {{ fuente.nombre | jsonify }}, "color": {{ fuente_cat_page.color | jsonify }}, "url": {{ "/directorio.html" | relative_url | jsonify }}, "val": 3}
{% endfor %}
{% for cat in site.categorias %}
{% unless first_item %},{% endunless %}
{% assign first_item = false %}
{"id": {{ "cat-site-" | append: cat.slug | jsonify }}, "type": "categoria", "label": {{ cat.title | jsonify }}, "color": "#FFCA39", "url": {{ cat.url | relative_url | jsonify }}, "val": 8}
{% endfor %}
{% for cat in site.data.categorias_archivo %}
{% assign cat_slug = cat.nombre | slugify %}
{% unless first_item %},{% endunless %}
{% assign first_item = false %}
{"id": {{ "cat-archivo-" | append: cat_slug | jsonify }}, "type": "categoria", "label": {{ cat.nombre | jsonify }}, "color": "#FFCA39", "url": {{ "/produccion-academica/#" | append: cat_slug | relative_url | jsonify }}, "val": 8}
{% endfor %}
],
"links": [
{% assign first_link = true %}
{% for doc in site.data.produccion_academica %}
{% for cat_nombre in doc.categorias %}
{% assign cat_slug = cat_nombre | slugify %}
{% unless first_link %},{% endunless %}
{% assign first_link = false %}
{"source": {{ "doc-" | append: doc.id | jsonify }}, "target": {{ "cat-archivo-" | append: cat_slug | jsonify }}}
{% endfor %}
{% endfor %}
{% for fuente in site.data.fuentes %}
{% for cat_slug in fuente.categorias %}
{% unless first_link %},{% endunless %}
{% assign first_link = false %}
{"source": {{ "fuente-" | append: fuente.id | jsonify }}, "target": {{ "cat-site-" | append: cat_slug | jsonify }}}
{% endfor %}
{% endfor %}
{% for entry in site.data.cruces_produccion_academica %}
{% assign site_slug = entry[0] %}
{% assign archivo_lista = entry[1] %}
{% for cat_nombre in archivo_lista %}
{% assign cat_slug = cat_nombre | slugify %}
{% unless first_link %},{% endunless %}
{% assign first_link = false %}
{"source": {{ "cat-site-" | append: site_slug | jsonify }}, "target": {{ "cat-archivo-" | append: cat_slug | jsonify }}}
{% endfor %}
{% endfor %}
]
}
```

- [ ] **Step 2: Build and validate the JSON**

Run:

```bash
export PATH="/c/Ruby33-x64/bin:$PATH"
bundle exec jekyll build
python -c "
import json
d = json.load(open('_site/produccion-academica/red-datos.json', encoding='utf-8'))
nodes, links = d['nodes'], d['links']
by_type = {}
for n in nodes: by_type[n['type']] = by_type.get(n['type'], 0) + 1
print('node counts by type:', by_type)
assert by_type.get('documento') == 114, by_type
assert by_type.get('fuente') == 61, by_type
assert by_type.get('categoria') == 29, by_type
assert len(nodes) == 204, len(nodes)
ids = [n['id'] for n in nodes]
assert len(ids) == len(set(ids)), 'duplicate node ids found'
node_ids = set(ids)
for l in links:
    assert l['source'] in node_ids, f\"dangling link source: {l['source']}\"
    assert l['target'] in node_ids, f\"dangling link target: {l['target']}\"
print(f'OK: {len(nodes)} nodes, {len(links)} links, no dangling references')
"
```

Expected: prints the node-count-by-type dict (`{'documento': 114, 'fuente': 61, 'categoria': 29}`), then
`OK: 204 nodes, <N> links, no dangling references` with no assertion errors. If `categoria` isn't 29,
count `_categorias/*.md` (should be 11) plus `_data/categorias_archivo.yml` entries (should be 18) —
11 + 18 = 29.

- [ ] **Step 3: Commit**

```bash
git add produccion-academica/red-datos.json
git commit -m "Add graph data assembly page for the 3D knowledge network"
```

---

### Task 3: 3D visualization page

**Files:**
- Modify (full rewrite): `produccion-academica/red/index.html`

**Interfaces:**
- Consumes: `GET {baseurl}/produccion-academica/red-datos.json` (Task 2's exact shape/id-scheme).
- Produces: the page itself — nothing else in the site references its internals.

- [ ] **Step 1: Write `produccion-academica/red/index.html`**

This fully replaces the file's current content (the 2D canvas visualization from an earlier delivery).
Self-contained page: its own `<style>` and `<script>`, no dependency on the site's `assets/css/main.css`
or `assets/js/main.js` (matching how the previous version of this same file was also fully self-contained).

```html
---
layout: null
permalink: /produccion-academica/red/
---
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Red de Conocimiento — Observatorio Distrital</title>
<style>
  :root {
    --navy: #061F33;
    --panel-bg: #0a2438ee;
    --panel-border: #0f4a5c;
    --gold: #FFCA39;
    --teal: #006679;
    --text-0: #eef1ff;
    --text-1: #aab2d8;
    --text-2: #6b7399;
    --font: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Arial, sans-serif;
  }
  * { box-sizing: border-box; }
  html, body { margin: 0; padding: 0; height: 100%; width: 100%; overflow: hidden; background: var(--navy); font-family: var(--font); color: var(--text-0); }
  #graph { position: fixed; inset: 0; }

  #topbar {
    position: fixed; top: 0; left: 0; right: 0; z-index: 20;
    display: flex; align-items: center; gap: 16px; padding: 14px 20px;
    background: linear-gradient(180deg, rgba(6,31,51,.92), rgba(6,31,51,0));
    pointer-events: none;
  }
  #topbar > * { pointer-events: auto; }
  #topbar h1 { font-size: 16px; margin: 0 auto 0 0; font-weight: 700; }
  #topbar .sub { font-size: 11.5px; color: var(--text-2); }
  .pill-input {
    display: flex; align-items: center; gap: 8px; background: #0e1430cc;
    border: 1px solid var(--panel-border); border-radius: 999px; padding: 8px 14px; min-width: 230px;
  }
  .pill-input input { background: transparent; border: none; outline: none; color: var(--text-0); font-size: 13px; width: 100%; font-family: var(--font); }
  .pill-input input::placeholder { color: var(--text-2); }
  a.back-link { color: var(--text-1); font-size: 12.5px; text-decoration: none; border: 1px solid var(--panel-border); padding: 8px 14px; border-radius: 999px; background: #0e1430cc; }
  a.back-link:hover { color: var(--text-0); border-color: var(--gold); }

  #legend {
    position: fixed; left: 20px; bottom: 20px; z-index: 20; max-width: 230px; max-height: 46vh; overflow-y: auto;
    background: var(--panel-bg); border: 1px solid var(--panel-border); border-radius: 14px; padding: 12px;
  }
  #legend h3 { margin: 0 0 8px 2px; font-size: 10.5px; text-transform: uppercase; letter-spacing: 1.2px; color: var(--text-2); }
  .legend-item { display: flex; align-items: center; gap: 9px; padding: 5px 6px; border-radius: 8px; cursor: pointer; font-size: 12px; color: var(--text-1); }
  .legend-item:hover { background: #141b3d; color: var(--text-0); }
  .legend-item.dim { opacity: .35; }
  .legend-item .dot { width: 10px; height: 10px; border-radius: 50%; flex: none; }
  .legend-item .name { flex: 1; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
  .legend-item .count { color: var(--text-2); font-size: 11px; }

  #stats {
    position: fixed; right: 20px; bottom: 20px; z-index: 20;
    background: var(--panel-bg); border: 1px solid var(--panel-border); border-radius: 14px; padding: 12px 16px;
    font-size: 11.5px; color: var(--text-2); display: flex; gap: 16px;
  }
  #stats b { color: var(--text-0); font-size: 15px; display: block; }
  #stats .stat { text-align: center; }

  #panel {
    position: fixed; top: 0; right: 0; bottom: 0; z-index: 30; width: min(400px, 92vw);
    background: linear-gradient(180deg, #0b1024f7, #090c1cf7); border-left: 1px solid var(--panel-border);
    transform: translateX(100%); transition: transform .3s ease; display: flex; flex-direction: column;
  }
  #panel.open { transform: translateX(0); }
  #panel-scroll { overflow-y: auto; padding: 26px 24px 40px; flex: 1; }
  #panel-close {
    position: absolute; top: 16px; right: 16px; width: 32px; height: 32px; border-radius: 50%;
    background: #141b3d; border: 1px solid var(--panel-border); color: var(--text-1);
    display: flex; align-items: center; justify-content: center; cursor: pointer; font-size: 16px;
  }
  #panel-close:hover { background: #1c2650; color: #fff; }
  .kicker { font-size: 11px; text-transform: uppercase; letter-spacing: 1.2px; color: var(--gold); font-weight: 700; margin-bottom: 8px; }
  #panel h2 { font-size: 18px; line-height: 1.35; margin: 0 0 14px; padding-right: 34px; }
  #panel .desc { font-size: 13.5px; line-height: 1.7; color: var(--text-1); margin-bottom: 20px; }
  .panel-link {
    display: inline-block; background: var(--teal); color: #fff; text-decoration: none; font-weight: 700;
    padding: 12px 16px; border-radius: 10px; margin-top: 6px;
  }

  #fallback {
    display: none; position: fixed; inset: 0; z-index: 40; background: var(--navy);
    align-items: center; justify-content: center; text-align: center; padding: 40px;
  }
  #fallback.show { display: flex; flex-direction: column; align-items: center; }
  #fallback a { color: var(--gold); }
</style>
</head>
<body>
<div id="graph"></div>

<div id="topbar">
  <h1>Red de Conocimiento<div class="sub">Documentos, fuentes y categorías del Observatorio</div></h1>
  <a class="back-link" href="{{ '/produccion-academica/' | relative_url }}">← Producción Académica</a>
  <div class="pill-input">
    <input type="search" id="search" placeholder="Buscar documento, fuente o categoría…">
  </div>
</div>

<div id="legend"><h3>Categorías</h3><div id="legend-list"></div></div>

<div id="stats">
  <div class="stat"><b id="stat-docs">–</b>documentos</div>
  <div class="stat"><b id="stat-fuentes">–</b>fuentes</div>
  <div class="stat"><b id="stat-cats">–</b>categorías</div>
</div>

<div id="panel">
  <div id="panel-close">✕</div>
  <div id="panel-scroll"><div id="panel-content"></div></div>
</div>

<div id="fallback">
  <h2>Tu navegador no puede mostrar gráficos 3D</h2>
  <p>Explora la información de otra forma:</p>
  <p>
    <a href="{{ '/directorio.html' | relative_url }}">Directorio de Fuentes</a>
    ·
    <a href="{{ '/produccion-academica/' | relative_url }}">Producción Académica</a>
  </p>
</div>

<script src="https://unpkg.com/three@0.160.0/build/three.min.js"></script>
<script src="https://unpkg.com/3d-force-graph@1.73.3"></script>
<script>
(function () {
  function hasWebGL() {
    try {
      var c = document.createElement('canvas');
      return !!(window.WebGLRenderingContext && (c.getContext('webgl') || c.getContext('experimental-webgl')));
    } catch (e) { return false; }
  }

  if (!hasWebGL() || typeof ForceGraph3D === 'undefined') {
    document.getElementById('fallback').classList.add('show');
    return;
  }

  var panel = document.getElementById('panel');
  var panelContent = document.getElementById('panel-content');
  document.getElementById('panel-close').addEventListener('click', function () {
    panel.classList.remove('open');
  });

  function renderPanel(node) {
    var html = '<p class="kicker">' + node.type + '</p><h2>' + node.label + '</h2>';
    if (node.type === 'documento') {
      html += '<p class="desc">Documento de la Producción Académica del Observatorio.</p>';
      html += '<a class="panel-link" href="' + node.url + '">Ver documento →</a>';
    } else if (node.type === 'fuente') {
      html += '<p class="desc">Fuente de datos citada en el Directorio de Fuentes.</p>';
      html += '<a class="panel-link" href="' + node.url + '">Ir al Directorio de Fuentes →</a>';
    } else {
      html += '<p class="desc">Categoría temática. Explora los documentos y fuentes relacionados.</p>';
      html += '<a class="panel-link" href="' + node.url + '">Explorar categoría →</a>';
    }
    panelContent.innerHTML = html;
    panel.classList.add('open');
  }

  fetch((window.baseurlRed || '{{ site.baseurl }}') + '/produccion-academica/red-datos.json')
    .then(function (r) { return r.json(); })
    .then(function (data) {
      var docsCount = 0, fuentesCount = 0;
      var catCounts = {};
      data.nodes.forEach(function (n) {
        if (n.type === 'documento') docsCount++;
        else if (n.type === 'fuente') fuentesCount++;
        else {
          catCounts[n.label] = catCounts[n.label] || { color: n.color, count: 0 };
          catCounts[n.label].count++;
        }
      });
      document.getElementById('stat-docs').textContent = docsCount;
      document.getElementById('stat-fuentes').textContent = fuentesCount;
      document.getElementById('stat-cats').textContent = Object.keys(catCounts).length;

      var legendList = document.getElementById('legend-list');
      var categoryColors = {};
      data.nodes.forEach(function (n) {
        if (n.type !== 'categoria') categoryColors[n.color] = categoryColors[n.color] || n.label;
      });
      Object.keys(categoryColors).sort().forEach(function (color) {
        var count = data.nodes.filter(function (n) { return n.color === color && n.type !== 'categoria'; }).length;
        var item = document.createElement('div');
        item.className = 'legend-item';
        item.dataset.color = color;
        item.innerHTML = '<span class="dot" style="background:' + color + '"></span><span class="name">' + categoryColors[color] + '</span><span class="count">' + count + '</span>';
        item.addEventListener('click', function () {
          item.classList.toggle('dim');
          var dimmedColors = Array.prototype.slice.call(legendList.querySelectorAll('.legend-item.dim')).map(function (el) { return el.dataset.color; });
          Graph.nodeColor(function (n) {
            return dimmedColors.indexOf(n.color) !== -1 ? 'rgba(150,150,150,0.15)' : n.color;
          });
        });
        legendList.appendChild(item);
      });

      var Graph = ForceGraph3D()(document.getElementById('graph'))
        .graphData(data)
        .backgroundColor('#061F33')
        .nodeLabel('label')
        .nodeColor('color')
        .nodeVal('val')
        .nodeOpacity(0.9)
        .linkColor(function () { return 'rgba(170,178,216,0.35)'; })
        .linkDirectionalParticles(1)
        .linkDirectionalParticleWidth(1.2)
        .linkDirectionalParticleColor(function () { return '#FFCA39'; })
        .onNodeClick(function (node) {
          renderPanel(node);
        });

      var searchInput = document.getElementById('search');
      searchInput.addEventListener('input', function () {
        var q = searchInput.value.trim().toLowerCase();
        if (!q) return;
        var match = data.nodes.find(function (n) { return n.label.toLowerCase().indexOf(q) !== -1; });
        if (match && typeof match.x === 'number') {
          var distance = 120;
          var distRatio = 1 + distance / Math.hypot(match.x, match.y, match.z);
          Graph.cameraPosition(
            { x: match.x * distRatio, y: match.y * distRatio, z: match.z * distRatio },
            match,
            1000
          );
          renderPanel(match);
        }
      });
    })
    .catch(function () {
      document.getElementById('fallback').classList.add('show');
    });
})();
</script>
</body>
</html>
```

- [ ] **Step 2: Build and verify the page exists**

Run:

```bash
export PATH="/c/Ruby33-x64/bin:$PATH"
bundle exec jekyll build
test -f _site/produccion-academica/red/index.html && echo "OK: page built"
```

- [ ] **Step 3: Commit**

```bash
git add produccion-academica/red/index.html
git commit -m "Replace 2D document graph with 3D knowledge network (docs + fuentes + categories)"
```

---

### Task 4: Full verification (live browser required)

This task's checks are JS-heavy (3D rendering, click navigation, camera fly-to-node search) — a curl-only
check cannot verify most of it. Use a real browser tool if available; if genuinely unavailable, do the
build/JSON checks and clearly report which interactive checks could not be verified, per the pattern
already established for this project's other JS-heavy tasks.

**Files:** none created — verification only.

- [ ] **Step 1: Clean build**

```bash
export PATH="/c/Ruby33-x64/bin:$PATH"
rm -rf _site .jekyll-cache
bundle exec jekyll build
```

Expected: exits 0, no warnings.

- [ ] **Step 2: Re-run the Task 2 Step 2 JSON validation** (node/link counts, no dangling references) to
  confirm nothing drifted after Task 3's changes (Task 3 doesn't touch the JSON, but this is a cheap
  re-check before declaring the feature done).

- [ ] **Step 3: Live browser pass**

Open `http://127.0.0.1:4000/datosdeciudad/produccion-academica/red/` (via `bundle exec jekyll serve`) and
confirm, in this order:

1. The page loads with a navy background and a 3D graph is visible (not a blank canvas or the fallback
   message) — confirm via `document.querySelectorAll('canvas').length > 0` and that the fallback div
   does NOT have the `show` class.
2. `document.getElementById('stat-docs').textContent === '114'`,
   `document.getElementById('stat-fuentes').textContent === '61'`,
   `document.getElementById('stat-cats').textContent === '29'`.
3. The legend (`#legend-list`) has one entry per distinct non-category color found in the data (expect
   11, matching the 11 site category colors used for fuentes and re-used for docs where they overlap —
   count exactly what renders and sanity-check it's non-zero and non-absurd, not necessarily exactly 11,
   since documents are colored by their 18 archive categories' colors, some of which intentionally match
   site colors).
4. Programmatically simulate a node click (call the graph's `onNodeClick` handler directly with a known
   node object from the fetched data, e.g. the `doc-1` node) and confirm the side panel (`#panel`) gains
   the `open` class and `#panel-content` contains a link whose `href` matches that node's `url`
   (`/produccion-academica/documento.html?id=1`). Repeat for a `fuente-*` node (expect link to
   `/directorio.html`) and a `cat-site-*` node (expect link to that category's real page).
5. Type a known document title fragment into `#search` and confirm the side panel updates to show that
   document (search relies on the simulation having assigned `x/y/z` to nodes, which takes a moment after
   graph load — wait at least 1-2 seconds after page load before testing search).
6. Resize to a mobile viewport (375px) and confirm the topbar/search/legend/stats don't overflow the
   viewport width (some overlap/cramping is acceptable at this size for a data-dense 3D tool; total
   horizontal page overflow is not).

Report exactly what you observed for each of the 6 checks — do not report "should work" for anything you
did not actually execute and observe.

- [ ] **Step 4: Commit** (only if Step 3 required a fix; otherwise nothing to commit)

If any check in Step 3 fails, fix `produccion-academica/red/index.html` and re-run Step 3 before
proceeding — do not report this task done with a known-broken interactive feature.

## Self-Review Notes

- **Spec coverage:** node types (documento/fuente/categoria) → Task 2; category-color reuse between
  archive and site categories → Task 1; edges (doc-cat, fuente-cat, cat-cat via cruces) → Task 2 links
  section; 3D rendering/rotate/zoom → Task 3 (`ForceGraph3D`, built-in camera controls, no extra code
  needed); click-to-navigate for all 3 node types → Task 3 `onNodeClick`/`renderPanel`; search with
  camera fly-to → Task 3 search handler; legend/stats/panel parity with the old 2D page → Task 3;
  WebGL fallback → Task 3 `hasWebGL()` check. No spec requirement is without a task.
- **Placeholder scan:** no TODO/TBD; the `_data/categorias_archivo.yml` colors and the JSON
  assertion counts (114/61/29/204) are concrete, real values computed from the actual current data files,
  not estimates.
- **Type/interface consistency:** the node id scheme (`doc-`, `fuente-`, `cat-site-`, `cat-archivo-`
  prefixes) is defined once in the File Structure section and used identically in both Task 2 (producing
  ids) and Task 3 (consuming `node.type`/`node.url`/`node.color`/`node.label` — no other node fields are
  read anywhere, and Task 2 emits exactly those fields for every node).

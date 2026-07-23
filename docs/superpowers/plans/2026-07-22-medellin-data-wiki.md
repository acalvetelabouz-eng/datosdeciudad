# Sitio "Datos de Ciudad" (Observatorio Distrital) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build and populate a Jekyll site on GitHub Pages that (1) directs the councilmember's team to where city data can be found, organized as 11 topical wiki-style articles with cited sources, and (2) makes the predecessor Observatorio's 114-document academic archive browsable and cross-linked, including its existing interactive document-network visualization restyled to the institutional brand.

**Architecture:** Static Jekyll site using only GitHub Pages' native (Actions-free) build. A single YAML file (`_data/fuentes.yml`) is the source of truth for every data source, referenced by id from category articles and the master directory page. A second YAML file (`_data/produccion_academica.yml`), mechanically generated from the existing `Repositorio Documentos Observatorio.xlsx`, drives the academic-archive listing and a client-side-rendered detail page. All search/filter/detail interactivity is vanilla JS reading Jekyll-generated JSON — no backend, no custom Jekyll plugins (GitHub Pages' default build doesn't run arbitrary Ruby plugins).

**Tech Stack:** Jekyll (Ruby, `github-pages` gem) + Liquid templating, vanilla JavaScript (no framework), Chart.js via CDN for the few historical-series charts, Python 3 (`openpyxl`, `pyyaml`, `requests`) for one-off data-conversion and link-check scripts.

## Global Constraints

- Repo: `https://github.com/acalvetelabouz-eng/datosdeciudad` — GitHub Pages URL `https://acalvetelabouz-eng.github.io/datosdeciudad/`.
- No GitHub Actions, no backend, no CMS, no authentication — everything is static and buildable with Jekyll's native GitHub Pages support.
- Never invent source URLs or data. Every source and every historical data point used in a chart must come from an actual WebSearch result found during that task, not from training-data recall.
- Brand palette (from `MANUAL-DE-IDENTIDAD-VISUAL-CON-ANEXOS.pdf` and `Manual de submarca - Observatorio Distrital.pdf`, both in the repo root): Navy `#061F33`, Teal `#006679`, Gold `#FFCA39`, Verde `#00B57C`, Púrpura `#493289`, Azul `#305B75`, Naranja `#FF8442`, Beige `#CEBA90`, Gris oscuro `#595859`, Gris `#8B8B84`. Typeface: Montserrat.
- Language: Spanish throughout (UI copy, article content, commit messages may stay in English or Spanish — this plan's commands are in English, article prose is Spanish).
- Spec: [`docs/superpowers/specs/2026-07-22-medellin-data-wiki-design.md`](../specs/2026-07-22-medellin-data-wiki-design.md) is the approved source of truth for scope; this plan implements it exactly.
- The raw brand-manual PDFs and the entire `Observatorio Polítcas Públicas CLAUDE/` archive folder stay committed to the git repo as versioned reference material, but must **not** be copied into the built `_site/` output (excluded via Jekyll `exclude:`), since the live site links to Google Drive instead of serving these heavy files.

---

## File Structure

```
/ (repo root)
├── _config.yml
├── Gemfile
├── .gitignore                      (extended)
├── index.md                        Home page
├── directorio.md                   Directorio de Fuentes (master table)
├── acerca.md                       Acerca del Observatorio
├── search-index.json               generated JSON search index (Jekyll page, layout: null)
├── _layouts/
│   ├── default.html
│   └── categoria.html
├── _includes/
│   ├── header.html
│   └── footer.html
│   └── fuente-card.html
├── _categorias/                    11 markdown files, one per topic (Jekyll collection)
├── _data/
│   ├── fuentes.yml                 single source of truth for all data sources
│   ├── produccion_academica.yml    generated from the xlsx archive
│   └── cruces_produccion_academica.yml   new-category slug -> old-category name(s)
├── assets/
│   ├── css/main.css
│   ├── js/main.js                  directorio filters + global search
│   ├── img/logo-color.png
│   ├── img/logo-gris.png
│   └── data/charts/<slug>.json     one per category that has a verified historical series
├── produccion-academica/
│   ├── index.md                    listing grouped by the archive's 16 original categories
│   ├── documento.html               client-rendered detail page (?id=N)
│   └── red/index.html              migrated + restyled "Red de Documentos"
└── scripts/
    ├── check_links.py              HTTP-checks every url/drive_url in the two data files
    └── xlsx_to_yaml.py             one-off converter, Repositorio xlsx -> produccion_academica.yml
```

**Design note not spelled out in the spec but required by the "no GitHub Actions" constraint:** GitHub Pages' native build only runs a whitelisted set of Jekyll plugins — it cannot run a custom Ruby generator plugin to mint 114 individual document pages at build time. So "página de detalle por documento" (spec, Producción Académica section) is implemented as **one** static page (`produccion-academica/documento.html`) that reads `?id=N` from the URL and renders the matching entry from the JSON-ified `_data/produccion_academica.yml` client-side in JavaScript — the same pattern the existing `Red de Documentos - Observatorio.html` already uses for its side panel. This satisfies the spec's requirement without any build-time plugin.

---

### Task 1: Environment setup — Ruby, Jekyll, Bundler, Python deps

**⚠️ Note for whoever runs this task:** this installs system-level software (Ruby) on Windows, which typically needs admin rights and a terminal restart — similar to the long-path fix earlier in this project. If you're a subagent without install permissions, stop after step 1 and hand this back to the user.

**Files:** none (environment only)

- [ ] **Step 1: Install Ruby (Windows)**

Run (as Administrator, or via winget which self-elevates when needed):

```bash
winget install --id RubyInstallerTeam.Ruby.3.3 -e
```

Close and reopen the terminal afterward so `PATH` picks up Ruby.

- [ ] **Step 2: Verify Ruby and gem are on PATH**

Run: `ruby --version && gem --version`
Expected: version strings print (e.g. `ruby 3.3.x`, `3.5.x`), no "command not found".

- [ ] **Step 3: Install Bundler and project gems**

Run, from the repo root (after Task 2 creates the `Gemfile`):

```bash
gem install bundler
bundle install
```

Expected: `Bundle complete!` with no errors.

- [ ] **Step 4: Install Python dependencies for the data scripts**

Run:

```bash
pip install pyyaml requests openpyxl
```

Expected: all three report "Requirement already satisfied" or install successfully (`openpyxl` is already present; `pyyaml` and `requests` are the two missing ones as of this plan being written).

- [ ] **Step 5: Commit**

Nothing to commit for this task (environment only) — proceed to Task 2.

---

### Task 2: Jekyll scaffold

**Files:**
- Create: `_config.yml`
- Create: `Gemfile`
- Modify: `.gitignore` (create if it doesn't exist)

**Interfaces:**
- Produces: `site.title`, `site.description`, `site.baseurl`, the `categorias` collection definition, and the Jekyll `exclude:` list every later task assumes is already correct.

- [ ] **Step 1: Write `_config.yml`**

```yaml
title: "Datos de Ciudad"
description: "Directorio y wiki de datos de la ciudad de Medellín — Observatorio Distrital del Concejo de Medellín"
baseurl: "/datosdeciudad"
url: "https://acalvetelabouz-eng.github.io"
lang: es

collections:
  categorias:
    output: true
    permalink: /categorias/:path/

defaults:
  - scope:
      path: ""
      type: "categorias"
    values:
      layout: "categoria"
  - scope:
      path: ""
      type: "pages"
    values:
      layout: "default"

plugins:
  - jekyll-feed
  - jekyll-sitemap

exclude:
  - Gemfile
  - Gemfile.lock
  - scripts
  - vendor
  - node_modules
  - MANUAL-DE-IDENTIDAD-VISUAL-CON-ANEXOS.pdf
  - "Manual de submarca - Observatorio Distrital.pdf"
  - "Observatorio Polítcas Públicas CLAUDE"
  - docs
```

- [ ] **Step 2: Write `Gemfile`**

```ruby
source "https://rubygems.org"

gem "github-pages", group: :jekyll_plugins
gem "webrick"
```

- [ ] **Step 3: Create/extend `.gitignore`**

```
_site/
.jekyll-cache/
.bundle/
vendor/bundle/
.sass-cache/
```

- [ ] **Step 4: Install gems and do a first build**

Run:

```bash
bundle install
bundle exec jekyll build
```

Expected: build succeeds (it will produce an almost-empty `_site/` since there's no `index.md` yet — that's fine, we're only checking the toolchain works). No Ruby exceptions.

- [ ] **Step 5: Commit**

```bash
git add _config.yml Gemfile .gitignore Gemfile.lock
git commit -m "Scaffold Jekyll site config for datosdeciudad"
```

---

### Task 3: Brand CSS, logos, and base layout

**Files:**
- Create: `assets/css/main.css`
- Create: `assets/img/logo-color.png` (copy of repo-root `Logo Obervatorio Distrital-Color.png`)
- Create: `assets/img/logo-gris.png` (copy of repo-root `Logo Obervatorio Distrital-Gris.png`)
- Create: `_layouts/default.html`
- Create: `_includes/header.html`
- Create: `_includes/footer.html`

**Interfaces:**
- Produces: CSS custom properties (`--color-navy`, `--color-teal`, `--color-gold`, `--color-verde`, `--color-purpura`, `--color-azul`, `--color-naranja`, `--color-beige`, `--color-gris-oscuro`, `--color-gris`), the `default` layout every other page/layout extends, and `window.baseurl` (a JS global every script in `assets/js/main.js` relies on).

- [ ] **Step 1: Copy the logo files into `assets/img/`**

```bash
mkdir -p assets/img
cp "Logo Obervatorio Distrital-Color.png" assets/img/logo-color.png
cp "Logo Obervatorio Distrital-Gris.png" assets/img/logo-gris.png
```

- [ ] **Step 2: Write `assets/css/main.css`**

```css
:root {
  --color-navy: #061F33;
  --color-teal: #006679;
  --color-gold: #FFCA39;
  --color-verde: #00B57C;
  --color-purpura: #493289;
  --color-azul: #305B75;
  --color-naranja: #FF8442;
  --color-beige: #CEBA90;
  --color-gris-oscuro: #595859;
  --color-gris: #8B8B84;
  --font-principal: 'Montserrat', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
}

* { box-sizing: border-box; }

body {
  font-family: var(--font-principal);
  margin: 0;
  color: #1a1a1a;
  line-height: 1.6;
}

a { color: var(--color-teal); }

.site-header {
  background: var(--color-navy);
  color: #fff;
  position: sticky;
  top: 0;
  z-index: 10;
}

.site-header-inner {
  display: flex;
  align-items: center;
  gap: 24px;
  padding: 12px 24px;
  max-width: 1200px;
  margin: 0 auto;
  flex-wrap: wrap;
}

.site-logo img { height: 40px; display: block; }

.site-nav { display: flex; gap: 16px; margin-left: auto; flex-wrap: wrap; }
.site-nav a { color: #fff; text-decoration: none; font-weight: 500; font-size: 14px; }
.site-nav a:hover { color: var(--color-gold); }

.site-search { position: relative; }
.site-search input {
  padding: 8px 12px;
  border-radius: 999px;
  border: none;
  font-family: var(--font-principal);
  min-width: 200px;
}
#global-search-results {
  position: absolute;
  top: 110%;
  left: 0;
  right: 0;
  background: #fff;
  color: #1a1a1a;
  border-radius: 8px;
  box-shadow: 0 8px 24px rgba(0,0,0,.25);
  overflow: hidden;
}
#global-search-results a {
  display: block;
  padding: 8px 12px;
  text-decoration: none;
  color: #1a1a1a;
  font-size: 14px;
}
#global-search-results a:hover { background: #f0f0f0; }

.site-main { max-width: 1100px; margin: 0 auto; padding: 24px; }

.hero { text-align: center; padding: 48px 24px; }
.hero h1 { color: var(--color-navy); font-size: 2.4rem; margin-bottom: 8px; }

.categorias-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(240px, 1fr));
  gap: 20px;
  margin-top: 24px;
}
.categoria-card {
  display: block;
  border: 1px solid #e2e2e2;
  border-top: 6px solid var(--color-teal);
  border-radius: 12px;
  padding: 20px;
  text-decoration: none;
  color: #1a1a1a;
  transition: transform .15s, box-shadow .15s;
}
.categoria-card:hover { transform: translateY(-2px); box-shadow: 0 10px 24px rgba(0,0,0,.12); }
.categoria-card h2 { margin: 0 0 8px; font-size: 1.15rem; color: var(--color-navy); }
.categoria-card p { margin: 0; font-size: .92rem; color: #444; }

.categoria-tag {
  display: inline-block;
  padding: 4px 12px;
  border-radius: 999px;
  color: #fff;
  font-size: 12px;
  font-weight: 600;
  margin-bottom: 8px;
}

.fuentes-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(260px, 1fr));
  gap: 16px;
  margin-top: 16px;
}
.fuente-card {
  border: 1px solid #e2e2e2;
  border-top: 4px solid var(--categoria-color, var(--color-teal));
  border-radius: 12px;
  padding: 16px;
}
.fuente-card h3 { margin: 0 0 4px; font-size: 1rem; color: var(--color-navy); }
.fuente-card .fuente-org { color: #666; font-size: .85rem; margin: 0 0 8px; }
.fuente-meta { display: grid; grid-template-columns: auto 1fr; gap: 2px 8px; font-size: .82rem; margin: 8px 0; }
.fuente-meta dt { font-weight: 600; color: #444; }
.fuente-meta dd { margin: 0; }
.fuente-link { color: var(--color-teal); font-weight: 600; text-decoration: none; }
.fuente-link.disabled { color: var(--color-gris); }

.directorio-filtros { display: flex; gap: 12px; margin: 16px 0; flex-wrap: wrap; }
.directorio-filtros input, .directorio-filtros select {
  padding: 8px 12px; border: 1px solid #ccc; border-radius: 8px; font-family: var(--font-principal);
}
#directorio-tabla { width: 100%; border-collapse: collapse; }
#directorio-tabla th, #directorio-tabla td { text-align: left; padding: 10px; border-bottom: 1px solid #eee; font-size: .9rem; }
#directorio-tabla th { color: var(--color-navy); }

.site-footer {
  background: var(--color-navy);
  color: #cbd5e1;
  padding: 32px 24px;
  text-align: center;
  margin-top: 48px;
}
.site-footer .footer-logo { height: 32px; margin-bottom: 12px; opacity: .9; }
.site-footer p { max-width: 640px; margin: 4px auto; font-size: .85rem; }
```

- [ ] **Step 3: Write `_layouts/default.html`**

```html
<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{{ page.title | default: site.title }} · {{ site.title }}</title>
  <meta name="description" content="{{ page.description | default: site.description }}">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{{ '/assets/css/main.css' | relative_url }}">
</head>
<body>
  <script>window.baseurl = "{{ site.baseurl }}";</script>
  {% include header.html %}
  <main class="site-main">
    {{ content }}
  </main>
  {% include footer.html %}
  <script src="{{ '/assets/js/main.js' | relative_url }}"></script>
</body>
</html>
```

- [ ] **Step 4: Write `_includes/header.html`**

```html
<header class="site-header">
  <div class="site-header-inner">
    <a class="site-logo" href="{{ '/' | relative_url }}">
      <img src="{{ '/assets/img/logo-color.png' | relative_url }}" alt="Concejo Distrital de Medellín — Observatorio Distrital">
    </a>
    <nav class="site-nav">
      <a href="{{ '/' | relative_url }}">Inicio</a>
      <a href="{{ '/' | relative_url }}#categorias">Categorías</a>
      <a href="{{ '/directorio.html' | relative_url }}">Directorio de Fuentes</a>
      <a href="{{ '/produccion-academica/' | relative_url }}">Producción Académica</a>
      <a href="{{ '/acerca.html' | relative_url }}">Acerca del Observatorio</a>
    </nav>
    <div class="site-search">
      <input type="search" id="global-search" placeholder="Buscar en el sitio…" aria-label="Buscar en el sitio">
      <div id="global-search-results" hidden></div>
    </div>
  </div>
</header>
```

- [ ] **Step 5: Write `_includes/footer.html`**

```html
<footer class="site-footer">
  <img src="{{ '/assets/img/logo-gris.png' | relative_url }}" alt="Observatorio Distrital" class="footer-logo">
  <p>Observatorio Distrital del Concejo de Medellín. Este sitio no sustituye las fuentes oficiales: verifica siempre en la fuente primaria antes de citarla en un debate de control político.</p>
  <p class="footer-meta">Última publicación: {{ site.time | date: "%d de %B de %Y" }}</p>
</footer>
```

- [ ] **Step 6: Build and verify no errors**

Run: `bundle exec jekyll build`
Expected: exits 0, no Liquid errors (there are no pages using this layout yet, so this just checks the layout/include files parse).

- [ ] **Step 7: Commit**

```bash
git add assets/css/main.css assets/img/logo-color.png assets/img/logo-gris.png _layouts/default.html _includes/header.html _includes/footer.html
git commit -m "Add brand CSS, logos, and base layout"
```

---

### Task 4: Category layout, fuente-card include, and empty fuentes data file

**Files:**
- Create: `_layouts/categoria.html`
- Create: `_includes/fuente-card.html`
- Create: `_data/fuentes.yml` (starts as an empty array `[]`)
- Create: `_data/cruces_produccion_academica.yml` (starts as an empty object `{}` — Task 21 fills it in)

**Interfaces:**
- Consumes: CSS classes from Task 3 (`.categoria-tag`, `.fuentes-grid`, `.fuente-card`, `.fuente-meta`, `.fuente-link`).
- Produces: the `categoria` layout (front matter fields it expects on every `_categorias/*.md` file: `title`, `slug`, `color`, `resumen`, `orden`), and the `fuente-card.html` include contract (`include.fuente` must have `nombre`, `organizacion`, `que_ofrece`, `cobertura_temporal`, `periodicidad`, `formato`, `tipo`, `url`).

- [ ] **Step 1: Write `_data/fuentes.yml`**

```yaml
[]
```

- [ ] **Step 2: Write `_data/cruces_produccion_academica.yml`**

```yaml
{}
```

- [ ] **Step 3: Write `_includes/fuente-card.html`**

```html
<div class="fuente-card" data-tipo="{{ include.fuente.tipo }}">
  <h3>{{ include.fuente.nombre }}</h3>
  <p class="fuente-org">{{ include.fuente.organizacion }}</p>
  <p>{{ include.fuente.que_ofrece }}</p>
  <dl class="fuente-meta">
    <dt>Cobertura</dt><dd>{{ include.fuente.cobertura_temporal }}</dd>
    <dt>Periodicidad</dt><dd>{{ include.fuente.periodicidad }}</dd>
    <dt>Formato</dt><dd>{{ include.fuente.formato }}</dd>
  </dl>
  {% if include.fuente.url %}
    <a class="fuente-link" href="{{ include.fuente.url }}" target="_blank" rel="noopener">Ir a la fuente →</a>
  {% else %}
    <span class="fuente-link disabled">Acceso mediante solicitud</span>
  {% endif %}
</div>
```

- [ ] **Step 4: Write `_layouts/categoria.html`**

```html
---
layout: default
---
<article class="categoria" style="--categoria-color: {{ page.color }}">
  <header class="categoria-header">
    <span class="categoria-tag" style="background-color: {{ page.color }}">{{ page.title }}</span>
    <h1>{{ page.title }}</h1>
    <p class="categoria-resumen">{{ page.resumen }}</p>
  </header>

  <div class="categoria-body">
    {{ content }}
  </div>

  <section class="fuentes-relacionadas">
    <h2>Fuentes de datos</h2>
    <div class="fuentes-grid">
      {% assign fuentes_categoria = site.data.fuentes | where_exp: "f", "f.categorias contains page.slug" %}
      {% for fuente in fuentes_categoria %}
        {% include fuente-card.html fuente=fuente %}
      {% endfor %}
    </div>
  </section>

  {% assign cruces = site.data.cruces_produccion_academica[page.slug] %}
  {% if cruces and cruces.size > 0 %}
  <section class="estudios-relacionados">
    <h2>Estudios relacionados del Observatorio</h2>
    <p>Producción académica histórica del Observatorio de Políticas Públicas sobre este tema:</p>
    <ul>
      {% for cat_original in cruces %}
        <li><a href="{{ '/produccion-academica/' | relative_url }}?categoria={{ cat_original | url_encode }}">{{ cat_original }}</a></li>
      {% endfor %}
    </ul>
  </section>
  {% endif %}
</article>
```

- [ ] **Step 5: Build and verify no errors**

Run: `bundle exec jekyll build`
Expected: exits 0 (still no `_categorias/*.md` files yet, so nothing exercises this layout — this step only checks the Liquid syntax is valid).

- [ ] **Step 6: Commit**

```bash
git add _layouts/categoria.html _includes/fuente-card.html _data/fuentes.yml _data/cruces_produccion_academica.yml
git commit -m "Add category layout, fuente-card include, and empty data files"
```

---

### Task 5: Link-checker script

**Files:**
- Create: `scripts/check_links.py`

**Interfaces:**
- Produces: `python scripts/check_links.py <path-to-yml> <url-field-name>` — exit code 0 if every URL responds with a successful status, exit code 1 (with a printed list) otherwise. Every category task (9–19) and the archive tasks (20, 21) rely on this exact CLI contract.

- [ ] **Step 1: Write `scripts/check_links.py`**

```python
#!/usr/bin/env python3
"""Verifica que las URLs de un archivo _data/*.yml respondan con un status HTTP exitoso.

Uso:
    python scripts/check_links.py _data/fuentes.yml url
    python scripts/check_links.py _data/produccion_academica.yml drive_url
"""
import sys
import yaml
import requests


def check_urls(path, url_field, timeout=10):
    with open(path, encoding="utf-8") as f:
        data = yaml.safe_load(f) or []

    broken = []
    for entry in data:
        url = entry.get(url_field)
        if not url:
            continue
        label = entry.get("id", entry.get("nombre", "?"))
        try:
            resp = requests.head(url, allow_redirects=True, timeout=timeout)
            if resp.status_code >= 400:
                resp = requests.get(url, allow_redirects=True, timeout=timeout)
            if resp.status_code >= 400:
                broken.append((label, url, resp.status_code))
        except requests.RequestException as exc:
            broken.append((label, url, str(exc)))
    return data, broken


def main():
    if len(sys.argv) < 3:
        print("Uso: python scripts/check_links.py <archivo.yml> <campo_url>")
        sys.exit(2)

    path, url_field = sys.argv[1], sys.argv[2]
    data, broken = check_urls(path, url_field)

    checked = sum(1 for e in data if e.get(url_field))
    print(f"Revisados {checked} enlaces en {path} (campo '{url_field}').")

    if broken:
        print(f"{len(broken)} enlace(s) con problemas:")
        for label, url, status in broken:
            print(f"  - [{label}] {url} -> {status}")
        sys.exit(1)

    print("Todos los enlaces respondieron correctamente.")


if __name__ == "__main__":
    main()
```

- [ ] **Step 2: Verify it runs cleanly against the still-empty fuentes file**

Run: `python scripts/check_links.py _data/fuentes.yml url`
Expected: `Revisados 0 enlaces en _data/fuentes.yml (campo 'url').` and `Todos los enlaces respondieron correctamente.`, exit code 0.

- [ ] **Step 3: Verify it correctly detects a broken URL**

Run:

```bash
python -c "
import yaml
with open('_data/fuentes.yml', 'w', encoding='utf-8') as f:
    yaml.dump([{'id': 'test', 'nombre': 'Test', 'url': 'https://this-domain-does-not-exist-12345.example'}], f, allow_unicode=True)
"
python scripts/check_links.py _data/fuentes.yml url
```

Expected: exit code 1, prints one broken entry for `[test]`.

- [ ] **Step 4: Restore the empty fuentes file**

```bash
python -c "
import yaml
with open('_data/fuentes.yml', 'w', encoding='utf-8') as f:
    yaml.dump([], f)
"
```

- [ ] **Step 5: Commit**

```bash
git add scripts/check_links.py
git commit -m "Add link-checker script for source/archive YAML data"
```

---

### Task 6: Home page

**Files:**
- Create: `index.md`

**Interfaces:**
- Consumes: `site.categorias` (populated starting in Task 9), each entry's `title`, `url`, `color`, `resumen`, `orden` front matter fields (contract defined in Task 4).

- [ ] **Step 1: Write `index.md`**

```markdown
---
layout: default
title: Inicio
---
<section class="hero">
  <h1>Datos de Ciudad</h1>
  <p>Observatorio Distrital del Concejo de Medellín — dónde encontrar información oficial, académica e histórica sobre Medellín, para el trabajo de control político.</p>
</section>

<section id="categorias">
  <h2 style="text-align:center;">Categorías</h2>
  <div class="categorias-grid">
    {% assign categorias_ordenadas = site.categorias | sort: "orden" %}
    {% for cat in categorias_ordenadas %}
      <a class="categoria-card" href="{{ cat.url | relative_url }}" style="border-top-color: {{ cat.color }}">
        <h2>{{ cat.title }}</h2>
        <p>{{ cat.resumen }}</p>
      </a>
    {% endfor %}
  </div>
</section>
```

- [ ] **Step 2: Build and verify**

Run: `bundle exec jekyll build`
Expected: exits 0. `_site/index.html` exists (the grid will render empty until Task 9+ add category files — that's expected at this point).

- [ ] **Step 3: Commit**

```bash
git add index.md
git commit -m "Add home page with category grid"
```

---

### Task 7: Directorio de Fuentes page + filter JS

**Files:**
- Create: `directorio.md`
- Create: `assets/js/main.js`

**Interfaces:**
- Consumes: `site.data.fuentes` (schema from Task 4), `site.categorias` for the category `<select>`.
- Produces: `assets/js/main.js`'s directorio-filter block, which Task 8 appends to (global search) — do not overwrite this file in Task 8, only add to it.

- [ ] **Step 1: Write `directorio.md`**

```markdown
---
layout: default
title: Directorio de Fuentes
---
<h1>Directorio de Fuentes</h1>
<p>Todas las fuentes de datos citadas en el sitio, en una sola tabla. Usa los filtros para encontrar una fuente por categoría o por tipo.</p>

<div class="directorio-filtros">
  <input type="search" id="directorio-search" placeholder="Buscar fuente…">
  <select id="filtro-categoria">
    <option value="">Todas las categorías</option>
    {% assign categorias_ordenadas = site.categorias | sort: "orden" %}
    {% for cat in categorias_ordenadas %}
      <option value="{{ cat.slug }}">{{ cat.title }}</option>
    {% endfor %}
  </select>
  <select id="filtro-tipo">
    <option value="">Todos los tipos</option>
    <option value="oficial">Oficial gubernamental</option>
    <option value="academica">Académica</option>
    <option value="veeduria">Veeduría ciudadana</option>
    <option value="internacional">Internacional</option>
  </select>
</div>

<table id="directorio-tabla">
  <thead>
    <tr><th>Fuente</th><th>Organización</th><th>Categorías</th><th>Tipo</th><th>Periodicidad</th><th>Enlace</th></tr>
  </thead>
  <tbody>
    {% for fuente in site.data.fuentes %}
    <tr data-tipo="{{ fuente.tipo }}" data-categorias="{{ fuente.categorias | join: ',' }}" data-nombre="{{ fuente.nombre | downcase }}">
      <td>{{ fuente.nombre }}</td>
      <td>{{ fuente.organizacion }}</td>
      <td>{{ fuente.categorias | join: ', ' }}</td>
      <td>{{ fuente.tipo }}</td>
      <td>{{ fuente.periodicidad }}</td>
      <td>
        {% if fuente.url %}<a href="{{ fuente.url }}" target="_blank" rel="noopener">Ir →</a>{% else %}Acceso por solicitud{% endif %}
      </td>
    </tr>
    {% endfor %}
  </tbody>
</table>
```

- [ ] **Step 2: Write `assets/js/main.js`**

```javascript
document.addEventListener('DOMContentLoaded', function () {
  var searchInput = document.getElementById('directorio-search');
  var catSelect = document.getElementById('filtro-categoria');
  var tipoSelect = document.getElementById('filtro-tipo');
  var rows = document.querySelectorAll('#directorio-tabla tbody tr');

  function applyDirectorioFilters() {
    if (!rows.length) return;
    var q = (searchInput && searchInput.value || '').toLowerCase();
    var cat = (catSelect && catSelect.value) || '';
    var tipo = (tipoSelect && tipoSelect.value) || '';
    rows.forEach(function (row) {
      var matchesText = !q || row.dataset.nombre.indexOf(q) !== -1;
      var matchesCat = !cat || row.dataset.categorias.split(',').indexOf(cat) !== -1;
      var matchesTipo = !tipo || row.dataset.tipo === tipo;
      row.style.display = (matchesText && matchesCat && matchesTipo) ? '' : 'none';
    });
  }

  [searchInput, catSelect, tipoSelect].forEach(function (el) {
    if (el) el.addEventListener('input', applyDirectorioFilters);
  });
});
```

- [ ] **Step 3: Build and verify**

Run: `bundle exec jekyll build`
Expected: exits 0, `_site/directorio.html` exists.

- [ ] **Step 4: Manual browser check**

Run: `bundle exec jekyll serve` and open `http://127.0.0.1:4000/datosdeciudad/directorio.html`.
Expected: page loads, table is empty (no fuentes yet), filters don't error in the browser console.

- [ ] **Step 5: Commit**

```bash
git add directorio.md assets/js/main.js
git commit -m "Add Directorio de Fuentes page with client-side filters"
```

---

### Task 8: Global search

**Files:**
- Create: `search-index.json`
- Modify: `assets/js/main.js` (append, do not remove the Task 7 code)

**Interfaces:**
- Consumes: `site.categorias` (`title`, `url`, `content`), `window.baseurl` (Task 3).
- Produces: `GET {baseurl}/search-index.json` → `[{titulo, url, contenido}, ...]`, consumed only by the search block appended in this task.

- [ ] **Step 1: Write `search-index.json`**

```
---
layout: null
permalink: /search-index.json
---
[
  {% for cat in site.categorias %}
  {
    "titulo": {{ cat.title | jsonify }},
    "url": {{ cat.url | relative_url | jsonify }},
    "contenido": {{ cat.content | strip_html | truncate: 500 | jsonify }}
  }{% unless forloop.last %},{% endunless %}
  {% endfor %}
]
```

- [ ] **Step 2: Append the search block to `assets/js/main.js`**

```javascript

(function () {
  var input = document.getElementById('global-search');
  var results = document.getElementById('global-search-results');
  if (!input || !results) return;

  var index = null;
  fetch((window.baseurl || '') + '/search-index.json')
    .then(function (r) { return r.json(); })
    .then(function (data) { index = data; })
    .catch(function () { index = []; });

  input.addEventListener('input', function () {
    if (!index) return;
    var q = input.value.trim().toLowerCase();
    results.innerHTML = '';
    if (!q) { results.hidden = true; return; }
    var matches = index.filter(function (item) {
      return item.titulo.toLowerCase().indexOf(q) !== -1 || item.contenido.toLowerCase().indexOf(q) !== -1;
    }).slice(0, 8);
    results.hidden = matches.length === 0;
    matches.forEach(function (item) {
      var a = document.createElement('a');
      a.href = item.url;
      a.textContent = item.titulo;
      results.appendChild(a);
    });
  });
})();
```

- [ ] **Step 3: Build and verify the JSON is well-formed**

Run:

```bash
bundle exec jekyll build
python -c "import json; json.load(open('_site/datosdeciudad/search-index.json', encoding='utf-8')); print('valid JSON')"
```

Expected: prints `valid JSON` (adjust the path if `baseurl` changes where Jekyll writes it — it will be under `_site/<baseurl>/search-index.json` since `baseurl: /datosdeciudad` is set).

- [ ] **Step 4: Commit**

```bash
git add search-index.json assets/js/main.js
git commit -m "Add client-side global search over category articles"
```

---

### Task 9: Categoría — Demografía y población (`demografia-poblacion`)

**Files:**
- Create: `_categorias/demografia-poblacion.md`
- Modify: `_data/fuentes.yml` (append entries tagged `demografia-poblacion`)
- Create (conditional): `assets/data/charts/demografia-poblacion.json` — only if a reliable historical population series is found

**Interfaces:**
- Consumes: `categoria` layout (Task 4), `fuente-card.html` (Task 4).
- Produces: `_data/fuentes.yml` entries consumed by `directorio.md` (Task 7) and by this page.

- [ ] **Step 1: WebSearch for real sources**

Search starting points (confirm each result is a real, currently-reachable page before using it — do not guess URLs):
- "DANE proyecciones de población Medellín 2024"
- "Planeación Municipal Medellín perfil demográfico comunas"
- "Medellín Cómo Vamos informe calidad de vida demografía"

- [ ] **Step 2: Append fuentes.yml entries**

For each confirmed source, append an object to the `_data/fuentes.yml` array using this schema (values below are the shape/example — replace with what you actually found):

```yaml
- id: dane-proyecciones-poblacion
  nombre: "Proyecciones de población de Medellín"
  organizacion: "DANE"
  tipo: oficial
  url: "https://www.dane.gov.co/..."
  que_ofrece: "Población total y por grupos de edad/sexo, proyectada anualmente a partir del censo."
  cobertura_temporal: "2018–2035 (con base en el Censo 2018)"
  periodicidad: "Actualización anual"
  formato: "Portal web / hojas de datos descargables"
  categorias: ["demografia-poblacion"]
```

- [ ] **Step 3: Write `_categorias/demografia-poblacion.md`**

```markdown
---
title: "Demografía y población"
slug: demografia-poblacion
color: "#305B75"
resumen: "Cuántos somos, cómo crece y envejece la población de Medellín, y cómo se distribuye por comuna."
orden: 1
---

## Qué se sabe

<!-- Redactar 2-4 párrafos citando las fuentes agregadas arriba: tamaño de la población
     actual, tendencia histórica (crecimiento/estancamiento), estructura por edad,
     y distribución territorial por comuna, siempre con la fuente y el año del dato. -->

## Cómo se mide

<!-- Explicar brevemente censo vs. proyecciones vs. encuestas, y por qué pueden no coincidir
     entre fuentes (metodologías distintas). -->
```

- [ ] **Step 4 (conditional): Historical chart**

If a reliable multi-year population series was found, create `assets/data/charts/demografia-poblacion.json`:

```json
{
  "labels": ["2005", "2018", "2024"],
  "valores": [0, 0, 0],
  "fuente": "DANE, Censo 2018 y proyecciones oficiales"
}
```

(Replace the `valores` placeholders with the real figures found in Step 1 before moving on — do not leave zeros in the committed file.)

Then append this to the end of `_categorias/demografia-poblacion.md`:

```html
<canvas id="chart-demografia-poblacion" height="220"></canvas>
<script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.4/dist/chart.umd.min.js"></script>
<script>
fetch("{{ '/assets/data/charts/demografia-poblacion.json' | relative_url }}")
  .then(function (r) { return r.json(); })
  .then(function (d) {
    new Chart(document.getElementById('chart-demografia-poblacion'), {
      type: 'line',
      data: { labels: d.labels, datasets: [{ label: 'Serie histórica', data: d.valores, borderColor: '#006679', backgroundColor: 'rgba(0,102,121,0.15)', fill: true }] },
      options: { plugins: { subtitle: { display: true, text: 'Fuente: ' + d.fuente } } }
    });
  });
</script>
```

- [ ] **Step 5: Build and verify the page exists**

Run:

```bash
bundle exec jekyll build
test -f _site/datosdeciudad/categorias/demografia-poblacion/index.html && echo "OK: page built"
```

- [ ] **Step 6: Check links**

Run: `python scripts/check_links.py _data/fuentes.yml url`
Expected: exit code 0, no broken links.

- [ ] **Step 7: Commit**

```bash
git add _categorias/demografia-poblacion.md _data/fuentes.yml assets/data/charts/demografia-poblacion.json
git commit -m "Add Demografía y población category with sourced content"
```

---

### Task 10: Categoría — Economía y empleo (`economia-empleo`)

**Files:**
- Create: `_categorias/economia-empleo.md`
- Modify: `_data/fuentes.yml` (append entries tagged `economia-empleo`)
- Create (conditional): `assets/data/charts/economia-empleo.json`

**Interfaces:** same contract as Task 9.

- [ ] **Step 1: WebSearch for real sources**

- "DANE GEIH Medellín tasa de desempleo mercado laboral"
- "Cámara de Comercio de Medellín informes economía y competitividad"
- "Medellín Cómo Vamos informe empleo Medellín"

- [ ] **Step 2: Append fuentes.yml entries** (same schema as Task 9 Step 2, `categorias: ["economia-empleo"]`)

- [ ] **Step 3: Write `_categorias/economia-empleo.md`**

```markdown
---
title: "Economía y empleo"
slug: economia-empleo
color: "#FF8442"
resumen: "Qué tan grande es la economía de la ciudad, cuánto empleo genera y qué tan formal es."
orden: 2
---

## Qué se sabe

<!-- Redactar citando las fuentes: tasa de desempleo/ocupación actual e histórica,
     tamaño del PIB o valor agregado municipal si hay dato disponible, informalidad laboral. -->

## Cómo se mide

<!-- GEIH (DANE) vs. registros administrativos vs. encuestas de percepción — diferencias metodológicas. -->
```

- [ ] **Step 4 (conditional): Historical chart** — same pattern as Task 9 Step 4, filename `economia-empleo.json`, canvas id `chart-economia-empleo`.

- [ ] **Step 5: Build and verify**

```bash
bundle exec jekyll build
test -f _site/datosdeciudad/categorias/economia-empleo/index.html && echo "OK: page built"
```

- [ ] **Step 6: Check links**

Run: `python scripts/check_links.py _data/fuentes.yml url`

- [ ] **Step 7: Commit**

```bash
git add _categorias/economia-empleo.md _data/fuentes.yml
git commit -m "Add Economía y empleo category with sourced content"
```

---

### Task 11: Categoría — Presupuesto y hacienda pública (`presupuesto-hacienda`)

**Files:**
- Create: `_categorias/presupuesto-hacienda.md`
- Modify: `_data/fuentes.yml` (append entries tagged `presupuesto-hacienda`)
- Create (conditional): `assets/data/charts/presupuesto-hacienda.json`

- [ ] **Step 1: WebSearch for real sources**

- "Secretaría de Hacienda Medellín presupuesto ejecución sitio oficial"
- "Concejo de Medellín portal de transparencia presupuesto"
- "Contraloría General de Medellín informes presupuesto"

- [ ] **Step 2: Append fuentes.yml entries** (`categorias: ["presupuesto-hacienda"]`)

- [ ] **Step 3: Write `_categorias/presupuesto-hacienda.md`**

```markdown
---
title: "Presupuesto y hacienda pública"
slug: presupuesto-hacienda
color: "#CEBA90"
resumen: "De dónde vienen los recursos del Distrito y en qué se están invirtiendo."
orden: 3
---

## Qué se sabe

<!-- Citar: tamaño del presupuesto vigente, composición (ingresos propios/transferencias/deuda),
     ejecución presupuestal reciente, con año y fuente de cada cifra. -->

## Cómo se mide

<!-- Diferencia entre presupuesto aprobado, presupuesto modificado y presupuesto ejecutado;
     por qué el Concejo hace seguimiento a los tres. -->
```

- [ ] **Step 4 (conditional): Historical chart** — filename `presupuesto-hacienda.json`, canvas id `chart-presupuesto-hacienda`.

- [ ] **Step 5: Build and verify**

```bash
bundle exec jekyll build
test -f _site/datosdeciudad/categorias/presupuesto-hacienda/index.html && echo "OK: page built"
```

- [ ] **Step 6: Check links** — `python scripts/check_links.py _data/fuentes.yml url`

- [ ] **Step 7: Commit**

```bash
git add _categorias/presupuesto-hacienda.md _data/fuentes.yml
git commit -m "Add Presupuesto y hacienda pública category with sourced content"
```

---

### Task 12: Categoría — Seguridad y convivencia (`seguridad-convivencia`)

**Files:**
- Create: `_categorias/seguridad-convivencia.md`
- Modify: `_data/fuentes.yml` (append entries tagged `seguridad-convivencia`)
- Create (conditional): `assets/data/charts/seguridad-convivencia.json`

- [ ] **Step 1: WebSearch for real sources**

- "Secretaría de Seguridad y Convivencia Medellín SISC estadísticas"
- "Medicina Legal Colombia forensis homicidios Medellín"
- "Instituto de Estudios Regionales INER seguridad Medellín"

- [ ] **Step 2: Append fuentes.yml entries** (`categorias: ["seguridad-convivencia"]`)

- [ ] **Step 3: Write `_categorias/seguridad-convivencia.md`**

```markdown
---
title: "Seguridad y convivencia"
slug: seguridad-convivencia
color: "#493289"
resumen: "Homicidios, hurtos, percepción de seguridad y cómo se mide la convivencia en la ciudad."
orden: 4
---

## Qué se sabe

<!-- Citar: tasa de homicidios reciente e histórica, principales delitos de impacto,
     percepción ciudadana de seguridad (encuestas), siempre con fuente y año. -->

## Cómo se mide

<!-- Diferencia entre cifras de Policía/SISC (registros administrativos) y Medicina Legal
     (dictámenes forenses) — por qué a veces no coinciden exactamente. -->
```

- [ ] **Step 4 (conditional): Historical chart** — filename `seguridad-convivencia.json`, canvas id `chart-seguridad-convivencia` (a homicide-rate series is a strong, usually available candidate here).

- [ ] **Step 5: Build and verify**

```bash
bundle exec jekyll build
test -f _site/datosdeciudad/categorias/seguridad-convivencia/index.html && echo "OK: page built"
```

- [ ] **Step 6: Check links** — `python scripts/check_links.py _data/fuentes.yml url`

- [ ] **Step 7: Commit**

```bash
git add _categorias/seguridad-convivencia.md _data/fuentes.yml
git commit -m "Add Seguridad y convivencia category with sourced content"
```

---

### Task 13: Categoría — Movilidad y transporte (`movilidad-transporte`)

**Files:**
- Create: `_categorias/movilidad-transporte.md`
- Modify: `_data/fuentes.yml` (append entries tagged `movilidad-transporte`)
- Create (conditional): `assets/data/charts/movilidad-transporte.json`

- [ ] **Step 1: WebSearch for real sources**

- "Secretaría de Movilidad de Medellín estadísticas siniestralidad"
- "Área Metropolitana del Valle de Aburrá encuesta origen destino movilidad"
- "Metro de Medellín informes de gestión pasajeros movilizados"

- [ ] **Step 2: Append fuentes.yml entries** (`categorias: ["movilidad-transporte"]`)

- [ ] **Step 3: Write `_categorias/movilidad-transporte.md`**

```markdown
---
title: "Movilidad y transporte"
slug: movilidad-transporte
color: "#006679"
resumen: "Cómo se mueve la ciudad: sistema integrado de transporte, accidentalidad y malla vial."
orden: 5
---

## Qué se sabe

<!-- Citar: reparto modal (encuesta origen-destino), pasajeros movilizados en el sistema
     integrado, siniestralidad vial reciente, siempre con fuente y año. -->

## Cómo se mide

<!-- Encuesta de origen-destino (periodicidad plurianual) vs. registros operativos
     mensuales del Metro/AMVA — qué mide cada una. -->
```

- [ ] **Step 4 (conditional): Historical chart** — filename `movilidad-transporte.json`, canvas id `chart-movilidad-transporte`.

- [ ] **Step 5: Build and verify**

```bash
bundle exec jekyll build
test -f _site/datosdeciudad/categorias/movilidad-transporte/index.html && echo "OK: page built"
```

- [ ] **Step 6: Check links** — `python scripts/check_links.py _data/fuentes.yml url`

- [ ] **Step 7: Commit**

```bash
git add _categorias/movilidad-transporte.md _data/fuentes.yml
git commit -m "Add Movilidad y transporte category with sourced content"
```

---

### Task 14: Categoría — Salud (`salud`)

**Files:**
- Create: `_categorias/salud.md`
- Modify: `_data/fuentes.yml` (append entries tagged `salud`)
- Create (conditional): `assets/data/charts/salud.json`

- [ ] **Step 1: WebSearch for real sources**

- "Secretaría de Salud de Medellín indicadores salud pública"
- "SIVIGILA Instituto Nacional de Salud Medellín"
- "DANE estadísticas vitales nacimientos defunciones Medellín"

- [ ] **Step 2: Append fuentes.yml entries** (`categorias: ["salud"]`)

- [ ] **Step 3: Write `_categorias/salud.md`**

```markdown
---
title: "Salud"
slug: salud
color: "#00B57C"
resumen: "Cobertura en salud, enfermedades de reporte obligatorio y mortalidad."
orden: 6
---

## Qué se sabe

<!-- Citar: cobertura de aseguramiento en salud, principales causas de mortalidad,
     eventos de reporte obligatorio relevantes para Medellín, siempre con fuente y año. -->

## Cómo se mide

<!-- SIVIGILA (vigilancia epidemiológica, semanal) vs. estadísticas vitales del DANE
     (registros civiles, con rezago de publicación mayor). -->
```

- [ ] **Step 4 (conditional): Historical chart** — filename `salud.json`, canvas id `chart-salud`.

- [ ] **Step 5: Build and verify**

```bash
bundle exec jekyll build
test -f _site/datosdeciudad/categorias/salud/index.html && echo "OK: page built"
```

- [ ] **Step 6: Check links** — `python scripts/check_links.py _data/fuentes.yml url`

- [ ] **Step 7: Commit**

```bash
git add _categorias/salud.md _data/fuentes.yml
git commit -m "Add Salud category with sourced content"
```

---

### Task 15: Categoría — Educación (`educacion`)

**Files:**
- Create: `_categorias/educacion.md`
- Modify: `_data/fuentes.yml` (append entries tagged `educacion`)
- Create (conditional): `assets/data/charts/educacion.json`

- [ ] **Step 1: WebSearch for real sources**

- "Secretaría de Educación de Medellín estadísticas matrícula SIMAT"
- "ICFES resultados Saber 11 Medellín"
- "Medellín Cómo Vamos informe educación"

- [ ] **Step 2: Append fuentes.yml entries** (`categorias: ["educacion"]`)

- [ ] **Step 3: Write `_categorias/educacion.md`**

```markdown
---
title: "Educación"
slug: educacion
color: "#8B8B84"
resumen: "Cobertura educativa, calidad (pruebas Saber) y deserción escolar."
orden: 7
---

## Qué se sabe

<!-- Citar: matrícula oficial/no oficial reciente, resultados Saber 11 de Medellín frente
     al promedio nacional, tasa de deserción, siempre con fuente y año. -->

## Cómo se mide

<!-- SIMAT (registro administrativo de matrícula) vs. ICFES (pruebas estandarizadas) —
     qué mide cada uno y con qué periodicidad se publica. -->
```

- [ ] **Step 4 (conditional): Historical chart** — filename `educacion.json`, canvas id `chart-educacion`.

- [ ] **Step 5: Build and verify**

```bash
bundle exec jekyll build
test -f _site/datosdeciudad/categorias/educacion/index.html && echo "OK: page built"
```

- [ ] **Step 6: Check links** — `python scripts/check_links.py _data/fuentes.yml url`

- [ ] **Step 7: Commit**

```bash
git add _categorias/educacion.md _data/fuentes.yml
git commit -m "Add Educación category with sourced content"
```

---

### Task 16: Categoría — Medio ambiente (`medio-ambiente`)

**Files:**
- Create: `_categorias/medio-ambiente.md`
- Modify: `_data/fuentes.yml` (append entries tagged `medio-ambiente`)
- Create (conditional): `assets/data/charts/medio-ambiente.json`

- [ ] **Step 1: WebSearch for real sources**

- "SIATA calidad del aire Medellín datos abiertos"
- "Área Metropolitana del Valle de Aburrá informes calidad del aire"
- "Secretaría de Medio Ambiente Medellín indicadores ambientales"

- [ ] **Step 2: Append fuentes.yml entries** (`categorias: ["medio-ambiente"]`)

- [ ] **Step 3: Write `_categorias/medio-ambiente.md`**

```markdown
---
title: "Medio ambiente"
slug: medio-ambiente
color: "#4F9B7A"
resumen: "Calidad del aire, cobertura arbórea y gestión ambiental metropolitana."
orden: 8
---

## Qué se sabe

<!-- Citar: niveles recientes de PM2.5/PM10 y episodios de contingencia ambiental,
     cobertura arbórea o de áreas protegidas si hay dato, siempre con fuente y año. -->

## Cómo se mide

<!-- Red SIATA de monitoreo de calidad del aire (datos casi en tiempo real) vs. informes
     anuales de gestión ambiental — distinta granularidad temporal. -->
```

- [ ] **Step 4 (conditional): Historical chart** — filename `medio-ambiente.json`, canvas id `chart-medio-ambiente`.

- [ ] **Step 5: Build and verify**

```bash
bundle exec jekyll build
test -f _site/datosdeciudad/categorias/medio-ambiente/index.html && echo "OK: page built"
```

- [ ] **Step 6: Check links** — `python scripts/check_links.py _data/fuentes.yml url`

- [ ] **Step 7: Commit**

```bash
git add _categorias/medio-ambiente.md _data/fuentes.yml
git commit -m "Add Medio ambiente category with sourced content"
```

---

### Task 17: Categoría — Ordenamiento territorial / POT (`pot-ordenamiento-territorial`)

**Files:**
- Create: `_categorias/pot-ordenamiento-territorial.md`
- Modify: `_data/fuentes.yml` (append entries tagged `pot-ordenamiento-territorial`)
- Create (conditional): `assets/data/charts/pot-ordenamiento-territorial.json`

- [ ] **Step 1: WebSearch for real sources**

- "Departamento Administrativo de Planeación Medellín POT seguimiento"
- "Geoportal Medellín MapGDB Catastro"
- "Concejo de Medellín Observatorio Distrital seguimiento POT"

- [ ] **Step 2: Append fuentes.yml entries** (`categorias: ["pot-ordenamiento-territorial"]`)

- [ ] **Step 3: Write `_categorias/pot-ordenamiento-territorial.md`**

```markdown
---
title: "Ordenamiento territorial (POT)"
slug: pot-ordenamiento-territorial
color: "#595859"
resumen: "Cómo está ordenado el territorio: usos del suelo, tratamientos urbanísticos y seguimiento al POT."
orden: 9
---

## Qué se sabe

<!-- Citar: vigencia y estado de avance del POT actual, avance de sus programas de
     ejecución de corto plazo si hay reporte reciente, siempre con fuente y año. -->

## Cómo se mide

<!-- Programa de Ejecución del POT (metas de corto/mediano/largo plazo) vs. licencias de
     construcción efectivamente otorgadas — por qué el Concejo hace seguimiento a ambos. -->
```

- [ ] **Step 4 (conditional): Historical chart** — filename `pot-ordenamiento-territorial.json`, canvas id `chart-pot-ordenamiento-territorial`.

- [ ] **Step 5: Build and verify**

```bash
bundle exec jekyll build
test -f _site/datosdeciudad/categorias/pot-ordenamiento-territorial/index.html && echo "OK: page built"
```

- [ ] **Step 6: Check links** — `python scripts/check_links.py _data/fuentes.yml url`

- [ ] **Step 7: Commit**

```bash
git add _categorias/pot-ordenamiento-territorial.md _data/fuentes.yml
git commit -m "Add Ordenamiento territorial (POT) category with sourced content"
```

---

### Task 18: Categoría — Servicios públicos (`servicios-publicos`)

**Files:**
- Create: `_categorias/servicios-publicos.md`
- Modify: `_data/fuentes.yml` (append entries tagged `servicios-publicos`)
- Create (conditional): `assets/data/charts/servicios-publicos.json`

- [ ] **Step 1: WebSearch for real sources**

- "EPM informe de gestión cobertura servicios públicos Medellín"
- "Superintendencia de Servicios Públicos Domiciliarios SUI Medellín"

- [ ] **Step 2: Append fuentes.yml entries** (`categorias: ["servicios-publicos"]`)

- [ ] **Step 3: Write `_categorias/servicios-publicos.md`**

```markdown
---
title: "Servicios públicos"
slug: servicios-publicos
color: "#6E8FA3"
resumen: "Cobertura y tarifas de energía, acueducto, gas y aseo."
orden: 10
---

## Qué se sabe

<!-- Citar: cobertura de acueducto/energía/gas en la ciudad, evolución reciente de tarifas
     si hay dato público, siempre con fuente y año. -->

## Cómo se mide

<!-- Informes de gestión de EPM vs. el Sistema Único de Información (SUI) de la
     Superservicios — qué reporta cada uno. -->
```

- [ ] **Step 4 (conditional): Historical chart** — filename `servicios-publicos.json`, canvas id `chart-servicios-publicos`.

- [ ] **Step 5: Build and verify**

```bash
bundle exec jekyll build
test -f _site/datosdeciudad/categorias/servicios-publicos/index.html && echo "OK: page built"
```

- [ ] **Step 6: Check links** — `python scripts/check_links.py _data/fuentes.yml url`

- [ ] **Step 7: Commit**

```bash
git add _categorias/servicios-publicos.md _data/fuentes.yml
git commit -m "Add Servicios públicos category with sourced content"
```

---

### Task 19: Categoría — Vivienda (`vivienda`)

**Files:**
- Create: `_categorias/vivienda.md`
- Modify: `_data/fuentes.yml` (append entries tagged `vivienda`)
- Create (conditional): `assets/data/charts/vivienda.json`

- [ ] **Step 1: WebSearch for real sources**

- "ISVIMED indicadores vivienda Medellín"
- "DANE déficit habitacional Medellín"
- "Camacol Antioquia informes de vivienda"

- [ ] **Step 2: Append fuentes.yml entries** (`categorias: ["vivienda"]`)

- [ ] **Step 3: Write `_categorias/vivienda.md`**

```markdown
---
title: "Vivienda"
slug: vivienda
color: "#C77B4A"
resumen: "Déficit habitacional, vivienda de interés social y mercado inmobiliario."
orden: 11
---

## Qué se sabe

<!-- Citar: déficit habitacional cuantitativo/cualitativo más reciente, unidades de
     vivienda de interés social entregadas, siempre con fuente y año. -->

## Cómo se mide

<!-- Déficit habitacional del DANE (basado en censo/encuestas) vs. reportes de gestión de
     ISVIMED sobre proyectos entregados — por qué no son la misma cifra. -->
```

- [ ] **Step 4 (conditional): Historical chart** — filename `vivienda.json`, canvas id `chart-vivienda`.

- [ ] **Step 5: Build and verify**

```bash
bundle exec jekyll build
test -f _site/datosdeciudad/categorias/vivienda/index.html && echo "OK: page built"
```

- [ ] **Step 6: Check links** — `python scripts/check_links.py _data/fuentes.yml url`

- [ ] **Step 7: Commit**

```bash
git add _categorias/vivienda.md _data/fuentes.yml
git commit -m "Add Vivienda category with sourced content"
```

---

### Task 20: xlsx → YAML conversion for the academic archive

**Files:**
- Create: `scripts/xlsx_to_yaml.py`
- Create: `_data/produccion_academica.yml` (generated output)

**Interfaces:**
- Consumes: `Observatorio Polítcas Públicas CLAUDE/Repositorio Documentos Observatorio.xlsx`, sheet `Repositorio`, columns in this exact order (confirmed by inspection): `ID, Título, Descripción, Categoría(s) / Etiquetas, Categoría principal, Tipo de documento, Año, ¿Duplicado en varias carpetas?, ¿Requiere OCR?, Estado, Tamaño (MB), Nombre de archivo, Ubicación(es), Nota, Enlace en Google Drive`.
- Produces: `_data/produccion_academica.yml`, a list of 114 objects with keys `id, titulo, descripcion, categorias (list), categoria_principal, tipo, anio, estado, nombre_archivo, nota, drive_url` — consumed by Task 21 (listing page) and Task 22 (detail page).

- [ ] **Step 1: Write `scripts/xlsx_to_yaml.py`**

```python
#!/usr/bin/env python3
"""Convierte 'Repositorio Documentos Observatorio.xlsx' (hoja 'Repositorio')
en _data/produccion_academica.yml, preservando las categorías originales del archivo.
"""
import openpyxl
import yaml

SRC = "Observatorio Polítcas Públicas CLAUDE/Repositorio Documentos Observatorio.xlsx"
DST = "_data/produccion_academica.yml"


def main():
    wb = openpyxl.load_workbook(SRC, data_only=True)
    ws = wb["Repositorio"]

    docs = []
    for row in ws.iter_rows(min_row=2, values_only=True):
        (doc_id, titulo, descripcion, categorias_raw, categoria_principal,
         tipo, anio, duplicado, requiere_ocr, estado, tamano_mb,
         nombre_archivo, ubicaciones, nota, drive_url) = row

        if doc_id is None:
            continue

        categorias = [c.strip() for c in (categorias_raw or "").split(",") if c.strip()]

        docs.append({
            "id": int(doc_id),
            "titulo": titulo,
            "descripcion": descripcion or "",
            "categorias": categorias,
            "categoria_principal": categoria_principal,
            "tipo": tipo,
            "anio": int(anio) if anio else None,
            "estado": estado,
            "nombre_archivo": nombre_archivo,
            "nota": nota or "",
            "drive_url": drive_url or "",
        })

    with open(DST, "w", encoding="utf-8") as f:
        yaml.dump(docs, f, allow_unicode=True, sort_keys=False, width=1000)

    print(f"Escritos {len(docs)} documentos en {DST}")


if __name__ == "__main__":
    main()
```

- [ ] **Step 2: Run it**

Run: `python scripts/xlsx_to_yaml.py`
Expected: prints `Escritos 114 documentos en _data/produccion_academica.yml`.

- [ ] **Step 3: Verify the output**

Run:

```bash
python -c "
import yaml
docs = yaml.safe_load(open('_data/produccion_academica.yml', encoding='utf-8'))
assert len(docs) == 114, f'expected 114, got {len(docs)}'
first = next(d for d in docs if d['id'] == 1)
assert 'cultura ciudadana' in first['titulo'].lower(), first['titulo']
assert first['drive_url'].startswith('https://drive.google.com/')
print('OK: 114 docs, spot check passed')
"
```

Expected: prints `OK: 114 docs, spot check passed`.

- [ ] **Step 4: Check the Drive links resolve**

Run: `python scripts/check_links.py _data/produccion_academica.yml drive_url`
Expected: exit code 0. (Note: this only confirms the URL responds — it does **not** confirm sharing permissions are set to "anyone with the link." That check is manual and is called out again in Task 25.)

- [ ] **Step 5: Commit**

```bash
git add scripts/xlsx_to_yaml.py _data/produccion_academica.yml
git commit -m "Generate produccion_academica.yml from the Observatorio archive xlsx"
```

---

### Task 21: Producción Académica listing page + cross-link data

**Files:**
- Create: `produccion-academica/index.md`
- Modify: `_data/cruces_produccion_academica.yml` (fill in real mapping, replacing the empty `{}` from Task 4)

**Interfaces:**
- Consumes: `_data/produccion_academica.yml` (Task 20).
- Produces: fills the `cruces_produccion_academica` data the `categoria.html` layout (Task 4) already reads — no layout changes needed, this task only adds data.

- [ ] **Step 1: Write `_data/cruces_produccion_academica.yml`**

```yaml
demografia-poblacion: []
economia-empleo: ["Empleo y Emprendimiento"]
presupuesto-hacienda: ["Presupuesto Municipal", "Presupuesto Participativo", "Presupuesto Participativo 2"]
seguridad-convivencia: ["Seguridad y Convivencia Ciudadana"]
movilidad-transporte: ["Movilidad"]
salud: []
educacion: ["Educación"]
medio-ambiente: ["Medio ambiente y sostenibilidad"]
pot-ordenamiento-territorial: ["POT", "Planeación y Renovación Urbana"]
servicios-publicos: ["Entes descentralizados"]
vivienda: ["Vivienda y Hábitat"]
```

- [ ] **Step 2: Write `produccion-academica/index.md`**

```markdown
---
layout: default
title: Producción Académica del Observatorio
permalink: /produccion-academica/
---
<h1>Producción Académica del Observatorio</h1>
<p>114 estudios e informes producidos por el antiguo Observatorio de Políticas Públicas del Concejo de Medellín (predecesor del actual Observatorio Distrital) entre 2004 y 2024, organizados por sus categorías originales. También puedes explorar
<a href="{{ '/produccion-academica/red/' | relative_url }}">la red interactiva de documentos</a>.</p>

{% assign docs_por_categoria = site.data.produccion_academica | group_by: "categoria_principal" | sort: "name" %}
{% for grupo in docs_por_categoria %}
<section class="pa-categoria" id="{{ grupo.name | slugify }}">
  <h2>{{ grupo.name }} <span class="pa-count">({{ grupo.items | size }})</span></h2>
  <ul class="pa-lista">
    {% assign items_ordenados = grupo.items | sort: "anio" | reverse %}
    {% for doc in items_ordenados %}
    <li>
      <a href="{{ '/produccion-academica/documento.html' | relative_url }}?id={{ doc.id }}">{{ doc.titulo }}</a>
      {% if doc.anio %}<span class="pa-anio">({{ doc.anio }})</span>{% endif %}
      {% if doc.estado != "Disponible" %}<span class="pa-estado">— {{ doc.estado }}</span>{% endif %}
    </li>
    {% endfor %}
  </ul>
</section>
{% endfor %}
```

- [ ] **Step 3: Add minimal CSS for the listing (append to `assets/css/main.css`)**

```css
.pa-categoria { margin-bottom: 32px; }
.pa-categoria h2 { color: var(--color-navy); }
.pa-count { color: #888; font-weight: 400; font-size: .9rem; }
.pa-lista { list-style: none; padding: 0; }
.pa-lista li { padding: 6px 0; border-bottom: 1px solid #eee; }
.pa-anio { color: #888; font-size: .85rem; }
.pa-estado { color: var(--color-naranja); font-size: .85rem; }
```

- [ ] **Step 4: Build and verify**

Run:

```bash
bundle exec jekyll build
test -f _site/datosdeciudad/produccion-academica/index.html && echo "OK: page built"
```

- [ ] **Step 5: Manual browser check**

Run `bundle exec jekyll serve`, open `http://127.0.0.1:4000/datosdeciudad/produccion-academica/`.
Expected: 16 category sections render, each with a document count matching the Resumen sheet counts (e.g. "Planes de Desarrollo Municipal (39)"), and clicking a title link navigates to `documento.html?id=<n>` (Task 22 builds that target page next — a 404/blank page here is expected until then).

- [ ] **Step 6: Commit**

```bash
git add produccion-academica/index.md _data/cruces_produccion_academica.yml assets/css/main.css
git commit -m "Add Producción Académica listing page with cross-links to new categories"
```

---

### Task 22: Producción Académica document detail page (client-rendered)

**Files:**
- Create: `produccion-academica/documento.html`
- Create: `produccion-academica/produccion-academica.json` (Jekyll-generated JSON of the full archive, `layout: null`)

**Interfaces:**
- Consumes: `GET {baseurl}/produccion-academica/produccion-academica.json` → the full `_data/produccion_academica.yml` array as JSON.
- Produces: `produccion-academica/documento.html?id=N` renders that single document's fields.

- [ ] **Step 1: Write `produccion-academica/produccion-academica.json`**

```
---
layout: null
permalink: /produccion-academica/produccion-academica.json
---
{{ site.data.produccion_academica | jsonify }}
```

- [ ] **Step 2: Write `produccion-academica/documento.html`**

```html
---
layout: default
title: Documento — Producción Académica
permalink: /produccion-academica/documento.html
---
<div id="documento-detalle">Cargando…</div>

<script>
(function () {
  var params = new URLSearchParams(window.location.search);
  var id = parseInt(params.get('id'), 10);
  var container = document.getElementById('documento-detalle');

  fetch((window.baseurl || '') + '/produccion-academica/produccion-academica.json')
    .then(function (r) { return r.json(); })
    .then(function (docs) {
      var doc = docs.find(function (d) { return d.id === id; });
      if (!doc) {
        container.textContent = 'Documento no encontrado.';
        return;
      }
      var estadoOk = doc.estado === 'Disponible';
      container.innerHTML =
        '<p class="kicker">' + doc.categoria_principal + '</p>' +
        '<h1>' + doc.titulo + '</h1>' +
        '<p class="pa-meta">' + doc.tipo + (doc.anio ? ' · ' + doc.anio : '') + ' · ' + doc.estado + '</p>' +
        '<p>' + (doc.descripcion || '').replace(/\n/g, '<br>') + '</p>' +
        '<p><strong>Categorías:</strong> ' + doc.categorias.join(', ') + '</p>' +
        (doc.nota ? '<p class="pa-nota"><strong>Nota:</strong> ' + doc.nota + '</p>' : '') +
        (estadoOk && doc.drive_url
          ? '<a class="drive-btn" href="' + doc.drive_url + '" target="_blank" rel="noopener">Ver en Google Drive</a>'
          : '<p class="pa-nota"><strong>Informe no disponible.</strong></p>');
    })
    .catch(function () {
      container.textContent = 'No se pudo cargar el documento.';
    });
})();
</script>
```

- [ ] **Step 3: Add minimal CSS (append to `assets/css/main.css`)**

```css
#documento-detalle .kicker { text-transform: uppercase; letter-spacing: .08em; color: var(--color-teal); font-size: .8rem; font-weight: 700; }
#documento-detalle .pa-meta { color: #666; }
#documento-detalle .pa-nota { background: #fdf3e0; border: 1px solid #f0d9a0; padding: 10px 14px; border-radius: 8px; }
#documento-detalle .drive-btn {
  display: inline-block; background: var(--color-teal); color: #fff; text-decoration: none;
  padding: 10px 18px; border-radius: 8px; font-weight: 600; margin-top: 12px;
}
```

- [ ] **Step 4: Build and verify the JSON + page**

Run:

```bash
bundle exec jekyll build
python -c "import json; d = json.load(open('_site/datosdeciudad/produccion-academica/produccion-academica.json', encoding='utf-8')); assert len(d) == 114; print('OK: 114 docs in JSON')"
test -f _site/datosdeciudad/produccion-academica/documento.html && echo "OK: page built"
```

- [ ] **Step 5: Manual browser check**

Run `bundle exec jekyll serve`, open `http://127.0.0.1:4000/datosdeciudad/produccion-academica/documento.html?id=1`.
Expected: renders "Gestión pública de la cultura ciudadana en Medellín (2019)" with description, categories, and a working "Ver en Google Drive" button.

- [ ] **Step 6: Commit**

```bash
git add produccion-academica/documento.html produccion-academica/produccion-academica.json assets/css/main.css
git commit -m "Add client-rendered document detail page for the academic archive"
```

---

### Task 23: Migrate and restyle "Red de Documentos"

**Files:**
- Create: `produccion-academica/red/index.html` (copy of `Observatorio Polítcas Públicas CLAUDE/Red de Documentos - Observatorio.html`, edited)

**Interfaces:** none new — this is a self-contained page, linked from `produccion-academica/index.md` (Task 21) and the header nav already links to `/produccion-academica/` which links onward to this page.

- [ ] **Step 1: Copy the original file into the new location**

```bash
mkdir -p produccion-academica/red
cp "Observatorio Polítcas Públicas CLAUDE/Red de Documentos - Observatorio.html" produccion-academica/red/index.html
```

- [ ] **Step 2: Add Jekyll front matter so the site's `baseurl` doesn't break internal links**

Open `produccion-academica/red/index.html` and insert this front matter as the very first lines (before `<!DOCTYPE html>`):

```
---
layout: null
permalink: /produccion-academica/red/
---
```

- [ ] **Step 3: Restyle the CSS custom properties to the institutional palette**

In the `:root { ... }` block near the top of the file, replace these exact values (leave every other line in `:root` untouched):

| Variable | Old value | New value |
|---|---|---|
| `--bg-0` | `#05060d` | `#04121f` |
| `--bg-1` | `#0a0e1f` | `#0a2a3d` |
| `--panel-bg` | `#0d1226ee` | `#0a2438ee` |
| `--panel-border` | `#2a3466` | `#0f4a5c` |
| `--accent` | `#7dd3fc` | `#FFCA39` |

Leave `--warn`, `--bad`, `--good` (the status colors used for document state badges) unchanged — they carry meaning (missing/error/available) independent of brand identity.

Also find the `.drive-btn` rule (linear-gradient background) and replace:

```css
background: linear-gradient(135deg, #2563eb, #1d4ed8);
```

with:

```css
background: linear-gradient(135deg, #006679, #04424d);
```

- [ ] **Step 4: Build and verify**

Run:

```bash
bundle exec jekyll build
test -f _site/datosdeciudad/produccion-academica/red/index.html && echo "OK: page built"
```

- [ ] **Step 5: Manual browser check**

Run `bundle exec jekyll serve`, open `http://127.0.0.1:4000/datosdeciudad/produccion-academica/red/`.
Expected: the force-directed graph renders with a navy background and gold accent (search bar, legend highlights, node highlight color), search/legend/side-panel interactions still work exactly as before restyling, and the "Ver en Google Drive" button in the side panel now uses the teal gradient instead of blue.

- [ ] **Step 6: Commit**

```bash
git add produccion-academica/red/index.html
git commit -m "Migrate and restyle Red de Documentos visualization to institutional palette"
```

---

### Task 24: Acerca del Observatorio page

**Files:**
- Create: `acerca.md`

- [ ] **Step 1: Write `acerca.md`**

```markdown
---
layout: default
title: Acerca del Observatorio
---
<h1>Acerca del Observatorio Distrital</h1>

<p>El Observatorio Distrital es el equipo técnico del Concejo de Medellín encargado de producir y
facilitar información de ciudad para apoyar la labor de control político de los concejales y sus
equipos. Este sitio reúne, en un solo lugar, dónde encontrar datos oficiales, académicos y
ciudadanos sobre Medellín — históricos y actuales — y el archivo de la producción académica del
antiguo Observatorio de Políticas Públicas, su predecesor.</p>

<h2>Cómo usar este sitio</h2>
<ul>
  <li><strong>Categorías</strong> — artículos temáticos que explican qué se sabe de cada tema y de dónde sale ese conocimiento.</li>
  <li><strong>Directorio de Fuentes</strong> — todas las fuentes citadas, en una tabla filtrable.</li>
  <li><strong>Producción Académica</strong> — 114 estudios históricos del Observatorio de Políticas Públicas (2004–2024), incluida una red interactiva de documentos.</li>
</ul>

<p><strong>Importante:</strong> este sitio no sustituye las fuentes oficiales. Antes de citar
cualquier cifra en un debate de control político, verifica el dato directamente en la fuente
primaria enlazada — las fuentes pueden actualizar sus cifras o cambiar su metodología.</p>
```

- [ ] **Step 2: Build and verify**

Run:

```bash
bundle exec jekyll build
test -f _site/datosdeciudad/acerca.html && echo "OK: page built"
```

- [ ] **Step 3: Commit**

```bash
git add acerca.md
git commit -m "Add Acerca del Observatorio page"
```

---

### Task 25: Full-site verification and deployment guide

**Files:** none created — verification only, plus a short deployment note appended to the spec.

- [ ] **Step 1: Full clean build**

```bash
rm -rf _site .jekyll-cache
bundle exec jekyll build
```

Expected: exits 0, no warnings about missing layouts/includes.

- [ ] **Step 2: Verify every expected page exists**

```bash
for path in \
  "index.html" \
  "directorio.html" \
  "acerca.html" \
  "produccion-academica/index.html" \
  "produccion-academica/documento.html" \
  "produccion-academica/red/index.html" \
  "categorias/demografia-poblacion/index.html" \
  "categorias/economia-empleo/index.html" \
  "categorias/presupuesto-hacienda/index.html" \
  "categorias/seguridad-convivencia/index.html" \
  "categorias/movilidad-transporte/index.html" \
  "categorias/salud/index.html" \
  "categorias/educacion/index.html" \
  "categorias/medio-ambiente/index.html" \
  "categorias/pot-ordenamiento-territorial/index.html" \
  "categorias/servicios-publicos/index.html" \
  "categorias/vivienda/index.html"; do
  test -f "_site/datosdeciudad/$path" && echo "OK  $path" || echo "MISSING  $path"
done
```

Expected: every line prints `OK`.

- [ ] **Step 3: Full link check across both data files**

```bash
python scripts/check_links.py _data/fuentes.yml url
python scripts/check_links.py _data/produccion_academica.yml drive_url
```

Expected: both exit code 0.

- [ ] **Step 4: Manual browser pass (desktop + mobile)**

Run `bundle exec jekyll serve`. In a browser:
1. Open the home page, confirm all 11 category cards render with distinct colors and link correctly.
2. Open one category page, confirm the fuentes grid renders and at least one "Estudios relacionados del Observatorio" box appears (e.g. on `movilidad-transporte`).
3. Open the Directorio de Fuentes page, type in the search box and toggle both selects, confirm rows filter live.
4. Type a query into the header search box on any page, confirm suggestions appear and clicking one navigates correctly.
5. Open Producción Académica, confirm 16 category sections with correct counts, click into 2–3 documents, confirm the detail page and the Drive button work.
6. Open the Red de Documentos page, confirm the navy/gold restyle and that search/legend/panel interactions still work.
7. Resize the browser to a mobile width (or use devtools device mode) and repeat a quick pass of steps 1–3.

- [ ] **Step 5: Append a deployment note to the spec**

Add this line to the end of `docs/superpowers/specs/2026-07-22-medellin-data-wiki-design.md`:

```markdown

## Nota de despliegue (post-implementación)

Antes de anunciar el sitio como público:
1. En GitHub → Settings → Pages del repo `datosdeciudad`, confirmar que "Source" apunta a la rama `main`/`master` (build nativo de Jekyll, sin Actions).
2. Verificar manualmente, en Google Drive, que los 114 enlaces de `_data/produccion_academica.yml` tengan permiso "Cualquier persona con el enlace puede ver" — este script no puede comprobar permisos, solo que la URL responde.
```

- [ ] **Step 6: Commit**

```bash
git add docs/superpowers/specs/2026-07-22-medellin-data-wiki-design.md
git commit -m "Verify full site build and add deployment notes"
```

---

## Self-Review Notes

- **Spec coverage:** directorio de fuentes → Tasks 4, 7; wiki de artículos por categoría → Tasks 9–19; producción académica (listado + detalle + cruces) → Tasks 20–22; red de documentos restyled → Task 23; búsqueda global → Task 8; visualizaciones condicionales → Step 4 of each category task; verificación de enlaces y aviso de permisos de Drive → Tasks 5, 20, 25; Acerca del Observatorio → Task 24. No spec section is without a task.
- **Placeholder scan:** category article bodies use HTML comments (`<!-- ... -->`) as writing prompts for content that is genuinely discovered via WebSearch during that task's Step 1 — this is not a deferred "TODO," it's the actual deliverable of that task's research step, filled in before the task's commit.
- **Type/interface consistency:** every category task uses the identical `_data/fuentes.yml` entry schema introduced in Task 9 Step 2; every category front matter has the same four keys (`slug`, `color`, `resumen`, `orden`) the `categoria.html` layout (Task 4) reads; `produccion_academica.yml`'s field names (`id`, `titulo`, `categoria_principal`, `categorias`, `anio`, `estado`, `drive_url`) are used identically by Task 21 (listing) and Task 22 (detail) — no renamed fields between tasks.

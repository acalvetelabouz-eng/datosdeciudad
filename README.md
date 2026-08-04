# Datos de Ciudad — Observatorio Distrital del Concejo de Medellín

Sitio estático (Jekyll, GitHub Pages) que reúne, en un solo lugar, dónde encontrar información
oficial, académica y ciudadana sobre Medellín — histórica y actual — para apoyar la labor de
control político del Concejo de Medellín.

**Sitio en vivo:** https://acalvetelabouz-eng.github.io/datosdeciudad/

## Qué hay en el sitio

El sitio tiene tres partes:

1. **Directorio de Fuentes + 11 artículos de categoría** — Demografía y población, Economía y
   empleo, Presupuesto y hacienda pública, Seguridad y convivencia, Movilidad y transporte,
   Salud, Educación, Medio ambiente, Ordenamiento territorial (POT), Servicios públicos y
   Vivienda. Cada artículo explica qué se sabe sobre ese tema y cita sus fuentes (61 fuentes en
   total: DANE, Alcaldía de Medellín, AMVA, Medellín Cómo Vamos, Cámara de Comercio, etc.), con
   la organización, qué ofrece, cobertura temporal y periodicidad de cada una. El Directorio de
   Fuentes (`/directorio.html`) las lista todas juntas en una tabla filtrable.
2. **Producción Académica** — un archivo navegable de 114 estudios e informes (2004–2024) del
   antiguo Observatorio de Políticas Públicas del Concejo de Medellín, predecesor del actual
   Observatorio Distrital, convertido desde un catálogo en Excel. Incluye un listado agrupado por
   sus 16 categorías originales y una página de detalle por documento con enlace a Google Drive.
3. **Red de Conocimiento** (`/produccion-academica/red/`) — una visualización interactiva que
   conecta los 114 documentos, las 61 fuentes de datos y ~29 categorías (las 11 nuevas del sitio
   más las del archivo histórico) por tema compartido. Se puede ver en 3D (rotar/zoom con el
   mouse) o en 2D, con búsqueda, leyenda por categoría y clic para navegar a cada documento o
   fuente.

Todo el sitio es estático: sin backend, sin base de datos, sin build de GitHub Actions —
Jekyll lo construye de forma nativa en GitHub Pages.

## Estructura del repositorio

```
_categorias/                 11 artículos de categoría (colección de Jekyll)
_data/
  fuentes.yml                 fuente única de verdad de las 61 fuentes de datos
  produccion_academica.yml    los 114 documentos del archivo histórico (generado, ver scripts/)
  categorias_archivo.yml      colores de las categorías originales del archivo histórico
  cruces_produccion_academica.yml   categoría nueva → categorías del archivo relacionadas
_includes/, _layouts/         plantillas compartidas (header, footer, layout de categoría)
assets/
  css/main.css                 estilos del sitio (paleta institucional)
  js/main.js                   búsqueda global + filtros del Directorio
  img/                         logos (copiados de los archivos en la raíz del repo)
  data/charts/                 series históricas para las gráficas de algunas categorías
produccion-academica/
  index.md                     listado del archivo histórico
  documento.html                página de detalle de documento (renderizada del lado del cliente)
  red/index.html               visualización 2D/3D "Red de Conocimiento"
  *.json                       endpoints JSON generados por Jekyll en build time
scripts/
  check_links.py               verifica que las URLs de _data/*.yml respondan
  xlsx_to_yaml.py               convierte el Excel del archivo histórico a produccion_academica.yml
docs/superpowers/
  specs/, plans/                documentos de diseño y planes de implementación de cada entrega
Observatorio Polítcas Públicas CLAUDE/   archivo histórico original (Excel + PDFs), no se publica
*.pdf, Logo *.png              manuales de identidad visual y logos institucionales (referencia)
```

## Cómo correr el sitio localmente

Requiere Ruby 3.3+ y Python 3.

```bash
bundle install
bundle exec jekyll serve
```

Abre `http://127.0.0.1:4000/datosdeciudad/`.

## Cómo actualizar contenido

### Agregar o editar una fuente de datos

Edita `_data/fuentes.yml` y agrega/modifica una entrada con este esquema:

```yaml
- id: identificador-unico
  nombre: "Nombre de la fuente"
  organizacion: "Organización que la publica"
  tipo: oficial   # oficial | academica | veeduria | internacional
  url: "https://..."
  que_ofrece: "Qué datos ofrece esta fuente"
  cobertura_temporal: "Desde cuándo hay datos"
  periodicidad: "Cada cuánto se actualiza"
  formato: "Portal web / PDF / Excel / API / etc."
  categorias: ["slug-de-la-categoria"]   # una o más de las 11 categorías
```

Aparecerá automáticamente en el artículo de esa categoría y en el Directorio de Fuentes.

### Editar un artículo de categoría

Cada archivo en `_categorias/` es Markdown normal con un front matter (`title`, `slug`, `color`,
`resumen`, `orden`) — edítalo como cualquier página de Jekyll. Las fuentes que cita se calculan
solas a partir de `_data/fuentes.yml`, no hace falta enlazarlas a mano.

### Actualizar el archivo histórico de Producción Académica

Si cambia `Observatorio Polítcas Públicas CLAUDE/Repositorio Documentos Observatorio.xlsx`,
regenera `_data/produccion_academica.yml`:

```bash
python scripts/xlsx_to_yaml.py
```

Si aparece una categoría nueva en ese Excel, agrégale un color en `_data/categorias_archivo.yml`
(el script `check_links.py`/el build fallarán con enlaces huérfanos si falta).

### Verificar que todos los enlaces sigan vivos

```bash
python scripts/check_links.py _data/fuentes.yml url
python scripts/check_links.py _data/produccion_academica.yml drive_url
```

## Paleta y marca

Colores institucionales (Concejo de Medellín / Observatorio Distrital), definidos en
`assets/css/main.css`:

| Color | Hex |
|---|---|
| Navy (Observatorio) | `#061F33` |
| Teal (Pantone 315) | `#006679` |
| Dorado | `#FFCA39` |
| Verde (Pantone 3405) | `#00B57C` |
| Púrpura (Pantone Violet C) | `#493289` |
| Azul (Pantone 302) | `#305B75` |
| Naranja (Pantone 1505) | `#FF8442` |
| Beige (Pantone 467) | `#CEBA90` |
| Gris oscuro (Pantone 426) | `#595859` |
| Gris (Pantone 416) | `#8B8B84` |

Los manuales completos (`MANUAL-DE-IDENTIDAD-VISUAL-CON-ANEXOS.pdf` y
`Manual de submarca - Observatorio Distrital.pdf`) y los logos oficiales están en la raíz del
repositorio como referencia; no se publican en el sitio construido.

## Despliegue

El sitio se publica automáticamente desde la rama `master` vía GitHub Pages (Settings → Pages →
Source: rama `master`, carpeta raíz). No requiere GitHub Actions.

**Antes de anunciar cambios como públicos**, verifica manualmente en Google Drive que los enlaces
de `_data/produccion_academica.yml` (columna `drive_url`) tengan permiso "Cualquier persona con el
enlace puede ver" — `check_links.py` solo confirma que la URL responde, no que sea accesible para
cualquier visitante.

## Advertencia de contenido

Este sitio no sustituye las fuentes oficiales. Antes de citar cualquier cifra en un debate de
control político, verifica el dato directamente en la fuente primaria enlazada — las fuentes
pueden actualizar sus cifras o cambiar su metodología.

## Historial de diseño

Cada entrega de este sitio tiene su documento de diseño (spec) y su plan de implementación en
`docs/superpowers/specs/` y `docs/superpowers/plans/`, con el razonamiento detrás de las
decisiones técnicas y de contenido.

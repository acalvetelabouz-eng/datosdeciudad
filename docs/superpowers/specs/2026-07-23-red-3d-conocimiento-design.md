# Diseño: Red de Conocimiento en 3D (reemplaza la Red de Documentos 2D)

**Fecha:** 2026-07-23
**Repositorio:** https://github.com/acalvetelabouz-eng/datosdeciudad (rama de trabajo: `mejoras-sitio`)

## Contexto y propósito

Sobre el sitio "Datos de Ciudad" ya en producción (fusionado a `master` vía el PR #1), el usuario pidió
una vista interactiva "al estilo de una red neuronal en 3D" que conecte los documentos y los datos que
se citan y relacionan en el sitio, y que permita navegar a esos documentos desde la propia
visualización.

La página existente `produccion-academica/red/index.html` ya es una visualización de grafo (2D, canvas,
force-directed) de los 114 documentos del archivo histórico, restyled a la paleta institucional en una
entrega anterior. Este diseño la **reemplaza** por una versión en 3D que además de los documentos
incorpora las fuentes de datos del Directorio y las categorías como nodos centrales — ampliando el
alcance de "documentos y datos... relacionados" más allá de lo que la versión 2D ya cubría.

## Alcance

### Modelo de datos del grafo

No existen citas explícitas documento→fuente específica en los datos actuales (ningún documento del
archivo académico referencia un id concreto de `_data/fuentes.yml`). Para no inventar relaciones que no
existen, la conexión entre documentos y fuentes se hace **a través de categorías compartidas**, el mismo
principio que ya usa la visualización 2D para conectar documentos entre sí.

Tres tipos de nodo:

1. **Documentos** (114) — de `_data/produccion_academica.yml`. Color según su categoría original
   (`categoria_principal`).
2. **Fuentes de datos** (61) — de `_data/fuentes.yml`. Color según su categoría nueva (la primera de su
   lista `categorias`).
3. **Categorías** (~27 nodos "hub") — la unión de las 11 categorías nuevas del sitio y las ~16-18
   categorías originales del archivo histórico. Nodos más grandes, color dorado institucional, para que
   se lean visualmente como los ejes centrales del grafo.

Aristas:

- **Documento — Categoría**: una arista por cada valor en el campo `categorias` (multi-tag) del
  documento.
- **Fuente — Categoría**: una arista por cada valor en el campo `categorias` de la fuente.
- **Categoría — Categoría**: usando el mapeo ya existente en `_data/cruces_produccion_academica.yml`
  (categoría nueva → lista de categorías originales relacionadas), para que el grafo tenga una columna
  vertebral real en vez de ser dos conjuntos de nodos desconectados entre sí.

Tamaño esperado: ~202 nodos, ~400-450 aristas — dentro del rango cómodo para un grafo de fuerza en 3D
renderizado en el navegador sin necesidad de optimización especial (LOD, clustering, etc.).

### Fuera de alcance

- Inventar relaciones documento↔fuente específicas que no están en los datos.
- Migrar los datos de fuentes/documentos a un formato distinto — se siguen leyendo de los mismos
  `_data/*.yml` ya existentes.
- Cambiar el modelo de datos de `_data/fuentes.yml` o `_data/produccion_academica.yml`.

## Arquitectura técnica

- **Librería**: [`3d-force-graph`](https://github.com/vasturiano/3d-force-graph) (construida sobre
  three.js), cargada vía CDN — mismo patrón ya usado en el sitio para Chart.js (sin paso de build, sin
  plugins de Jekyll no soportados por GitHub Pages).
- **Datos**: nueva página Jekyll `produccion-academica/red-datos.json` (`layout: null`), que ensambla en
  build time, vía Liquid, los tres tipos de nodo y las tres clases de arista descritas arriba, en el
  formato `{ nodes: [...], links: [...] }` que espera `3d-force-graph`.
- **Página**: `produccion-academica/red/index.html` se **reescribe por completo** (reemplaza el archivo
  migrado en la entrega anterior), con front matter `layout: null` y `permalink: /produccion-academica/red/`
  sin cambios respecto a la versión actual.
- **Fallback sin WebGL**: si la librería no puede inicializar un contexto WebGL, se muestra un mensaje
  claro con enlaces al Directorio de Fuentes y al listado de Producción Académica como alternativa — no
  se deja una pantalla en blanco.

## Diseño visual

- Fondo navy institucional (`#061F33`), consistente con el resto del sitio.
- Nodos de categoría: dorado (`#FFCA39`), tamaño mayor — actúan como "hubs" visuales.
- Nodos de documento y de fuente: coloreados según su categoría (reutilizando los colores ya asignados
  por categoría en el sitio).
- Aristas con partículas animadas (`linkDirectionalParticles` de la librería) fluyendo entre nodos, para
  el efecto "red neuronal".

## Interacción

- Rotar / hacer zoom / desplazar la cámara con el mouse (comportamiento incluido en la librería).
- **Clic en nodo de documento** → navega a `produccion-academica/documento.html?id={id}`.
- **Clic en nodo de fuente** → navega a `directorio.html`.
- **Clic en nodo de categoría**: si es una de las 11 categorías nuevas del sitio, navega a
  `/categorias/{slug}/`; si es una categoría exclusiva del archivo histórico (sin página propia), navega
  a `/produccion-academica/#{slug-de-la-categoria}` (el anchor que ya genera el listado existente).
- **Búsqueda**: barra de texto que busca por título de documento, nombre de fuente, o nombre de
  categoría, y centra la cámara sobre el nodo encontrado.
- **Leyenda** por categoría con conteos, click para atenuar/resaltar esa categoría (mismo patrón que la
  versión 2D).
- **Panel lateral** de detalle al hacer clic en un nodo: para documentos, los mismos campos que ya
  muestra la página de detalle (título, tipo, año, estado, descripción, categorías, botón a Drive); para
  fuentes, nombre/organización/qué ofrece/enlace; para categorías, nombre y conteos de documentos y
  fuentes relacionados.
- **Chip de estadísticas**: número de documentos, fuentes y categorías.

## Manejo de errores / casos borde

- Documento o fuente sin categorías (no debería ocurrir, pero si sucede, el nodo queda sin arista hacia
  ningún hub — se muestra igual, simplemente aislado).
- Categoría del archivo histórico sin página propia en el sitio nuevo → su nodo, al hacer clic, lleva al
  anchor correspondiente en el listado de Producción Académica en lugar de una página de categoría que
  no existe.
- Navegador sin soporte WebGL → mensaje de fallback con enlaces alternativos, no pantalla en blanco.

## Pruebas / verificación

- Build de Jekyll sin errores.
- Validación del JSON generado: conteo de nodos (114 + 61 + ~27) y de aristas coincide con lo esperado
  según los datos reales de `_data/fuentes.yml`, `_data/produccion_academica.yml` y
  `_data/cruces_produccion_academica.yml`.
- Verificación en navegador real (no solo curl, dado que esta es una funcionalidad intensiva en
  JavaScript): el grafo renderiza, la cámara rota/hace zoom, la búsqueda encuentra y centra un nodo, el
  clic en un nodo de documento/fuente/categoría navega al destino correcto, la leyenda y el chip de
  estadísticas muestran los conteos correctos.

## Plan de entrega

1. Generar `produccion-academica/red-datos.json` ensamblando los tres tipos de nodo y las tres clases de
   arista desde los `_data/*.yml` existentes.
2. Reescribir `produccion-academica/red/index.html` usando `3d-force-graph` vía CDN, consumiendo ese JSON,
   con el estilo visual y las interacciones descritas arriba.
3. Verificación: build, validación del JSON, y pasada completa en navegador real.

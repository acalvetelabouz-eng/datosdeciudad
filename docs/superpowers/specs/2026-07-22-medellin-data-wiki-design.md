# Diseño: Sitio "Datos de Ciudad" — Observatorio Distrital del Concejo de Medellín

**Fecha:** 2026-07-22
**Repositorio destino:** https://github.com/acalvetelabouz-eng/datosdeciudad
**URL final:** https://acalvetelabouz-eng.github.io/datosdeciudad/

## Contexto y propósito

Un concejal cuyo equipo es relativamente nuevo pidió apoyo al Observatorio Distrital del
Concejo de Medellín para tener, en un solo lugar, información de ciudad (histórica y
presente) necesaria para el desempeño de sus labores de control político.

El sitio combina tres cosas:

1. **Directorio de fuentes**: por cada tema de ciudad, qué fuentes oficiales/académicas/
   ciudadanas existen, qué datos ofrece cada una, desde cuándo y con qué periodicidad.
2. **Wiki de artículos**: contenido explicativo tipo Wikipedia sobre cada tema, citando
   esas fuentes como respaldo — no solo una lista de enlaces sueltos.
3. **Producción académica del Observatorio**: un archivo navegable de los 114 estudios e
   informes que el antiguo Observatorio de Políticas Públicas del Concejo de Medellín
   (predecesor del actual Observatorio Distrital) produjo entre 2004 y 2024, incluyendo
   una visualización de red interactiva ya construida sobre esos documentos.

### Insumo adicional: carpeta "Observatorio Polítcas Públicas CLAUDE"

Dentro del proyecto (`Observatorio Polítcas Públicas CLAUDE/`) hay un archivo histórico ya
catalogado por un trabajo previo:

- **`Repositorio Documentos Observatorio.xlsx`**: 114 documentos únicos (de 141 archivos
  físicos, tras eliminar duplicados exactos por hash MD5). Columnas: ID, Título,
  Descripción, Categoría(s)/Etiquetas, Categoría principal, Tipo de documento, Año,
  ¿Duplicado en varias carpetas?, ¿Requiere OCR?, Estado, Tamaño (MB), Nombre de archivo,
  Ubicación(es), Nota, Enlace en Google Drive. Incluye hojas de Resumen (conteos por
  categoría/tipo/estado) y Metodología.
- **`Red de Documentos - Observatorio.html`**: visualización de grafo interactiva ya
  funcional (canvas, force-directed), con barra de búsqueda, leyenda por categoría
  (con conteos), panel lateral de detalle por documento (título, badges de tipo/estado,
  descripción, categorías cruzadas, botón "Ver en Google Drive"), y chip de estadísticas.
  Actualmente usa una estética propia (fondo oscuro casi negro, acento azul neón
  `#7dd3fc`) con los datos de los 114 documentos embebidos directamente en el HTML.
- Las 16 categorías originales del archivo (Cultura ciudadana, Educación, Empleo y
  Emprendimiento, Entes descentralizados, Infancia y Adolescencia, Juventud, Medio
  ambiente y sostenibilidad, Movilidad, Mujer y Género, Otros, POT, Planeación y
  Renovación Urbana, Planes de Desarrollo Municipal, Presupuesto Municipal, Presupuesto
  Participativo, Presupuesto Participativo 2, Seguridad y Convivencia Ciudadana,
  Vivienda y Hábitat) **no coinciden 1 a 1** con las 11 categorías nuevas del sitio.
  "Presupuesto Participativo" y "Presupuesto Participativo 2" son, aparentemente, el
  mismo tema duplicado como dos carpetas de origen distintas en el escaneo original; se
  preservan tal como están en el Excel (fuente de verdad) y no se fusionan
  automáticamente.

## Alcance

### Categorías temáticas (11, todas completas en esta entrega)

1. Demografía y población
2. Economía y empleo
3. Presupuesto y hacienda pública
4. Seguridad y convivencia
5. Movilidad y transporte
6. Salud
7. Educación
8. Medio ambiente
9. Ordenamiento territorial (POT) y uso del suelo
10. Servicios públicos
11. Vivienda

Cada categoría se investiga con WebSearch para identificar fuentes reales y vigentes
(no se inventan URLs ni datos). Punto de partida conocido a verificar, por ejemplo:
DANE, Alcaldía de Medellín (secretarías), Concejo de Medellín, Contraloría General de
Medellín, Medellín Cómo Vamos, Área Metropolitana del Valle de Aburrá (AMVA), Metro de
Medellín, EPM, ISVIMED, Planeación Municipal, Medicina Legal, Policía Nacional,
MinEducación, IDEAM/SIATA. Todas las URLs y datos de estas fuentes deben confirmarse
durante la implementación, no darse por sentadas de este listado inicial.

### Producción Académica del Observatorio (sección propia)

- Vive como sección independiente del sitio (`produccion-academica/`), **no** forzada
  dentro de las 11 categorías nuevas, para no perder granularidad ni re-etiquetar a mano
  114 documentos con ambigüedad.
- Fuente única de datos: `_data/produccion_academica.yml`, generado a partir de
  `Repositorio Documentos Observatorio.xlsx` (114 filas, se preservan sus 16 categorías
  originales, título, año, tipo, descripción, estado, enlace de Google Drive).
- Listado por categoría original + página de detalle por documento (mismos campos que el
  panel lateral de la visualización existente).
- Documentos con Estado = "Falta el informe" (6 casos) se muestran igual, sin botón de
  descarga activo, marcados explícitamente como "informe no disponible" en vez de
  omitirse.
- **Cruce con las 11 categorías nuevas**: donde el tema se superpone claramente
  (Educación, Movilidad, Medio ambiente, Seguridad y convivencia, POT, Vivienda), la
  página de esa categoría nueva incluye una caja "Estudios relacionados del
  Observatorio" que enlaza al archivo filtrado por la categoría original
  correspondiente. El resto de categorías originales (Cultura ciudadana, Entes
  descentralizados, Planes de Desarrollo Municipal, Presupuesto Participativo, etc.)
  quedan solo dentro de esta sección, sin forzar un cruce artificial.
- **Visualización de red**: se migra `Red de Documentos - Observatorio.html` a una
  página del sitio (`produccion-academica/red/`), con **restyle** a la paleta
  institucional (navy `#061F33` / teal `#006679` / dorado `#FFCA39` en vez del azul neón
  `#7dd3fc` y fondo casi negro actuales), conservando toda su funcionalidad existente
  (grafo interactivo, búsqueda, leyenda por categoría, panel lateral, chip de
  estadísticas). Los datos embebidos en el HTML se dejan como están en esta entrega (no
  se migran a `_data` compartido); es un cambio puramente visual, no estructural.
- **Verificación de permisos de Google Drive**: antes de publicar el sitio, el usuario
  debe confirmar que los enlaces de Drive están configurados como "cualquiera con el
  enlace puede ver" (el sitio será público). Esto queda anotado como paso obligatorio
  previo a publicación, no se puede verificar automáticamente desde el código.

### Fuera de alcance para esta entrega

- Mapa interactivo tipo Leaflet con geometrías de comunas (queda como mejora futura
  anotada en el sitio, no se construye ahora).
- Backend, CMS o autenticación — todo es estático.
- Traducción a otros idiomas.
- Migrar los datos de la visualización de red a `_data` compartido (queda para una
  iteración futura; ver nota en "Producción Académica" arriba).
- Re-etiquetar los 114 documentos históricos para encajarlos en las 11 categorías
  nuevas.

## Arquitectura técnica

- **Generador**: Jekyll, usando el soporte nativo de GitHub Pages (sin GitHub Actions).
  El equipo del concejal puede editar o añadir artículos futuros editando Markdown,
  sin tocar HTML/CSS.
- **Fuente única de datos de fuentes**: `_data/fuentes.yml`. Cada fuente se define una
  sola vez (id, nombre, organización, tipo, url, qué ofrece, cobertura temporal,
  periodicidad, formato). Las páginas de categoría y el directorio maestro referencian
  fuentes por id — si una URL cambia, se edita en un solo lugar.
- **Categorías**: Jekyll collection `_categorias/`, 11 archivos Markdown con front
  matter (título, color de categoría, resumen) y cuerpo en secciones: introducción,
  narrativa de "qué se sabe" (histórico y actual), y bloque de fuentes renderizado
  desde `_data/fuentes.yml` filtrando por la categoría.
- **Directorio de Fuentes** (`directorio.md`): página que agrega todas las fuentes de
  todas las categorías en una tabla única, con filtro por categoría y por tipo de
  fuente (oficial gubernamental / académica / veeduría ciudadana / internacional).
- **Búsqueda**: JS del lado del cliente, sin backend, indexando títulos y contenido de
  artículos más nombres de fuentes; el índice se genera en build time con el filtro
  `jsonify` de Jekyll.
- **Visualizaciones**: máximo 1 gráfica por categoría, solo donde haya series
  históricas verificables (ej. evolución poblacional, presupuesto, homicidios), con
  Chart.js vía CDN y datos reales con su fuente citada junto a la gráfica.
- **Activos de marca**: los dos logos PNG viven en `assets/img/`. Los PDF de manuales
  se mantienen en el repo (carpeta `brand/`) como referencia versionada, pero no se
  copian al output del sitio.
- **Producción académica**: `_data/produccion_academica.yml` (114 documentos, generado
  desde el xlsx) alimenta el listado por categoría original y las páginas de detalle.
  Los PDF pesados de los informes **no** se copian al repo — se enlaza directamente a
  Google Drive usando la columna ya presente en el Excel. La página de red
  (`produccion-academica/red/`) es el HTML existente migrado y restyled, con sus datos
  aún embebidos en el propio archivo (no leídos desde `_data` en esta entrega).

## Diseño visual

- **Paleta**:
  - Navy institucional `#061F33` (submarca Observatorio) — header, footer, fondos
    oscuros.
  - Teal `#006679` (Pantone 315) — color primario de acentos, links, botones.
  - Dorado `#FFCA39` — destacados, estados activos/hover, separadores.
  - Colores de categoría (uno por cada una de las 11, tomados de la paleta oficial:
    verde `#00B57C`, púrpura `#493289`, azul `#305B75`, naranja `#FF8442`, beige
    `#CEBA90`, grises `#595859`/`#8B8B84`, y variaciones de tono de estos mismos donde
    se necesiten más de 8 colores distintos) — usados como acento de tarjeta/etiqueta
    para identificar cada categoría de un vistazo.
- **Tipografía**: Montserrat (marca oficial) en toda la interfaz, vía Google Fonts.
- **Estructura de páginas**:
  - **Home**: header con logo horizontal, misión breve del Observatorio Distrital,
    buscador, grilla de 11 tarjetas de categoría (color-coded).
  - **Categoría**: artículo con tabla de contenidos lateral, narrativa, bloque de
    fuentes (tarjetas o tabla), gráfica opcional.
  - **Directorio de Fuentes**: tabla maestra filtrable/buscable.
  - **Producción Académica**: listado por las 16 categorías originales del archivo
    histórico, página de detalle por documento, y la página de red interactiva
    restyled.
  - **Acerca del Observatorio**: qué es, a quién sirve, aviso de "verificar siempre en
    la fuente primaria" y fecha de última actualización por categoría.
- **Header/nav**: fijo, fondo navy, con logo horizontal versión color y enlaces a
  Inicio / Categorías / Directorio de Fuentes / Producción Académica / Acerca del
  Observatorio.

## Manejo de errores / casos borde

- Si una fuente no tiene URL pública verificable (ej. solicitud por derecho de
  petición), se documenta igual pero sin enlace, marcada como "acceso mediante
  solicitud" en vez de omitirla.
- Si no hay datos históricos confiables para una gráfica, esa categoría no lleva
  gráfica — no se rellena con estimaciones inventadas.
- Documentos del archivo histórico marcados "Falta el informe" se listan sin enlace de
  descarga activo, con una nota visible de que el informe no está disponible.

## Pruebas / verificación

- Build local de Jekyll sin errores (`bundle exec jekyll build`).
- Revisión manual de que cada enlace de `_data/fuentes.yml` resuelve (no 404) antes de
  publicar.
- Verificación visual en navegador de home, una página de categoría, el directorio, y
  la sección de Producción Académica (listado, detalle y red), en escritorio y móvil.
- Recordatorio explícito al usuario, antes de publicar, de verificar los permisos de
  los enlaces de Google Drive (no automatizable).

## Plan de entrega

1. Scaffold del sitio Jekyll (estructura, `_config.yml`, layouts, estilos con la
   paleta, componentes de búsqueda/filtro).
2. Investigación con WebSearch de fuentes reales para las 11 categorías y llenado de
   `_data/fuentes.yml`.
3. Redacción de los 11 artículos de categoría citando esas fuentes.
4. Gráficas donde aplique, con datos verificados.
5. Página de Directorio de Fuentes y Home.
6. Conversión de `Repositorio Documentos Observatorio.xlsx` a
   `_data/produccion_academica.yml`, páginas de listado por categoría original y de
   detalle por documento, y cajas de "Estudios relacionados" en las categorías nuevas
   donde aplique.
7. Migración y restyle de `Red de Documentos - Observatorio.html` a
   `produccion-academica/red/` con la paleta institucional.
8. Verificación local (build + revisión de enlaces) y guía de despliegue en GitHub
   Pages para el repo ya creado por el usuario, incluyendo el recordatorio de revisar
   permisos de Google Drive.

## Nota de despliegue (post-implementación)

Antes de anunciar el sitio como público:
1. En GitHub → Settings → Pages del repo `datosdeciudad`, confirmar que "Source" apunta a la rama `main`/`master` (build nativo de Jekyll, sin Actions).
2. Verificar manualmente, en Google Drive, que los 114 enlaces de `_data/produccion_academica.yml` tengan permiso "Cualquier persona con el enlace puede ver" — este script no puede comprobar permisos, solo que la URL responde.

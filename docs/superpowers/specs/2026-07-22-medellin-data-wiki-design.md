# Diseño: Sitio "Datos de Ciudad" — Observatorio Distrital del Concejo de Medellín

**Fecha:** 2026-07-22
**Repositorio destino:** https://github.com/acalvetelabouz-eng/datosdeciudad
**URL final:** https://acalvetelabouz-eng.github.io/datosdeciudad/

## Contexto y propósito

Un concejal cuyo equipo es relativamente nuevo pidió apoyo al Observatorio Distrital del
Concejo de Medellín para tener, en un solo lugar, información de ciudad (histórica y
presente) necesaria para el desempeño de sus labores de control político.

El sitio combina dos cosas:

1. **Directorio de fuentes**: por cada tema de ciudad, qué fuentes oficiales/académicas/
   ciudadanas existen, qué datos ofrece cada una, desde cuándo y con qué periodicidad.
2. **Wiki de artículos**: contenido explicativo tipo Wikipedia sobre cada tema, citando
   esas fuentes como respaldo — no solo una lista de enlaces sueltos.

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

### Fuera de alcance para esta entrega

- Mapa interactivo tipo Leaflet con geometrías de comunas (queda como mejora futura
  anotada en el sitio, no se construye ahora).
- Backend, CMS o autenticación — todo es estático.
- Traducción a otros idiomas.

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
  - **Acerca del Observatorio**: qué es, a quién sirve, aviso de "verificar siempre en
    la fuente primaria" y fecha de última actualización por categoría.
- **Header/nav**: fijo, fondo navy, con logo horizontal versión color y enlaces a
  Inicio / Categorías / Directorio de Fuentes / Acerca del Observatorio.

## Manejo de errores / casos borde

- Si una fuente no tiene URL pública verificable (ej. solicitud por derecho de
  petición), se documenta igual pero sin enlace, marcada como "acceso mediante
  solicitud" en vez de omitirla.
- Si no hay datos históricos confiables para una gráfica, esa categoría no lleva
  gráfica — no se rellena con estimaciones inventadas.

## Pruebas / verificación

- Build local de Jekyll sin errores (`bundle exec jekyll build`).
- Revisión manual de que cada enlace de `_data/fuentes.yml` resuelve (no 404) antes de
  publicar.
- Verificación visual en navegador de home, una página de categoría, y el directorio,
  en escritorio y móvil.

## Plan de entrega

1. Scaffold del sitio Jekyll (estructura, `_config.yml`, layouts, estilos con la
   paleta, componentes de búsqueda/filtro).
2. Investigación con WebSearch de fuentes reales para las 11 categorías y llenado de
   `_data/fuentes.yml`.
3. Redacción de los 11 artículos de categoría citando esas fuentes.
4. Gráficas donde aplique, con datos verificados.
5. Página de Directorio de Fuentes y Home.
6. Verificación local (build + revisión de enlaces) y guía de despliegue en GitHub
   Pages para el repo ya creado por el usuario.

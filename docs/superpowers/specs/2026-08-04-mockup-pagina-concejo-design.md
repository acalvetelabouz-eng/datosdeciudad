# Mockup de página de categoría con el diseño del Concejo — diseño

## Contexto

El equipo técnico del Concejo de Medellín ya tiene una página en producción
(https://www.concejodemedellin.gov.co/observatorio-distrital/empleo-y-emprendimiento/,
WordPress + Elementor) que lista, por categoría, tarjetas de informes (imagen, título,
extracto, fecha) con un sidebar de las categorías del Observatorio. El usuario guardó esa
página completa desde el navegador (HTML + carpeta de assets) y pidió reconstruirla con
"ese diseño exacto" pero poblada con la información depurada de
`docs/matriz-categorias-observatorio/matriz-categorias-observatorio.xlsx` (spec:
`docs/superpowers/specs/2026-08-04-matriz-categorias-observatorio-design.md`).

Este mockup es un entregable de comunicación hacia el equipo del Concejo, no parte del
sitio "Datos de Ciudad" ni del sitio del Concejo. Es independiente de ambos repos/CMS.

## Alcance

Una sola página de muestra para la categoría **Economía y Empleo** (slug interno de la
matriz `economia-empleo`, equivalente a "Empleo y Emprendimiento" en el sitio del
Concejo), como prueba de concepto. No se generan las 17 categorías en esta iteración.

## Estructura de la página (de arriba hacia abajo)

1. **Barra GOV.CO** — franja azul institucional estándar de sitios .gov.co.
2. **Header** — logo del Concejo (`CONCEJO-horizontal.png`, ya guardado localmente),
   navegación simplificada (no funcional, solo visual).
3. **Franja de título de categoría** — fondo teal `#009A9B` (color real extraído de la
   hoja de estilos del Concejo), texto "Economía y Empleo".
4. **Sidebar "Categorías"** — lista de las 17 categorías de la matriz (mismo orden que
   `_data/categorias_archivo.yml`/la matriz), con "Economía y Empleo" marcada como activa;
   estilo de lista replicando el del sitio original (enlaces simples, sin submenú).
5. **Sección narrativa nueva** (no existe en el diseño original — el diseño del Concejo
   solo tiene tarjetas de informes, sin texto explicativo):
   - Pregunta guía, como subtítulo destacado.
   - "Qué se sabe" (prosa).
   - "Cómo se mide" (prosa).
   - "Fuentes de datos" — lista de tarjetas pequeñas, una por fuente (nombre,
     organización, enlace, periodicidad), tomadas de `reused_categorias.yml` →
     categoría "Economía y Empleo".
6. **Grilla de tarjetas de informes** — una tarjeta por cada entrada de
   `informes_relacionados.yml` con `categoria: "Economía y Empleo"` (6 informes), cada una
   con:
   - Imagen placeholder de color sólido (el color de la categoría, `#FF8442` según
     `_data/categorias_archivo.yml`) en vez de las láminas diseñadas originales.
   - Título, descripción breve.
   - Enlace "Leer más" que apunta al `enlace` (Google Drive) del informe.
7. **Footer** — logos de aliados institucionales ya guardados localmente (Contraloría,
   Personería, ICONTEC, IQNet, Presidencia, Archivo de la Nación, Compra Eficiente,
   Gobierno Digital) y el logo blanco del Concejo.

## Construcción técnica

- Un único archivo HTML autónomo (`mockup-economia-empleo.html`), sin dependencias
  externas.
- CSS propio, escrito a mano — no se reutiliza el bundle real de Elementor/WordPress
  (~90 archivos CSS/JS descargados), que además de pesado depende de un runtime de
  WordPress que no existe aquí.
- Colores y tipografía tomados de los valores reales extraídos de la hoja de estilos
  guardada del Concejo (`post-5.css`, variables `--e-global-color-*`):
  - Navy: `#284469` / `#2A3D7F`
  - Teal (franja de categoría): `#009A9B`
  - Dorado: `#FFCB39`
  - Tipografía: Roboto
- Los logos institucionales pequeños (header, footer) se incrustan en el HTML como
  `data:` URIs en base64, tomados de los archivos ya guardados en
  `C:\Users\user\Desktop\Pagina del Observatorio\Empleo y Emprendimiento - Concejo de
  Medellín_files\`, para que el archivo final sea portable (se abre en cualquier
  navegador sin carpetas adicionales).
- El contenido narrativo y las tarjetas de informes se generan a partir de
  `docs/matriz-categorias-observatorio/reused_categorias.yml` y
  `docs/matriz-categorias-observatorio/informes_relacionados.yml`, filtrando por
  `categoria: "Economía y Empleo"`.

## Fuera de alcance

- No se reproduce el menú superior completo del sitio del Concejo (Inicio / Corporación /
  Transparencia / Atención y servicios / Participa) más allá de una versión visual
  simplificada; no es funcional.
- No hay buscador funcional (el mockup es estático).
- No se garantiza fidelidad píxel a píxel con la cascada CSS real de Elementor — es una
  aproximación visual fiel a colores, tipografía y estructura, para que el equipo del
  Concejo vea el concepto, no para reemplazar su sitio ni para publicarse en ningún lugar.
- No se generan las 16 categorías restantes en esta iteración (queda para una iteración
  futura si el usuario lo pide después de validar esta muestra).
- No se toca el repositorio del sitio "Datos de Ciudad" en ningún archivo publicado —
  este mockup vive fuera de `_site`/las páginas de Jekyll.

## Entrega

Archivo `mockup-economia-empleo.html`, generado en `docs/matriz-categorias-observatorio/`
(junto a la matriz y sus datos fuente, ya que es un derivado de la misma) y enviado
directamente al usuario para que lo abra en el navegador y lo revise antes de decidir si
se generan las 17 categorías.

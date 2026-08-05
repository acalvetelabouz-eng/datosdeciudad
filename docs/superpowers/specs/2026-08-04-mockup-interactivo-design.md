# Mockup interactivo de página de categoría (Concejo) — diseño

## Contexto

El mockup estático de "Economía y Empleo"
(`docs/matriz-categorias-observatorio/mockup/mockup-economia-empleo.html`, spec:
`docs/superpowers/specs/2026-08-04-mockup-pagina-concejo-design.md`) ya fue entregado y
aprobado. El usuario pidió una segunda versión que reduzca la densidad visual de la
página al abrirse, agregando interactividad: texto justificado, un botón "Ver más" para
el texto largo de "Qué se sabe", y acordeones colapsables para las demás secciones de
contenido.

## Alcance

Una segunda versión de la misma página de muestra (categoría "Economía y Empleo"), como
archivo nuevo y separado del mockup estático original.

## Cambios sobre el mockup existente

1. **Texto justificado** — todos los párrafos de `Qué se sabe`, `Cómo se mide` y las
   descripciones de `que_ofrece` en las tarjetas de fuentes usan `text-align: justify` en
   vez de la alineación izquierda por defecto.

2. **"Ver más" en "Qué se sabe"** — se muestran siempre los primeros 2 párrafos (de los 4
   que tiene la categoría "Economía y Empleo"). Los párrafos restantes quedan ocultos
   (`display: none`) detrás de un botón "Ver más ▾" ubicado justo debajo del segundo
   párrafo. Al hacer clic, los párrafos ocultos se revelan y el botón cambia su texto a
   "Ver menos ▴"; un segundo clic los vuelve a ocultar (alternable, sin recargar la
   página). Si una categoría tuviera 2 párrafos o menos, el botón no debe aparecer (no
   aplica aquí, pero la lógica debe contemplarlo para reutilización futura).

3. **Acordeones para "Cómo se mide", "Fuentes de datos" e "Informes relacionados"** — cada
   uno de estos tres bloques se convierte en un titular clickeable (`<button>` o `<div
   role="button">` accesible por teclado) con un ícono de flecha que rota 180° al
   abrir/cerrar. Los tres empiezan **cerrados** al cargar la página. Al hacer clic en un
   titular, su contenido se muestra/oculta de forma independiente de los otros dos
   (no es un acordeón exclusivo — pueden estar varios abiertos a la vez).

4. **Sin dependencias externas** — toda la interactividad se implementa con JavaScript
   vanilla embebido en el propio archivo HTML (sin librerías), manteniendo el mockup como
   un único archivo autónomo, igual que el original.

## Qué NO cambia

- El header, la franja de categoría, el sidebar de 17 categorías, el footer y los colores
  de marca se mantienen exactamente igual que en el mockup original (ya aprobados).
- La pregunta guía sigue siempre visible (no se colapsa).
- Los datos (contenido de "Economía y Empleo": pregunta guía, qué se sabe, cómo se mide, 5
  fuentes, 6 informes) son los mismos ya usados en el mockup original — no hay
  investigación nueva.

## Entrega

Archivo nuevo `mockup-economia-empleo-interactivo.html`, generado en
`docs/matriz-categorias-observatorio/mockup/` (junto al original, que se conserva sin
modificar), y enviado directamente al usuario.

## Fuera de alcance

- No se tocan las demás 16 categorías ni se generan páginas adicionales.
- No se reemplaza el mockup estático original — ambos archivos coexisten.
- No hay animación de transición (fade/slide) en la apertura de los acordeones más allá de
  un `display: none`/`block` simple, salvo que sea trivial de agregar con CSS
  (`transition` en `max-height` es aceptable si no complica la implementación).

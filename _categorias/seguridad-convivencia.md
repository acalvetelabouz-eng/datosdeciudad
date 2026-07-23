---
title: "Seguridad y convivencia"
slug: seguridad-convivencia
color: "#493289"
resumen: "Homicidios, hurtos, percepción de seguridad y cómo se mide la convivencia en la ciudad."
orden: 4
---

## Qué se sabe

Medellín cerró 2024 con 319 homicidios, una reducción del 16 % frente a los 375 casos de 2023 y una tasa de 11,7 por cada 100.000 habitantes, el nivel más bajo de violencia homicida en cuatro décadas, según el análisis de homicidios de Casa de las Estrategias (con el Instituto de Estudios Políticos de la Universidad de Antioquia) sobre los registros del SISC. Esa tendencia a la baja se sostuvo por varios años consecutivos —391 homicidios en 2022 y 375 en 2023 (4,1 % menos que el año anterior), según cifras del SISC citadas por El Colombiano— tras un pasado muy distinto: en 1991, en el punto más crítico del conflicto urbano, la ciudad llegó a registrar 6.809 homicidios en un solo año, la cifra más alta de su historia reciente. Sin embargo, 2025 mostró una reversión parcial de esa tendencia: Medellín Cómo Vamos reportó 326 homicidios al cierre del año, un leve aumento frente a 2024, y a mitad de año el propio SISC ya registraba 186 homicidios entre el 1 de enero y el 15 de julio de 2025, un 27 % más que los 147 casos del mismo período de 2024, de acuerdo con cifras citadas por El Tiempo.

Entre los delitos de impacto distintos al homicidio, el hurto es el que más preocupa a la ciudadanía y el que ha mostrado las variaciones más marcadas. La Secretaría de Seguridad y Convivencia reportó que, entre enero y febrero de 2025, el hurto a personas cayó 51 % frente a igual período de 2024 (de 5.318 a 2.580 casos), con reducciones similares en hurto a comercios (72 %), motocicletas (47 %), automotores (49 %) y residencias (46 %). En el mismo sentido, El Tiempo reportó, con cifras del SISC, que las lesiones personales bajaron 20 % en la primera mitad de 2025 (de 2.313 a 1.856 casos entre enero y junio), aunque con un repunte en homicidios derivados de conflictos de convivencia, que crecieron 27 % entre 2024 y 2025 según Medellín Cómo Vamos.

La percepción ciudadana de seguridad no ha seguido el mismo camino que las cifras de homicidios. Según la Encuesta de Percepción Ciudadana de Medellín Cómo Vamos, el porcentaje de habitantes que se sentía seguro en la ciudad bajó de 61 % en 2006 a 51 % en 2025, pese a que el número de homicidios cayó de forma sostenida en ese mismo período. Al preguntar qué es lo que más preocupa en materia de seguridad, los encuestados mencionan en primer lugar el hurto (29 %), seguido de la drogadicción (20 %) y el tráfico de drogas (6 %), lo que sugiere que la experiencia cotidiana de inseguridad está más ligada al delito de calle que al homicidio.

En conjunto, las fuentes disponibles muestran una ciudad que logró una reducción histórica de la violencia homicida asociada al conflicto armado y al crimen organizado, pero que enfrenta un desafío distinto: delitos de impacto cotidiano (hurto, lesiones) y una violencia interpersonal ligada a conflictos de convivencia que no siempre se refleja en la misma proporción en la tasa agregada de homicidios, y que explica por qué la percepción ciudadana de seguridad no mejora al mismo ritmo que las cifras oficiales.

## Cómo se mide

En Medellín conviven dos grandes fuentes de cifras de homicidios que no siempre coinciden exactamente: los **registros administrativos de la Policía y el SISC** (Sistema de Información para la Seguridad y la Convivencia de la Alcaldía) y los **dictámenes forenses de Medicina Legal**. El SISC consolida, semana a semana, los casos que la Policía Metropolitana y la Fiscalía clasifican como homicidios en el momento del hecho o poco después, con desagregación por comuna y corregimiento; es la fuente que suele citarse en los balances oficiales de fin de año y en los reportes semanales ("dateo"). Medicina Legal, por su parte, produce cifras a partir de las necropsias que realiza a nivel nacional (consolidadas en el informe anual Forensis y en bases de datos de "presuntos homicidios"), clasificando la manera de muerte según criterios médico-forenses.

Estas dos fuentes pueden diferir por razones metodológicas concretas: el momento del registro (un caso puede ocurrir en diciembre y confirmarse como homicidio semanas después, cayendo en el conteo de un año distinto en cada sistema), el criterio de clasificación (Medicina Legal usa la categoría "presunto homicidio" hasta que una investigación judicial determine lo contrario, mientras la Policía puede reclasificar un caso como accidental, suicidio o legítima defensa), y el criterio geográfico (el hecho puede ocurrir en Medellín pero la víctima residir en otro municipio, o viceversa). La Policía Nacional, a su vez, mantiene su propio sistema estadístico delictivo (antes SIEDCO) con cobertura de doce tipos de delito a nivel municipal, que sirve como tercer punto de comparación para verificar la consistencia de las cifras locales.

A esto se suma una fuente distinta en naturaleza: las **encuestas de percepción**, como la que aplica Medellín Cómo Vamos desde 2006. Estas no cuentan hechos delictivos sino que miden, mediante muestras representativas, cómo se sienten los ciudadanos frente a la seguridad y qué delitos les preocupan más, una dimensión que no necesariamente se mueve en la misma dirección que los registros administrativos o forenses, como lo muestra la caída sostenida en la sensación de seguridad pese a la baja histórica en homicidios.

<canvas id="chart-seguridad-convivencia" height="220"></canvas>
<script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.4/dist/chart.umd.min.js"></script>
<script>
fetch("{{ '/assets/data/charts/seguridad-convivencia.json' | relative_url }}")
  .then(function (r) { return r.json(); })
  .then(function (d) {
    new Chart(document.getElementById('chart-seguridad-convivencia'), {
      type: 'bar',
      data: { labels: d.labels, datasets: [{ label: 'Homicidios registrados', data: d.valores, backgroundColor: '#493289' }] },
      options: { plugins: { subtitle: { display: true, text: 'Fuente: ' + d.fuente } } }
    });
  });
</script>

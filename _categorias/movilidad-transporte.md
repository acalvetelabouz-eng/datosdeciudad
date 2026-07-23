---
title: "Movilidad y transporte"
slug: movilidad-transporte
color: "#006679"
resumen: "¿Cómo se mueve la ciudad: sistema integrado de transporte, accidentalidad y malla vial?"
orden: 5
---

## Qué se sabe

La fuente más completa sobre cómo se mueven los habitantes del Valle de Aburrá es la Encuesta Origen-Destino que aplica el Área Metropolitana del Valle de Aburrá (AMVA) cada varios años. Según los resultados de la ronda 2025 —recogidos en más de 15.000 encuestas en 66 zonas de los diez municipios, con un nivel de confianza del 95 % y comparados contra la ronda de 2017 para evitar la distorsión de la pandemia—, el reparto modal de los viajes diarios quedó así: caminar es el modo más usado (32,7 %), seguido del Metro y el sistema masivo (16,4 %), el transporte público colectivo (14,9 %), la moto (14,6 %) y el vehículo particular (11,7 %). Frente a 2017, el transporte público cayó 14 % y el transporte privado creció 22,3 %, con la tenencia de motos disparándose 48 % (120 motos por cada 1.000 habitantes). La proporción de personas que se desplazan a diario también bajó, de 74 % en 2017 a 68 % en 2025, y el tiempo promedio de un viaje pasó de 25 minutos en 2005 a 39 minutos en 2025 (56,5 minutos si el viaje es en transporte público), de acuerdo con la nota de El Colombiano del 2 de mayo de 2026 sobre los resultados de la encuesta.

Sobre el sistema integrado de transporte, el Metro de Medellín reportó en su Memoria de Sostenibilidad 2025 un total de 310,2 millones de viajes en el año, en su red de 2 líneas férreas, 6 líneas de Metrocable, 1 línea de tranvía y 3 líneas de buses (BRT). Esa cifra es apenas 0,6 % superior a los 308,8 millones de viajes de 2024 y todavía queda por debajo de los 312,5 millones movilizados en 2023, según reconstruyó El Colombiano en una nota del 13 de mayo de 2026, que atribuye el estancamiento al cambio de hábitos de movilidad hacia el vehículo privado documentado en la misma Encuesta Origen-Destino. La serie histórica del sistema muestra el golpe de la pandemia con claridad: de 318,5 millones de pasajeros en 2019, el Metro cayó a 219,8 millones en 2021 y solo hasta 2022 comenzó su recuperación, con 300,6 millones de viajes (un incremento del 36,75 % frente a 2021), según la propia entidad en una nota de balance de ese año.

En accidentalidad vial, el Observatorio de Movilidad de la Secretaría de Movilidad de Medellín —citado por El Colombiano en una nota del 9 de enero de 2026— registró 276 muertes en siniestros de tránsito en 2025, una reducción del 11,8 % frente a 2024. De esas 276 víctimas, 162 eran motociclistas y 100 peatones, es decir, cerca del 95 % del total de fallecidos. Un comunicado previo de la Alcaldía de Medellín, del 6 de octubre de 2025, ya mostraba la misma tendencia a mitad de año: 210 muertes entre enero y esa fecha, frente a 239 en el mismo período de 2024 (-12,1 %), con la mayor caída relativa entre los ciclistas (-58,3 %) y reducciones también entre motociclistas y peatones, atribuidas en parte a la estrategia "Te Queremos Vivo" de pedagogía vial.

Estos tres hallazgos están conectados: ya en 2022, en plena recuperación pospandemia, Medellín Cómo Vamos advirtió en su análisis "Sostenibilidad futura del Sistema de Transporte Público del Valle de Aburrá" que el cambio de hábitos de movilidad hacia modos privados y la dependencia del recaudo de la tarjeta Cívica eran riesgos concretos para la sostenibilidad financiera del Sistema Integrado de Transporte (SITVA) del Valle de Aburrá; tres años después, ese mismo fenómeno de traslado de viajes del transporte público al privado quedó confirmado por la Encuesta Origen-Destino 2025.

## Cómo se mide

Conviene distinguir entre dos tipos de medición con lógicas muy distintas. La **Encuesta Origen-Destino** del AMVA es un estudio de jerarquía superior que combina encuestas de hogares con datos de geolocalización de celulares ("big data"); no se aplica todos los años sino de forma plurianual —las rondas comparables son las de 2005, 2017 y 2025— y por eso sirve para ver tendencias de fondo del reparto modal, la motorización de los hogares y los tiempos de viaje, pero no para el seguimiento mes a mes de la ciudad.

Los **registros operativos** del Metro de Medellín y del Observatorio de Movilidad, en cambio, se producen de forma continua: el Metro cuenta pasajeros validados en sus torniquetes y valida esa cifra en su informe de gestión/sostenibilidad anual, mientras que el Observatorio de Movilidad de la Secretaría de Movilidad recopila a diario los siniestros viales, clasificados por gravedad, tipo de actor vial, ubicación y hora, y aclara en su propia página que "las cifras publicadas están en constante validación y actualización técnica" —las de mortalidad, en particular, quedan sujetas a la validación de Medicina Legal—. Esto explica por qué un balance de mitad de año (como el de octubre de 2025) y el balance de cierre (de enero de 2026) pueden diferir levemente en sus totales: el segundo ya incorpora casos validados que no estaban cerrados en el primer corte.

<canvas id="chart-movilidad-transporte" height="220"></canvas>
<script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.4/dist/chart.umd.min.js"></script>
<script>
fetch("{{ '/assets/data/charts/movilidad-transporte.json' | relative_url }}")
  .then(function (r) { return r.json(); })
  .then(function (d) {
    new Chart(document.getElementById('chart-movilidad-transporte'), {
      type: 'line',
      data: { labels: d.labels, datasets: [{ label: 'Pasajeros movilizados por el Metro de Medellín (millones)', data: d.valores, borderColor: '#006679', backgroundColor: 'rgba(0,102,121,0.15)', fill: true }] },
      options: { plugins: { subtitle: { display: true, text: 'Fuente: ' + d.fuente } } }
    });
  });
</script>

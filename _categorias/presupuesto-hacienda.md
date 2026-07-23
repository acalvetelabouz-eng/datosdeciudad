---
title: "Presupuesto y hacienda pública"
slug: presupuesto-hacienda
color: "#CEBA90"
resumen: "¿De dónde vienen los recursos del Distrito y en qué se están invirtiendo?"
orden: 3
---

## Qué se sabe

El Concejo de Medellín aprobó el presupuesto general del Distrito para la vigencia 2026 por $12,06 billones de pesos, un 10 % más que el de 2025, según el comunicado oficial de la Alcaldía de Medellín del 29 de noviembre de 2025. De ese total, el 80,8 % ($9,75 billones) se destina a inversión, mientras que el 19,2 % restante se reparte entre funcionamiento (10,3 %) y servicio de la deuda (5,6 %). Por el lado de los ingresos, el Distrito proyectó $7,32 billones de ingresos corrientes y $4,34 billones de recursos de capital, con sectores como educación ($2,1 billones), salud ($1,77 billones) e Inder ($826.000 millones) entre las mayores asignaciones. El secretario de Hacienda, Orlando Uribe, anunció además una mejora en el perfil crediticio de la ciudad, de BB+ a BBB, según una nota del Concejo de Medellín del 28 de noviembre de 2025 sobre la aprobación del presupuesto.

El tamaño del presupuesto no ha sido estático: según comunicados sucesivos de la Alcaldía y el Concejo de Medellín, el presupuesto general aprobado pasó de $7,575 billones en 2023 (fijado por decreto del entonces alcalde ante la falta de quórum en el Concejo para su debate final) a $8,75 billones en 2024 (aprobado en segundo debate el 6 de diciembre de 2023, un incremento del 16 %), a $10,9 billones en 2025 (aprobado el 29 de noviembre de 2024, con 19 votos a favor y 1 en contra) y a los $12,06 billones ya mencionados para 2026. El caso de 2023 —un presupuesto decretado y no debatido en el Concejo— ilustra que el monto "aprobado" de cada vigencia no siempre sigue el mismo trámite político, algo relevante para entender por qué el Concejo hace seguimiento detallado a cada presupuesto.

Durante el año, el presupuesto inicial se modifica: el Concejo de Medellín aprobó en 2026 una adición de más de $399.000 millones, financiada en buena parte con el superávit fiscal de 2025 ($263.299 millones), según registran los comunicados del propio Concejo. Estas adiciones y los "traslados presupuestales" (reasignaciones entre rubros) quedan documentados mes a mes en el portal de transparencia del Concejo, que publica la ejecución presupuestal del Distrito desde 2022.

Sobre la calidad de esa ejecución hay dos referencias adicionales. La Contraloría General de Medellín, en un informe de auditoría fiscal a la vigencia 2022 reseñado por El Colombiano en noviembre de 2023, cuestionó dentro de un contrato de $3.000 millones de la Secretaría de Salud con Metroparques gastos como $165 millones en vallas publicitarias consideradas innecesarias y $170 millones en obsequios de una campaña de prevención de los que solo el 29 % quedó soportado, con un posible detrimento patrimonial estimado en $123 millones. Es un ejemplo del tipo de hallazgos que produce la vigilancia fiscal sobre la ejecución real del gasto, más allá de lo que dice el presupuesto aprobado. En una escala más agregada, el Índice de Desempeño Fiscal (IDF) que calcula el Departamento Nacional de Planeación (DNP) para todos los municipios del país ubicó a Medellín en 69,7 puntos para la vigencia 2024-2025, la tercera mejor calificación entre las grandes capitales, después de Bogotá (77 puntos) y Barranquilla (75,5 puntos), y por encima del promedio nacional, que cayó a 55,86 puntos.

## Cómo se mide

El seguimiento presupuestal del Distrito distingue tres momentos. El **presupuesto aprobado** (o, en años excepcionales como 2023, decretado) es el monto que fija el Concejo —o el alcalde, cuando no hay acuerdo— al inicio de la vigencia, publicado como decreto de liquidación en el centro documental de la Secretaría de Hacienda. El **presupuesto modificado** es ese monto inicial ajustado durante el año mediante adiciones (como la de $399.000 millones aprobada en 2026) y traslados entre rubros, que el Concejo de Medellín documenta mes a mes en su portal de transparencia. Y el **presupuesto ejecutado** es lo que realmente se comprometió y pagó, que se reporta en los mismos informes mensuales de ejecución y que luego audita la Contraloría General de Medellín en sus informes de auditoría fiscal.

El Concejo hace seguimiento a los tres momentos porque cada uno responde una pregunta distinta: cuánto se planeó gastar, cuánto se ajustó ese plan sobre la marcha y cuánto se gastó de verdad —y en qué—. Un presupuesto aprobado alto no garantiza una ejecución eficiente ni ajustada a la ley, como muestran los hallazgos de auditoría de la Contraloría; y el Índice de Desempeño Fiscal del DNP ofrece, además, una forma de comparar la salud fiscal general de Medellín con la de otros municipios del país, más allá del tamaño nominal de su presupuesto.

<canvas id="chart-presupuesto-hacienda" height="220"></canvas>
<script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.4/dist/chart.umd.min.js"></script>
<script>
fetch("{{ '/assets/data/charts/presupuesto-hacienda.json' | relative_url }}")
  .then(function (r) { return r.json(); })
  .then(function (d) {
    new Chart(document.getElementById('chart-presupuesto-hacienda'), {
      type: 'line',
      data: { labels: d.labels, datasets: [{ label: 'Presupuesto general aprobado (billones de pesos)', data: d.valores, borderColor: '#CEBA90', backgroundColor: 'rgba(206,186,144,0.25)', fill: true }] },
      options: { plugins: { subtitle: { display: true, text: 'Fuente: ' + d.fuente } } }
    });
  });
</script>

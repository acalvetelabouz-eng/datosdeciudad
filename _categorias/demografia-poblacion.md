---
title: "Demografía y población"
slug: demografia-poblacion
color: "#305B75"
resumen: "¿Cuántos somos, cómo crece y envejece la población de Medellín, y cómo se distribuye por comuna?"
orden: 1
---

## Qué se sabe

Según el Censo Nacional de Población y Vivienda (CNPV) 2018 del DANE, Medellín contaba con 2.376.337 habitantes, un crecimiento cercano al 7 % frente a los 2.223.078 habitantes registrados en el Censo General de 2005. A partir de ese censo, el DANE calcula proyecciones anuales de población municipal: para 2024 estimó 2.524.747 habitantes en Medellín (1.331.874 mujeres, 52,8 %, y 1.192.873 hombres, 47,2 %). La tendencia de las tres mediciones —2005, 2018 y 2024— muestra una ciudad que sigue creciendo, pero a un ritmo cada vez más lento que en décadas anteriores.

Ese freno en el crecimiento está ligado a un cambio profundo en la estructura de edades. De acuerdo con el informe "Retos de Medellín 2025" de Medellín Cómo Vamos, hace dos décadas los menores de 15 años representaban el 25 % de la población de la ciudad y los mayores de 60 años apenas el 10 %; para 2025 esa relación se invirtió parcialmente: los menores de 15 años bajaron a 17 % y los mayores de 60 subieron a 18 %. El mismo informe documenta que la tasa de natalidad se redujo a la mitad en dos décadas, al pasar de 16,2 nacidos vivos por cada mil habitantes en 2006 a una cifra preliminar de 7,6 en 2023. Con esa trayectoria, Medellín Cómo Vamos proyecta que hacia 2035 los mayores de 60 años (22 % de la población) superarán en número a los menores de 15 años (14 %), consolidando a Medellín como una de las ciudades principales del país que más rápido envejece.

La distribución territorial de la población también se sigue de cerca a escala local: el Departamento Administrativo de Planeación de la Alcaldía de Medellín publica proyecciones de población, vivienda y hogares desagregadas para las 16 comunas y los 5 corregimientos de la ciudad, con series por sexo y edad, esperanza de vida y razón de dependencia, entre otros indicadores. Esta desagregación comunal es la que permite, por ejemplo, que investigaciones posteriores identifiquen en qué zonas de la ciudad se concentra el envejecimiento o el crecimiento poblacional, más allá de la cifra agregada de ciudad.

En conjunto, las fuentes oficiales (DANE y Planeación Municipal) y la veeduría ciudadana (Medellín Cómo Vamos) coinciden en dos hechos centrales sobre la población de Medellín en la actualidad: la ciudad ya no crece al ritmo del siglo pasado, y su estructura de edad está envejeciendo de forma acelerada, con implicaciones directas para la demanda de salud, cuidado y vivienda en los próximos años.

## Cómo se mide

El DANE distingue entre **censo** y **proyecciones**: el censo (el más reciente es el de 2018) es un conteo directo de la población en un momento dado, mientras que las proyecciones son estimaciones año a año calculadas a partir de ese censo, combinando supuestos de natalidad, mortalidad y migración. Por eso las cifras de proyección para años posteriores a 2018 (como la de 2024) no son un nuevo conteo, sino un cálculo, y pueden ajustarse cuando el DANE actualiza su metodología. A esto se suman las **encuestas** de percepción y calidad de vida, como las que usa Medellín Cómo Vamos, que no cuentan a toda la población sino que trabajan con muestras representativas para describir tendencias (como el envejecimiento o la composición de los hogares) entre un censo y otro. Esta diferencia metodológica explica por qué las cifras de distintas fuentes sobre un mismo año pueden no coincidir exactamente entre sí.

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

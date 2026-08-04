# Matriz de categorías para el Observatorio Distrital — diseño

## Contexto

El equipo técnico del Concejo de Medellín está construyendo su propia página de
"Informes del observatorio" (concejodemedellin.gov.co/observatorio-distrital/) con 18
categorías temáticas. Esas categorías son, en su mayoría, la taxonomía original del
archivo histórico de 114 informes (`_data/categorias_archivo.yml`), distinta de las 11
categorías que construimos para el sitio "Datos de Ciudad" (`_data/cruces_produccion_academica.yml`).

En una reunión con ese equipo y la directora de comunicaciones del Concejo se acordó
producir una matriz de contenido que el equipo del Concejo pueda tomar directamente para
construir su página, sin necesidad de investigar o redactar ellos mismos.

## Alcance

Producir un archivo Excel con una matriz de categorías, sin tocar el sitio Jekyll
"Datos de Ciudad" ni su código. Es un entregable de contenido independiente.

## Taxonomía de categorías (17)

Fusión de nuestras 11 categorías actuales con las 18 del Concejo, con estos ajustes
acordados con el usuario:

1. Demografía y Población
2. Economía y Empleo
3. Presupuesto y Hacienda Pública — *unifica Presupuesto Municipal + Presupuesto Participativo*
4. Cultura Ciudadana
5. Educación
6. Infancia y Adolescencia
7. Juventud
8. Medio Ambiente y Sostenibilidad
9. Movilidad y Transporte
10. Mujer y Género
11. Planeación y Ordenamiento Territorial — *unifica POT + Planeación y Renovación Urbana + Planes de Desarrollo Municipal*
12. Salud
13. Seguridad y Convivencia Ciudadana
14. Servicios Públicos
15. Entes Descentralizados
16. Vivienda y Hábitat
17. Otros

"Tecnología" (categoría nueva del Concejo) se descarta por decisión explícita del usuario.
Servicios Públicos y Entes Descentralizados se mantienen como categorías separadas (no se
fusionan, a diferencia de la propuesta inicial).

## Estructura del archivo Excel

Un libro (`matriz-categorias-observatorio.xlsx`) con dos hojas:

### Hoja "Categorías"

Una fila por categoría (17 filas + encabezado). Columnas:

| Columna | Contenido |
|---|---|
| Categoría | Nombre de la categoría |
| Pregunta guía | Pregunta que resume el tema de la categoría, tono ciudadano (ej. "¿Cuántos somos, cómo crece y envejece la población de Medellín?") |
| Qué se sabe | Párrafo(s) narrativo con lo que se conoce sobre el tema en Medellín, citando cifras/hechos concretos donde aplique |
| Cómo se mide | Explicación de los indicadores/metodología usados para medir el tema |
| Fuentes de datos | Celda con viñetas, una fuente por línea: `Nombre — Organización — URL — qué ofrece — periodicidad` |

### Hoja "Informes relacionados"

Una fila por cada informe del archivo histórico (114 documentos) vinculado a una
categoría (una categoría puede tener 0 filas si no hay informes históricos etiquetados
con ella). Columnas:

| Columna | Contenido |
|---|---|
| Categoría | Nombre de la categoría (de la lista de 17) |
| Título | `titulo` del informe en `_data/produccion_academica.yml` |
| Descripción | `descripcion` del informe |
| Enlace | `drive_url` del informe |

## Fuente de contenido por categoría

**Reutilizar directo** de los artículos ya existentes en `_categorias/*.md` y
`_data/fuentes.yml` (adaptando el `resumen` a formato de pregunta guía donde haga falta):
Demografía y Población, Economía y Empleo, Educación, Medio Ambiente y Sostenibilidad,
Movilidad y Transporte, Salud, Servicios Públicos, Vivienda y Hábitat, Seguridad y
Convivencia Ciudadana.

**Reutilizar y ampliar** (base existente, hay que sumar contenido/fuentes para las
categorías del Concejo que se fusionaron dentro de ellas):
- Presupuesto y Hacienda Pública — verificar/ampliar cobertura de Presupuesto Participativo.
- Planeación y Ordenamiento Territorial — sumar Renovación Urbana y Planes de Desarrollo
  Municipal a lo que ya existe sobre POT.

**Investigación nueva completa** (sin contenido ni fuentes de datos identificadas hoy):
Cultura Ciudadana, Infancia y Adolescencia, Juventud, Mujer y Género, Entes
Descentralizados, Otros.

Para "Otros" (categoría residual/catch-all), el contenido será más liviano: pregunta guía
y "qué se sabe" explicando que es una categoría de cierre para informes que no encajan en
las demás, sin fuentes de datos específicas necesariamente.

## Mapeo hacia el archivo histórico (para la hoja "Informes relacionados")

Categoría nueva → categoría(s) originales del archivo (`_data/categorias_archivo.yml`):

| Categoría nueva | Categoría(s) del archivo histórico |
|---|---|
| Demografía y Población | *(ninguna — 0 informes)* |
| Economía y Empleo | Empleo y Emprendimiento |
| Presupuesto y Hacienda Pública | Presupuesto Municipal, Presupuesto Participativo, Presupuesto Participativo 2 |
| Cultura Ciudadana | Cultura ciudadana |
| Educación | Educación |
| Infancia y Adolescencia | Infancia y Adolsecencia |
| Juventud | Juventud |
| Medio Ambiente y Sostenibilidad | Medio ambiente y sostenibilidad |
| Movilidad y Transporte | Movilidad |
| Mujer y Género | Mujer y Género |
| Planeación y Ordenamiento Territorial | POT, Planeación y Renovación Urbana, Planes de Desarrollo Municipal |
| Salud | *(ninguna — 0 informes)* |
| Seguridad y Convivencia Ciudadana | Seguridad y Convivencia Ciudadana |
| Servicios Públicos | *(ninguna — 0 informes; distinta de Entes Descentralizados)* |
| Entes Descentralizados | Entes descentralizados |
| Vivienda y Hábitat | Vivienda y Hábitat |
| Otros | Otros |

## Metodología de investigación

Para las 6 categorías de investigación nueva y las 2 de ampliación (8 en total), se
despachan agentes de investigación en paralelo (uno por categoría), cada uno produciendo:
pregunta guía, qué se sabe (con cifras/hechos verificables), cómo se mide, y fuentes de
datos reales con URL verificada (Alcaldía de Medellín, ICBF, Secretaría de las Mujeres,
Personería de Medellín, Contraloría de Medellín, EPM, DANE, etc. según el tema), con el
mismo nivel de rigor que las 11 categorías originales del sitio.

Las 9 categorías de reutilización directa no requieren investigación nueva — se adaptan
del contenido ya publicado en el sitio.

## Entrega

Archivo `matriz-categorias-observatorio.xlsx`, generado y enviado directamente al usuario
(no se compromete al repositorio del sitio "Datos de Ciudad", por ser un insumo de trabajo
para el equipo técnico del Concejo y no parte de la página publicada).

## Fuera de alcance

- No se modifica el sitio Jekyll ni sus datos (`_data/*.yml`, `_categorias/*.md`).
- No se construye ninguna página web nueva — eso lo hace el equipo del Concejo con esta
  matriz como insumo.
- No se traduce la matriz a otros formatos (Word) salvo que se pida después.

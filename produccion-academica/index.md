---
layout: default
title: Producción Académica del Observatorio
permalink: /produccion-academica/
---
<h1>Producción Académica del Observatorio</h1>
<p>114 estudios e informes producidos por el antiguo Observatorio de Políticas Públicas del Concejo de Medellín (predecesor del actual Observatorio Distrital) entre 2004 y 2024, organizados por sus categorías originales. También puedes explorar
<a href="{{ '/produccion-academica/red/' | relative_url }}">la red interactiva de documentos</a>.</p>

{% assign docs_por_categoria = site.data.produccion_academica | group_by: "categoria_principal" | sort: "name" %}
{% for grupo in docs_por_categoria %}
<section class="pa-categoria" id="{{ grupo.name | slugify }}" data-categoria="{{ grupo.name | escape }}">
  <h2>{{ grupo.name }} <span class="pa-count">({{ grupo.items | size }})</span></h2>
  <ul class="pa-lista">
    {% assign items_ordenados = grupo.items | sort: "anio" | reverse %}
    {% for doc in items_ordenados %}
    <li>
      <a href="{{ '/produccion-academica/documento.html' | relative_url }}?id={{ doc.id }}">{{ doc.titulo }}</a>
      {% if doc.anio %}<span class="pa-anio">({{ doc.anio }})</span>{% endif %}
      {% if doc.estado != "Disponible" %}<span class="pa-estado">— {{ doc.estado }}</span>{% endif %}
    </li>
    {% endfor %}
  </ul>
</section>
{% endfor %}

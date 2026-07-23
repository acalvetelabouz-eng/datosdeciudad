---
layout: default
title: Directorio de Fuentes
---
<h1>Directorio de Fuentes</h1>
<p>Todas las fuentes de datos citadas en el sitio, en una sola tabla. Usa los filtros para encontrar una fuente por categoría o por tipo.</p>

<div class="directorio-filtros">
  <input type="search" id="directorio-search" placeholder="Buscar fuente…">
  <select id="filtro-categoria">
    <option value="">Todas las categorías</option>
    {% assign categorias_ordenadas = site.categorias | sort: "orden" %}
    {% for cat in categorias_ordenadas %}
      <option value="{{ cat.slug }}">{{ cat.title }}</option>
    {% endfor %}
  </select>
  <select id="filtro-tipo">
    <option value="">Todos los tipos</option>
    <option value="oficial">Oficial gubernamental</option>
    <option value="academica">Académica</option>
    <option value="veeduria">Veeduría ciudadana</option>
    <option value="internacional">Internacional</option>
  </select>
</div>

<div class="table-scroll">
<table id="directorio-tabla">
  <thead>
    <tr><th>Fuente</th><th>Organización</th><th>Categorías</th><th>Tipo</th><th>Periodicidad</th><th>Enlace</th></tr>
  </thead>
  <tbody>
    {% for fuente in site.data.fuentes %}
    <tr data-tipo="{{ fuente.tipo }}" data-categorias="{{ fuente.categorias | join: ',' }}" data-nombre="{{ fuente.nombre | downcase }}">
      <td>{{ fuente.nombre }}</td>
      <td>{{ fuente.organizacion }}</td>
      <td>{{ fuente.categorias | join: ', ' }}</td>
      <td>{{ fuente.tipo }}</td>
      <td>{{ fuente.periodicidad }}</td>
      <td>
        {% if fuente.url %}<a href="{{ fuente.url }}" target="_blank" rel="noopener">Ir →</a>{% else %}Acceso por solicitud{% endif %}
      </td>
    </tr>
    {% endfor %}
  </tbody>
</table>
</div>

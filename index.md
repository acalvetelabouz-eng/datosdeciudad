---
layout: default
title: Inicio
---
<section class="hero">
  <h1>Datos de Ciudad</h1>
  <p>Observatorio Distrital del Concejo de Medellín — dónde encontrar información oficial, académica e histórica sobre Medellín, para el trabajo de control político.</p>
</section>

<section id="categorias">
  <h2 style="text-align:center;">Categorías</h2>
  <div class="categorias-grid">
    {% assign categorias_ordenadas = site.categorias | sort: "orden" %}
    {% for cat in categorias_ordenadas %}
      <a class="categoria-card" href="{{ cat.url | relative_url }}" style="border-top-color: {{ cat.color }}">
        <h2>{{ cat.title }}</h2>
        <p>{{ cat.resumen }}</p>
      </a>
    {% endfor %}
  </div>
</section>

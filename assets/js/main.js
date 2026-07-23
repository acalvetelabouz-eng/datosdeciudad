document.addEventListener('DOMContentLoaded', function () {
  var searchInput = document.getElementById('directorio-search');
  var catSelect = document.getElementById('filtro-categoria');
  var tipoSelect = document.getElementById('filtro-tipo');
  var rows = document.querySelectorAll('#directorio-tabla tbody tr');

  function applyDirectorioFilters() {
    if (!rows.length) return;
    var q = (searchInput && searchInput.value || '').toLowerCase();
    var cat = (catSelect && catSelect.value) || '';
    var tipo = (tipoSelect && tipoSelect.value) || '';
    rows.forEach(function (row) {
      var matchesText = !q || row.dataset.nombre.indexOf(q) !== -1;
      var matchesCat = !cat || row.dataset.categorias.split(',').indexOf(cat) !== -1;
      var matchesTipo = !tipo || row.dataset.tipo === tipo;
      row.style.display = (matchesText && matchesCat && matchesTipo) ? '' : 'none';
    });
  }

  [searchInput, catSelect, tipoSelect].forEach(function (el) {
    if (el) el.addEventListener('input', applyDirectorioFilters);
  });
});

(function () {
  var input = document.getElementById('global-search');
  var results = document.getElementById('global-search-results');
  if (!input || !results) return;

  var index = null;
  fetch((window.baseurl || '') + '/search-index.json')
    .then(function (r) { return r.json(); })
    .then(function (data) { index = data; })
    .catch(function () { index = []; });

  input.addEventListener('input', function () {
    if (!index) return;
    var q = input.value.trim().toLowerCase();
    results.innerHTML = '';
    if (!q) { results.hidden = true; return; }
    var matches = index.filter(function (item) {
      return item.titulo.toLowerCase().indexOf(q) !== -1 || item.contenido.toLowerCase().indexOf(q) !== -1;
    }).slice(0, 8);
    results.hidden = matches.length === 0;
    matches.forEach(function (item) {
      var a = document.createElement('a');
      a.href = item.url;
      a.textContent = item.titulo;
      results.appendChild(a);
    });
  });
})();

(function () {
  var secciones = document.querySelectorAll('.pa-categoria');
  if (!secciones.length) return;

  var params = new URLSearchParams(window.location.search);
  var categoria = params.get('categoria');
  if (!categoria) return; // sin parámetro: mostrar todo (comportamiento normal)

  var match = null;
  secciones.forEach(function (sec) {
    if (sec.dataset.categoria === categoria) match = sec;
  });

  if (!match) return; // no coincide con ninguna sección: fail open, mostrar todo

  secciones.forEach(function (sec) {
    sec.style.display = (sec === match) ? '' : 'none';
  });
  match.scrollIntoView();
})();

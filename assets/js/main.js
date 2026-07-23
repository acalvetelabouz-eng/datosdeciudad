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

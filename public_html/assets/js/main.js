/* Magaya Advisory | Site Script | v1  (vanilla JS, no dependencies) */
(function () {
  // Mobile navigation toggle
  var toggle = document.querySelector('.nav-toggle');
  var menu = document.getElementById('nav-menu');
  if (toggle && menu) {
    toggle.addEventListener('click', function () {
      var open = menu.classList.toggle('open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  }
  // Current year in the footer
  var y = document.getElementById('year');
  if (y) { y.textContent = new Date().getFullYear(); }
  // Preselect the practice on the booking form from ?practice=it|finance|accounting|legal
  var params = new URLSearchParams(window.location.search);
  var p = params.get('practice');
  if (p) {
    document.querySelectorAll('select[name="practice"]').forEach(function (s) {
      for (var i = 0; i < s.options.length; i++) {
        if (s.options[i].getAttribute('data-key') === p) { s.selectedIndex = i; }
      }
    });
  }
})();

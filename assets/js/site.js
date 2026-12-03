// Shared helpers. Pages set data-root on <html> to the relative path of the site root ("./", "../", "../../"),
// so every link works both under github.io/OwnDataClub/ and at the root of owndata.club.
(function () {
  var root = document.documentElement.getAttribute('data-root') || './';
  var esc = function (s) {
    return String(s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  };
  window.ODC = {
    root: root,
    esc: esc,
    projects: (window.ODC_PROJECTS || []).map(function (p) {
      return Object.assign({}, p, { href: root + 'projects/' + p.slug + '/', img: root + p.image });
    }),
    // Fill every element matching `selector` with one card per project. `card(p, i)` returns HTML.
    render: function (selector, card, opts) {
      opts = opts || {};
      var list = this.projects.filter(function (p) { return p.slug !== opts.exclude; });
      document.querySelectorAll(selector).forEach(function (el) {
        el.innerHTML = list.map(card).join('');
      });
    },
  };
  var y = document.querySelectorAll('[data-year]');
  y.forEach(function (el) { el.textContent = new Date().getFullYear(); });
})();

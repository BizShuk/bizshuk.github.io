/* assets/js/lang-switch.js - shared line-by-line bilingual mode switcher */
(function () {
  var VALID = ['zh', 'en', 'both'];
  var STORAGE_KEY = 'pkg-lang';

  function readSaved() {
    try {
      var v = localStorage.getItem(STORAGE_KEY);
      if (VALID.indexOf(v) !== -1) return v;
    } catch (_) {}
    var b = document.body;
    if (b.classList.contains('lang-en')) return 'en';
    if (b.classList.contains('lang-both')) return 'both';
    return 'zh';
  }

  function applyLang(mode, persist) {
    if (VALID.indexOf(mode) === -1) mode = 'zh';
    var b = document.body;
    b.classList.remove('lang-zh', 'lang-en', 'lang-both');
    b.classList.add('lang-' + mode);
    document.querySelectorAll('[data-set-lang]').forEach(function (btn) {
      var active = btn.getAttribute('data-set-lang') === mode;
      btn.classList.toggle('active', active);
      btn.setAttribute('aria-pressed', active ? 'true' : 'false');
    });
    if (persist) {
      try {
        localStorage.setItem(STORAGE_KEY, mode);
      } catch (_) {}
    }
    try {
      document.dispatchEvent(new CustomEvent('langchange', { detail: { lang: mode } }));
    } catch (_) {}
  }

  document.addEventListener('click', function (e) {
    var btn = e.target.closest('[data-set-lang]');
    if (!btn) return;
    applyLang(btn.getAttribute('data-set-lang'), true);
  });

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', function () {
      applyLang(readSaved(), false);
    });
  } else {
    applyLang(readSaved(), false);
  }
})();

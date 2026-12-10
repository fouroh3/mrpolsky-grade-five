/* Home page: story of the day, shuffled facts, lab picker. Everything has a no-JS fallback in the HTML. */
(function () {
  var el = document.getElementById('home-data');
  if (!el) return;
  var D; try { D = JSON.parse(el.textContent); } catch (e) { return; }
  var day = Math.floor(Date.now() / 864e5);
  function esc(t) { return String(t).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function rng(seed) { return function () { seed = (seed * 1664525 + 1013904223) % 4294967296; return seed / 4294967296; }; }
  function shuffled(a, seed) { var r = rng(seed), b = a.slice(), i, j, t; for (i = b.length - 1; i > 0; i--) { j = Math.floor(r() * (i + 1)); t = b[i]; b[i] = b[j]; b[j] = t; } return b; }

  var order = shuffled(D.stories, day), pos = 0;
  var slot = document.getElementById('hh-story-slot');
  function showStory() {
    var s = order[pos % order.length]; if (!s || !slot) return;
    slot.innerHTML = '<a class="story-card big subj-' + esc(s.sid) + '" href="' + esc(s.href) + '"><span class="sc-img"><img src="' + esc(s.img) + '" alt="" width="480" height="220"></span>' +
      '<span class="sc-body"><small>True story · ' + esc(s.s) + '</small><strong>' + esc(s.t) + '</strong><span>' + esc(s.d) + '</span><em>Read the story <span aria-hidden="true">→</span></em></span></a>';
  }
  if (order.length) showStory();
  var sh = document.querySelector('.hh-shuffle');
  if (sh) sh.addEventListener('click', function () { pos++; showStory(); });

  var hl = document.getElementById('hp-stories');
  if (hl && D.stories.length) {
    var bySub = {}, picks = [];
    shuffled(D.stories, day + 3).forEach(function (s) { (bySub[s.sid] = bySub[s.sid] || []).push(s); });
    Object.keys(bySub).sort().forEach(function (k) { picks.push(bySub[k][0]); });
    hl.innerHTML = picks.slice(0, 4).map(function (s) {
      return '<li><a class="subj-' + esc(s.sid) + '" href="' + esc(s.href) + '"><img src="' + esc(s.img) + '" alt="" loading="lazy" width="64" height="48"><span><strong>' + esc(s.t) + '</strong><small>' + esc(s.s) + ' · ' + esc(s.d) + '</small></span></a></li>';
    }).join('');
  }

  var grid = document.getElementById('fact-grid');
  function showFacts(seed) {
    if (!grid || !D.facts.length) return;
    grid.innerHTML = shuffled(D.facts, seed).slice(0, 4).map(function (f) {
      return '<a class="fact-card subj-' + esc(f.sid) + '" href="' + esc(f.href) + '"><b>' + esc(f.k) + '</b><span>' + esc(f.v) + '</span><small>' + esc(f.lesson) + '</small></a>';
    }).join('');
  }
  showFacts(day + 7);

  var frame = document.getElementById('lab-frame'), tabs = document.querySelectorAll('.lab-tab');
  function loadLab(src) { if (frame && frame.getAttribute('src') !== src) frame.setAttribute('src', src); }
  if (frame) {
    if ('IntersectionObserver' in window) {
      var io = new IntersectionObserver(function (en) { if (en[0].isIntersecting) { loadLab(frame.getAttribute('data-src')); io.disconnect(); } }, { rootMargin: '300px' });
      io.observe(frame);
    } else loadLab(frame.getAttribute('data-src'));
  }
  Array.prototype.forEach.call(tabs, function (t) {
    t.addEventListener('click', function () {
      Array.prototype.forEach.call(tabs, function (o) { o.classList.remove('on'); o.setAttribute('aria-pressed', 'false'); });
      t.classList.add('on'); t.setAttribute('aria-pressed', 'true');
      frame.setAttribute('data-src', t.getAttribute('data-lab')); frame.title = t.getAttribute('data-title');
      loadLab(t.getAttribute('data-lab'));
      document.getElementById('lab-text').textContent = t.getAttribute('data-text');
      document.getElementById('lab-unit').setAttribute('href', t.getAttribute('data-unit'));
    });
  });
})();

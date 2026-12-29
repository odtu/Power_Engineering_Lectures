/* deck.js — slide engine for all PowerLab lecture decks: navigation, build steps, index, theme, math, live embeds.
   Deck data comes from <body data-course data-cname data-topic data-by>. */
(function () {
  'use strict';
  const base = document.currentScript.src.replace(/js\/deck\.js.*$/, '');
  const meta = document.body.dataset;
  const deck = document.getElementById('deck');
  const slides = Array.from(deck.querySelectorAll(':scope > section.slide'));
  let cur = -1, step = 0;

  function h(tag, attrs, ...kids) {
    const e = document.createElement(tag);
    for (const [k, v] of Object.entries(attrs || {})) if (v != null) e.setAttribute(k, v);
    e.append(...kids);
    return e;
  }
  const btn = (label, title, fn) => { const b = h('button', { type: 'button', title, 'aria-label': title }, label); b.addEventListener('click', () => { fn(); b.blur(); }); return b; };
  const progress = h('div', { id: 'progress' }), toc = h('div', { id: 'toc' }), black = h('div', { id: 'black' }), nb = h('div', { id: 'navbtns' });
  const lecture = h('div', { id: 'lecture' }), notes = h('div', { id: 'notes' });
  deck.prepend(progress);
  document.body.append(toc, black, nb, lecture, notes);

  // ---------- theme ----------
  const root = document.documentElement;
  try { const t = localStorage.getItem('powerlab-theme'); if (t) root.dataset.theme = t; } catch (e) { /* storage blocked */ }
  const themeQ = /[?&]theme=(dark|light)/.exec(location.search);
  if (themeQ) root.dataset.theme = themeQ[1];
  function toggleTheme() {
    root.dataset.theme = root.dataset.theme === 'dark' ? 'light' : 'dark';
    try { localStorage.setItem('powerlab-theme', root.dataset.theme); } catch (e) { /* ignore */ }
  }

  // ---------- math: LaTeX stays readable in the HTML as <span class="tex">…</span> (add class d for display style) ----------
  document.querySelectorAll('.tex').forEach((e) => {
    const src = e.textContent;
    const big = /\\(frac|int|iint|oint|sum|prod)/.test(src) ? '\\displaystyle ' : ''; // full-size fractions and integrals, also inside a line
    try { katex.render(big + src, e, { displayMode: e.classList.contains('d'), throwOnError: false, strict: false }); }
    catch (err) { e.textContent = src; }
  });

  // ---------- web images: one that does not load becomes a labelled box with its link ----------
  deck.querySelectorAll('.fig img').forEach((m) => {
    if (!/^https?:/.test(m.getAttribute('src'))) return;
    const gone = () => { const f = m.closest('.fig'); if (f) { f.classList.add('gone'); m.replaceWith('Image did not load'); } };
    if (m.complete && !m.naturalWidth) gone(); else m.addEventListener('error', gone);
  });

  // ---------- header logos and footer ----------
  slides.forEach((s, i) => {
    if (s.classList.contains('no-chrome')) return;
    s.append(h('footer', { class: 'sf' },
      h('span', null, [meta.course + ' ' + meta.cname, meta.topic, meta.by].filter(Boolean).join(' · ')),
      h('span', null, (s._dots = h('span', { class: 'dots' })), String(i + 1))));
    const head = s.querySelector('.sh');
    if (head) head.append(h('div', { class: 'logos' },
      h('img', { class: 'em', src: base + 'img/odtu_emblem.svg', alt: 'ODTÜ' }),
      h('img', { class: 'pl', src: base + 'img/powerlab_logo.png', alt: 'METU PowerLab' })));
  });

  // ---------- scaling ----------
  function fit() { // the notes take their part of the window; on a narrow one the reading panel lies over the slide
    const w = window.innerWidth - (window.innerWidth >= 900 ? lecture.offsetWidth : 0), hgt = window.innerHeight - notes.offsetHeight;
    deck.style.left = w / 2 + 'px';
    deck.style.top = hgt / 2 + 'px';
    deck.style.transform = 'translate(-50%, -50%) scale(' + Math.min(w / 1600, hgt / 900) + ')';
  }
  window.addEventListener('resize', fit);

  // ---------- slides and steps ----------
  const titleOf = (s) => s.dataset.title || 'Slide';
  function maxStep(s) {
    let m = 0;
    s.querySelectorAll('[data-step]').forEach((e) => { m = Math.max(m, +e.dataset.step); });
    return m;
  }
  function embeds(s, on) { // videos and live pages run only while their slide is shown
    s.querySelectorAll('iframe[data-src]').forEach((f) => { if (on) { if (!f.src) f.src = f.dataset.src; } else f.removeAttribute('src'); });
  }
  function go(i, k) {
    i = Math.max(0, Math.min(slides.length - 1, i | 0));
    const s = slides[i];
    if (i !== cur) {
      if (cur >= 0) { slides[cur].classList.remove('active'); embeds(slides[cur], false); }
      cur = i;
      s.classList.add('active');
      embeds(s, true);
    }
    const m = maxStep(s);
    step = Math.max(0, Math.min(m, k == null ? 0 : k));
    s.querySelectorAll('[data-step]').forEach((e) => e.classList.toggle('shown', +e.dataset.step <= step));
    if (s._dots) s._dots.replaceChildren(...(m ? Array.from({ length: m + 1 }, (_, j) => h('i', { class: j <= step ? 'on' : '' })) : []));
    progress.style.width = ((i + 1) / slides.length) * 100 + '%';
    try { history.replaceState(null, '', '#' + (i + 1) + (step ? '.' + step : '')); } catch (e) { /* file:// quirk */ }
    let mark = null;
    toc.querySelectorAll('a').forEach((a) => { a.classList.remove('cur'); if (a._i <= cur) mark = a; });
    if (mark) mark.classList.add('cur');
    showNotes();
  }
  function next() { if (step < maxStep(slides[cur])) go(cur, step + 1); else if (cur < slides.length - 1) go(cur + 1, 0); }
  function prev() { if (step > 0) go(cur, step - 1); else if (cur > 0) go(cur - 1, maxStep(slides[cur - 1])); }
  window.deck = { go, next, prev, count: slides.length, maxStep: (i) => maxStep(slides[i]), get cur() { return cur; } };

  // ---------- lecture notes: the explanation of the slide, from its <aside class="notes"> ----------
  const lNum = h('div', { class: 'ln' }), lTitle = h('h3'), lBody = h('div', { class: 'lb' });
  const nTitle = h('span'), nTime = h('span', { class: 'timer' }, '0:00'), nBody = h('div', { class: 'nb' });
  const lBtn = btn('Lecture notes', 'Explanation of this slide (L)', () => toggleLecture());
  lBtn.id = 'lecturebtn';
  lecture.append(h('div', { class: 'lh' }, h('div', null, lNum, lTitle), btn('✕', 'Close', () => toggleLecture(false))), lBody);
  notes.append(h('div', { class: 'nh' }, nTitle, nTime), nBody);
  lecture.after(lBtn);
  function showNotes() {
    const s = slides[cur], n = s.querySelector(':scope > aside.notes');
    lNum.textContent = 'Slide ' + (cur + 1) + ' of ' + slides.length;
    lTitle.textContent = nTitle.textContent = titleOf(s);
    lBody.innerHTML = nBody.innerHTML = n ? n.innerHTML : '<p class="none">No notes for this slide.</p>';
    lBody.scrollTop = notes.scrollTop = 0;
    fitMath();
  }
  function fitMath() { // a formula wider than the panel is set smaller
    [lBody, nBody].forEach((box) => {
      if (!box.clientWidth) return;
      const right = box.getBoundingClientRect().right - parseFloat(getComputedStyle(box).paddingRight);
      box.querySelectorAll('.tex').forEach((e) => {
        e.style.fontSize = '';
        const b = Array.from(e.querySelectorAll('.katex-html .base'), (x) => x.getBoundingClientRect());
        const l = Math.min(...b.map((x) => x.left)), w = Math.max(...b.map((x) => x.right)) - l, room = right - (e.classList.contains('d') ? box.getBoundingClientRect().left + parseFloat(getComputedStyle(box).paddingLeft) : l);
        if (b.length && w > room) e.style.fontSize = Math.max(.55, .98 * room / w) + 'em';
      });
    });
  }
  function toggleLecture(on) { lecture.classList.toggle('open', on); fit(); fitMath(); }
  function toggleNotes() { notes.classList.toggle('open'); if (!t0) t0 = Date.now(); fit(); fitMath(); }
  let t0 = 0;
  setInterval(() => { if (t0) { const s = Math.floor((Date.now() - t0) / 1000); nTime.textContent = Math.floor(s / 60) + ':' + String(s % 60).padStart(2, '0'); } }, 500);
  document.addEventListener('fullscreenchange', fit);

  // ---------- index: consecutive slides with the same title share one entry ----------
  const list = h('div', { class: 'list' });
  let last = null;
  slides.forEach((s, i) => {
    if (titleOf(s) === last) return;
    last = titleOf(s);
    const a = h('a', { href: '#' + (i + 1) }, h('span', null, String(i + 1)), last);
    a.addEventListener('click', (e) => { e.preventDefault(); toc.classList.remove('open'); go(i, 0); });
    a._i = i;
    list.append(a);
  });
  const help = h('div', { class: 'help' });
  help.innerHTML = '<kbd>→</kbd> <kbd>Space</kbd> next step · <kbd>←</kbd> back · <kbd>O</kbd> this index · <kbd>L</kbd> lecture notes · <kbd>N</kbd> speaker notes with timer (<kbd>T</kbd> restarts it) · <kbd>F</kbd> fullscreen · <kbd>D</kbd> dark/light · ' +
    '<kbd>B</kbd> black screen · type a number + <kbd>Enter</kbd> to jump · <kbd>Ctrl</kbd>+<kbd>P</kbd> save as PDF';
  toc.append(h('h4', null, meta.course + ' · ' + meta.topic), list, help);
  const toggleToc = () => toc.classList.toggle('open');

  // ---------- keyboard ----------
  let typed = '', typedT = 0;
  document.addEventListener('keydown', (e) => {
    if (e.ctrlKey || e.metaKey || e.altKey) return;
    const k = e.key;
    if (/^(BUTTON|A)$/.test(e.target.tagName) && (k === ' ' || k === 'Enter')) return;
    if (black.classList.contains('on') && !['b', 'B', '.'].includes(k)) { black.classList.remove('on'); e.preventDefault(); return; }
    switch (k) {
      case 'ArrowRight': case 'ArrowDown': case 'PageDown': case ' ': next(); break;
      case 'ArrowLeft': case 'ArrowUp': case 'PageUp': case 'Backspace': prev(); break;
      case 'Home': go(0, 0); break;
      case 'End': go(slides.length - 1, 0); break;
      case 'o': case 'O': toggleToc(); break;
      case 'l': case 'L': if (!document.fullscreenElement) toggleLecture(); break;
      case 'n': case 'N': toggleNotes(); break;
      case 't': case 'T': t0 = Date.now(); break;
      case 'Escape': toc.classList.remove('open'); break;
      case 'f': case 'F': if (document.fullscreenElement) document.exitFullscreen(); else root.requestFullscreen().catch(() => {}); break;
      case 'd': case 'D': toggleTheme(); break;
      case 'b': case 'B': case '.': black.classList.toggle('on'); break;
      case 'Enter': if (typed) { go(+typed - 1, 0); typed = ''; } break;
      default:
        if (/^[0-9]$/.test(k)) { typed += k; clearTimeout(typedT); typedT = setTimeout(() => { typed = ''; }, 1600); } else return;
    }
    e.preventDefault();
  });

  // ---------- mouse and touch ----------
  nb.append(btn('◀', 'Previous', prev), btn('Index', 'Slide index (O)', toggleToc), h('a', { href: '../' }, 'Course'), btn('▶', 'Next', next));
  let mouseT = 0;
  document.addEventListener('mousemove', () => { document.body.classList.add('mouse'); clearTimeout(mouseT); mouseT = setTimeout(() => document.body.classList.remove('mouse'), 1800); });
  let touch = null;
  document.addEventListener('touchstart', (e) => { touch = e.touches.length === 1 && !e.target.closest('button, a, #toc, #lecture, #notes') ? { x: e.touches[0].clientX, y: e.touches[0].clientY } : null; }, { passive: true });
  document.addEventListener('touchend', (e) => {
    if (!touch) return;
    const dx = e.changedTouches[0].clientX - touch.x, dy = e.changedTouches[0].clientY - touch.y;
    touch = null;
    if (Math.abs(dx) > 50 && Math.abs(dx) > 1.5 * Math.abs(dy)) { if (dx < 0) next(); else prev(); }
  }, { passive: true });

  // ---------- start ----------
  if (/[?&]lecture/.test(location.search)) lecture.classList.add('open');
  if (/[?&]static/.test(location.search)) root.classList.add('static');
  fit();
  const start = () => { const m = /^#(\d+)(?:\.(\d+))?/.exec(location.hash || ''); go(m ? +m[1] - 1 : 0, m && m[2] ? +m[2] : 0); };
  window.addEventListener('hashchange', start);
  start();
})();

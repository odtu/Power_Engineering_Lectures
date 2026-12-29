/* deck.js — slide engine for all PowerLab lecture decks: navigation, build steps, index, lecture menu, notes, theme, math, live embeds.
   Deck data comes from <body data-course data-cname data-topic data-by>; the list of lectures from lectures.js (written by tools/pages.mjs). */
(function () {
  'use strict';
  const base = document.currentScript.src.replace(/js\/deck\.js.*$/, '');
  const top = base.replace(/shared\/$/, '');
  const meta = document.body.dataset;
  const deck = document.getElementById('deck');
  const slides = Array.from(deck.querySelectorAll(':scope > section.slide'));
  const root = document.documentElement;
  const idle = window.requestIdleCallback ? (f) => requestIdleCallback(f, { timeout: 400 }) : (f) => setTimeout(f, 60);
  let cur = -1, step = 0;

  function h(tag, attrs, ...kids) {
    const e = document.createElement(tag);
    for (const [k, v] of Object.entries(attrs || {})) if (v != null) e.setAttribute(k, v);
    e.append(...kids);
    return e;
  }
  const btn = (label, title, fn, cls) => { const b = h('button', { type: 'button', title, class: cls }, label); b.addEventListener('click', () => { b.blur(); fn(); }); return b; };
  const store = { get(k) { try { return JSON.parse(localStorage.getItem(k)); } catch (e) { return null; } }, set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) { /* storage blocked */ } } };
  const progress = h('div', { id: 'progress' }), toc = h('div', { id: 'toc' }), black = h('div', { id: 'black' }), nb = h('div', { id: 'navbtns' });
  const lecture = h('div', { id: 'lecture' }), notes = h('div', { id: 'notes' }), menu = h('div', { id: 'menu' }), msg = h('div', { id: 'msg', role: 'status' });
  deck.prepend(progress);
  document.body.append(toc, black, nb, lecture, notes, menu, msg);

  // ---------- theme ----------
  try { const t = localStorage.getItem('powerlab-theme'); if (t) root.dataset.theme = t; } catch (e) { /* storage blocked */ }
  const themeQ = /[?&]theme=(dark|light)/.exec(location.search);
  if (themeQ) root.dataset.theme = themeQ[1];
  function toggleTheme() {
    root.dataset.theme = root.dataset.theme === 'dark' ? 'light' : 'dark';
    try { localStorage.setItem('powerlab-theme', root.dataset.theme); } catch (e) { /* ignore */ }
  }

  // ---------- a slide is made ready shortly before it is needed ----------
  const footer = [meta.course + ' ' + meta.cname, meta.topic, meta.by].filter(Boolean).join(' · ');
  function math(scope) { // LaTeX stays readable in the HTML as <span class="tex">…</span> (add class d for display style)
    scope.querySelectorAll('.tex').forEach((e) => {
      if (e._done) return;
      e._done = true;
      const src = e.textContent, big = /\\(frac|int|iint|oint|sum|prod)/.test(src) ? '\\displaystyle ' : ''; // full-size fractions and integrals, also inside a line
      try { katex.render(big + src, e, { displayMode: e.classList.contains('d'), throwOnError: false, strict: false }); }
      catch (err) { e.textContent = src; }
    });
  }
  function ready(i) {
    const s = slides[i];
    if (!s || s._ready) return;
    s._ready = true;
    math(s);
    if (!s.classList.contains('no-chrome')) {
      const to = h('span', { class: 'to', title: 'All lectures (M)' }, footer);
      to.addEventListener('click', () => openMenu());
      s.append(h('footer', { class: 'sf' }, to, h('span', null, (s._dots = h('span', { class: 'dots' })), String(i + 1))));
      const head = s.querySelector('.sh');
      if (head) head.append(h('div', { class: 'logos' }, h('img', { class: 'em', src: base + 'img/odtu_emblem.svg', alt: 'ODTÜ' }), h('img', { class: 'pl', src: base + 'img/powerlab_logo.png', alt: 'METU PowerLab' })));
    }
    s.querySelectorAll('.fig img').forEach((m) => { // a web image that does not load becomes a labelled box with its link
      if (!/^https?:/.test(m.getAttribute('src'))) return;
      const gone = () => { const f = m.closest('.fig'); if (f) { f.classList.add('gone'); m.replaceWith('Image did not load'); } };
      if (m.complete && m.currentSrc && !m.naturalWidth) gone(); else m.addEventListener('error', gone);
    });
    s.querySelectorAll('iframe[data-src]').forEach((f) => { if (!/^https?:/.test(f.dataset.src) && location.protocol !== 'file:') document.head.append(h('link', { rel: 'prefetch', href: f.dataset.src })); });
  }
  let around = 0;
  function neighbours() { // the next two slides and the one before: laid out and their pictures decoded, but not shown
    const mine = ++around;
    idle(() => {
      if (mine !== around) return;
      const keep = new Set([cur, cur + 1, cur + 2, cur - 1].filter((i) => slides[i]));
      slides.forEach((s, i) => { if (!keep.has(i)) s.classList.remove('near'); });
      keep.forEach((i) => { ready(i); slides[i].classList.add('near'); slides[i].querySelectorAll('.fig img').forEach((m) => { if (m.decode) m.decode().catch(() => {}); }); });
    });
  }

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
    if (s._max == null) s._max = Array.from(s.querySelectorAll('[data-step]')).reduce((m, e) => Math.max(m, +e.dataset.step), 0);
    return s._max;
  }
  function embeds(s, on) { // videos and live pages run only while their slide is shown
    s.querySelectorAll('iframe[data-src]').forEach((f) => { if (on) { if (!f.src) f.src = f.dataset.src; } else { if (f === document.activeElement) { f.blur(); window.focus(); } f.removeAttribute('src'); } });
  }
  const here = location.pathname.replace(/index\.html$/, '').split('/').slice(-3, -1).join('/');
  let saveT = 0;
  function go(i, k) {
    i = Math.max(0, Math.min(slides.length - 1, i | 0));
    const s = slides[i], moved = i !== cur;
    if (moved) {
      ready(i);
      if (cur >= 0) { slides[cur].classList.remove('active'); embeds(slides[cur], false); }
      cur = i;
      s.classList.add('active');
      embeds(s, true);
      neighbours();
    }
    const m = maxStep(s);
    step = Math.max(0, Math.min(m, k == null ? 0 : k));
    if (m) s.querySelectorAll('[data-step]').forEach((e) => e.classList.toggle('shown', +e.dataset.step <= step));
    if (s._dots) s._dots.replaceChildren(...(m ? Array.from({ length: m + 1 }, (_, j) => h('i', { class: j <= step ? 'on' : '' })) : []));
    progress.style.width = ((i + 1) / slides.length) * 100 + '%';
    if (moved && (lecture.classList.contains('open') || notes.classList.contains('open'))) showNotes();
    clearTimeout(saveT);
    saveT = setTimeout(save, 150);
  }
  function save() { // the address and the place in this lecture, once the clicking pauses
    try { history.replaceState(null, '', '#' + (cur + 1) + (step ? '.' + step : '')); } catch (e) { /* file:// quirk */ }
    const p = store.get('powerlab-places') || {};
    p[here] = [cur + 1, slides.length, Date.now()];
    store.set('powerlab-places', p);
  }
  window.addEventListener('pagehide', () => { clearTimeout(saveT); if (cur >= 0) save(); menu.classList.remove('open'); msg.classList.remove('open'); }); // so that the browser's Back finds the slide, not the menu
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
      const css = getComputedStyle(box), r = box.getBoundingClientRect(), left = r.left + parseFloat(css.paddingLeft), right = r.right - parseFloat(css.paddingRight);
      box.querySelectorAll('.tex').forEach((e) => {
        e.style.fontSize = '';
        const b = Array.from(e.querySelectorAll('.katex-html .base'), (x) => x.getBoundingClientRect());
        const l = Math.min(...b.map((x) => x.left)), w = Math.max(...b.map((x) => x.right)) - l, room = right - (e.classList.contains('d') ? left : l);
        if (b.length && w > room) e.style.fontSize = Math.max(.55, .98 * room / w) + 'em';
      });
    });
  }
  let t0 = 0;
  function toggleLecture(on) { lecture.classList.toggle('open', on); fit(); showNotes(); }
  function toggleNotes() { notes.classList.toggle('open'); if (!t0) t0 = Date.now(); fit(); showNotes(); }
  setInterval(() => { if (t0 && notes.classList.contains('open')) { const s = Math.floor((Date.now() - t0) / 1000); nTime.textContent = Math.floor(s / 60) + ':' + String(s % 60).padStart(2, '0'); } }, 500);
  document.addEventListener('fullscreenchange', fit);

  // ---------- index of this lecture: consecutive slides with the same title share one entry ----------
  function buildToc() {
    if (toc.firstChild) return;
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
    help.innerHTML = '<kbd>→</kbd> <kbd>Space</kbd> next step · <kbd>←</kbd> back · <kbd>M</kbd> all lectures · <kbd>Shift</kbd>+<kbd>→</kbd> next lecture · <kbd>O</kbd> this index · <kbd>L</kbd> lecture notes · <kbd>N</kbd> speaker notes with timer (<kbd>T</kbd> restarts it) · <kbd>F</kbd> fullscreen · <kbd>D</kbd> dark/light · ' +
      '<kbd>B</kbd> black screen · type a number + <kbd>Enter</kbd> to jump · <kbd>Ctrl</kbd>+<kbd>P</kbd> save as PDF';
    toc.append(h('h4', null, meta.course + ' · ' + meta.topic), list, help);
    toc.addEventListener('click', (e) => { if (e.target === toc || e.target === list) toc.classList.remove('open'); });
  }
  function toggleToc() {
    buildToc();
    if (!toc.classList.toggle('open')) return;
    let mark = null;
    toc.querySelectorAll('a').forEach((a) => { a.classList.remove('cur'); if (a._i <= cur) mark = a; });
    if (mark) { mark.classList.add('cur'); mark.scrollIntoView({ block: 'nearest' }); }
  }

  // ---------- all lectures: menu, neighbours, last place ----------
  let data = null, tab = meta.course;
  const loaded = new Promise((ok) => { const s = h('script', { src: base + 'js/lectures.js' }); s.onload = () => { data = window.LECTURES; ok(data); }; s.onerror = () => ok(null); idle(() => document.head.append(s)); });
  const url = (p) => top + p + '/' + (location.protocol === 'file:' ? 'index.html' : '');
  const flat = (c) => c.lists.flatMap((l) => l.items);
  function beside(d) { // the lecture before and after this one in its course
    const c = data && data.find((x) => flat(x).some((it) => it[2] === here));
    if (!c) return null;
    const a = flat(c), i = a.findIndex((it) => it[2] === here);
    return a[i + d] || null;
  }
  const open = (p) => { save(); location.href = url(p); };
  function rows() {
    const c = data.find((x) => x.id === tab), places = store.get('powerlab-places') || {};
    menu._tabs.replaceChildren(...data.map((x) => { const b = h('button', { type: 'button', class: x.id === tab ? 'on' : '' }, x.id); b.addEventListener('click', () => { tab = x.id; rows(); }); return b; }));
    const out = [h('div', { class: 'cn' }, c.name)];
    c.lists.forEach((l, k) => {
      if (k || l.title !== 'Lectures') out.push(h('h4', null, l.title));
      l.items.forEach(([week, title, p]) => {
        const at = places[p], row = h('div', { class: 'rw' + (p === here ? ' cur' : '') }, h('span', { class: 'wk' }, week ? 'Week ' + week : 'Extra'), h('a', { href: url(p) }, title));
        if (at && at[0] > 1 && p !== here) row.append(h('a', { class: 'at', href: url(p) + '#' + at[0], title: 'Continue where you stopped' }, 'slide ' + at[0] + ' of ' + at[1]));
        else if (p === here) row.append(h('span', { class: 'at', style: 'padding:7px 10px;color:var(--muted)' }, 'open now'));
        out.push(row);
      });
    });
    menu._rows.replaceChildren(...out);
    const now = menu._rows.querySelector('.cur') || menu._rows.querySelector('.rw');
    menu._rows.scrollTop = 0;
    if (now) { now.scrollIntoView({ block: 'center' }); now.querySelector('a').focus({ preventScroll: true }); }
  }
  function openMenu() {
    loaded.then((d) => {
      if (!d) { location.href = '../' + (location.protocol === 'file:' ? 'index.html' : ''); return; }
      if (!menu.firstChild) {
        const links = h('span', null, h('a', { href: '../' + (location.protocol === 'file:' ? 'index.html' : '') }, 'Course page'), h('a', { href: top + (location.protocol === 'file:' ? 'index.html' : '') }, 'Home'));
        menu.append(h('div', { class: 'box' }, h('div', { class: 'mh' }, h('b', null, 'All lectures'), links), (menu._tabs = h('div', { class: 'tabs' })), (menu._rows = h('div', { class: 'rows' }))));
        menu.addEventListener('click', (e) => { if (e.target === menu) closeMenu(); });
        menu.addEventListener('pointerover', (e) => { const a = e.target.closest('a[href]'); if (a && !a._pre && location.protocol !== 'file:') { a._pre = 1; document.head.append(h('link', { rel: 'prefetch', href: a.href })); } });
      }
      tab = (data.find((x) => flat(x).some((it) => it[2] === here)) || data[0]).id;
      menu.classList.add('open');
      rows();
    });
  }
  const closeMenu = () => menu.classList.remove('open');
  function menuKey(e) {
    const a = Array.from(menu.querySelectorAll('.rw a:not(.at)')), i = a.indexOf(document.activeElement), t = data.findIndex((x) => x.id === tab);
    if (e.key === 'Escape' || e.key === 'm' || e.key === 'M') closeMenu();
    else if (e.key === 'ArrowDown') (a[i + 1] || a[0]).focus();
    else if (e.key === 'ArrowUp') (a[i - 1] || a.at(-1)).focus();
    else if (e.key === 'ArrowRight') { tab = data[(t + 1) % data.length].id; rows(); } else if (e.key === 'ArrowLeft') { tab = data[(t + data.length - 1) % data.length].id; rows(); } else return;
    e.preventDefault();
  }
  let msgT = 0;
  function say(text, action, fn) {
    msg.replaceChildren(text, btn(action, action, () => { msg.classList.remove('open'); fn(); }));
    msg.classList.add('open');
    clearTimeout(msgT);
    msgT = setTimeout(() => msg.classList.remove('open'), 7000);
  }
  loaded.then((d) => { // the last slide leads on
    if (!d) return;
    const end = slides.at(-1).querySelector('.tcenter'), a = beside(-1), b = beside(1);
    if (end) end.append(h('div', { class: 'golinks' }, ...[a && h('a', { href: url(a[2]) }, '← ' + a[1]), b && h('a', { class: 'next', href: url(b[2]) }, 'Next: ' + b[1] + ' →')].filter(Boolean)));
  });

  // ---------- printing: all slides and pictures ----------
  function prepareAll() { slides.forEach((s, i) => { ready(i); s.classList.add('near'); s.querySelectorAll('img[loading]').forEach((m) => { m.loading = 'eager'; }); }); }
  window.addEventListener('beforeprint', prepareAll);
  window.addEventListener('afterprint', neighbours);
  async function print() {
    say('Loading all pictures…', 'Cancel', () => { off = true; });
    let off = false;
    prepareAll();
    await Promise.race([Promise.all(Array.from(deck.querySelectorAll('img'), (m) => (m.complete ? 0 : new Promise((r) => { m.addEventListener('load', r); m.addEventListener('error', r); })))), new Promise((r) => setTimeout(r, 15000))]);
    msg.classList.remove('open');
    if (!off) window.print();
  }

  // ---------- keyboard ----------
  let typed = '', typedT = 0;
  document.addEventListener('keydown', (e) => {
    if (menu.classList.contains('open')) { menuKey(e); return; }
    if ((e.ctrlKey || e.metaKey) && (e.key === 'p' || e.key === 'P')) { e.preventDefault(); print(); return; }
    if (e.ctrlKey || e.metaKey || e.altKey) return;
    const k = e.key;
    if (/^(BUTTON|A)$/.test(e.target.tagName) && (k === ' ' || k === 'Enter')) return;
    if (black.classList.contains('on') && !['b', 'B', '.'].includes(k)) { black.classList.remove('on'); e.preventDefault(); return; }
    if (e.shiftKey && (k === 'ArrowRight' || k === 'ArrowLeft')) { const x = beside(k === 'ArrowRight' ? 1 : -1); if (x) open(x[2]); e.preventDefault(); return; }
    switch (k) {
      case 'ArrowRight': case 'ArrowDown': case 'PageDown': case ' ': next(); break;
      case 'ArrowLeft': case 'ArrowUp': case 'PageUp': case 'Backspace': prev(); break;
      case 'Home': go(0, 0); break;
      case 'End': go(slides.length - 1, 0); break;
      case 'm': case 'M': openMenu(); break;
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

  // after a click in an animation, video or interactive page the keys go there: bring them back
  function takeFocus() { if (document.activeElement && document.activeElement.tagName === 'IFRAME') document.activeElement.blur(); window.focus(); }
  window.addEventListener('message', (e) => { // from shared/js/embed.js
    const d = e.data;
    if (!d || d.powerlab !== 'key' || typeof d.key !== 'string' || !Array.from(deck.querySelectorAll('iframe')).some((f) => f.contentWindow === e.source)) return;
    takeFocus();
    document.body.dispatchEvent(new KeyboardEvent('keydown', { key: d.key, shiftKey: !!d.shiftKey, bubbles: true, cancelable: true }));
  });
  document.addEventListener('mousemove', () => { const f = document.activeElement; if (f && f.tagName === 'IFRAME' && /^https?:/.test(f.dataset.src || '')) takeFocus(); }); // other websites send no keys: enough to move the mouse out of the video

  // ---------- mouse and touch ----------
  nb.append(btn('☰ Lectures', 'All lectures (M)', openMenu, 'main'), btn('◀', 'Back (←)', prev), btn('Index', 'Slides of this lecture (O)', toggleToc), btn('▶', 'Next (→)', next));
  let mouseT = 0;
  document.addEventListener('mousemove', () => { if (!mouseT) document.body.classList.add('mouse'); clearTimeout(mouseT); mouseT = setTimeout(() => { mouseT = 0; document.body.classList.remove('mouse'); }, 1800); });
  let touch = null;
  document.addEventListener('touchstart', (e) => { touch = e.touches.length === 1 && !e.target.closest('button, a, #toc, #lecture, #notes, #menu') ? { x: e.touches[0].clientX, y: e.touches[0].clientY } : null; }, { passive: true });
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
  const was = (store.get('powerlab-places') || {})[here];
  const fresh = !location.hash && was && was[0] > 1 && was[0] < slides.length;
  start();
  if (lecture.classList.contains('open')) showNotes();
  if (fresh) say('You were at slide ' + was[0] + '.', 'Continue', () => go(was[0] - 1, 0));
})();

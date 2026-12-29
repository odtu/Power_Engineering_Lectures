// Runs inside the browser (passed to page.evaluate, so it must be self-contained).
// Turns the parsed markdown of one deck into slides: finds the title, separates text from figures,
// then measures the text and picks the layout and text size that use the 1600 × 900 slide best.
export async function buildSlides({ topic, slides, media, frames, root }) {
  const W = 1472, warn = [], out = [];
  const deck = document.getElementById('deck');
  await document.fonts.ready;
  const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  const plain = (e) => { // text of an element, with simple math made readable
    const c = e.cloneNode(true);
    c.querySelectorAll('.tex').forEach((t) => { t.textContent = t.textContent.replace(/\\(mathrm|textrm|text|mathcal|vec|hat|tilde|bar)\b/g, '').replace(/\\([a-zA-Z]+)/g, '$1').replace(/[\\{}$]/g, ''); });
    return c.textContent.replace(/\s+/g, ' ').trim();
  };
  // sizes of local images
  await Promise.all(Object.values(media).filter((m) => m.src && !m.w).map((m) => new Promise((done) => {
    const i = new Image();
    i.onload = () => { m.w = i.naturalWidth; m.h = i.naturalHeight; done(); };
    i.onerror = () => { m.w = 800; m.h = 600; warn.push('cannot size ' + m.src); done(); };
    i.src = new URL(m.src, location.origin + root).href;
  })));

  const lvl = (n) => (n <= 2 ? 't1' : n === 3 ? 't2' : 't3');
  const setStep = (e, k) => { if (k) e.dataset.step = k; };
  const el = (html) => { const t = document.createElement('template'); t.innerHTML = html.trim(); return t.content.firstElementChild; };

  // ---------- one slide: markdown chunks -> title, text blocks, figures ----------
  let prevTitle = topic;
  function read(chunks) {
    const text = [], med = [];
    let step = 0, title = null, first = true, mediaFirst = null;
    chunks.forEach((c) => {
      const box = document.createElement('div');
      box.innerHTML = c.html;
      box.querySelectorAll('script, style').forEach((e) => e.remove());
      box.querySelectorAll('span.meta').forEach((e) => e.replaceWith('·'));
      if (!box.textContent.trim() && !box.querySelector('img, iframe, table')) return;
      const k = step, blocks = [];
      const takeMedia = (e) => {
        const a = e.closest('a');
        if (e.tagName === 'IFRAME') med.push({ kind: 'frame', src: frames[e.getAttribute('src')] || e.getAttribute('src'), step: k });
        else {
          const m = media[(e.getAttribute('src') || '').trim()] || media[(e.getAttribute('src') || '').trim().replace(/&/g, '&amp;')];
          if (!m) { warn.push('unknown image ' + e.getAttribute('src')); return; }
          med.push({ kind: 'img', ...m, step: k, asked: parseFloat(e.style.width) || 0, link: a ? a.href : null });
        }
        if (mediaFirst === null) mediaFirst = !text.length && blocks.length <= (first && blocks[0] && /^H/.test(blocks[0].tagName) ? 1 : 0);
        (a && !a.textContent.trim() && a.children.length === 1 ? a : e).remove();
      };
      const walk = (node) => {
        for (const n of [...node.childNodes]) {
          if (n.nodeType === 3) { if (n.textContent.trim()) { const p = document.createElement('p'); p.append(n.cloneNode()); blocks.push(p); } continue; }
          if (n.nodeType !== 1) continue;
          if (n.tagName === 'DIV') { walk(n); continue; }
          if (n.tagName === 'TABLE' || (n.querySelector && n.querySelector('table') && !/^[UO]L$/.test(n.tagName))) {
            const t = n.tagName === 'TABLE' ? n : n.querySelector('table');
            t.removeAttribute('style'); t.className = 'tb';
            t.querySelectorAll('[class], [style]').forEach((e) => { e.removeAttribute('class' ); e.removeAttribute('style'); });
            blocks.push(t); continue;
          }
          const ms = n.matches('img, iframe') ? [n] : [...n.querySelectorAll('img, iframe')];
          ms.forEach(takeMedia);
          if (n.matches('img, iframe')) continue;
          if (n.textContent.trim() || n.querySelector('.tex')) blocks.push(/^(A|SPAN|B|STRONG|EM|I|CODE|BR)$/.test(n.tagName) ? Object.assign(document.createElement('p'), { innerHTML: n.outerHTML }) : n);
        }
      };
      // tables keep the math spans: their class must survive the clean-up above
      box.querySelectorAll('table .tex').forEach((e) => { const x = document.createElement('tex-' + (e.classList.contains('d') ? 'd' : 'i')); x.textContent = e.textContent; e.replaceWith(x); });
      walk(box);
      blocks.forEach((b) => b.querySelectorAll('tex-i, tex-d').forEach((x) => { const s = document.createElement('span'); s.className = x.tagName === 'TEX-D' ? 'tex d' : 'tex'; s.textContent = x.textContent; x.replaceWith(s); }));

      let used = false;
      blocks.forEach((b, i) => {
        const h = /^H([1-6])$/.exec(b.tagName);
        const t = plain(b);
        const item = h && /^\s*([-*•]\s+|-(?=[A-Z][a-z]))/.test(b.firstChild && b.firstChild.nodeType === 3 ? b.firstChild.textContent : '');
        if (first) {
          first = false;
          if (h && !item && !/^(or|and|then|so|thus)$/i.test(t) && !/^\(?([a-hivx]{1,3}|\d)\)\s/i.test(t) && (+h[1] <= 2 ? t.length <= 110 : t.length <= 60) && !b.querySelector('.tex.d')) { title = b; return; }
        }
        used = true;
        const last = text.at(-1);
        // "--" in the middle of a line: the next words appear on the same line
        if (i === 0 && c.glue && b.tagName === 'P' && last && !last.table && !last.list) {
          const s = document.createElement('span');
          s.innerHTML = b.innerHTML;
          setStep(s, k);
          last.el.append(' ', s);
          last.lead = true;
          return;
        }
        if (b.tagName === 'TABLE') { text.push({ el: b, step: k, table: true, n: 9 }); return; }
        if (item || /^[UO]L$/.test(b.tagName)) {
          let items;
          if (item) {
            b.firstChild.textContent = b.firstChild.textContent.replace(/^\s*[-*•]\s*/, '');
            const li = document.createElement('li'); li.className = lvl(+h[1]); li.innerHTML = b.innerHTML; items = [li];
          } else items = [...b.children];
          if (!item) b.querySelectorAll('li').forEach((li) => {
            [...li.children].forEach((x) => {
              const q = /^H([1-6])$/.exec(x.tagName);
              if (!q && x.tagName !== 'P') return;
              if (q && !li.className) li.className = lvl(+q[1]);
              if (li.querySelectorAll(':scope > h1, :scope > h2, :scope > h3, :scope > h4, :scope > h5, :scope > h6, :scope > p').length > 1) {
                const p = document.createElement('p'); if (q) p.className = lvl(+q[1]); p.innerHTML = x.innerHTML; x.replaceWith(p);
              } else x.replaceWith(...x.childNodes);
            });
          });
          items = items.filter((li) => li.textContent.trim());
          items.forEach((li) => setStep(li, k));
          const tag = b.tagName === 'OL' ? 'OL' : 'UL';
          if (last && last.list && last.el.tagName === tag) last.el.append(...items);
          else { const u = document.createElement(tag); if (b.start > 1) u.start = b.start; u.append(...items); if (items.length) text.push({ el: u, step: 0, list: true, n: 8 }); }
          return;
        }
        if (h) {
          const n = +h[1];
          const p = document.createElement(n === 1 ? 'div' : 'p');
          p.className = n === 1 ? 'callout' : lvl(n);
          p.innerHTML = b.innerHTML;
          text.push({ el: p, step: k, n, len: t.length, raw: t, head: true, mathOnly: !t.replace(plain({ cloneNode: () => { const d = document.createElement('div'); b.querySelectorAll('.tex').forEach((x) => d.append(x.cloneNode(true), ' ')); return d; } }), '').trim() && !!b.querySelector('.tex') });
          return;
        }
        text.push({ el: b, step: k, n: 7 });
      });
      const madeStep = med.some((m) => m.step === k) || used || (title && step === 0);
      if (madeStep) step = k + 1;
    });
    // a short heading that introduces deeper text becomes a sub-heading
    text.forEach((b, i) => {
      const nx = text[i + 1];
      if (b.lead) { // "Conductors: copper, …" — the part before the added words is the label
        const lab = [...b.el.childNodes].filter((n) => !(n.nodeType === 1 && n.dataset && n.dataset.step));
        const t = lab.map((n) => n.textContent).join('').trim();
        if (b.head && b.n > 1 && t.length <= 40 && !b.el.querySelector('.tex:not([data-step] .tex)') && /[:=]$/.test(t)) { const s = document.createElement('b'); s.textContent = t; b.el.replaceChildren(s, ' ', ...[...b.el.childNodes].filter((n) => !lab.includes(n)).flatMap((n) => [n, ' '])); }
        return;
      }
      if (b.head && b.n > 1 && nx && nx.n > b.n && b.len <= 60 && !b.el.querySelector('.tex, a') && !/^[(\-=]/.test(b.raw) && !/[.?!]$/.test(b.raw)) {
        const h = document.createElement('h3');
        if (b.n > 2) h.className = lvl(b.n);
        h.innerHTML = b.el.innerHTML;
        b.el = h;
      }
      if (b.head && b.n === 1 && nx && nx.n > 1 && b.len <= 60 && !b.mathOnly) { const h = document.createElement('h3'); h.innerHTML = b.el.innerHTML; b.el = h; }
    });
    text.forEach((b) => { if (!b.list) setStep(b.el, b.step); });
    if (title) prevTitle = { html: title.innerHTML.replace(/\s*:\s*$/, ''), text: plain(title).replace(/\s*:\s*$/, '') };
    return { title: title ? prevTitle : (typeof prevTitle === 'string' ? { html: esc(prevTitle), text: prevTitle } : prevTitle), text: text.map((b) => b.el), med, mediaFirst };
  }

  // ---------- measuring ----------
  const probe = document.createElement('section');
  probe.className = 'slide active';
  deck.append(probe);
  const render = (r) => r.querySelectorAll('.tex').forEach((e) => { let s = e.textContent; if (/\\(frac|int|iint|oint|sum|prod)/.test(s)) s = '\\displaystyle ' + s; try { katex.render(s, e, { displayMode: e.classList.contains('d'), throwOnError: true, strict: false }); } catch (x) { warn.push('math: ' + x.message.slice(0, 140) + ' in ' + s.slice(0, 80)); katex.render(s, e, { displayMode: e.classList.contains('d'), throwOnError: false, strict: false }); } });

  const aspect = (m) => (m.kind === 'frame' ? (/youtu/.test(m.src) ? 16 / 9 : 1.75) : m.gone ? 3 : (m.w || 4) / (m.h || 3));
  const maxW = (m) => (m.kind === 'frame' ? 1e4 : m.gone ? 420 : /\.svg(\?|$)/i.test(m.src) ? 1e4 : Math.max(m.w * 1.9, m.asked * 1.6));
  // best grid for the figures in a w × h box: returns the covered area and the number of columns
  function grid(med, w, h) {
    let best = { area: -1, cols: 1 };
    for (let cols = 1; cols <= Math.min(4, med.length); cols++) {
      const rows = Math.ceil(med.length / cols);
      const cw = (w - 22 * (cols - 1)) / cols, ch = (h - 16 * (rows - 1)) / rows;
      let area = 0;
      for (const m of med) { const r = aspect(m), credit = m.credit ? 20 : 0, iw = Math.min(cw, (ch - credit) * r, maxW(m)); area += iw * iw / r; }
      if (area > best.area) best = { area, cols };
    }
    return best;
  }

  function frameHtml(m, title) {
    const st = m.step ? ` data-step="${m.step}"` : '';
    if (m.kind === 'frame') {
      const yt = /youtu/.test(m.src), live = /interactive\//.test(m.src);
      return `<div class="embed${yt ? ' video' : live ? ' live' : ''}"${st}><iframe data-src="${esc(m.src)}" title="${esc(title)}" allowfullscreen></iframe></div>`;
    }
    if (m.gone) return `<figure class="fig gone"${st}>Image no longer online<br><a class="credit" href="${esc(m.href)}" target="_blank" rel="noopener">${esc(m.credit)}</a></figure>`;
    const cap = maxW(m);
    const img = `<img loading="lazy" src="${esc(m.src)}" alt="${esc(title)}" style="--w:${cap > 1472 ? '100%' : Math.round(cap) + 'px'}">`;
    const credit = m.credit ? `<a class="credit" href="${esc(m.href)}" target="_blank" rel="noopener">${esc(m.credit)}</a>` : '';
    return `<figure class="fig"${st}>${img}${credit}</figure>`;
  }

  const SIZES = [1.2, 1.1, 1, 0.92, 0.85, 0.78, 0.7, 0.62];
  function layout(s) {
    const { title, text, med, mediaFirst } = s;
    probe.innerHTML = `<div class="sh"><div><div class="kicker"><b>${esc(topic)}</b></div><h2>${title.html}</h2></div><div class="logos" style="width:140px;height:46px"></div></div><div class="body"><div class="txt"></div></div>`;
    render(probe.querySelector('h2'));
    const body = probe.querySelector('.body'), txt = probe.querySelector('.txt');
    const H = body.getBoundingClientRect().height;
    txt.append(...text.map((e) => e.cloneNode(true)));
    render(txt);
    const measure = (w, fs) => {
      body.className = 'body'; body.style.cssText = `--fs:${fs}; display:block; width:${w}px`;
      const right = txt.getBoundingClientRect().left + w + 2;
      const wide = [...txt.querySelectorAll('.katex-html .base')].some((e) => e.getBoundingClientRect().right > right) || txt.scrollWidth > w + 2;
      return { h: txt.getBoundingClientRect().height, wide };
    };
    if (!med.length) {
      { const m = measure(W, 1.28); if (m.h <= H * 0.72 && !m.wide) return { cls: 'l-text', fs: 1.28 }; }
      for (const fs of SIZES) { const m = measure(W, fs); if (m.h <= H - 14 && !m.wide) { if (fs >= 0.85) return { cls: 'l-text', fs }; break; } }
      if (text.length > 1 || text[0].children.length > 3) {
        for (const fs of SIZES.slice(2)) {
          const w = (W - 44) / 2; measure(w, fs);
          const hs = [...txt.children].map((e) => e.getBoundingClientRect().height + 16 * fs);
          const total = hs.reduce((a, b) => a + b, 0);
          let a = 0, cut = 0; while (cut < hs.length && a + hs[cut] <= Math.max(total / 2, hs[0]) + 1) a += hs[cut++];
          for (const k of [cut, cut + 1]) {
            const l = hs.slice(0, k).reduce((x, y) => x + y, 0), r = total - l;
            if (k > 0 && k < hs.length && Math.max(l, r) <= H - 14 && !measure(w, fs).wide) return { cls: 'l-text2', fs, cut: k };
          }
        }
      }
      for (const fs of SIZES) { const m = measure(W, fs); if (m.h <= H - 14) return { cls: 'l-text', fs }; }
      return null;
    }
    if (!text.length) return { cls: 'l-fig', fs: 1, cols: grid(med, W, H).cols };
    let best = null;
    const wFig = med.some((m) => m.kind === 'frame') ? 1.5 : 1;
    const consider = (cls, tw, figs) => {
      for (const fs of SIZES) {
        const m = measure(tw, fs);
        if (m.wide || m.h > (cls === 'l-stack' ? H * 0.62 : H)) continue;
        const [w, h] = figs(m.h);
        const g = grid(med, w, h);
        const score = wFig * g.area / (W * H) + 0.55 * Math.min(fs, 1.1) + (fs < 0.85 ? -0.25 : 0);
        if (!best || score > best.score) best = { cls, fs, cols: g.cols, score };
      }
    };
    consider('l-stack', W, (h) => [W, H - h - 22]);
    consider('l-split', (W - 44) * 5 / 12, () => [(W - 44) * 7 / 12, H]);
    consider('l-split even', (W - 44) / 2, () => [(W - 44) / 2, H]);
    consider('l-split wide', (W - 44) * 7 / 12, () => [(W - 44) * 5 / 12, H]);
    if (best && best.cls === 'l-stack' && mediaFirst) best.below = true;
    return best;
  }

  const ser = (e) => e.outerHTML.replace(/ class=""/g, '').replace(/\s*\n\s*/g, ' ').replace(/<\/li><li/g, '</li>\n        <li').replace(/<\/tr><tr/g, '</tr>\n        <tr');
  function write(s, L) {
    const t = s.title;
    const txt = (els) => `<div class="txt">\n      ${els.map(ser).join('\n      ')}\n    </div>`;
    const med = s.med.length ? `<div class="med${L.cols > 1 ? ' c' + L.cols : ''}">\n      ${s.med.map((m) => frameHtml(m, t.text)).join('\n      ')}\n    </div>` : '';
    const parts = !s.med.length ? (L.cut ? [txt(s.text.slice(0, L.cut)), txt(s.text.slice(L.cut))] : [txt(s.text)]) : !s.text.length ? [med] : L.below ? [med, txt(s.text)] : [txt(s.text), med];
    const style = [L.fs !== 1 ? `--fs:${L.fs}` : '', L.below ? 'grid-template-rows:minmax(0,1fr) auto' : ''].filter(Boolean).join('; ');
    out.push(`<section class="slide" data-title="${esc(t.text)}">
  <div class="sh"><div><div class="kicker"><b>${esc(topic)}</b></div><h2>${t.html}</h2></div></div>
  <div class="body ${L.cls}"${style ? ` style="${style}"` : ''}>
    ${parts.join('\n    ')}
  </div>
</section>`);
  }

  // too much for one slide: share the blocks over two, and let the steps of the second start again from zero
  function place(s, depth = 0) {
    if (!s.text.length && !s.med.length) { // only a title: a section opener
      out.push(`<section class="slide" data-title="${esc(s.title.text)}">
  <div class="sh"><div><div class="kicker"><b>${esc(topic)}</b></div><h2>${s.title.html}</h2></div></div>
  <div class="body l-text"></div>
</section>`);
      return;
    }
    const L = layout(s);
    if (L && (L.fs >= 0.7 || depth > 2)) return write(s, L);
    if (s.text.length + s.med.length < 2 || depth > 2) { warn.push('does not fit: ' + s.title.text); return write(s, L || { cls: s.med.length ? 'l-split' : 'l-text', fs: 0.62, cols: 1 }); }
    const rebase = (x) => {
      const st = [...x.text.flatMap((e) => [e, ...e.querySelectorAll('[data-step]')]).filter((e) => e.dataset.step).map((e) => +e.dataset.step), ...x.med.map((m) => m.step)];
      const free = x.text.some((e) => !e.dataset.step && !e.querySelector('[data-step]')) || x.med.some((m) => !m.step);
      const min = free ? 0 : Math.min(...st);
      if (min) { x.text.flatMap((e) => [e, ...e.querySelectorAll('[data-step]')]).forEach((e) => { if (e.dataset.step) { const v = +e.dataset.step - min; if (v > 0) e.dataset.step = v; else delete e.dataset.step; } }); x.med.forEach((m) => { m.step = Math.max(0, m.step - min); }); }
      return x;
    };
    const cut = Math.ceil(s.text.length / 2) || 0, mc = Math.ceil(s.med.length / 2);
    const a = { ...s, text: s.text.slice(0, cut), med: s.text.length > 1 ? s.med.slice(0, mc) : s.med.slice(0, mc) };
    const b = { ...s, text: s.text.slice(cut), med: s.med.slice(mc) };
    warn.push('split in two: ' + s.title.text);
    place(a, depth + 1);
    if (b.text.length || b.med.length) place(rebase(b), depth + 1);
  }

  for (const chunks of slides) {
    try { place(read(chunks)); } catch (e) { warn.push('ERROR ' + (e.stack || e).toString().slice(0, 300)); }
  }
  probe.remove();
  return { html: out.join('\n\n'), count: out.length + 2, warn };
}

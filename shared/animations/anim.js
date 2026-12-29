/* anim.js — small kit for the PowerLab lecture animations (no dependencies).
   Anim({ w: 1000, h: 480, controls: { f: ['Frequency f', 10, 100, 1, 50, ' Hz'], mode: { label: 'Load', options: { r: 'R', l: 'L' }, value: 'r' } },
          speed: 1, info: (p) => 'P = <b>…</b>', draw(g, t, p) { … } })
   draw() paints one frame on a w × h area: t = seconds of animation time, p = values of the controls, g = drawing helpers.
   Sliders are [label, min, max, step, value, unit]. Space plays or pauses. */
(function () {
  'use strict';
  const C = { ink: '#222222', grey: '#7a7a7a', light: '#c9c9c9', soft: '#eeeeee', red: '#cf0a2c', blue: '#1f4e9c', green: '#2e7d32', orange: '#d97706', purple: '#7b3fa0', steel: '#d9dde3', a: '#cf0a2c', b: '#d97706', c: '#1f4e9c' };
  const FONT = 'Calibri, Carlito, "Segoe UI", system-ui, sans-serif', MATH = '"Cambria Math", Cambria, "Times New Roman", serif';
  const el = (tag, cls, html) => { const e = document.createElement(tag); if (cls) e.className = cls; if (html != null) e.innerHTML = html; return e; };
  window.Anim = function (o) {
    const wrap = el('main'), cv = el('canvas'), bar = el('div', 'bar'), info = el('div', 'info'), p = {};
    cv.setAttribute('role', 'img'); cv.setAttribute('aria-label', document.title);
    if (!/[?&]embed/.test(location.search)) wrap.append(el('h1', '', document.title));
    wrap.append(cv, bar); if (o.info) wrap.append(info); document.body.append(wrap);
    let t = 0, last = 0, on = !matchMedia('(prefers-reduced-motion: reduce)').matches, k = 1;
    const play = el('button', 'play', '');
    const setPlay = (v) => { on = v; play.textContent = on ? 'Pause' : 'Play'; last = 0; if (on) requestAnimationFrame(frame); else paint(); };
    if (o.draw.length !== 1 && o.still !== true) { play.onclick = () => setPlay(!on); bar.append(play); }
    for (const [key, c] of Object.entries(o.controls || {})) {
      if (Array.isArray(c)) {
        const [label, min, max, step, value, unit = ''] = c; p[key] = value;
        const lab = el('label', 'sl', `<span>${label}</span>`), inp = el('input'), val = el('b');
        Object.assign(inp, { type: 'range', min, max, step, value }); const show = () => { val.innerHTML = String(+(+inp.value).toFixed(4)).replace('-', '−') + unit; };
        inp.oninput = () => { p[key] = +inp.value; show(); paint(); }; show(); lab.append(inp, val); bar.append(lab);
      } else {
        p[key] = c.value; const s = el('div', 'seg', `<span>${c.label || ''}</span>`);
        for (const [v, text] of Object.entries(c.options)) { const b = el('button', v === c.value ? 'on' : '', text); b.onclick = () => { p[key] = v; s.querySelectorAll('button').forEach((x) => x.classList.toggle('on', x === b)); paint(); }; s.append(b); }
        bar.append(s);
      }
    }
    const x = cv.getContext('2d');
    const g = {
      ctx: x, C, W: o.w, H: o.h,
      line(pts, color = C.ink, w = 2.5, dash) { x.beginPath(); pts.forEach(([a, b], i) => (i ? x.lineTo(a, b) : x.moveTo(a, b))); x.strokeStyle = color; x.lineWidth = w; x.lineJoin = x.lineCap = 'round'; x.setLineDash(dash || []); x.stroke(); x.setLineDash([]); },
      poly(pts, fill, stroke, w = 1.8) { x.beginPath(); pts.forEach(([a, b], i) => (i ? x.lineTo(a, b) : x.moveTo(a, b))); x.closePath(); if (fill) { x.fillStyle = fill; x.fill(); } if (stroke) { x.strokeStyle = stroke; x.lineWidth = w; x.stroke(); } },
      circle(cx, cy, r, fill, stroke, w = 1.8) { x.beginPath(); x.arc(cx, cy, r, 0, 2 * Math.PI); if (fill) { x.fillStyle = fill; x.fill(); } if (stroke) { x.strokeStyle = stroke; x.lineWidth = w; x.stroke(); } },
      arc(cx, cy, r, a0, a1, color = C.ink, w = 1.6) { x.beginPath(); x.arc(cx, cy, r, -a0, -a1, a1 > a0); x.strokeStyle = color; x.lineWidth = w; x.stroke(); }, // angles in radians, anticlockwise like in maths
      arrow(x0, y0, x1, y1, color = C.ink, w = 3) {
        const L = Math.hypot(x1 - x0, y1 - y0); if (L < 1.5) return; const s = Math.min(6 + 3 * w, L * .7), a = Math.atan2(y1 - y0, x1 - x0), q = (r, d) => [x1 + r * Math.cos(a + d), y1 + r * Math.sin(a + d)];
        g.line([[x0, y0], q(-s * .8, 0)], color, w); g.poly([[x1, y1], q(-s, .38), q(-s, -.38)], color);
      },
      // text with subscripts "v_a", "i_{Ld}"; { math: true } sets it in italics
      text(s, px, py, { color = C.ink, size = 20, align = 'left', math = false, bold = false } = {}) {
        const parts = String(s).split(/_(?:\{([^}]*)\}|(\w))/), runs = [];
        for (let i = 0; i < parts.length; i += 3) { if (parts[i]) runs.push([parts[i], 0]); if (parts[i + 1] || parts[i + 2]) runs.push([parts[i + 1] || parts[i + 2], 1]); }
        const f = (sub) => `${bold ? '700 ' : ''}${math ? 'italic ' : ''}${sub ? size * .7 : size}px ${math ? MATH : FONT}`; let w = 0;
        for (const r of runs) { x.font = f(r[1]); r[2] = x.measureText(r[0]).width; w += r[2]; }
        let q = align === 'center' ? px - w / 2 : align === 'right' ? px - w : px; x.fillStyle = color; x.textAlign = 'left'; x.textBaseline = 'middle';
        for (const r of runs) { x.font = f(r[1]); x.fillText(r[0], q, py + (r[1] ? size * .28 : 0)); q += r[2]; }
      },
      // time axes in a box: const a = g.axes(x, y, w, h, [0, T], [-1, 1], 't', 'v'); a.plot(f, color); a.at(t, v) gives a point
      axes(ax, ay, aw, ah, [x0, x1], [y0, y1], xl = '', yl = '') {
        const X = (v) => ax + (v - x0) / (x1 - x0) * aw, Y = (v) => ay + ah - (v - y0) / (y1 - y0) * ah, z = Y(Math.max(y0, Math.min(y1, 0)));
        g.arrow(ax, z, ax + aw + 18, z, C.ink, 1.4); g.arrow(ax, ay + ah, ax, ay - 14, C.ink, 1.4); g.text(xl, ax + aw + 26, z + 16, { math: true, size: 18, align: 'center' }); g.text(yl, ax - 8, ay - 8, { math: true, size: 19, align: 'right' });
        return { X, Y, at: (u, v) => [X(u), Y(v)], plot(f, color = C.red, w = 2.6, from = x0, to = x1, n = 400) { const q = []; for (let i = 0; i <= n; i++) { const u = from + (to - from) * i / n; q.push([X(u), Y(f(u))]); } g.line(q, color, w); },
          cursor(u, color = C.grey) { g.line([[X(u), ay], [X(u), ay + ah]], color, 1.2, [5, 5]); }, dot(u, v, color) { g.circle(X(u), Y(v), 6, color, '#fff', 2); }, tick(u, s) { g.line([[X(u), z - 4], [X(u), z + 4]], C.ink, 1.4); g.text(s, X(u), z + 17, { size: 16, align: 'center' }); } };
      },
      // dots moving along a path show a current: phase = distance in pixels (e.g. 60 * t)
      flow(pts, phase, color = C.orange, gap = 26, r = 4) {
        const seg = []; let L = 0; for (let i = 1; i < pts.length; i++) { const d = Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]); seg.push([L, d, i]); L += d; }
        for (let s = ((phase % gap) + gap) % gap; s < L; s += gap) { const [b, d, i] = seg.find(([b0, d0]) => s <= b0 + d0) || seg.at(-1), u = (s - b) / d; g.circle(pts[i - 1][0] + u * (pts[i][0] - pts[i - 1][0]), pts[i - 1][1] + u * (pts[i][1] - pts[i - 1][1]), r, color); }
      },
      // closed magnetic core with depth: front face x, y, w, h with limbs q wide, depth (dx, dy) to the upper right
      core3d(x0, y0, w, h, q, dx = 26, dy = -18) {
        const f = (pts, c) => g.poly(pts, c, C.ink, 1.6), a = x0 + q, b = x0 + w - q, u = y0 + q, v = y0 + h - q;
        f([[x0, y0], [x0 + w, y0], [x0 + w + dx, y0 + dy], [x0 + dx, y0 + dy]], '#eef0f3'); f([[x0 + w, y0], [x0 + w + dx, y0 + dy], [x0 + w + dx, y0 + h + dy], [x0 + w, y0 + h]], '#b4bac4');
        f([[x0, y0], [x0 + w, y0], [x0 + w, y0 + h], [x0, y0 + h]], C.steel); f([[a, u], [b, u], [b, v], [a, v]], '#fff'); f([[a, u], [a + dx, u], [a + dx, v + dy], [a, v]], '#b4bac4'); f([[a, v], [a + dx, v + dy], [b, v + dy], [b, v]], '#eef0f3');
      },
      // round wire
      tube(pts, color = C.orange, w = 4.6) { g.line(pts, '#5b3204', w + 2.4); g.line(pts, color, w); },
      // turns around a vertical limb between xl and xr; ys = heights where each turn starts. from 'left': front to the right, back along the side, behind;
      // from 'right': the mirror image, for a winding whose leads are on the right
      turns(xl, xr, ys, { dx = 26, dy = -18, color, from = 'left' } = {}) {
        for (const q of ys) g.tube(from === 'left'
          ? [[xl + 1, q - 6], [xl - 4, q - 4], [xl - 5, q - 1], [xl, q], [xr, q + 5], [xr + 4, q + 3], [xr + dx + 2, q + 5 + dy], [xr + dx + 4, q + 8 + dy], [xr + dx + 1, q + 11 + dy]]
          : [[xr + dx + 1, q - 6 + dy], [xr + dx + 4, q - 3 + dy], [xr + dx + 2, q + dy], [xr + 4, q - 2], [xr, q], [xl, q + 5], [xl - 5, q + 6], [xl - 4, q + 9], [xl + 1, q + 11]], color);
      },
      // turns around a horizontal limb between yt (top) and yb: up the front, back over the top face
      turnsTop(xs, yt, yb, { dx = 26, dy = -18, color } = {}) { for (const u of xs) g.tube([[u - 9, yb - 1], [u - 6, yb + 4], [u - 2, yb + 4], [u, yb], [u + 4, yt], [u + 6, yt - 3], [u + 5 + dx, yt + dy - 3], [u + 9 + dx, yt + dy - 3], [u + 10 + dx, yt + dy + 1]], color); },
      wire(cx, cy, r, dir, color = C.orange) { g.circle(cx, cy, r, '#fff', color, 2.4); if (dir > 0) g.circle(cx, cy, r * .3, color); else if (dir < 0) { const q = r * .6; g.line([[cx - q, cy - q], [cx + q, cy + q]], color, 2.4); g.line([[cx - q, cy + q], [cx + q, cy - q]], color, 2.4); } }, // conductor: current out (+), in (-)
    };
    function paint() {
      x.setTransform(k, 0, 0, k, 0, 0); x.clearRect(0, 0, o.w, o.h);
      o.draw(g, t, p); if (o.info) info.innerHTML = o.info(p, t);
    }
    function frame(now) { if (!on) return; if (last) t += Math.min(.1, (now - last) / 1000) * (o.speed || 1); last = now; paint(); requestAnimationFrame(frame); }
    function size() {
      const room = innerHeight - (wrap.offsetHeight - cv.offsetHeight) - 4, wd = Math.min(wrap.clientWidth - 24, Math.max(160, room) * o.w / o.h), d = window.devicePixelRatio * 1.5;
      cv.style.width = wd + 'px'; cv.style.height = wd * o.h / o.w + 'px'; k = wd / o.w * d; cv.width = Math.round(wd * d); cv.height = Math.round(wd * o.h / o.w * d); paint();
    }
    paint(); addEventListener('resize', size); size(); requestAnimationFrame(size); setPlay(on);
    addEventListener('keydown', (e) => { if (e.key === ' ' && e.target.tagName !== 'BUTTON') { e.preventDefault(); setPlay(!on); } });
    return { set(time) { t = time; paint(); }, p };
  };
})();

// parts shared by the c1_… animations; every function takes the drawing helpers g of anim.js first
const c1 = {
  num: (v, d = 0) => (Math.abs(v) < .5 * 10 ** -d ? 0 : v).toFixed(d).replace('-', '−'),
  mix(a, b, k) { const h = (s) => [1, 3, 5].map((i) => parseInt(s.slice(i, i + 2), 16)), p = h(a), q = h(b); k = Math.max(0, Math.min(1, k)); return '#' + p.map((v, i) => Math.round(v + (q[i] - v) * k).toString(16).padStart(2, '0')).join(''); },
  tint(g, x, y, w, h, c, r = 10, edge) { const q = g.ctx; q.beginPath(); q.roundRect(x, y, w, h, r); q.fillStyle = c; q.fill(); if (edge) { q.strokeStyle = edge; q.lineWidth = 1.6; q.stroke(); } },
  glow(g, x, y, r, k, rgb = '240,90,20') { if (k < .01) return; const q = g.ctx, f = q.createRadialGradient(x, y, r * .06, x, y, r); f.addColorStop(0, `rgba(${rgb},${Math.min(.85, k)})`); f.addColorStop(1, `rgba(${rgb},0)`); q.fillStyle = f; q.fillRect(x - r, y - r, 2 * r, 2 * r); },
  ac(g, x, y, r = 24, c = g.C.ink) { g.circle(x, y, r, '#fff', c, 2.6); const p = []; for (let i = 0; i <= 30; i++) p.push([x + r * .55 * (i / 15 - 1), y - r * .32 * Math.sin(i / 15 * Math.PI)]); g.line(p, c, 2.3); },
  // symbols centred at (x, y); up = vertical
  res(g, x, y, up, c = g.C.ink, L = 60, w = 2.8, a = 10) { const q = [[-L / 2, 0]]; for (let i = 0; i < 6; i++) q.push([-L / 2 + L * (i + .75) / 7, i % 2 ? a : -a]); q.push([L / 2 - L * .06, 0], [L / 2, 0]); g.line(q.map(([u, v]) => (up ? [x + v, y + u] : [x + u, y + v])), c, w); },
  ind(g, x, y, up, c = g.C.ink, L = 60, w = 2.8, a = 12, n = 4) { const q = []; for (let i = 0; i <= 96; i++) { const u = -L / 2 + L * i / 96, v = -a * Math.abs(Math.sin(i / 96 * n * Math.PI)); q.push(up ? [x - v, y + u] : [x + u, y + v]); } g.line(q, c, w); },
  cap(g, x, y, c = g.C.purple, w = 34) { g.line([[x - w / 2, y - 6], [x + w / 2, y - 6]], c, 3.4); g.line([[x - w / 2, y + 6], [x + w / 2, y + 6]], c, 3.4); },
  pylon(g, x, y0, y1, w = 34) { const c = '#8a8f98', h = y1 - y0, m = (t) => w * (.16 + .84 * t) / 2; g.line([[x - m(1), y1], [x - m(.12), y0]], c, 2.2); g.line([[x + m(1), y1], [x + m(.12), y0]], c, 2.2); for (let i = 1; i < 6; i++) { const a = i / 6, b = (i + 1) / 6; g.line([[x - m(a), y0 + h * a], [x + m(b), y0 + h * b]], c, 1.3); g.line([[x + m(a), y0 + h * a], [x - m(b), y0 + h * b]], c, 1.3); } g.line([[x - w * .75, y0 + 9], [x + w * .75, y0 + 9]], c, 2.6); g.line([[x - w * .75, y0 + 9], [x, y0]], c, 1.6); g.line([[x + w * .75, y0 + 9], [x, y0]], c, 1.6); },
  // power plant with chimney and smoke, 92 × 92, (x, y) = lower left corner
  plant(g, x, y, t = 0) {
    const { C } = g, q = g.ctx; for (let i = 0; i < 4; i++) { const u = ((t * .16 + i / 4) % 1); q.fillStyle = `rgba(150,156,165,${.4 * (1 - u)})`; q.beginPath(); q.arc(x + 73 + 22 * u, y - 92 - 34 * u, 5 + 9 * u, 0, 7); q.fill(); }
    g.poly([[x + 66, y], [x + 68.5, y - 88], [x + 77.5, y - 88], [x + 80, y]], '#b4bac4', C.ink); g.poly([[x + 67.7, y - 62], [x + 78.3, y - 62], [x + 78, y - 74], [x + 68, y - 74]], C.red);
    g.poly([[x, y], [x, y - 40], [x + 20, y - 54], [x + 20, y - 40], [x + 40, y - 54], [x + 40, y - 40], [x + 60, y - 54], [x + 60, y]], C.steel, C.ink); for (let i = 0; i < 3; i++) g.poly([[x + 7 + 18 * i, y - 14], [x + 17 + 18 * i, y - 14], [x + 17 + 18 * i, y - 26], [x + 7 + 18 * i, y - 26]], '#fff', C.ink, 1.2);
  },
  // houses whose windows are lit with the brightness k, 118 wide, (x, y) = lower left corner
  city(g, x, y, k = 1) {
    const { C } = g, lit = c1.mix('#6b7280', '#ffd34d', k), W = (a, b, w, h) => g.poly([[a, b], [a + w, b], [a + w, b - h], [a, b - h]], lit, C.ink, 1);
    g.poly([[x, y], [x, y - 36], [x + 20, y - 54], [x + 40, y - 36], [x + 40, y]], C.steel, C.ink); W(x + 8, y - 14, 9, 11); W(x + 24, y - 14, 9, 11);
    g.poly([[x + 45, y], [x + 45, y - 92], [x + 79, y - 92], [x + 79, y]], '#c8cdd6', C.ink); for (let i = 0; i < 4; i++) for (let j = 0; j < 2; j++) W(x + 51 + 13 * j, y - 12 - 19 * i, 9, 11);
    g.poly([[x + 84, y], [x + 84, y - 60], [x + 118, y - 60], [x + 118, y]], C.steel, C.ink); for (let i = 0; i < 3; i++) for (let j = 0; j < 2; j++) W(x + 90 + 13 * j, y - 10 - 17 * i, 9, 10);
  },
  // small transformer: two windings on a core, w × h, (x, y) = centre; n1 : n2 turns drawn
  trafo(g, x, y, n1, n2, w = 62, h = 58) { const X = x - w / 2, Y = y - h / 2 + 4, q = 13; g.core3d(X, Y, w - 9, h - 8, q, 9, -7); const ys = (n) => Array.from({ length: n }, (_, i) => Y + q + 7 + (h - 8 - 2 * q - 6) * (i + .3) / n), tw = (l, r, n) => ys(n).forEach((v) => { g.line([[l - 1.5, v], [r + 1.5, v + 2]], '#5b3204', 4); g.line([[l - 1.5, v], [r + 1.5, v + 2]], g.C.orange, 2.4); }); tw(X, X + q, n1); tw(X + w - 9 - q, X + w - 9, n2); },
  // motor seen from the side, b × 2r, (x, y) = centre of its left end; turn = angle of the shaft
  motor(g, x, y, b, r, turn = 0) {
    const { C, ctx: q } = g, gr = q.createLinearGradient(0, y - r, 0, y + r); gr.addColorStop(0, '#aeb6c2'); gr.addColorStop(.35, '#eef1f5'); gr.addColorStop(1, '#98a1af');
    g.poly([[x + 8, y + r - 3], [x + b - 8, y + r - 3], [x + b, y + r + 11], [x, y + r + 11]], '#8d95a1', C.ink, 1.6); g.poly([[x + b, y - 6], [x + b + 34, y - 6], [x + b + 34, y + 6], [x + b, y + 6]], '#dfe3e8', C.ink, 1.6); if (Math.cos(turn) > 0) g.line([[x + b + 10, y + 5 * Math.sin(turn)], [x + b + 32, y + 5 * Math.sin(turn)]], C.ink, 2);
    q.fillStyle = gr; q.strokeStyle = C.ink; q.lineWidth = 1.8; q.beginPath(); q.roundRect(x, y - r, b, 2 * r, 7); q.fill(); q.stroke(); for (let k = 1; k < 8; k++) { const f = y - r * Math.cos(k / 8 * Math.PI); g.line([[x + 6, f], [x + b - 12, f]], '#8d95a1', 1.1); } q.beginPath(); q.ellipse(x + b, y, r * .2, r * .88, 0, 0, 7); q.fillStyle = '#c8cdd6'; q.fill(); q.stroke();
  },
};

/* a16_lib.js: circuit symbols for the converter animations a16_*.html (canvas coordinates, g = helpers of anim.js) */
const D2R = Math.PI / 180, A16 = {
  wire(g, pts, on, share = 1) { g.line(pts, on ? g.C.red : g.C.ink, on ? 2.2 + 2.2 * share : 2); },
  // vertical valve centred at (x, y), conducting upwards; thy = with a gate
  valve(g, x, y, on, { thy = true, r = 13, down = false, label = '', side = -1 } = {}) {
    const c = on ? g.C.red : g.C.ink, s = down ? -1 : 1;
    g.poly([[x - r, y + s * r * .8], [x + r, y + s * r * .8], [x, y - s * r * .8]], on ? c : '#fff', c, 2); g.line([[x - r, y - s * r * .8], [x + r, y - s * r * .8]], c, 2.6);
    if (thy) g.line([[x, y - s * r * .8], [x + r * .8, y - s * r * 1.55], [x + r * 1.5, y - s * r * 1.55]], c, 1.8);
    if (label) g.text(label, x + side * (r + 7), y, { math: true, align: side < 0 ? 'right' : 'left', color: c, size: 20, bold: on });
  },
  sine(g, x, y, r = 18, color) { g.circle(x, y, r, '#fff', color || g.C.ink, 2.2); const q = []; for (let i = 0; i <= 24; i++) q.push([x - r * .6 + r * 1.2 * i / 24, y - r * .4 * Math.sin(2 * Math.PI * i / 24)]); g.line(q, color || g.C.ink, 1.8); },
  isrc(g, x, y, r = 19) { g.circle(x, y, r, '#fff', g.C.ink, 2.2); g.arrow(x, y - r * .6, x, y + r * .65, g.C.red, 2.4); },
  coil(g, x0, x1, y, on) { const n = 4, w = (x1 - x0) / n, x = g.ctx; x.clearRect(x0, y - 4, x1 - x0, 8); x.beginPath(); for (let i = 0; i < n; i++) x.arc(x0 + w * (i + .5), y, w / 2, Math.PI, 2 * Math.PI); x.strokeStyle = on ? g.C.red : g.C.ink; x.lineWidth = on ? 3.6 : 2.2; x.stroke(); },
  coilv(g, x, y0, y1, on) { const n = 4, h = (y1 - y0) / n, c = g.ctx; c.clearRect(x - 4, y0, 8, y1 - y0); c.beginPath(); for (let i = 0; i < n; i++) c.arc(x, y0 + h * (i + .5), h / 2, -Math.PI / 2, Math.PI / 2); c.strokeStyle = on ? g.C.red : g.C.ink; c.lineWidth = on ? 3.6 : 2.2; c.stroke(); },
  res(g, x, y0, y1, on) { g.ctx.clearRect(x - 9, y0, 18, y1 - y0); const q = [[x, y0]], n = 6, h = (y1 - y0) / n; for (let i = 0; i < n; i++) q.push([x + (i % 2 ? -8 : 8), y0 + h * (i + .5)]); q.push([x, y1]); g.line(q, on ? g.C.red : g.C.ink, on ? 3 : 2); },
  capv(g, x, y, on) { g.ctx.clearRect(x - 16, y - 4, 32, 8); const c = on ? g.C.red : g.C.ink; g.line([[x - 15, y - 4], [x + 15, y - 4]], c, 3); g.line([[x - 15, y + 4], [x + 15, y + 4]], c, 3); },
  caph(g, x, y, on) { g.ctx.clearRect(x - 4, y - 16, 8, 32); const c = on ? g.C.red : g.C.ink; g.line([[x - 4, y - 14], [x - 4, y + 14]], c, 3); g.line([[x + 4, y - 14], [x + 4, y + 14]], c, 3); },
  shade(g, a, f, x0, x1, color, n = 120) { if (x1 <= x0) return; const q = [a.at(x0, 0)]; for (let i = 0; i <= n; i++) { const u = x0 + (x1 - x0) * i / n; q.push(a.at(u, f(u))); } q.push(a.at(x1, 0)); g.ctx.globalAlpha = .16; g.poly(q, color); g.ctx.globalAlpha = 1; },
  bisect(f, a, b, n = 60) { let fa = f(a); for (let i = 0; i < n; i++) { const m = (a + b) / 2, fm = f(m); if (fm * fa > 0) { a = m; fa = fm; } else b = m; } return (a + b) / 2; },
};

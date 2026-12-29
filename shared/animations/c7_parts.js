/* c7_parts.js: small circuit symbols for the drive animations c7_*.html (use after anim.js; g = helpers of anim.js). Valves conduct upwards. */
const C7 = {
  // diode or thyristor centred at (x, y); on = conducting
  valve(g, x, y, on, { thy = false, r = 10, c = g.C.red } = {}) {
    const k = on ? c : g.C.ink; g.line([[x, y - r * 1.6], [x, y + r * 1.6]], k, on ? 3.4 : 2); g.poly([[x - r, y + r * .8], [x + r, y + r * .8], [x, y - r * .8]], on ? k : '#fff', k, 2); g.line([[x - r, y - r * .8], [x + r, y - r * .8]], k, 2.6);
    if (thy) g.line([[x, y - r * .8], [x + r * .7, y - r * 1.5], [x + r * 1.5, y - r * 1.5]], k, 1.8);
  },
  // transistor with its anti-parallel diode on the right, h high
  igbt(g, x, y, h = 38, c = g.C.ink) {
    const q = h * .28, b = x - 9, d = x + 12; g.line([[x, y - h / 2], [x, y - q], [b, y - 4]], c, 2); g.line([[b, y + 4], [x, y + q], [x, y + h / 2]], c, 2); g.poly([[x, y + q], [x - 8, y + q - 3.5], [x - 3.5, y + q - 8.5]], c);
    g.line([[b, y - 11], [b, y + 11]], c, 2.6); g.line([[b - 4, y - 9], [b - 4, y + 9]], c, 1.8); g.line([[b - 4, y], [b - 10, y]], c, 1.8);
    g.line([[x, y - q - 3], [d, y - q - 3], [d, y + q + 3], [x, y + q + 3]], c, 1.6); g.poly([[d - 5.5, y + 4.5], [d + 5.5, y + 4.5], [d, y - 4.5]], c); g.line([[d - 5.5, y - 5], [d + 5.5, y - 5]], c, 2);
  },
  coil(g, x0, x1, y, c = g.C.ink, n = 4) { const r = Math.min(9, (x1 - x0) / 2 / n - .5), m = (x0 + x1) / 2, q = [[x0, y]]; for (let i = 0; i < n; i++) for (let j = 0; j <= 10; j++) { const a = Math.PI * j / 10; q.push([m - n * r + (2 * i + 1) * r - r * Math.cos(a), y - r * 1.15 * Math.sin(a)]); } q.push([x1, y]); g.line(q, c, 2.4); },
  cap(g, x, y0, y1, c = g.C.ink, w = 15) { const m = (y0 + y1) / 2; g.line([[x, y0], [x, m - 5]], c, 2); g.line([[x, m + 5], [x, y1]], c, 2); g.line([[x - w, m - 5], [x + w, m - 5]], c, 3.2); g.line([[x - w, m + 5], [x + w, m + 5]], c, 3.2); },
  res(g, x, y0, y1, c = g.C.ink) { const m = (y0 + y1) / 2, q = [[x, y0], [x, m - 21]]; for (let i = 0; i < 6; i++) q.push([x + (i % 2 ? -8 : 8), m - 17.5 + 7 * i]); q.push([x, m + 21], [x, y1]); g.line(q, c, 2.2); },
  glow(g, x, y, r, k) { if (k < .02) return; const f = g.ctx.createRadialGradient(x, y, 3, x, y, r); f.addColorStop(0, `rgba(240,90,20,${.8 * Math.min(1, k)})`); f.addColorStop(1, 'rgba(240,90,20,0)'); g.ctx.fillStyle = f; g.ctx.fillRect(x - r, y - r, 2 * r, 2 * r); },
  // three wires from x0 to the legs xs at the heights ys, phases a b c, with a dot at the connection
  lines(g, x0, xs, ys, w = 2.6) { const c = [g.C.a, g.C.b, g.C.c]; xs.forEach((x, i) => { g.line([[x0, ys[i]], [x, ys[i]]], c[i], w); g.circle(x, ys[i], 3.6, g.C.ink); }); },
  panel(g, x, y, w, h, c = '#f7f7f8') { g.ctx.fillStyle = c; g.ctx.beginPath(); g.ctx.roundRect(x, y, w, h, 10); g.ctx.fill(); },
  // double arrow with a text above it
  dim(g, x0, x1, y, s, c = g.C.purple, size = 16) { g.line([[x0, y], [x1, y]], c, 1.6); for (const [x, d] of [[x0, 1], [x1, -1]]) { g.line([[x, y - 6], [x, y + 6]], c, 1.6); if (x1 - x0 > 26) g.poly([[x, y], [x + d * 8, y - 4], [x + d * 8, y + 4]], c); } g.text(s, (x0 + x1) / 2, y - 13, { size, align: 'center', color: c, bold: true }); },
  // text on a white ground, for labels beside curves
  num: (v, d = 0) => (Math.abs(v) < .5 * 10 ** -d ? 0 : v).toFixed(d).replace('-', '−'),
};

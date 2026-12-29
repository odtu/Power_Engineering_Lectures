/* c6_parts.js — parts for the induction motor pages (load after anim.js): circuit symbols between two points, the 15 kW example motor, a machine cut along its shaft. */
(function () {
  'use strict';
  const C = { ink: '#222222', copper: '#e2a87a', steel: '#d9dde3', dark: '#b4bac4', rotor: '#e9edf3' }, dir = (a, b) => { const L = Math.hypot(b[0] - a[0], b[1] - a[1]), u = [(b[0] - a[0]) / L, (b[1] - a[1]) / L]; return { L, at: (s, n = 0) => [a[0] + u[0] * s + u[1] * n, a[1] + u[1] * s - u[0] * n] }; };
  const P = window.C6 = {
    // coil, resistor, capacitor and switch between the points a and b, drawn in the middle of the line; len = length of the symbol
    coil(g, a, b, color = C.ink, { n = 4, len = 44, amp = 9, w = 2.6 } = {}) { const { L, at } = dir(a, b), z = [a], s0 = (L - Math.min(len, L)) / 2, l = Math.min(len, L); for (let i = 0; i <= 16 * n; i++) z.push(at(s0 + l * i / 16 / n, amp * Math.abs(Math.sin(i / 16 * Math.PI)))); z.push(b); g.line(z, color, w); },
    res(g, a, b, color = C.ink, { len = 40, amp = 8, w = 2.6 } = {}) { const { L, at } = dir(a, b), s0 = (L - len) / 2, z = [a, at(s0)]; for (let i = 0; i < 6; i++) z.push(at(s0 + len * (i + .5) / 6, i % 2 ? amp : -amp)); z.push(at(s0 + len), b); g.line(z, color, w); },
    cap(g, a, b, color = C.ink, { gap = 8, plate = 15, w = 2.6 } = {}) { const { L, at } = dir(a, b), m = L / 2; g.line([a, at(m - gap / 2)], color, w); g.line([at(m + gap / 2), b], color, w); for (const k of [-1, 1]) g.line([at(m + k * gap / 2, -plate), at(m + k * gap / 2, plate)], color, w + 1); },
    sw(g, a, b, closed, color = C.ink, { len = 26, w = 2.6 } = {}) { const { L, at } = dir(a, b), s0 = (L - len) / 2; g.line([a, at(s0)], color, w); g.line([at(s0 + len), b], color, w); g.line([at(s0), closed ? at(s0 + len) : at(s0 + len * .85, 15)], color, w); g.circle(...at(s0), 3.6, '#fff', color, 2); g.circle(...at(s0 + len), 3.6, '#fff', color, 2); },
    // two thyristors, back to back, in the line from a to b
    scr2(g, a, b, color = C.ink, { d = 11, h = 9, w = 2.2 } = {}) { const { L, at } = dir(a, b), m = L / 2; g.line([a, at(m - 20), at(m - 20, d), at(m + 20, d), at(m + 20), b], color, w); g.line([at(m - 20), at(m - 20, -d), at(m + 20, -d), at(m + 20)], color, w); for (const k of [1, -1]) { g.poly([at(m - k * h, k * d - 8), at(m - k * h, k * d + 8), at(m + k * h, k * d)], color); g.line([at(m + k * h, k * d - 8), at(m + k * h, k * d + 8)], color, w); g.line([at(m + k * h, k * d + k * 2), at(m + k * (h + 6), k * d + k * 9)], color, 1.6); } },
    // broad arrow for a power, w = width of its body
    power(g, x0, y0, x1, y1, w, color, alpha = .85) { const { L, at } = dir([x0, y0], [x1, y1]), q = Math.max(w / 2, .8), hd = Math.min(L * .6, 9 + .62 * w), hw = q + 5 + .16 * w; if (L < 3) return; g.ctx.globalAlpha = alpha; g.poly([at(0, q), at(L - hd, q), at(L - hd, hw), at(L), at(L - hd, -hw), at(L - hd, -q), at(0, -q)], color); g.ctx.globalAlpha = 1; },
    // machine cut along the shaft, centre (x, y): core length w, rotor radius r, stator thickness h; heat 0…1 colours the rotor cage
    section(g, x, y, { w = 170, r = 52, h = 40, gap = 7, left = 46, right = 80, heat = 0 } = {}) {
      const a = x - w / 2, b = x + w / 2, box = (x0, y0, x1, y1, f, s = C.ink) => g.poly([[x0, y0], [x1, y0], [x1, y1], [x0, y1]], f, s, 1.6), cage = `rgb(${Math.round(226 + 14 * heat)},${Math.round(168 - 100 * heat)},${Math.round(122 - 100 * heat)})`;
      box(a - left, y - 9, b + right, y + 9, '#c3c9d2');
      for (const s of [-1, 1]) { const y0 = y + s * (r + gap), y1 = y0 + s * h; for (const [q, k] of [[a, -1], [b, 1]]) { g.ctx.beginPath(); g.ctx.roundRect(Math.min(q, q + k * 19), Math.min(y0, y0 + s * h * .62), 19, h * .62, 7); g.ctx.fillStyle = '#d97706'; g.ctx.fill(); g.ctx.strokeStyle = C.ink; g.ctx.lineWidth = 1.6; g.ctx.stroke(); } box(a, y0, b, y1, C.steel); box(a, y0, b, y0 + s * h * .42, '#f3c48b'); }
      box(a, y - r, b, y + r, C.rotor); for (const s of [-1, 1]) box(a - 9, y + s * r, b + 9, y + s * (r - 13), cage); for (const q of [a - 9, b]) box(q, y - r, q + 9, y + r, cage); return { a, b, top: y - r - gap - h, bottom: y + r + gap + h };
    },
    // turning arrow around a horizontal shaft at (x, y): up on the visible side for dir > 0
    spin(g, x, y, dirn, color, R = 22) { const x2 = g.ctx, q = []; for (let i = 0; i <= 24; i++) { const u = (-.36 + .72 * i / 24) * 2 * Math.PI * .72; q.push([x + 9 * Math.cos(u), y - dirn * R * Math.sin(u)]); } g.line(q.slice(0, -2), color, 3); const e = q[24], f = q[20]; g.arrow(f[0], f[1], e[0] - 1, e[1], color, 2.4); },
    // example motor of the lectures: 15 kW, 400 V, 50 Hz, 4 poles, values per phase of the equivalent star. n = speed / 1500 rpm, V = phase voltage, f = frequency / 50 Hz
    motor(n, V = 400 / Math.sqrt(3), f = 1) {
      const R1 = .3, R2 = .25, X = .8 * f, XM = 25 * f, W = 50 * Math.PI; let s = (f - n) / f; if (Math.abs(s) < 1e-7) s = 1e-7; const r = R2 / s, d = r * r + (X + XM) ** 2, zr = r * XM * XM / d, zi = XM * (r * r + X * (X + XM)) / d;
      const re = R1 + zr, im = X + zi, I2 = V * V / (re * re + im * im), Ir2 = I2 * XM * XM / d; return { T: 3 * Ir2 * r / (W * f), I: Math.sqrt(I2), P: 3 * I2 * re, cu2: 3 * Ir2 * R2 };
    },
    TN: 98.45, IN: 26.32,
  };
})();

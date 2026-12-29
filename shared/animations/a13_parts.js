/* a13_parts.js — circuit symbols for the converter animations (use after anim.js). All take g first; vertical switches are centred at x, y. */
const P13 = {
  on: '#d97706', off: '#b4b4b4',
  mos(g, x, y, state, label, h = 78, lab = -1) { // state: 1 = conducting, 0 = off
    const c = state ? P13.on : P13.off, w = state ? 4 : 2.4, k = h / 78, L = (...p) => g.line(p, c, w);
    L([x, y - h / 2], [x, y - 13 * k], [x - 14, y - 13 * k]); L([x - 14, y + 13 * k], [x, y + 13 * k], [x, y + h / 2]);
    if (state) L([x - 14, y - 13 * k], [x - 14, y + 13 * k]); else for (const q of [-13, 0, 13]) L([x - 14, y + q * k - 4], [x - 14, y + q * k + 4]);
    g.line([[x - 20, y - 15 * k], [x - 20, y + 15 * k]], c, 2.4); g.line([[x - 20, y + 13 * k], [x - 34, y + 13 * k]], c, 2);
    g.line([[x, y - 24 * k], [x + 18, y - 24 * k], [x + 18, y + 24 * k], [x, y + 24 * k]], c, 1.8); g.poly([[x + 18, y - 7], [x + 11, y + 6], [x + 25, y + 6]], c); g.line([[x + 11, y - 7], [x + 25, y - 7]], c, 2);
    if (label) g.text(label, x + (lab < 0 ? -40 : 32), y - 6, { math: true, size: 19, align: lab < 0 ? 'right' : 'left', color: state ? P13.on : g.C.grey, bold: !!state });
  },
  scr(g, x, y, state, label) { // thyristor, conducts upwards
    const c = state ? P13.on : P13.off, w = state ? 4 : 2.2; g.line([[x, y - 26], [x, y + 26]], c, w); g.poly([[x, y - 9], [x - 10, y + 9], [x + 10, y + 9]], c); g.line([[x - 10, y - 9], [x + 10, y - 9]], c, 2.6); g.line([[x + 3, y - 9], [x + 13, y - 18]], c, 2);
    if (label) g.text(label, x + 15, y + 6, { math: true, size: 16, color: state ? P13.on : g.C.grey, bold: !!state });
  },
  coil(g, x0, x1, y, color, n = 4) { // horizontal inductor
    const r = 9, a = (x0 + x1) / 2 - n * r, c = g.ctx; g.line([[x0, y], [a, y]], color, 2.4); g.line([[a + 2 * n * r, y], [x1, y]], color, 2.4); c.beginPath(); for (let i = 0; i < n; i++) c.arc(a + (2 * i + 1) * r, y, r, Math.PI, 0); c.strokeStyle = color; c.lineWidth = 2.6; c.stroke();
  },
  winding(g, x, y0, y1, face, color, n = 4) { // vertical winding, loops towards face = 1 (right) or -1
    const r = (y1 - y0) / 2 / n, c = g.ctx; c.beginPath(); for (let i = 0; i < n; i++) c.arc(x, y0 + (2 * i + 1) * r, r, -Math.PI / 2, Math.PI / 2, face < 0); c.strokeStyle = color; c.lineWidth = 2.6; c.stroke();
  },
  cap(g, x, y0, y1, color, label) { const m = (y0 + y1) / 2; g.line([[x, y0], [x, m - 5]], color, 2.4); g.line([[x, m + 5], [x, y1]], color, 2.4); g.line([[x - 14, m - 5], [x + 14, m - 5]], color, 3); g.line([[x - 14, m + 5], [x + 14, m + 5]], color, 3); if (label) g.text(label, x - 20, m, { math: true, size: 19, align: 'right' }); },
  dc(g, x, y, r, color) { g.circle(x, y, r, '#fff', color, 2.4); g.text('+', x, y - r * .42, { align: 'center', size: 17, color }); g.text('−', x, y + r * .45, { align: 'center', size: 17, color }); },
  ac(g, x, y, r, color) { g.circle(x, y, r, '#fff', color, 2.4); const p = []; for (let i = 0; i <= 24; i++) p.push([x + (i / 12 - 1) * r * .6, y - r * .34 * Math.sin(i / 12 * Math.PI)]); g.line(p, color, 2.2); },
  dot(g, x, y, r = 4) { g.circle(x, y, r, g.C.ink); },
  path(g, pts, phase, color) { g.line(pts, color, 4); g.flow(pts, phase, '#fff', 26, 2.6); },
};

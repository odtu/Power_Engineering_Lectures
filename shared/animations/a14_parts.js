/* parts of converter circuits for the a14_ animations (needs anim.js) */
const A14 = {
  // paths through a vertical IGBT centred at (x, y), h high, from top to bottom: t(ransistor) or d(iode)
  t: (x, y, h = 80) => [[x, y - h / 2], [x, y - 15], [x - 15, y - 5], [x - 15, y + 5], [x, y + 15], [x, y + h / 2]],
  d: (x, y, h = 80) => [[x, y - h / 2], [x, y - 24], [x + 28, y - 24], [x + 28, y + 24], [x, y + 24], [x, y + h / 2]],
  igbt(g, x, y, name, on, h = 80) {
    const { C } = g, c = on ? C.green : C.ink, w = on ? 3.4 : 2.2;
    g.line([[x, y - h / 2], [x, y - 24]], C.ink, 2.2); g.line([[x, y + h / 2], [x, y + 24]], C.ink, 2.2);
    g.line([[x, y - 24], [x, y - 15], [x - 15, y - 5]], c, w); g.line([[x - 15, y + 5], [x, y + 15], [x, y + 24]], c, w); g.poly([[x - 2, y + 14], [x - 12, y + 12], [x - 6, y + 4]], c);
    g.line([[x - 15, y - 15], [x - 15, y + 15]], c, w + .8); g.line([[x - 21, y - 13], [x - 21, y + 13]], c, w); g.line([[x - 21, y], [x - 36, y]], c, w);
    g.line([[x, y - 24], [x + 28, y - 24], [x + 28, y - 8]], C.ink, 2.2); g.line([[x, y + 24], [x + 28, y + 24], [x + 28, y + 8]], C.ink, 2.2); A14.diode(g, x + 28, y, 0, -1);
    g.text(name, x - 42, y, { math: true, size: 21, align: 'right', color: c, bold: on });
  },
  // diode symbol at (x, y) pointing along (dx, dy)
  diode(g, x, y, dx, dy, color = '#222222') { const s = 8, n = [-dy, dx], P = (a, b) => [x + a * dx + b * n[0], y + a * dy + b * n[1]]; g.poly([P(-s, -9), P(-s, 9), P(s, 0)], '#fff', color, 2.2); g.line([P(s, -10), P(s, 10)], color, 2.4); },
  cap(g, x, y, h = 80) { const { C } = g; g.line([[x, y - h / 2], [x, y - 5]], C.ink, 2.2); g.line([[x, y + 5], [x, y + h / 2]], C.ink, 2.2); g.line([[x - 17, y - 5], [x + 17, y - 5]], C.ink, 3); g.line([[x - 17, y + 5], [x + 17, y + 5]], C.ink, 3); },
  dot(g, x, y) { g.circle(x, y, 4.5, g.C.ink); },
  // current: a wide band with moving dots, pts in the direction of the current
  path(g, pts, s, color = '#cf0a2c') { g.ctx.globalAlpha = .22; g.line(pts, color, 11); g.ctx.globalAlpha = 1; g.flow(pts, s, color, 24, 4); },
};

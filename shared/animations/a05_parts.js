/* a05_parts.js — circuit symbols for the a05_*.html animations; g = helpers of anim.js */
const Parts = (g) => ({
  ind(x0, x1, y, color = g.C.ink, w = 3) { const p = [[x0, y]], m = (x0 + x1) / 2, r = 11, a = m - 4 * r; for (let i = 0; i <= 80; i++) p.push([a + i / 80 * 8 * r, y - 1.1 * r * Math.abs(Math.sin(i / 80 * 4 * Math.PI))]); p.push([x1, y]); g.line(p, color, w); },
  res(x, y0, y1, color = g.C.ink, w = 3) { const m = (y0 + y1) / 2, p = [[x, y0], [x, m - 30]]; for (let i = 0; i < 6; i++) p.push([x + (i % 2 ? -11 : 11), m - 25 + 10 * i]); p.push([x, m + 30], [x, y1]); g.line(p, color, w); },
  cap(x, y0, y1, color = g.C.ink, w = 3) { const m = (y0 + y1) / 2; g.line([[x, y0], [x, m - 5]], color, w); g.line([[x, m + 5], [x, y1]], color, w); for (const s of [-5, 5]) g.line([[x - 17, m + s], [x + 17, m + s]], color, w + .5); },
  // diode at (x, y) conducting to the right ('r') or upwards ('u'); on = filled
  diode(x, y, dir, color = g.C.ink, on = false, s = 13) { const R = ([a, b]) => (dir === 'u' ? [x + b, y - a] : [x + a, y + b]); g.poly([[-s, -s], [-s, s], [s, 0]].map(R), on ? color : '#fff', color, 2.6); g.line([[s, -s], [s, s]].map(R), color, 3); },
  // switch between two points; open: the lever stands off
  sw(x0, y0, x1, y1, on, color = g.C.ink) { const L = Math.hypot(x1 - x0, y1 - y0), u = [(x1 - x0) / L, (y1 - y0) / L], m = [(x0 + x1) / 2, (y0 + y1) / 2], h = 22, a = [m[0] - h * u[0], m[1] - h * u[1]], b = [m[0] + h * u[0], m[1] + h * u[1]]; g.line([[x0, y0], a], color, 3); g.line([b, [x1, y1]], color, 3); g.line([a, on ? b : [b[0] + 24 * u[1] - 5 * u[0], b[1] - 24 * u[0] - 5 * u[1]]], color, 3); g.circle(...a, 4, color); g.circle(...b, 4, color); },
  dc(x, y, r = 24, color = g.C.ink) { g.circle(x, y, r, '#fff', color, 2.8); g.text('+', x, y - 10, { align: 'center', size: 20, color }); g.text('−', x, y + 9, { align: 'center', size: 20, color }); },
  ac(x, y, r = 24, color = g.C.ink) { g.circle(x, y, r, '#fff', color, 2.8); const p = []; for (let i = -20; i <= 20; i++) p.push([x + i * .7, y - 8 * Math.sin(i / 20 * Math.PI)]); g.line(p, color, 2.4); },
  dot(x, y, color = g.C.ink) { g.circle(x, y, 5, color); },
  // turning arrow on the arc from a0 to a1 (radians, anticlockwise positive)
  turn(cx, cy, r, a0, a1, color = g.C.red, w = 4) { const p = [], n = 40, e = a1 - Math.sign(a1 - a0) * Math.min(.9 * Math.abs(a1 - a0), 14 / r); for (let i = 0; i <= n; i++) { const a = a0 + (e - a0) * i / n; p.push([cx + r * Math.cos(a), cy - r * Math.sin(a)]); } g.line(p, color, w); const q = p[n], z = [cx + r * Math.cos(a1), cy - r * Math.sin(a1)], d = Math.atan2(z[1] - q[1], z[0] - q[0]), s = 9 + 2 * w; g.poly([[q[0] + s * Math.cos(d), q[1] + s * Math.sin(d)], [q[0] + s * .55 * Math.cos(d + Math.PI / 2), q[1] + s * .55 * Math.sin(d + Math.PI / 2)], [q[0] - s * .55 * Math.cos(d + Math.PI / 2), q[1] - s * .55 * Math.sin(d + Math.PI / 2)]], color); },
});

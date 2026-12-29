/* c11_parts.js: circuit symbols for the c11_ animations (needs anim.js).
   C11.el(g, 'R', x0, y0, x1, y1) draws an element with its leads between two points in any direction. */
const C11 = {
  // R resistor, L coil, C capacitor, D diode (conducts from 0 to 1), V source (+ at 0), I current source (0 to 1), B battery (+ at 0), Z box, J and U dependent current and voltage source, S switch (closed: true or false)
  el(g, type, x0, y0, x1, y1, { c = g.C.ink, w = 2.4, closed = false, fill = '#fff', size = 1 } = {}) {
    const x = g.ctx, L = Math.hypot(x1 - x0, y1 - y0), s = { R: 44, L: 48, C: 10, D: 18, V: 44, I: 40, B: 10, Z: 54, S: 34, J: 52, U: 52 }[type] * size, a = (L - s) / 2, b = a + s, k = size;
    x.save(); x.translate(x0, y0); x.rotate(Math.atan2(y1 - y0, x1 - x0)); g.line([[0, 0], [a, 0]], c, w); g.line([[b, 0], [L, 0]], c, w);
    if (type === 'R') { const q = [[a, 0]]; for (let i = 0; i < 6; i++) q.push([a + s * (i + .5) / 6, (i % 2 ? 9 : -9) * k]); q.push([b, 0]); g.line(q, c, w); }
    if (type === 'L') { const q = [], up = Math.abs(x1 - x0) > Math.abs(y1 - y0) && x1 > x0 || y1 < y0 ? -1 : 1; for (let i = 0; i <= 64; i++) q.push([a + s * i / 64, up * 11 * k * Math.abs(Math.sin(i / 64 * 4 * Math.PI))]); g.line(q, c, w + .4); }
    if (type === 'C') { g.line([[a, -16 * k], [a, 16 * k]], c, w + .8); g.line([[b, -16 * k], [b, 16 * k]], c, w + .8); }
    if (type === 'B') { g.line([[a, -18 * k], [a, 18 * k]], c, w); g.line([[b, -9 * k], [b, 9 * k]], c, w + 2); }
    if (type === 'D') { g.poly([[a, -10 * k], [a, 10 * k], [b, 0]], fill, c, w); g.line([[b, -11 * k], [b, 11 * k]], c, w + .4); }
    if (type === 'V') { g.circle(L / 2, 0, s / 2, '#fff', c, w); }
    if (type === 'I') { g.circle(L / 2, 0, s / 2, '#fff', c, w); g.arrow(a + 7, 0, b - 6, 0, c, 2.6); }
    if (type === 'J' || type === 'U') g.poly([[a, 0], [L / 2, -s / 2], [b, 0], [L / 2, s / 2]], '#fff', c, w); // dependent sources: J current (0 to 1), U voltage (+ at 0)
    if (type === 'J') g.arrow(a + 9, 0, b - 8, 0, c, 2.6); if (type === 'U') { const v = Math.abs(y1 - y0) > Math.abs(x1 - x0); g.line([[a + 10, 0], [a + 20, 0]], c, 2); g.line([[a + 15, -5], [a + 15, 5]], c, 2); g.line(v ? [[b - 14, -5], [b - 14, 5]] : [[b - 20, 0], [b - 10, 0]], c, 2); }
    if (type === 'Z') g.poly([[a, -15 * k], [b, -15 * k], [b, 15 * k], [a, 15 * k]], '#fff', c, w);
    if (type === 'S') { g.line(closed ? [[a, 0], [b, 0]] : [[a + 1, -15 * k], [b, 0]], c, closed ? w + 1.4 : w); g.circle(a, 0, 3.4, closed ? c : '#fff', c, 1.8); g.circle(b, 0, 3.4, c, c, 1.8); }
    x.restore();
  },
  // vertical switch with its antiparallel diode, from yt (top) to yb
  valve(g, x, yt, yb, closed, { side = 1, c = g.C.ink } = {}) {
    const m = (yt + yb) / 2, d = 30 * side, on = closed ? g.C.green : c; g.line([[x, yt], [x, m - 26]], c, 2.4); g.line([[x, m + 26], [x, yb]], c, 2.4); C11.el(g, 'S', x, m - 26, x, m + 26, { closed, c: on });
    g.line([[x, m - 26], [x + d, m - 26]], c, 2); g.line([[x, m + 26], [x + d, m + 26]], c, 2); C11.el(g, 'D', x + d, m + 26, x + d, m - 26, { c, w: 2 });
  },
  // points along that switch from top to bottom: through the switch or through the diode
  way: (x, yt, yb, diode, side = 1) => { const m = (yt + yb) / 2, d = 30 * side; return diode ? [[x, yt], [x, m - 26], [x + d, m - 26], [x + d, m + 26], [x, m + 26], [x, yb]] : [[x, yt], [x, yb]]; },
  dots(g, ...p) { for (const [x, y] of p) g.circle(x, y, 4.2, g.C.ink); },
  // current band with moving dots; s = distance moved; the points are in the direction of the current
  path(g, pts, s, k = 1, color = g.C.red) { if (k < .02) return; g.ctx.globalAlpha = .1 + .16 * k; g.line(pts, color, 11); g.ctx.globalAlpha = Math.min(1, .25 + k); g.flow(pts, s, color, 26, 2.4 + 1.8 * k); g.ctx.globalAlpha = 1; },
  // a piecewise constant or linear curve given as points [u, v] on axes a
  steps(g, a, pts, color, w = 2.6) { const q = []; let last; for (const [u, v] of pts) { if (last !== undefined && last !== v) q.push(a.at(u, last)); q.push(a.at(u, v)); last = v; } g.line(q, color, w); },
  fill(g, a, pts, color, alpha = .14) { g.ctx.globalAlpha = alpha; g.poly([a.at(pts[0][0], 0), ...pts.map(([u, v]) => a.at(u, v)), a.at(pts[pts.length - 1][0], 0)], color); g.ctx.globalAlpha = 1; },
  grid(g, a, y, s) { g.line([[a.X0, a.Y(y)], [a.X1, a.Y(y)]], g.C.soft, 1.4); g.text(s, a.X0 - 8, a.Y(y), { size: 16, align: 'right' }); },
  num: (v, d = 2) => { const s = v.toFixed(d); return (+s === 0 ? (0).toFixed(d) : s).replace('-', '−'); },
  // switching angles in [0, 2π) of the comparison ma·sin(θ + shift) > triangle with mf periods; the triangle starts at 0 and falls, like the lecture figures. Returns [[θ, 0 or 1], ...] with the state from θ on
  pwm(ma, mf, shift = 0) {
    const T = 2 * Math.PI, tri = (u) => { const q = ((u / T * mf) % 1 + 1) % 1; return q < .25 ? -4 * q : q < .75 ? 4 * q - 2 : 4 - 4 * q; }, f = (u) => ma * Math.sin(u + shift) - tri(u), out = [[0, f(1e-9) > 0 ? 1 : 0]];
    for (let k = 0; k <= 2 * mf; k++) { const a = Math.max(0, (k / 2 - .25) / mf * T), b = Math.min(T, (k / 2 + .25) / mf * T); let fa = f(a + 1e-9), fb = f(b - 1e-9); if (fa * fb >= 0) continue; let l = a, r = b; for (let i = 0; i < 40; i++) { const m = (l + r) / 2; if (f(m) * fa > 0) l = m; else r = m; } out.push([(l + r) / 2, fb > 0 ? 1 : 0]); }
    return out;
  },
  at: (S, u) => { let v = S[0][1]; for (const [a, s] of S) { if (a > u) break; v = s; } return v; }, // value of a step function
  mix(S, R, f) { const e = [...new Set([...S, ...R].map((q) => q[0]))].sort((a, b) => a - b); return e.map((u) => [u, f(C11.at(S, u + 1e-9), C11.at(R, u + 1e-9))]); },
  // amplitude and phase of harmonic h of a step function with the period 2π
  harm(S, h) { let r = 0, i = 0; S.forEach(([u, v], k) => { const j = v - S[(k + S.length - 1) % S.length][1]; r += j * Math.cos(h * u); i -= j * Math.sin(h * u); }); return Math.hypot(r, i) / (Math.PI * h); },
  // steady-state current of R + L·d/dt fed by the step function S (R = 1, x = ωL): returns i(θ)
  current(S, x) {
    const T = 2 * Math.PI, seg = S.map(([u, v], k) => [u, (k + 1 < S.length ? S[k + 1][0] : T) - u, v]); let p = 0, q = 1; for (const [, d, v] of seg) { const e = Math.exp(-d / x); p = v + (p - v) * e; q *= e; } let i = p / (1 - q);
    const I = seg.map(([u, d, v]) => { const z = [u, v, i]; i = v + (i - v) * Math.exp(-d / x); return z; });
    return (u) => { u = ((u % T) + T) % T; let z = I[0]; for (const s of I) { if (s[0] > u) break; z = s; } return z[1] + (z[2] - z[1]) * Math.exp(-(u - z[0]) / x); };
  },
  // full bridge: source at xs, legs at xa and xb, rails yt and yb, load between the legs at ym. A, B = 1: upper switch closed. i > 0 flows from A to B through the load.
  // Draws the current path; the caller draws the load on the line from (xa, ym) to (xb, ym). names = [upper A, lower A, upper B, lower B]
  bridge(g, { xs, xa, xb, yt, yb, A, B, i, s, imax = 1, names = ['T_{A+}', 'T_{A−}', 'T_{B+}', 'T_{B−}'], vd = 'V_d' }) {
    const { C } = g, ym = (yt + yb) / 2, n = (x, y, side, name, on) => g.text(name, x + side * 14, y, { math: true, size: 20, align: side > 0 ? 'left' : 'right', color: on ? C.green : C.ink, bold: on });
    g.line([[xs, yt], [xb, yt]], C.ink, 2.4); g.line([[xs, yb], [xb, yb]], C.ink, 2.4); C11.el(g, 'B', xs, yt, xs, yb); g.text(vd, xs - 24, ym, { math: true, size: 22, align: 'right', color: C.blue });
    C11.valve(g, xa, yt, ym, A === 1, { side: -1 }); C11.valve(g, xa, ym, yb, A === 0, { side: -1 }); C11.valve(g, xb, yt, ym, B === 1); C11.valve(g, xb, ym, yb, B === 0);
    n(xa, (yt + ym) / 2, 1, names[0], A === 1); n(xa, (ym + yb) / 2, 1, names[1], A === 0); n(xb, (yt + ym) / 2, -1, names[2], B === 1); n(xb, (ym + yb) / 2, -1, names[3], B === 0); C11.dots(g, [xa, yt], [xb, yt], [xa, yb], [xb, yb], [xa, ym], [xb, ym]);
    const f = i >= 0, S = f ? A : B, E = f ? B : A, x0 = f ? xa : xb, x1 = f ? xb : xa, d0 = f ? -1 : 1, d1 = f ? 1 : -1; // the current leaves leg x0 into the load and returns through leg x1
    const up = S ? C11.way(x0, yt, ym, false) : C11.way(x0, ym, yb, true, d0).reverse(), down = E ? C11.way(x1, yt, ym, true, d1).reverse() : C11.way(x1, ym, yb, false), ys = S ? yt : yb, ye = E ? yt : yb;
    const src = S === E ? [] : ys === yt ? [[xs, yb], [xs, yt]] : [[xs, yt], [xs, yb]]; C11.path(g, [...src, ...up, ...down, ...(S === E ? [[x0, ys]] : [[xs, ye]])], s, Math.min(1, Math.abs(i) / imax));
    return S === E ? (S ? 'upper' : 'lower') : ys === yt ? 'feeds' : 'returns';
  },
};

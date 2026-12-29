/* c8_parts.js: circuit symbols for the c8_ animations (use after anim.js). const S = C8(g);
   Two-terminal parts run from a to b with their own leads. Draw S.path() first, then the wires and the parts on top of it. */
window.C8 = (g) => {
  const { C } = g, W = 2.3;
  const frame = (a, b) => { const L = Math.hypot(b[0] - a[0], b[1] - a[1]), u = [(b[0] - a[0]) / L, (b[1] - a[1]) / L], m = [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2]; return (s, n) => [m[0] + s * u[0] - n * u[1], m[1] + s * u[1] + n * u[0]]; };
  const S = {
    path(pts, phase, color = C.red, w = 13) { g.ctx.globalAlpha = .2; g.line(pts, color, w); g.ctx.globalAlpha = 1; S.later.push([pts, phase, color]); }, later: [],
    dots() { S.later.forEach(([p, s, c]) => g.flow(p, s, c, 24, 4)); S.later = []; },                       // moving dots, drawn at the end
    wire: (...p) => g.line(p, C.ink, W), node: (...p) => p.forEach(([x, y]) => g.circle(x, y, 3.8, C.ink)),
    res(a, b, c = C.ink) { const f = frame(a, b), z = 22, q = [a, f(-z, 0)]; for (let i = 0; i < 6; i++) q.push(f(-z + (i + .5) * z / 3, i % 2 ? 8 : -8)); q.push(f(z, 0), b); g.line(q, c, W); },
    cap(a, b, c = C.ink) { const f = frame(a, b); g.line([a, f(-4.5, 0)], c, W); g.line([f(4.5, 0), b], c, W); g.line([f(-4.5, -14), f(-4.5, 14)], c, 3.2); g.line([f(4.5, -14), f(4.5, 14)], c, 3.2); },
    ind(a, b, c = C.ink, side = 1, r = 8, n = 4) { const f = frame(a, b), q = [a]; for (let k = 0; k < n; k++) for (let i = 0; i <= 12; i++) { const t = Math.PI * i / 12; q.push(f(-n * r + (2 * k + 1) * r - r * Math.cos(t), -side * r * 1.15 * Math.sin(t))); } q.push(b); g.line(q, c, W + .3); },
    diode(a, b, on = false, c = C.green) { const f = frame(a, b), k = on ? c : C.ink; g.line([a, b], C.ink, W); g.poly([f(-9, -10), f(-9, 10), f(9, 0)], on ? c : '#fff', k, 2); g.line([f(9, -11), f(9, 11)], k, 2.8); },
    sw(a, b, on) { const f = frame(a, b); g.line([a, f(-17, 0)], C.ink, W); g.line([f(17, 0), b], C.ink, W); g.line([f(-17, 0), on ? f(17, 0) : f(11, -20)], on ? C.red : C.ink, 3.6); g.circle(...f(-17, 0), 3.8, C.ink); g.circle(...f(17, 0), 3.8, '#fff', C.ink, 2); },
    dc(minus, plus, r = 17) { const f = frame(minus, plus); g.line([minus, plus], C.ink, W); g.circle(...f(0, 0), r, '#fff', C.ink, 2.2); g.text('+', ...f(r * .45, 0), { align: 'center', size: 17 }); g.text('−', ...f(-r * .45, 0), { align: 'center', size: 17 }); },
    ac(x, y, r = 16, c = C.ink) { g.circle(x, y, r, '#fff', c, 2.3); const q = []; for (let i = 0; i <= 24; i++) q.push([x + (i / 12 - 1) * r * .6, y - r * .36 * Math.sin(i / 12 * Math.PI)]); g.line(q, c, 2); },
    isrc(a, b, r = 17) { const f = frame(a, b); g.line([a, b], C.ink, W); g.circle(...f(0, 0), r, '#fff', C.ink, 2.2); g.arrow(...f(-r * .65, 0), ...f(r * .7, 0), C.red, 2.4); },  // arrow from a to b
    // n-channel MOSFET, vertical: drain at (x, y0), source at (x, y1), gate on the left; coloured while it is on
    mos(x, y0, y1, on, col = C.red) { const m = (y0 + y1) / 2, q = x - 17, c = on ? col : C.ink, w = on ? 3.2 : W; g.line([[x, y0], [x, m - 15], [q, m - 15]], c, w); g.line([[q, m + 15], [x, m + 15], [x, y1]], c, w); if (on) g.line([[q, m - 15], [q, m + 15]], c, w); for (const k of [-15, 0, 15]) g.line([[q, m + k - 5], [q, m + k + 5]], c, 3); g.line([[q, m], [x, m], [x, m + 15]], c, w); g.poly([[q + 1, m], [q + 11, m - 5], [q + 11, m + 5]], c); g.line([[q - 7, m - 17], [q - 7, m + 17]], c, w); g.line([[q - 7, m + 15], [q - 19, m + 15]], c, w); },
    // the same, horizontal: drain at (x0, y), source at (x1, y), gate below
    mosh(x0, x1, y, on, col = C.red) { const m = (x0 + x1) / 2, q = y + 17, c = on ? col : C.ink, w = on ? 3.2 : W; g.line([[x0, y], [m - 15, y], [m - 15, q]], c, w); g.line([[m + 15, q], [m + 15, y], [x1, y]], c, w); if (on) g.line([[m - 15, q], [m + 15, q]], c, w); for (const k of [-15, 0, 15]) g.line([[m + k - 5, q], [m + k + 5, q]], c, 3); g.line([[m, q], [m, y], [m + 15, y]], c, w); g.poly([[m, q - 1], [m - 5, q - 11], [m + 5, q - 11]], c); g.line([[m - 17, q + 7], [m + 17, q + 7]], c, w); g.line([[m + 15, q + 7], [m + 15, q + 19]], c, w); },
    // broken curve in pieces [[t0, y0, t1, y1, colour], ...] with vertical edges in the colour of the bigger value
    steps(a, seg, w = 2.8) { seg.forEach(([t0, y0, t1, y1, c], i) => { const n = seg[i + 1]; if (n && Math.abs(n[1] - y1) > 1e-6) g.line([a.at(t1, y1), a.at(t1, n[1])], Math.abs(n[1]) > Math.abs(y1) ? n[4] : c, w * .7); }); seg.forEach(([t0, y0, t1, y1, c]) => g.line([a.at(t0, y0), a.at(t1, y1)], c, w)); },
    fill(a, pts, color, alpha = .15) { g.ctx.globalAlpha = alpha; g.poly(pts.map((q) => a.at(...q)), color); g.ctx.globalAlpha = 1; },
    round(x, y, w, h, r, fill, stroke, lw = 1.6) { const c = g.ctx; c.beginPath(); c.roundRect(x, y, w, h, r); if (fill) { c.fillStyle = fill; c.fill(); } if (stroke) { c.strokeStyle = stroke; c.lineWidth = lw; c.stroke(); } },
  };
  return S;
};

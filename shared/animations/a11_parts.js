/* a11_parts.js — circuit symbols for the animations of package A11 (use after anim.js). g = drawing helpers of anim.js.
   Two-terminal parts go from a = [x, y] to b = [x, y] and draw their own leads. */
window.Parts = (g) => {
  const { C } = g, W = 2.4;
  const frame = (a, b) => { const L = Math.hypot(b[0] - a[0], b[1] - a[1]), u = [(b[0] - a[0]) / L, (b[1] - a[1]) / L], m = [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2]; return (s, n) => [m[0] + s * u[0] - n * u[1], m[1] + s * u[1] + n * u[0]]; };
  const P = {
    wire: (...p) => g.line(p, C.ink, W),
    dot: (...p) => p.forEach(([x, y]) => g.circle(x, y, 4, C.ink)),
    res(a, b, c = C.ink) { const f = frame(a, b), z = 26, q = [a, f(-z, 0)]; for (let i = 0; i < 6; i++) q.push(f(-z + (i + .5) * z / 3, i % 2 ? 9 : -9)); q.push(f(z, 0), b); g.line(q, c, W); },
    cap(a, b, c = C.ink) { const f = frame(a, b); g.line([a, f(-5, 0)], c, W); g.line([f(5, 0), b], c, W); g.line([f(-5, -16), f(-5, 16)], c, 3.2); g.line([f(5, -16), f(5, 16)], c, 3.2); },
    ind(a, b, c = C.ink, side = 1) { const f = frame(a, b), r = 9, q = [a]; for (let k = 0; k < 4; k++) for (let i = 0; i <= 12; i++) { const t = Math.PI * i / 12; q.push(f(-4 * r + (2 * k + 1) * r - r * Math.cos(t), -side * r * 1.15 * Math.sin(t))); } q.push(b); g.line(q, c, W); },
    diode(a, b, on = true) { const f = frame(a, b), c = on ? C.ink : C.light; g.line([a, f(-10, 0)], c, W); g.line([f(10, 0), b], c, W); g.poly([f(-10, -11), f(-10, 11), f(10, 0)], on ? c : '#fff', c, 2); g.line([f(10, -12), f(10, 12)], c, W); },
    sw(a, b, on) { const f = frame(a, b); g.line([a, f(-20, 0)], C.ink, W); g.line([f(20, 0), b], C.ink, W); g.line([f(20, 0), on ? f(-20, 0) : f(-15, 22)], on ? C.red : C.ink, 3); g.circle(...f(-20, 0), 4, '#fff', C.ink, 2); g.circle(...f(20, 0), 4, C.ink); },
    src(minus, plus) { const f = frame(minus, plus), r = 20; g.line([minus, f(-r, 0)], C.ink, W); g.line([f(r, 0), plus], C.ink, W); g.circle(...f(0, 0), r, '#fff', C.ink, 2.2); g.text('+', f(9, 0)[0], f(9, 0)[1], { align: 'center', size: 18 }); g.text('−', f(-9, 0)[0], f(-9, 0)[1], { align: 'center', size: 18 }); },
    // n-channel MOSFET between drain d (top) and source s (below), gate on the left; returns the gate point
    mos([x, y0], [, y1], c = C.ink) { const m = (y0 + y1) / 2, q = x - 22; g.line([[x, y0], [x, m - 18], [q, m - 18]], c, W); g.line([[q, m + 18], [x, m + 18], [x, y1]], c, W); g.line([[q, m], [x, m], [x, m + 18]], c, W); g.poly([[q, m], [q + 11, m - 5], [q + 11, m + 5]], c); for (const k of [-18, 0, 18]) g.line([[q, m + k - 6], [q, m + k + 6]], c, 3.2); g.line([[q - 8, m - 22], [q - 8, m + 22]], c, W); return [q - 8, m]; },
    pm(p, m, label, c = C.blue, off = [0, 0]) { g.text('+', ...p, { color: c, align: 'center' }); g.text('−', ...m, { color: c, align: 'center' }); if (label) g.text(label, (p[0] + m[0]) / 2 + off[0], (p[1] + m[1]) / 2 + off[1], { color: c, align: 'center', math: true, size: 22 }); },
  };
  return P;
};

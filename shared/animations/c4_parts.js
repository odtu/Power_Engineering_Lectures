/* c4_parts.js — circuit symbols for the c4_*.html animations (use after anim.js). K = C4(g), g = drawing helpers of anim.js.
   Two-terminal parts go from a = [x, y] to b = [x, y] and draw their own leads. on = carries current: drawn in colour, otherwise grey. */
window.C4 = (g) => {
  const { C, ctx: x } = g, OFF = '#b8b8b8', RED = C.red;
  const fr = (a, b) => { const L = Math.hypot(b[0] - a[0], b[1] - a[1]), u = [(b[0] - a[0]) / L, (b[1] - a[1]) / L], m = [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2]; return (s, n = 0) => [m[0] + s * u[0] - n * u[1], m[1] + s * u[1] + n * u[0]]; };
  const K = {
    OFF,
    // wires: dots move along the path while the current flows; phase in pixels, negative = against the path
    wire(p, on = true, phase = null, c = RED, w = 3) { g.line(p, on ? c : OFF, w); if (on && phase !== null) g.flow(p, phase, c, 26, 4.6); },
    res(a, b, c = C.ink, w = 3, z = 26) { const f = fr(a, b), q = [a, f(-z)]; for (let i = 0; i < 6; i++) q.push(f(-z + (i + .5) * z / 3, i % 2 ? 10 : -10)); q.push(f(z), b); g.line(q, c, w); },
    ind(a, b, c = C.ink, w = 3, side = 1, r = 9) { const f = fr(a, b), q = [a]; for (let k = 0; k < 4; k++) for (let i = 0; i <= 12; i++) { const t = Math.PI * i / 12; q.push(f(-4 * r + (2 * k + 1) * r - r * Math.cos(t), -side * r * 1.2 * Math.sin(t))); } q.push(b); g.line(q, c, w); },
    cap(a, b, c = C.ink, w = 3, h = 16) { const f = fr(a, b); g.line([a, f(-5)], c, w); g.line([f(5), b], c, w); g.line([f(-5, -h), f(-5, h)], c, w + .6); g.line([f(5, -h), f(5, h)], c, w + .6); },
    diode(a, b, on, c = RED, s = 11) { const f = fr(a, b), k = on ? c : OFF, e = on ? c : '#8a8a8a'; g.line([a, f(-s)], k, 3); g.line([f(s), b], k, 3); g.poly([f(-s, -s), f(-s, s), f(s)], on ? c : '#fff', e, 2.2); g.line([f(s, -s - 1), f(s, s + 1)], e, 3); },
    // thyristor = diode with a gate; fire = gate pulse at this moment
    scr(a, b, on, fire = false, c = RED, s = 11, side = 1) { K.diode(a, b, on, c, s); const f = fr(a, b); g.line([f(s, side * 3), f(s + 9, side * (s + 7))], fire ? C.purple : on ? c : '#8a8a8a', fire ? 4 : 2.4); },
    // n-channel MOSFET with its body diode, drain above, source below, gate on the left; IGBT, collector above. h = length of the leads
    mos(cx, cy, h, on, c = RED, gate = C.purple, k = 1) { const w = on ? 4 : 2.6, s = on ? c : '#8a8a8a', L = (p, col = s, ww = w) => g.line(p.map(([u, v]) => [cx + u * k, cy + v * k]), col, ww), H = h / 2 / k; L([[0, -H], [0, -18], [-22, -18]]); L([[-22, 18], [0, 18], [0, H]]); L([[-22, 0], [0, 0], [0, 18]], s, 2.2); g.poly([[-21, 0], [-10, -5], [-10, 5]].map(([u, v]) => [cx + u * k, cy + v * k]), s); if (on) L([[-22, -25], [-22, 25]], s, 4); else for (const q of [-18, 0, 18]) L([[-22, q - 6], [-22, q + 6]], s, 4);
      L([[-30, -22], [-30, 22]], on ? gate : '#8a8a8a', 3); L([[-30, 18], [-52, 18]], on ? gate : '#8a8a8a', 3); L([[0, -32], [22, -32], [22, 32], [0, 32]], '#8a8a8a', 2); g.poly([[22, -9], [13, 7], [31, 7]].map(([u, v]) => [cx + u * k, cy + v * k]), '#fff', '#8a8a8a', 2); L([[13, -9], [31, -9]], '#8a8a8a', 2.4); },
    igbt(cx, cy, h, on, c = RED, gate = C.purple, k = 1) { const w = on ? 4 : 2.6, s = on ? c : '#8a8a8a', L = (p, col = s, ww = w) => g.line(p.map(([u, v]) => [cx + u * k, cy + v * k]), col, ww), H = h / 2 / k; L([[0, -H], [0, -26], [-22, -8]]); L([[-22, 8], [0, 26], [0, H]]); L([[-22, -24], [-22, 24]], s, 4); g.poly([[-2, 24], [-15, 20], [-8, 11]].map(([u, v]) => [cx + u * k, cy + v * k]), s); L([[-30, -22], [-30, 22]], on ? gate : '#8a8a8a', 3); L([[-30, 0], [-52, 0]], on ? gate : '#8a8a8a', 3); },
    sw(a, b, on, c = RED) { const f = fr(a, b), k = on ? c : OFF; g.line([a, f(-19)], k, 3); g.line([f(19), b], k, 3); g.line([f(-19), on ? f(19) : f(14, -21)], on ? c : C.ink, 3.4); for (const q of [-19, 19]) g.circle(...f(q), 4.5, on ? c : C.ink); },
    dc(minus, plus, c = C.ink, r = 20) { const f = fr(minus, plus); g.line([minus, f(-r)], c, 3); g.line([f(r), plus], c, 3); g.circle(...f(0), r, '#fff', c, 2.6); g.text('+', ...f(r * .45), { align: 'center', size: r, color: c }); g.text('−', ...f(-r * .45), { align: 'center', size: r, color: c }); },
    ac(a, b, c = C.ink, r = 20) { const f = fr(a, b), m = f(0), q = []; g.line([a, f(-r)], c, 3); g.line([f(r), b], c, 3); g.circle(...m, r, '#fff', c, 2.6); for (let i = -20; i <= 20; i++) q.push([m[0] + i * r * .03, m[1] - r * .36 * Math.sin(i / 20 * Math.PI)]); g.line(q, c, 2.4); },
    battery(minus, plus, c = C.ink) { const f = fr(minus, plus); g.line([minus, f(-14)], c, 3); g.line([f(14), plus], c, 3); for (const [q, h, w] of [[-14, 9, 5], [-5, 17, 3], [5, 9, 5], [14, 17, 3]]) g.line([f(q, -h), f(q, h)], c, w); },
    // armature: circle with two brushes, terminals above and below
    arm(cx, cy, r, c = C.ink, turn = null) { for (const s of [-1, 1]) g.poly([[cx - 9, cy + s * r - 7], [cx + 9, cy + s * r - 7], [cx + 9, cy + s * r + 7], [cx - 9, cy + s * r + 7]], C.ink); g.circle(cx, cy, r, '#fff', c, 3); if (turn !== null) for (let i = 0; i < 6; i++) { const a = turn + i * Math.PI / 3; g.line([[cx + r * .3 * Math.cos(a), cy - r * .3 * Math.sin(a)], [cx + r * .72 * Math.cos(a), cy - r * .72 * Math.sin(a)]], '#d2d2d2', 5); } },
    dot(...p) { for (const [u, v] of p) g.circle(u, v, 4.5, C.ink); }, term(...p) { for (const [u, v] of p) g.circle(u, v, 5.5, '#fff', C.ink, 2.4); },
    pm(p, m, label, c = C.blue, size = 24, dx = 0) { g.text('+', ...p, { color: c, align: 'center', size: 22 }); g.text('−', ...m, { color: c, align: 'center', size: 22 }); if (label) g.text(label, (p[0] + m[0]) / 2 + dx, (p[1] + m[1]) / 2, { color: c, align: 'center', math: true, size }); },
    card(px, py, w, h, c = '#f6f6f7', r = 10) { x.fillStyle = c; x.beginPath(); x.roundRect(px, py, w, h, r); x.fill(); },
    glow(px, py, k, r = 60) { k = Math.min(1, k); if (k < .02) return; const q = x.createRadialGradient(px, py, 3, px, py, r); q.addColorStop(0, `rgba(240,90,20,${.8 * k})`); q.addColorStop(1, 'rgba(240,90,20,0)'); x.fillStyle = q; x.fillRect(px - r, py - r, 2 * r, 2 * r); },
    // area between a curve and zero (or another level), a = axes of anim.js
    area(a, f, from, to, c, z = 0, n = 160) { const q = [a.at(from, z)]; for (let i = 0; i <= n; i++) { const u = from + (to - from) * i / n; q.push(a.at(u, f(u))); } q.push(a.at(to, z)); g.poly(q, c); },
    // sentence with **bold** parts, centred or left
    say(s, px, py, { size = 21, align = 'center', color = C.ink } = {}) {
      const parts = s.split('**'), F = (b) => `${b ? '700' : '400'} ${size}px Calibri, Carlito, "Segoe UI", system-ui, sans-serif`; let w = 0; parts.forEach((q, i) => { x.font = F(i % 2); w += x.measureText(q).width; });
      let u = align === 'center' ? px - w / 2 : align === 'right' ? px - w : px; x.textAlign = 'left'; x.textBaseline = 'middle'; x.fillStyle = color; parts.forEach((q, i) => { x.font = F(i % 2); x.fillText(q, u, py); u += x.measureText(q).width; });
    },
  };
  return K;
};

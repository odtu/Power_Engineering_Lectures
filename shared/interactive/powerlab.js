/* PowerLab helpers for the interactive pages: solid magnetic cores and windings as SVG text (same drawing as in shared/animations/anim.js).
   PL.core(x, y, w, h, q)   closed core, front face x y w h, limbs q wide; optional { dx, dy } depth, { fill }
   PL.turns(xl, xr, ys)     winding on a vertical limb between xl and xr, one turn starting at each height in ys;
                            from: 'left' (leads on the left) or 'right' (mirror image); colour with { color }
   PL.turnsTop(xs, yt, yb)  winding on a horizontal limb between yt (top) and yb
   Right-hand rule: with from 'left', a current that enters at the first (upper) turn crosses the front to the right and drives flux UP the limb. */
(function () {
  'use strict';
  const INK = '#222', pt = (a) => a.map((p) => p[0].toFixed(1) + ',' + p[1].toFixed(1)).join(' ');
  const face = (p, c) => `<polygon points="${pt(p)}" fill="${c}" stroke="${INK}" stroke-width="1.6" stroke-linejoin="round"/>`;
  const dark = (c) => (/^#[0-9a-f]{6}$/i.test(c) ? '#' + [1, 3, 5].map((i) => Math.round(parseInt(c.slice(i, i + 2), 16) * .5).toString(16).padStart(2, '0')).join('') : '#5b3204');
  const tube = (p, color = '#d97706', w = 4.6) => `<polyline points="${pt(p)}" fill="none" stroke="${dark(color)}" stroke-width="${w + 2.4}" stroke-linejoin="round" stroke-linecap="round"/><polyline points="${pt(p)}" fill="none" stroke="${color}" stroke-width="${w}" stroke-linejoin="round" stroke-linecap="round"/>`;
  window.PL = {
    face, tube,
    core(x, y, w, h, q, { dx = 26, dy = -18, fill = '#d9dde3', top = '#eef0f3', side = '#b4bac4' } = {}) {
      const a = x + q, b = x + w - q, u = y + q, v = y + h - q;
      return face([[x, y], [x + w, y], [x + w + dx, y + dy], [x + dx, y + dy]], top) + face([[x + w, y], [x + w + dx, y + dy], [x + w + dx, y + h + dy], [x + w, y + h]], side) + face([[x, y], [x + w, y], [x + w, y + h], [x, y + h]], fill) +
        face([[a, u], [b, u], [b, v], [a, v]], '#fff') + face([[a, u], [a + dx, u], [a + dx, v + dy], [a, v]], side) + face([[a, v], [a + dx, v + dy], [b, v + dy], [b, v]], top);
    },
    turns(xl, xr, ys, { dx = 26, dy = -18, color, from = 'left', w } = {}) {
      return ys.map((q) => tube(from === 'left'
        ? [[xl + 1, q - 6], [xl - 4, q - 4], [xl - 5, q - 1], [xl, q], [xr, q + 5], [xr + 4, q + 3], [xr + dx + 2, q + 5 + dy], [xr + dx + 4, q + 8 + dy], [xr + dx + 1, q + 11 + dy]]
        : [[xr + dx + 1, q - 6 + dy], [xr + dx + 4, q - 3 + dy], [xr + dx + 2, q + dy], [xr + 4, q - 2], [xr, q], [xl, q + 5], [xl - 5, q + 6], [xl - 4, q + 9], [xl + 1, q + 11]], color, w)).join('');
    },
    turnsTop(xs, yt, yb, { dx = 26, dy = -18, color, w } = {}) { return xs.map((u) => tube([[u - 9, yb - 1], [u - 6, yb + 4], [u - 2, yb + 4], [u, yb], [u + 4, yt], [u + 6, yt - 3], [u + 5 + dx, yt + dy - 3], [u + 9 + dx, yt + dy - 3], [u + 10 + dx, yt + dy + 1]], color, w)).join(''); },
  };
})();

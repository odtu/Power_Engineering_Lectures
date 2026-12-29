"""Package C1: three-phase quantities, materials, MMF"""
from kit import *

def _t(ax, x, y, s, color=INK, **kw): return ax.text(x, y, s, color=color, ha=kw.pop('ha', 'center'), va=kw.pop('va', 'center'), **kw)
def _arr(ax, a, b, color=INK, lw=2.4, z=6, style='-|>', ms=18): ax.annotate('', b, a, arrowprops=dict(arrowstyle=style, color=color, lw=lw, mutation_scale=ms, shrinkA=0, shrinkB=0), zorder=z)
def _imp(ax, a, b, color, l=1.05, w=.36):
    a, b = np.array(a, float), np.array(b, float); m, u = (a + b) / 2, (b - a) / np.hypot(*(b - a)); n = np.array([-u[1], u[0]]); ax.plot(*np.array([a, b]).T, color=color, lw=2.6, zorder=3)
    ax.add_patch(Polygon([m + s * u * l / 2 + t * n * w / 2 for s, t in ((-1, -1), (1, -1), (1, 1), (-1, 1))], fc='white', ec=color, lw=2.6, zorder=4))

# ---------- 03: the same line feeds a star and a delta ----------
@fig('EE361/C1_star_delta')
def star_delta():
    f, ax = canvas(9, 7.3, (0, 10.6), (-1.35, 7.25)); r = 1.5
    for x0, name in ((2.35, 'Star (Y)'), (8.0, 'Delta (Δ)')):
        c = np.array([x0, 3.45]); T = [c + r * np.array([np.cos(np.radians(q)), np.sin(np.radians(q))]) for q in (90, 210, 330)]; _t(ax, x0, 7.0, name, weight='bold', fontsize=20)
        if x0 < 5:
            for q, col in zip(T, PHASE): _imp(ax, q, c, col, l=.8, w=.32)
            ax.add_patch(Circle(c, .09, fc=INK, zorder=6))
        else:
            for k, col in enumerate(PHASE): _imp(ax, T[k], T[(k + 1) % 3], col)
        wire(ax, T[0], (x0, 6.45), lw=2.6); wire(ax, T[1], (T[1][0] - .55, T[1][1]), lw=2.6); wire(ax, T[2], (T[2][0] + .55, T[2][1]), lw=2.6)
        for q in T: ax.add_patch(Circle(q, .09, fc=INK, zorder=6))
        _arr(ax, (x0, 6.3), (x0, 5.45), RED, 3); _t(ax, x0 + .22, 5.95, '$I_{line}$ = 10 A', color=RED, ha='left', fontsize=18)
    a, b = np.array([2.35, 4.95]), np.array([2.35 - r * np.cos(np.pi / 6), 3.45 - r / 2]); n = np.array([-.82, .47]) * .62
    # star: winding voltage and current
    _arr(ax, a + n * 1.3, b + n * 1.3, BLUE, 2, style='<|-|>', ms=14); _t(ax, .72, 4.75, '$V_{LL}$\n400 V', color=BLUE, fontsize=17, linespacing=1.1); _arr(ax, (2.72, 4.75), (2.72, 3.6), BLUE, 2, style='<|-|>', ms=14); _t(ax, 2.92, 4.32, '$V_{LL}/\\sqrt{3}$\n231 V', color=BLUE, ha='left', fontsize=17, linespacing=1.1)
    _t(ax, 2.35, 1.9, 'phase current = line current', color=RED, fontsize=16)
    # delta
    a, b = a + (5.65, 0), b + (5.65, 0); _arr(ax, a + n * .75, b + n * .75, BLUE, 2, style='<|-|>', ms=14); _t(ax, 6.3, 4.62, '$V_{LL}$\n400 V', color=BLUE, fontsize=17, linespacing=1.1)
    p, q = np.array([8.0 + r * np.cos(np.pi / 6), 2.7]), np.array([8.0, 4.95]); u = (q - p) / np.hypot(*(q - p)); m = np.array([.87, .5]) * .42; _arr(ax, p + u * .85 + m, p + u * 1.85 + m, RED, 2.6); _t(ax, 9.2, 4.45, '$I_{line}/\\sqrt{3}$\n5.77 A', color=RED, ha='left', fontsize=17, linespacing=1.1)
    _t(ax, 8.0, 1.9, 'phase voltage = line voltage', color=BLUE, fontsize=16)
    for x, s, v in ((2.35, r'$3\cdot\dfrac{V_{LL}}{\sqrt{3}}\cdot I_{line}$', '3 · 231 V · 10 A'), (8.0, r'$3\cdot V_{LL}\cdot\dfrac{I_{line}}{\sqrt{3}}$', '3 · 400 V · 5.77 A')): _t(ax, x, .95, s, fontsize=20); _t(ax, x, .12, v, fontsize=17)
    ax.plot([5.3, 5.3], [-.2, 7.2], color=LIGHT, lw=1.4); ax.add_patch(FancyBboxPatch((.6, -1.25), 9.4, .85, boxstyle='round,pad=0,rounding_size=.1', fc='#f1f1f3', ec='none')); _t(ax, 5.3, -.83, r'both:  $|S| = \sqrt{3}\, V_{LL}\, I_{line}$ = 6.93 kVA', fontsize=20); return f

# ---------- 03: three voltages ----------
@fig('EE361/C1_three_voltages')
def three_voltages():
    f, ax = canvas(8.6, 6.4, (0, 10), (0, 7.4)); ax.set_aspect('auto'); t = np.linspace(0, 32, 700); X = lambda v: .95 + v * .262; Y = lambda v: 3.3 + v * .0072
    for v in (325, -325): ax.plot([X(0), X(32)], [Y(v)] * 2, color=LIGHT, lw=1.3, ls=(0, (5, 4)))
    _arr(ax, (X(0), Y(0)), (X(33.7), Y(0)), lw=1.5, ms=15); _arr(ax, (X(0), Y(-350)), (X(0), Y(400)), lw=1.5, ms=15); _t(ax, X(33.7), Y(0) - .34, '$t$')
    for k, (c, n) in enumerate(zip(PHASE, 'abc')): ax.plot(X(t), Y(325 * np.sin(2 * np.pi * (t / 20 - k / 3))), color=c, lw=3.2); _t(ax, X(5 + 20 * k / 3), Y(325) + .28, f'$V_{n}$', color=c, fontsize=21)
    ax.plot([X(0), X(32)], [Y(230)] * 2, color=PURPLE, lw=2, ls=(0, (2, 2))); _t(ax, X(0) - .12, Y(325), '$V_{max}$\n325 V', ha='right', fontsize=16, linespacing=1.05); _t(ax, X(32) + .1, Y(230), 'RMS\n230 V', ha='left', color=PURPLE, fontsize=16, linespacing=1.05)
    y = Y(-325) - .55
    for a, b, s in ((5, 11.667, '$2\\pi/3$ = 6.67 ms'), (11.667, 18.333, '$2\\pi/3$')):
        _arr(ax, (X(a), y), (X(b), y), INK, 1.8, style='<|-|>', ms=14)
    for v in (5, 11.667, 18.333): ax.plot([X(v)] * 2, [y - .1, Y(325)], color=GREY, lw=1.2, ls=(0, (4, 4)), zorder=0)
    _t(ax, X(8.33), y - .33, '6.67 ms', fontsize=16); _t(ax, X(15), y - .33, '6.67 ms', fontsize=16); _t(ax, X(27), y - .02, '$T$ = 20 ms', fontsize=17); return f

# ---------- 03: 230 V ± 10 % ----------
@fig('EE361/C1_voltage_band')
def band():
    f, ax = canvas(14, 3.7, (0, 14), (0, 3.7)); X = lambda v: .6 + (v - 200) * .213; y = 1.3
    ax.add_patch(Rectangle((X(207), y), X(253) - X(207), .8, fc='#cfe6d1', ec=GREEN, lw=1.8)); ax.plot([X(200), X(260)], [y, y], color=INK, lw=1.8)
    for v in range(200, 261, 10): ax.plot([X(v)] * 2, [y - .1, y], color=INK, lw=1.6); _t(ax, X(v), y - .36, f'{v}', color=GREY, fontsize=16)
    _t(ax, X(260) + .25, y - .36, 'V', color=GREY, fontsize=16, ha='left')
    for v, s in ((207, '−10 %\n207 V'), (253, '+10 %\n253 V')): _t(ax, X(v) + (-.12 if v < 230 else .12), y + .4, s, color=GREEN, ha='right' if v < 230 else 'left', fontsize=17, weight='bold', linespacing=1.1)
    for v, s, c, w in ((220, '220 V: Europe, Turkey before', GREY, 'normal'), (230, '230 V now', BLUE, 'bold'), (240, '240 V: UK before', GREY, 'normal')):
        ax.plot([X(v)] * 2, [y, y + .8], color=c, lw=4 if v == 230 else 3); ax.plot([X(v)] * 2, [y + .8, y + (1.62 if v == 230 else 1.1)], color=c, lw=1.4); _t(ax, X(v) + (0 if v == 230 else -.0), y + (1.95 if v == 230 else 1.35), s, color=c, weight=w, fontsize=22 if v == 230 else 17, ha='center' if v == 230 else ('right' if v < 230 else 'left'))
    return f

# ---------- 04: what conducts, what insulates ----------
def _core(ax, z=2):
    X, Y, W, H, q, g = 2.6, 1.0, 4.4, 4.6, 1.05, .5; m = Y + H / 2
    solid(ax, [(X, Y), (X + W, Y), (X + W, m - g / 2), (X + W - q, m - g / 2), (X + W - q, Y + q), (X + q, Y + q), (X + q, Y + H - q), (X + W - q, Y + H - q), (X + W - q, m + g / 2), (X + W, m + g / 2), (X + W, Y + H), (X, Y + H)], depth=(.95, .65), z=z)
    return X, Y, W, H, q, g, m
def _flux(ax, X, Y, W, H, q, z, gaps=(.28, .52, .77), lw=2.6):
    for o in gaps: o *= q; ax.plot([X + o, X + W - o, X + W - o, X + o, X + o], [Y + o, Y + o, Y + H - o, Y + H - o, Y + o], color=GREEN, lw=lw, zorder=z, solid_joinstyle='round')
@fig('EE361/C1_conductors')
def conductors():
    f, ax = canvas(9.4, 6.9, (-1.7, 10.2), (.4, 7.6)); X, Y, W, H, q, g, m = _core(ax); _flux(ax, X, Y, W, H, q, 2.15); coil3d(ax, X, q, m - 1.05, m + .95, 6, depth=(.95, .65), lw=6, lead=2.2)
    for y, d in ((Y + H - .52 * q, 1), (Y + .52 * q, -1)): ax.add_patch(Polygon([(X + W / 2 + .22 * d, y), (X + W / 2 - .16 * d, y + .19), (X + W / 2 - .16 * d, y - .19)], fc=GREEN, zorder=2.2))
    _arr(ax, (.35, m + 1.32), (1.55, m + 1.32), RED, 3); _t(ax, .95, m + 1.68, '$I$', color=RED, fontsize=21); _t(ax, X + W / 2 + .66, Y + H / 2 + .75, '$\\Phi$', color=GREEN, fontsize=23)
    _t(ax, .1, .75, 'Copper, aluminium\nconduct the current', color=ORANGE, weight='bold', fontsize=18, linespacing=1.2); note(ax, '', (1.2, m - 1.05), (.3, 1.3), color=ORANGE); _t(ax, 8.75, 7.0, 'Iron, electrical steel\nconduct the flux', color=GREEN, weight='bold', fontsize=18, linespacing=1.2); note(ax, '', (X + W - .1, Y + H - .5), (8.6, 6.45), color=GREEN); return f
@fig('EE361/C1_insulators')
def insulators():
    f, ax = canvas(9.4, 6.4, (-1.9, 10.6), (-.1, 7.6)); X, Y, W, H, q, g, m = _core(ax); _flux(ax, X, Y, W, H, q, 2.15); coil3d(ax, X, q, m - 1.05, m + .95, 6, depth=(.95, .65), lw=6, lead=0)
    s = np.linspace(-1, 1, 60); ax.plot(X + q + 1.35 - .22 * (1 - s ** 2), m + 1.75 * s, color=GREEN, lw=1.7, ls=(0, (5, 3)), zorder=2.05)     # leakage inside the window and outside
    s = np.linspace(-np.pi / 2, np.pi / 2, 60)
    for a, b in ((.75, 1.55), (1.35, 2.0)): ax.plot(X - a * np.cos(s), m + b * np.sin(s), color=GREEN, lw=1.7, ls=(0, (5, 3)), zorder=1)
    s = np.linspace(-np.pi / 2, np.pi / 2, 50); ax.plot(X + W - .05 + .6 * np.cos(s), m + .62 * np.sin(s), color=GREEN, lw=1.7, ls=(0, (5, 3)), zorder=5)
    c = (-.05, 5.65); ax.add_patch(Circle(c, 1.15, fc='white', ec=INK, lw=1.8, zorder=6)); ax.add_patch(Circle(c, .88, fc='#f5d76e', ec=INK, lw=1.4, zorder=7)); ax.add_patch(Circle(c, .58, fc='#d8843f', ec=INK, lw=1.4, zorder=8)); ax.plot([c[0] + .85, X - .05], [c[1] - .78, m + .62], color=INK, lw=1.3, zorder=6); _t(ax, *c, 'copper', zorder=9, fontsize=15)
    _t(ax, -.05, 7.2, 'Plastic stops the current', color='#a07400', weight='bold', fontsize=18); _t(ax, 9.3, 4.35, 'Air gap', color=GREEN, weight='bold', fontsize=18); _t(ax, 9.3, 3.7, 'the flux\nstill crosses', color=GREEN, fontsize=17, linespacing=1.15); note(ax, '', (X + W + .6, m + .1), (8.3, 3.6), color=GREEN)
    _t(ax, .35, .45, 'Air, copper, aluminium:\nonly a weak barrier for flux', color=GREEN, weight='bold', fontsize=18, linespacing=1.2); note(ax, '', (X - 1.17, m - 1.0), (.5, 1.05), color=GREEN); return f

# ---------- 04: density = material × field ----------
@fig('EE361/C1_density')
def density():
    f, ax = canvas(9, 7.6, (0, 10.6), (-.1, 8.85)); w, h = 2.6, 1.55; xs = (1.2, 4.35, 7.5)
    for y0, sym, val, c, rows in ((5.55, '$\\vec{E}$', 'same field $E$ = 0.05 V/m', RED, (('Copper', 12, '2.9 A/mm²', '#e9b27f'), ('Aluminium', 7, '1.8 A/mm²', '#d5d9df'), ('Sea water', 0, '0.25 A/m²', '#cfe6f5'))),
                                  (.85, '$\\vec{H}$', 'same field $H$ = 100 A/m', GREEN, (('Steel, $\\mu_r$ = 4000', 12, '0.50 T', '#c3c9d2'), ('Ferrite, $\\mu_r$ = 2000', 6, '0.25 T', '#a9adb5'), ('Air, copper', 0, '0.00013 T', '#ffffff')))):
        _t(ax, 0.05, y0 + h + 1.0, val, ha='left', fontsize=18, weight='bold'); _t(ax, 10.3, y0 + h + 1.0, 'density: 1 line = ' + ('0.24 A/mm²' if c == RED else '0.04 T'), ha='right', fontsize=16, color=GREY)
        _arr(ax, (.1, y0 + h / 2), (.95, y0 + h / 2), BLUE if c == RED else ORANGE, 3); _t(ax, .5, y0 + h / 2 + .42, sym, color=BLUE if c == RED else ORANGE, fontsize=21)
        for x, (n, k, v, fc) in zip(xs, rows):
            solid(ax, [(x, y0), (x + w, y0), (x + w, y0 + h), (x, y0 + h)], depth=(.32, .22), fc=fc, z=2)
            for j in range(k): yy = y0 + h * (j + .5) / k; _arr(ax, (x + .1, yy), (x + w - .08, yy), c, 1.8, z=4, ms=11)
            if not k: _t(ax, x + w / 2, y0 + h / 2, 'not even\none line', fontsize=16, color=GREY, zorder=5, linespacing=1.1)
            _t(ax, x + w / 2 + .1, y0 + h + .52, n, fontsize=16.5); _t(ax, x + w / 2, y0 - .38, v, color=c, weight='bold', fontsize=19)
    return f

# ---------- 05: the path counts every turn ----------
@fig('EE361/C1_mmf')
def mmf():
    f, ax = canvas(9, 7, (-.6, 9.6), (-.35, 7.6)); X, Y, S, q = 1.5, .8, 5.6, 1.35; m = Y + S / 2
    ax.add_patch(Rectangle((X, Y), S, S, fc=STEEL, ec=INK, lw=2)); o = q / 2; ax.add_patch(Rectangle((X + o, Y + o), S - 2 * o, S - 2 * o, fc='#fbe9d2', ec='none', alpha=.75, zorder=1.5)); ax.add_patch(Rectangle((X + q, Y + q), S - 2 * q, S - 2 * q, fc='#fffaf2', ec=INK, lw=2, zorder=2))
    ax.plot([X + o, X + S - o, X + S - o, X + o, X + o], [Y + o, Y + o, Y + S - o, Y + S - o, Y + o], color=GREEN, lw=3.2, ls=(0, (6, 3)), zorder=3)
    for x, y, d in ((m + X - Y, Y + S - o, (1, 0)), (m + X - Y, Y + o, (-1, 0)), (X + S - o, m, (0, -1))): d = np.array(d); n = np.array([-d[1], d[0]]); p = np.array([x, y]); ax.add_patch(Polygon([p + .28 * d, p - .16 * d + .22 * n, p - .16 * d - .22 * n], fc=GREEN, zorder=4))
    ys = np.linspace(Y + q + .42, Y + S - q - .42, 5)
    for y in ys:
        for x, out in ((X - .38, True), (X + q + .38, False)):
            ax.add_patch(Circle((x, y), .25, fc='white', ec=ORANGE, lw=2.8, zorder=5))
            if out: ax.add_patch(Circle((x, y), .08, fc=ORANGE, zorder=6))
            else:
                for s in (-1, 1): ax.plot([x - .15, x + .15], [y - .15 * s, y + .15 * s], color=ORANGE, lw=2.6, zorder=6)
    _t(ax, X + S - q - .75, m + .3, '5 × 10 A', fontsize=17, color='#b45309', weight='bold', zorder=6); _t(ax, X + S - q - .75, m - .2, '= 50 A', fontsize=19, color='#b45309', weight='bold', zorder=6)
    _t(ax, X + S + .25, Y + S - .55, 'path $C$:\n$l$ = 0.5 m', color=GREEN, ha='left', fontsize=18, linespacing=1.25); note(ax, '', (X + S - o, Y + S - 1.5), (X + S + .2, Y + S - .9), color=GREEN)
    _t(ax, m + X - Y, 7.15, '$H\\,l$ = current through the coloured area = $NI$', fontsize=19); _t(ax, m + X - Y, .1, 'The outer wires are not inside the path: they do not count', fontsize=16, color=GREY); return f

# ---------- 05: exercise ----------
@fig('EE361/C1_exercise_core')
def exercise_core():
    f, ax = canvas(9, 6.7, (-.9, 11), (.3, 8.0)); X, Y, W, H, q = 2.3, .7, 4.4, 5.6, 1.15; D = (1.35, .95); solid(ax, [(X, Y), (X + W, Y), (X + W, Y + H), (X, Y + H)], [[(X + q, Y + q), (X + W - q, Y + q), (X + W - q, Y + H - q), (X + q, Y + H - q)]], depth=D)
    o = q / 2; ax.plot([X + o, X + W - o, X + W - o, X + o, X + o], [Y + o, Y + o, Y + H - o, Y + H - o, Y + o], color=GREEN, lw=2.6, ls=(0, (6, 3)), zorder=2.15)
    for y, d in ((Y + H - o, 1), (Y + o, -1)): ax.add_patch(Polygon([(X + W / 2 + .24 * d, y), (X + W / 2 - .16 * d, y + .2), (X + W / 2 - .16 * d, y - .2)], fc=GREEN, zorder=2.2))
    p0, p1 = coil3d(ax, X, q, Y + 1.7, Y + H - 1.7, 5, depth=D, lw=6, lead=2); 
    for p in (p0, p1): ax.add_patch(Circle(p, .12, fc='white', ec=ORANGE, lw=2.4, zorder=5))
    _arr(ax, (.35, p1[1] + .38), (1.5, p1[1] + .38), RED, 3); _t(ax, .9, p1[1] + .75, '10 A', color=RED, weight='bold', fontsize=19); _t(ax, .75, (p0[1] + p1[1]) / 2, '5 turns', color=ORANGE, weight='bold', fontsize=19)
    m = Y + H * .47; ax.add_patch(Polygon([(X + W - q, m), (X + W, m), (X + W + D[0], m + D[1]), (X + W - q + D[0], m + D[1])], fc='#f3b6c0', ec=RED, lw=1.6, alpha=.55, zorder=2.25)); _t(ax, 8.3, m + .55, '$A$ = 2500 mm²', color=RED, ha='left', fontsize=18)
    _t(ax, 9.5, 6.2, '$H$ = ?\n$B$ = ?', fontsize=22, linespacing=1.4, zorder=5)
    _t(ax, X + 1.9, Y + H + 1.3, 'mean length $l$ = 500 mm,  $\\mu_r$ = 4000', fontsize=18); return f

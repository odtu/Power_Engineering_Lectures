from A03_h import *
from A03_h import _front

@fig('EE361/final_2017_q2b')
def q2b():
    f, ax = cv(-2.6, 12.4, -2.6, 7.0, .62); D = (.75, .5); w = 1.35
    solid(ax, [(0, 0), (2.4, 0), (2.4, 1.5), (w, 1.5), (w, 4.9), (8.6, 4.9), (8.6, 1.5), (7.2, 1.5), (7.2, 0), (9.95, 0), (9.95, 6.2), (0, 6.2)], (), D)
    solid(ax, [(3.3, 0), (5.9, 0), (5.9, 1.5), (3.3, 1.5)], (), D, z=3); lo, hi = coil3d(ax, 0, w, 2.0, 4.4, 6, D, lead=1.4); term(ax, lo, hi); tip(ax, (-1.2, hi[1]), (-.4, hi[1]), RED, ms=22); T(ax, -.85, hi[1] + .5, '$I$', RED, fontsize=20); T(ax, -.75, 3.2, '$N$', fontsize=20)
    wire(ax, (-1.2, 0), (11.6, 0), lw=2.4)
    for x in np.arange(-1.0, 11.6, .42): wire(ax, (x, 0), (x - .3, -.36), lw=1.4)
    mu(ax, 5, 5.55); mu(ax, 4.6, .75); T(ax, 5.2, 3.55, '$g_1 < g_2$', fontsize=20)
    for a, b, s in ((2.4, 3.3, '$g_1$'), (5.9, 7.2, '$g_2$')):
        for q in (a, b): wire(ax, (q, 1.55), (q, 2.5), ls=':', lw=1.5)
        ar(ax, (a, 2.3), (b, 2.3), lw=1.4, style='<|-|>', ms=11); T(ax, (a + b) / 2, 2.72, s)
    T(ax, 5.6, -1.6, 'This part can move freely\non the horizontal axis', ha='left'); curve(ax, (5.4, -1.5), (4.3, .4), -.3); return f

@fig('EE361/final_2017_q2c')
def q2c():
    f, ax = cv(-3.0, 10.8, -.2, 9.6, .62); D = (.75, .5); a, b = 3.9, 5.2
    solid(ax, [(0, 0), (9.1, 0), (9.1, 6), (b, 6), (b, 4.6), (7.7, 4.6), (7.7, 1.3), (b, 1.3), (b, 2.85), (a, 2.85), (a, 1.3), (1.4, 1.3), (1.4, 4.6), (a, 4.6), (a, 6), (0, 6)], (), D)
    lo, hi = coil3d(ax, a, b - a, 1.5, 2.6, 4, D, lead=1.15); term(ax, lo, hi); tip(ax, (lo[0], hi[1]), (a, hi[1]), RED, ms=20); T(ax, lo[0] + .45, hi[1] + .42, '$I$', RED, zorder=5); T(ax, lo[0] + .5, 2.05, '$N$', zorder=5)
    solid(ax, [(a, 3.6), (b, 3.6), (b, 7.3), (a, 7.3)], (), D, z=3); _front(ax, b, b + 1.0, 4.6, 6, 'ltb')
    ar(ax, ((a + b) / 2, 6.3), ((a + b) / 2, 8.6), GREEN, 3, 8, 24); T(ax, (a + b) / 2, 9.1, r'$\vec F$', GREEN, fontsize=22); T(ax, (a + b) / 2, 5.0, r'$\mu \rightarrow \infty$', rotation=90); mu(ax, 2.2, .65)
    T(ax, .6, 8.2, 'This part can move freely\non the vertical axis'); curve(ax, (2.6, 7.7), (4.1, 6.75), -.25); return f

@fig('EE361/final_2017_q2d')
def q2d():
    f, ax = cv(-1.7, 15.2, -3.0, 8.4, .6); D = (1.25, .85); w = 1.3; H = 4.6; X = 6.2; g = .9
    solid(ax, [(0, -g - 1.2), (X, -g - 1.2), (X, -g), (0, -g)], (), D, z=1); solid(ax, [(0, 0), (w, 0), (w, H - 1.3), (X - w, H - 1.3), (X - w, 0), (X, 0), (X, H), (0, H)], (), D)
    l, r = coilH(ax, 1.9, 4.1, H - 1.3, 1.3, 5, D, up=.9); term(ax, l, r); tip(ax, (r[0], r[1] - .15), (r[0], r[1] - .95), RED, ms=22); T(ax, r[0] + .4, r[1] - .5, '$I$', RED, fontsize=20); T(ax, 3.0, H - 1.85, '$N$', fontsize=20); mu(ax, 5.25, H - .65); mu(ax, 3.1, -g - .62)
    x = 10.2; W = 2 * w; solid(ax, [(x, -g - 1.2), (x + W, -g - 1.2), (x + W, -g), (x, -g)], (), D, z=1); solid(ax, [(x, 0), (x + W, 0), (x + W, H), (x, H)], (), D)
    lo, hi = coil3d(ax, x, W, 1.3, 3.5, 5, D, lead=1.3); term(ax, lo, hi); tip(ax, (x - 1.1, hi[1]), (x - .3, hi[1]), RED, ms=22); T(ax, x - .75, hi[1] + .5, '$I$', RED, fontsize=20); T(ax, x - .7, 2.4, '$N$', fontsize=20); mu(ax, x + w, H - .5); mu(ax, x + w, -g - .62)
    ar(ax, (0, .55), (w, .55), lw=1.5, style='<|-|>', ms=12); T(ax, w / 2, .9, '$w$'); ar(ax, (x, .55), (x + W, .55), lw=1.5, style='<|-|>', ms=12); T(ax, x + w, .9, '$2w$')
    for q in (0, x): ar(ax, (q - .4, -g), (q - .4, 0), lw=1.5, style='<|-|>', ms=12); [wire(ax, (q - .6, y), (q, y), lw=1.2, ls=':') for y in (-g, 0)]; T(ax, q - .75, -g / 2, '$g$')
    for q in (X, x + W): a = np.array((q + .15, -.12)); ar(ax, a, a + np.array(D), lw=1.5, style='<|-|>', ms=12); T(ax, q + 1.45, .05, '$L$')
    T(ax, 8.2, -2.7, 'These parts can move freely'); curve(ax, (6.0, -2.5), (5.2, -1.85), -.2); curve(ax, (10.4, -2.5), (11.0, -1.85), .2); return f

@fig('EE361/final_2017_q2e')
def q2e():
    f, ax = cv(-3.4, 11.4, -.2, 8.7, .62); cx, cy, R = 5.1, 3.6, 1.55; o = 5.95; i = 4.25; w = 1.3
    a0 = np.arccos((i - cx) / R); a1 = np.arccos((o - cx) / R); up = [(cx + R * np.cos(t), cy + R * np.sin(t)) for t in np.linspace(a0, a1, 30)]; dn = [(x, 2 * cy - y) for x, y in up]
    flat(ax, [(0, 0), (o, 0), *dn[::-1], (i, w), (w, w), (w, 7.2 - w), (i, 7.2 - w), *up, (o, 7.2), (0, 7.2)], lw=2.2)
    th = np.radians(27); u = np.array([np.sin(th), np.cos(th)]); n = np.array([u[1], -u[0]]); b, h = .52, .9; pts = [np.array((cx, cy)) + s * u * h + b * (np.cos(t) * n * s + np.sin(t) * u * s) for s in (1, -1) for t in np.linspace(0, np.pi, 30)]
    ax.add_patch(Polygon(pts, closed=True, fc='#b4bac4', ec=INK, lw=2.2, zorder=4)); wire(ax, (cx, 1.3), (cx, 7.8), lw=1.5, ls=(0, (6, 3, 1, 3))); ax.lines[-1].set_zorder(6); a, c = np.array((cx, cy)) - 1.7 * u, np.array((cx, cy)) + 3.6 * u; ax.plot([a[0], c[0]], [a[1], c[1]], color=INK, lw=1.5, ls=(0, (6, 3, 1, 3)), zorder=6); ax.plot(cx, cy, 'o', color=INK, ms=6, zorder=7)
    T(ax, cx, 8.15, r'$\theta = 0$'); t = np.radians(np.linspace(90, 66, 30)); ax.plot(cx + 3.5 * np.cos(t), cy + 3.5 * np.sin(t), color=INK, lw=1.8, zorder=6); ar(ax, (cx + 3.5 * np.cos(t[-1]), cy + 3.5 * np.sin(t[-1])), (cx + 3.5 * np.cos(np.radians(63.2)), cy + 3.5 * np.sin(np.radians(63.2)))); T(ax, cx + .95, cy + 4.05, r'$\theta$', fontsize=20)
    lo, hi = flatcoil(ax, 0, w, 2.3, 4.9, 6, lead=.9); y0, y1 = lo[1], hi[1]; wire(ax, (-2.4, (y0 + y1) / 2 - .5), (-2.4, y0), lo); wire(ax, (-2.4, (y0 + y1) / 2 + .5), (-2.4, y1), (-1.9, y1)); wire(ax, (-1.9, y1), (-1.3, y1 + .5)); wire(ax, (-1.2, y1), hi); dot(ax, (-1.9, y1), (-1.2, y1), ms=6); T(ax, -1.75, y1 + .75, '$S$'); source(ax, -2.4, (y0 + y1) / 2, .5, 'i', RED); T(ax, -3.15, (y0 + y1) / 2, '$I$', RED, fontsize=20); T(ax, 1.75, 3.6, '$N$', fontsize=20); mu(ax, 2.8, .65)
    T(ax, 7.3, 2.0, 'This part can rotate freely\naround its center', ha='left'); curve(ax, (7.2, 2.2), (5.35, 3.4), -.25); return f

@fig('EE361/mt2_2015_q3')
def mt2():
    f, ax = cv(-6.4, 17.2, -9, 8.6, .43); r1, r2 = 1.1, 2.15; r3 = np.hypot(r1, r2); H = 6.0; st = .5; G = 2.4; c, s = 2.4, 13.0      # radii such that A1 = A2
    def mag(x):
        ax.add_patch(Polygon([(x - r3, 0), (x - r2, 0), (x - r2, 4.7), (x - r1, 4.7), (x - r1, 0), (x + r1, 0), (x + r1, 4.7), (x + r2, 4.7), (x + r2, 0), (x + r3, 0), (x + r3, H), (x - r3, H)], closed=True, fc=STEEL, ec=INK, lw=2, zorder=2))
        for a, b in ((-r3, -r2), (-r1, r1), (r2, r3)): ax.add_patch(Rectangle((x + a, -st), b - a, st, fc=INK, ec=INK, lw=1, zorder=3))
    mag(c); mag(s); T(ax, c, 7.4, 'The electromagnet\nand its work piece'); T(ax, s, 7.4, 'Side and bottom views\nof the electromagnet'); T(ax, c, 5.35, r'$\mu = \infty$')
    lo, hi = flatcoil(ax, c - r1, 2 * r1, 1.9, 4.2, 5, lead=1.0); y0, y1 = lo[1], hi[1]; ym = (y0 + y1) / 2
    for y in (y0, y1): ax.plot([-1.6, c - r1 - .9], [y, y], color=ORANGE, lw=3, zorder=3.5)
    wire(ax, (-1.6, y0), (-1.6, y1), color=ORANGE, lw=3); source(ax, -1.6, ym, .55, 'i', RED); T(ax, -2.4, ym, '$I$ = 11.3 A\ndc', RED, ha='right'); ar(ax, (c - .3, .3), (c - .3, 1.45), BLUE, 2.4, 7); T(ax, c + .3, .85, '$B$', BLUE)
    ax.add_patch(Rectangle((c - 3.0, -G - 2.5), 6.0, 2.5, fc=STEEL, ec=INK, lw=2, zorder=2)); T(ax, c, -G - 1.25, 'Iron work piece\n$\\mu = \\infty$\n$M$ = 50 kg')
    ar(ax, (c, -G - 2.5), (c, -G - 3.7), GREEN, 2.6, 6, 20); T(ax, c, -G - 4.7, '$F = M g$\n$g$ = 10 m/s$^2$', GREEN); T(ax, -2.9, -G - 1.25, 'Initial position\nof the\nwork piece')
    for y in (0, -G): wire(ax, (-1.3, y), (c - r3 if y == 0 else c - 3, y), lw=1.2, color=GREY)
    ar(ax, (-1.1, -G), (-1.1, 0), lw=1.6, style='<|-|>', ms=14); T(ax, -1.35, -G / 2, '$g_i$ = 6 mm', ha='right')
    for y in (0, -st): wire(ax, (c + r3, y), (c + r3 + .9, y), lw=1.2, color=GREY)
    q = c + r3 + .6; ar(ax, (q, .75), (q, 0), lw=1.4, ms=12); ar(ax, (q, -st - .75), (q, -st), lw=1.4, ms=12); T(ax, q + .3, -st / 2, '$l_r$ = 1.2 mm', ha='left')
    q = c + 3.0; wire(ax, (q, -G), (q + .75, -G), lw=1.2, color=GREY); ar(ax, (q + .5, -G), (q + .5, -G + .95), RED, 2.2); T(ax, q + .3, -G - .5, 'Displacement, $x$', RED, ha='left')
    T(ax, 8.3, 3.3, 'Rubber\nstopper\n$\\mu = \\mu_0$'); curve(ax, (8.6, 2.0), (s - (r2 + r3) / 2 - .05, -.2), .15)
    y = -5.6; ax.add_patch(Circle((s, y), r3, fc=STEEL, ec=INK, lw=2, zorder=2)); ax.add_patch(Circle((s, y), r2, fc='white', ec=INK, lw=2, zorder=2.1)); ax.add_patch(Circle((s, y), r1, fc=STEEL, ec=INK, lw=2, zorder=2.2)); T(ax, s, y, '$A_1$'); T(ax, s - (r2 + r3) / 2 - .55, y - 1.35, '$A_2$', ha='right'); curve(ax, (s - r3 - .15, y - 1.2), (s - (r2 + r3) / 2 + .1, y - .75), .1, ms=10)
    for r in (-r3, -r2, -r1, r1, r2, r3): wire(ax, (s + r, -st), (s + r, y), lw=1.1, ls=(0, (4, 3)), color=GREY)
    T(ax, s, -8.35, r'$A_1 = A_2 = 64\,\pi\,10^{-4}\ \mathrm{m}^2 = 0.0201\ \mathrm{m}^2$', fontsize=16); return f

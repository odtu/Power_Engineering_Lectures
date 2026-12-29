from A03_h import *
from A03_h import _front
D0 = (1.1, .75)
@fig('EE361/emec_ex1', 'EE462/emec_ex1', 'EE362/emec_ex1')
def ex1():
    f, ax = cv(-6.2, 8.4, -5.2, 5.9, .66); R = 3.7; al = np.radians(40); u = np.array([np.cos(al), np.sin(al)]); n = np.array([-u[1], u[0]])
    for x in np.arange(-4, 4.1, .8): wire(ax, (x, -4.9), (x, 4.8), color='#8fa9d3', lw=1.6); ar(ax, (x, 4.2), (x, 4.8), '#8fa9d3', 1.6, 2)
    h = .36; ph = np.arcsin(h / R); pts = []                                      # rotor with two slots
    for s in (0, np.pi):
        for t in np.linspace(al + s + ph, al + s + np.pi - ph, 90): pts.append((R * np.cos(t), R * np.sin(t)))
        v = -u if s == 0 else u; m = -n if s == 0 else n; c = v * (R - .62); pts += [tuple(v * R * np.cos(ph) - m * h), tuple(c - m * h), tuple(c + m * h), tuple(v * R * np.cos(ph) + m * h)]
    ax.add_patch(Polygon(pts, closed=True, fc='#d9dde3b0', ec=INK, lw=2.2, zorder=2.5)); O = (0, 0)
    for s in (1, -1):
        c = s * u * (R - .27); ax.add_patch(Circle(c, .29, fc='white', ec=ORANGE, lw=2.6, zorder=5))
        if s > 0: q = .19; [ax.plot([c[0] - q, c[0] + q], [c[1] - k * q, c[1] + k * q], color=ORANGE, lw=2.4, zorder=6) for k in (1, -1)]
        else: ax.plot(*c, 'o', color=ORANGE, ms=7, zorder=6)
    ar(ax, O, (6.3, 0)); T(ax, 6.7, 0, r'$\hat x$', fontsize=20); ax.plot([0, u[0] * 3.05], [0, u[1] * 3.05], color=INK, lw=1.8, ls=(0, (5, 4)), zorder=4); a = u * 3.8; b = u * 6.2; ax.plot([a[0], b[0]], [a[1], b[1]], color=INK, lw=1.8, ls=(0, (5, 4)), zorder=4); ar(ax, b - .3 * u, b); T(ax, *(b + .35 * u), r'$\hat r$', fontsize=20)
    c = u * 5.2; ar(ax, c, c + 1.2 * n); T(ax, *(c + 1.6 * n), r'$\hat\theta$', fontsize=20); angle(ax, O, 1.3, 0, 40, r'$\alpha$', rl=1.7); a, b = n * .25, u * 3.35 + n * .5; brace(ax, a, b, .5); T(ax, *((a + b) / 2 + .85 * n), '$R$')
    ax.text(0, 5.35, r'Uniform magnetic field, $B_0\,\hat y$', ha='center', va='center', color=BLUE); T(ax, 5.0, 1.55, 'Wire 1, current $I$\ninto the page', ha='left'); curve(ax, (4.9, 1.75), (3.0, 2.15), .1); T(ax, -6.0, -4.3, 'Wire 2, current $I$\nout of the page', ha='left', bbox=dict(fc='white', ec='none', pad=1)); curve(ax, (-4.6, -3.65), (-2.98, -2.35), .1); return f

@fig('EE361/emec_double_relay', 'EE362/emec_double_relay')
def drelay():
    f, ax = cv(-2.2, 10.4, -.3, 7.6, .7); D = (1.7, 1.15); w = 1.35
    solid(ax, [(0, 0), (6.1, 0), (6.1, w), (w, w), (w, 6 - w), (6.1, 6 - w), (6.1, 6), (0, 6)], (), D)
    t = coil3d(ax, 0, w, 1.6, 4.45, 8, D, lead=1.5); term(ax, *t, color=ORANGE); solid(ax, [(6.9, 0), (7.9, 0), (7.9, 6), (6.9, 6)], (), D, z=3); return f

@fig('EE361/lossless_magnetic_system', 'EE362/lossless_magnetic_system')
def lossless():
    f, ax = cv(-.9, 12.4, -1.7, 3.4, .66)
    for y in (0, 1.8): wire(ax, (.5, y), (3.4, y)); wire(ax, (8, y), (10.8, y))
    box(ax, 3.4, -.45, 4.6, 2.7, 'Lossless magnetic\nenergy storage\nsystem', fill=SOFT, lw=2.2); term(ax, (.5, 0), (.5, 1.8), (10.8, 0), (10.8, 1.8))
    for x in (0, 11.3): T(ax, x, 1.8, '+', BLUE if x < 1 else INK); T(ax, x, 0, M, BLUE if x < 1 else INK)
    T(ax, .5, .9, r'$\lambda,\ e$', BLUE, fontsize=20); T(ax, 10.8, .9, '$x$', fontsize=20); ar(ax, (1.4, 2.2), (2.6, 2.2), RED, 2.4); T(ax, 2, 2.65, '$i$', RED, fontsize=20); ar(ax, (8.8, 2.2), (10, 2.2), GREEN, 2.4); T(ax, 9.4, 2.7, r'$f_{fld}$', GREEN, fontsize=20); T(ax, .9, -1.1, 'Electrical\nterminal'); T(ax, 10.6, -1.1, 'Mechanical\nterminal'); return f

@fig('EE361/emec_relay')
def relay():
    f, ax = cv(-6.6, 12.2, -1.2, 8.7, .56); D = (.9, .62); w = 1.2
    solid(ax, [(0, 0), (4.6, 0), (4.6, w), (w, w), (w, 6 - w), (4.6, 6 - w), (4.6, 6), (0, 6)], (), D)
    lo, hi = coil3d(ax, 0, w, 1.75, 4.2, 5, D, lead=1.3); arm = [(4.7, -.05), (5.75, -.25), (7.25, 5.95), (6.2, 6.2)]; solid(ax, arm, (), D, z=3)
    p, q = (5.38, .6), (6.6, 5.4); fl = dict(color=BLUE, ls=(0, (5, 3.5)), lw=2)
    ax.plot([4.6, .95, .6, .6, .95, 4.6], [.6, .6, .95, 5.05, 5.4, 5.4], zorder=2.15, **fl); ax.plot([4.6, 6.2], [5.4, 5.4], zorder=2.96, **fl); ax.plot([4.6, 5.0], [.6, .6], zorder=2.96, **fl); ax.plot([6.12, q[0], p[0], 4.95], [5.4, 5.4, .6, .6], zorder=3.15, **fl)
    tip(ax, (3.4, 5.4), (4.2, 5.4), BLUE, ms=22); T(ax, 2.4, 5.4, r'Flux $\varphi$', BLUE, bbox=dict(fc=STEEL, ec='none', pad=2)); ax.plot(*p, 'o', mfc='white', mec=INK, ms=11, mew=2, zorder=8); dot(ax, q)
    ar(ax, q, (9.2, 5.4), GREEN, 3, 8, 22); T(ax, 9.7, 5.4, '$f_{fld}$', GREEN, ha='left', fontsize=20); T(ax, 8.6, 6.3, 'Mechanical source', ha='left'); note(ax, 'Massless\nmagnetic\narmature', (6.9, 3.2), (9.2, 3.2), ha='left', zorder=9); T(ax, 2.6, -.55, 'Magnetic core')
    wire(ax, (-4.9, 2.6), (-4.9, hi[1]), (-4.5, hi[1])); res(ax, (-4.5, hi[1]), (-2.4, hi[1])); wire(ax, (-2.4, hi[1]), hi); wire(ax, (-4.9, 2.6), (-4.9, lo[1]), lo); source(ax, -4.9, 2.98, .55); T(ax, -3.45, hi[1] + .6, '$R$'); term(ax, lo, hi); T(ax, -5.75, 2.98, '$v$', BLUE); T(ax, -4.9, 3.2, '+', BLUE); T(ax, -4.9, 2.72, M, BLUE); T(ax, -5.2, .75, 'Electrical\nsource')
    ar(ax, (-1.9, hi[1] + .45), (-.8, hi[1] + .45), RED, 2.4); T(ax, -1.35, hi[1] + .9, '$i$', RED); T(ax, -1.75, hi[1] - .42, '+', BLUE); T(ax, -1.75, lo[1] + .42, M, BLUE); T(ax, -1.75, 2.98, r'$\lambda,\ e$', BLUE); T(ax, -1.5, .4, 'Lossless\ncoil'); curve(ax, (-.75, .6), (.1, 1.95), .2)
    ax.add_patch(Rectangle((4.3, 7.2), .3, 1.2, fc=LIGHT, ec='none')); wire(ax, (4.6, 7.2), (4.6, 8.4), lw=1.6); wire(ax, (6.2, 7.5), (6.2, 8.1), lw=1.6); wire(ax, (6.2, 6.35), (6.2, 7.4), lw=1, ls=':', color=GREY); wire(ax, (4.6, 6.7), (4.6, 7.2), lw=1, ls=':', color=GREY); ar(ax, (4.6, 7.8), (6.2, 7.8), lw=1.8); T(ax, 5.4, 8.2, '$x$'); return f

@fig('EE361/emec_ex2')
def ex2():
    f, ax = cv(-3.4, 19.8, -1.4, 8.6, .48); D = (1.25, .9); w = 1.5; xl, xr = 5.7, 7.5; a, p0, p1, b = 2.5, 2.95, 4.65, 5.1; x = .5
    solid(ax, [(0, 0), (xr, 0), (xr, a), (xl, a), (xl, 1.3), (w, 1.3), (w, 6.3), (xl, 6.3), (xl, b), (xr, b), (xr, 7.6), (0, 7.6)], (), D)
    lo, hi = coil3d(ax, 0, w, 1.7, 5.6, 10, D, lead=1.5); solid(ax, [(xl + x, p0), (11.2, p0), (11.2, p1), (xl + x, p1)], (), D, z=3); _front(ax, xl, xr, b, 6.3, 'lrb')
    term(ax, lo, hi); T(ax, -2, hi[1], '+', BLUE); T(ax, -2, lo[1], M, BLUE); T(ax, -1.9, 3.6, r'$\lambda$', BLUE, fontsize=20); ar(ax, (-1.4, hi[1] + .45), (-.3, hi[1] + .45), RED, 2.4); T(ax, -.85, hi[1] + .9, '$i$', RED); T(ax, -1.9, .45, 'Lossless\n$N$-turn coil'); curve(ax, (-.75, .8), (-.05, 1.95), .25)
    T(ax, 3.6, .65, r'Magnetic core, $\mu\rightarrow\infty$'); T(ax, 9.2, 1.9, 'Magnetic plunger\n$\\mu\\rightarrow\\infty$', ha='left', va='center')
    ar(ax, (xl, 5.65), (xr, 5.65), lw=1.5, style='<|-|>', ms=13); T(ax, (xl + xr) / 2, 5.95, '$d$'); q = np.array((xr + .02, 5.45)); ar(ax, q, q + .97 * np.array(D), lw=1.5, style='<|-|>', ms=13); T(ax, xr + .45, 6.35, '$l$')
    gapdim(ax, 5.1, p1, b, '$g$'); gapdim(ax, 5.1, a, p0, '$g$'); ax.plot([xl, xl], [a, b], color=GREY, lw=1.4, ls=(0, (4, 3)), zorder=6); ar(ax, (xl, 3.8), (xl + x, 3.8), lw=1.5, ms=11); T(ax, 5.42, 3.8, '$x$'); ar(ax, (7.0, p0), (7.0, p1), lw=1.5, style='<|-|>', ms=13); T(ax, 7.35, 3.8, '$h$')
    X = 15.0; k = X - xl
    for y0, h in ((a - 1.6, 1.6), (b, 1.6)): ax.add_patch(Rectangle((X, y0), xr - xl, h, fc=STEEL, ec='none', zorder=2)); [wire(ax, (X + t, y0), (X + t, y0 + h), lw=1.6) for t in (0, xr - xl)]; wire(ax, (X, b if y0 > 3 else a), (X + xr - xl, b if y0 > 3 else a), lw=1.6)
    ax.add_patch(Rectangle((X + x, p0), 3.7, p1 - p0, fc=STEEL, ec=INK, lw=1.6, zorder=2))
    for t in np.linspace(X + x + .08, X + xr - xl - .08, 7): wire(ax, (t, p1), (t, b), color=BLUE, lw=1.8); wire(ax, (t, a), (t, p0), color=BLUE, lw=1.8)
    gapdim(ax, X - .55, p1, b, '$g$'); gapdim(ax, X - .55, a, p0, '$g$'); ax.plot([X, X], [a, b], color=GREY, lw=1.4, ls=(0, (4, 3)), zorder=6); ar(ax, (X, 3.8), (X + x, 3.8), lw=1.5, ms=11); T(ax, X - .3, 3.8, '$x$'); r = X + xr - xl; ax.plot([r, r], [p0, p1], color=GREY, lw=1.4, ls=(0, (4, 3)), zorder=6); ar(ax, (X + x, 3.8), (r, 3.8), lw=1.5, style='<|-|>', ms=12); T(ax, (X + x + r) / 2, 4.15, '$d-x$', fontsize=16)
    T(ax, 17.6, 1.4, 'Magnetic\nflux', BLUE, ha='left'); curve(ax, (17.9, 2.0), (r - .1, 2.75), -.2, BLUE); return f

@fig('EE361/junkyard_magnet_example')
def junk():
    f, ax = cv(-3.4, 12.4, -3.0, 9.0, .58); D = (1.3, .9); W = 2.6; n = 2.0; X = 2 * W + n
    solid(ax, [(0, -1.55), (X, -1.55), (X, -.5), (0, -.5)], (), D, z=1); solid(ax, [(0, 0), (W, 0), (W, 1.8), (W + n, 1.8), (W + n, 0), (X, 0), (X, 3.4), (0, 3.4)], (), D, z=2)
    l, r = coilH(ax, W + .15, W + n - .1, 1.8, 1.6, 4, D, up=.7); fl = dict(color=BLUE, ls=(0, (5, 3.5)), lw=2); c0, c1 = W / 2, X - W / 2
    ax.plot([c0, c0, c1, c1], [0, 2.6, 2.6, 0], zorder=2.15, **fl); ax.plot([c0, c0], [-.5, 0], zorder=1.95, **fl); ax.plot([c1, c1], [-.5, 0], zorder=1.95, **fl); ax.plot([c0, c0, c1, c1], [-.5, -1.02, -1.02, -.5], zorder=1.15, **fl); tip(ax, (c1, 1.6), (c1, .9), BLUE, ms=22)
    y = 7.2; s = (l[0] + r[0]) / 2; h = l[1]; wire(ax, l, (s - 1.4, h), (s - 1.4, y), (s - .55, y)); wire(ax, r, (s + 1.4, h), (s + 1.4, y), (s + .55, y)); source(ax, s, y, .55); ar(ax, (s - .3, y), (s + .34, y), RED, 2, 7); ar(ax, (s - .8, y + .95), (s + .8, y + .95), RED, 2.4); T(ax, s, y + 1.35, '$I$', RED, fontsize=20)
    note(ax, '$N$ turns', (W + n - .1, 3.75), (7.6, 5.4), ha='left', zorder=9)
    gapdim(ax, -.5, -.5, 0, '$g$', -.4, .55); 
    for q in (0, W): wire(ax, (q, -1.75), (q, -2.6), lw=1.2)
    ar(ax, (0, -2.35), (W, -2.35), lw=1.5, style='<|-|>', ms=13); T(ax, W / 2, -2.75, '$W$'); a = np.array((X + .1, -1.7)); ar(ax, a, a + np.array(D), lw=1.5, style='<|-|>', ms=13); T(ax, X + 1.05, -1.6, 'Depth $D$', ha='left'); return f

"""circuit symbols on a matplotlib canvas for the C11 figures: every element runs between two points, with its leads"""
from kit import *
SHADE = '#f1f1f3'
def poly(ax, pts, fc='white', c=INK, lw=2.2, z=3): ax.add_patch(Polygon(pts, closed=True, fc=fc, ec=c, lw=lw, joinstyle='round', zorder=z))
def ln(ax, *pts, c=INK, lw=2.2, ls='-', z=2): p = np.array(pts, float); ax.plot(p[:, 0], p[:, 1], color=c, lw=lw, ls=ls, solid_joinstyle='round', solid_capstyle='round', zorder=z)
def dots(ax, *pts, c=INK, r=.075): [ax.add_patch(Circle(p, r, fc=c, ec=c, zorder=5)) for p in pts]
def term(ax, *pts, r=.09): [ax.add_patch(Circle(p, r, fc='white', ec=INK, lw=1.8, zorder=5)) for p in pts]
def tx(ax, x, y, s, c=INK, ha='center', va='center', fs=FS, **kw): return ax.text(x, y, s, color=c, ha=ha, va=va, fontsize=fs, zorder=6, **kw)
def arr(ax, a, b, c=RED, lw=2.4, ms=17, z=5): ax.annotate('', b, a, arrowprops=dict(arrowstyle='-|>', color=c, lw=lw, mutation_scale=ms, shrinkA=0, shrinkB=0), zorder=z)
def el(ax, t, a, b, c=INK, lw=2.2, k=1., closed=False, fill='white'):
    """R L C D(iode a to b) V I B(attery, + at a) Z(box) S(witch)"""
    a, b = np.array(a, float), np.array(b, float); L = np.hypot(*(b - a)); u = (b - a) / L; n = np.array([-u[1], u[0]]); s = dict(R=.95, L=1.05, C=.2, D=.42, V=.95, I=.9, B=.2, Z=1.2, S=.75)[t] * k; o = (a + b) / 2; P = lambda x, y=0: tuple(o + x * u + y * n); h = s / 2
    ln(ax, a, P(-h), c=c, lw=lw); ln(ax, P(h), b, c=c, lw=lw)
    if t == 'R': ln(ax, P(-h), *[P(-h + s * (i + .5) / 6, (-1) ** i * .19 * k) for i in range(6)], P(h), c=c, lw=lw)
    if t == 'L': x = np.linspace(0, 1, 80); sg = 1 if u[0] > .1 or u[1] < -.1 else -1; ln(ax, *[P(-h + s * q, sg * .24 * k * abs(np.sin(4 * np.pi * q))) for q in x], c=c, lw=lw + .3)
    if t == 'C': [ln(ax, P(q, -.34 * k), P(q, .34 * k), c=c, lw=lw + .8) for q in (-h, h)]
    if t == 'B': ln(ax, P(-h, -.42 * k), P(-h, .42 * k), c=c, lw=lw); ln(ax, P(h, -.2 * k), P(h, .2 * k), c=c, lw=lw + 1.8)
    if t == 'D': poly(ax, [P(-h, .24 * k), P(-h, -.24 * k), P(h)], fill, c, lw); ln(ax, P(h, .26 * k), P(h, -.26 * k), c=c, lw=lw + .4)
    if t in 'VI': ax.add_patch(Circle(o, h, fc='white', ec=c, lw=lw, zorder=3))
    if t == 'I': arr(ax, P(-.28 * k), P(.32 * k), c=RED)
    if t == 'Z': poly(ax, [P(-h, .3 * k), P(h, .3 * k), P(h, -.3 * k), P(-h, -.3 * k)], 'white', c, lw)
    if t == 'S': ln(ax, *((P(-h), P(h)) if closed else (P(-h, .34 * k), P(h))), c=c, lw=lw + (.8 if closed else 0)); term(ax, P(-h), P(h), r=.06)
def igbt(ax, x, yb, yt, side=1, c=INK, lw=2, k=1., diode=True, gate=True):
    """vertical IGBT with its diode on `side`; the emitter is below"""
    m = (yb + yt) / 2; q = -side; ln(ax, (x, yt), (x, m + .42 * k), (x + q * .3 * k, m + .14 * k), c=c, lw=lw); ln(ax, (x + q * .3 * k, m - .14 * k), (x, m - .42 * k), (x, yb), c=c, lw=lw)
    a, b = np.array([x + q * .3 * k, m - .14 * k]), np.array([x, m - .42 * k]); u = (b - a) / np.hypot(*(b - a)); n = np.array([-u[1], u[0]]); poly(ax, [b - .04 * u, b - .24 * k * u + .11 * k * n, b - .24 * k * u - .11 * k * n], c, c, .5)
    ln(ax, (x + q * .3 * k, m - .36 * k), (x + q * .3 * k, m + .36 * k), c=c, lw=lw + .6); ln(ax, (x + q * .42 * k, m - .3 * k), (x + q * .42 * k, m + .3 * k), c=c, lw=lw)
    if gate: ln(ax, (x + q * .42 * k, m), (x + q * .75 * k, m), c=c, lw=lw)
    if diode: d = x + side * .5 * k; ln(ax, (x, m + .56 * k), (d, m + .56 * k), c=c, lw=lw); ln(ax, (x, m - .56 * k), (d, m - .56 * k), c=c, lw=lw); el(ax, 'D', (d, m - .56 * k), (d, m + .56 * k), c=c, lw=lw, k=.8 * k)
def band(ax, *pts, c=RED, a=.2, lw=11): p = np.array(pts, float); ax.plot(p[:, 0], p[:, 1], color=c, lw=lw, alpha=a, solid_joinstyle='round', solid_capstyle='round', zorder=1)
def panel(ax, x, y, w, h, fc=SHADE, ec='none', ls='-', lw=1.4, z=0): ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0,rounding_size=.18', fc=fc, ec=ec, ls=ls, lw=lw, zorder=z))
def graph(ax, x, y, w, h, X, Y, c=BLUE, lw=2.4, x0=None, x1=None, y0=None, y1=None):
    """draw a curve into the rectangle (x, y, w, h) of the canvas; returns the two scales"""
    x0, x1 = X[0] if x0 is None else x0, X[-1] if x1 is None else x1; fx, fy = (lambda q: x + (np.asarray(q) - x0) / (x1 - x0) * w), (lambda q: y + (np.asarray(q) - y0) / (y1 - y0) * h); ax.plot(fx(X), fy(Y), color=c, lw=lw, zorder=3, solid_joinstyle='round'); return fx, fy
def tri(t, mf): q = (np.asarray(t) / (2 * np.pi) * mf) % 1; return np.where(q < .25, -4 * q, np.where(q < .75, 4 * q - 2, 4 - 4 * q))

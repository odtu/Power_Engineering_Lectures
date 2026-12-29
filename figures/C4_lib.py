"""Circuit symbols on a matplotlib canvas for the C4 figures. Parts go from a to b; on=False draws them grey."""
from kit import *
OFF = '#b8b8b8'
def _f(a, b):
    a, b = np.array(a, float), np.array(b, float); L = np.hypot(*(b - a)); u = (b - a) / L; n = np.array([-u[1], u[0]]); m = (a + b) / 2
    return lambda s, t=0: tuple(m + s * u + t * n)
def L(ax, *p, c=INK, w=2.8, z=3, ls='-'): q = np.array(p, float); ax.plot(q[:, 0], q[:, 1], color=c, lw=w, zorder=z, ls=ls, solid_joinstyle='round', solid_capstyle='round')
def P(ax, pts, fc, ec=INK, w=2.2, z=4): ax.add_patch(Polygon(pts, closed=True, fc=fc, ec=ec, lw=w, zorder=z, joinstyle='round'))
def res(ax, a, b, c=INK, w=2.8, h=.55, k=.17): f = _f(a, b); L(ax, a, f(-h), *[f(-h + (i + .5) * h / 3, k if i % 2 else -k) for i in range(6)], f(h), b, c=c, w=w)
def ind(ax, a, b, c=ORANGE, w=3.4, r=.2, side=1, n=4, z=3.6):
    f = _f(a, b); q = [f(-n * r + (2 * k + 1) * r - r * np.cos(t), side * 1.2 * r * np.sin(t)) for k in range(n) for t in np.linspace(0, np.pi, 16)]; L(ax, a, *q, b, c=c, w=w, z=z)
def cap(ax, a, b, c=INK, w=2.8, h=.3): f = _f(a, b); L(ax, a, f(-.09), c=c, w=w); L(ax, f(.09), b, c=c, w=w); L(ax, f(-.09, -h), f(-.09, h), c=c, w=w + .8); L(ax, f(.09, -h), f(.09, h), c=c, w=w + .8)
def diode(ax, a, b, on=True, c=RED, s=.23): f = _f(a, b); k = c if on else OFF; e = c if on else '#8a8a8a'; L(ax, a, f(-s), c=k); L(ax, f(s), b, c=k); P(ax, [f(-s, -s), f(-s, s), f(s)], c if on else 'white', e); L(ax, f(s, -s), f(s, s), c=e, w=3.2, z=5)
def switch(ax, a, b, on=True, c=RED, side=1):
    f = _f(a, b); k = c if on else OFF; L(ax, a, f(-.38), c=k); L(ax, f(.38), b, c=k); L(ax, f(-.38), f(.38) if on else f(.28, .42 * side), c=c if on else INK, w=3.4)
    for q in (-.38, .38): ax.add_patch(Circle(f(q), .085, fc=c if on else INK, ec='none', zorder=6))
def dc(ax, minus, plus, c=INK, r=.42):
    f = _f(minus, plus); L(ax, minus, plus, c=c); ax.add_patch(Circle(f(0), r, fc='white', ec=c, lw=2.6, zorder=4))
    for s, t in ((.45, '+'), (-.45, '\u2212')): ax.text(*f(s * r), t, color=c, ha='center', va='center', zorder=5, fontsize=20)
def nodes(ax, *p):
    for q in p: ax.add_patch(Circle(q, .085, fc=INK, ec='none', zorder=7))
def terms(ax, *p):
    for q in p: ax.add_patch(Circle(q, .11, fc='white', ec=INK, lw=2.2, zorder=7))
def T(ax, x, y, s, c=INK, size=20, ha='center', va='center', **kw): ax.text(x, y, s, color=c, fontsize=size, ha=ha, va=va, **kw)
def ar(ax, a, b, c=INK, w=2.2, m=18, style='-|>', z=5): ax.annotate('', b, a, arrowprops=dict(arrowstyle=style, color=c, lw=w, mutation_scale=m, shrinkA=0, shrinkB=0), zorder=z)

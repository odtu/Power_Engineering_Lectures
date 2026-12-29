"""Helpers of package A03: circuit parts on a canvas, windings with leads to the right, windings on a horizontal yoke."""
from kit import *
from kit import _tube
from matplotlib.patches import Wedge
M = '\u2212'
def cv(x0, x1, y0, y1, s=.75):
    """canvas with a fixed scale: s inches per unit"""
    f, ax = canvas((x1 - x0) * s, (y1 - y0) * s, (x0, x1), (y0, y1)); ax.set_position([0, 0, 1, 1]); return f, ax
def T(ax, x, y, s, color=INK, **kw): return ax.text(x, y, s, color=color, ha=kw.pop('ha', 'center'), va=kw.pop('va', 'center'), zorder=kw.pop('zorder', 9), **kw)
def _part(a, b, L):
    a, b = np.array(a, float), np.array(b, float); D = np.hypot(*(b - a)); u = (b - a) / D; n = np.array([-u[1], u[0]]); L = min(L, D); return a, b, u, n, a + u * (D - L) / 2, L
def ind(ax, a, b, L=1.3, n=4, side=1, color=INK, lw=2.2, z=3):
    """inductor between two points; its loops bulge to the left of the direction a -> b (side=-1: to the right)"""
    a, b, u, m, p, L = _part(a, b, L); r = L / n / 2; pts = [a]
    for k in range(n):
        for t in np.linspace(np.pi, 0, 24): pts.append(p + u * (r * (2 * k + 1) + r * np.cos(t)) + side * m * 1.15 * r * np.sin(t))
    q = np.array(pts + [b]); ax.plot(q[:, 0], q[:, 1], color=color, lw=lw, solid_joinstyle='round', zorder=z)
def res(ax, a, b, L=1.1, n=3, h=.2, color=INK, lw=2.2, z=3):
    a, b, u, m, p, L = _part(a, b, L); d = L / (4 * n); pts = [a, p]
    for k in range(n): pts += [p + u * d * (4 * k + 1) + m * h, p + u * d * (4 * k + 3) - m * h]
    q = np.array(pts + [p + u * L, b]); ax.plot(q[:, 0], q[:, 1], color=color, lw=lw, solid_joinstyle='miter', zorder=z)
def term(ax, *pts, color=INK, z=8):
    for x, y in pts: ax.plot(x, y, 'o', mfc='white', mec=color, ms=8.5, mew=2, zorder=z)
def dot(ax, *pts, color=INK, ms=8):
    for x, y in pts: ax.plot(x, y, 'o', color=color, ms=ms, zorder=8)
def ar(ax, a, b, color=INK, lw=2, z=6, ms=17, style='-|>'): ax.annotate('', b, a, arrowprops=dict(arrowstyle=style, color=color, lw=lw, mutation_scale=ms, shrinkA=0, shrinkB=0), zorder=z)
def tip(ax, a, b, color=INK, z=6, ms=20):
    """only an arrow head, in the middle between a and b"""
    a, b = np.array(a, float), np.array(b, float); u = (b - a) / np.hypot(*(b - a)); c = (a + b) / 2 + .16 * u; ar(ax, c - .05 * u, c, color, 1, z, ms)
def meter(ax, x, y, s, r=.42, color=INK): ax.add_patch(Circle((x, y), r, fc='white', ec=color, lw=2.2, zorder=5)); T(ax, x, y, s, color=color)
def source(ax, x, y, r=.5, kind='', color=INK, z=5):
    ax.add_patch(Circle((x, y), r, fc='white', ec=color, lw=2.2, zorder=z))
    if kind == 'ac': t = np.linspace(-1, 1, 60); ax.plot(x + .55 * r * t, y + .32 * r * np.sin(np.pi * t), color=color, lw=2, zorder=z + .1)
    if kind == 'i': ar(ax, (x, y - .62 * r), (x, y + .66 * r), color, 2, z + .1)
def ground(ax, x, y, w=.3, color=INK):
    for k in range(3): ax.plot([x - w * (1 - .33 * k), x + w * (1 - .33 * k)], [y - .13 * k] * 2, color=color, lw=2.2, zorder=3)
def curve(ax, a, b, rad=.3, color=INK, lw=1.4, z=6, style='-|>', ms=14): ax.annotate('', b, a, arrowprops=dict(arrowstyle=style, color=color, lw=lw, mutation_scale=ms, shrinkA=0, shrinkB=0, connectionstyle=f'arc3,rad={rad}'), zorder=z)
def brace(ax, a, b, h=.28, color=INK, lw=1.6):
    """curly brace from a to b, its point to the left of the direction a -> b"""
    a, b = np.array(a, float), np.array(b, float); D = np.hypot(*(b - a)); u = (b - a) / D; n = np.array([-u[1], u[0]]); t = np.linspace(0, 1, 200); r = min(.09, .25 / D * 1.2)
    s = np.minimum(t, 1 - t); y = .5 / (1 + np.exp(-60 * (s - r * .5) / (r * 10))) ; y = .5 * np.clip(s / r, 0, 1) ** .5 + .5 * np.clip((s - .5 + r) / r, 0, 1) ** 2
    q = a + np.outer(t * D, u) + np.outer(y * h, n); ax.plot(q[:, 0], q[:, 1], color=color, lw=lw, zorder=6)
def coilR(ax, x, w, y0, y1, turns=5, depth=(1.1, .75), color=ORANGE, lw=4, lead=1.2, z=2):
    """like coil3d, but both leads leave to the right, from the far edge of the limb. Returns their ends (lower, upper)."""
    p = (y1 - y0) / turns; dx, dy = depth; coil3d(ax, x, w, y0, y1, turns, depth, color, lw, lead=0, z=z); e = min(.09, .25 * w)
    a = (x + w + dx, y1 + dy - .1 * p); b = (x + w + dx, y1 - (turns - 1) * p + dy - .6 * p)
    _tube(ax, [(a[0] + lead, a[1]), (a[0] - .3, a[1])], color, lw, z - .05); _tube(ax, [b, (b[0] + lead, b[1])], color, lw, z + .06)
    return (b[0] + lead, b[1]), (a[0] + lead, a[1])
def coilH(ax, x0, x1, y, h, turns=5, depth=(1.1, .75), color=ORANGE, lw=4, up=1.1, z=2):
    """winding around a horizontal yoke (lower edge y, height h) between x0 and x1, both leads upwards. A current entering the RIGHT lead
    crosses the front downwards and drives flux to the RIGHT in the yoke. Returns the upper ends of the leads (left, right)."""
    dx, dy = depth; p = (x1 - x0) / turns; xs = [x1 - k * p for k in range(turns)]; e = .08
    for k, q in enumerate(xs):
        if k: _tube(ax, [(q + .35 * p + dx, y + h + dy), (q, y + h + .02)], color, lw, z + .06)                            # over the top face, from the back to the front edge
    X = xs[-1] - .65 * p + dx; _tube(ax, [(X, y + h + dy - .35), (X, y + h + dy + up - .0)], color, lw, z - .05)               # last lead, behind the yoke
    for k, q in enumerate(xs): _tube(ax, [(q, y + h + (up + dy if k == 0 else .02)), (q, y + h), (q - .3 * p, y + e), [(q - .3 * p, y - .03), (q - .33 * p, y - .05)]], color, lw, z + .2 + .01 * k)
    return (X, y + h + dy + up), (xs[0], y + h + dy + up)
def flatcoil(ax, x, w, y0, y1, turns=6, color=ORANGE, lw=5, lead=1.0, z=4, side=.12):
    """winding seen straight from the side on a flat limb: slanted wires over the front, their ends turn behind the limb. Leads to the left (lower, upper).
    A current entering the upper lead drives flux up."""
    p = (y1 - y0) / turns; ys = [y1 - k * p for k in range(turns)]
    for k, q in enumerate(ys): _tube(ax, [(x - (lead if k == 0 else side), q), (x, q), (x + w, q - .35 * p), [(x + w + side, q - .38 * p), (x + w + side * .8, q - .55 * p)]], color, lw, z + .01 * k)
    b = ys[-1] - p; _tube(ax, [(x - lead, b), (x - .02, b)], color, lw, z - .02); return (x - lead, b), (x - lead, y1)
def smooth(pts, r=.3):
    """polygon with rounded corners"""
    P = [np.array(q, float) for q in pts]; out = []
    for i, c in enumerate(P):
        a, b = P[i - 1], P[(i + 1) % len(P)]; u, v = (a - c) / np.hypot(*(a - c)), (b - c) / np.hypot(*(b - c)); s, e = c + u * r, c + v * r
        for t in np.linspace(0, 1, 7): out.append(tuple((1 - t) ** 2 * s + 2 * t * (1 - t) * c + t * t * e))
    return out
def flat(ax, pts, holes=(), fc=STEEL, lw=2, z=2):
    from matplotlib.path import Path
    from matplotlib.patches import PathPatch
    area = lambda q: np.sum(q[:, 0] * np.roll(q[:, 1], -1) - np.roll(q[:, 0], -1) * q[:, 1]); v, c = [], []
    for k, q in enumerate([pts, *holes]):
        q = np.array(q, float); q = q[::-1] if (area(q) < 0) == (k == 0) else q; v += [*q, q[0]]; c += [Path.MOVETO] + [Path.LINETO] * (len(q) - 1) + [Path.CLOSEPOLY]
    ax.add_patch(PathPatch(Path(v, c), fc=fc, ec=INK, lw=lw, joinstyle='round', zorder=z))
def cvs(boxes, across=True, gap=.4, s=.75):
    """several canvases (x0, x1, y0, y1) with one scale, side by side or below each other"""
    W = [(b[1] - b[0]) * s for b in boxes]; H = [(b[3] - b[2]) * s for b in boxes]; w, h = (sum(W) + gap * (len(W) - 1), max(H)) if across else (max(W), sum(H) + gap * (len(H) - 1))
    f = plt.figure(figsize=(w, h)); axs = []; p = 0
    for b, a, c in zip(boxes, W, H):
        r = (p, (h - c) / 2) if across else ((w - a) / 2, h - p - c); p += (a if across else c) + gap
        ax = f.add_axes([r[0] / w, r[1] / h, a / w, c / h]); ax.set_xlim(*b[:2]); ax.set_ylim(*b[2:]); ax.axis('off'); axs.append(ax)
    return f, axs
def mu(ax, x, y, **kw): T(ax, x, y, r'$\mu \rightarrow \infty$', **kw)
def gapdim(ax, x, y0, y1, s, dx=-.35, L=.45, tick=.35):
    """small gap with its arrows outside"""
    for y, d in ((y0, -1), (y1, 1)): ax.plot([x - tick / 2, x + tick / 2], [y, y], color=INK, lw=1.2, zorder=6); ar(ax, (x, y + d * L), (x, y), lw=1.3, ms=12)
    T(ax, x + dx, (y0 + y1) / 2, s)
def _front(ax, x0, x1, y0, y1, edges, z=3.3, fc=STEEL):
    """repeats a piece of a front face over a body that lies behind it; edges: letters l r t b"""
    ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, fc=fc, ec='none', zorder=z)); q = dict(l=((x0, y0), (x0, y1)), r=((x1, y0), (x1, y1)), b=((x0, y0), (x1, y0)), t=((x0, y1), (x1, y1)))
    for e in edges: (a, b) = q[e]; ax.plot([a[0], b[0]], [a[1], b[1]], color=INK, lw=1.6, zorder=z + .1)

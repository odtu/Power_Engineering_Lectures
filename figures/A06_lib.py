"""helpers of the A06 figures"""
from kit import *
from matplotlib.patches import FancyArrowPatch, Wedge, Ellipse
COPPER = '#f3dcc0'

# ---------- helpers ----------
def cond(ax, x, y, r, s, color=INK, z=6, fill='white'):
    """conductor in a cross-section: s = 1 current out (dot), -1 current in (cross), 0 empty"""
    ax.add_patch(Circle((x, y), r, fc=fill, ec=color, lw=2.2, zorder=z))
    if s > 0: ax.add_patch(Circle((x, y), .34 * r, fc=color, ec=color, zorder=z + .1))
    if s < 0: q = .62 * r; ax.plot([x - q, x + q], [y - q, y + q], color=color, lw=2.2, zorder=z + .1); ax.plot([x - q, x + q], [y + q, y - q], color=color, lw=2.2, zorder=z + .1)
def bow(ax, a, b, rad, color=BLUE, lw=2.2, **kw):
    """curved arrow from a to b"""
    ax.add_patch(FancyArrowPatch(a, b, connectionstyle=f'arc3,rad={rad}', arrowstyle='-|>', mutation_scale=18, color=color, lw=lw, shrinkA=0, shrinkB=0, zorder=5, clip_on=False, **kw))
def arcarrow(ax, c, r, t0, t1, color=INK, lw=1.8, ls='-', z=5):
    """arrow along a circle from angle t0 to t1 (degrees, anticlockwise positive)"""
    t = np.radians(np.linspace(t0, t1, 80)); x, y = c[0] + r * np.cos(t), c[1] + r * np.sin(t); ax.plot(x[:-5], y[:-5], color=color, lw=lw, ls=ls, zorder=z)
    ax.annotate('', (x[-1], y[-1]), (x[-8], y[-8]), arrowprops=dict(arrowstyle='-|>', color=color, lw=lw, mutation_scale=17, shrinkA=0, shrinkB=0), zorder=z)
def midarrow(ax, a, b, at=.5, color=INK, lw=2, z=6, size=13):
    """arrow head on the line from a to b (size in points)"""
    from matplotlib.lines import Line2D
    from matplotlib.markers import MarkerStyle
    from matplotlib.transforms import Affine2D
    a, b = np.array(a, float), np.array(b, float); p = a + at * (b - a); t = np.degrees(np.arctan2(*(b - a)[::-1])); m = MarkerStyle(matplotlib.path.Path([(-.6, -.38), (.6, 0), (-.6, .38), (-.6, -.38)], closed=True), transform=Affine2D().rotate_deg(t))
    ax.plot([p[0]], [p[1]], marker=m, ms=size, color=color, mec=color, mew=.5, ls='none', zorder=z)
def rot(p, deg, c=(0, 0)):
    p = np.atleast_2d(np.array(p, float)); t = np.radians(deg); return p @ np.array([[np.cos(t), np.sin(t)], [-np.sin(t), np.cos(t)]]) + np.array(c)

# ---------- machine cross-sections ----------
def alternator_section(ax, c=(0, 0), R=3, i=(1, -.5, -.5), th=0):
    """salient pole alternator, rotor turned by th degrees anticlockwise from the vertical; conductors a at the top, b and c 120 degrees further each"""
    cx, cy = c; ax.add_patch(Circle(c, R, fc=STEEL, ec=INK, lw=1.8)); ax.add_patch(Circle(c, .63 * R, fc='white', ec=INK, lw=1.8)); r = .575 * R; w = .31 * R; h = .40 * R
    t = np.linspace(np.pi / 2 + .72, np.pi / 2 - .72, 40); cap = [(r * np.cos(q), r * np.sin(q)) for q in t]; top = [(-w, h), (cap[0][0], h), *cap, (cap[-1][0], h), (w, h)]
    for s in (-1, 1):
        q = [(s * w, -.25 * R), (s * (w + .19 * R), -.25 * R), (s * (w + .19 * R), .25 * R), (s * w, .25 * R)]; ax.add_patch(Polygon(rot(q, th, c), fc=COPPER, ec=INK, lw=1.5, zorder=2))
        for u, v in ((0, 2), (1, 3)): k = rot([q[u], q[v]], th, c); ax.plot(k[:, 0], k[:, 1], color=GREY, lw=.9, zorder=2.1)
        k = rot((s * (w + .095 * R), 0), th, c)[0]; cond(ax, *k, .062 * R, -s, INK, 3)
    ax.add_patch(Polygon(rot(top + [(-x, -y) for x, y in top], th, c), fc=STEEL_SIDE, ec=INK, lw=1.8, joinstyle='round', zorder=2.5))
    for y, n in ((.36 * R, 'N'), (-.36 * R, 'S')): k = rot((0, y), th, c)[0]; ax.text(*k, n, ha='center', va='center', fontsize=26, zorder=3)
    for k in range(3):
        for s in (1, -1):
            q = np.pi / 2 + k * 2 * np.pi / 3 + (0 if s > 0 else np.pi); I = s * i[k]; cond(ax, cx + .815 * R * np.cos(q), cy + .815 * R * np.sin(q), (.105 if abs(i[k]) > .8 else .085) * R, 0 if abs(I) < .05 else np.sign(I), PHASE[k])

SLOT = {1: ('U1', -1, 0), 2: ('W2', -1, 2), 3: ('V1', 1, 1), 4: ('U2', 1, 0), 5: ('W1', 1, 2), 6: ('V2', -1, 1)}     # slot: name, current, phase
def currents3(ax, lw=2.6):
    t = np.linspace(0, 1.72 * np.pi, 500)
    for k, n in enumerate('UVW'):
        ax.plot(t, np.sin(t - k * 2 * np.pi / 3), color=PHASE[k], lw=lw)
    for x, y, n, k in ((np.pi / 2 + .28, 1.12, '$U$', 0), (np.pi * 7 / 6 + .1, 1.16, '$V$', 1), (1.72 * np.pi + .2, .92, '$W$', 2)): ax.text(x, y, n, color=PHASE[k], ha='center', va='center')
    ax.plot([np.pi / 2] * 2, [-1.25, 1.3], color=INK, ls=(0, (1.2, 1.2)), lw=2.4); ax.text(np.pi / 2, -1.5, '$t_1$', ha='center', va='center')

# ---------- circuit symbols between any two points of a canvas ----------
def _frame(a, b):
    a, b = np.array(a, float), np.array(b, float); L = np.hypot(*(b - a)); u = (b - a) / L; return a, b, L, u, np.array([-u[1], u[0]])
def resistor(ax, a, b, w=1.1, h=.2, lw=2.2, var=False):
    a, b, L, u, n = _frame(a, b); s = (L - w) / 2; t = np.r_[0, (np.arange(6) + .5) / 6, 1]; y = np.r_[0, [h, -h] * 3, 0]
    ax.plot(*np.array([a, *[a + (s + w * p) * u + q * n for p, q in zip(t, y)], b]).T, color=INK, lw=lw, solid_joinstyle='miter', zorder=3)
    if var: m = (a + b) / 2; wire(ax, m + [-.5, -.5], m + [.55, .55], lw=1.8, head=True)
def inductor(ax, a, b, w=1.4, turns=4, side=1, lw=2.2):
    a, b, L, u, n = _frame(a, b); s = (L - w) / 2; r = w / turns / 2; q = np.linspace(np.pi, 0, 24)
    P = [a] + [a + (s + r * (2 * k + 1) + r * np.cos(t)) * u + side * 1.15 * r * np.sin(t) * n for k in range(turns) for t in q] + [b]; ax.plot(*np.array(P).T, color=INK, lw=lw, solid_joinstyle='round', zorder=3)
def vsource(ax, a, b, r=.62, ac=False, lw=2.2):
    """round source, minus at a, plus at b"""
    a, b, L, u, n = _frame(a, b); m = (a + b) / 2; ax.plot(*np.array([a, m - r * u]).T, color=INK, lw=lw); ax.plot(*np.array([m + r * u, b]).T, color=INK, lw=lw); ax.add_patch(Circle(m, r, fc='white', ec=INK, lw=lw, zorder=3))
    for k, t in ((.6 if ac else .5, '+'), (-.6 if ac else -.5, '\u2212')): ax.text(*(m + k * r * u), t, ha='center', va='center', fontsize=17, zorder=4)
    if ac: x = np.linspace(-1, 1, 60); ax.plot(m[0] + .5 * r * x, m[1] + .2 * r * np.sin(np.pi * (x + 1)), color=INK, lw=2, zorder=4)
def node(ax, x, y, open=True): ax.plot(x, y, 'o', mfc='white' if open else INK, mec=INK, mew=1.9, ms=9 if open else 8, zorder=6)
def tx(ax, x, y, t, color=INK, fs=20, **k): ax.text(x, y, t, color=color, ha=k.pop('ha', 'center'), va='center', fontsize=fs, zorder=7, **k)

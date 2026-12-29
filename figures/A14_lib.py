"""Circuit symbols on a matplotlib canvas for package A14 (dense converter schematics). One unit = one length on the canvas; s scales a symbol."""
from kit import *
LW = 2.0
def cv(x0, x1, y0, y1, k=.8):
    """canvas whose units are k inches"""
    return canvas((x1 - x0) * k, (y1 - y0) * k, (x0, x1), (y0, y1))
def T(ax, x, y, s, color=INK, ha='center', va='center', fs=FS, **kw): return ax.text(x, y, s, color=color, ha=ha, va=va, fontsize=fs, **{'zorder': 8, **kw})
def L(ax, *p, color=INK, lw=LW, ls='-', z=3):
    p = np.array(p, float); ax.plot(p[:, 0], p[:, 1], color=color, lw=lw, ls=ls, zorder=z, solid_joinstyle='miter', solid_capstyle='round')
def dots(ax, *p, r=.075, color=INK):
    for q in p: ax.add_patch(Circle(q, r, fc=color, ec=color, lw=.5, zorder=6))
def term(ax, *p, r=.09, color=INK):
    for q in p: ax.add_patch(Circle(q, r, fc='white', ec=color, lw=1.8, zorder=6))
def ar(ax, a, b, color=INK, lw=2.0, ms=15, ls='-', z=5, style='-|>'): ax.annotate('', b, a, arrowprops=dict(arrowstyle=style, color=color, lw=lw, ls=ls, mutation_scale=ms, shrinkA=0, shrinkB=0), zorder=z)
def _fr(a, b):
    a, b = np.array(a, float), np.array(b, float); n = np.hypot(*(b - a)); u = (b - a) / n; v = np.array([-u[1], u[0]]); m = (a + b) / 2
    return n / 2, (lambda p, q: tuple(m + p * u + q * v))
def res(ax, a, b, s=1, color=INK):
    h, P = _fr(a, b); w = .45 * s; q = [(-h, 0), (-w, 0)] + [(-w + w / 6 * (2 * k + 1), .16 * s * (-1) ** k) for k in range(6)] + [(w, 0), (h, 0)]; L(ax, *[P(*c) for c in q], color=color)
def ind(ax, a, b, s=1, n=4, color=INK, flip=1):
    h, P = _fr(a, b); w = .6 * s; r = w / n; q = [(-h, 0)]
    for k in range(n): t = np.linspace(np.pi, 0, 20); q += list(zip(-w + r * (2 * k + 1) + r * np.cos(t), flip * 1.15 * r * np.sin(t)))
    L(ax, *[P(*c) for c in q + [(h, 0)]], color=color)
def cap(ax, a, b, s=1, color=INK, curved=False):
    h, P = _fr(a, b); g, w = .09 * s, .3 * s; L(ax, P(-h, 0), P(-g, 0), color=color); L(ax, P(g, 0), P(h, 0), color=color); L(ax, P(g, -w), P(g, w), color=color, lw=LW + .6); L(ax, P(-g, -w), P(-g, w), color=color, lw=LW + .6)
def dio(ax, a, b, s=1, color=INK, fill='white', at=0):
    """diode, conducts from a to b"""
    h, P = _fr(a, b); r = .19 * s; L(ax, P(-h, 0), P(at - r, 0), color=color); L(ax, P(at + r, 0), P(h, 0), color=color)
    ax.add_patch(Polygon([P(at - r, -.2 * s), P(at - r, .2 * s), P(at + r, 0)], fc=fill, ec=color, lw=LW, zorder=4)); L(ax, P(at + r, -.22 * s), P(at + r, .22 * s), color=color, z=5)
def batt(ax, a, b, s=1, color=INK, cells=2):
    """battery, + at b"""
    h, P = _fr(a, b); g = .16 * s; q = np.arange(2 * cells) * g - (2 * cells - 1) * g / 2
    L(ax, P(-h, 0), P(q[0], 0), color=color); L(ax, P(q[-1], 0), P(h, 0), color=color)
    for k, u in enumerate(q): L(ax, P(u, -(.36 if k % 2 else .18) * s), P(u, (.36 if k % 2 else .18) * s), color=color, lw=LW + .4)
def src(ax, a, b, s=1, kind='', color=INK):
    """round source, + at b; kind '' '+-' 'sin'"""
    h, P = _fr(a, b); r = .42 * s; L(ax, a, P(-r, 0), color=color); L(ax, P(r, 0), b, color=color); ax.add_patch(Circle(P(0, 0), r, fc='white', ec=color, lw=LW, zorder=4))
    if kind == '+-': x, y = P(.2 * s, 0); T(ax, x, y, '+', fs=16, color=color); x, y = P(-.2 * s, 0); T(ax, x, y, '\u2212', fs=16, color=color)
def dep(ax, a, b, s=1, kind='v', color=INK):
    """controlled source: 'v' has + at b, 'i' points from a to b"""
    h, P = _fr(a, b); r = .5 * s; L(ax, a, P(-r, 0), color=color); L(ax, P(r, 0), b, color=color); ax.add_patch(Polygon([P(-r, 0), P(0, r), P(r, 0), P(0, -r)], fc='white', ec=color, lw=LW, zorder=4))
    if kind == 'v': x, y = P(.23 * s, 0); T(ax, x, y, '+', fs=15, color=color); x, y = P(-.23 * s, 0); T(ax, x, y, '\u2212', fs=15, color=color)
    else: ar(ax, P(-.3 * s, 0), P(.3 * s, 0), color=color, lw=1.8, ms=13)
def sw(ax, a, b, s=1, on=False, side=1, color=INK, arrow=False):
    """ideal switch from a (hinge) to b; arrow draws the double arrow of a periodically operated switch"""
    h, P = _fr(a, b); w = .4 * s; L(ax, a, P(-w, 0), color=color); L(ax, P(w, 0), b, color=color); dots(ax, P(-w, 0), color=color); term(ax, P(w, 0), color=color)
    if on: L(ax, P(-w, 0), P(w - .09, 0), color=color, lw=LW + .8)
    else: L(ax, P(-w, 0), P(.3 * s, side * .5 * s), color=color, lw=LW + .4)
    if arrow: ax.annotate('', P(.42 * s, side * .2 * s), P(-.12 * s, side * .58 * s), arrowprops=dict(arrowstyle='<|-|>', color=color, lw=1.6, mutation_scale=12, connectionstyle='arc3,rad=-.35' if side > 0 else 'arc3,rad=.35', shrinkA=0, shrinkB=0), zorder=5)
def lever(ax, a, b, s=1, side=-1, color=INK):
    """transistor drawn as a switch with an arrow (Mohan): from a to b, open"""
    h, P = _fr(a, b); w = .42 * s; L(ax, a, P(-w, 0), color=color); L(ax, P(w, 0), b, color=color); ar(ax, P(-w, 0), P(w * .95, side * .42 * s), color=color, lw=LW + .3, ms=17)
def igbt(ax, x, yt, yb, gate='l', s=1, diode=True, color=INK, dcolor=None, fill='white', lead=.25, dgap=.55, node=True):
    """vertical IGBT with its free-wheeling diode, collector at (x, yt), emitter at (x, yb). gate 'l' or 'r'; the diode is on the other side and conducts upwards.
    Returns the gate point."""
    k = -1 if gate == 'l' else 1; y = (yt + yb) / 2; q = lambda u, v: (x + k * u * s, y + v * s)
    L(ax, (x, yt), q(0, .42), q(.32, .14), color=color); L(ax, q(.32, -.14), q(0, -.42), (x, yb), color=color); L(ax, q(.32, .34), q(.32, -.34), color=color, lw=LW + .8); L(ax, q(.44, .3), q(.44, -.3), color=color); L(ax, q(.44, 0), q(.44 + lead, 0), color=color)
    a, b = np.array(q(.32, -.14)), np.array(q(.0, -.42)); ar(ax, a, a + .92 * (b - a), color=color, lw=.8, ms=11 * s ** .5)
    if diode:
        xd = x - k * dgap * s; c = dcolor or color; L(ax, (x, y + .52 * s), (xd, y + .52 * s), color=c); L(ax, (x, y - .52 * s), (xd, y - .52 * s), color=c); dio(ax, (xd, y - .52 * s), (xd, y + .52 * s), .72 * s, color=c, fill=fill)
        if node: dots(ax, (x, y + .52 * s), (x, y - .52 * s), r=.055)
    return q(.44 + lead, 0)
def gnd(ax, x, y, s=1, color=INK):
    for k, w in enumerate((.3, .19, .08)): L(ax, (x - w * s, y - .1 * k * s), (x + w * s, y - .1 * k * s), color=color)
def opamp(ax, x, y, s=1, top='-'):
    """triangle with its output at (x, y); returns the points of the upper and the lower input"""
    w, h = 1.5 * s, .85 * s; ax.add_patch(Polygon([(x - w, y + h), (x - w, y - h), (x, y)], fc='white', ec=INK, lw=LW, zorder=4)); a, b = (x - w, y + .42 * s), (x - w, y - .42 * s)
    T(ax, a[0] + .22 * s, a[1], '\u2212' if top == '-' else '+', fs=18); T(ax, b[0] + .22 * s, b[1], '+' if top == '-' else '\u2212', fs=18); return a, b
def bx(ax, x, y, w, h, s='', color=INK, fill='white', fs=FS, lw=LW, ls='-', z=4, r=0):
    """box with its centre at (x, y)"""
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle=f'round,pad=0,rounding_size={r}' if r else 'square,pad=0', fc=fill, ec=color, lw=lw, ls=ls, zorder=z)); T(ax, x, y, s, fs=fs, color=color if color != GREY else INK, linespacing=1.15)
def dash(ax, x0, x1, y0, y1, color=GREY): ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, fc='none', ec=color, lw=1.6, ls=(0, (5, 4)), zorder=2))
def summer(ax, x, y, r=.28, signs=('+', '\u2212')):
    ax.add_patch(Circle((x, y), r, fc='white', ec=INK, lw=LW, zorder=4))
def cross(ax, x, y, r=.2, out=True, color=INK, lw=1.8, z=5):
    """conductor: out of the page (dot) or into it (cross)"""
    ax.add_patch(Circle((x, y), r, fc='white', ec=color, lw=lw, zorder=z))
    if out: ax.add_patch(Circle((x, y), r * .32, fc=color, ec=color, zorder=z + .1))
    else:
        q = r * .68
        for t in (1, -1): ax.plot([x - q, x + q], [y - t * q, y + t * q], color=color, lw=lw, zorder=z + .1)
def trafo(ax, x, y, h=2, gap=1.0, n=5, dc=True, core=True, dotsat=('t', 't')):
    """two vertical windings around x; dc=True adds the wave and the bar of an ideal transformer that also transforms dc"""
    a, b = x - gap / 2, x + gap / 2; r = h / 2 / n
    for q, k in ((a, 1), (b, -1)):
        p = []
        for i in range(n): t = np.linspace(np.pi / 2, -np.pi / 2, 16); p += list(zip(q + k * 1.0 * r * np.cos(t), y + h / 2 - r * (2 * i + 1) + r * np.sin(t)))
        L(ax, *p)
    if core: [L(ax, (x + d, y - .5 * h), (x + d, y + .5 * h)) for d in (-.07, .07)]
    if dc: t = np.linspace(0, 1, 60); L(ax, *zip(x - .95 * gap + 1.9 * gap * t, y + .12 * h + .1 * h * np.sin(2 * np.pi * t))); L(ax, (x - .95 * gap, y - .12 * h), (x + .95 * gap, y - .12 * h))
    for q, k, d in ((a, -1, dotsat[0]), (b, 1, dotsat[1])): dots(ax, (q + k * .24, y + (.42 if d == 't' else -.42) * h), r=.09)
    return (a, y + h / 2), (a, y - h / 2), (b, y + h / 2), (b, y - h / 2)
# ---------- Bode plots ----------
db = lambda z: 20 * np.log10(np.abs(z)); ph = lambda z: np.degrees(np.unwrap(np.angle(z)))
def two(h=(1, 1), size=(10.4, 7.4)):
    f, (a, b) = plt.subplots(2, 1, figsize=size, sharex=True, gridspec_kw=dict(hspace=.12, height_ratios=h))
    for x in (a, b): x.set_xscale('log'); x.spines[['top', 'right']].set_visible(False); x.grid(which='major', color='#d8d8d8', lw=1.1); x.grid(which='minor', color='#f0f0f0', lw=.8); x.set_axisbelow(True)
    return f, a, b
hz = {1e1: '10', 1e2: '100', 1e3: '1k', 1e4: '10k', 1e5: '100k', 1e6: '1M'}

"""Helpers of package A16 (no figures here): circuits by coordinates, thyristor bridges, time axes on a common canvas."""
from kit import *
MIN = '\u2212'
BIG = 22                             # text of the circuits: they are shown smaller than the waveforms
CUR = [BIG]
def circ(fs=BIG): CUR[0] = fs; return circuit(fontsize=fs)
def W(d, *pts, color=INK, ls='-', lw=None):
    for a, b in zip(pts[:-1], pts[1:]):
        e = elm.Line().endpoints(a, b).color(color)
        if ls != '-': e = e.linestyle(ls)
        if lw: e = e.linewidth(lw)
        d += e
def E(d, cls, a, b, label=None, loc='top', color=INK, ofst=None, **kw):
    """two-point element with its label"""
    e = cls(**kw).endpoints(a, b)
    if label: e = e.label(label, loc=loc, color=color, **({} if ofst is None else dict(ofst=ofst)))
    d += e; return e
def T(d, xy, text, color=INK, ha='center', va='center', fs=None):
    d += elm.Label().at(xy).label(text, color=color, halign=ha, valign=va, fontsize=fs or CUR[0])
def dot(d, *pts, open=False):
    for p in pts: d += elm.Dot(open=open).at(p)
def arr(d, a, b, color=INK, z=.34):
    """straight arrow with a proper head"""
    a, b = np.array(a, float), np.array(b, float); u = (b - a) / np.hypot(*(b - a)); n = np.array([-u[1], u[0]]); W(d, tuple(a), tuple(b - .8 * z * u), color=color)
    e = elm.Element(); e.segments.append(schemdraw.segments.SegmentPoly([tuple(b), tuple(b - z * u + .4 * z * n), tuple(b - z * u - .4 * z * n)], fill=color, color=color, lw=.5)); d.add(e.at((0, 0)).theta(0))
def carc(d, c, rx, ry, t0, t1, heads=(1, 1), color=INK, z=.3):
    """elliptic arc (degrees) with arrow heads at its ends"""
    t = np.radians(np.linspace(t0, t1, 25)); P = [(c[0] + rx * np.cos(k), c[1] + ry * np.sin(k)) for k in t]
    for p, q in zip(P[1:-2], P[2:-1]): W(d, p, q, color=color)
    if heads[0]: arr(d, P[2], P[0], color, z)
    if heads[1]: arr(d, P[-3], P[-1], color, z)
def ihead(d, a, b, label='', color=RED, off=(0, .45), ha='center'):
    """current arrow next to a wire, from a to b"""
    arr(d, a, b, color)
    if label: T(d, ((a[0] + b[0]) / 2 + off[0], (a[1] + b[1]) / 2 + off[1]), label, color, ha)
def hop(d, x0, x1, y, at, r=.2):
    """horizontal wire that jumps over the vertical wires at the positions `at`"""
    x = x0
    for a in sorted(at):
        W(d, (x, y), (a - r, y)); t = np.linspace(np.pi, 0, 15); q = [(a + r * np.cos(k), y + r * np.sin(k)) for k in t]
        for p, s in zip(q[:-1], q[1:]): d += elm.Line().endpoints(p, s)
        x = a + r
    W(d, (x, y), (x1, y))
def vsrc(d, a, b, label=None, side=-1, sine=False, dx=1.05):
    """voltage source between a (minus) and b (plus): circle, + and - and the name at its side"""
    d += (elm.SourceSin if sine else elm.Source)().endpoints(a, b); x, y = a[0], (a[1] + b[1]) / 2
    T(d, (x + side * .8, y + .95), '+', BLUE); T(d, (x + side * .8, y - .95), MIN, BLUE)
    if label: T(d, (x + side * dx, y), label, BLUE)
def scr(d, a, b, label=None, lab=(-.55, 0), color=INK, ha=None):
    d += elm.SCR().endpoints(a, b).color(color)
    if label: T(d, ((a[0] + b[0]) / 2 + lab[0], (a[1] + b[1]) / 2 + lab[1]), label, color, ha or ('right' if lab[0] < 0 else 'left'))
def isrc(d, a, b, label, dx=1.05):
    d += elm.SourceI().endpoints(a, b); T(d, (a[0] + dx, (a[1] + b[1]) / 2), label, RED)
def contact(d, a, b, label=None, lab=(.4, .8), r=.09):
    """ideal switch from a (pivot, filled) to b (open contact) with the two arrows of Hart's drawings"""
    a, b = np.array(a, float), np.array(b, float); u = (b - a) / np.hypot(*(b - a)); m = (a + b) / 2; p, q = m - .5 * u, m + .5 * u
    W(d, a, p); W(d, q, b); d += elm.Dot(radius=.11).at(p); d += elm.Dot(open=True, radius=.11).at(q)
    c, s = np.cos(np.pi / 4), np.sin(np.pi / 4); n = np.array([-u[1], u[0]]) if abs(u[0]) > .5 else np.array([u[1], -u[0]]); tip = p + 1.05 * (c * u + s * n); W(d, p, tip)
    f = lambda t: tuple(p + .72 * (np.cos(t) * u + np.sin(t) * n)); P = [f(t) for t in np.linspace(.05, 1.5, 15)]
    for i in range(3, 11): W(d, P[i], P[i + 1])
    arr(d, P[3], P[0], z=.26); arr(d, P[11], P[14], z=.26)
    if label: T(d, tuple(m + np.array(lab)), label)

# ---------- several time axes on one matplotlib axes ----------
def tax(ax, x0, x1, y, label=r'$\omega t$', zero=True):
    ax.annotate('', (x1, y), (x0, y), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.4, mutation_scale=15, shrinkA=0, shrinkB=0), zorder=1)
    ax.annotate(label, (x1, y), (6, 0), textcoords='offset points', ha='left', va='center')
    if zero: ax.annotate('0', (x0, y), (-8, 0), textcoords='offset points', ha='right', va='center')
def guide(ax, x, y0, y1): ax.plot([x, x], [y0, y1], color=GREY, lw=1.1, ls=(0, (4, 4)), zorder=.5)
def lab(ax, x, y, s, color=INK, **kw): ax.text(x, y, s, color=color, **{**dict(ha='center', va='center'), **kw})
def bare(w, h, x, y):
    f, ax = plt.subplots(figsize=(w, h)); ax.set_xlim(*x); ax.set_ylim(*y); ax.axis('off'); return f, ax
def span(ax, x0, x1, y, text, color=INK, dy=0, fs=FS, ticks=.0):
    """dimension with the text in the middle of the line"""
    ax.annotate('', (x1, y), (x0, y), arrowprops=dict(arrowstyle='<|-|>', color=color, lw=1.2, mutation_scale=12, shrinkA=0, shrinkB=0))
    ax.text((x0 + x1) / 2, y + dy, text, ha='center', va='center', color=color, fontsize=fs, bbox=dict(fc='white', ec='none', pad=2.5))
    if ticks: ax.plot([x0, x0], [y - ticks, y + ticks], color=INK, lw=1.2); ax.plot([x1, x1], [y - ticks, y + ticks], color=INK, lw=1.2)
def yaxis(ax, y0, y1, name='', color=INK, x=0):
    """vertical axis with its name right of the tip"""
    ax.annotate('', (x, y1), (x, y0), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.4, mutation_scale=15, shrinkA=0, shrinkB=0), zorder=1)
    if name: ax.annotate(name, (x, y1), (9, 0), textcoords='offset points', ha='left', va='center', color=color)
def rect(d, x0, y0, x1, y1, fill='white', color=INK, ls='-', lw=2.2):
    d += elm.Rect(corner1=(x0, y0), corner2=(x1, y1)).theta(0).at((0, 0)).color(color).fill(fill).linestyle(ls).linewidth(lw)
def bx(d, xy, w, h, text, fs=None): rect(d, xy[0] - w / 2, xy[1] - h / 2, xy[0] + w / 2, xy[1] + h / 2); T(d, xy, text, fs=fs)

"""helpers of the A08 figures"""
from kit import *
PALE = '#dce9f7'
def L(d, *p, color=INK, ls='-', lw=None):
    for a, b in zip(p[:-1], p[1:]):
        e = elm.Line().at(a).to(b).color(color)
        if ls != '-': e = e.linestyle(ls)
        if lw: e = e.linewidth(lw)
        d.add(e)
def txt(d, xy, s, color=INK, ha='center', va='center', fs=FS): d.add(elm.Label().at(xy).label(s, color=color, halign=ha, valign=va, fontsize=fs))
def rect(d, x0, y0, x1, y1, color=INK, fill=None, ls='-', lw=2.2): e = elm.Element(); e.segments.append(schemdraw.segments.SegmentPoly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color=color, ls=ls, lw=lw)); d.add(e.at((0, 0)).theta(0))
def blk(d, xy, w, h, s, color=INK, fill='white', fs=FS):
    """box with centred text that does not follow the direction of the last element; returns its edge points"""
    x, y = xy; rect(d, x - w / 2, y - h / 2, x + w / 2, y + h / 2, color, fill); txt(d, xy, s, color, fs=fs); return dict(l=(x - w / 2, y), r=(x + w / 2, y), t=(x, y + h / 2), b=(x, y - h / 2))
def dot(d, *p, color=INK, open=False):
    for q in p: d.add(elm.Dot(open=open).at(q).color(color))
def two(d, e, a, b, color=INK, **k):
    x = e.endpoints(a, b).color(color); d.add(x); return x
def ind(d, a, b, color=INK, loops=None):
    """coil that fills the way from a to b, bumps to the left of the direction"""
    a, b = np.array(a, float), np.array(b, float); l = np.hypot(*(b - a)); u = (b - a) / l; m = np.array((-u[1], u[0])); m = -m if m[1] < -1e-9 or (abs(m[1]) < 1e-9 and m[0] < 0) else m; n = loops or max(4, min(7, round(l / .42))); q = min(.42, .8 * l / n); s0 = (l - n * q) / 2
    p = [a, a + s0 * u]
    for k in range(n): p += [a + (s0 + (k + .5) * q - .5 * q * np.cos(z)) * u + .55 * q * np.sin(z) * m for z in np.linspace(0, np.pi, 14)]
    e = elm.Element(); e.segments.append(schemdraw.segments.Segment([(float(x), float(y)) for x, y in p + [b]], color=color, lw=2.2)); d.add(e.at((0, 0)).theta(0))
def warrow(ax, a, b, w=.32, fc=PALE, ec=BLUE, z=5):
    """broad arrow for a power flow"""
    from matplotlib.patches import FancyArrow
    a, b = np.array(a, float), np.array(b, float); ax.add_patch(FancyArrow(*a, *(b - a), width=w, head_width=1.9 * w, head_length=1.1 * w, length_includes_head=True, fc=fc, ec=ec, lw=1.6, zorder=z))
def machine(ax, x, y, s=1, load=True, sensor=True, rings=False, turn=True):
    """motor on its feet with shaft (3D), optional sensor on the left, load or slip rings on the right; returns useful points"""
    if sensor: cylinder(ax, x - .95 * s, x - .6 * s, y, .32 * s, z=2); cylinder(ax, x - .6 * s, x, y, .08 * s, z=2.5)
    elif rings: cylinder(ax, x - .7 * s, x, y, .1 * s, z=2)
    ax.add_patch(Polygon([(x - .05 * s, y - .62 * s), (x + 1.35 * s, y - .62 * s), (x + 1.55 * s, y - .85 * s), (x - .2 * s, y - .85 * s)], fc=STEEL_SIDE, ec=INK, lw=1.5, zorder=2))
    cylinder(ax, x, x + 1.4 * s, y, .7 * s, z=3); cylinder(ax, x + 1.4 * s, x + (2.6 if rings else 2.15) * s, y, .1 * s, z=4); p = dict(shaft=(x + 1.9 * s, y), box=(x + .5 * s, y - .1 * s))
    ax.add_patch(Rectangle((x + .4 * s, y - .25 * s), .36 * s, .32 * s, fc='white', ec=INK, lw=1.4, zorder=4))
    if load:
        cylinder(ax, x + 2.15 * s, x + 3.2 * s, y, .62 * s, z=5); ax.add_patch(Arc((x + 3.0 * s, y), .75 * s, 1.75 * s, theta1=-75, theta2=265, color=INK, lw=1.4, ls=(0, (4, 3)), zorder=6)) if turn else None
        if turn: ax.annotate('', (x + 3.3 * s, y - .5 * s), (x + 3.14 * s, y - .82 * s), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.4, mutation_scale=14, shrinkA=0, shrinkB=0), zorder=7)
    if rings:
        for k in range(3): cylinder(ax, x + (1.62 + .3 * k) * s, x + (1.76 + .3 * k) * s, y, .3 * s, fc='#e2a87a', end='#f0c9a8', z=5 + k * .4); p[f'r{k}'] = (x + (1.69 + .3 * k) * s, y + .3 * s)
    return p
def summ(ax, x, y, r=.2): ax.add_patch(Circle((x, y), r, fc='white', ec=INK, lw=2, zorder=4))

def sine(d, x, y, r=.45, color=BLUE):
    e = elm.Element(); t = np.linspace(0, 2 * np.pi, 40); e.segments.append(schemdraw.segments.Segment([(r * (q / np.pi - 1), .55 * r * np.sin(q)) for q in t], color=color)); d.add(e.at((x, y)).theta(0))
def ring(d, x, y, r, fill='white', color=INK): e = elm.Element(); e.segments.append(schemdraw.segments.SegmentCircle((0, 0), r, fill=fill, color=color)); d.add(e.at((x, y)).theta(0))
def cap(d, a, b, color=INK): return two(d, elm.Capacitor(), a, b, color)
def motor(d, x, y, r=.75, s='', h=.18, w=.36):
    """dc machine: circle with brushes at top and bottom; returns the terminals"""
    ring(d, x, y, r); rect(d, x - w / 2, y + r - .06, x + w / 2, y + r + h, fill=INK); rect(d, x - w / 2, y - r - h, x + w / 2, y - r + .06, fill=INK); txt(d, (x, y), s) if s else None; return (x, y + r + h), (x, y - r - h)
def arr(d, a, b, s='', color=RED, off=(0, .35), **k):
    """free arrow with a name"""
    d.add(elm.Arrow().at(a).to(b).color(color)); txt(d, ((a[0] + b[0]) / 2 + off[0], (a[1] + b[1]) / 2 + off[1]), s, color, **k) if s else None
def wye(d, c, r, color=INK, down=False, loops=4):
    """star of three windings; returns the outer ends (top or bottom, lower left, lower right)"""
    P = [(c[0] + r * np.cos(np.radians(a)), c[1] + r * np.sin(np.radians(a))) for a in (90, 210, 330)]
    for p in P: ind(d, c, p, color, loops)
    dot(d, c); return P
def zig(d, a, b, **k): return two(d, elm.Resistor(), a, b, **k)

def curve(d, x, y, xs, ys, color=INK, lw=2.4, ls='-'):
    """waveform with its origin at (x, y)"""
    e = elm.Element(); e.segments.append(schemdraw.segments.Segment([(float(a), float(b)) for a, b in zip(xs, ys)], color=color, lw=lw, ls=ls)); d.add(e.at((x, y)).theta(0))
def fillp(d, pts, color=BLUE, fill=PALE, lw=1): e = elm.Element(); e.segments.append(schemdraw.segments.SegmentPoly([(float(a), float(b)) for a, b in pts], color=color, fill=fill, lw=lw)); d.add(e.at((0, 0)).theta(0))
def bjt(d, xy, h=2.6, name='', dname='', diode=True, dx=.95):
    """npn transistor, conducting downwards, with its anti-parallel diode on the right; returns top and bottom"""
    x, y = xy; top, bot = (x, y + h / 2), (x, y - h / 2); c = x - .55; L(d, top, (x, y + .5), (c, y + .16)); L(d, (c, y - .16), (x, y - .5), bot); L(d, (c, y + .42), (c, y - .42), lw=3.4); L(d, (c, y), (c - .55, y)); dot(d, (c - .55, y))
    u = np.array((x - c, -.34)); u = u / np.hypot(*u); n = np.array((-u[1], u[0])); q = np.array((x - .1, y - .44)); fillp(d, [q, q - .24 * u + .11 * n, q - .24 * u - .11 * n], INK, INK)
    if name: txt(d, (c - .7, y), name, ha='right')
    if diode: q = x + dx - .1; L(d, (x, y + .85), (q, y + .85)); L(d, (x, y - .85), (q, y - .85)); two(d, elm.Diode(), (q, y - .85), (q, y + .85)); dot(d, (x, y + .85), (x, y - .85)); txt(d, (q + .35, y), dname, ha='left') if dname else None
    return top, bot
def scr(d, a, b, name='', side=1, color=INK, dx=.45):
    two(d, elm.SCR(), a, b, color); m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    if name: txt(d, (m[0] + side * dx, m[1]) if a[0] == b[0] else (m[0], m[1] + .6), name, ha=('left' if side > 0 else 'right') if a[0] == b[0] else 'center')
def dio(d, a, b, name='', side=1): two(d, elm.Diode(), a, b); txt(d, (a[0] + side * .4, (a[1] + b[1]) / 2), name, ha='left' if side > 0 else 'right') if name else None
def hop(d, a, b, xs, r=.2, color=INK):
    """horizontal wire that jumps over the vertical wires at xs"""
    x = a[0]
    for q in xs: L(d, (x, a[1]), (q - r, a[1]), color=color); t = np.linspace(np.pi, 0, 24); curve(d, 0, 0, q + r * np.cos(t), a[1] + r * np.sin(t), color, 2.2); x = q + r
    L(d, (x, a[1]), b, color=color)
def quadrant(d, x, y, r=1.7, cells=(), texts=(), names=('$I_o$', '$V_o$'), hatch=.75):
    """small V-I plane; cells: quadrant numbers to shade; texts: (dx, dy, text, colour)"""
    S = {1: (0, 0), 2: (-1, 0), 3: (-1, -1), 4: (0, -1)}
    for q in cells: a, b = S[q]; fillp(d, [(x + a * hatch, y + b * hatch), (x + (a + 1) * hatch, y + b * hatch), (x + (a + 1) * hatch, y + (b + 1) * hatch), (x + a * hatch, y + (b + 1) * hatch)])
    d.add(elm.Arrow().at((x - r, y)).to((x + r, y))); d.add(elm.Arrow().at((x, y - r)).to((x, y + r))); txt(d, (x + r + .15, y - .35), names[0], RED, ha='left'); txt(d, (x + .2, y + r + .1), names[1], BLUE, ha='left')
    for a, b, s, c in texts: txt(d, (x + a, y + b), s, c, fs=15)
def nm(ax, name, y, color=INK, dx=-44): ax.annotate(name, (0, y), (dx, 0), textcoords='offset points', ha='right', va='center', color=color)
def vsrc(d, a, b, color=INK, r=.52):
    """sinusoidal source between two points, its wave always upright"""
    a, b = np.array(a, float), np.array(b, float); m = (a + b) / 2; u = (b - a) / np.hypot(*(b - a)); L(d, tuple(a), tuple(m - r * u), color=color); L(d, tuple(m + r * u), tuple(b), color=color); ring(d, *m, r, color=color); sine(d, *m, .32, color)

"""Helpers of the EE463/01-05 figures (package A10): circuits drawn by coordinates."""
from kit import *
Seg, SegC, SegP = schemdraw.segments.Segment, schemdraw.segments.SegmentCircle, schemdraw.segments.SegmentPoly
DASH, DOT = '--', ':'

import functools, kit as _kit
def fig(*targets):
    """like kit.fig, but a circuit is drawn at its natural size (half an inch per unit), so the scale of px() sets the relative text size"""
    def deco(f):
        @functools.wraps(f)
        def g():
            r = f()
            if hasattr(r, 'savefig'): return r
            m = r.draw(show=False).fig; ax = m.axes[0]; (x0, x1), (y0, y1) = ax.get_xlim(), ax.get_ylim(); m.set_size_inches(.5 * (x1 - x0), .5 * (y1 - y0)); ax.set_position((0, 0, 1, 1)); return m
        _kit.fig(*targets)(g); return g
    return deco

def px(s, x0=0):
    """coordinates measured in pixels on the old picture -> drawing units"""
    return lambda x, y: ((x - x0) / s, -y / s)
def seg(d, *segs):
    e = elm.Element(); e.segments.extend(segs); d.add(e.at((0, 0)).theta(0)); return e
def W(d, *pts, color=INK, lw=2.2, ls='-'):
    """polyline"""
    seg(d, Seg([tuple(map(float, p)) for p in pts], color=color, lw=lw, ls=ls))
def T(d, xy, s, color=INK, ha='center', va='center', fs=FS):
    d.add(elm.Label().at(xy).label(s, halign=ha, valign=va, fontsize=fs, color=color))
def head(d, a, b, color=INK, z=.26):
    a, b = np.array(a, float), np.array(b, float); u = (b - a) / np.hypot(*(b - a)); n = np.array([-u[1], u[0]])
    seg(d, SegP([tuple(b), tuple(b - z * u + .36 * z * n), tuple(b - z * u - .36 * z * n)], fill=color, color=color, lw=.5))
def AR(d, *pts, color=INK, lw=2.2, ls='-', z=.26, both=False):
    """polyline with an arrow head at its end"""
    p = [np.array(q, float) for q in pts]; u = (p[-1] - p[-2]) / np.hypot(*(p[-1] - p[-2])); v = (p[0] - p[1]) / np.hypot(*(p[0] - p[1]))
    q = [*p[:-1], p[-1] - .7 * z * u]
    if both: q[0] = p[0] - .7 * z * v; head(d, p[1], p[0], color, z)
    W(d, *q, color=color, lw=lw, ls=ls); head(d, p[-2], p[-1], color, z)
def dot(d, *pts, r=.095, color=INK):
    for p in pts: seg(d, SegC(tuple(p), r, fill=color, color=color, lw=1))
def odot(d, *pts, r=.11, color=INK):
    for p in pts: seg(d, SegC(tuple(p), r, fill='white', color=color, lw=2, zorder=5))
def hopx(d, a, b, xs, r=.2, **kw):
    """horizontal wire from a to b that jumps over the vertical wires at xs"""
    (x0, y), (x1, _) = a, b; s = 1 if x1 > x0 else -1; pts = [(x0, y)]; t = np.linspace(np.pi, 0, 15)
    for x in sorted(xs, reverse=s < 0): pts += [(x + s * r * np.cos(k), y + r * np.sin(k)) for k in t]
    W(d, *pts, (x1, y), **kw)
def hopy(d, a, b, ys, r=.2, side=1, **kw):
    """vertical wire from a to b that jumps over the horizontal wires at ys"""
    (x, y0), (_, y1) = a, b; s = 1 if y1 > y0 else -1; pts = [(x, y0)]; t = np.linspace(np.pi, 0, 15)
    for y in sorted(ys, reverse=s < 0): pts += [(x + side * r * np.sin(k), y + s * r * np.cos(k)) for k in t]
    W(d, *pts, (x, y1), **kw)
def ac(d, xy, r=.5, color=INK):
    """AC source symbol, the wave always upright"""
    x, y = xy; t = np.linspace(-1, 1, 30)
    seg(d, SegC((x, y), r, fill='white', color=color, lw=2.2, zorder=4), Seg([(x + .6 * r * k, y + .3 * r * np.sin(np.pi * k)) for k in t], color=color, lw=2, zorder=5))
def dc(d, xy, r=.5):
    """DC voltage source, + on top"""
    x, y = xy; k = .17 * r / .5
    seg(d, SegC((x, y), r, fill='white', color=INK, lw=2.2, zorder=4), Seg([(x - k, y + .2 * r / .5), (x + k, y + .2 * r / .5)], color=INK, lw=2, zorder=5), Seg([(x, y + .2 * r / .5 - k), (x, y + .2 * r / .5 + k)], color=INK, lw=2, zorder=5), Seg([(x - k, y - .24 * r / .5), (x + k, y - .24 * r / .5)], color=INK, lw=2, zorder=5))
def isrc(d, xy, r=.5):
    """current source, arrow down"""
    x, y = xy; seg(d, SegC((x, y), r, fill='white', color=INK, lw=2.2, zorder=4), Seg([(x, y + .6 * r), (x, y - .2 * r)], color=RED, lw=2.4, zorder=5), SegP([(x, y - .66 * r), (x - .2 * r, y - .12 * r), (x + .2 * r, y - .12 * r)], fill=RED, color=RED, lw=.5, zorder=5))
def D(d, a, b, fill=False): d.add(elm.Diode(fill=fill).endpoints(a, b))
def R(d, a, b): d.add(elm.Resistor().endpoints(a, b))
def C(d, a, b): d.add(elm.Capacitor().endpoints(a, b))
def L(d, a, b, loops=4, r=.23):
    """coil in a horizontal wire"""
    (x0, y), (x1, _) = a, b; m = (x0 + x1) / 2 - loops * r; k = np.linspace(np.pi, 0, 16)
    W(d, a, *[(m + (2 * i + 1) * r + r * np.cos(q), y + 1.25 * r * np.sin(q)) for i in range(loops) for q in k], b)
def Lv(d, x, y0, y1, side=1, loops=4):
    """vertical coil (transformer winding) from y0 to y1, bumps to the right (side=1) or left"""
    r = (y1 - y0) / loops / 2; k = np.linspace(-np.pi / 2, np.pi / 2, 14)
    W(d, *[(x + side * 1.35 * abs(r) * np.cos(q), y0 + (2 * i + 1) * r + r * np.sin(q)) for i in range(loops) for q in k])
def bat(d, a, b, cells=1, w=.42):
    """battery from a (+, long plate) to b on a vertical wire"""
    (x, y0), (_, y1) = a, b; m = (y0 + y1) / 2; s = 1 if y0 > y1 else -1; g = .2; n = 2 * cells; ys = [m + s * g * ((n - 1) / 2 - k) for k in range(n)]
    W(d, a, (x, ys[0])); W(d, (x, ys[-1]), b)
    for k, y in enumerate(ys): W(d, (x - w * (1 if k % 2 == 0 else .55), y), (x + w * (1 if k % 2 == 0 else .55), y), lw=2.4 if k % 2 == 0 else 4.5)
def B(d, p, q, text='', color=INK, fs=FS, lw=2, fill='white', ls='-'):
    """box between two corners; returns the four sides and the size"""
    (x0, y0), (x1, y1) = p, q
    seg(d, SegP([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color=color, lw=lw, ls=ls))
    if text: T(d, ((x0 + x1) / 2, (y0 + y1) / 2), text, color, fs=fs)
def pol(d, xy, h, label='', color=BLUE, dx=0):
    """+ label - on a vertical line centred at xy, + on top (h = distance of the signs)"""
    x, y = xy; T(d, (x, y + h / 2), '+', color); T(d, (x, y - h / 2), '\u2212', color)
    if label: T(d, (x + dx, y), label, color)
def polx(d, xy, w, label='', color=BLUE, dy=.0):
    """+ label - on a horizontal line, + left"""
    x, y = xy; T(d, (x - w / 2, y), '+', color); T(d, (x + w / 2, y), '\u2212', color)
    if label: T(d, (x, y + dy), label, color)
def mosx(d, x, y, w=.8, color=INK):
    """n-channel MOSFET in a horizontal wire at height y, drain left, gate below. Returns the gate point"""
    c = y - .38; W(d, (x - w / 2, y), (x - w / 2, c)); W(d, (x + w / 2, y), (x + w / 2, c)); W(d, (x, y), (x + w / 2, y)); AR(d, (x, y), (x, c), z=.2)
    W(d, (x - w * .8, c), (x + w * .8, c), lw=2.6); W(d, (x - w * .55, c - .24), (x + w * .55, c - .24), lw=3.6); return (x, c - .24)
def spd(d, pole, one, two, tip):
    """change-over switch"""
    W(d, pole, tip, lw=3); odot(d, pole, one, two)

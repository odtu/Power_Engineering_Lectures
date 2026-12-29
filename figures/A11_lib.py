"""Helpers of package A11 (EE463 devices, DC/DC converters, multi-pulse rectifiers): absolute placement of parts in schemdraw,
MOSFETs in any direction, and small symbols for large drawings on a matplotlib canvas."""
from kit import *

# ---------- schemdraw ----------
_circuit = circuit
def circuit(fontsize=FS, s=.6):
    d = _circuit(fontsize=fontsize); d.config(inches_per_unit=s); return d
def W(d, *pts, color=INK, lw=None):
    for a, b in zip(pts[:-1], pts[1:]):
        e = elm.Line().endpoints(a, b).color(color); d.add(e.linewidth(lw) if lw else e)
def N(d, *pts):
    for p in pts: d.add(elm.Dot(radius=.075).at(p))
def T(d, xy, s, color=INK, ha='center', va='center', fs=FS): d.add(elm.Label().at(xy).label(s, color=color, halign=ha, valign=va, fontsize=fs))
def poly(d, pts, color=INK, fill=True):
    e = elm.Element(); e.segments.append(schemdraw.segments.SegmentPoly([tuple(map(float, p)) for p in pts], fill=color if fill else None, color=color)); d.add(e.at((0, 0)).theta(0))
def head(d, tip, direction, color=RED, z=.26):
    """filled arrow head with its tip at a point: current on a wire"""
    b = np.array(tip, float); u = np.array(direction, float); u /= np.hypot(*u); n = np.array([-u[1], u[0]]); poly(d, [b, b - z * u + .42 * z * n, b - z * u - .42 * z * n], color)
def arrow(d, *pts, color=INK, z=.28):
    """polyline with a filled arrow head at its end (the thin head of the kit's arrow is hard to see here)"""
    a, b = np.array(pts[-2], float), np.array(pts[-1], float); u = (b - a) / np.hypot(*(b - a)); W(d, *pts[:-1], tuple(b - .7 * z * u), color=color); head(d, b, u, color, z)
def cur(d, xy, direction, label='', off=(0, .38), color=RED, ha='center'):
    u = np.array(direction, float); u /= np.hypot(*u); head(d, np.array(xy) + .13 * u, u, color)
    if label: T(d, (xy[0] + off[0], xy[1] + off[1]), label, color, ha=ha)
def Vs(d, minus, plus, label='', off=(-.85, 0), color=BLUE):
    d.add(elm.SourceV().endpoints(minus, plus)); m = (np.array(minus) + plus) / 2
    if label: T(d, m + off, label, color, ha='right' if off[0] < 0 else 'left')
def Lc(d, a, b, label='', off=(0, .55), loops=4, side=1, size=1.6):
    """inductor of half circles, its bumps to the left of the direction a -> b (side=1)"""
    a, b = np.array(a, float), np.array(b, float); L = np.hypot(*(b - a)); u = (b - a) / L; n = side * np.array([-u[1], u[0]]); m = (a + b) / 2; size = min(size, L); q = size / 2 / loops; pts = [a]
    for k in range(loops): c = m + (-size / 2 + (2 * k + 1) * q) * u; pts += [c + q * (-np.cos(t) * u + 1.15 * np.sin(t) * n) for t in np.linspace(0, np.pi, 17)]
    e = elm.Element(); e.segments.append(schemdraw.segments.Segment([tuple(map(float, p)) for p in pts + [b]])); d.add(e.at((0, 0)).theta(0))
    if label: T(d, m + off, label)
def Cc(d, a, b, label='', off=(.5, 0)):
    d.add(elm.Capacitor().endpoints(a, b)); m = (np.array(a) + b) / 2
    if label: T(d, m + off, label, ha='left' if off[0] > 0 else 'right' if off[0] < 0 else 'center')
def Rc(d, a, b, label='', off=(.45, 0)):
    d.add(elm.Resistor().endpoints(a, b)); m = (np.array(a) + b) / 2
    if label: T(d, m + off, label, ha='left' if off[0] > 0 else 'right' if off[0] < 0 else 'center')
def Dc(d, a, b, label='', off=(0, .55)):
    d.add(elm.Diode(fill=True).endpoints(a, b)); m = (np.array(a) + b) / 2
    if label: T(d, m + off, label, ha='left' if off[0] > 0 else 'right' if off[0] < 0 else 'center')
def PM(d, plus, minus, label='', color=BLUE, at=None):
    """polarity signs at two points, the name in the middle (or at a point)"""
    T(d, plus, '+', color); T(d, minus, '\u2212', color)
    if label: T(d, at or ((plus[0] + minus[0]) / 2, (plus[1] + minus[1]) / 2), label, color)
def mos(d, a, b, side=1, p=False, depletion=False, gate=1.12, body=True, dot=False, color=INK):
    """MOSFET with its drain lead starting at a and its source lead ending at b; the gate lies to the left (side=1) or right (-1) of the
    direction a -> b. N-channel: body arrow into the channel; p=True: out of it. Returns the gate terminal."""
    a, b = np.array(a, float), np.array(b, float); m = (a + b) / 2; u = (b - a) / np.hypot(*(b - a)); n = side * np.array([-u[1], u[0]]); P = lambda s, q: tuple(m + s * u + q * n)
    W(d, tuple(a), P(-.36, 0), P(-.36, .5), color=color); W(d, P(.36, .5), P(.36, 0), tuple(b), color=color)
    W(d, P(0, .5), P(0, 0), P(.36, 0), color=color)
    if p: head(d, P(0, .04), -n, color, .24)
    else: head(d, P(0, .5), n, color, .24)
    if depletion: W(d, P(-.5, .5), P(.5, .5), color=color, lw=3)
    else:
        for k in (-.36, 0, .36): W(d, P(k - .13, .5), P(k + .13, .5), color=color, lw=3)
    W(d, P(-.4, .67), P(.4, .67), color=color); W(d, P(.36, .67), P(.36, gate), color=color)
    if dot: N(d, P(.36, 0))
    return P(.36, gate)
def blade(d, a, b, arc=True, side=1, label=None, off=(.5, 0)):
    """open mechanical switch between a and b (pivot at b), with a double arrow for its movement"""
    a, b = np.array(a, float), np.array(b, float); m = (a + b) / 2; u = (b - a) / np.hypot(*(b - a)); n = side * np.array([-u[1], u[0]]); P = lambda s, q: tuple(m + s * u + q * n)
    W(d, tuple(a), P(-.5, 0)); W(d, P(.45, 0), tuple(b)); W(d, P(.45, 0), P(-.38, .52)); d.add(elm.Dot(open=True, radius=.09).at(P(-.42, 0))); N(d, P(.45, 0))
    if arc:
        c = np.array(P(.45, 0)); t = np.radians(np.linspace(-4, 78, 20)); q = [tuple(c + .72 * (-np.cos(x) * u + np.sin(x) * n)) for x in t]; W(d, *q[1:-1], color=GREY, lw=1.6)
        head(d, q[0], np.subtract(q[0], q[2]), GREY, .17); head(d, q[-1], np.subtract(q[-1], q[-3]), GREY, .17)
    if label: T(d, m + off, label, ha='left' if off[0] > 0 else 'right')
def gnd(d, at): d.add(elm.Ground().at(at))
def load(d, x, y0, y1, w=1.5, h=1.7, text='LOAD'):
    m = (y0 + y1) / 2; t, b, l, r = m + h / 2, m - h / 2, x - w / 2, x + w / 2; W(d, (l, b), (r, b), (r, t), (l, t), (l, b)); T(d, (x, m), text, fs=16); W(d, (x, y1), (x, t)); W(d, (x, y0), (x, b))

# ---------- matplotlib ----------
def ln(ax, *pts, color=INK, lw=2, ls='-', z=2):
    p = np.array(pts, float); ax.plot(p[:, 0], p[:, 1], color=color, lw=lw, ls=ls, solid_joinstyle='round', zorder=z)
def dot(ax, *pts, s=5, color=INK):
    for p in pts: ax.plot(*p, 'o', color=color, ms=s, zorder=5)
def tx(ax, x, y, s, color=INK, ha='center', va='center', fs=FS, **kw): ax.text(x, y, s, color=color, ha=ha, va=va, fontsize=fs, zorder=6, **kw)
def valve(ax, a, b, z=.22, gate=True, side=1, color=INK, lw=2, fill=True):
    """diode or thyristor (gate=True) from anode a to cathode b, with its leads"""
    a, b = np.array(a, float), np.array(b, float); m = (a + b) / 2; u = (b - a) / np.hypot(*(b - a)); n = side * np.array([-u[1], u[0]]); P = lambda s, q: tuple(m + z * (s * u + q * n))
    ln(ax, a, P(-.8, 0), color=color, lw=lw); ln(ax, P(.8, 0), b, color=color, lw=lw); ax.add_patch(Polygon([P(-.8, 1), P(-.8, -1), P(.8, 0)], fc=color if fill else 'white', ec=color, lw=lw * .8, zorder=4)); ln(ax, P(.8, 1), P(.8, -1), color=color, lw=lw, z=4)
    if gate: ln(ax, P(.8, 0), P(1.35, .75), P(1.35, 1.5), color=color, lw=lw * .8, z=4)
def star(ax, c, r, kind='Y', color=INK, lw=2, circle=True, a0=90):
    """transformer winding symbol: circle with a star or a delta"""
    c = np.array(c, float); q = [c + .55 * r * np.array([np.cos(t), np.sin(t)]) for t in np.radians([a0, a0 + 120, a0 + 240])]
    if circle: ax.add_patch(Circle(c, r, fc='none', ec=color, lw=lw, zorder=3))
    if kind == 'Y': [ln(ax, c, p, color=color, lw=lw) for p in [c - (p0 - c) for p0 in q]]
    else: ln(ax, *q, q[0], color=color, lw=lw)
def rl(ax, a, b, R=True, L=True, amp=.13, color=INK, lw=2):
    """straight line from a to b with an inductor and a resistor in it"""
    a, b = np.array(a, float), np.array(b, float); D = np.hypot(*(b - a)); u = (b - a) / D; n = np.array([-u[1], u[0]]); parts = [k for k, v in (('L', L), ('R', R)) if v]; ell = .8; gap = .25; tot = len(parts) * ell + (len(parts) - 1) * gap; s = (D - tot) / 2; q = [a]
    for k in parts:
        if k == 'L':
            t = np.linspace(0, 1, 121); q += [a + (s + ell * x) * u + 1.25 * amp * abs(np.sin(4 * np.pi * x)) * n for x in t]
        else: q += [a + (s + ell * x) * u + y * amp * n for x, y in zip(np.linspace(0, 1, 14), [0, 1, -1, 1, -1, 1, -1, 1, -1, 1, -1, 1, -1, 0])]
        s += ell + gap
    ln(ax, *q, b, color=color, lw=lw)
def table(cols, groups, widths, w=11.5, row=.52):
    """table picture: cols = headings, groups = [(name or None, rows)]"""
    n = 1 + sum(len(r) + (1 if g else 0) for g, r in groups); f, ax = canvas(w, row * n + .3, (0, sum(widths)), (-(n) * 1.0 - .1, .3)); ax.set_aspect('auto'); X = np.cumsum([0, *widths]); y = -.5; S = X[-1]
    for k, c in enumerate(cols): tx(ax, X[k] + .15 if k == 0 else (X[k] + X[k + 1]) / 2, y, c, ha='left' if k == 0 else 'center', weight='bold')
    ln(ax, (0, 0), (S, 0), lw=2.2); ln(ax, (0, -1), (S, -1), lw=1.2)
    for g, rows in groups:
        if g: y -= 1; ax.add_patch(Rectangle((0, y - .5), S, 1, fc=SOFT, ec='none', zorder=0)); tx(ax, .15, y, g, ha='left', color=RED, weight='bold')
        for r in rows:
            y -= 1
            for k, c in enumerate(r): tx(ax, X[k] + (.45 if g else .15) if k == 0 else (X[k] + X[k + 1]) / 2, y, c, ha='left' if k == 0 else 'center')
            ln(ax, (0, y - .5), (S, y - .5), lw=.8, color=LIGHT, z=1)
    ln(ax, (0, y - .5), (S, y - .5), lw=2.2); return f
def brk(ax, x, y, h=.12, w=.05):
    """break mark in a horizontal line: the time scale is cut here"""
    ax.fill_betweenx([y - h, y + h], x - w, x + w, color='white', zorder=4)
    for s in (-1, 1): t = np.linspace(-1, 1, 20); ax.plot(x + s * w + .35 * w * np.sin(np.pi * t), y + h * t, color=INK, lw=1.3, zorder=5)

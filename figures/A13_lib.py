"""Helpers of the A13 figures (isolated converters): everything is placed by coordinates (schemdraw units)."""
from kit import *
from schemdraw.segments import Segment, SegmentPoly, SegmentCircle

import functools, kit
def sized(r):
    """a schemdraw drawing gets its true size (inches per unit), so that the text keeps its proportion to the circuit"""
    if hasattr(r, 'savefig'): return r
    f = r.draw(show=False).fig; f = getattr(f, 'fig', f); ax = f.axes[0]; x, y = ax.get_xlim(), ax.get_ylim(); k = getattr(r, 'ipu', .5)
    f.set_size_inches(k * (x[1] - x[0]), k * (y[1] - y[0])); ax.set_position([0, 0, 1, 1]); return f
def fig(*targets):
    def deco(fn):
        g = functools.wraps(fn)(lambda: sized(fn())); kit.fig(*targets)(g); return fn
    return deco
def seg(d, *s):
    e = elm.Element(); e.segments.extend(s); d.add(e.at((0, 0)).theta(0))
def W(d, *pts, color=INK, ls='-', lw=2.2, z=1):
    """wire through the points"""
    seg(d, Segment([tuple(p) for p in pts], color=color, lw=lw, ls=ls, zorder=z))
def HOP(d, a, b, at, r=.2, color=INK, lw=2.2):
    """horizontal or vertical wire that jumps over the crossing wires at the coordinates `at`"""
    a, b = np.array(a, float), np.array(b, float); u = (b - a) / np.hypot(*(b - a)); k = 0 if abs(u[0]) > .5 else 1; n = np.array([0, 1]) if k == 0 else np.array([1, 0]); p = [a]
    for q in sorted(at, reverse=bool(u[k] < 0)):
        c = a.copy(); c[k] = q; p += [c - r * np.cos(t) * u + r * np.sin(t) * n for t in np.linspace(0, np.pi, 15)]
    W(d, *p, b, color=color, lw=lw)
def T(d, xy, s, color=INK, ha='center', va='center', fs=FS, rot=0): d.add(elm.Label().at(xy).label(s, color=color, halign=ha, valign=va, fontsize=fs, rotate=rot))
def N(d, *pts, color=INK):
    for p in pts: d.add(elm.Dot(radius=.09).at(p).color(color))
def O(d, *pts, r=.12):
    for p in pts: d.add(elm.Dot(radius=r, open=True).at(p))
def PD(d, *pts):
    """polarity dots of windings"""
    for p in pts: d.add(elm.Dot(radius=.11).at(p))
def humps(a, b, n, r, side=1):
    """points of a coil: n half circles of radius r in the middle of the way from a to b, bulging up / to the right (side=1)"""
    u = (b - a) / np.hypot(*(b - a)); v = np.array([0, 1]) if abs(u[0]) > .5 else np.array([1, 0]); s = (a + b) / 2 - n * r * u; q = []
    for k in range(n): c = s + (2 * k + 1) * r * u; q += [tuple(c - r * np.cos(t) * u + 1.15 * r * side * np.sin(t) * v) for t in np.linspace(0, np.pi, 13)]
    return q
def circ(ipu=.5):
    d = circuit(); d.ipu = ipu; return d
KIND = dict(R=elm.Resistor, L=elm.Inductor, C=elm.Capacitor, D=elm.Diode, V=elm.SourceV, AC=elm.SourceSin, B=elm.Battery, SCR=elm.SCR, I=elm.SourceI)
def C(d, kind, a, b, text='', off=.6, side=1, color=INK, tc=None, scale=None, fs=FS, bump=0):
    """component from a to b (diode: anode, cathode; dc source: minus, plus). Name on the right / above (side=1) or left / below (-1)"""
    if kind in ('L', 'AC'):
        a_, b_ = np.array(a, float), np.array(b, float); u = (b_ - a_) / np.hypot(*(b_ - a_)); m = (a_ + b_) / 2
        if kind == 'L': W(d, a, *humps(a_, b_, 4, .24, bump or (1 if abs(u[0]) < .5 else 1)), b, color=color)
        else:
            t = np.linspace(-1, 1, 41); W(d, a, m - .5 * u, color=color); W(d, m + .5 * u, b, color=color); seg(d, SegmentCircle(tuple(m), .5, color=color, lw=2.2, fill='white')); W(d, *zip(m[0] + .3 * t, m[1] + .17 * np.sin(np.pi * t)), color=color, lw=2)
    else: e = KIND[kind]().endpoints(a, b).color(color)
    if kind not in ('L', 'AC'): d.add(e.scale(scale) if scale else e)
    x, y = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
    if text:
        if a[0] == b[0]: T(d, (x + side * off, y), text, tc or color, 'left' if side > 0 else 'right', fs=fs)
        else: T(d, (x, y + side * off), text, tc or color, fs=fs)
def head(d, a, b, z=.28, color=RED, zo=3):
    """arrow head with its tip at b, pointing from a to b"""
    a, b = np.array(a, float), np.array(b, float); u = (b - a) / np.hypot(*(b - a)); n = np.array([-u[1], u[0]])
    seg(d, SegmentPoly([tuple(b), tuple(b - z * u + .38 * z * n), tuple(b - z * u - .38 * z * n)], fill=color, color=color, lw=1, zorder=zo))
def A(d, *pts, color=INK, lw=2, ls='-', z=.28):
    """polyline with an arrow head at its end"""
    p = [np.array(q, float) for q in pts]; u = (p[-1] - p[-2]) / np.hypot(*(p[-1] - p[-2])); W(d, *p[:-1], p[-1] - .7 * z * u, color=color, lw=lw, ls=ls); head(d, p[-2], p[-1], z, color)
def I(d, xy, dr, text, off=.38, side=1, ln=1.0, color=RED, fs=FS):
    """current arrow beside a wire, centred at xy, dr = r l u d; its name above / right (side=1) or below / left"""
    x, y = xy; ux, uy = dict(r=(1, 0), l=(-1, 0), u=(0, 1), d=(0, -1))[dr]; h = ln / 2
    A(d, (x - ux * h, y - uy * h), (x + ux * h, y + uy * h), color=color)
    if ux: T(d, (x, y + side * off), text, color, fs=fs)
    else: T(d, (x + side * off * .7, y), text, color, 'left' if side > 0 else 'right', fs=fs)
def V(d, plus, minus, text='', color=BLUE, at=None, fs=FS):
    """voltage marks: + and - with the name between them"""
    T(d, plus, '+', color); T(d, minus, '\u2212', color)
    if text: T(d, at or ((plus[0] + minus[0]) / 2, (plus[1] + minus[1]) / 2), text, color, fs=fs)
def SW(d, top, bot, text='', side=1, closed=False, lab=None, color=INK, tside=1):
    """ideal vertical switch between two points: contact at the top, pivot at the bottom"""
    (x, y1), (_, y0) = top, bot; m = (y0 + y1) / 2; g = .5
    W(d, top, (x, m + g), color=color); W(d, (x, m - g), bot, color=color)
    W(d, (x, m - g), (x, m + g) if closed else (x + side * .62, m + g * .75), color=color, lw=2.6); O(d, (x, m + g)); N(d, (x, m - g))
    if text: T(d, (x + tside * (.8 if tside == side else .35), m), text, color, 'left' if tside > 0 else 'right')
def MOS(d, a, b, side=1, diode=True, color=INK, text='', gate='', off=1.2, fill=False, lead=True):
    """MOSFET with its drain at a and its source at b, the gate on the left (side=1) of the way from a to b; body diode on the other side"""
    a, b = np.array(a, float), np.array(b, float); u = (b - a) / np.hypot(*(b - a)); n = np.array([-u[1], u[0]]) * side; m = (a + b) / 2; P = lambda k, v: tuple(m + k * u + v * n); w = lambda *p: W(d, *p, color=color, lw=2)
    w(a, P(-.36, 0), P(-.36, .5)); w(P(.36, .5), P(.36, 0), b); w(P(0, .5), P(0, 0), P(.36, 0)); head(d, P(0, 0), P(0, .48), .26, color)
    for k in (-.36, 0, .36): w(P(k - .14, .5), P(k + .14, .5))
    w(P(-.42, .66), P(.42, .66)); w(P(.36, .66), P(.36, 1.12))
    if diode:
        w(P(-.8, 0), P(-.8, -.7)); w(P(.8, 0), P(.8, -.7)); e = elm.Diode(fill=fill).endpoints(P(.8, -.7), P(-.8, -.7)).scale(.75).color(color); d.add(e)
    if text:
        q = P(0, off if off > 0 else off); horiz = abs(u[0]) > .5; T(d, q, text, color, 'center' if horiz else ('right' if q[0] < m[0] else 'left'))
    if gate: T(d, P(.36, 1.3), gate, color, 'right' if n[0] < -.5 else 'left' if n[0] > .5 else 'center')
    return P
def WIND(d, x, y0, y1, face=1, loops=5, lead=0, color=INK):
    """vertical winding between y0 and y1 with its loops towards `face` (1 = right); `lead` = straight piece at each end"""
    a, b = np.array((x, y1), float), np.array((x, y0), float); W(d, a, *humps(a, b, loops, (y1 - y0 - 2 * lead) / 2 / loops, face), b, color=color)
def CORE(d, x, y0, y1): [W(d, (x + k, y0), (x + k, y1), lw=1.8) for k in (-.08, .08)]
def BOX(d, x0, y0, x1, y1, text='', ls='-', fs=FS, color=INK, lw=2, fill='white', z=1):
    p = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    seg(d, SegmentPoly(p, fill=fill if ls == '-' else None, color=color, lw=lw, ls=ls, zorder=z if ls == '-' else .5))
    if text: T(d, ((x0 + x1) / 2, (y0 + y1) / 2), text, color, fs=fs)
def POLY(d, pts, fill, z=.3): seg(d, SegmentPoly([tuple(p) for p in pts], fill=fill, color=fill, lw=.1, zorder=z))
def GND(d, xy): d.add(elm.Ground().at(xy))
def buck_out(d, x, h, y0=0, D1='$D_1$', D2='$D_2$', Lx='$L$', iL='$i_L$', vL='$v_L$', Vo='$V_o$', Cc='', R='', w=1.0):
    """D1, D2, L, C, R from the secondary at x to the right; returns the x of the D2 leg"""
    C(d, 'D', (x, h), (x + 2.2, h), D1, off=.6); a = x + 2.8; W(d, (x + 2.2, h), (a, h)); C(d, 'D', (a, y0), (a, h), D2, off=.5)
    C(d, 'L', (a, h), (a + 3.6, h), Lx, off=.6); T(d, (a + .75, h - .5), '+', BLUE); T(d, (a + 1.8, h - .55), vL, BLUE); T(d, (a + 2.85, h - .5), '\u2212', BLUE); I(d, (a + 3.4, h + .45), 'r', iL)
    c = a + 4.4; W(d, (a + 3.6, h), (c + 2.4, h)); W(d, (x, y0), (c + 2.4, y0)); C(d, 'C', (c, h), (c, y0), Cc, side=-1); C(d, 'R', (c + 2.4, h), (c + 2.4, y0), R, side=-1, off=.55); N(d, (a, h), (a, y0), (c, h), (c, y0)); V(d, (c + 3.2, h - .4), (c + 3.2, y0 + .4), Vo); return a

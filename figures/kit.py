"""PowerLab figure kit: one look for all lecture figures (matplotlib + schemdraw -> SVG).

A figure is a function with the decorator @fig(target, ...). A target is 'EE463/one_diode_RL': course and file name of the
old picture without its ending; several targets share one drawing. The function returns a matplotlib Figure or a schemdraw Drawing.
    python figures/build.py [filter]      draws them, and saves old/new comparisons in tools/out/compare
"""
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle, Polygon, Rectangle, Arc
import schemdraw
import schemdraw.elements as elm
import schemdraw.segments
schemdraw.use('matplotlib')

INK, GREY, LIGHT, SOFT = '#222222', '#7a7a7a', '#c9c9c9', '#eeeeee'
RED, BLUE, GREEN, ORANGE, PURPLE = '#cf0a2c', '#1f4e9c', '#2e7d32', '#d97706', '#7b3fa0'
PHASE = (RED, ORANGE, BLUE)          # phases a, b, c
FS = 17                              # text size of all figures (points)
plt.rcParams.update({
    'font.family': 'sans-serif', 'font.sans-serif': ['Calibri', 'Carlito', 'Segoe UI', 'DejaVu Sans'], 'font.size': FS,
    'mathtext.fontset': 'cm', 'axes.linewidth': 1.4, 'axes.edgecolor': INK, 'axes.labelcolor': INK, 'text.color': INK,
    'xtick.color': INK, 'ytick.color': INK, 'lines.linewidth': 2.6, 'lines.solid_capstyle': 'round', 'svg.fonttype': 'path',
    'axes.unicode_minus': False, 'figure.facecolor': 'white', 'svg.hashsalt': 'powerlab',
})
FIGS = {}
def fig(*targets):
    def deco(f):
        for t in targets:
            assert t not in FIGS, 'defined twice: ' + t
            FIGS[t] = f
        return f
    return deco

# ---------- circuits (schemdraw) ----------
def circuit(unit=2.6, fontsize=FS):
    """d = circuit(); d += elm.Resistor().right().label('$R$') ... return d"""
    d = schemdraw.Drawing(show=False)
    d.config(unit=unit, fontsize=fontsize, lw=2.2, color=INK, font='Calibri', mathfont='cm', bgcolor='white')
    return d
def current(elem, label, color=RED, start=True, reverse=False, **kw):
    """Current arrow on the wire of a drawn element. It points along the element (from its start to its end),
    against it with reverse=True; start=False puts it at the far end."""
    return elm.CurrentLabelInline(direction='in' if start != reverse else 'out', start=start, **kw).at(elem).label(label, color=color).color(color)
def source_i(a, b, label='', loc='bottom', **kw):
    """current source between two points, its arrow pointing from a to b"""
    e = elm.SourceI().endpoints(a, b); return e.label(label, loc=loc, **kw) if label else e
def pm(d, plus, minus, label='', color=BLUE, side='right'):
    """+ and - at two points, with the voltage name half way between them"""
    (x0, y0), (x1, y1) = plus, minus
    d += elm.Label().at((x0, y0)).label('+', color=color)
    d += elm.Label().at((x1, y1)).label('\u2212', color=color)
    if label: d += elm.Label().at(((x0 + x1) / 2, (y0 + y1) / 2)).label(label, color=color)
def open_term(d, at, label=None, loc='left'):
    e = elm.Dot(open=True).at(at)
    d += e.label(label, loc=loc) if label else e
def block(d, xy, w, h, text, color=INK, fill='white', fontsize=FS):
    """box with centred text, xy = centre; returns dict of edge points l r t b"""
    x, y = xy
    d += elm.Rect(corner1=(x - w / 2, y - h / 2), corner2=(x + w / 2, y + h / 2)).at((0, 0)).color(color).fill(fill)
    d += elm.Label().at((x, y)).label(text, color=color, halign='center', valign='center', fontsize=fontsize)
    return dict(l=(x - w / 2, y), r=(x + w / 2, y), t=(x, y + h / 2), b=(x, y - h / 2))
def arrow(d, *pts, color=INK, label=None, loc='top', head=True):
    """polyline through the points with an arrow head at the end"""
    for a, b in zip(pts[:-2], pts[1:-1]): d += elm.Line().at(a).to(b).color(color)
    e = (elm.Arrow() if head else elm.Line()).at(pts[-2]).to(pts[-1]).color(color)
    d += e.label(label, loc=loc, color=color) if label else e

def switch(d, xy, kind='mosfet', label=None, gate=None, h=2.6, diode=True, side='left', loc=None, color=INK):
    """vertical power switch centred at xy, h high, its gate on `side`; kind: 'mosfet', 'igbt' or 'ideal'.
    The free-wheeling diode (diode=True) is on the other side and conducts upwards. Returns dict(t=, b=, g=) of points."""
    x, y = xy; s = -1 if side == 'left' else 1; L = lambda *p: [d.add(elm.Line().at(a).to(b).color(color)) for a, b in zip(p[:-1], p[1:])]
    top, bot = (x, y + h / 2), (x, y - h / 2)
    def head(a, b, z=.2):
        a, b = np.array(a, float), np.array(b, float); u = (b - a) / np.hypot(*(b - a)); n = np.array([-u[1], u[0]])
        e = elm.Element(); e.segments.append(schemdraw.segments.SegmentPoly([tuple(b), tuple(b - z * u + .45 * z * n), tuple(b - z * u - .45 * z * n)], fill=color, color=color)); d.add(e.at((0, 0)).theta(0))
    if kind == 'ideal':
        L(top, (x, y + .5)); L((x, y - .5), bot); L((x, y - .5), (x + s * .42, y + .42)); g = (x + s * .3, y)
    elif kind == 'igbt':
        c = x + s * .55; L(top, (x, y + .5), (c, y + .16)); L((c, y - .16), (x, y - .5), bot); L((c, y + .42), (c, y - .42)); L((c + s * .14, y + .36), (c + s * .14, y - .36)); L((c + s * .14, y), (c + s * .6, y)); head((c, y - .16), (x + s * .12, y - .43)); g = (c + s * .6, y)
    else:
        c = x + s * .5; L(top, (x, y + .36), (c, y + .36)); L((c, y - .36), (x, y - .36), bot); L((c, y), (x, y), (x, y - .36)); head((x, y), (c, y))
        for k in (.36, 0, -.36): L((c, y + k + .13), (c, y + k - .13))
        L((c + s * .16, y + .4), (c + s * .16, y - .4)); L((c + s * .16, y - .36), (c + s * .62, y - .36)); g = (c + s * .62, y - .36)
    if diode:
        q = x - s * .7; L((x, y + .75), (q, y + .75)); L((x, y - .75), (q, y - .75)); d.add(elm.Diode().endpoints((q, y - .75), (q, y + .75)).scale(.7).color(color))
    if label:
        dx = -s * (1.15 if diode else .3) if loc is None else loc; d.add(elm.Label().at((x + dx, y)).label(label, halign='left' if dx > 0 else 'right', valign='center', color=color))
    if gate: d.add(elm.Label().at((g[0] + s * .1, g[1])).label(gate, halign='right' if s < 0 else 'left', valign='center', color=color))
    return dict(t=top, b=bot, g=g)
def windings(d, xy, h=2.6, names=('$N_1$', '$N_2$'), dots=('t', 't'), gap=1.1, core=True, loops=4):
    """transformer with vertical windings, xy = its centre; dots: 't' or 'b' per side. Returns points p1 p2 (primary top, bottom), s1 s2."""
    x, y = xy; a, b = x - gap / 2, x + gap / 2
    d.add(elm.Inductor(loops=loops).endpoints((a, y + h / 2), (a, y - h / 2))); d.add(elm.Inductor(loops=loops).endpoints((b, y - h / 2), (b, y + h / 2)))
    if core: [d.add(elm.Line().at((x + k, y - .38 * h)).to((x + k, y + .38 * h))) for k in (-.07, .07)]
    for q, s, t in ((a, -1, dots[0]), (b, 1, dots[1])):
        if t: d.add(elm.Dot(radius=.09).at((q + s * .32, y + (.42 if t == 't' else -.42) * h)))
    for q, s, n in ((a, -1, names[0]), (b, 1, names[1])):
        if n: d.add(elm.Label().at((q + s * .3, y)).label(n, halign='right' if s < 0 else 'left', valign='center'))
    return dict(p1=(a, y + h / 2), p2=(a, y - h / 2), s1=(b, y + h / 2), s2=(b, y - h / 2))

# ---------- waveforms and plots (matplotlib) ----------
def waves(rows=1, w=10, h=2.4, ratios=None, sharex=True):
    """rows of time axes without boxes: f, axs = waves(3); axis(ax, r'$v_d$')"""
    f, axs = plt.subplots(rows, 1, figsize=(w, h * rows), sharex=sharex, squeeze=False, gridspec_kw=dict(hspace=.28, height_ratios=ratios))
    axs = [a[0] for a in axs]
    for a in axs:
        a.spines[:].set_visible(False); a.set_xticks([]); a.set_yticks([])
        a.tick_params(length=0, labelbottom=True)
    return f, (axs if rows > 1 else axs[0])
def axis(ax, ylabel='', xlabel=r'$\omega t$', x=None, y=None, color=INK):
    """arrows through the origin with the names at their tips. Call it after plotting (or pass x=(x0,x1), y=(y0,y1))."""
    x0, x1 = x or ax.get_xlim(); y0, y1 = y or ax.get_ylim()
    y0, y1 = min(y0, 0), max(y1, 0); dx, dy = x1 - x0, y1 - y0
    ax.set_xlim(x0 - .01 * dx, x1 + .07 * dx); ax.set_ylim(y0 - .06 * dy, y1 + .16 * dy)
    s = dict(arrowstyle='-|>', color=INK, lw=1.4, mutation_scale=15, shrinkA=0, shrinkB=0)
    ax.annotate('', (x1 + .05 * dx, 0), (x0, 0), arrowprops=s); ax.annotate('', (max(x0, 0), y1 + .14 * dy), (max(x0, 0), y0), arrowprops=s)
    ax.annotate(xlabel, (x1 + .05 * dx, 0), (4, -3), textcoords='offset points', va='top', ha='center')
    ax.annotate(ylabel, (max(x0, 0), y1 + .14 * dy), (-8, 0), textcoords='offset points', ha='right', va='top', color=color)
def xmarks(ax, marks, line=None):
    """names below the time axis: xmarks(ax, {np.pi: r'$\\pi$'}); line=height draws a dashed guide up to that height"""
    for x, t in marks.items():
        ax.plot([x, x], [-.0, 0], color=INK); ax.annotate(t, (x, 0), (0, -5), textcoords='offset points', ha='center', va='top')
        if line: ax.plot([x, x], [0, line], color=GREY, lw=1.1, ls=(0, (4, 4)), zorder=0)
def ymark(ax, y, text, x0=0, x1=None, color=INK):
    """name of a level left of the axis; x1 draws a dashed line to it"""
    ax.annotate(text, (x0, y), (-8, 0), textcoords='offset points', ha='right', va='center', color=color)
    if x1 is not None: ax.plot([x0, x1], [y, y], color=GREY, lw=1.1, ls=(0, (4, 4)), zorder=0)
def dim(ax, x0, x1, y, text, color=INK, above=True):
    """dimension arrow with text"""
    ax.annotate('', (x1, y), (x0, y), arrowprops=dict(arrowstyle='<|-|>', color=color, lw=1.2, mutation_scale=12, shrinkA=0, shrinkB=0))
    ax.annotate(text, ((x0 + x1) / 2, y), (0, 4 if above else -4), textcoords='offset points', ha='center', va='bottom' if above else 'top', color=color)
def shade(ax, x, y, y2=0, color=RED, alpha=.18, **kw): ax.fill_between(x, y, y2, color=color, alpha=alpha, lw=0, **kw)
def plot(w=8, h=5.2, xlabel='', ylabel='', grid=True):
    """ordinary chart with left and bottom axes"""
    f, ax = plt.subplots(figsize=(w, h)); ax.spines[['top', 'right']].set_visible(False)
    if grid: ax.grid(color=SOFT, lw=1.2); ax.set_axisbelow(True)
    ax.set_xlabel(xlabel); ax.set_ylabel(ylabel)
    return f, ax
def note(ax, text, xy, xytext, color=INK, **kw):
    """text with a thin leader line to a point"""
    ax.annotate(text, xy, xytext, color=color, arrowprops=dict(arrowstyle='-', color=color, lw=1.1), ha=kw.pop('ha', 'center'), va=kw.pop('va', 'center'), **kw)

# ---------- free drawings: phasors, magnetic cores, machine cross-sections ----------
def canvas(w=8, h=5.2, x=(0, 10), y=(0, 6.5)):
    """empty drawing area with equal scales: f, ax = canvas(); ax.add_patch(...)"""
    f, ax = plt.subplots(figsize=(w, h)); ax.set_xlim(*x); ax.set_ylim(*y); ax.set_aspect('equal'); ax.axis('off')
    return f, ax
def vec(ax, a, b, label='', color=INK, at=1.0, off=(8, 8), lw=2.6, ls='-'):
    """arrow from a to b; the label sits at the fraction `at` along it, moved by off (points)"""
    ax.annotate('', b, a, arrowprops=dict(arrowstyle='-|>', color=color, lw=lw, ls=ls, mutation_scale=20, shrinkA=0, shrinkB=0))
    if label: ax.annotate(label, (a[0] + at * (b[0] - a[0]), a[1] + at * (b[1] - a[1])), off, textcoords='offset points', color=color, ha='center', va='center')
def angle(ax, c, r, t0, t1, label='', color=INK, rl=None):
    """arc between two angles (degrees) with its name"""
    ax.add_patch(Arc(c, 2 * r, 2 * r, theta1=min(t0, t1), theta2=max(t0, t1), color=color, lw=1.5)); m = np.radians((t0 + t1) / 2); rl = rl or 1.35 * r
    if label: ax.text(c[0] + rl * np.cos(m), c[1] + rl * np.sin(m), label, color=color, ha='center', va='center')
def box(ax, x, y, w, h, text='', color=INK, fill='white', fontsize=FS, lw=1.8):
    """rounded box, (x, y) = lower left corner"""
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0,rounding_size=.08', fc=fill, ec=color, lw=lw)); ax.text(x + w / 2, y + h / 2, text, color=color, ha='center', va='center', fontsize=fontsize)
def wire(ax, *pts, color=INK, lw=2.2, ls='-', head=False):
    """polyline on a canvas; head=True ends in an arrow"""
    p = np.array(pts, float); q = p[:-1] if head and len(p) > 2 else p
    if not (head and len(p) == 2): ax.plot(q[:, 0], q[:, 1], color=color, lw=lw, ls=ls, solid_joinstyle='round')
    if head: ax.annotate('', p[-1], p[-2], arrowprops=dict(arrowstyle='-|>', color=color, lw=lw, ls=ls, mutation_scale=17, shrinkA=0, shrinkB=0))
def coil(ax, x, y0, y1, w, turns=6, color=ORANGE, lw=2.6, side=.28):
    """winding on a vertical core limb: x = left face of the limb, w = its width"""
    ys = np.linspace(y0, y1, turns)
    for y in ys: ax.plot([x - side, x, x + w, x + w + side * .5], [y - .06, y, y + .12, y + .16], color=color, lw=lw, solid_capstyle='round')
    return (x - side, ys[0] - .06), (x - side, ys[-1] - .06)

# ---------- solid bodies: magnetic cores and other parts keep their depth ----------
STEEL, STEEL_TOP, STEEL_SIDE = '#d9dde3', '#eef0f3', '#b4bac4'
def solid(ax, pts, holes=(), depth=(1.1, .75), fc=STEEL, top=STEEL_TOP, side=STEEL_SIDE, lw=1.6, z=2):
    """body with the front face `pts` (corner points, optional holes) and a depth towards the upper right.
    Draw bodies that are further back or further right first."""
    from matplotlib.path import Path
    from matplotlib.patches import PathPatch
    D = np.array(depth, float); area = lambda q: np.sum(q[:, 0] * np.roll(q[:, 1], -1) - np.roll(q[:, 0], -1) * q[:, 1]) / 2
    loops = []
    for k, q in enumerate([pts, *holes]):
        q = np.array(q, float); loops.append(q[::-1] if (area(q) < 0) == (k == 0) else q)      # outside anticlockwise, holes clockwise
    walls = []
    for q in loops:
        for a, b in zip(q, np.roll(q, -1, axis=0)):
            n = np.array([b[1] - a[1], a[0] - b[0]]) / np.hypot(*(b - a))                       # points out of the material
            if n @ D > 1e-6: walls.append(([a, b, b + D, a + D], top if n[1] > .7 else side))
    def hides(p, q):                                                                            # on a common line along D, the wall that starts further along D is in front
        P, Q = ([(w[0] * D[1] - w[1] * D[0], w @ D) for w in s[0][:2]] for s in (p, q)); lo, hi = max(min(P)[0], min(Q)[0]), min(max(P)[0], max(Q)[0])
        return hi - lo > 1e-6 and np.interp((lo + hi) / 2, *zip(*sorted(P))) > np.interp((lo + hi) / 2, *zip(*sorted(Q))) + 1e-9
    while walls:                                                                                # paint the wall first that hides none of the others
        w = next((w for w in walls if not any(hides(w, o) for o in walls if o is not w)), walls[0]); walls = [o for o in walls if o is not w]
        ax.add_patch(Polygon(w[0], fc=w[1], ec=INK, lw=lw, joinstyle='round', zorder=z))
    v, c = [], []
    for q in loops: v += [*q, q[0]]; c += [Path.MOVETO] + [Path.LINETO] * (len(q) - 1) + [Path.CLOSEPOLY]
    ax.add_patch(PathPatch(Path(v, c), fc=fc, ec=INK, lw=lw, joinstyle='round', zorder=z + .1))
def _tube(ax, pts, color, lw, z):
    """round wire: a smooth line with a darker edge"""
    from matplotlib.path import Path
    from matplotlib.patches import PathPatch
    v, c = [pts[0]], [Path.MOVETO]
    for q in pts[1:]: v += q if isinstance(q, list) else [q]; c += [Path.CURVE3] * 2 if isinstance(q, list) else [Path.LINETO]
    for col, w, k in ((_dark(color), lw + 1.7, 0), (color, lw, .004)): ax.add_patch(PathPatch(Path(v, c), fc='none', ec=col, lw=w, capstyle='round', joinstyle='round', zorder=z + k))
def _dark(color, f=.55):
    from matplotlib.colors import to_rgb
    return tuple(f * q for q in to_rgb(color))
def coil3d(ax, x, w, y0, y1, turns=7, depth=(1.1, .75), color=ORANGE, lw=4, lead=1.4, z=2, reverse=False):
    """winding around a vertical limb of a solid (x = its left edge, w = width) between the heights y0 and y1, with two leads to the left.
    The wire crosses the front, runs along the side in the window, and returns behind the limb; what lies behind the front face is hidden.
    A current entering the upper lead crosses the front to the right and drives flux UP the limb (reverse=True: down).
    Returns the ends of the leads (lower, upper). z must be the z of the solid. Draw flux lines with zorder=z + .15:
    above the front face, below the wires."""
    p = (y1 - y0) / turns; s = -1 if reverse else 1; e = min(.09, .25 * w); dx, dy = depth
    ys = [(y1 - k * p) if s > 0 else (y0 + k * p) for k in range(turns)]                         # where each turn meets the left edge, seen from the front
    for y in ys:
        a, b = (x, y), (x + w, y - .3 * s * p)                                                  # front strand, then the side strand behind the front face
        _tube(ax, [(x + w, b[1]), [(x + w + e, b[1] + .02), (x + w + e + .06 * dx, b[1] + .06 * dy)], (x + w + dx, b[1] + dy - .3 * s * p), [(x + w + dx + e, b[1] + dy - .3 * s * p), (x + w + dx + .4 * e, b[1] + dy - .5 * s * p)]], color, lw, z + .05)
    back = [y - s * p for y in ys]                                                              # where each turn comes back from behind
    for k, y in enumerate(back):
        if k < turns - 1: _tube(ax, [(x + .5 * e, y + .3 * s * p), [(x - 1.5 * e, y + .25 * s * p), (x - e, y + .04 * s * p)], [(x - e, y), (x, y)]], color, lw, z + .05)
    for k, y in enumerate(ys): _tube(ax, [(x - (lead if k == 0 and lead else .3 * e), y), (x, y), (x + w - .3 * e, y - .3 * s * p), [(x + w + .3 * e, y - .3 * s * p), (x + w + .6 * e, y - .3 * s * p + .05 * dy)]], color, lw, z + .2 + .01 * k)
    if lead: _tube(ax, [(x + .3, back[-1]), (x - lead, back[-1])], color, lw, z + .05)            # last lead comes from behind; lead=0: no leads
    q = sorted([ys[0], back[-1]]); return (x - lead, q[0]), (x - lead, q[1])
def cylinder(ax, x0, x1, y, r, squash=.35, fc=STEEL, end=STEEL_TOP, lw=1.6, z=2):
    """horizontal cylinder (shaft, rotor, drum) from x0 to x1 with its axis at y; its right end face is visible"""
    from matplotlib.patches import Ellipse
    ax.add_patch(Ellipse((x0, y), 2 * r * squash, 2 * r, fc=fc, ec=INK, lw=lw, zorder=z)); ax.add_patch(Rectangle((x0, y - r), x1 - x0, 2 * r, fc=fc, ec='none', zorder=z + .1))
    ax.plot([x0, x1], [y + r] * 2, color=INK, lw=lw, zorder=z + .2); ax.plot([x0, x1], [y - r] * 2, color=INK, lw=lw, zorder=z + .2); ax.add_patch(Ellipse((x1, y), 2 * r * squash, 2 * r, fc=end, ec=INK, lw=lw, zorder=z + .3))

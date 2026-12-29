"""Helpers of package A12 (EE463/08 to 11): point-to-point circuit drawing, bipolar transistors, isometric bodies."""
from kit import *
from schemdraw.segments import Segment, SegmentPoly, SegmentCircle

def poly(d, *pts, color=INK, lw=2.2, ls='-', z=1):
    """polyline through the points"""
    e = elm.Element(); e.segments.append(Segment([tuple(map(float, p)) for p in pts], color=color, lw=lw, ls=ls, zorder=z)); d.add(e.at((0, 0)).theta(0))
def area(d, pts, fill, color=None, lw=0, z=0):
    e = elm.Element(); e.segments.append(SegmentPoly([tuple(map(float, p)) for p in pts], fill=fill, color=color or fill, lw=lw, zorder=z)); d.add(e.at((0, 0)).theta(0))
def head(d, a, b, z=.26, color=INK, order=4):
    """filled arrow head at b, coming from a"""
    a, b = np.array(a, float), np.array(b, float); u = (b - a) / np.hypot(*(b - a)); n = np.array([-u[1], u[0]])
    area(d, [b, b - z * u + .42 * z * n, b - z * u - .42 * z * n], color, z=order)
def flow(d, *pts, color=RED, lw=5, z=0, size=.42):
    """thick current path ending in an arrow head"""
    p, q = np.array(pts[-2], float), np.array(pts[-1], float); u = (q - p) / np.hypot(*(q - p))
    poly(d, *pts[:-1], tuple(q - .7 * size * u), color=color, lw=lw, z=z); head(d, p, q, size, color, z)
def T(d, x, y, s, ha='center', va='center', color=INK, size=FS): d.add(elm.Label().at((x, y)).label(s, halign=ha, valign=va, color=color, fontsize=size))
def dot(d, *pts, open=False, color=INK): [d.add(elm.Dot(open=open, radius=.085 if not open else .11).at(p).color(color)) for p in pts]
def two(d, kind, a, b, label='', off=(.45, 0), color=INK, size=FS, scale=None, **kw):
    """two-terminal part from a to b; its name is placed at the middle + off"""
    E = dict(R=elm.Resistor, Z=elm.ResistorIEC, C=elm.Capacitor, CP=elm.Capacitor2, L=elm.Inductor, D=elm.Diode, V=elm.SourceV, AC=elm.SourceSin, SQ=elm.SourceSquare)[kind]
    e = E(**kw).endpoints(a, b).color(color).scale(scale or dict(L=1.35, D=1.2, C=1.25).get(kind, 1)); d.add(e)
    if label: T(d, (a[0] + b[0]) / 2 + off[0], (a[1] + b[1]) / 2 + off[1], label, 'left' if off[0] > 0 else 'right' if off[0] < 0 else 'center', 'center', color, size)
    return e
def gnd(d, x, y, kind='earth', s=.42, color=INK):
    if kind == 'earth':
        for k, w in enumerate((1, .62, .26)): poly(d, (x - s * w, y - .16 * k), (x + s * w, y - .16 * k), color=color)
    else: poly(d, (x - s, y), (x + s, y), (x, y - .75 * s), (x - s, y), color=color)
def bjt(d, xy, kind='npn', h=1.8, label=None, w=.6, color=INK):
    """bipolar transistor, base to the left at xy, collector and emitter on the vertical line x + w. npn: emitter below; pnp: emitter on top.
    Returns b, t, e (bottom) points."""
    x, y = xy; X = x + w
    poly(d, (x, y - .5), (x, y + .5), color=color, lw=4); poly(d, (x, y + .2), (X, y + .55), (X, y + h / 2), color=color); poly(d, (x, y - .2), (X, y - .55), (X, y - h / 2), color=color)
    if kind == 'npn': head(d, (x, y - .2), (X - .03, y - .54), .3, color)
    else: head(d, (X, y + .55), (x + .1, y + .26), .3, color)
    if label: T(d, X + .3, y, label, 'left', color=color)
    return dict(b=(x, y), t=(X, y + h / 2), e=(X, y - h / 2))
def igbt_up(d, xy, h=2, color=INK):
    """IGBT with its emitter on top (current flows upwards), gate to the left"""
    x, y = xy; c = x - .55
    poly(d, (x, y - h / 2), (x, y - .5), (c, y - .16), color=color); poly(d, (c, y + .16), (x, y + .5), (x, y + h / 2), color=color); poly(d, (c, y - .42), (c, y + .42), color=color)
    poly(d, (c - .15, y - .36), (c - .15, y + .36), color=color); poly(d, (c - .15, y + .3), (c - .6, y + .3), color=color); head(d, (c, y + .16), (x - .04, y + .475), .28, color)
def dashed(d, x0, y0, x1, y1, color=GREY, lw=1.8): poly(d, (x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0), color=color, lw=lw, ls='--')
def tri(d, x, y, s=.75, fill='#dbe7f6', inv=False):
    """buffer triangle, input at (x, y), returns its output point"""
    if inv: d.add(elm.Dot(open=True, radius=.12).at((x + .12, y))); x += .24
    area(d, [(x, y + s), (x, y - s), (x + 1.7 * s, y)], fill, INK, 2.2, 1); return (x + 1.7 * s, y)

def blk(d, xy, w, h, text, color=INK, fill='white', fontsize=FS):
    """box with centred text (independent of the direction of the element before it)"""
    x, y = xy; area(d, [(x - w / 2, y - h / 2), (x + w / 2, y - h / 2), (x + w / 2, y + h / 2), (x - w / 2, y + h / 2)], fill, color, 2.2, 1); T(d, x, y, text, color=color, size=fontsize)
def S(d, ipu=.5):
    """the circuit as a figure with a fixed scale (inches per unit), so that text and parts keep their proportion"""
    f = plt.figure(figsize=(46 * ipu, 35 * ipu)); ax = f.add_axes([0, 0, 1, 1]); panel(ax, d, (-6, 40), (-10, 25)); r = f.canvas.get_renderer()
    b = matplotlib.transforms.Bbox.union([a.get_window_extent(r) for a in [*ax.lines, *ax.patches, *ax.texts, *ax.collections]]).transformed(ax.transData.inverted()); m = .15
    ax.set_xlim(b.x0 - m, b.x1 + m); ax.set_ylim(b.y0 - m, b.y1 + m); f.set_size_inches((b.width + 2 * m) * ipu, (b.height + 2 * m) * ipu); return f
def panel(ax, d, x, y):
    """draws a schemdraw circuit into a matplotlib axes that shows the range x, y"""
    d.draw(show=False, canvas=ax); ax.set_aspect('equal'); ax.axis('off'); ax.set_xlim(*x); ax.set_ylim(*y); return ax

# ---------- isometric bodies: u goes up-right (away), v goes down-right (nearer), z goes up ----------
C30, S30 = np.cos(np.pi / 6), .5
def iso(u, v, z, o=(0, 0)): return (o[0] + C30 * (u + v), o[1] + S30 * (u - v) + z)
def cuboid(ax, u, v, z, du, dv, dz, o=(0, 0), fc=STEEL, top=STEEL_TOP, side=STEEL_SIDE, lw=1.3, zo=2):
    P = lambda *p: Polygon([iso(*q, o) for q in p], ec=INK, lw=lw, joinstyle='round', zorder=zo)
    for pts, c in ((((u, v, z), (u, v + dv, z), (u, v + dv, z + dz), (u, v, z + dz)), fc), (((u, v + dv, z), (u + du, v + dv, z), (u + du, v + dv, z + dz), (u, v + dv, z + dz)), side), (((u, v, z + dz), (u, v + dv, z + dz), (u + du, v + dv, z + dz), (u + du, v, z + dz)), top)):
        q = P(*pts); q.set_facecolor(c); ax.add_patch(q)
def heatsink(ax, u, v, z, o=(0, 0), du=1.9, dv=1.9, base=.3, fin=1.05, n=9, zo=3):
    """plate-fin heat sink on a horizontal board, its fins run along u"""
    cuboid(ax, u, v, z, du, dv, base, o, zo=zo); t = .07
    for k in range(n): cuboid(ax, u, v + k * (dv - t) / (n - 1), z + base, du, t, fin, o, zo=zo + .1, lw=1)
def can(ax, u, v, z, r, h, o=(0, 0), hole=.62, fc=STEEL, top=STEEL_TOP, zo=3):
    """upright cylinder"""
    from matplotlib.patches import Ellipse
    x, y = iso(u, v, z, o); a, b = r * 1.2247, r * .7071
    ax.add_patch(Ellipse((x, y), 2 * a, 2 * b, fc=fc, ec=INK, lw=1.4, zorder=zo)); ax.add_patch(Rectangle((x - a, y), 2 * a, h, fc=fc, ec='none', zorder=zo + .1))
    for s in (-1, 1): ax.plot([x + s * a] * 2, [y, y + h], color=INK, lw=1.4, zorder=zo + .2)
    ax.add_patch(Ellipse((x, y + h), 2 * a, 2 * b, fc=top, ec=INK, lw=1.4, zorder=zo + .3))
    if hole: ax.add_patch(Ellipse((x, y + h), 2 * a * hole, 2 * b * hole, fc='white', ec=INK, lw=1.4, zorder=zo + .4))
BOARD = dict(fc='#a9c9ae', top='#dcebdd', side='#8fb596')
def airflow(ax, x, y, s=1.15):
    d, n = np.array([C30, S30]), np.array([-S30, C30]); n = np.array([C30, -S30]); p = np.array([x, y])
    q = [p - .45 * n, p + 1.0 * s * d - .45 * n, p + 1.0 * s * d - .85 * n, p + 1.9 * s * d, p + 1.0 * s * d + .85 * n, p + 1.0 * s * d + .45 * n, p + .45 * n]
    ax.add_patch(Polygon(q, fc=BLUE, ec='none', alpha=.9, zorder=2)); ax.text(x - .1, y - .95, 'Airflow', color=BLUE, ha='center', va='center')
def verdict(ax, x, y, good): ax.text(x, y, 'Good' if good else 'Poor', color=GREEN if good else RED, ha='center', va='center', fontsize=23, fontweight='bold')

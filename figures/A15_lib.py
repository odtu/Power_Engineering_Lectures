"""Helpers of package A15 (inverters): PWM waveforms, spectra, inverter legs, tables. No figures here."""
from kit import *
from matplotlib.patches import ConnectionPatch
TH = np.linspace(0, 2 * np.pi, 2 ** 16, endpoint=False)
VT, VC = r'$v_{\mathrm{tri}}$', r'$v_{\mathrm{control}}$'

# ---------- PWM ----------
def tri(th, mf):
    """triangular carrier, amplitude 1, zero and falling at 0 (gives odd and half-wave symmetry for odd mf)"""
    return -2 / np.pi * np.arcsin(np.sin(mf * th))
def corners(mf, end):
    """few points are enough for the straight lines of the carrier"""
    k = np.arange(0, int(mf * end / np.pi) + 2); x = np.r_[0, (k + .5) * np.pi / mf]; x = np.r_[x[x < end], end]
    return x, tri(x, mf)
def edges(t, s):
    """sampled switching waveform -> polyline with vertical edges"""
    x, y = [t[0]], [s[0]]
    for i in np.flatnonzero(np.diff(s)): x += [(t[i] + t[i + 1]) / 2] * 2; y += [s[i], s[i + 1]]
    return np.array(x + [t[-1]]), np.array(y + [s[-1]])
def harm(s): return 2 * np.abs(np.fft.rfft(s)) / len(s)       # amplitudes, index = harmonic number (s over one period)
def cross(f, a, b, n=40001):
    """zero crossings of f between a and b"""
    x = np.linspace(a, b, n); y = np.sign(f(x)); return [(x[i] + x[i + 1]) / 2 for i in np.flatnonzero(np.diff(y))]
def link(a, ya, b, yb, x, **kw):
    """dashed guide through two axes at the time x"""
    a.figure.add_artist(ConnectionPatch((x, ya), (x, yb), a.transData, b.transData, color=GREY, lw=1.2, ls=(0, (4, 4)), **kw))
def vdim(ax, x, y0, y1, text, side=1, color=INK):
    ax.annotate('', (x, y1), (x, y0), arrowprops=dict(arrowstyle='<|-|>', color=color, lw=1.2, mutation_scale=12, shrinkA=0, shrinkB=0), annotation_clip=False)
    ax.annotate(text, (x, (y0 + y1) / 2), (7 * side, 0), textcoords='offset points', ha='left' if side > 0 else 'right', va='center', color=color, annotation_clip=False)
def inward(ax, x0, x1, y, L, color=INK):
    """narrow interval: arrows from outside"""
    for a, b in ((x0 - L, x0), (x1 + L, x1)): ax.annotate('', (b, y), (a, y), arrowprops=dict(arrowstyle='-|>', color=color, lw=1.2, mutation_scale=12, shrinkA=0, shrinkB=0), annotation_clip=False)
    for x in (x0, x1): ax.plot([x, x], [y - .1, y + .1], color=color, lw=1.2, clip_on=False)
def spectrum(H, hmax, ylabel, names, ytop=1.2, step=.2, w=11, h=4.4, note_=None, tol=.012, xl='Harmonics $h$ of $f_1$', color=BLUE):
    """bars at every harmonic; names = {h: text below the axis}"""
    f, ax = plt.subplots(figsize=(w, h)); ax.spines[['top', 'right']].set_visible(False); ax.grid(axis='y', color=SOFT, lw=1.2); ax.set_axisbelow(True)
    for k in range(1, hmax + 1):
        if H[k] > tol: ax.plot([k, k], [0, H[k]], color=color, lw=4.5, solid_capstyle='butt'); ax.plot(k, H[k], 'o', color=color, ms=6)
    ax.set_xlim(-.6, hmax + 1); ax.set_ylim(0, ytop); ax.set_yticks(np.arange(0, ytop + 1e-9, step)); ax.set_xticks(list(names)); ax.set_xticklabels(names.values()); ax.set_xlabel(xl); ax.set_ylabel(ylabel, rotation=0, ha='right', va='top', y=1.02)
    ax.set_xticks([k for k in range(1, hmax + 1, 2)], minor=True); ax.tick_params(which='minor', length=3)
    if note_: ax.text(.62, .9, note_, transform=ax.transAxes, ha='center', va='center')
    return f, ax

# ---------- circuits ----------
def ln(d, *p, color=INK):
    for a, b in zip(p[:-1], p[1:]): d += elm.Line().at(a).to(b).color(color)
def dot(d, *p, open=False):
    for q in p: d += elm.Dot(open=open).at(q)
def lab(d, xy, t, color=INK, ha='center', va='center', fs=FS): d += elm.Label().at(xy).label(t, color=color, halign=ha, valign=va, fontsize=fs)
def tip(d, a, b, z=.24, color=INK):
    """filled arrow head ending at b, direction a -> b"""
    a, b = np.array(a, float), np.array(b, float); u = (b - a) / np.hypot(*(b - a)); n = np.array([-u[1], u[0]])
    e = elm.Element(); e.segments.append(schemdraw.segments.SegmentPoly([tuple(b), tuple(b - z * u + .42 * z * n), tuple(b - z * u - .42 * z * n)], fill=color, color=color)); d += e.at((0, 0)).theta(0)
def flow(d, a, b, label=None, off=(0, .35), color=RED, ha='center'):
    """free current arrow beside or on a wire"""
    ln(d, a, b, color=color); tip(d, a, b, color=color)
    if label: lab(d, ((a[0] + b[0]) / 2 + off[0], (a[1] + b[1]) / 2 + off[1]), label, color, ha)
def blade(d, x, y0, y1, name=None, dx=-.3, ha='right', color=INK):
    """controlled switch of the Mohan figures between y0 and y1: the arrow shows the current direction it can carry"""
    m = (y0 + y1) / 2; ln(d, (x, y1), (x, m + .5), color=color); ln(d, (x, m - .5), (x, y0), color=color); a, b = (x, m + .5), (x - .55, m - .45); ln(d, a, b, color=color); tip(d, a, b, .3, color)
    if name: lab(d, (x + dx - .45, m + .3), name, ha=ha)
def diode(d, x, y0, y1, name=None, side=1, ha=None, color=INK):
    d += elm.Diode().endpoints((x, y0), (x, y1)).color(color)
    if name: lab(d, (x + side * .42, (y0 + y1) / 2), name, ha=ha or ('left' if side > 0 else 'right'))
def cap(d, a, b): d += elm.Capacitor().endpoints(a, b)
def dclink(d, x, y0, y1, right=None, src=True, o=True, N=False):
    """split dc link: two capacitors with V_d/2 each; right = end of the rails"""
    m = (y0 + y1) / 2; cap(d, (x, y1), (x, m)); cap(d, (x, m), (x, y0)); dot(d, (x, y1), (x, y0)); ln(d, (x - 2.3, y1), (x, y1)); ln(d, (x - 2.3, y0), (x, y0))
    for a, b in ((m, y1), (y0, m)):
        c = (a + b) / 2; lab(d, (x - .45, c + .85), '+', BLUE); lab(d, (x - .75, c), r'$\dfrac{V_d}{2}$', BLUE, fs=16); lab(d, (x - .45, c - .85), '\u2212', BLUE)
    lab(d, (x - 2.2, y1 - .45), '+', BLUE); lab(d, (x - 2.2, m), '$V_d$', BLUE); lab(d, (x - 2.2, y0 + .45), '\u2212', BLUE)
    if o: dot(d, (x, m), open=True); lab(d, (x + .4, m), '$o$')
    if N: dot(d, (x, y0), open=True); lab(d, (x, y0 - .6), '$N$')
def leg(d, x, y0, y1, k, mid=None, dio=1.5):
    """inverter leg: switches at x, diodes at x + dio; k = 'A' gives T_{A+}, D_{A+}, ..."""
    m = (y0 + y1) / 2 if mid is None else mid
    for a, b, s in ((m, y1, '+'), (y0, m, '-')): blade(d, x, a, b, f'$T_{{{k}{s}}}$'); diode(d, x + dio, a, b, f'$D_{{{k}{s}}}$')
    dot(d, (x, y0), (x, y1), (x + dio, y0), (x + dio, y1), (x, m), (x + dio, m)); ln(d, (x, m), (x + dio, m))

def rect(d, xy, w, h, text='', color=INK, fill='white', fs=FS, ls='-'):
    """box with text, xy = centre (kit.block turns with the previous element)"""
    (x, y) = xy; e = elm.Rect(corner1=(x - w / 2, y - h / 2), corner2=(x + w / 2, y + h / 2)).at((0, 0)).theta(0).color(color).linestyle(ls); d += e.fill(fill) if fill else e
    if text: lab(d, xy, text, color, fs=fs)
def ring(d, xy, r, text='', color=INK):
    """circle with text: machines"""
    e = elm.Element(); e.segments.append(schemdraw.segments.SegmentCircle(tuple(xy), r, fill='white', color=color)); d += e.at((0, 0)).theta(0)
    if text: lab(d, xy, text, color)

def wide(d, w):
    """finish a large schemdraw drawing at w inches width, so that its text gets relatively smaller"""
    f = d.draw(show=False).fig; W, H = f.get_size_inches(); f.set_size_inches(w, w * H / W); return f

# ---------- tables ----------
def table(head, rows, widths, rules=(), italic0=False, rh=.52, fs=17, title=None, foot=None, align0='center'):
    """clean table: head = column names, rows = texts, widths in inches, rules = row numbers with a line above"""
    W, n = sum(widths), len(rows); H = rh * (n + 1.25) + (rh * .9 * (1 + foot.count('\n')) if foot else 0)
    f, ax = plt.subplots(figsize=(W, H)); ax.set_xlim(0, W); ax.set_ylim(-H, 0); ax.axis('off'); f.subplots_adjust(0, 0, 1, 1); x = np.r_[0, np.cumsum(widths)]; hh = 1.2 * rh
    ax.add_patch(Rectangle((0, -hh), W, hh, fc=SOFT, ec='none')); ax.plot([0, W], [-hh, -hh], color=INK, lw=1.6)
    def put(j, y, t, **k): ax.text(x[j] + (.15 if j == 0 and align0 == 'left' else widths[j] / 2), y, t, ha=align0 if j == 0 else 'center', va='center', fontsize=fs, **k)
    for j, t in enumerate(head): put(j, -hh / 2, t, fontweight='bold')
    for i, r in enumerate(rows):
        y = -hh - rh * (i + .5)
        if i in rules: ax.plot([0, W], [y + rh / 2] * 2, color=LIGHT, lw=1.3)
        for j, t in enumerate(r): put(j, y, t)
    yb = -hh - rh * n; ax.plot([0, W], [yb, yb], color=INK, lw=1.6)
    if foot: ax.text(.1, yb - .12, foot, va='top', fontsize=fs - 2, color=GREY)
    return f

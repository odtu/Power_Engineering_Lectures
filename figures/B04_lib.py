"""Package B04: the example motor of EE361/16, 17, 18, 26 and parts that several of its figures share."""
from kit import *
from matplotlib.patches import Wedge

# example motor: 200 V, 50 A, 1500 rpm, 9.5 kW converted, separately excited
V, IR, RA, LA = 200., 50., .2, 2e-3
WR = 1500 * 2 * np.pi / 60; E0 = V - IR * RA; K = E0 / WR; TR = K * IR; W0 = V / K; RPM = 60 / (2 * np.pi)
COPPER = '#d98a3d'

def sign(ax, x, y, s, r=.13, color=RED, z=6):
    """conductor seen from its end: s = 1 out of the page (dot), -1 into the page (cross), 0 no current"""
    ax.add_patch(Circle((x, y), r, fc='white', ec=color, lw=1.8, zorder=z)); q = .55 * r
    if s > 0: ax.add_patch(Circle((x, y), .38 * r, fc=color, ec='none', zorder=z + .1))
    if s < 0: [ax.plot([x - q, x + q], [y - k * q, y + k * q], color=color, lw=1.8, zorder=z + .1) for k in (1, -1)]
def ring_pts(r, a0, a1, n=60): a = np.radians(np.linspace(a0, a1, n)); return np.c_[r * np.cos(a), r * np.sin(a)]
def dc_section(ax, c=(0, 0), s=-1, n=16, comm=False, field=True, names=True, yoke=True, coils=True):
    """two-pole machine, N left and S right, field to the right. s = current of the conductors on the left side
    (-1 into the page: anticlockwise torque). Rotor radius 1.7. Returns the positions and signs of the conductors."""
    c = np.array(c, float); P = lambda q: np.asarray(q) + c
    if yoke: ax.add_patch(Wedge(c, 3.55, 0, 360, width=.45, fc=STEEL, ec=INK, lw=1.6, zorder=1))
    for k in (-1, 1):
        shoe = np.r_[ring_pts(1.85, -52, 52), ring_pts(2.3, 40, 25), [(2.3 * np.cos(np.radians(25)), .72), (3.14, .72), (3.14, -.72), (2.3 * np.cos(np.radians(25)), -.72)], ring_pts(2.3, -25, -40)] * (k, 1)
        ax.add_patch(Polygon(P(shoe), fc=STEEL, ec=INK, lw=1.6, joinstyle='round', zorder=2))
        if coils:
            for t in (1, -1):
                ax.add_patch(Rectangle(P((k * 2.62 - .3, t * .98 - .2)), .6, .4, fc=COPPER, ec=INK, lw=1.2, zorder=2.5))
                if field: [sign(ax, *P((k * 2.62 + d, t * .98)), t, r=.11, color='#8a4b10', z=3) for d in (-.15, .15)]
        if names: ax.text(*P((k * 2.12, 0)), 'N' if k < 0 else 'S', ha='center', va='center', fontweight='bold', fontsize=20, zorder=4)
    ax.add_patch(Circle(c, 1.7, fc=STEEL_TOP, ec=INK, lw=1.6, zorder=2)); out = []
    for a in (np.arange(n) + .5) * 2 * np.pi / n:
        x, y = 1.5 * np.cos(a), 1.5 * np.sin(a); q = s if x < 0 else -s; sign(ax, *P((x, y)), q, r=.15); out.append((x, y, q))
    if comm:
        ax.add_patch(Circle(c, .85, fc=COPPER, ec=INK, lw=1.4, zorder=3)); m = n
        for a in np.arange(m) * 2 * np.pi / m: ax.plot(*zip(P((.45 * np.cos(a), .45 * np.sin(a))), P((.85 * np.cos(a), .85 * np.sin(a)))), color='white', lw=1.6, zorder=3.1)
        for t in (1, -1): ax.add_patch(Rectangle(P((-.17, .86 if t > 0 else -1.24)), .34, .38, fc='#555555', ec=INK, lw=1.2, zorder=7))
    ax.add_patch(Circle(c, .45 if comm else .35, fc=STEEL_SIDE, ec=INK, lw=1.4, zorder=3.2)); return out
def turn(ax, c, r, a0, a1, color=INK, lw=2.6, z=8):
    """round arrow from the angle a0 to a1 (degrees)"""
    p = ring_pts(r, a0, a1, 80) + np.array(c); ax.plot(p[:-3, 0], p[:-3, 1], color=color, lw=lw, zorder=z); ax.annotate('', p[-1], p[-6], arrowprops=dict(arrowstyle='-|>', color=color, lw=lw, mutation_scale=20, shrinkA=0, shrinkB=0), zorder=z)
def axes0(ax, x1, y1, xl, yl, x0=0, y0=0, yc=INK, xc=INK):
    """axes through the origin with arrow heads and names"""
    ax.axis('off'); s = dict(arrowstyle='-|>', color=INK, lw=1.5, mutation_scale=16, shrinkA=0, shrinkB=0); ax.annotate('', (x1, 0), (x0, 0), arrowprops=s); ax.annotate('', (0, y1), (0, y0), arrowprops=s)
    ax.annotate(xl, (x1, 0), (0, -8), textcoords='offset points', ha='right', va='top', color=xc); ax.annotate(yl, (0, y1), (-9, 0), textcoords='offset points', ha='right', va='top', color=yc)
def dash(ax, x, y, color=GREY, lw=1.4, z=1): ax.plot(x, y, color=color, lw=lw, ls=(0, (5, 4)), zorder=z)
def chart(rows, w, h, ratios=None, hspace=.16):
    f, axs = plt.subplots(rows, 1, figsize=(w, h), sharex=True, gridspec_kw=dict(hspace=hspace, height_ratios=ratios))
    for a in np.atleast_1d(axs): a.spines[['top', 'right']].set_visible(False); a.grid(color=SOFT, lw=1.2); a.set_axisbelow(True)
    return f, axs
def run(t, v, Tl, J, w=0., i=0., R=RA, L=0., k=K):
    """motor from its two differential equations; v, Tl, R are numbers or functions of (t, w, i). L = 0: current without inductance"""
    g = lambda q, *a: q(*a) if callable(q) else q; W, I = np.zeros_like(t), np.zeros_like(t); h = t[1] - t[0]
    for n, x in enumerate(t):
        r = g(R, x, w, i); u = g(v, x, w, i)
        if L: i = i + h * (u - r * i - k * w) / L
        else: i = (u - k * w) / r
        W[n], I[n] = w, i; w = w + h * (k * i - g(Tl, x, w, i)) / J
    return W, I
def band(ax, x, h, texts, losses, top=4.7, end=None, tip='', start='', y0=1.35, fs=16):
    """flow of power from left to right. x: left edge and the right edges of the losses, h: heights of the band (losses enlarged),
    texts: names between the losses, losses: names below the red arrows"""
    end = end or x[-1] + 2.3; bot = [top - q for q in h]; p = [(x[0], top), (end, top), (end, top + .28), (end + .75, top - h[-1] / 2), (end, bot[-1] - .28), (end, bot[-1])]
    for k in range(len(h) - 1, 0, -1): p += [(x[k], bot[k]), (x[k], bot[k - 1])]
    ax.add_patch(Polygon(p + [(x[0], bot[0])], fc='#dbe4f3', ec=BLUE, lw=1.8, joinstyle='round'))
    for k, t in enumerate(losses, 1):
        w = h[k - 1] - h[k]; a = x[k]; ax.add_patch(Polygon([(a, bot[k]), (a, y0 + .45), (a + .15, y0 + .45), (a - w / 2, y0), (a - w - .15, y0 + .45), (a - w, y0 + .45), (a - w, bot[k - 1])], fc='#f6d5da', ec=RED, lw=1.8, joinstyle='round')); ax.text(a - w / 2, y0 - .15, t, color=RED, ha='center', va='top', fontsize=fs)
    e = [*x, end]
    for k, t in enumerate(texts): ax.text((e[k] + e[k + 1] - (h[k] - h[k + 1] if k < len(h) - 1 else 0)) / 2, top - h[-1] / 2, t, color=BLUE, ha='center', va='center', fontsize=fs + 1)
    ax.text(x[0] - .15, top - h[0] / 2, start, color=BLUE, ha='right', va='center'); ax.text(end + .9, top - h[-1] / 2, tip, color=BLUE, ha='left', va='center')

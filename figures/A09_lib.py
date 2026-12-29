"""Helpers of package A09: circuit and block-diagram symbols on a plain canvas with equal scales (one unit = `u` inches)."""
from kit import *

def cv(x, y, u=.62):
    return canvas((x[1] - x[0]) * u, (y[1] - y[0]) * u, x, y)
def T(ax, x, y, s, color=INK, ha='center', va='center', fs=FS, **k): return ax.text(x, y, s, color=color, ha=ha, va=va, fontsize=fs, zorder=k.pop('zorder', 6), **k)
def W(ax, *p, color=INK, lw=2.2, ls='-', head=False, z=2):
    p = np.array(p, float)
    if head:
        a, b = p[-2], p[-1]; L = np.hypot(*(b - a)); e = b - (b - a) / L * min(.2, L * .5); q = np.vstack([p[:-1], e])
        ax.plot(q[:, 0], q[:, 1], color=color, lw=lw, ls=ls, zorder=z, solid_joinstyle='miter', solid_capstyle='butt'); tip(ax, b, b - a, color, z=z + .1)
    else: ax.plot(p[:, 0], p[:, 1], color=color, lw=lw, ls=ls, zorder=z, solid_joinstyle='miter')
def tip(ax, b, d, color=INK, s=.34, z=3):
    """filled arrow head with its point at b, direction d"""
    d = np.array(d, float); d /= np.hypot(*d); n = np.array([-d[1], d[0]]); b = np.array(b, float)
    ax.add_patch(Polygon([b, b - s * d + .36 * s * n, b - s * d - .36 * s * n], fc=color, ec='none', zorder=z))
def on(ax, x, y, d, label='', color=RED, off=(0, .42), s=.4):
    """current arrow on a wire, centred at (x, y), direction d"""
    d = np.array(d, float) / np.hypot(*d); tip(ax, np.array([x, y]) + d * s / 2, d, color, s, z=5)
    if label: T(ax, x + off[0], y + off[1], label, color)
def dot(ax, *pts, r=.1, color=INK):
    for p in pts: ax.add_patch(Circle(p, r, fc=color, ec='none', zorder=5))
def term(ax, *pts, r=.12, color=INK):
    for p in pts: ax.add_patch(Circle(p, r, fc='white', ec=color, lw=2, zorder=5))
def hop(ax, x, y, r=.2, color=INK):
    """horizontal wire jumping over a vertical one: call with the wire drawn up to x-r and from x+r"""
    ax.add_patch(Arc((x, y), 2 * r, 2 * r, theta1=0, theta2=180, color=color, lw=2.2, zorder=3))
def hw(ax, y, x0, x1, hops=(), color=INK):
    """horizontal wire with jumps at the given x"""
    q = min(x0, x1); r = .2
    for h in sorted(hops): W(ax, (q, y), (h - r, y), color=color); hop(ax, h, y, r, color); q = h + r
    W(ax, (q, y), (max(x0, x1), y), color=color)
def bx(ax, x, y, w, h, s='', color=INK, fill='white', fs=FS):
    """box centred at x, y"""
    ax.add_patch(Rectangle((x - w / 2, y - h / 2), w, h, fc=fill, ec=color, lw=2, zorder=3)); T(ax, x, y, s, color, fs=fs)
def sj(ax, x, y, r=.42): ax.add_patch(Circle((x, y), r, fc='white', ec=INK, lw=2, zorder=3)); T(ax, x, y, r'$\Sigma$', fs=16)
def el(ax, a, b, kind, s=1.0, color=INK, gate=1, fill=None):
    """two-terminal element between a and b: R L C D (conducts from a to b) SCR (the same, gate side +1 = left of the direction a->b) V (sine source)"""
    a, b = np.array(a, float), np.array(b, float); L = np.hypot(*(b - a)); d = (b - a) / L; n = np.array([-d[1], d[0]]); m = (a + b) / 2
    P = lambda u, v: m + u * s * d + v * s * n
    def ln(pts): q = np.array([P(*p) for p in pts]); ax.plot(q[:, 0], q[:, 1], color=color, lw=2.2, zorder=3, solid_joinstyle='miter')
    def lead(k): W(ax, a, P(-k, 0), color=color, z=3.1); W(ax, P(k, 0), b, color=color, z=3.1)
    if kind == 'R':
        lead(.6); ln([(-.6, 0), (-.5, .22), (-.3, -.22), (-.1, .22), (.1, -.22), (.3, .22), (.5, -.22), (.6, 0)])
    elif kind == 'L':
        lead(.8); t = np.linspace(0, np.pi, 24); ln([(-.8 + .4 * k + .2 - .2 * np.cos(q), .27 * np.sin(q)) for k in range(4) for q in t])
    elif kind == 'C': lead(.12); ln([(-.12, -.48), (-.12, .48)]); ln([(.12, -.48), (.12, .48)])
    elif kind in ('D', 'SCR'):
        lead(.26); ax.add_patch(Polygon([P(-.26, .3), P(-.26, -.3), P(.26, 0)], fc=(color if kind == 'D' else 'white') if fill is None else fill, ec=color, lw=2, zorder=3)); ln([(.26, .32), (.26, -.32)])
        if kind == 'SCR': ln([(.26, 0), (.5, .3 * gate), (.5, .55 * gate)])
    elif kind == 'V':
        lead(.48); ax.add_patch(Circle(m, .48 * s, fc='white', ec=color, lw=2.2, zorder=3)); t = np.linspace(-1, 1, 40); ax.plot(m[0] + .28 * s * t, m[1] + .15 * s * np.sin(np.pi * t), color=color, lw=2, zorder=4)
def sw(ax, a, b, s=.42, side=-1):
    """ideal switch, open, from a (hinge) to b"""
    a, b = np.array(a, float), np.array(b, float); L = np.hypot(*(b - a)); d = (b - a) / L; n = np.array([-d[1], d[0]]) * side; m = (a + b) / 2; W(ax, a, m - .45 * d, z=3.1); W(ax, m + .45 * d, b, z=3.1); W(ax, m - .45 * d, m + .4 * d + s * n, z=3.1)
def pms(ax, p, m, label='', color=BLUE, dx=0):
    T(ax, *p, '+', color); T(ax, *m, '\u2212', color)
    if label: T(ax, (p[0] + m[0]) / 2 + dx, (p[1] + m[1]) / 2, label, color)
def motor(ax, x, y, r=1, s='Induction\nmotor', fs=FS, fc='white'): ax.add_patch(Circle((x, y), r, fc=fc, ec=INK, lw=2.2, zorder=3)); T(ax, x, y, s, fs=fs)
def ticks(ax, d, y=0, below=True, fs=FS):
    for x, t in d.items(): ax.annotate(t, (x, y), (0, -5 if below else 5), textcoords='offset points', ha='center', va='top' if below else 'bottom', fontsize=fs)
def guide(ax, x, y0, y1, **k): ax.plot([x, x], [y0, y1], color=GREY, lw=1.1, ls=(0, (4, 4)), zorder=0, **k)

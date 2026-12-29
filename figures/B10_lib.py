"""Helpers of package B10 (second pass over EE463/01-05)."""
from A10_kit import *
PI = np.pi
def bare(*axs):
    for a in axs: a.spines[:].set_visible(False); a.set_xticks([]); a.set_yticks([]); a.tick_params(length=0)
def open_axes(*axs, grid=True):
    for a in axs:
        a.spines[['top', 'right']].set_visible(False); a.set_axisbelow(True)
        if grid: a.grid(color=SOFT, lw=1.2)
def dash(ax, xs, ys, color=GREY, lw=1.3, z=0): ax.plot(xs, ys, color=color, lw=lw, ls=(0, (5, 4)), zorder=z)
def below(ax, x, s, dy=-6, **kw): ax.annotate(s, (x, 0), (0, dy), textcoords='offset points', ha='center', va='top', annotation_clip=False, **kw)
def sw(d, a, b, on=True, color=INK, up=1, lw=3):
    """ideal switch between two points of a straight wire; the open blade swings to the side `up`"""
    a, b = np.array(a, float), np.array(b, float); n = np.hypot(*(b - a)); u = (b - a) / n; v = np.array([-u[1], u[0]]) * up; m = (a + b) / 2; p, q = m - .62 * u, m + .62 * u
    W(d, a, p); W(d, q, b); W(d, p, q if on else p + 1.12 * u + .62 * v, color=color, lw=lw); odot(d, p, q)
def cross(d, xy, r=.32, color=RED):
    x, y = xy; W(d, (x - r, y - r), (x + r, y + r), color=color, lw=4); W(d, (x - r, y + r), (x + r, y - r), color=color, lw=4)
def tick(d, xy, r=.34, color=GREEN):
    x, y = xy; W(d, (x - r, y), (x - .25 * r, y - .75 * r), (x + 1.1 * r, y + .9 * r), color=color, lw=4)
def cellv(d, a, b, w=.5):
    """DC source (one battery cell) on the vertical wire from a (+, top) to b"""
    bat(d, a, b, w=w)
def coilv(d, a, b, loops=4, r=.24, color=INK):
    """coil in a vertical wire, bumps to the right"""
    (x, y0), (_, y1) = a, b; m = (y0 + y1) / 2 + loops * r; k = np.linspace(np.pi / 2, -np.pi / 2, 16)
    W(d, a, *[(x + 1.25 * r * np.cos(q), m - (2 * i + 1) * r + r * np.sin(q)) for i in range(loops) for q in k], b, color=color)
def bridge(d, h=7.2, xs=(3.4, 5.2), ya=4.3, yb=2.3, xsrc=0, names=('$D_1$', '$D_3$', '$D_4$', '$D_2$'), Ls=True, right=8.6, on=''):
    """single-phase bridge as in A10_2; the diodes whose index (0123 = D1 D3 D4 D2) is in `on` get a green background"""
    a, b = xs; W(d, (a, h), (right, h)); W(d, (a, 0), (right, 0))
    for k, (x, y) in enumerate(((a, h - 1.4), (b, h - 1.4), (a, 1.2), (b, 1.2))):
        if str(k) in on: seg(d, SegC((x, y), .55, fill='#cfe6d0', color='#cfe6d0', lw=.5, zorder=-3))
    for x, y in ((a, ya), (b, yb)): D(d, (x, h - 2.4), (x, h - .4)); W(d, (x, h - .5), (x, h)); D(d, (x, .4), (x, 2)); W(d, (x, 0), (x, .5)); W(d, (x, 1.9), (x, h - 2.3))
    hopx(d, (xsrc, yb), (b, yb), [a]); W(d, (xsrc, yb), (xsrc, ya), (xsrc + .5, ya)); m = (ya + yb) / 2; ac(d, (xsrc, m)); T(d, (xsrc - .75, m), '$v_s$', BLUE, 'right'); T(d, (xsrc - .55, m + .7), '+', BLUE); T(d, (xsrc - .55, m - .7), '\u2212', BLUE)
    if Ls: L(d, (xsrc + .4, ya), (a - .4, ya)); W(d, (a - .5, ya), (a, ya)); T(d, ((xsrc + a) / 2, ya + .55), '$L_s$')
    else: W(d, (xsrc, ya), (a, ya))
    c = (xsrc + a) / 2; AR(d, (c - .6, ya - .35), (c + .6, ya - .35), color=RED); T(d, (c, ya - .75), '$i_s$', RED); dot(d, (b, h), (b, 0), (a, ya), (b, yb))
    for s, x, y in zip(names, (a, b, a, b), (h - 1.4, h - 1.4, 1.2, 1.2)): T(d, (x - .5, y), s, ha='right')
def cap_rect(R=100, C=470e-6, Lg=.5e-3, V=230, f=50, n=4000, cycles=400):
    """single-phase bridge with capacitor and resistor, line inductance Lg; one half period in steady state: th, i, v"""
    dt = .5 / f / n; i, v = 0., .95 * V * 2 ** .5; I, U = np.zeros(n), np.zeros(n); s = V * 2 ** .5 * np.sin(PI * (np.arange(n) + 1) / n)
    for c in range(cycles):
        i0, v0 = i, v
        for k in range(n): i = max(0., i + dt * (s[k] - v) / Lg); v += dt * (i - v / R) / C; I[k] = i; U[k] = v
        if c > 3 and abs(i - i0) < 1e-4 and abs(v - v0) < 1e-3: break
    return PI * (np.arange(n) + 1) / n, I, U
def odd(x): return np.r_[x, -x]
def har(i, h):
    n = len(i); th = 2 * PI * (np.arange(n) + 1) / n; return 2 * np.mean(i * np.exp(-1j * h * th))
def quality(i):
    """THD, DPF, PF, RMS of a full period of current against sin(theta)"""
    c = har(i, 1); I1 = abs(c) / 2 ** .5; r = np.mean(i ** 2) ** .5; dpf = np.cos(np.angle(c * 1j)); return dict(thd=(max(0, r * r - I1 * I1)) ** .5 / I1, dpf=dpf, pf=I1 / r * dpf, rms=r, i1=I1)

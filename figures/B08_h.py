"""helpers of the B08 figures (motors and dc drives): the example motor and its dynamic model"""
from A08_h import *
DASH = (0, (5, 4))
# example motor: 15 kW, 400 V, 50 Hz, 4 poles; values per phase of the equivalent star
R1, R2, X, XM, V1, WS = .3, .25, 1.6, 25., 400 / np.sqrt(3), 50 * np.pi
def ss(n, V=V1, f=1., r2=R2, r1=R1, xm=XM):
    """steady state at the rotor speed n (n = 1: 1500 rpm); returns torque, stator current. f in per unit of 50 Hz"""
    s = (f - np.asarray(n, float)) / f; s = np.where(np.abs(s) < 1e-7, 1e-7, s); zr = r2 / s + 1j * f * X / 2; zm = 1j * f * xm; zp = zr * zm / (zr + zm); I = V / (r1 + 1j * f * X / 2 + zp); Ir = I * zm / (zr + zm)
    return 3 * np.abs(Ir) ** 2 * r2 / s / (WS * f), np.abs(I)
TN = 15000 / (WS * .97); SN = None
def rated():
    from scipy.optimize import brentq
    n = brentq(lambda n: float(ss(n)[0]) - TN, .9, .9999); return n, float(ss(n)[1])
def style(ax, xl='', yl='', yc=INK, grid=True):
    ax.spines[['top', 'right']].set_visible(False)
    if grid: ax.grid(color=SOFT, lw=1.2); ax.set_axisbelow(True)
    ax.set_xlabel(xl); ax.set_ylabel(yl, color=yc)
def tx(ax, x, y, s, c=INK, ha='center', va='center', **k): ax.text(x, y, s, color=c, ha=ha, va=va, **k)
def res(ax, a, b, color=INK, n=6, h=.16, lw=2.2):
    """zigzag resistor on a canvas from a to b, with its leads"""
    a, b = np.array(a, float), np.array(b, float); l = np.hypot(*(b - a)); u = (b - a) / l; m = np.array((-u[1], u[0])); s = np.linspace(-.5, .5, 2 * n + 1); w = min(1.3, .7 * l); p = [a, (a + b) / 2 - w / 2 * u] + [(a + b) / 2 + w * (q + .25 / n) * u + (h if k % 2 else -h) * m for k, q in enumerate(s[:-1])] + [(a + b) / 2 + w / 2 * u, b]
    p = np.array(p); ax.plot(p[:, 0], p[:, 1], color=color, lw=lw, solid_joinstyle='round')
def lc(ax, a, b, color=INK, n=4, h=.24, lw=2.4, w=None):
    """coil on a canvas from a to b, bumps to the left of the direction"""
    a, b = np.array(a, float), np.array(b, float); l = np.hypot(*(b - a)); u = (b - a) / l; m = np.array((-u[1], u[0])); w = w or min(1.5, .75 * l); t = np.linspace(0, n * np.pi, 160); q = (a + b) / 2 + (t[:, None] / (n * np.pi) - .5) * w * u + h * np.abs(np.sin(t))[:, None] * m; p = np.vstack([a, q, b]); ax.plot(p[:, 0], p[:, 1], color=color, lw=lw, solid_joinstyle='round')
def src(ax, x, y, r=.42, s='~', color=INK):
    ax.add_patch(Circle((x, y), r, fc='white', ec=color, lw=2.2, zorder=4))
    if s == '~': t = np.linspace(-1, 1, 50); ax.plot(x + .62 * r * t, y - .32 * r * np.sin(-np.pi * t), color=color, lw=2, zorder=5)
    else: ax.text(x, y, s, ha='center', va='center', color=color, zorder=5)

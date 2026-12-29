"""Helpers of package B16 (no figures here): small additions to A16_h, solutions of the thyristor bridge and of the resonant circuits."""
from kit import *
from A16_h import *
from scipy.optimize import brentq
pi = np.pi; DEG = pi / 180; R2 = np.sqrt(2); DASH = (0, (5, 4)); THIN = dict(lw=1.5, alpha=.7)

def ac_side(d, y1, y0, xl=-3.4, Ls=False, name='$v_s$'):
    H = 3.2; yb = y1 - H; vsrc(d, (xl, yb), (xl, y1), name, sine=True); W(d, (xl, yb), (-1.55, yb), (-1.55, y0)) if abs(yb - y0) > .05 else None
    if Ls: E(d, elm.Inductor2, (xl, y1), (0, y1)); T(d, (xl / 2, y1 + .6), '$L_s$')
    else: W(d, (xl, y1), (0, y1))
def bridge(d, names=('$T_1$', '$T_3$', '$T_4$', '$T_2$'), cols=(INK,) * 4, h=3.1, w=2.8, lab=-.6, g=.65, xl=-3.4, **k):
    """single-phase thyristor bridge, thyristors coloured one by one: upper left, upper right, lower left, lower right"""
    y1, y0 = h + g, h - g
    for x, ym, lo, up in ((0, y1, 2, 0), (w, y0, 3, 1)):
        W(d, (x, h - 1.0), (x, h + 1.0))
        for a, b, j in ((0, h - 1.0, lo), (h + 1.0, 2 * h, up)):
            d += elm.SCR().endpoints((x, a), (x, b)).color(cols[j]); T(d, (x + lab, (a + b) / 2), names[j], cols[j], ha='right' if lab < 0 else 'left')
    ac_side(d, y1, y0, xl, **k); hop(d, -1.55, w, y0, [0]); dot(d, (0, y1), (w, y0), (w, 0), (w, 2 * h)); W(d, (0, 0), (w, 0)); W(d, (0, 2 * h), (w, 2 * h)); return 2 * h

def ticks(ax, xs, y=0, dy=-.12, **kw):
    """names at positions of a time axis: {x: name}"""
    for x, n in xs.items(): lab(ax, x, y + dy, n, va='top', **kw)
def dots(ax, x0, x1, y, color=GREY): ax.plot([x0, x1], [y, y], color=color, lw=1.4, ls=DASH, zorder=1)
def chart(ax, xl='', yl='', color=INK):
    ax.spines[['top', 'right']].set_visible(False); ax.grid(color=SOFT, lw=1.2); ax.set_axisbelow(True); ax.set_xlabel(xl); ax.set_ylabel(yl, color=color)
def thybox(ax, x, y, s=1.0, color=INK):
    """converter box with a thyristor symbol, centre (x, y), side s"""
    ax.add_patch(Rectangle((x - s / 2, y - s / 2), s, s, fc='white', ec=color, lw=2.2, zorder=3)); k = .2 * s; z = dict(color=color, lw=2.2, zorder=4)
    ax.plot([x, x], [y - .4 * s, y - k], **z); ax.plot([x, x], [y + k, y + .4 * s], **z); ax.add_patch(Polygon([(x - k, y - k), (x + k, y - k), (x, y + k)], fc=color, ec=color, zorder=4)); ax.plot([x - k, x + k], [y + k, y + k], **z); ax.plot([x + .02 * s, x + .3 * s], [y + k, y + .36 * s], **{**z, 'lw': 1.8})
def acsrc(ax, x, y, r=.38, color=INK):
    ax.add_patch(Circle((x, y), r, fc='white', ec=color, lw=2.2, zorder=3)); t = np.linspace(-1, 1, 60); ax.plot(x + .6 * r * t, y + .38 * r * np.sin(pi * t), color=color, lw=2, zorder=4)

# resonant switch converters, normalised: v in V_s, i in V_s/Z_0, time in 1/w0, x = I_o Z_0 / V_s
def zcs(x):
    """times and functions of one pulse: t1, t2, t3, iL(t), vC(t)"""
    t1 = x; t2 = t1 + pi + np.arcsin(x); v2 = 1 - np.cos(t2 - t1); t3 = t2 + v2 / x
    i = lambda t: np.where(t < 0, 0, np.where(t < t1, t, np.where(t < t2, x + np.sin(t - t1), 0)))
    v = lambda t: np.where((t < t1) | (t > t3), 0, np.where(t < t2, 1 - np.cos(t - t1), v2 - x * (t - t2))); return t1, t2, t3, i, v
def zvs(x):
    """t1, t2, t3, iL(t), vC(t), vx(t)"""
    t1 = 1 / x; t2 = t1 + pi + np.arcsin(1 / x); i2 = x * np.cos(t2 - t1); t3 = t2 + x - i2
    v = lambda t: np.where(t < 0, 0, np.where(t < t1, x * t, np.where(t < t2, 1 + x * np.sin(t - t1), 0)))
    i = lambda t: np.where(t < t1, x, np.where(t < t2, x * np.cos(t - t1), np.where(t < t3, i2 + t - t2, x)))
    vx = lambda t: np.where(t < 0, 1, np.where(t < t1, 1 - t / t1, np.where(t < t3, 0, 1))); return t1, t2, t3, i, v, vx

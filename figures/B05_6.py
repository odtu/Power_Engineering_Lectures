from kit import *
from matplotlib.patches import Ellipse
# EE462/02: mechanical systems, first part
def _ts(a, xl, yl, c=INK): a.spines[['top', 'right']].set_visible(False); a.grid(color=SOFT); a.set_axisbelow(True); a.set_xlabel(xl); a.set_ylabel(yl, color=c)
def _draw(ax, x, y): ax.set_xlim(*x); ax.set_ylim(*y); ax.set_aspect('equal'); ax.axis('off')
def _rot(ax, x, y, r, up, c, text, dx, q=.38, z=6):
    """curved arrow around a horizontal shaft, on its visible side"""
    t = np.linspace(-62, 62, 40) if up else np.linspace(62, -62, 40); px, py = x - q * r * np.cos(np.radians(t)), y + r * np.sin(np.radians(t)); ax.plot(px[:-3], py[:-3], color=c, lw=2.8, zorder=z); ax.annotate('', (px[-1], py[-1]), (px[-5], py[-5]), arrowprops=dict(arrowstyle='-|>', color=c, lw=2.4, mutation_scale=19, shrinkA=0, shrinkB=0), zorder=z); ax.text(x + dx, y + r + .55, text, color=c, ha='center', va='center', fontsize=21, zorder=z)

@fig('EE462/B05_linear')
def linear():
    """mass with driving and load force, and the speed that follows"""
    f = plt.figure(figsize=(8.6, 8.6)); g = f.add_gridspec(3, 1, height_ratios=[1.25, 1, 1], hspace=.28); ax = f.add_subplot(g[0]); _draw(ax, (0, 14), (0, 4.6)); ax.plot([.5, 13.5], [.55, .55], color=INK, lw=2)
    solid(ax, [(4.4, .95), (8.8, .95), (8.8, 2.9), (4.4, 2.9)], depth=(.9, .6)); [ax.add_patch(Circle((x, .95), .4, fc=GREY, ec=INK, lw=1.6, zorder=4)) for x in (5.4, 7.8)]; ax.text(6.6, 1.95, '$m$ = 1500 kg', ha='center', va='center', zorder=6)
    for a, b, c, n, x in (((9.75, 2), (12.2, 2), RED, '$f_{elec}$', 11), ((4.35, 2), (2.6, 2), BLUE, '$f_{mech}$', 3.4)): ax.annotate('', b, a, arrowprops=dict(arrowstyle='-|>', color=c, lw=3.2, mutation_scale=24, shrinkA=0, shrinkB=0), zorder=6); ax.text(x, 2.6, n, color=c, ha='center', va='center', fontsize=22)
    ax.annotate('', (8, 4.1), (5.6, 4.1), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.8, mutation_scale=18)); ax.text(8.3, 4.1, '$u$', ha='left', va='center', fontsize=22)
    t = np.linspace(0, 30, 3001); fe = np.where(t < 10, 4, np.where(t < 20, 1, -2.)); u = np.concatenate([[0], np.cumsum((fe[:-1] - 1) * 1e3 / 1500 * .01)]); print('u', u.max(), u[-1], 'W kJ', .75 * u.max()**2)
    a = f.add_subplot(g[1]); b = f.add_subplot(g[2], sharex=a); a.plot(t, fe, color=RED); a.plot(t, 0 * t + 1, color=BLUE, ls=(0, (6, 3))); b.plot(t, u, color=INK); _ts(a, '', 'force (kN)'); _ts(b, 'Time (s)', '$u$ (m/s)'); a.tick_params(labelbottom=False); a.set_xlim(0, 30); a.set_ylim(-3, 5); b.set_ylim(0, 24)
    a.text(5, 4.15, '$f_{elec}$', color=RED, ha='center', va='bottom'); a.text(29.7, 1.15, '$f_{mech}$', color=BLUE, ha='right', va='bottom'); b.text(15, 21, 'equal forces: constant speed', ha='center', va='bottom', fontsize=16); return f

@fig('EE462/B05_rotational')
def rotational():
    """rotor with two torques, and the run-up with a constant torque difference"""
    f = plt.figure(figsize=(8.6, 8.6)); g = f.add_gridspec(3, 1, height_ratios=[1.45, 1, 1], hspace=.28); ax = f.add_subplot(g[0]); _draw(ax, (0, 14), (0, 5.4)); y = 2.4; cylinder(ax, 1.6, 4.4, y, .42, z=1); cylinder(ax, 4.4, 8.6, y, 1.7, z=2); cylinder(ax, 8.6, 11.8, y, .42, z=3); ax.text(6.1, y, '$J$', ha='center', va='center', fontsize=26, zorder=6)
    _rot(ax, 2.9, y, 1.1, True, RED, '$T_{elec}$', -.2); _rot(ax, 10.9, y, 1.1, False, BLUE, '$T_{mech}$', -.1); _rot(ax, 7.5, y, 2.05, True, INK, '$\\omega$', -.6, q=.3)
    J, Te, Tm = .1, 30, 10; t = np.linspace(0, 1.6, 1601); t1 = J * 157 / (Te - Tm); w = np.minimum((Te - Tm) / J * t, 157); a = f.add_subplot(g[1]); b = f.add_subplot(g[2], sharex=a); print('t', t1); a.plot(t, np.where(t < t1, Te, Tm), color=RED); a.plot(t, 0 * t + Tm, color=BLUE, ls=(0, (6, 3))); k = t < t1; shade(a, t[k], 0 * t[k] + Te, Tm, color=RED); b.plot(t, w)
    b.lines[0].set_color(INK); _ts(a, '', 'torque (N·m)'); _ts(b, 'Time (s)', '$\\omega$ (rad/s)'); a.tick_params(labelbottom=False); a.set_xlim(0, 1.6); a.set_ylim(0, 38); b.set_ylim(0, 185); a.text(t1 / 2, 20, 'accelerates $J$', color=RED, ha='center', va='center'); a.text(1.58, 11, '$T_{mech}$', color=BLUE, ha='right', va='bottom'); a.text(t1 + .03, 30, '$T_{elec}$', color=RED, va='center'); note(b, f'{t1:.2f} s', (t1, 157), (t1 + .22, 100)); return f

def im(n, ns=1500., Tm=69., sk=.2): s = np.maximum(1 - n / ns, 1e-9); return 2 * Tm / (s / sk + sk / s)

@fig('EE462/B05_runup')
def runup():
    """run-up of a 4 kW induction motor with a fan, integrated"""
    J, k = .08, 24 / (1440**2); T = 0; n = 0.; h = 1e-4; ts, ns = [0], [0.]
    while T < 1.2: n += h * (im(n) - k * n * n) / J * 60 / 2 / np.pi; T += h; ts.append(T); ns.append(n)
    ts, ns = np.array(ts), np.array(ns); w = ns[-1] * .99; t9 = ts[np.argmax(ns >= w)]; print('end', ns[-1], 'T', im(ns[-1]), 't99', t9); x = np.linspace(0, w, 400); acc = im(x) - k * x * x; mean = np.trapz(1 / acc, x)
    print('integral check', J * mean * 2 * np.pi / 60, 'peak', im(1200), 'start', im(0)); f, (a, b) = plt.subplots(2, 1, figsize=(8, 8), gridspec_kw=dict(hspace=.42, height_ratios=[1.3, 1])); x = np.linspace(0, 1500, 1500); a.plot(x, im(x), color=RED); a.plot(x, k * x * x, color=BLUE); m = im(x) > k * x * x; shade(a, x[m], im(x)[m], k * x[m]**2, color=RED)
    _ts(a, 'Speed (rpm)', 'torque (N·m)'); _ts(b, 'Time (s)', 'speed (rpm)'); b.plot(ts, ns, color=INK); a.set_xlim(0, 1550); a.set_ylim(0, 78); b.set_xlim(0, 1); b.set_ylim(0, 1650); a.text(560, 48, '$T_{elec}$', color=RED, ha='center'); a.text(400, 7, '$T_{mech}$ (fan)', color=BLUE, ha='center'); a.text(860, 24, '$J\\,d\\omega/dt$', color=INK, ha='center', va='center', fontsize=20); note(b, f'99 % after {t9:.2f} s', (t9, w), (t9 + .18, 1000)); return f

@fig('EE462/B05_flywheel')
def flywheel():
    """one-cylinder four-stroke engine: torque over the crank angle and speed with a small and a large flywheel"""
    th = np.linspace(0, 4 * np.pi, 7201); T = np.where(th < np.pi, 260 * np.sin(th) * np.exp(-th / 1.3), 0.); c = th > 3 * np.pi; T[c] = -45 * np.sin(th[c] - 3 * np.pi) * np.exp((th[c] - 4 * np.pi) / 1.3); m = np.trapz(T, th) / (4 * np.pi); W = np.concatenate([[0], np.cumsum((T[1:] + T[:-1]) / 2 - m) * (th[1] - th[0])]); w0 = 1000 * 2 * np.pi / 60; print('mean', m, 'dW', np.ptp(W))
    f, (a, b) = plt.subplots(2, 1, figsize=(8, 7.4), sharex=True, gridspec_kw=dict(hspace=.16)); x = np.degrees(th); x2 = np.concatenate([x, x[1:] + 720]); r = lambda q: np.concatenate([q, q[1:]]); a.plot(x2, r(T), color=RED); a.axhline(m, color=BLUE, ls=(0, (6, 3))); k = x <= 720; shade(a, x, np.maximum(T, m), m, color=RED)
    for J, col, n in ((.1, ORANGE, '$J$ = 0.1 kg·m²'), (.5, INK, '$J$ = 0.5 kg·m²')): w = np.sqrt(w0**2 + 2 * (W - W.mean()) / J); print(J, np.ptp(w) * 30 / np.pi, 'approx', np.ptp(W) / J / w0 * 30 / np.pi); b.plot(x2, r(w) * 30 / np.pi, color=col, label=n)
    _ts(a, '', 'torque (N·m)'); _ts(b, 'Crank angle (degrees)', 'speed (rpm)'); a.set_xlim(0, 1440); a.set_xticks(range(0, 1441, 360)); a.set_ylim(-32, 135); a.text(400, m + 4, 'load torque', color=BLUE, va='bottom'); a.text(230, 80, 'power stroke', color=RED); b.legend(frameon=False, fontsize=16, ncol=2, loc='upper right'); lo, hi = b.get_ylim(); b.set_ylim(lo, hi + .28 * (hi - lo)); return f

@fig('EE462/B05_cylinder')
def cyl():
    """cylinder cut into thin tubes"""
    f, ax = canvas(9, 6.6, (0, 12), (0, 8.8)); y, r, q = 4.6, 3.1, .55; x0, x1 = 2.6, 8.2; cylinder(ax, x0, x1, y, r, squash=q); a, b = .56, .72; end = Ellipse((x1, y), 2 * r * q, 2 * r, fc='none', ec='none'); ax.add_patch(end)
    for k, c in ((b, ORANGE), (a, STEEL_TOP)): ax.add_patch(Ellipse((x1, y), 2 * r * k * q, 2 * r * k, fc=c, ec=INK, lw=1.4, zorder=3))
    ax.annotate('', (x1 + r * q * np.cos(-.9), y + r * np.sin(-.9)), (x1, y), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.8, mutation_scale=15, shrinkA=0, shrinkB=0), zorder=5); ax.text(x1 + 1.45, y - 2.95, '$R$', ha='center', va='center', fontsize=24); ax.annotate('', (x1, y + r * a), (x1, y), arrowprops=dict(arrowstyle='-|>', color=RED, lw=2, mutation_scale=15, shrinkA=0, shrinkB=0), zorder=5); ax.text(x1 - .32, y + .8, '$r$', color=RED, ha='center', va='center', fontsize=24, zorder=5)
    ax.annotate('$dr$', (x1 + .1, y + r * (a + b) / 2), (x1 + 2.4, y + 2.9), color=RED, fontsize=24, ha='center', va='center', arrowprops=dict(arrowstyle='-', color=RED, lw=1.4), zorder=6); ax.add_patch(Circle((x1, y), .08, fc=INK, zorder=6)); ax.annotate('', (x1, .8), (x0, .8), arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=1.4, mutation_scale=13, shrinkA=0, shrinkB=0)); ax.text((x0 + x1) / 2, .35, '$L$', ha='center', va='center', fontsize=24); ax.plot([x0, x0], [.6, y - r], color=GREY, lw=1); ax.plot([x1, x1], [.6, y - r], color=GREY, lw=1)
    ax.text(3.6, y + .2, 'mass of the tube\n$\\rho\\;2\\pi r L\\;dr$', ha='center', va='center', fontsize=20, zorder=6); ax.set_xlim(.6, 11.4); return f

@fig('EE462/B05_modes')
def modes():
    """first three bending modes of a clamped beam, from the frequency equation cosh x cos x = -1"""
    from scipy.optimize import brentq
    f, axs = plt.subplots(3, 1, figsize=(8, 7), gridspec_kw=dict(hspace=.25)); x = np.linspace(0, 1, 400); bs = [brentq(lambda q: np.cos(q) + 1 / np.cosh(q), *r) for r in ((1.5, 2.2), (4, 5), (7, 8.5))]
    for a, b, n in zip(axs, bs, ('First mode', 'Second mode', 'Third mode')):
        s = (np.cosh(b) + np.cos(b)) / (np.sinh(b) + np.sin(b)); y = np.cosh(b * x) - np.cos(b * x) - s * (np.sinh(b * x) - np.sin(b * x)); y /= abs(y).max(); a.axis('off'); [a.plot(x, k * y, color=c, lw=5 if k == 1 else 2, ls=ls) for k, c, ls in ((-1, LIGHT, '-'), (1, BLUE, '-'))]; a.plot([0, 1], [0, 0], color=GREY, lw=1.2, ls=(0, (5, 4))); a.add_patch(Rectangle((-.05, -1), .05, 2, fc=STEEL, ec=INK, hatch='//')); z = [x[i] for i in range(20, 399) if y[i] * y[i + 1] < 0]; a.plot(z, [0] * len(z), 'o', color=RED, ms=11, zorder=5); print(n, b, (b / bs[0])**2, z)
        a.text(1.06, 0, f'{n}\n$f$ = {(b/bs[0])**2:.1f} $f_1$' if n[0] != 'F' else 'First mode\n$f_1$', ha='left', va='center'); a.set_xlim(-.06, 1.42); a.set_ylim(-1.15, 1.15)
        if n[0] == 'S': a.annotate('node', (z[0], 0), (z[0], .85), color=RED, ha='center', arrowprops=dict(arrowstyle='-', color=RED, lw=1.1))
    return f

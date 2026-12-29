from kit import *
from matplotlib.patches import Ellipse
# EE462/02: mechanical systems, second part
def _ts(a, xl, yl, c=INK): a.spines[['top', 'right']].set_visible(False); a.grid(color=SOFT); a.set_axisbelow(True); a.set_xlabel(xl); a.set_ylabel(yl, color=c)
def _ar(ax, a, b, c=INK, lw=2.6, s=20, z=7, st='-|>'): ax.annotate('', b, a, arrowprops=dict(arrowstyle=st, color=c, lw=lw, mutation_scale=s, shrinkA=0, shrinkB=0), zorder=z)
def _rot(ax, x, y, r, up, c, q=.38, z=6):
    t = np.linspace(-62, 62, 40) if up else np.linspace(62, -62, 40); px, py = x - q * r * np.cos(np.radians(t)), y + r * np.sin(np.radians(t)); ax.plot(px[:-3], py[:-3], color=c, lw=2.8, zorder=z); _ar(ax, (px[-5], py[-5]), (px[-1], py[-1]), c, 2.4, 19, z)
def im(s, sk=.2): s = np.maximum(s, 1e-9); return 2 / (s / sk + sk / s)

@fig('EE462/B05_torsion')
def torsion():
    """two inertias on a shaft: twist of the natural mode, and shaft torque against the frequency of the ripple"""
    Jm, JL = .1, .2; f = plt.figure(figsize=(8.4, 8.4)); g = f.add_gridspec(2, 1, height_ratios=[1, 1.35], hspace=.12); ax = f.add_subplot(g[0]); ax.set_xlim(0, 14); ax.set_ylim(0, 6.6); ax.set_aspect('equal'); ax.axis('off'); y = 4.2
    cylinder(ax, 1.6, 2.6, y, 1.25, z=2); cylinder(ax, 2.6, 10.2, y, .22, z=3); cylinder(ax, 10.2, 11.8, y, 1.6, z=4); ax.text(.75, y, '$J_m$', ha='center', va='center', fontsize=20); ax.text(13.1, y, '$J_L$', ha='center', va='center', fontsize=20); ax.text(6.4, y + .75, 'shaft $K$', color=PURPLE, ha='center', va='center')
    _rot(ax, 2.2, y, 1.65, True, RED, q=.3); _rot(ax, 11.1, y, 1.95, False, BLUE, q=.3); x0, x1, b = 2.9, 10.0, 1.1; xn = x0 + (x1 - x0) * JL / (Jm + JL); ax.plot([x0, x1], [b, b], color=GREY, lw=1.2, ls=(0, (5, 4))); ax.plot([x0, x1], [b + 1.2, b - .6], color=PURPLE, lw=2.6); ax.plot(xn, b, 'o', color=INK, ms=9, zorder=5); ax.text(xn + .1, b + .5, 'node: stands still', ha='left', va='center', fontsize=15); ax.text(x0 - .2, b + 1.1, '$\\theta_m$', color=RED, ha='right', va='center', fontsize=20); ax.text(x1 + .2, b - .6, '$\\theta_L$', color=BLUE, ha='left', va='center', fontsize=20)
    a = f.add_subplot(g[1]); fr = np.linspace(.5, 60, 4000); w = 2 * np.pi * fr
    for K, c in ((1000, RED), (4000, BLUE)):
        w0 = np.sqrt(K * (1 / Jm + 1 / JL)); d = 2 * .03 * w0 / (1 / Jm + 1 / JL); G = abs((K + 1j * w * d) / Jm / (-w**2 + (1 / Jm + 1 / JL) * (K + 1j * w * d))); a.plot(fr, G, color=c); print(K, w0 / 2 / np.pi, G.max(), G[0]); a.text(w0 / 2 / np.pi + (-1.2 if K < 2000 else 1.2), G.max() * .97, f'{w0/2/np.pi:.1f} Hz\n$K$ = {K} N·m/rad', color=c, ha='right' if K < 2000 else 'left', va='top', fontsize=16)
    _ts(a, 'Frequency of the torque ripple (Hz)', '$T_{shaft}$ / $T_{ripple}$'); a.set_xlim(0, 60); a.set_ylim(0, 12.5); return f

@fig('EE462/B05_step')
def step():
    """mass, damper and spring after a force step, three dampings"""
    f, a = plot(8, 6, '$\\omega_0 t$', '$x$ / final value'); t = np.linspace(0, 20, 2000)
    for z, c, n in ((.15, RED, '$\\zeta$ = 0.15: underdamped'), (1, INK, '$\\zeta$ = 1: critical'), (3, BLUE, '$\\zeta$ = 3: overdamped')):
        if z < 1: w = np.sqrt(1 - z * z); x = 1 - np.exp(-z * t) * (np.cos(w * t) + z / w * np.sin(w * t)); print('overshoot', x.max())
        elif z == 1: x = 1 - np.exp(-t) * (1 + t)
        else: q = np.sqrt(z * z - 1); p1, p2 = -z + q, -z - q; x = 1 + (p2 * np.exp(p1 * t) - p1 * np.exp(p2 * t)) / (p1 - p2)
        a.plot(t, x, color=c, label=n)
    a.axhline(1, color=GREY, lw=1.2, ls=(0, (5, 4))); a.set_xlim(0, 20); a.set_ylim(0, 2.1); a.legend(frameon=False, loc='upper right', fontsize=17); return f

@fig('EE462/B05_windage')
def windage():
    """torque and power of windage against speed"""
    f, a = plot(7.8, 6, 'Speed (1 = rated)', 'times the rated value'); n = np.linspace(0, 2.1, 300); a.plot(n, n**2, color=RED); a.plot(n, n**3, color=ORANGE)
    for x in (1, 2): a.plot([x, x], [0, x**3], color=GREY, lw=1.2, ls=(0, (4, 4))); a.plot([x] * 2, [x**2, x**3], 'o', color=INK, ms=9)
    a.text(1.96, 8.1, '$P \\propto \\omega^3$: 8 times', color=ORANGE, ha='right', va='bottom'); a.text(1.4, 1.5, '$T \\propto \\omega^2$: 4 times', color=RED, ha='left', va='top'); a.set_xlim(0, 2.15); a.set_ylim(0, 9.4); return f

@fig('EE462/B05_car_power')
def car_power():
    """power of a car against speed: air and tyres"""
    f, a = plot(8, 6, 'Speed (km/h)', 'Power at the wheels (kW)'); v = np.linspace(0, 160, 400); u = v / 3.6; air = .5 * 1.2 * 3 * .35 * u**3 / 1e3; ro = .01 * 1500 * 9.81 * u / 1e3; a.plot(v, air + ro, color=ORANGE); a.plot(v, ro, color=PURPLE); a.fill_between(v, ro, air + ro, color=BLUE, alpha=.13, lw=0); shade(a, v, ro, color=PURPLE)
    for x in (50, 100, 130): q = x / 3.6; A = .63 * q**3 / 1e3; R = .147150 * q; p = A + R; a.plot(x, p, 'o', color=INK, ms=9, zorder=5); a.text(x - 2, p + 1.4, f'{p:.1f} kW', ha='right', va='bottom'); print(x, 'air', A, 'roll', R, 'sum', p, 'kWh/100km', p / x * 100, 'cross km/h', np.sqrt(147.15 / .63) * 3.6)
    a.text(143, 12, 'air', color=BLUE, ha='center', va='center', fontsize=20); a.text(128, 2.3, 'tyres', color=PURPLE, ha='center', va='center', fontsize=20); a.set_xlim(0, 160); a.set_ylim(0, 55); return f

@fig('EE462/B05_gear')
def gear():
    """motor, gearbox and load, and the same system seen from the motor"""
    f, ax = canvas(10, 8.6, (0, 15), (0, 12.6)); y = 9.2
    cylinder(ax, 9.6, 12, y, .32, z=1); cylinder(ax, 12, 13.8, y, 1.9, z=2); ax.text(12.6, y, '$J_L$', ha='center', va='center', fontsize=24, zorder=6); cylinder(ax, 3.6, 6.2, y, .24, z=1); cylinder(ax, 1.2, 3.6, y, .95, z=2); ax.text(2.35, y, '$J_m$', ha='center', va='center', fontsize=22, zorder=6); solid(ax, [(6.2, y - 1.5), (8.8, y - 1.5), (8.8, y + 1.5), (6.2, y + 1.5)], depth=(.8, .5), z=3); ax.text(7.5, y, 'Gear\n$N:1$', ha='center', va='center', fontsize=20, zorder=6)
    ax.text(4.9, y + 1.0, '$T,\\; \\omega_m$', color=RED, ha='center', va='center', fontsize=21); ax.text(10.9, y + 2.7, '$NT,\\; \\frac{\\omega_m}{N}$', color=RED, ha='center', va='center', fontsize=21, zorder=8); _rot(ax, 5.0, y, .62, True, RED); _rot(ax, 10.5, y, .7, True, RED)
    _ar(ax, (7.4, 6.6), (7.4, 5.3), GREY, 2.4, 20); ax.text(7.8, 5.95, 'seen from the motor', color=GREY, ha='left', va='center', fontsize=18); y = 3
    cylinder(ax, 3.6, 8.2, y, .24, z=1); cylinder(ax, 1.2, 3.6, y, .95, z=2); cylinder(ax, 8.2, 9.4, y, .95, z=3); ax.text(2.35, y, '$J_m$', ha='center', va='center', fontsize=22, zorder=6); ax.text(10.1, y, '$\\dfrac{J_L}{N^2}$', ha='left', va='center', fontsize=24); ax.text(5.9, y + 1.05, '$T,\\; \\omega_m$', color=RED, ha='center', va='center', fontsize=21); _rot(ax, 6.0, y, .62, True, RED); ax.set_ylim(1.4, 12.6); return f

@fig('EE462/B05_coupling')
def coupling():
    """misaligned shafts, unbalanced rotor, and the deflection near the critical speed"""
    f = plt.figure(figsize=(8.4, 9)); g = f.add_gridspec(2, 2, height_ratios=[1.35, 1], hspace=.22, wspace=.1); a = f.add_subplot(g[0, 0]); a.set_xlim(0, 7); a.set_ylim(0, 6); a.set_aspect('equal'); a.axis('off')
    cylinder(a, .4, 2.6, 2.6, .45, z=1); cylinder(a, 2.6, 3.4, 2.6, 1.1, z=2); cylinder(a, 3.95, 4.75, 3.25, 1.1, z=1.5, fc='#e9ebee'); cylinder(a, 4.75, 6.6, 3.25, .45, z=3); a.plot([0, 6.9], [2.6] * 2, color=GREY, lw=1.2, ls=(0, (7, 3, 1, 3)), zorder=8); a.plot([3.4, 6.95], [3.25] * 2, color=RED, lw=1.2, ls=(0, (7, 3, 1, 3)), zorder=8); a.text(3.5, .7, 'Misalignment', ha='center', va='center', fontsize=18, fontweight='bold')
    a = f.add_subplot(g[0, 1]); a.set_xlim(0, 7); a.set_ylim(0, 6); a.set_aspect('equal'); a.axis('off'); c = (3.0, 3.2); a.add_patch(Circle(c, 1.75, fc=STEEL, ec=INK, lw=1.8)); a.add_patch(Circle(c, .12, fc=INK)); m = (3.75, 3.65); a.add_patch(Circle(m, .16, fc=RED)); _ar(a, m, (5.65, 4.79), RED); a.text(5.3, 5.4, '$F = m\\,e\\,\\omega^2$', color=RED, ha='center', va='center', fontsize=20); a.annotate('$e$', (3.36, 3.44), (2.9, 4.15), color=INK, fontsize=20, ha='center', va='center'); a.plot([c[0], m[0]], [c[1], m[1]], color=INK, lw=1.8); a.text(3.3, .7, 'Unbalance', ha='center', va='center', fontsize=18, fontweight='bold')
    a = f.add_subplot(g[1, :]); r = np.linspace(0, 2.6, 2000); 
    for z, col in ((.05, RED),): a.plot(r, r**2 / np.sqrt((1 - r**2)**2 + (2 * z * r)**2), color=col); print('peak', (r**2 / np.sqrt((1 - r**2)**2 + (2 * z * r)**2)).max())
    _ts(a, 'Speed / critical speed', 'Shaft deflection / $e$'); a.set_xlim(0, 2.6); a.set_ylim(0, 11); a.axvline(1, color=GREY, lw=1.2, ls=(0, (5, 4))); a.text(1.12, 9, 'critical speed:\nmust be passed quickly', color=RED, ha='left', va='center'); print('F N', 50 * 50e-6 * (100 * np.pi)**2, 'weight', 50 * 9.81); return f

@fig('EE462/B05_pump')
def pump():
    """pump and pipe characteristic: flow reduced to 80 % by a valve and by the speed"""
    f, a = plot(8, 6.4, 'Flow $Q$ (1 = rated)', 'Pressure head $H$ (1 = rated)'); q = np.linspace(0, 1.2, 300); H = lambda q, n=1: 1.25 * n * n - .25 * q * q; n = np.sqrt((.64 + .25 * .64) / 1.25); print('n', n, 'valve P', .8 * H(.8), 'speed P', .8 * .64)
    a.plot(q, H(q), color=BLUE); a.plot(q, H(q, n), color=RED); a.plot(q, q * q, color=INK); kv = H(.8) / .64; a.plot(q, kv * q * q, color=GREY, ls=(0, (6, 4)))
    a.add_patch(Rectangle((0, 0), .8, H(.8), fc=BLUE, alpha=.1)); a.add_patch(Rectangle((0, 0), .8, .64, fc=RED, alpha=.2)); a.set_xlim(0, 1.2); a.set_ylim(0, 1.5)
    for x, y, c, t, dx, dy, ha in ((1, 1, INK, 'rated', .03, 0, 'left'), (.8, H(.8), BLUE, 'valve', -.03, -.06, 'right'), (.8, .64, RED, 'speed', .03, -.01, 'left')): a.plot(x, y, 'o', color=c, ms=11, zorder=6); a.text(x + dx, y + dy, t, color=c, ha=ha, va='center', fontsize=20)
    a.text(.03, 1.29, 'pump, 100 % speed', color=BLUE, va='bottom'); a.text(.03, 1.25 * n * n - .045, f'pump, {100*n:.0f} % speed', color=RED, va='top'); a.text(1.12, 1.33, 'pipe', color=INK, ha='right', va='center'); a.text(.24, .5, 'power $\\propto Q\\,H$', ha='center', va='center', color=INK, fontsize=20); return f

@fig('EE462/B05_loads')
def loads():
    """torque and power of three load types against speed"""
    f, axs = plt.subplots(1, 2, figsize=(14, 5.6), gridspec_kw=dict(wspace=.2)); n = np.linspace(0, 2, 801); lo = n <= 1; hi = n >= .4
    for a, k, t in zip(axs, (0, 1), ('Torque', 'Power')):
        a.plot(n[lo], n[lo]**k, color=BLUE, lw=3); a.plot(n[lo], n[lo]**(2 + k), color=RED, lw=3); a.plot(n[hi], (1 / n[hi]) * n[hi]**k, color=ORANGE, lw=3); a.plot(1, 1, 'o', color=INK, ms=10, zorder=5); _ts(a, 'Speed (1 = rated)', t + ' (1 = rated)'); a.set_xlim(0, 2.05); a.set_ylim(0, 2.6 if not k else 1.35)
    a = axs[0]; a.text(.03, 1.07, 'crane, conveyor', color=BLUE, va='bottom'); a.text(.62, .22, 'pump, fan', color=RED, ha='left', va='center'); a.text(.62, 1.95, 'winder, spindle', color=ORANGE, ha='left', va='center'); a = axs[1]; a.text(.55, .66, 'crane,\nconveyor', color=BLUE, ha='right', va='bottom'); a.text(.68, .2, 'pump, fan', color=RED, ha='left', va='center'); a.text(1.5, 1.05, 'winder, spindle', color=ORANGE, ha='center', va='bottom'); return f

@fig('EE462/B05_stable')
def stable():
    """induction motor with a constant load torque: two operating points"""
    f, a = plot(8.4, 6.4, 'Speed (1 = synchronous)', 'Torque (1 = breakdown torque)'); n = np.linspace(0, 1, 1500); T = im(1 - n); a.plot(n, T, color=RED); a.axhline(.6, color=BLUE); s = .2 * (1 / .6 + np.array([1, -1]) * np.sqrt(1 / .36 - 1)); p = 1 - s; print('points', p, im(s)); k = (n > p[0]) & (n < p[1]); a.fill_between(n[k], .6, T[k], color=RED, alpha=.13, lw=0)
    a.set_xlim(0, 1.1); a.set_ylim(0, 1.25); a.plot(p[0], .6, 'o', ms=13, mfc='white', mec=INK, mew=2.4, zorder=6); a.plot(p[1], .6, 'o', ms=13, color=INK, zorder=6); a.text(p[0], .5, 'unstable', ha='center', va='top', fontsize=20); a.text(p[1] - .01, .5, 'stable', ha='right', va='top', fontsize=20)
    for x0, x1, y in ((p[0] - .03, p[0] - .2, .66), (p[0] + .05, p[0] + .22, .545), (p[1] - .19, p[1] - .03, .66), (1.06, p[1] + .03, .66)): _ar(a, (x0, y), (x1, y), GREEN, 2.8, 20)
    a.text(.6, .97, '$T_{elec}$', color=RED, ha='center', fontsize=20); a.text(.02, .62, '$T_{mech}$', color=BLUE, ha='left', va='bottom', fontsize=20); return f

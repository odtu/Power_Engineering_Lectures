"""EE361/02 AC power: instantaneous, active, reactive and complex power, power factor correction. Load of the example: 230 V, 8 + j6 ohm"""
from kit import *
def _t(ax, x, y, s, color=INK, **kw): return ax.text(x, y, s, color=color, ha=kw.pop('ha', 'center'), va=kw.pop('va', 'center'), **kw)

@fig('EE361/B01_inductor_power')
def inductor_power():
    """1 A rms in j1 ohm: power and stored energy"""
    f, axs = waves(3, 7.8, 2.6); x = np.linspace(0, 3 * np.pi, 1200); v, i = np.sqrt(2) * np.cos(x), np.sqrt(2) * np.sin(x); p = v * i; a, b, c = axs
    a.plot(x, v, color=BLUE); a.plot(x, i, color=RED); axis(a, '', r'$\omega t$', y=(-1.41, 1.41)); _t(a, 2 * np.pi, 1.75, '$v$', BLUE, fontsize=20); _t(a, 2.5 * np.pi, 1.75, '$i$', RED, fontsize=20)
    b.plot(x, p, color=ORANGE); b.fill_between(x, p, 0, where=p > 0, color=GREEN, alpha=.25, lw=0); b.fill_between(x, p, 0, where=p < 0, color=RED, alpha=.2, lw=0); axis(b, '$p$', r'$\omega t$', y=(-1, 1), color=ORANGE)
    w = i * i / 2; c.plot(x, w, color=GREEN); shade(c, x, w, color=GREEN); axis(c, r'$\frac{1}{2}Li^2$', r'$\omega t$', y=(0, 1), color=GREEN)
    for k in range(6): _t(b, (k + .5) * np.pi / 2, 1.28, 'store' if k % 2 == 0 else 'return', GREEN if k % 2 == 0 else RED, fontsize=15)
    for k in range(1, 7): [q.axvline(k * np.pi / 2, color=GREY, lw=1, ls=(0, (4, 4)), zorder=0, ymax=.88) for q in axs]
    print('mean', p[:-1].mean(), 'max p', p.max()); return f

@fig('EE361/B01_current_split')
def current_split():
    """the current phasor in two parts: with the voltage and 90 degrees behind it"""
    f, ax = canvas(8, 5.6, (-.6, 11), (-6.4, 1.3)); th = np.radians(36.87); L = 8.2; x, y = L * np.cos(th), -L * np.sin(th)
    vec(ax, (0, 0), (10, 0), r'$\mathbf{V}$', BLUE, off=(16, 0), lw=3.2); vec(ax, (0, -.12), (x, -.12), color=GREEN, lw=4.2); vec(ax, (x, -.12), (x, y), color=PURPLE, lw=4.2); vec(ax, (0, 0), (x, y), color=RED, lw=3.2)
    angle(ax, (0, 0), 1.9, 0, -36.87, r'$\theta$', rl=2.35); _t(ax, 3.0, .62, r'$I\,\cos\theta$', GREEN, fontsize=21); _t(ax, x + .3, y / 2, r'$I\,\sin\theta$', PURPLE, ha='left', fontsize=21); _t(ax, 2.7, -3.0, r'$\mathbf{I}$', RED, fontsize=22)
    _t(ax, 4.6, .62, 'gives $P$', GREEN, ha='left'); _t(ax, x + .3, y / 2 - .85, 'gives $Q$', PURPLE, ha='left'); return f

@fig('EE361/B01_power_split')
def power_split():
    V, I, th = 230., 23., np.arctan2(6, 8); w = 2 * np.pi * 50; t = np.linspace(0, .03, 1500); v, i = np.sqrt(2) * V * np.cos(w * t), np.sqrt(2) * I * np.cos(w * t - th); P, Q = V * I * np.cos(th) / 1e3, V * I * np.sin(th) / 1e3
    p = v * i / 1e3; pa, pq = P * (1 + np.cos(2 * w * t)), Q * np.sin(2 * w * t); print('P', P, 'Q', Q, 'err', abs(p - pa - pq).max(), 'min', p.min(), 'max', p.max()); m = t * 1e3
    f, (a, b) = plt.subplots(2, 1, figsize=(8, 7), sharex=True, gridspec_kw=dict(hspace=.2))
    a.plot(m, p, color=ORANGE); a.fill_between(m, p, 0, where=p > 0, color=ORANGE, alpha=.2, lw=0); a.fill_between(m, p, 0, where=p < 0, color=RED, alpha=.35, lw=0); a.plot(m, 0 * m + P, color=GREEN, lw=1.8, ls=(0, (6, 3))); a.text(30.4, P, '$P$', color=GREEN, va='center', fontsize=20); a.text(5, 9.3, '$p = v\\,i$', color=ORANGE, ha='center')
    a.annotate('back to the source', (7.0, -.45), (14.4, -1.8), color=RED, va='center', ha='center', arrowprops=dict(arrowstyle='-', color=RED, lw=1.1)); a.set_ylim(-3, 10.6)
    b.plot(m, pa, color=GREEN); shade(b, m, pa, color=GREEN); b.plot(m, pq, color=PURPLE); shade(b, m, pq, color=PURPLE); b.plot(m, 0 * m + P, color=GREEN, lw=1.8, ls=(0, (6, 3))); b.text(30.4, P + .35, '$P$', color=GREEN, va='center', fontsize=20); b.text(30.4, Q - .5, '$Q$', color=PURPLE, va='center', fontsize=20); b.plot([22.5, 30], [Q, Q], color=PURPLE, lw=1.3, ls=(0, (3, 3)))
    b.set_ylim(-4, 9.4); b.set_xlabel('Time (ms)'); b.set_xlim(0, 30)
    for q in (a, b): q.set_ylabel('Power (kW)'); q.spines[['top', 'right']].set_visible(False); q.axhline(0, color=INK, lw=1.2); q.grid(color=SOFT); q.set_axisbelow(True)
    return f

@fig('EE361/B01_pq_plane')
def pq_plane():
    f, ax = canvas(8.6, 7, (-6, 6.4), (-5, 5.2)); wire(ax, (-5.7, 0), (5.7, 0), lw=1.6, head=True); wire(ax, (0, -4.8), (0, 4.8), lw=1.6, head=True); _t(ax, 5.95, -.45, '$P$', GREEN, fontsize=20); _t(ax, -.45, 4.75, '$Q$', PURPLE, fontsize=20)
    for x, y, s, c in ((3, 3.95, 'takes $P$, takes $Q$', '#eaf4ea'), (-3, 3.95, 'gives $P$, takes $Q$', SOFT), (-3, -3.95, 'gives $P$, gives $Q$', SOFT), (3, -3.95, 'takes $P$, gives $Q$', '#f3ecf8')): ax.add_patch(Rectangle((0 if x > 0 else -5.6, 0 if y > 0 else -4.6), 5.6, 4.6, fc=c, alpha=.6, ec='none', zorder=0)); _t(ax, x, y, s, fontsize=16)
    vec(ax, (0, 0), (4, 3), '', INK, lw=3.4); angle(ax, (0, 0), 1.2, 0, 36.87, r'$\theta$', rl=1.6); _t(ax, 1.55, 1.95, r'$\mathbf{S}$', fontsize=21); _t(ax, 4.1, 2.35, 'motor', ha='left', fontsize=16)
    vec(ax, (0, 0), (0, -3), '', PURPLE, lw=3.4); _t(ax, .25, -2.6, 'capacitor', PURPLE, ha='left', fontsize=16); vec(ax, (0, 0), (0, 3), '', PURPLE, lw=3.4); _t(ax, -.25, 2.6, 'inductor', PURPLE, ha='right', fontsize=16); vec(ax, (0, 0), (3.4, 0), '', GREEN, lw=3.4); _t(ax, 2.6, -.42, 'heater', GREEN, fontsize=16)
    vec(ax, (0, 0), (-4, -2.2), '', INK, lw=3.4); _t(ax, -3.6, -2.75, 'generator', fontsize=16); return f

@fig('EE361/B01_example_circuit')
def example_circuit():
    f, ax = canvas(8.4, 4, (-.9, 11.6), (-.4, 5.4)); wire(ax, (1, 0), (1, 4), (3, 4)); wire(ax, (5.4, 4), (9, 4), (9, 3.2)); wire(ax, (9, .8), (9, 0), (1, 0))
    ax.add_patch(Circle((1, 2), .78, fc='white', ec=INK, lw=2.2, zorder=4)); q = np.linspace(-.42, .42, 60); ax.plot(1 + q, 2 + .25 * np.sin(q / .42 * np.pi), color=INK, lw=2, zorder=5); _t(ax, 2.0, 2, '230 V\n50 Hz', BLUE, ha='left', fontsize=16)
    ax.add_patch(Rectangle((3, 3.6), 2.4, .8, fc='white', ec=INK, lw=2.2)); _t(ax, 4.2, 4.95, '$R = 8$ Ω'); z = np.linspace(0, 4, 300); ax.plot(9 + .42 * np.abs(np.sin(np.pi * z)), .8 + .6 * z, color=INK, lw=2.2); _t(ax, 9.6, 2, '$L$\n19.1 mH', ha='left'); vec(ax, (6.4, 4), (7.3, 4), color=RED); _t(ax, 6.9, 4.55, '23 A', RED)
    _t(ax, 4.2, 3.05, '$V_R$', BLUE); _t(ax, 8.4, 2, '$V_L$', BLUE)
    return f

@fig('EE361/B01_example_phasors')
def example_phasors():
    """the resistor voltage lies along the current, the inductor voltage 90 degrees ahead of it"""
    f, ax = canvas(8.4, 4, (-.9, 11.6), (-7.1, -1.2))
    k = 7.6 / 230; th = np.radians(36.87); o = np.array([.6, -2.1]); u = np.array([np.cos(th), -np.sin(th)]); n = np.array([np.sin(th), np.cos(th)]); a = o + 184 * k * u; e = a + 138 * k * n; print('end', e - o, 'VR', 23 * 8, 'VL', 23 * 6)
    vec(ax, o, e, color=BLUE, lw=3.2); vec(ax, o, a, color=BLUE, lw=2.6); vec(ax, a, e, color=BLUE, lw=2.6); vec(ax, o, o + 7.6 * u, color=RED, lw=2.2); ax.annotate('', a, a - .35 * u, arrowprops=dict(arrowstyle='-|>', color=BLUE, lw=2.6, mutation_scale=20, shrinkA=0, shrinkB=0), zorder=6)
    _t(ax, 4.4, -1.6, '$V = 230$ V', BLUE); _t(ax, 1.9, -4.35, '$V_R = 184$ V', BLUE); _t(ax, *(a + .5 * 138 * k * n + (.4, -.2)), '$V_L = 138$ V', BLUE, ha='left'); _t(ax, *(o + 7.6 * u + (.45, -.1)), '$I$', RED, fontsize=20); angle(ax, o, 1.7, 0, -36.87, '36.9°', rl=2.5); return f

P0, Q0, V0, W0 = 10e3, 7.5e3, 230., 2 * np.pi * 50
@fig('EE361/B01_pfc')
def pfc():
    """load with a parallel capacitor, and the power triangle before and after"""
    f, ax = canvas(8.4, 8.6, (-.6, 11.6), (-7.6, 5.0)); Q2 = P0 * np.tan(np.arccos(.95)); Qc = Q0 - Q2; print('Q2', Q2, 'Qc', Qc, 'C uF', 1e6 * Qc / (W0 * V0 ** 2), 'C full', 1e6 * Q0 / (W0 * V0 ** 2), 'S2', np.hypot(P0, Q2), 'I2', np.hypot(P0, Q2) / V0, 'I1', 12.5e3 / V0)
    wire(ax, (.6, 4), (10, 4), (10, 3.1)); wire(ax, (10, .9), (10, 0), (.6, 0)); [ax.plot(.6, y, 'o', mfc='white', mec=INK, ms=9, mew=2, zorder=5) for y in (0, 4)]; _t(ax, .6, 2, '230 V', BLUE)
    ax.add_patch(Rectangle((9.05, .9), 1.9, 2.2, fc='white', ec=INK, lw=2.2, zorder=4)); _t(ax, 10, 2, '10 kW\nPF 0.8', zorder=5, fontsize=15)
    c = PURPLE; wire(ax, (6, 4), (6, 2.25), color=c); wire(ax, (6, 1.75), (6, 0), color=c); [wire(ax, (5.35, y), (6.65, y), color=c, lw=3) for y in (1.75, 2.25)]; [ax.plot(6, y, 'o', color=INK, ms=7) for y in (0, 4)]; _t(ax, 5.1, 2, '$C$', c, fontsize=21); ax.annotate('', (6, 2.95), (6, 3.65), arrowprops=dict(arrowstyle='-|>', color=c, lw=2.4, mutation_scale=18)); _t(ax, 6.3, 3.2, '$I_C$', c, ha='left')
    vec(ax, (2.4, 4), (3.6, 4), color=RED); _t(ax, 3, 4.6, '54.3 A → 45.8 A', RED); vec(ax, (7.7, 4), (8.6, 4), color=RED); _t(ax, 8.2, 4.6, '54.3 A', RED)
    k = 7.0 / 10; o = np.array([.6, -7.0]); a = o + (7, 0); b = a + (0, k * 7.5); d = a + (0, k * Q2 / 1e3); vec(ax, o, a, color=GREEN, lw=3.6); vec(ax, o, b, color=GREY, lw=2.4); vec(ax, o, d, color=INK, lw=3.4); vec(ax, a, d, color=PURPLE, lw=3.2); vec(ax, b, d, color=PURPLE, lw=3.2, ls='-')
    _t(ax, a[0] + .3, (a[1] + d[1]) / 2, '$Q_2 = 3.3$ kvar', PURPLE, ha='left', fontsize=16); _t(ax, a[0] + .3, (b[1] + d[1]) / 2, '$Q_C = 4.2$ kvar', PURPLE, ha='left', fontsize=16); _t(ax, 4.1, -7.5, '$P = 10$ kW', GREEN); _t(ax, 2.9, -4.1, '12.5 kVA', GREY); _t(ax, 5.9, -4.62, '10.5 kVA'); return f

@fig('EE361/B01_pfc_curve')
def pfc_curve():
    """grid current of the 10 kW load against the capacitor"""
    f, a = plot(8.4, 6.2, 'Capacitor (µF)', 'Grid current (A)'); C = np.linspace(0, 1000, 600); I = lambda c: np.hypot(P0, Q0 - W0 * c * 1e-6 * V0 ** 2) / V0; a.plot(C, I(C), color=RED); a.axhline(P0 / V0, color=GREEN, lw=1.6, ls=(0, (6, 3))); a.text(10, 42.9, '43.5 A, active part', color=GREEN, va='top')
    c0 = 1e6 * Q0 / (W0 * V0 ** 2); c1 = 1e6 * (Q0 - P0 * np.tan(np.arccos(.95))) / (W0 * V0 ** 2); print([(round(c), I(c)) for c in (0, c1, c0, 2 * c0)])
    for c, s, xy in ((0, 'PF 0.8 lagging', (45, 54.6)), (c1, 'PF 0.95\n254 µF', (255, 49.4)), (c0, 'PF 1\n451 µF', (452, 47.6)), (2 * c0, 'PF 0.8 leading', (700, 54.6))): a.plot(c, I(c), 'o', color=INK, ms=9, zorder=5); a.text(*xy, s, ha='left' if c == 0 else 'center', va='center')
    a.set_ylim(40, 58); a.set_xlim(-12, 1000); a.axvspan(c0, 1000, color=PURPLE, alpha=.08, lw=0); a.text(735, 41.2, 'too much: leading', color=PURPLE, ha='center'); return f

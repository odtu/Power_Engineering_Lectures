"""EE362/14, 16, 17: circuits, block diagrams, drives and single-phase motors"""
from kit import *
from A08_h import *
@fig('EE362/A08_soft_starter')
def soft_starter():
    d = circuit(fontsize=12); P = (('R', 5, RED, 7.0, 7.4, 11.9), ('Y', 4, ORANGE, 6.3, 8.2, 12.4), ('B', 3, BLUE, 5.6, 9.0, 12.9)); ys = (5.9, 4, 2.1)
    for k, (n, y, c, xn, yb, xo) in enumerate(P):
        txt(d, (0, y), n, c, fs=12); L(d, (.3, y), (1.2, y), color=c); dot(d, (1.2, y), (2.2, y), open=True); L(d, (1.27, y), (2.13, y)); rect(d, 1.4, y - .15, 2, y + .15)
        L(d, (2.27, y), (3.2, y), color=c); dot(d, (3.2, y), (4.1, y), open=True); L(d, (3.15, y + .25), (4.15, y + .25), lw=3); L(d, (4.17, y), (8.1, y), color=c); dot(d, (xn, y), color=c)
        L(d, (xn, y), (xn, yb), (8.9, yb), color=c); L(d, (xn, y), (xn, 1.1), color=c); dot(d, (8.9, yb), (9.8, yb), open=True); L(d, (8.85, yb + .25), (9.85, yb + .25), lw=3); L(d, (9.87, yb), (xo, yb), (xo, y), color=c); dot(d, (xo, y), color=c)
        dot(d, (8.1, y), (8.9, y), open=True); L(d, (8.17, y), (8.33, y), (8.33, y + .3), (8.67, y + .3), (8.67, y), (8.83, y)); m = ys[k]; L(d, (8.97, y), (9.3, y), (9.3, m), (9.75, m), color=c)
        L(d, (9.75, m + .5), (9.75, m - .5)); L(d, (11.25, m + .5), (11.25, m - .5)); two(d, elm.SCR(), (9.75, m + .5), (11.25, m + .5)).scale(.8); two(d, elm.SCR(), (11.25, m - .5), (9.75, m - .5)).scale(.8); L(d, (11.25, m), (11.6, m), (11.6, y), (13.4, y), color=c); dot(d, (13.4, y), open=True); L(d, (13.47, y), (14.2, y), (14.6, 4 + (y - 4) * .7))
    L(d, (3.65, 5.25), (3.65, 3.25), ls=':'); L(d, (9.35, 9.25), (9.35, 7.65), ls=':'); rect(d, 8.6, 7.0, 10.1, 9.55, ls='--'); txt(d, (9.35, 10), 'Bypass contactor (run)', fs=12)
    rect(d, 9.5, 1.15, 11.45, 6.85, BLUE); ring(d, 15.6, 4, 1.25); txt(d, (15.6, 4), 'Three-phase\ninduction\nmotor', fs=12)
    txt(d, (1.4, 5.7), 'Fuse / CB', fs=12); txt(d, (3.65, 5.7), 'Contactor', fs=12); txt(d, (8.4, 6.0), 'Thermal\noverload', fs=12)
    a = blk(d, (6.3, .5), 2.8, 1.2, 'Transformer\nand rectifier', fs=12); b = blk(d, (6.3, -1.4), 3.3, 1, 'Microcontroller', fs=12); c = blk(d, (10.5, -1.4), 2.6, 1.2, 'Thyristor\nfiring circuit', fs=12); arrow(d, a['b'], b['t']); arrow(d, b['r'], c['l']); arrow(d, c['t'], (10.5, 1.15)); txt(d, (11.7, .6), 'Back-to-back SCRs\n(start and stop)', ha='left', color=BLUE, fs=12); return d

@fig('EE362/A08_vfd_power')
def vfd_power():
    d = circuit(fontsize=16); T, B = 5.6, 0
    rect(d, .6, -.5, 5.2, 6.1, GREY); rect(d, 9.6, -.5, 16.4, 6.1, GREY)
    L(d, (1.4, T), (5.6, T)); ind(d, (5.6, T), (7.4, T)); L(d, (7.4, T), (15.3, T)); L(d, (1.4, B), (15.3, B)); txt(d, (6.5, T + .7), '$L$'); two(d, elm.Capacitor(), (8.2, T), (8.2, B)); txt(d, (7.6, 2.8), '$C$'); dot(d, (8.2, T), (8.2, B)); txt(d, (8.9, 5.1), '+', BLUE); txt(d, (8.9, .5), '\u2212', BLUE)
    for k, (x, y) in enumerate(((1.4, 3.7), (2.9, 2.8), (4.4, 1.9))): two(d, elm.Diode(), (x, y), (x, T)); two(d, elm.Diode(), (x, B), (x, y)); dot(d, (x, y)); L(d, (-.5, y), (x, y), color=PHASE[k]); dot(d, (-.5, y), open=True); txt(d, (-.85, y), f'L{k + 1}', PHASE[k], ha='right')
    for k, (x, y) in enumerate(((10.9, 3.35), (13.1, 2.8), (15.3, 2.25))):
        a = switch(d, (x, 4.65), 'igbt', h=1.9); b = switch(d, (x, .95), 'igbt', h=1.9); L(d, a['b'], b['t']); dot(d, (x, y)); L(d, (x, y), (17.4, y), (17.75, 2.8 + (y - 2.8) * .8), color=PHASE[k])
    ring(d, 18.7, 2.8, 1.05); txt(d, (18.7, 2.8), 'Motor'); txt(d, (2.9, -1.45), 'Input converter\n(diode bridge)'); txt(d, (7.4, -1.45), 'DC bus\n(filter)'); txt(d, (13, -1.45), 'Output inverter\n(IGBTs)')
    def curve(x0, w, y, f, c, h=.55, n=700):
        e = elm.Element(); q = np.linspace(0, 1, n); e.segments.append(schemdraw.segments.Segment([(w * u, h * v) for u, v in zip(q, f(q))], color=c, lw=1.8)); d.add(e.at((x0, y)).theta(0)); arrow(d, (x0, y), (x0 + w + .4, y))
    curve(1.6, 2.6, -3.3, lambda q: np.sin(2 * np.pi * q), BLUE, .7); curve(6.1, 2.6, -3.6, lambda q: np.abs(np.sin(3 * np.pi * q)), BLUE, 1); tri = lambda q: 2 / np.pi * np.arcsin(np.sin(2 * np.pi * 6 * q))
    curve(11.7, 2.6, -3.3, lambda q: np.where(np.sin(2 * np.pi * q) >= 0, (.9 * np.sin(2 * np.pi * q) > np.abs(tri(q))) * 1., -1. * (-.9 * np.sin(2 * np.pi * q) > np.abs(tri(q)))), BLUE, .7); return d

@fig('EE362/A08_vfd_control')
def vfd_control():
    f, ax = canvas(12, 9, (-1.6, 14.6), (-.2, 12)); B = lambda x, y, w, h, t='', **k: box(ax, x, y, w, h, t, **k)
    for k, (hz, x) in enumerate(((20, 2.4), (40, 5.9), (60, 9.4))):
        ax.add_patch(Rectangle((x, 9.9), 3.1, 1.9, fc='white', ec=GREY, lw=1.2)); q = np.linspace(0, 1, 4000); m = hz / 60 * .95; s = m * np.sin(2 * np.pi * q); c = 2 / np.pi * np.arcsin(np.sin(2 * np.pi * (21 * 60 / hz / 1.5) * q)); ax.plot(x + 3.1 * q, 10.85 + .72 * np.where(s > c, 1, -1), color=GREY, lw=.8); ax.plot(x + 3.1 * q, 10.85 + .72 * s, color=BLUE, lw=2.6); ax.text(x + 3.02, 11.62, f'{hz} Hz', ha='right', va='center', fontsize=13, bbox=dict(fc='white', ec='none', pad=1), zorder=6)
    warrow(ax, (6.3, 8.6), (6.9, 9.8), .3, BLUE)
    for y in (6.8, 7.5, 8.2): wire(ax, (-.2, y), (1, y)); ax.plot(-.25, y, 'o', mfc='white', mec=INK, ms=8, zorder=4)
    ax.text(-.5, 7.5, 'AC\nsource', ha='right', va='center'); B(1, 6.4, 1.7, 2.2); ax.text(1.85, 6.1, 'Rectifier', ha='center', va='top'); wire(ax, (1.85, 6.8), (1.85, 8.2)); ax.add_patch(Polygon([(1.55, 7.25), (2.15, 7.25), (1.85, 7.75)], fc=INK, zorder=5)); wire(ax, (1.55, 7.77), (2.15, 7.77))
    for y in (6.7, 8.3): wire(ax, (2.7, y), (4.9, y))
    wire(ax, (3.8, 8.3), (3.8, 7.62)); wire(ax, (3.8, 7.38), (3.8, 6.7)); wire(ax, (3.4, 7.62), (4.2, 7.62)); wire(ax, (3.4, 7.38), (4.2, 7.38)); B(4.9, 6.4, 1.7, 2.2, 'PWM\ninverter')
    machine(ax, 9.7, 7.5, 1.15); ax.text(8.8, 8.15, 'Sensor', ha='center'); ax.text(10.5, 6.25, 'Induction motor', ha='center', va='top'); ax.text(12.8, 6.25, 'Load', ha='center', va='top'); ax.text(11.72, 8.3, r'$\omega_m$', ha='center', fontsize=20)
    for k, y in enumerate((8.0, 7.5, 7.0)): wire(ax, (6.6, y), (7.4, y), (8, 6.75 - .16 * k), (9.4, 6.9 - .13 * k), (10.22, 7.42 - .08 * k), color=PHASE[k], lw=1.8); ax.lines[-1].set_zorder(8)
    ax.add_patch(FancyBboxPatch((2.4, .1), 8.4, 5.2, boxstyle='round,pad=0,rounding_size=.15', fc='#eef5fc', ec=BLUE, lw=1.4, ls=(0, (3, 2)), zorder=0)); ax.text(4.0, .9, 'Constant $V/f$\ncontrol', color=BLUE, ha='center', va='center')
    B(2.8, 3.2, 1.3, 1.2); wire(ax, (2.98, 4.25), (2.98, 3.4), (3.95, 3.4), lw=1.4); wire(ax, (2.98, 3.6), (3.15, 3.6), (3.85, 4.2), color=BLUE); wire(ax, (3.45, 4.4), (3.45, 4.9), (5.35, 4.9), (5.35, 6.4), head=True); ax.text(5.05, 5.75, '$V_s^*$', ha='right', va='center', fontsize=20)
    summ(ax, 6.1, 2.75, .27); wire(ax, (6.1, 3.02), (6.1, 6.4), head=True); ax.plot(6.1, 3.8, 'o', color=INK, ms=9, zorder=5); wire(ax, (6.1, 3.8), (4.1, 3.8), head=True); ax.text(6.35, 3.9, '$f_s^*$', va='center', fontsize=20)
    B(7.3, 2.45, 1, .6, '$f_m/n$', fontsize=16); ax.text(7.8, 2.3, 'Converter', ha='center', va='top', fontsize=15); wire(ax, (7.3, 2.75), (6.37, 2.75), head=True); ax.text(6.78, 3.1, '+ $f_m$', ha='center', va='center'); wire(ax, (8.98, 7.18), (8.98, 2.75), (8.3, 2.75), head=True); ax.plot(8.98, 2.75, 'o', color=INK, ms=9, zorder=5); ax.text(9.15, 3.05, '$n$', fontsize=20)
    wire(ax, (8.98, 2.75), (10.1, 2.75), (10.1, 1.5), head=True); summ(ax, 10.1, 1.22, .27); ax.text(9.85, 1.85, '\u2212', ha='center', va='center'); wire(ax, (12.6, 1.22), (10.37, 1.22), head=True); ax.text(10.62, 1.55, '+', ha='center', va='center'); ax.text(12.7, 1.22, 'Speed\ncommand\n$n^*$', va='center')
    B(7.9, .75, 1.5, .95, 'PI\ncontroller', fontsize=14); wire(ax, (9.83, 1.22), (9.4, 1.22), head=True); B(6.6, .75, .95, .95); wire(ax, (7.9, 1.22), (7.55, 1.22), head=True); wire(ax, (6.7, .95), (6.95, .95), (7.2, 1.5), (7.45, 1.5), color=BLUE); ax.text(7.08, .65, 'Limiter', ha='center', va='top', fontsize=15); wire(ax, (6.6, 1.22), (6.1, 1.22), (6.1, 2.48), head=True); ax.text(5.9, 1.6, '$f_r^*$', ha='right', va='center', fontsize=20); ax.text(5.85, 2.3, '+', ha='center', va='center'); return f

@fig('EE362/motor_control')
def motor_control():
    f, ax = canvas(13, 5.6, (-.1, 16.4), (-.3, 6.8)); ax.add_patch(Rectangle((.05, .5), 11.6, 4.9, fc='#eef5fc', ec=BLUE, lw=1.4)); ax.text(5.6, 5.65, 'Control system', color=BLUE, ha='center', fontweight='bold'); y = 4
    wire(ax, (.2, y), (1.1, y), head=True); X = (1.3, 5.1, 8.7); W = 1.75
    for x, n, q, c in zip(X, ('Position\ncontroller', 'Speed\ncontroller', 'Current\ncontroller'), ('Position\ncommand', 'Speed\ncommand', 'Current\ncommand'), (GREEN, BLUE, RED)):
        summ(ax, x, y); wire(ax, (x + .2, y), (x + .75, y), head=True); box(ax, x + .75, y - .6, W, 1.2, n, fontsize=16); ax.text(max(x - .15, .95), y + .78, q, ha='center', va='center', fontsize=15); ax.text(x - .35, y - .3, '+', ha='center', va='center', fontsize=15); ax.text(x - .22, y - .55, '\u2212', ha='center', va='center')
    for a, b in ((X[0] + .75 + W, X[1] - .2), (X[1] + .75 + W, X[2] - .2)): wire(ax, (a, y), (b, y), head=True)
    wire(ax, (X[2] + .75 + W, y), (12.6, y), head=True); ax.text(11.95, y + .5, 'Voltage\ncommand', ha='center', va='bottom', fontsize=15, bbox=dict(fc='white', ec='none', pad=1)); box(ax, 12.6, 3.4, 1.9, 1.2, 'Converter'); ax.add_patch(Circle((13.55, 5.9), .78, fc='white', ec=INK, lw=1.8)); ax.text(13.55, 5.9, 'Power\nsource', ha='center', va='center', fontsize=15); wire(ax, (13.55, 5.12), (13.55, 4.6)); wire(ax, (13.55, 3.4), (13.55, 1.2))
    machine(ax, 13.0, .85, .95); ax.plot(13.55, 2.75, 'o', color=RED, ms=10, zorder=5); wire(ax, (13.55, 2.75), (8.7, 2.75), (8.7, 3.8), color=RED, head=True); ax.text(10.2, 2.82, 'Current', color=RED, ha='center', va='bottom', fontsize=15); ax.text(13.8, 2.75, 'Current\nsensor', va='center', fontsize=15)
    wire(ax, (12.4, 1.12), (12.4, 2), (5.1, 2), (5.1, 3.8), color=BLUE, head=True); ax.text(10.2, 2.05, 'Speed', color=BLUE, ha='center', va='bottom', fontsize=15); wire(ax, (12.1, .95), (1.3, .95), (1.3, 3.8), color=GREEN, head=True); ax.text(10.2, 1, 'Position', color=GREEN, ha='center', va='bottom', fontsize=15)
    ax.text(12.1, .35, 'Position\nsensor', ha='center', va='top', fontsize=15); ax.text(13.6, -.02, 'Motor', ha='center', va='top', fontsize=15); ax.text(15.4, -.02, 'Load', ha='center', va='top', fontsize=15); return f

@fig('EE362/rotor_resistance_control')
def rotor_resistance_control():
    f = plt.figure(figsize=(11.6, 5.2)); ax = f.add_axes([.04, .08, .52, .88]); ax.spines[:].set_visible(False); ax.set_xticks([]); ax.set_yticks([]); w = np.linspace(0, 1, 600); s = 1 - w + 1e-9; TL = lambda x: .5 * x ** 2
    for r in (.18, .32, .5, .74, 1.05):
        t = 2 * r * s / (r * r + s * s); ax.plot(w, t, color=BLUE, lw=2.2); k = np.argmin(np.where(w > .4, np.abs(t - TL(w)), 9)); ax.plot(w[k], TL(w[k]), 'o', color=INK, ms=8, zorder=5)
    x = np.linspace(0, 1.06, 50); ax.plot(x, TL(x), color=INK); axis(ax, 'Torque', 'Speed', x=(0, 1.1), y=(0, 1.1)); xmarks(ax, {1: '$n_s$'}); ymark(ax, 0, '0'); ax.annotate('', (.42, 1.1), (.8, 1.1), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.6, mutation_scale=15)); ax.text(.61, 1.13, 'Rotor resistance increase', ha='center')
    ax.text(.2, .13, 'Load torque', ha='left', va='center'); ax.annotate('', (.8, .24), (1.0, .38), arrowprops=dict(arrowstyle='-|>', color=RED, lw=1.8, mutation_scale=16)); ax.text(1.03, .41, 'Speed decrease\n(slip increase)', color=RED, va='center')
    a = f.add_axes([.6, .02, .4, .96]); a.set_xlim(0, 7.4); a.set_ylim(0, 7.8); a.set_aspect('equal'); a.axis('off'); p = machine(a, 1.3, 1.9, 1.35, load=False, sensor=False, rings=True)
    a.add_patch(FancyBboxPatch((.9, 4.6), 3, 2.3, boxstyle='round,pad=0,rounding_size=.1', fc='#eef5fc', ec=BLUE, lw=1.4)); a.text(2.4, 7.1, 'External rheostat', ha='center', va='bottom'); wire(a, (1.25, 5.05), (1.25, 6.45))
    for k, y in enumerate((5.05, 5.75, 6.45)):
        wire(a, (1.25, y), (1.6, y)); z = np.linspace(1.6, 3.2, 13); a.plot(z, y + np.r_[0, np.tile([.16, -.16], 6)[:11], 0], color=INK, lw=2); q = p[f'r{k}']; wire(a, (3.2, y), (q[0], y), (q[0], q[1])); a.plot(q[0], q[1], 'o', color=INK, ms=8, zorder=9)
    a.plot(1.25, 5.75, 'o', color=INK, ms=8); a.annotate('', (3.0, 6.8), (1.75, 4.7), arrowprops=dict(arrowstyle='-|>', color=BLUE, lw=2.2, mutation_scale=18)); a.text(5.0, 1.9, 'Slip\nrings', va='center'); a.text(3.4, .6, 'Wound-rotor\ninduction motor', ha='center', va='top')
    for k in range(3): wire(a, (1.95 + .1 * k, 1.75), (1.8 + .1 * k, 1.0), (1.2 + .1 * k, .6 - .1 * k), color=PHASE[k], lw=2); a.lines[-1].set_zorder(9)
    return f

# ---------- starting ----------
@fig('EE362/A08_star_delta')
def star_delta():
    d = circuit(); X = (3, 5.4, 7.8)
    for k, (x, n) in enumerate(zip(X, 'ABC')):
        c = PHASE[k]; y = 7.8 - .6 * k; L(d, (0, y), (x, y), (x, 5.6), color=c); dot(d, (0, y), open=True, color=c); txt(d, (-.3, y), f'${n}$', c, ha='right'); dot(d, (x, 5.6), color=c); L(d, (x, 5.6), (x, 5.2), color=c); ind(d, (x, 5.2), (x, 3.4), c); L(d, (x, 3.4), (x, 3), color=c); dot(d, (x, 3)); txt(d, (x + .25, 5.12), f'${n}_1$', c, ha='left'); txt(d, (x + .25, 3.35), f'${n}_2$', c, ha='left')
        L(d, (x, 3), (x - .52, 1.95), lw=3.4); dot(d, (x - .55, 1.8), (x + .55, 1.8), open=True); L(d, (x - .55, 1.73), (x - .55, 1.1)); z = x + 1.15
        if k < 2: L(d, (x + .62, 1.8), (z, 1.8), (z, 5.6), (X[k + 1], 5.6), color=GREEN)
        else: L(d, (x + .62, 1.8), (z, 1.8), (z, .2), (1.6, .2), (1.6, 5.6), (3, 5.6), color=GREEN)
    L(d, (2.45, 1.1), (7.25, 1.1)); dot(d, (4.85, 1.1)); L(d, (2.3, 2.45), (7.6, 2.45), ls=':', color=GREY); txt(d, (4.0, .72), 'Start: star point (Y)'); txt(d, (5.6, -.2), 'Run: delta (Δ), $A_2$ to $B_1$, $B_2$ to $C_1$, $C_2$ to $A_1$', GREEN); txt(d, (9.3, 4.3), 'Stator\nwindings', ha='left'); return d

@fig('EE362/A08_pwm')
def pwm():
    f, ax = waves(1, 11, 5); q = np.linspace(0, 2 * np.pi, 8000); s = .88 * np.sin(q); c = 2 / np.pi * np.arcsin(np.sin(15 * q + np.pi / 2)); v = np.where(s > c, 1, -1); ax.plot(q, v, color=GREY, lw=2); ax.plot(q, s, color=BLUE, lw=3.4); axis(ax, '$v$'); xmarks(ax, {np.pi: r'$\pi$', 2 * np.pi: r'$2\pi$'}); ax.text(1.0, 1.16, 'Pulses of the inverter', color=GREY, ha='left'); ax.text(4.75, -1.2, 'Average over each carrier period', color=BLUE, ha='center'); ax.set_ylim(-1.32, 1.35); return f

@fig('EE362/A08_start_comparison')
def start_comparison():
    f, axs = plt.subplots(2, 2, figsize=(12.5, 7.4), gridspec_kw=dict(hspace=.35, wspace=.35)); w = np.linspace(0, .9999, 1500); s = 1 - w; r, x = .16, 1; Z2 = (r / s) ** 2 + x ** 2; T = r / s / Z2; I = 1 / np.sqrt(Z2); T, I = T / T.max(), I / I.max(); S = w < .82; ld = .06 + .3 * w ** 2; v = np.clip(.62 + .42 * w ** 2, 0, 1)
    k = np.argmin(np.where(w > .9, np.abs(T - ld), 9)); wr = w[k]
    for i, row in enumerate(axs):
        for j, a in enumerate(row):
            a.spines[:].set_visible(False); a.set_xticks([]); a.set_yticks([]); full = (T, I)[i]; red = np.where(S, full / 3, full) if j == 0 else full * (v ** 2 if i == 0 else v); a.plot(w, full, color=GREEN, lw=2, ls=(0, (4, 3))); a.plot(w, red, color=RED, lw=3)
            if i == 0: a.plot(w, ld, color=INK, lw=2); a.fill_between(w[:k], 0, ld[:k], color=BLUE, alpha=.18, lw=0); a.plot(wr, ld[k], 'o', color=INK, ms=8, zorder=5)
            axis(a, ('Torque', 'Current')[i], 'rpm', x=(0, 1.08), y=(0, 1.08)); a.set_title((('Star-delta start: torque', 'Soft starter: torque'), ('Star-delta start: current', 'Soft starter: current'))[i][j], fontsize=FS, y=-.17 if True else 1)
    n = lambda a, t, p, q, c=INK: note(a, t, p, q, c, fontsize=15); a = axs[0, 1]; g = lambda y, z: np.interp(z, w, y); n(a, 'Starting torque', (0, T[0]), (.24, .78), GREEN); n(a, 'Maximum torque', (.84, 1), (.62, 1.18), GREEN); n(a, 'Soft-start torque', (.62, g(T * v ** 2, .62)), (.36, .58) if False else (.2, 1.0), RED); n(a, 'Accelerating\ntorque', (.8, .6), (1.18, .84)); n(a, 'Load torque', (.62, g(ld, .62)), (.72, .06)); n(a, 'Rated\ntorque', (wr, ld[k]), (1.18, .5)); n(a, 'Synchronous\nspeed', (1, 0), (1.18, .2))
    a = axs[1, 1]; n(a, 'Maximum starting current', (.1, I[70]), (.5, 1.15), GREEN); n(a, 'Soft-start current', (.4, g(I * v, .4)), (.3, .42), RED); ir = g(I, wr); a.plot(wr, ir, 'o', color=INK, ms=8, zorder=5); n(a, 'Rated current', (wr, ir), (.6, .12)); a = axs[0, 0]; n(a, 'Direct on line', (.4, g(T, .4)), (.3, .8), GREEN); n(a, 'Star, then delta', (.3, g(T, .3) / 3), (.3, .4) if False else (.45, .37), RED); n(a, 'Load', (.7, g(ld, .7) * .6), (.5, .06)); a = axs[1, 0]; n(a, 'Star, then delta', (.4, g(I, .4) / 3), (.4, .56), RED); n(a, 'Direct on line', (.4, g(I, .4)), (.55, 1.15), GREEN); return f

@fig('EE362/A08_external_resistance')
def external_resistance():
    d = circuit(); a = wye(d, (2.6, 2), 1.7); b = wye(d, (7.6, 2), 1.7); q = ((a[0], 4.6), (a[1], a[1][1]), (a[2], .2))
    L(d, a[0], (a[0][0], 4.4), (.2, 4.4), color=RED); L(d, a[1], (.2, a[1][1]), color=ORANGE); L(d, a[2], (a[2][0], .1), (.2, .1), color=BLUE)
    for y, c in ((4.4, RED), (a[1][1], ORANGE), (.1, BLUE)): dot(d, (.2, y), open=True, color=c)
    txt(d, (.1, 2.6), 'Three-phase\nsupply', ha='center'); txt(d, (2.6, -.6), 'Stator'); txt(d, (7.6, -.6), 'Rotor'); X = (12.6, 13.9, 15.2)
    L(d, b[0], (b[0][0], 4.4), (11, 4.4)); L(d, b[2], (11, b[2][1])); L(d, b[1], (b[1][0], .1), (10.2, .1), (10.2, b[2][1] + .0) if False else (11, .1)); Y = (4.4, b[2][1], .1); R = (3.4, 2.4, 1.4)
    for k in range(3): L(d, (11, Y[k]), (11.2, Y[k])); dot(d, (11.2, Y[k]), open=True); L(d, (11.27, Y[k]), (X[k], Y[k]), (X[k], 5.2)); zig(d, (X[k], 5.2), (X[k], 7.2)); d.add(elm.Arrow().at((X[k] - .5, 5.75)).to((X[k] + .5, 6.65)).color(BLUE))
    L(d, (X[0], 7.2), (X[2], 7.2)); dot(d, (X[1], 7.2)); txt(d, (10, 2.7), 'Slip rings\nand brushes'); txt(d, (15.8, 6.2), 'External\nresistance', ha='left', color=BLUE); return d

@fig('EE362/A08_plugging')
def plugging():
    f, ax = canvas(11.5, 5, (-.6, 13.4), (0, 6)); y = 2.4
    for k, (n, h) in enumerate((('R', 3.1), ('Y', 2.4), ('B', 1.7))): ax.text(-.1, h, n, color=PHASE[k], ha='right', va='center'); ax.plot(.1, h, 'o', mfc='white', mec=PHASE[k], ms=9, mew=2, zorder=5)
    wire(ax, (.17, 3.1), (1, 3.1), (1.8, 2.4), (3.0, 2.4), color=RED); wire(ax, (.17, 2.4), (1, 2.4), (1.8, 3.1), (3.2, 3.1), color=ORANGE); wire(ax, (.17, 1.7), (3.2, 1.7), color=BLUE); ax.text(.1, 1.1, 'Supply', ha='center', va='center'); note(ax, 'Two stator leads\ninterchanged', (1.4, 2.95), (1.4, 4.5))
    from matplotlib.patches import Wedge
    ax.add_patch(Wedge((4.2, y), 1.25, 0, 360, width=.5, fc=STEEL, ec=INK, lw=1.8, zorder=3)); ax.add_patch(Circle((8, y), .95, fc=STEEL, ec=INK, lw=1.8, zorder=3)); ax.add_patch(Circle((8, y), .22, fc='white', ec=INK, lw=1.6, zorder=4))
    for k in range(12): t = np.radians(30 * k + 15); ax.add_patch(Circle((4.2 + np.cos(t), y + np.sin(t)), .14, fc=PHASE[(k // 2) % 3], ec=INK, lw=1, zorder=4)); ax.add_patch(Circle((8 + .7 * np.cos(t), y + .7 * np.sin(t)), .11, fc='#e2a87a', ec=INK, lw=1, zorder=4))
    ax.text(4.2, .9, 'Stator', ha='center', va='top'); ax.text(8, 1.2, 'Rotor', ha='center', va='top'); warrow(ax, (5.55, y), (6.95, y)); ax.text(6.2, y + .5, '$P_{ag}$ ($P_2$)', ha='center', color=BLUE); box(ax, 11, y - .55, 1.9, 1.1, 'Load'); warrow(ax, (10.9, y), (9.05, y)); ax.text(10, y + .5, '$P_m$', ha='center', color=BLUE); warrow(ax, (8, 3.45), (8, 4.75), .42, '#fbe3e6', RED); ax.text(8, 5.35, 'Both powers become heat in the rotor', color=RED, ha='center', va='center')
    return f

@fig('EE362/A08_four_quadrant')
def four_quadrant():
    f, ax = canvas(10, 7, (-7, 7), (-4, 4.9)); a = dict(arrowstyle='-|>', color=INK, lw=1.8, mutation_scale=18, shrinkA=0, shrinkB=0); ax.annotate('', (6.4, 0), (-6.4, 0), arrowprops=a); ax.annotate('', (0, 4.8), (0, -3.9), arrowprops=a); ax.text(.3, 4.6, r'$\omega_M$', fontsize=22, color=BLUE, va='center'); ax.text(6.5, -.45, '$T_M$', fontsize=22, color=RED, ha='center', va='center')
    for x, y, n, t, w, m in ((3, 2.2, 'I', 'Motoring\nclockwise', 1, 1), (-3, 2.2, 'II', 'Generating\nclockwise', 1, -1), (-3, -2.2, 'III', 'Motoring\ncounterclockwise', -1, -1), (3, -2.2, 'IV', 'Generating\ncounterclockwise', -1, 1)):
        cx = x * .62; ax.add_patch(Circle((cx, y), .62, fc=STEEL, ec=INK, lw=1.8)); ax.text(cx, y, n, ha='center', va='center', fontsize=20, fontweight='bold')
        for r, s, c in ((.95, w, BLUE), (1.35, m, RED)):
            p = np.radians(np.linspace(150, 30, 40) if s > 0 else np.linspace(30, 150, 40)); q = np.c_[cx + r * np.cos(p), y + r * np.sin(p)]; ax.plot(q[:-3, 0], q[:-3, 1], color=c, lw=2.4); ax.annotate('', q[-1], q[-6], arrowprops=dict(arrowstyle='-|>', color=c, lw=2.2, mutation_scale=18, shrinkA=0, shrinkB=0))
        ax.text(np.sign(x) * 4.9, y, t, ha='center', va='center')
    return f

def slip(conv):
    d = circuit(); r = wye(d, (4.4, 5), 1.6); s = wye(d, (10.6, 5), 1.6); txt(d, (4.4, 7.35), 'Rotor'); txt(d, (10.6, 7.35), 'Stator'); X = (3.8, 4.8, 5.8) if not conv else (3.8, 4.8, 5.8); y0 = 2.6
    L(d, r[1], (r[1][0], 3.4), (3.8, 3.4), (3.8, y0)); L(d, r[2], (r[2][0], 3.8), (4.8, 3.8), (4.8, y0)); L(d, r[0], (r[0][0], 6.8) if False else r[0], (6.5, r[0][1]), (6.5, 3.4), (5.8, 3.4), (5.8, y0))
    for k, (a, b) in enumerate(((s[0], (13.4, s[0][1])), (s[2], (13.4, s[2][1])), (s[1], None))):
        if b: L(d, a, b, color=PHASE[k]); dot(d, b, open=True, color=PHASE[k]); txt(d, (13.7, b[1]), f'$\\phi_{k + 1}$', PHASE[k], ha='left')
        else: L(d, a, (a[0], 3.2), (13.4, 3.2), color=PHASE[k]); dot(d, (13.4, 3.2), open=True, color=PHASE[k]); txt(d, (13.7, 3.2), '$\\phi_3$', PHASE[k], ha='left')
    def fat(a, b, t, tx, c=BLUE, ha='center'):
        a, b = np.array(a, float), np.array(b, float); u = (b - a) / np.hypot(*(b - a)); n = np.array([-u[1], u[0]]); m = b - .45 * u; P = [a + .16 * n, m + .16 * n, m + .36 * n, b, m - .36 * n, m - .16 * n, a - .16 * n]; e = elm.Element(); e.segments.append(schemdraw.segments.SegmentPoly([tuple(p) for p in P], fill=PALE if c == BLUE else '#fbe3e6', color=c)); d.add(e.at((0, 0)).theta(0)); txt(d, tx, t, c, ha=ha)
    fat((-1.8, 5.6), (.6, 5.6), 'Over-speed torque', (0, 6.6)); txt(d, (0, 4.6), '100 % torque energy', BLUE); fat((14.6, 5), (16.6, 5), '70 % electric\nenergy', (17, 5), ha='left'); e = elm.Element(); e.segments.append(schemdraw.segments.SegmentCircle((0, 0), .55)); d.add(e.at((1.7, 5.6)).theta(0)); d.add(elm.Arrow().at((2.25, 5.5)).to((2.24, 5.85)))
    if conv:
        blk(d, (4.8, 1.9), 3.2, 1.4, 'Converter')
        for k, y in enumerate((2.4, 1.9, 1.4)): L(d, (6.4, y), (8.2, y), color=PHASE[k]); dot(d, (8.2, y), open=True, color=PHASE[k]); txt(d, (8.5, y), f'$\\phi_{k + 1}$', PHASE[k], ha='left')
        fat((9.5, 1.9), (11.5, 1.9), '30 % electric energy', (11.8, 1.9), ha='left')
    else:
        for x in X: zig(d, (x, y0), (x, .8))
        L(d, (X[0], .8), (X[2], .8)); dot(d, (X[1], .8)); fat((6.5, 1.7), (8.5, 1.7), '30 % waste heat', (8.8, 1.7), RED, 'left')
    return d
@fig('EE362/A08_rotor_resistance_wind')
def slip1(): return slip(False)
@fig('EE362/A08_slip_recovery')
def slip2(): return slip(True)

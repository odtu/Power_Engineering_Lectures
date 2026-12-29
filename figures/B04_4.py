"""Package B04, EE361/26 DC motors and generators"""
from B04_lib import *

@fig('EE361/B04_efficiency')
def efficiency():
    """shunt motor of the example at the end of the lecture: 200 V, 0.24 ohm, 5 A field, 250 W friction"""
    Vt, R, If, Pr = 200., .24, 5., 250.; i = np.linspace(1.5, 130, 2000); Pin = Vt * (i + If); Pc = Vt * If + Pr; loss = i * i * R + Pc; eta = 100 * (Pin - loss) / Pin; m = eta.argmax(); r = 54.9; e = lambda x: 100 * (1 - (x * x * R + Pc) / (Vt * (x + If)))
    print('max eta', eta[m], 'at', i[m], 'I2R', i[m] ** 2 * R, 'equal at', np.sqrt(Pc / R), e(np.sqrt(Pc / R)), 'rated', e(r)); f, (a, b) = chart(2, 8.4, 6.8, [1.2, 1]); a.plot(i, eta, color=INK); b.plot(i, 0 * i + Pc / 1e3, color=PURPLE); b.plot(i, i * i * R / 1e3, color=RED); a.set_ylabel('Efficiency (%)'); b.set_ylabel('Loss (kW)'); b.set_xlabel('Armature current $I_a$ (A)'); a.set_ylim(0, 100); b.set_ylim(0, 3.2); a.set_xlim(0, 130)
    a.plot(r, e(r), 'o', color=RED, ms=9, zorder=5); a.annotate(f'rated: {e(r):.1f} %', (r, e(r)), (0, -26), textcoords='offset points', color=RED, ha='center'); q = np.sqrt(Pc / R); b.plot(q, Pc / 1e3, 'o', color=INK, ms=9, zorder=5); [dash(z, [q, q], [0, 100 if z is a else Pc / 1e3]) for z in (a, b)]; b.text(4, Pc / 1e3 + .12, 'constant: field, friction', color=PURPLE); b.text(96, 2.62, '$I_a^2R_a$', color=RED, ha='right'); return f
@fig('EE361/B04_generator_flow')
def generator_flow():
    f, ax = canvas(12, 5.4, (0, 13), (-.2, 5.6)); band(ax, [1.5, 3.7, 6.3, 8.9], [2.7, 2.25, 1.75, 1.3], ['$T_{sh}\\omega_m$', '$E_aI_a$', '$V_tI_a$', '$V_tI_t$'], ['$P_{rot}$ = 0.3\nfriction, windage\nand core loss', '$I_a^2R_a$ = 0.5\narmature copper\nloss', '$V_tI_f$ = 0.4\nfield copper\nloss'], end=11, start='shaft\n11.2 kW', tip='10 kW')
    for a, b, t in ((1.5, 3.7, 'mechanical'), (3.7, 11, 'electrical')): ax.annotate('', (b, 5.15), (a, 5.15), arrowprops=dict(arrowstyle='<|-|>', color=GREY, lw=1.2, shrinkA=0, shrinkB=0)); ax.text((a + b) / 2, 5.38, t, color=GREY, ha='center', va='center', fontsize=16)
    return f
@fig('EE361/B04_linear_flux')
def linear_flux():
    from scipy.interpolate import PchipInterpolator
    q = np.array([(0, 14), (.25, 50), (.5, 100), (.75, 154), (1, 200), (1.15, 215), (1.5, 243), (2, 267), (2.5, 278)]); g = PchipInterpolator(*q.T); t = np.linspace(0, 2.5, 300); f, a = plot(8.2, 6.6, 'Field current $I_f$ (A)', 'Induced voltage $E_a$ (V)'); a.plot(t, g(t), color=BLUE, lw=3); a.plot([0, 2.05], [0, 410], color=GREEN, ls=(0, (6, 3))); a.text(1.55, 345, '$E_a = K_a\\omega_mK_f\\,I_f$', color=GREEN, ha='right')
    a.annotate('', (2, 400), (2, 267), arrowprops=dict(arrowstyle='<|-|>', color=RED, lw=1.6, mutation_scale=15, shrinkA=0, shrinkB=3)); a.text(2.05, 330, '400 V\nnot 267 V', color=RED, va='center'); a.axvspan(0, 1, color=GREEN, alpha=.07, lw=0); a.text(.5, 14, 'linear region', color=GREEN, ha='center', va='bottom'); a.text(2.48, 250, 'measured, 1200 rpm', color=BLUE, ha='right', va='top'); a.set_xlim(0, 2.6); a.set_ylim(0, 430); return f
@fig('EE361/B04_load_step')
def load_step():
    t = np.linspace(-.05, .35, 40001); T0 = .5 * TR; w, i = run(t, V, lambda x, *_: T0 if x < 0 else TR, .4, w=(V - RA * 25) / K); f, (a, b, c) = chart(3, 8.4, 7.6, [1, 1, 1]); a.plot(t, np.where(t < 0, T0, TR), color=GREY, ls=(0, (6, 3))); a.plot(t, K * i, color=ORANGE); b.plot(t, K * w, color=GREEN); c.plot(t, i, color=RED); a.set_ylabel('Torque (Nm)'); b.set_ylabel('$E_a$ (V)', color=GREEN); c.set_ylabel('$I_a$ (A)', color=RED); c.set_xlabel('Time (s)')
    a.text(.012, 63, 'load', color=GREY); a.text(.06, 40, 'motor', color=ORANGE); a.set_ylim(20, 72); b.set_ylim(188, 197); c.set_ylim(15, 58); c.set_xlim(-.05, .35); b.text(.345, 191.0, f'speed {w[0] * RPM:.0f} → {w[-1] * RPM:.0f} rpm', ha='right', va='bottom'); print(w[0] * RPM, w[-1] * RPM); return f
@fig('EE361/B04_speed_regulation')
def speed_regulation():
    f, a = plot(8.2, 6, 'Torque (Nm)', 'Speed (rpm)'); t = np.array((0, 75)); a.plot(t, (W0 - RA * t / K ** 2) * RPM, color=INK); n0 = W0 * RPM; dash(a, [0, 75], [n0, n0]); dash(a, [0, TR, TR], [1500, 1500, 1200]); a.plot(TR, 1500, 'o', color=RED, ms=10, zorder=5); a.plot(0, n0, 'o', color=INK, ms=10, zorder=5, clip_on=False); a.annotate('', (TR, n0), (TR, 1500), arrowprops=dict(arrowstyle='<|-|>', color=RED, lw=1.8, mutation_scale=15, shrinkA=0, shrinkB=5)); note(a, '79 rpm = 5.3 %', (TR, 1540), (44, 1445), RED)
    a.text(1, n0 + 6, '$\\omega_0$: 1579 rpm'); a.text(1, 1494, '$\\omega_{rated}$: 1500 rpm', va='top'); a.text(TR + 1.5, 1412, 'full load', color=GREY); a.set_xlim(0, 75); a.set_ylim(1400, 1610); return f
@fig('EE361/B04_voltage_regulation')
def voltage_regulation():
    f, a = plot(8.2, 6, 'Load current (% of rated)', 'Terminal voltage $V_t$ (V)'); q = np.linspace(0, 120, 200); v = lambda p: 230 - 10 * p / 100 - 5 * (p / 100) ** 2; a.plot(q, v(q), color=BLUE); dash(a, [0, 120], [230, 230]); dash(a, [0, 100, 100], [215, 215, 200]); a.plot(100, 215, 'o', color=RED, ms=10, zorder=5); a.plot(0, 230, 'o', color=INK, ms=10, zorder=5, clip_on=False); a.annotate('', (100, 230), (100, 215), arrowprops=dict(arrowstyle='<|-|>', color=RED, lw=1.8, mutation_scale=15, shrinkA=0, shrinkB=5)); note(a, '15 V = 7.0 %', (100, 224), (62, 208.5), RED); a.text(1.5, 230.8, '$V_{t(no-load)}$ = 230 V'); a.text(1.5, 214.4, '$V_{t(full-load)}$ = 215 V', va='top'); a.set_xlim(0, 120); a.set_ylim(204, 234); return f

# ---------- armature reaction ----------
@fig('EE361/B04_pole_reaction')
def pole_reaction():
    """flux density under the N pole over the height of the pole face, linear and with saturated iron"""
    f, axs = plt.subplots(1, 3, figsize=(11, 6.4), gridspec_kw=dict(wspace=.08)); y = np.linspace(-1, 1, 400); arm = .5 * y; lin = 1 + arm; sat = np.where(lin > 1.1, 1.1 + .35 * (1 - np.exp(-(lin - 1.1) / .35)) * .55, lin); print('mean flux', np.trapezoid(sat, y) / 2, 'top', sat[-1], 'bottom', sat[0])
    for ax, b, c, n in zip(axs, (0 * y + 1, arm, sat), (BLUE, PURPLE, GREEN), ('main field', 'armature field', 'total')):
        ax.set_xlim(-.95, 1.75); ax.set_ylim(-1.75, 1.6); ax.axis('off'); X = 0 if n != 'armature field' else .35; ax.add_patch(Polygon([(-.9, -.6), (-.45, -.6), (-.3, -1), (-.12, -1), (-.12, 1), (-.3, 1), (-.45, .6), (-.9, .6)], fc=STEEL, ec=INK, lw=1.6)); ax.text(-.52, 0, 'N', ha='center', va='center', fontweight='bold', fontsize=20)
        ax.plot(X + b, y, color=c); ax.plot([X, X], [-1.05, 1.05], color=INK, lw=1.3); ax.fill_betweenx(y, X, X + b, color=c, alpha=.12, lw=0); ax.text(.45, -1.5, n, color=c, ha='center', fontweight='bold')
        for q in np.linspace(-.9, .9, 7):
            e = np.interp(q, y, b)
            if abs(e) > .12: ax.annotate('', (X + e, q), (X, q), arrowprops=dict(arrowstyle='-|>', color=c, lw=2, mutation_scale=14, shrinkA=0, shrinkB=0))
        if n == 'total': ax.plot(lin, y, color=GREY, ls=(0, (5, 4)), lw=1.6); ax.fill_betweenx(y, sat, lin, color=RED, alpha=.4, lw=0); ax.text(1.72, 1.12, 'lost by\nsaturation', color=RED, ha='right', va='bottom', fontsize=16)
    axs[1].text(.45, 1.12, 'adds', color=PURPLE, ha='center', va='bottom'); axs[1].text(.45, -1.08, 'subtracts', color=PURPLE, ha='center', va='top'); return f
@fig('EE361/B04_interpoles')
def interpoles():
    """motor turning anticlockwise: armature field down, interpoles and compensating winding up"""
    f, ax = canvas(10, 7, (-6.5, 6.5), (-3.9, 4.6)); dc_section(ax, s=-1, names=False)
    for k in (-1, 1):
        ax.text(k * 2.86, 0, 'N' if k < 0 else 'S', ha='center', va='center', fontweight='bold', fontsize=18, zorder=6)
        for a in (-40, -20, 0, 20, 40): p = np.radians(a); sign(ax, k * 2.05 * np.cos(p), 2.05 * np.sin(p), -k, r=.13, color=GREEN)
    for t in (1, -1):
        ax.add_patch(Rectangle((-.24, 1.84 if t > 0 else -3.14), .48, 1.3, fc='#e3cdef', ec=INK, lw=1.6, zorder=2)); ax.text(0, t * 2.12, 'S' if t > 0 else 'N', ha='center', va='center', fontsize=14, fontweight='bold', zorder=5)
        for k in (-1, 1): ax.add_patch(Rectangle((k * .44 - .17, t * 2.6 - .3), .34, .6, fc=COPPER, ec=INK, lw=1.2, zorder=2.5)); [sign(ax, k * .44, t * 2.6 + q, -k, r=.12, color=PURPLE) for q in (-.14, .14)]
    vec(ax, (0, 1.05), (0, -1.05), color=RED, lw=3.2); ax.text(.18, -.75, 'armature\nfield', color=RED, ha='left', va='center', fontsize=14, zorder=9)
    turn(ax, (0, 0), 1.18, 150, 212, INK, 2.2)
    for t, p, q, c, h in (('Interpole:\nreverses the current\nin the switched coil', (.24, 3.0), (3.1, 4.0), PURPLE, 'left'), ('Compensating\nwinding: cancels the\nfield under the pole', (-1.93, .72), (-3.75, 3.0), GREEN, 'right'), ('Field winding', (2.75, -1.15), (3.9, -2.6), '#8a4b10', 'left')): ax.annotate(t, p, q, color=c, ha=h, va='center', fontsize=16, arrowprops=dict(arrowstyle='-', color=c, lw=1.3), zorder=9)
    return f

# ---------- series motor ----------
RS_, KS = .3, 185 / (WR * 50)
@fig('EE361/B04_series_shunt')
def series_shunt():
    T = KS * 50 ** 2; x = np.linspace(.03, 3, 800); w = V / np.sqrt(KS * T * x) - RS_ / KS; f, a = plot(8.4, 6.6, 'Torque / rated torque', 'Speed (rpm)'); a.plot(x, w * RPM, color=RED); a.plot([0, 3], [W0 * RPM, (W0 - RA * 3 * TR / K ** 2) * RPM], color=BLUE); a.plot(1, 1500, 'o', color=INK, ms=10, zorder=5); print('KS', KS, 'T', T, 'n at 5 A', (V - RS_ * 5) / (KS * 5) * RPM, 'T at 5 A', KS * 25 / T, 'n at 0.1', np.interp(.1, x, w) * RPM)
    a.text(.42, 3950, 'series', color=RED); a.text(2.95, 1500, 'shunt', color=BLUE, ha='right'); a.annotate('light load: runs away', (.12, np.interp(.12, x, w) * RPM), (.55, 5300), color=RED, va='center', arrowprops=dict(arrowstyle='-', color=RED, lw=1.1)); note(a, 'rated: 50 A, 1500 rpm', (1, 1500), (1.55, 2600)); y = V / np.sqrt(KS * T * 2) - RS_ / KS; a.plot(2, y * RPM, 'o', color=RED, ms=9, zorder=5); a.annotate('71 A', (2, y * RPM), (0, -26), textcoords='offset points', color=RED, ha='center'); a.plot(2, (W0 - RA * 2 * TR / K ** 2) * RPM, 'o', color=BLUE, ms=9, zorder=5); a.annotate('100 A', (2, (W0 - RA * 2 * TR / K ** 2) * RPM), (0, 12), textcoords='offset points', color=BLUE, ha='center'); print('2T: n', y * RPM); a.set_xlim(0, 3); a.set_ylim(0, 6000); return f
@fig('EE361/B04_series_generator_curve')
def series_generator_curve():
    i = np.linspace(0, 2.6, 500); E = .05 + 1.15 * (1 - np.exp(-(i / .62) ** 1.3)); v = E - .22 * i - .02 * i ** 2; f, a = plt.subplots(figsize=(7.6, 6)); axes0(a, 2.95, 1.42, 'Load current $I_L = I_a = I_f$', ''); a.plot(i, E, color=GREEN); a.plot(i, v, color=BLUE); a.text(2.62, E[-1], '$E_a$', color=GREEN, va='center'); a.text(2.62, v[-1], '$V_t$', color=BLUE, va='center'); a.annotate('', (2.1, np.interp(2.1, i, v)), (2.1, np.interp(2.1, i, E)), arrowprops=dict(arrowstyle='<|-|>', color=RED, lw=1.5, mutation_scale=13, shrinkA=0, shrinkB=0)); a.text(2.05, .97, '$I_a(R_a+R_f)$', color=RED, ha='right', va='center'); note(a, 'remanence only', (0, .05), (.8, .16)); a.text(-.05, .75, 'Voltage', rotation=90, ha='right', va='center'); a.set_xlim(-.2, 3); a.set_ylim(-.15, 1.45); return f

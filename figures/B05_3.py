from kit import *
# EE361/21: step-down converter, the lecture's example: 100 V to 50 V, 10 A, 250 uH, 100 uF, 50 kHz
Vd, Vo, Io, Lh, Cf, fs = 100., 50., 10., 250e-6, 100e-6, 50e3
def _clean(a): a.spines[:].set_visible(False); a.set_xticks([]); a.set_yticks([])

@fig('EE361/B05_battery_levels')
def battery_levels():
    """a lithium cell and three supplies made from it"""
    f, a = plt.subplots(figsize=(8.4, 5.6)); a.spines[['top', 'right']].set_visible(False); x = np.linspace(0, 100, 500)
    v = np.interp(x, [0, 5, 20, 45, 70, 85, 93, 100], [4.2, 4.05, 3.9, 3.7, 3.55, 3.4, 3.2, 2.8]); from scipy.ndimage import gaussian_filter1d; v = gaussian_filter1d(v, 14, mode='nearest')
    a.plot(x, v, color=INK, lw=3.4); a.set_xlim(0, 100); a.set_ylim(0, 5.8); a.set_xlabel('Discharged (%)'); a.set_ylabel('Voltage (V)'); a.grid(color=SOFT); a.set_axisbelow(True); a.text(3, 4.32, 'battery', va='bottom', fontsize=18)
    for y, n, c in ((5, 'Boost: 5 V, USB output', RED), (3.3, 'Buck-boost: 3.3 V, radio and memory', PURPLE), (1, 'Buck: 1 V, processor', BLUE)): a.plot([0, 100], [y, y], color=c, ls=(0, (7, 4))); a.text(50, y + (.1 if y != 3.3 else -.12), n, color=c, ha='center', va='bottom' if y != 3.3 else 'top', fontsize=18)
    return f

@fig('EE361/B05_duty')
def duty():
    """three duty cycles and their averages"""
    f, axs = plt.subplots(3, 1, figsize=(8, 7.6), gridspec_kw=dict(hspace=.42)); t = np.linspace(0, 3, 6001)
    for a, D in zip(axs, (.25, .5, .75)):
        _clean(a); v = np.where(t % 1 < D, 1., 0); v[-1] = 0; a.plot(t, v, color=BLUE); shade(a, t, v, color=BLUE); a.plot([0, 3], [D, D], color=GREEN, ls=(0, (7, 4))); axis(a, '$v_o$', '$t$', x=(0, 3), y=(0, 1.22)); ymark(a, 1, '$V_d$'); a.text(3.04, D, f'$V_o$ = {100*D:.0f} V', color=GREEN, va='center', ha='left'); a.set_title(f'D = {D}', loc='left', x=.04, fontsize=18, fontweight='bold', pad=0); a.set_xlim(-.03, 3.7)
    a = axs[2]; [a.annotate('', (q, -.2), (p, -.2), arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=1.2, mutation_scale=11, shrinkA=0, shrinkB=0), annotation_clip=False) for p, q in ((0, .75), (1, 2))]; a.text(.375, -.26, '$t_{on}$', ha='center', va='top'); a.text(1.5, -.26, '$T_s$', ha='center', va='top'); return f

def _wave(D, n=2):
    """piecewise linear inductor voltage and current over n periods, T = 1"""
    t = np.linspace(0, n, 4000 * n + 1); return t, np.where(t % 1 < D, 1 - D, -D), np.where(t % 1 < D, t % 1 / D, (1 - t % 1) / (1 - D)) - .5

@fig('EE361/B05_volt_second')
def volt_second():
    """volt-second balance"""
    D = .4; t, v, i = _wave(D); v[-1] = -D; f, (a, b) = plt.subplots(2, 1, figsize=(8, 7), gridspec_kw=dict(hspace=.35)); [_clean(q) for q in (a, b)]
    a.plot(t, v, color=BLUE); shade(a, t, np.maximum(v, 0), color=BLUE, alpha=.2); shade(a, t, np.minimum(v, 0), color=RED, alpha=.2); axis(a, '$v_L$', '$t$', x=(0, 2), y=(-D, .78)); ymark(a, 1 - D, '$V_d-V_o$'); ymark(a, -D, '$-V_o$')
    a.text(D / 2, .3, 'A', ha='center', va='center', fontsize=22, color=BLUE); a.text((1 + D) / 2, -.2, 'B', ha='center', va='center', fontsize=22, color=RED); a.text(1.7, .3, 'A = B', ha='center', va='center', fontsize=20)
    b.plot(t, 1.6 + .5 * 2 * i * .8, color=RED); b.plot([0, 2], [1.6, 1.6], color=GREY, lw=1.6, ls=(0, (6, 4))); axis(b, '$i_L$', '$t$', x=(0, 2), y=(0, 2)); ymark(b, 1.6, '$I_o$')
    b.text(.2, .75, '$\\frac{V_d-V_o}{L}$', color=RED, ha='center', fontsize=21); b.text(.7, .75, '$-\\frac{V_o}{L}$', color=RED, ha='center', fontsize=21)
    for q, h in ((a, 1 - D), (b, 2.)): [q.plot([x, x], [-D if q is a else 0, h], color=GREY, lw=1.1, ls=(0, (4, 4)), zorder=0) for x in (D, 1)]
    for x0, x1, n in ((0, D, '$DT_s$'), (D, 1, '$(1-D)T_s$')): b.annotate('', (x1, -.22), (x0, -.22), arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=1.2, mutation_scale=11, shrinkA=0, shrinkB=0), annotation_clip=False); b.text((x0 + x1) / 2, -.3, n, ha='center', va='top')
    return f

@fig('EE361/B05_buck_currents')
def buck_currents():
    """source, diode and inductor current of the example with D = 0.5"""
    D = Vo / Vd; t, _, i = _wave(D, 3); T = 1 / fs; di = Vd * D * (1 - D) / (Lh * fs); i = Io + di * i; on = t % 1 < D; on[-1] = False; f, axs = plt.subplots(3, 1, figsize=(8, 7.2), sharex=True, gridspec_kw=dict(hspace=.35)); print('dI', di)
    for a, y, c, n, m in zip(axs, (np.where(on, i, 0), np.where(on, 0, i), i), (RED, PURPLE, RED), ('$i_d$', '$i_D$', '$i_L$'), ('$I_d$ = 5 A', '5 A', '$I_o$ = 10 A')):
        _clean(a); a.plot(t, y, color=c); shade(a, t, y, color=c, alpha=.13); av = y[:-1].mean(); print(n, av); a.plot([0, 3], [av, av], color=GREEN, ls=(0, (7, 4))); axis(a, n, '$t$', x=(0, 3), y=(0, 11)); a.text(3.05, av + .3, m, color=GREEN, va='center'); a.set_xlim(-.03, 3.75)
    for a, n in zip(axs, ('source', 'diode', 'inductor = source + diode')): a.set_title(n, loc='left', x=.05, fontsize=16, pad=0)
    return f

def _sim(r=0.):
    """output ripple of the example, steady state: capacitor current is the ripple of i_L; resistive load neglected in the ripple"""
    D = Vo / Vd; di = Vd * D * (1 - D) / (Lh * fs); t, _, i = _wave(D, 2); ic = di * i; h = (t[1] - t[0]) / fs; vc = np.cumsum(ic) * h / Cf; vc -= vc[:-1].mean(); return t / fs * 1e6, ic, vc + r * ic, vc

@fig('EE361/B05_ripple_current')
def ripple_current():
    """current ripple against the duty cycle"""
    f, a = plot(7.6, 5.8, 'Duty cycle $D$', '$\\Delta i_L$ (A)'); D = np.linspace(0, 1, 300)
    for k, c, n in ((1, RED, '50 kHz'), (2, ORANGE, '100 kHz')): y = Vd * D * (1 - D) / (Lh * fs * k); a.plot(D, y, color=c); a.text(.5, y.max() + .06, f'{n}: {y.max():.0f} A' , color=c, ha='center', va='bottom')
    a.set_xlim(0, 1); a.set_ylim(0, 2.4); return f

@fig('EE361/B05_ripple_wave')
def ripple_wave():
    """inductor ripple, charge into the capacitor, output ripple without and with 30 mohm ESR"""
    t, ic, v, vc = _sim(30e-3); f, (a, b) = plt.subplots(2, 1, figsize=(8, 6.8), sharex=True, gridspec_kw=dict(hspace=.18)); a.plot(t, ic, color=RED); a.axhline(0, color=INK, lw=1.2); k = (t >= 5) & (t <= 15); shade(a, t[k], ic[k]); a.text(10, .28, '$\\Delta Q$', color=RED, ha='center', va='center', fontsize=20)
    b.plot(t, 1e3 * vc, color=BLUE); b.plot(t, 1e3 * v, color=PURPLE, ls=(0, (6, 3))); print('ideal pp mV', np.ptp(vc) * 1e3, 'with ESR', np.ptp(v) * 1e3)
    for q in (a, b): q.spines[['top', 'right']].set_visible(False); q.grid(color=SOFT); q.set_axisbelow(True); q.set_xlim(0, 40)
    a.set_ylim(-1.35, 1.35); a.set_ylabel('$i_C = i_L - I_o$ (A)', color=RED); b.set_ylabel('$v_o - V_o$ (mV)', color=BLUE); b.set_xlabel('Time (µs)'); b.set_ylim(-45, 62);
    b.text(39.5, 60, 'with 30 mΩ in the capacitor', color=PURPLE, ha='right', va='top', fontsize=16); b.text(1, 60, 'ideal capacitor', color=BLUE, ha='left', va='top', fontsize=16); return f

@fig('EE361/B05_real_buck')
def real_buck():
    """buck converter with the elements that cause the losses"""
    d = circuit(fontsize=19); S = PURPLE; W = lambda *p, c=INK: [d.add(elm.Line().at(a).to(b).color(c)) for a, b in zip(p[:-1], p[1:])]
    d += elm.SourceV().endpoints((0, 0), (0, 5)).label('$V_d$', loc='top', color=BLUE); W((0, 5), (.6, 5)); d += elm.Resistor().endpoints((.6, 5), (3, 5)).color(S).label('$R_{DS}$', color=S)
    d += elm.Switch().endpoints((3, 5), (5, 5)); d += elm.Dot().at((5, 5)); W((5, 5), (5, 4.4)); y = 3.6
    W((5, 4.4), (5, y + .1), c=S); W((4.75, y + .1), (5.25, y + .1), c=S); W((4.5, y - .1), (5.5, y - .1), c=S); W((5, y - .1), (5, 2.8), c=S); d += elm.Label().at((4.3, y)).label('$V_F$', color=S, halign='right', valign='center'); d += elm.Label().at((5.3, y - .45)).label('+', color=S, halign='left', valign='center')
    d += elm.Diode().endpoints((5, 0), (5, 2.8)); d += elm.Dot().at((5, 0)); d += elm.Inductor2(loops=4).endpoints((5, 5), (7.8, 5)).label('$L$'); d += elm.Resistor().endpoints((7.8, 5), (10.2, 5)).color(S).label('$r_L$', color=S); W((10.2, 5), (12.6, 5)); d += elm.Dot().at((10.8, 5)); d += elm.Capacitor().endpoints((10.8, 5), (10.8, 0)).label('$C$', loc='top'); d += elm.Dot().at((10.8, 0)); d += elm.Resistor().endpoints((12.6, 5), (12.6, 0)); W((12.6, 0), (0, 0)); pm(d, (13.4, 4.2), (13.4, .8), '$V_o$'); arrow(d, (8.2, 5.95 + .35), (9.6, 6.3), color=RED, label='$I_o$'); return d

@fig('EE361/B05_buck_losses')
def buck_losses():
    """loss of the 500 W example, item by item"""
    D = .5; it = (('Diode $V_F$', .9 * Io * (1 - D)), ('Inductor $r_L$', .03 * Io**2), ('Switch $R_{DS}$', .05 * Io**2 * D), ('Switching', .5 * Vd * Io * 100e-9 * fs)); s = sum(q[1] for q in it); print(it, s, 'eta', 500 / (500 + s))
    f, a = plt.subplots(figsize=(8, 4.8)); a.spines[['top', 'right', 'bottom']].set_visible(False); a.set_xticks([])
    for k, (n, y) in enumerate(it): a.barh(k, y, color=PURPLE if k < 3 else ORANGE, height=.62); a.text(y + .1, k, f'{y:.1f} W', va='center')
    a.set_yticks(range(4)); a.set_yticklabels([q[0] for q in it], fontsize=18); a.invert_yaxis(); a.tick_params(length=0); a.set_xlim(0, 5.6); return f

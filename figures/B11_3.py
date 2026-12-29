"""EE463/07 Review of DC/DC Converters"""
from kit import *
DASH = (0, (5, 4)); RIP = '#e8909f'
def _clean(*axs):
    for a in axs: a.spines[['top', 'right']].set_visible(False); a.grid(color=SOFT); a.set_axisbelow(True)
def _tri(t, D, lo, hi):
    """periodic triangle: rises during D, falls during 1-D (time in periods)"""
    x = t % 1; return np.where(x < D, lo + (hi - lo) * x / D, hi - (hi - lo) * (x - D) / (1 - D))
def _two(t, a_, b_, Ia, Ib, na, nb, la, lb, D, top):
    f, (a, b) = waves(2, w=8.2, h=3); a.plot(t, a_, color=RED); b.plot(t, b_, color=RED); shade(b, t, b_)
    for q, I, n in ((a, Ia, la), (b, Ib, lb)): q.plot([0, t[-1]], [I, I], color=GREY, lw=1.5, ls=DASH)
    axis(a, na, '$t$', y=(0, top)); axis(b, nb, '$t$', y=(0, top)); ymark(a, Ia, la); ymark(b, Ib, lb)
    for x in range(3):
        for q in (a, b): q.axvspan(x, min(x + D, 2.5), color=GREY, alpha=.12, lw=0)
    a.text(D / 2, top * 1.05, 'on', ha='center', color=GREY); a.text((1 + D) / 2, top * 1.05, 'off', ha='center', color=GREY); return f, a, b

@fig('EE463/B11_buck_currents')
def buck_currents():
    """24 V to 12 V, 5 A: inductor and input current"""
    t = np.linspace(0, 2.5, 6000)[:-1]; D = .5; i = _tri(t, D, 4.5, 5.5); return _two(t, i, np.where(t % 1 < D, i, 0), 5, 2.5, '$i_L$', '$i_d$', '$I_o$', '$I_d$', D, 5.8)[0]
@fig('EE463/B11_boost_currents')
def boost_currents():
    """12 V to 48 V, 1 A: inductor and diode current"""
    t = np.linspace(0, 2.5, 6000)[:-1]; D = .75; i = _tri(t, D, 3.6, 4.4); return _two(t, i, np.where(t % 1 >= D, i, 0), 4, 1, '$i_L$', '$i_D$', '$I_d$', '$I_o$', D, 4.7)[0]

@fig('EE463/B11_buck_losses')
def buck_losses():
    d = circuit(fontsize=20); S = PURPLE; ln = lambda *p: [d.add(elm.Line().at(a).to(b)) for a, b in zip(p[:-1], p[1:])]
    d += elm.SourceV().endpoints((0, 0), (0, 4)).label('$V_d$', loc='top', color=BLUE); d += elm.Line().at((0, 4)).to((.6, 4)); d += elm.Switch().endpoints((.6, 4), (2.4, 4)); d += elm.SourceV().endpoints((3.9, 4), (2.4, 4)).color(S).label('$V_{on}$', color=S, loc='bottom'); ln((3.9, 4), (5, 4)); d += elm.Dot().at((5, 4))
    d += elm.Diode().endpoints((5, 0), (5, 1.7)); d += elm.SourceV().endpoints((5, 3.3), (5, 1.7)).color(S).label('$V_F$', color=S, loc='top'); ln((5, 3.3), (5, 4)); d += elm.Dot().at((5, 0))
    d += elm.Inductor2(loops=4).endpoints((5, 4), (7.4, 4)).label('$L$'); d += elm.Resistor().endpoints((7.4, 4), (9.4, 4)).color(S).label('$r_L$', color=S); ln((9.4, 4), (10.2, 4)); d += elm.Dot().at((10.2, 4)); d += elm.Capacitor().endpoints((10.2, 4), (10.2, 0)); d += elm.Dot().at((10.2, 0)); w = elm.Line().at((10.2, 4)).to((12.4, 4)); d += w; d += elm.CurrentLabelInline(direction='in', start=True, ofst=-.9).at(w).label('$I_o$', color=RED).color(RED); d += elm.Resistor().endpoints((12.4, 4), (12.4, 0)); ln((12.4, 0), (0, 0)); pm(d, (13.4, 3.5), (13.4, .5), '$V_o$'); return d

@fig('EE463/B11_dcm_loads')
def dcm_loads():
    """24 V, D = 0.5, 30 uH, 100 kHz: load current 1.6 A, 1 A (boundary), 0.4 A (solved, DCM)"""
    Vd, D, L, T = 24., .5, 30e-6, 1e-5; t = np.linspace(0, 2.2, 4000); f, axs = plt.subplots(3, 1, figsize=(8, 7), sharex=True, sharey=True, gridspec_kw=dict(hspace=.22)); Im = T * Vd / 8 / L
    for a, Io, n, c in zip(axs, (1.6, 1.0, .4), ('$I_o > I_{LB}$: continuous', '$I_o = I_{LB}$: boundary', '$I_o < I_{LB}$: discontinuous'), (GREEN, INK, RED)):
        if Io >= Im * .999: Vo = D * Vd; d = (Vd - Vo) * D * T / L; i = _tri(t, D, Io - d / 2, Io + d / 2)
        else: Vo = Vd * D * D / (D * D + Io / Im / 4); pk = (Vd - Vo) * D * T / L; d1 = D * (Vd - Vo) / Vo; x = t % 1; i = np.where(x < D, pk * x / D, np.maximum(0, pk * (1 - (x - D) / d1))); print('DCM Vo', Vo, 'pk', pk, 'd1', d1, 'avg', i[t < 2].mean())
        a.plot(t, i, color=c); a.axhline(Io, color=GREY, lw=1.4, ls=DASH); a.text(2.2, 2.68, n + (',  $V_o$ = %.0f V' % Vo), color=c, ha='right', va='bottom'); a.set_ylabel('$i_L$ (A)'); a.set_ylim(0, 2.9); a.set_xlim(0, 2.2); _clean(a)
    axs[-1].set_xlabel('Time ($T_s$)'); return f

@fig('EE463/B11_lmin')
def lmin():
    """24 V to 12 V, 12 ohm, 100 kHz: Lmin = 30 uH"""
    t = np.linspace(0, 2, 4000); f, a = plot(8, 5.4, 'Time (µs)', '$i_L$ (A)')
    for L, c, n in ((30, RED, '$L_{min}$ = 30 µH'), (60, ORANGE, '60 µH'), (150, BLUE, '150 µH')): d = 12 * .5 / (L * 1e-6 * 1e5); print(L, 'ripple', d); a.plot(t * 10, _tri(t, .5, 1 - d / 2, 1 + d / 2), color=c, label=n)
    a.axhline(1, color=GREY, lw=1.4, ls=DASH); a.set_xlim(0, 20); a.set_ylim(0, 2.6); a.legend(frameon=False, ncol=3, loc='upper center', columnspacing=1.1, handlelength=1.2); a.text(19.9, 1.03, '$I_o$', color=GREY, ha='right', va='bottom'); return f

@fig('EE463/B11_dcm_area')
def dcm_area():
    """inductor current in DCM with its average"""
    D, d1 = .45, .33; pk = 1; Io = pk * (D + d1) / 2; f, a = waves(1, w=8.2, h=4.8); a.plot([0, D, D + d1, 1, 1 + D * .6], [0, pk, 0, 0, pk * .6], color=RED); a.fill_between([0, D, D + d1], [0, pk, 0], color=RED, alpha=.16, lw=0); a.plot([0, 1.27], [Io, Io], color=GREY, lw=1.5, ls=DASH); axis(a, '$i_L$', '$t$', x=(0, 1.3), y=(0, 1.02)); ymark(a, Io, '$I_o$'); ymark(a, pk, '$i_{L,peak}$', x1=D)
    a.plot([D, D], [0, pk], color=GREY, lw=1.1, ls=DASH); a.plot([1, 1], [-.22, 0], color=GREY, lw=1.1)
    for x0, x1, n in ((0, D, '$DT_s$'), (D, D + d1, '$\\Delta_1T_s$'), (D + d1, 1, '$\\Delta_2T_s$')): dim(a, x0, x1, -.07, n, above=False)
    a.set_ylim(-.26, 1.2); note(a, 'slope $\\dfrac{V_d-V_o}{L}$', (.3, .3 / D), (.16, .8), color=BLUE); note(a, 'slope $-\\dfrac{V_o}{L}$', (.6, 1 - (.6 - D) / d1), (.8, .85), color=BLUE); return f

@fig('EE463/B11_ripple_charge')
def ripple_charge():
    """capacitor current, its positive area, and the exact output ripple"""
    D = .5; t = np.linspace(0, 1.5, 6001); i = _tri(t, D, -.5, .5); v = np.cumsum(i) * (t[1] - t[0]); v -= (v.max() + v.min()) / 2; print('pp / (di T/8)', (v.max() - v.min()) * 8)
    f, (a, b) = waves(2, w=8.2, h=3.2, ratios=[1.35, 1]); a.plot(t, i, color=RED); m = (t >= D / 2) & (t <= (1 + D) / 2); shade(a, t[m], i[m], color=RED, alpha=.25); axis(a, '$i_C$', '$t$', x=(0, 1.5), y=(-.62, .6)); a.text(D, .15, '$\\Delta Q$', ha='center', va='center', color=RED, fontsize=22); dim(a, D / 2, (1 + D) / 2, -.13, '$T_s/2$', above=False)
    a.annotate('', (.92, .5), (.92, 0), arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=1.2, mutation_scale=12, shrinkA=0, shrinkB=0)); a.text(.95, .27, '$\\dfrac{\\Delta i_L}{2}$', va='center'); a.plot([D, .95], [.5, .5], color=GREY, lw=1.1, ls=DASH)
    b.plot(t, v, color=BLUE); axis(b, '$v_o - V_o$', '$t$', x=(0, 1.5), y=(-.085, .07)); b.annotate('', (1.4, v.max()), (1.4, v.min()), arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=1.2, mutation_scale=12, shrinkA=0, shrinkB=0)); b.text(1.42, .03, '$\\Delta V_o$', va='center'); [b.plot([x, 1.42], [y, y], color=GREY, lw=1.1, ls=DASH) for x, y in (((1 + D) / 2, v.max()), (1 + D / 2, v.min()))]
    for q in (a, b): [q.plot([x, x], q.get_ylim(), color=GREY, lw=1, ls=(0, (4, 4)), zorder=0) for x in (D / 2, (1 + D) / 2)]
    return f

@fig('EE463/B11_ripple_frequency')
def ripple_frequency():
    x = np.logspace(.7, 3, 50); f, a = plot(8, 5.6, '$f_s\\,/\\,f_c$', 'Relative ripple $\\Delta V_o/V_o$'); a.set_xscale('log'); a.set_yscale('log')
    for D, c in ((.25, RED), (.5, BLUE), (.75, GREEN)): a.plot(x, np.pi ** 2 / 2 * (1 - D) / x ** 2, color=c, label='$D$ = %.2f' % D)
    y = np.pi ** 2 / 4 / 1e4; a.plot([100, 100, 5], [1e-7, y, y], color=GREY, lw=1.2, ls=DASH); a.plot(100, y, 'o', color=BLUE, ms=9); a.text(110, y * 1.5, '0.025 %', color=BLUE); a.set_ylim(1e-6, 1); a.set_xlim(5, 1000); a.legend(frameon=False); a.text(9, 4e-5, 'ten times $f_s$:\none hundredth of the ripple', color=GREY, va='top')
    a.set_yticks([1e-6, 1e-4, 1e-2, 1]); a.set_yticklabels(['0.0001 %', '0.01 %', '1 %', '100 %']); a.set_xticks([10, 100, 1000]); a.set_xticklabels(['10', '100', '1000']); return f

@fig('EE463/B11_esr_ripple')
def esr_ripple():
    """1 A ripple current at 100 kHz: electrolytic 470 uF / 50 mOhm against ceramic 47 uF / 3 mOhm"""
    T, D = 1e-5, .5; t = np.linspace(0, 2, 8001); i = _tri(t, D, -.5, .5); f, axs = plt.subplots(2, 2, figsize=(10.4, 6.2), sharex=True, sharey='row', gridspec_kw=dict(hspace=.18, wspace=.1, height_ratios=[1, 1.7]))
    for c, (C, r, n) in enumerate(((470e-6, 50e-3, 'Electrolytic: 470 µF, 50 mΩ'), (47e-6, 3e-3, 'Ceramic: 47 µF, 3 mΩ'))):
        a, b = axs[:, c]; v = np.cumsum(i) * (t[1] - t[0]) * T / C; v -= (v.max() + v.min()) / 2; w = i * r; s = v + w; print(C, 'cap', np.ptp(v) * 1e3, 'esr', np.ptp(w) * 1e3, 'total mV', np.ptp(s) * 1e3)
        a.plot(t * 10, i, color=RED); b.plot(t * 10, v * 1e3, color=GREY, lw=2); b.plot(t * 10, w * 1e3, color=PURPLE, lw=2, ls=(0, (6, 3))); b.plot(t * 10, s * 1e3, color=BLUE, lw=3); a.set_title(n, fontsize=18, fontweight='bold', pad=8); b.set_xlabel('Time (µs)'); _clean(a, b); b.text(10, 33, '%.0f mV peak to peak' % (np.ptp(s) * 1e3), color=BLUE, ha='center')
    axs[0, 0].set_ylabel('$i_C$ (A)', color=RED); axs[1, 0].set_ylabel('Output ripple (mV)', color=BLUE); axs[1, 0].set_ylim(-34, 42); axs[1, 0].set_xlim(0, 20); axs[1, 1].text(10.2, -20, 'capacitance', color=GREY, ha='center'); axs[1, 1].text(10.2, -29, 'ESR', color=PURPLE, ha='center'); axs[1, 0].text(10, -31, 'ESR = nearly everything', color=PURPLE, ha='center'); return f

@fig('EE463/B11_sync_losses')
def sync_losses():
    """12 V to 1.2 V at 200 kHz, loss of the lower switch: diode 0.5 V against 5 mOhm plus 2 x 30 ns dead time"""
    I = np.linspace(0, 30, 200); D, f0 = .1, 2e5; Pd = .5 * I * (1 - D); Pm = 5e-3 * I ** 2 * (1 - D); Pt = .8 * I * 60e-9 * f0; k = 20; print('diode', .5 * 20 * .9, 'mosfet', 5e-3 * 400 * .9, 'dead', .8 * 20 * 60e-9 * f0)
    f, a = plot(8, 5.6, 'Load current (A)', 'Loss (W)'); a.plot(I, Pd, color=RED); a.plot(I, Pm + Pt, color=BLUE); a.plot(I, Pt, color=PURPLE, lw=2, ls=(0, (6, 3))); a.set_xlim(0, 30); a.set_ylim(0, 14); a.text(17, 9.0, 'diode, 0.5 V', color=RED, ha='right'); a.text(22.6, 1.55, 'MOSFET, 5 mΩ', color=BLUE, ha='left'); a.text(27.4, .5, 'dead time', color=PURPLE, ha='center'); a.annotate('', (20, 2.05), (20, 8.9), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.5, mutation_scale=16)); a.text(20.4, 5.4, '9 W to 2 W', va='center'); return f

@fig('EE463/B11_volume')
def volume():
    """volume of filter and heat sink over frequency: filter ~ 1/f (each of L and C), heat sink ~ loss"""
    x = np.logspace(1.3, 3, 300); F = 2000 / x; H = 18 + .22 * x; m = np.argmin(F + H); f, a = plot(8, 5.6, 'Switching frequency (kHz)', 'Volume (cm³)'); a.set_xscale('log'); a.plot(x, F, color=BLUE); a.plot(x, H, color=ORANGE); a.plot(x, F + H, color=INK, lw=3.2); a.plot(x[m], (F + H)[m], 'o', color=RED, ms=10); a.set_xlim(20, 1000); a.set_ylim(0, 200); print('min at', x[m])
    a.text(22, 38, '$L$ and $C$', color=BLUE); a.text(520, 72, 'heat sink', color=ORANGE); a.text(36, 98, 'total', color=INK); note(a, 'smallest converter', (x[m], (F + H)[m]), (110, 130), color=RED); a.set_xticks([20, 50, 100, 200, 500, 1000]); a.set_xticklabels(['20', '50', '100', '200', '500', '1000']); a.minorticks_off(); return f

@fig('EE463/B11_efficiency_frequency')
def efficiency_frequency():
    """12 V to 3.3 V, 10 A: diode (0.5 V) against synchronous rectifier (8 mOhm)"""
    x = np.linspace(50, 1200, 300); Po, D, I = 33., .275, 10.; hs = 8e-3 * I * I * D; sw = .5 * 12 * I * 50e-9; g = 20e-9 * 10; Pd = hs + .5 * I * (1 - D) + (sw + g) * x * 1e3; Ps = hs + 8e-3 * I * I * (1 - D) + (sw + 2 * g + .8 * I * 60e-9) * x * 1e3
    f, a = plot(8, 5.6, 'Switching frequency (kHz)', 'Efficiency (%)'); e = lambda P: 100 * Po / (Po + P); a.plot(x, e(Pd), color=RED); a.plot(x, e(Ps), color=BLUE); a.set_xlim(0, 1200); a.set_ylim(80, 100); y = 88; fd, fs = np.interp(-y, -e(Pd), x), np.interp(-y, -e(Ps), x); print('88 % at', fd, fs); a.plot([0, fs], [y, y], color=GREY, lw=1.2, ls=DASH); [a.plot([q, q], [80, y], color=GREY, lw=1.2, ls=DASH) for q in (fd, fs)]
    a.plot([fd, fs], [y, y], 'o', color=INK, ms=8); a.text(620, 92.3, 'synchronous', color=BLUE); a.text(620, 83.2, 'diode', color=RED); a.text(fd + 15, 80.5, '%.0f kHz' % (10 * round(fd / 10))); a.text(fs + 12, 80.5, '%.0f kHz' % (10 * round(fs / 10))); a.text(480, 88.3, 'same efficiency', color=GREY); return f

@fig('EE463/B11_boost_gain')
def boost_gain():
    """boost with inductor resistance: gain and efficiency"""
    D = np.linspace(0, .999, 1000); f, (a, b) = plt.subplots(2, 1, figsize=(8, 7), sharex=True, gridspec_kw=dict(hspace=.14, height_ratios=[1.5, 1])); a.plot(D, 1 / (1 - D), color=GREY, lw=1.8, ls=DASH); a.text(.835, 7.2, 'ideal', color=GREY, ha='right')
    for k, c in ((.002, GREEN), (.01, BLUE), (.05, RED)): e = 1 / (1 + k / (1 - D) ** 2); a.plot(D, e / (1 - D), color=c); b.plot(D, 100 * e, color=c); x = 1 - np.sqrt(k); a.plot(x, .5 / np.sqrt(k), 'o', color=c, ms=8); b.plot(x, 50, 'o', color=c, ms=8); print(k, x, .5 / np.sqrt(k))
    a.text(.27, 7.0, '$r_L/R$ =', ha='right'); [a.text(.29 + .13 * n, 7.0, s, color=c) for n, (s, c) in enumerate((('0.002', GREEN), ('0.01', BLUE), ('0.05', RED)))]; a.plot(0, 0, alpha=0)
    a.texts[0].set_position((.86, 10.3)); a.set_ylim(0, 12); a.set_ylabel('$V_o/V_d$'); b.set_ylabel('Efficiency (%)'); b.set_xlabel('Duty cycle $D$'); b.set_ylim(0, 105); b.set_xlim(0, 1); _clean(a, b); b.axhline(50, color=GREY, lw=1.1, ls=DASH); b.text(.02, 43, '50 % at the maximum gain', color=GREY, va='top'); return f

@fig('EE463/B11_boost_step')
def boost_step():
    """averaged boost converter, D from 0.5 to 0.6: 12 V, 300 uH, 47 uF, 10 ohm"""
    Vd, L, C, R, h = 12., 300e-6, 47e-6, 10., 2e-7; t = np.arange(-2e-4, 2.0e-3, h); v, i = np.empty_like(t), np.empty_like(t); v[0], i[0] = 24, 4.8; D = np.where(t < 0, .5, .6)
    for k in range(len(t) - 1): i[k + 1] = i[k] + h * (Vd - (1 - D[k]) * v[k]) / L; v[k + 1] = v[k] + h * ((1 - D[k]) * i[k] - v[k] / R) / C
    print('min', v.min(), 't back ms', t[(t > 5e-5) & (v > 24)][0] * 1e3, 'fz', R * .25 / 2 / np.pi / L); f, (a, b, c) = plt.subplots(3, 1, figsize=(8, 7.2), sharex=True, gridspec_kw=dict(hspace=.2, height_ratios=[1, 1, 1.4])); T = t * 1e3; a.plot(T, i, color=RED); b.plot(T, (1 - D) * i, color=RED); c.plot(T, v, color=BLUE)
    c.axhline(24, color=GREY, lw=1.2, ls=DASH); m = (T > 0) & (v < 24) & (T < .8); shade(c, T[m], v[m], 24, color=BLUE, alpha=.25); a.set_ylabel('$i_L$ (A)', color=RED); b.set_ylabel('$i_D$ (A)', color=RED); c.set_ylabel('$v_o$ (V)', color=BLUE); c.set_xlabel('Time after the step (ms)'); _clean(a, b, c); c.set_xlim(-.2, 2); k = np.argmin(np.where(T < .8, v, 99)); note(c, 'first it falls', (T[k], v[k]), (.42, 23.0), color=BLUE, ha='left'); note(b, 'smaller $1-D$: at once less current to the output', (0.01, 1.95), (.25, 1.2), color=RED, ha='left'); b.set_ylim(.6, 4.4); a.set_ylim(3, 11); c.set_ylim(22, 34); return f

@fig('EE463/B11_three_gains')
def three_gains():
    D = np.linspace(0, .9, 400); f, a = plot(8, 5.8, 'Duty cycle $D$', '$V_o/V_d$'); a.plot(D, D, color=BLUE); a.plot(D, 1 / (1 - D), color=RED); a.plot(D, D / (1 - D), color=GREEN); a.axhline(1, color=GREY, lw=1.2, ls=DASH); a.set_xlim(0, .9); a.set_ylim(0, 5); a.plot(.5, 1, 'o', color=GREEN, ms=9); a.text(.53, 3.0, 'boost', color=RED, ha='right'); a.text(.76, 2.6, 'buck-boost', color=GREEN, ha='left'); a.text(.74, .5, 'buck', color=BLUE); a.text(.02, 1.75, 'step up', color=GREY); a.text(.02, .72, 'step down', color=GREY); a.text(.18, 1.75, '', color=GREY); return f

"""EE463/15 Other DC/DC converters: Cuk, SEPIC, interleaving"""
from kit import *
DASH = (0, (5, 4))
def _clean(*axs):
    for a in axs: a.spines[['top', 'right']].set_visible(False); a.grid(color=SOFT); a.set_axisbelow(True)
def _tri(t, D, lo, hi): x = t % 1; return np.where(x < D, lo + (hi - lo) * x / D, hi - (hi - lo) * (x - D) / (1 - D))

@fig('EE463/B11_cuk_cascade')
def cuk_cascade():
    """the Cuk converter as boost stage and buck stage with C1 between them"""
    d = circuit(fontsize=20); ln = lambda *p, c=INK: [d.add(elm.Line().at(a).to(b).color(c)) for a, b in zip(p[:-1], p[1:])]
    d += elm.Rect(corner1=(.4, -.45), corner2=(4.55, 4.2)).at((0, 0)).color('#fbe9ec').fill('#fbe9ec'); d += elm.Rect(corner1=(7.15, -.45), corner2=(11.6, 4.2)).at((0, 0)).color('#e8eef8').fill('#e8eef8')
    d += elm.Dot(open=True).at((0, 3)); d += elm.Dot(open=True).at((0, 0)); ln((0, 3), (.7, 3)); d += elm.Inductor2(loops=4).endpoints((.7, 3), (3, 3)).label('$L_1$'); ln((3, 3), (4.7, 3)); d += elm.Switch().endpoints((3.8, 3), (3.8, 0)).label('$T$', loc='bottom'); d += elm.Capacitor().endpoints((4.7, 3), (7, 3)).label('$C_1$')
    ln((7, 3), (8.8, 3)); d += elm.Diode().endpoints((7.9, 3), (7.9, 0)).label('$D$', loc='bottom'); d += elm.Inductor2(loops=4).endpoints((8.8, 3), (11.1, 3)).label('$L_2$'); ln((11.1, 3), (12, 3)); ln((0, 0), (12, 0)); d += elm.Dot(open=True).at((12, 3)); d += elm.Dot(open=True).at((12, 0)); [d.add(elm.Dot().at(p)) for p in ((3.8, 3), (3.8, 0), (7.9, 3), (7.9, 0))]
    pm(d, (-.35, 2.8), (-.35, .2), '$V_d$'); pm(d, (12.4, .2), (12.4, 2.8), '$V_o$'); d += elm.Label().at((5.0, 2.35)).label('+', color=BLUE, halign='center', valign='center'); d += elm.Label().at((6.7, 2.35)).label('\u2212', color=BLUE, halign='center', valign='center'); d += elm.Label().at((5.85, 2.3)).label('$V_{C1}$', color=BLUE, halign='center', valign='center')
    for x, a, b, c in ((2.4, 'boost stage', '$V_{C1} = \\frac{1}{1-D}\\,V_d$', RED), (9.4, 'buck stage', '$V_o = D\\,V_{C1}$', BLUE)): d += elm.Label().at((x, 4.65)).label(a, color=c, halign='center', valign='center'); d += elm.Label().at((x, -1.05)).label(b, color=c, halign='center', valign='center')
    return d

@fig('EE463/B11_cuk_ports')
def cuk_ports():
    """12 V to 12 V, 3 A, 100 kHz, 40 uH: port currents of buck-boost and Cuk converter"""
    t = np.linspace(0, 2.5, 5001)[:-1]; D, dI = .5, 12 * .5 * 1e-5 / 40e-6; on = t % 1 < D; f, axs = plt.subplots(2, 2, figsize=(9.6, 6), sharex=True, sharey=True, gridspec_kw=dict(hspace=.2, wspace=.1)); bb = _tri(t, D, 6 - dI / 2, 6 + dI / 2); ck = _tri(t, D, 3 - dI / 2, 3 + dI / 2); print('ripple', dI)
    for c, (n, i, o) in enumerate((('Buck-boost', np.where(on, bb, 0), np.where(on, 0, bb)), ('Ćuk', ck, ck))):
        a, b = axs[:, c]; a.plot(t * 10, i, color=RED); b.plot(t * 10, o, color=RED); a.set_title(n, fontsize=19, fontweight='bold', pad=8); b.set_xlabel('Time (µs)'); _clean(a, b); [q.axhline(3, color=GREY, lw=1.3, ls=DASH) for q in (a, b)]; [shade(q, t * 10, y) for q, y in ((a, i), (b, o))]
    axs[0, 0].set_ylabel('Input current (A)'); axs[1, 0].set_ylabel('Output current (A)'); axs[0, 0].set_ylim(0, 7.8); axs[0, 0].set_xlim(0, 25); axs[0, 1].text(12.5, 4.6, 'average 3 A in all cases', ha='center', color=GREY); return f

@fig('EE463/B11_cuk_c1')
def cuk_c1():
    """current and voltage of C1: 24 V to 12 V, 3 A, 100 kHz, 10 uF"""
    Vd, Vo, Io, T, C = 24, 12, 3, 1e-5, 10e-6; D = Vo / (Vo + Vd); I1 = Io * D / (1 - D); t = np.linspace(0, 2, 8001)[:-1]; x = t % 1; i = np.where(x < D, -Io, I1); dv = Io * D * T / C; v = Vd + Vo + np.where(x < D, dv / 2 - dv * x / D, -dv / 2 + dv * (x - D) / (1 - D)); print('D', D, 'I1', I1, 'dv', dv, 'rms', np.sqrt((i ** 2).mean()), Io * np.sqrt(D / (1 - D)))
    f, (a, b) = plt.subplots(2, 1, figsize=(8, 6.4), sharex=True, gridspec_kw=dict(hspace=.16)); a.plot(t * 10, i, color=RED); m = x < D; a.fill_between(t * 10, np.where(m, i, 0), 0, color=BLUE, alpha=.2, lw=0); a.fill_between(t * 10, np.where(m, 0, i), 0, color=RED, alpha=.2, lw=0); a.axhline(0, color=INK, lw=1.2); b.plot(t * 10, v, color=BLUE); a.set_ylabel('$i_{C1}$ (A)', color=RED); b.set_ylabel('$v_{C1}$ (V)', color=BLUE); b.set_xlabel('Time (µs)'); _clean(a, b); b.set_xlim(0, 20); a.set_ylim(-3.6, 2.6); b.set_ylim(35.1, 36.9)
    a.text(6.7, .75, '$I_{L1}(1-D)T_s$', ha='center', va='center', color=RED); a.text(1.67, -1.5, '$I_{L2}DT_s$', ha='center', va='center', color=BLUE); a.text(6.7, 1.75, 'charges, switch off', ha='center', color=GREY); a.text(6.7, -1.6, 'discharges,\nswitch on', color=GREY, va='center', ha='center'); b.annotate('', (10, 36.5), (10, 35.5), arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=1.3, mutation_scale=13, shrinkA=0, shrinkB=0)); b.text(10.8, 36.45, '$\\Delta v_{C1}$ = 1 V', va='center'); return f

@fig('EE463/B11_cuk_c1_rms')
def cuk_c1_rms():
    D = np.linspace(0, .85, 300); f, a = plot(8, 5.6, 'Duty cycle $D$', 'Rms current of $C_1$ / load current'); a.plot(D, np.sqrt(D / (1 - D)), color=RED); a.set_xlim(0, .85); a.set_ylim(0, 2.4)
    for q in (1 / 3, .5, .75): y = np.sqrt(q / (1 - q)); a.plot([q, q, 0], [0, y, y], color=GREY, lw=1.2, ls=DASH); a.plot(q, y, 'o', color=RED, ms=9); a.text(q - .012, y + .06, '%.2f' % y, ha='right', color=RED); a.text(q + (.01 if q < .7 else -.01), .06 if q < .7 else .3, ('$V_o = \\frac{1}{2}V_d$', '$V_o = V_d$', '$V_o = 3V_d$')[(1 / 3, .5, .75).index(q)], color=GREY, va='bottom', ha='left' if q < .7 else 'right')
    return f

@fig('EE463/B11_sepic_battery')
def sepic_battery():
    """duty cycle for 3.3 V from a lithium cell, ideal and with a 0.4 V diode"""
    V = np.linspace(2.8, 4.4, 200); f, a = plot(8, 5.6, 'Battery voltage (V)', 'Duty cycle $D$'); a.plot(V, 3.3 / (V + 3.3), color=GREY, ls=DASH, lw=2); a.plot(V, 3.7 / (V + 3.7), color=RED); a.set_xlim(4.4, 2.8); a.set_ylim(.35, .65); a.axvline(3.3, color=BLUE, lw=1.4, ls=DASH)
    for v in (4.2, 3.0): y = 3.7 / (v + 3.7); print(v, y, 3.3 / (v + 3.3)); a.plot(v, y, 'o', color=RED, ms=9); a.text(v, y + .012, '%.2f' % y, color=RED, ha='center', va='bottom')
    a.text(3.8, .37, 'steps down', ha='center', color=BLUE); a.text(3.05, .37, 'steps up', ha='center', color=BLUE); a.text(3.62, .545, 'with diode, 0.4 V', color=RED, ha='center'); a.text(3.62, .435, 'ideal', color=GREY, ha='center'); a.text(4.2, .40, 'full', ha='center'); a.text(3.0, .615, 'empty', ha='center'); return f

@fig('EE463/B11_sepic_off_path')
def sepic_off_path():
    """switch permanently off: the boost converter still passes current, the SEPIC does not"""
    d = circuit(fontsize=19); ln = lambda *p, c=INK: [d.add(elm.Line().at(a).to(b).color(c)) for a, b in zip(p[:-1], p[1:])]
    for y, n, sep in ((5.2, 'Boost, switch off: output stays at $V_s$', 0), (0, 'SEPIC, switch off: output at zero', 1)):
        c = GREEN if sep else RED; w = INK if sep else RED; P = lambda x, z: (x, y + z); d += elm.Label().at(P(4.8, 4.0)).label(n, color=c, halign='center', valign='center'); d += elm.SourceV().endpoints(P(0, 0), P(0, 3)).label('$V_s$', color=BLUE, loc='top'); ln(P(0, 3), P(.6, 3), c=w); d += elm.Inductor2(loops=4).endpoints(P(.6, 3), P(2.8, 3)).color(w); ln(P(2.8, 3), P(3.6, 3), c=w); d += elm.Switch().endpoints(P(3.2, 3), P(3.2, 0)); d += elm.Dot().at(P(3.2, 0))
        if sep: d += elm.Capacitor().endpoints(P(3.6, 3), P(5.4, 3)).color(RED).label('blocks dc', color=RED, loc='bottom', ofst=.12); ln(P(5.4, 3), P(6.2, 3)); d += elm.Inductor2(loops=4).endpoints(P(5.8, 3), P(5.8, 0)); [d.add(elm.Dot().at(P(5.8, q))) for q in (0, 3)]
        else: ln(P(3.6, 3), P(6.2, 3), c=RED)
        d += elm.Diode().endpoints(P(6.2, 3), P(7.7, 3)).color(w); ln(P(7.7, 3), P(9.9, 3), c=w); d += elm.Capacitor().endpoints(P(8.3, 3), P(8.3, 0)); d += elm.Resistor().endpoints(P(9.9, 3), P(9.9, 0)).color(w); ln(P(9.9, 0), P(0, 0), c=w); [d.add(elm.Dot().at(P(8.3, q))) for q in (0, 3)]
        d += elm.Dot().at(P(3.2, 3))
        if not sep: d += elm.CurrentLabelInline(direction='in', start=True, ofst=-.6).at(d.add(elm.Line().at(P(8.6, 3)).to(P(9.8, 3)).color(RED))).color(RED)
    return d

@fig('EE463/B11_sepic_bode')
def sepic_bode():
    """control-to-output response of SEPIC and buck-boost, 9 V to 12 V, 2 A"""
    Vs, D, R, r, L, C1, C2 = 9., 12 / 21, 6., .05, 51e-6, 10e-6, 100e-6; Dp = 1 - D; w = 2 * np.pi * np.logspace(2, 5, 6000)
    def bode(A, B, Cc): return np.array([Cc @ np.linalg.solve(1j * q * np.eye(len(A)) - A, B) for q in w])
    A = np.array([[-r / L, 0, -Dp / L, -Dp / L], [0, -r / L, D / L, -Dp / L], [Dp / C1, -D / C1, 0, 0], [Dp / C2, Dp / C2, 0, -1 / R / C2]]); x = np.linalg.solve(A, -np.array([Vs / L, 0, 0, 0])); i1, i2, v1, vo = x; print('op', x, 'poles Hz', np.abs(np.linalg.eigvals(A)) / 2 / np.pi)
    G = bode(A, np.array([(v1 + vo) / L, (v1 + vo) / L, -(i1 + i2) / C1, -(i1 + i2) / C2]), np.array([0, 0, 0, 1.])); A2 = np.array([[-r / L, -Dp / L], [Dp / C2, -1 / R / C2]]); y = np.linalg.solve(A2, -np.array([D * Vs / L, 0])); H = bode(A2, np.array([(Vs + y[1]) / L, -y[0] / C2]), np.array([0, 1.])); print(y)
    f, (a, b) = plt.subplots(2, 1, figsize=(8, 6.8), sharex=True, gridspec_kw=dict(hspace=.14)); F = w / 2 / np.pi
    for g, c, n in ((H, GREY, 'buck-boost'), (G, RED, 'SEPIC')): p = np.degrees(np.unwrap(np.angle(g))); p -= 360 * round(p[0] / 360); a.semilogx(F, 20 * np.log10(abs(g)), color=c, label=n); b.semilogx(F, p, color=c); print(n, p[0], p[-1], p.min())
    a.set_ylabel('Gain (dB)'); b.set_ylabel('Phase'); b.set_xlabel('Frequency (Hz)'); b.set_yticks([0, -180, -360, -540]); b.set_yticklabels(['0°', '-180°', '-360°', '-540°']); b.set_xlim(100, 1e5); b.set_xticks([100, 1000, 1e4, 1e5]); b.set_xticklabels(['100', '1 k', '10 k', '100 k']); a.legend(frameon=False, loc='lower left'); _clean(a, b); return f

@fig('EE463/B11_coupled_core')
def coupled_core():
    """two windings on one core"""
    f, ax = canvas(8, 5.6, (-1.6, 9.4), (-.5, 7)); solid(ax, [(1, 0), (6.6, 0), (6.6, 5.4), (1, 5.4)], holes=[[(2.3, 1.1), (5.3, 1.1), (5.3, 4.3), (2.3, 4.3)]], depth=(1.3, .9))
    p = coil3d(ax, 1, 1.3, 1.35, 4.1, turns=6, depth=(1.3, .9), color=ORANGE, lead=1.3); q = coil3d(ax, 5.3, 1.3, 1.35, 4.1, turns=6, depth=(1.3, .9), color=BLUE, lead=.9)
    ax.text(-.6, 2.7, '$L_1$', color=ORANGE, fontsize=24, ha='center', va='center'); ax.text(4.3, 3.0, '$L_2$', color=BLUE, fontsize=24, ha='center', va='center'); return f
@fig('EE463/B11_coupled_ripple')
def coupled_ripple():
    """input ripple with separate and with coupled inductors: 9 V, D = 0.571, 100 kHz, 51 uH"""
    D = 12 / 21; T = 1e-5; L = 9 * D * T / 1.0; t = np.linspace(0, 2.2, 4001); f, a = plot(8, 4.4, 'Time (µs)', '$i_{L1}$ (A)'); I = 24 / 9; print('L', L)
    for k, c, n in ((1, GREY, 'separate inductors: 1 A'), (.5, RED, 'coupled: 0.5 A')): a.plot(t * 10, _tri(t, D, I - k / 2, I + k / 2), color=c, label=n)
    a.set_xlim(0, 22); a.set_ylim(1.8, 4.0); a.legend(frameon=False, loc='upper center', ncol=2, columnspacing=1.2); return f

@fig('EE463/B11_interleave_slopes')
def interleave_slopes():
    """two phases at D = 0.3: 12 V, 10 uH, 100 kHz"""
    Vd, D, L, T = 12, .3, 10e-6, 1e-5; d = Vd * (1 - D) * D * T / L; t = np.linspace(0, 2, 8001); i1 = _tri(t, D, 10 - d / 2, 10 + d / 2); i2 = _tri(t - .5 + 5, D, 10 - d / 2, 10 + d / 2); s = i1 + i2; ds = np.ptp(s); print('single', d, 'sum', ds, 'formula', Vd * T / L * D * (1 - 2 * D))
    f, (a, b) = plt.subplots(2, 1, figsize=(8, 6.6), sharex=True, gridspec_kw=dict(hspace=.14, height_ratios=[1.2, 1])); a.plot(t * 10, i1, color=RED); a.plot(t * 10, i2, color=BLUE); b.plot(t * 10, s, color=INK, lw=3)
    for x in range(4): [q.axvspan(x * 5, x * 5 + 3, color=(RED, BLUE)[x % 2], alpha=.09, lw=0) for q in (a, b)]
    a.set_ylabel('Phase currents (A)'); b.set_ylabel('Sum (A)'); b.set_xlabel('Time (µs)'); _clean(a, b); b.set_xlim(0, 20); a.set_ylim(8, 12.4); b.set_ylim(17.8, 22.2); a.text(1.5, 11.8, '$S_1$ on', color=RED, ha='center'); a.text(6.5, 11.8, '$S_2$ on', color=BLUE, ha='center'); b.text(1.5, 21.3, 'one rises,\none falls', ha='center', va='center', fontsize=15, color=GREY); b.text(4, 21.3, 'both\nfall', ha='center', va='center', fontsize=15, color=GREY); b.text(14.9, 21.3, '%.1f A, at 200 kHz' % ds, ha='center', va='center'); a.text(14.9, 11.8, '%.1f A each, at 100 kHz' % d, ha='center'); return f

@fig('EE463/B11_sharing_circuit')
def sharing_circuit():
    """averaged two-phase buck converter"""
    d = circuit(fontsize=20); ln = lambda *p, c=INK: [d.add(elm.Line().at(a).to(b).color(c)) for a, b in zip(p[:-1], p[1:])]
    for y, k, c in ((3.6, 1, RED), (0.6, 2, BLUE)): d += elm.SourceV().endpoints((0, y - 1.8), (0, y)).label('$D_%dV_d$' % k, color=c, loc='top'); w = elm.Line().at((0, y)).to((1.8, y)).color(c); d += w; d += elm.CurrentLabelInline(direction='in', start=True, ofst=-.8).at(w).label('$I_%d$' % k, color=c).color(c); d += elm.Resistor().endpoints((1.8, y), (4.6, y)).color(PURPLE).label('$r$', color=PURPLE); d += elm.Ground().at((0, y - 1.8))
    ln((4.6, 3.6), (5.4, 3.6), (5.4, .6), (4.6, .6)); d += elm.Dot().at((5.4, 2.1)); ln((5.4, 2.1), (7.4, 2.1)); d += elm.Resistor().endpoints((7.4, 2.1), (7.4, -.6)).label('load', loc='bottom'); d += elm.Ground().at((7.4, -.6)); d += elm.Label().at((6.6, 2.55)).label('$V_o$', color=BLUE, halign='center', valign='center'); return d
@fig('EE463/B11_sharing_current')
def sharing_current():
    """phase currents over duty cycle error: 12 V, 10 mOhm, 40 A total"""
    x = np.linspace(0, 1.6, 100); dI = x / 100 * 12 / .01; f, a = plot(8, 4.6, 'Duty cycle difference $D_1 - D_2$ (%)', 'Phase current (A)'); a.plot(x, 20 + dI / 2, color=RED); a.plot(x, 20 - dI / 2, color=BLUE); a.set_xlim(0, 1.6); a.set_ylim(0, 40); a.plot([.5, .5], [0, 23], color=GREY, lw=1.2, ls=DASH); a.plot([.5, .5], [23, 17], 'o', color=INK, ms=8); a.text(.52, 27, '23 A', ha='right'); a.text(.52, 10.5, '17 A', ha='left'); a.text(1.3, 31, '$I_1$', color=RED, fontsize=21); a.text(1.3, 7, '$I_2$', color=BLUE, fontsize=21); return f

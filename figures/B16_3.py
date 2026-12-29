from B16_h import *

# numbers of EE463/03: 400 V, 20 A, 50 ns + 50 ns, C_oss 200 pF; added: Q_rr 100 nC, 50 mOhm with D = 0.5
VD, IL, TF, COSS, QRR, RON, CSN = 400., 20., 50e-9, 200e-12, 100e-9, 50e-3, 2e-9
E_LIN, E_OSS, E_RR = .5 * VD * IL * 2 * TF, .5 * COSS * VD ** 2, QRR * VD; E_HARD = E_LIN + E_OSS + E_RR; E_SOFT = IL ** 2 * TF ** 2 / (24 * CSN)
P_COND = RON * IL ** 2 * .5; PMAX = 60.

@fig('EE464/B16_frequency_tradeoff')
def tradeoff():
    """filter inductor and switching loss against frequency: 400 V to 200 V, 20 A, ripple 4 A"""
    f, (a, b) = plt.subplots(2, 1, figsize=(8.4, 8), sharex=True, gridspec_kw=dict(hspace=.16)); fs = np.logspace(np.log10(20), 3, 200); L = 400 * .25 / (fs * 1e3 * 4) * 1e6; p = E_LIN * fs * 1e3
    chart(a, '', 'Filter inductor (µH)', PURPLE); chart(b, 'Switching frequency (kHz)', 'Switching loss (W)', ORANGE); a.plot(fs, L, color=PURPLE); b.plot(fs, p, color=ORANGE); b.set_xscale('log'); a.set_ylim(0, 1300); b.set_ylim(0, 420); b.set_xlim(20, 1000); b.set_xticks([20, 50, 100, 200, 500, 1000]); b.set_xticklabels(['20', '50', '100', '200', '500', '1000']); b.minorticks_off(); a.minorticks_off()
    a.plot([100], [250], 'o', color=PURPLE, ms=9); b.plot([100], [40], 'o', color=ORANGE, ms=9); a.annotate('250 µH at 100 kHz', (100, 250), (130, 520), color=PURPLE, arrowprops=dict(arrowstyle='-', color=PURPLE, lw=1.1), va='center'); b.annotate('40 W at 100 kHz', (100, 40), (62, 150), color=ORANGE, ha='center', arrowprops=dict(arrowstyle='-', color=ORANGE, lw=1.1), va='center'); return f

@fig('EE464/B16_loss_frequency')
def loss_frequency():
    print('E uJ', E_LIN * 1e6, E_OSS * 1e6, E_RR * 1e6, 'hard', E_HARD * 1e6, 'soft', E_SOFT * 1e6, 'v at end of fall', IL * TF / 2 / CSN); c2 = 1.25 * P_COND; fh, fz = (PMAX - P_COND) / E_HARD, (PMAX - c2) / E_SOFT; print('f', fh, fz)
    f, ax = plot(8.6, 7, 'Switching frequency (kHz)', 'Loss of one switch (W)'); fs = np.logspace(1, 4, 400); ax.set_xscale('log'); ax.plot(fs, P_COND + E_HARD * fs * 1e3, color=RED); ax.plot(fs, c2 + E_SOFT * fs * 1e3, color=BLUE); ax.axhline(PMAX, color=GREY, ls=DASH, lw=1.6); ax.set_xlim(10, 1e4); ax.set_ylim(0, 105); ax.minorticks_off(); ax.set_xticks([10, 100, 1000, 10000]); ax.set_xticklabels(['10', '100', '1000', '10 000'])
    ax.text(11, 62, 'limit of the cooling: 60 W', color=GREY, va='bottom', fontsize=15); ax.text(150, 88, 'hard', color=RED, ha='right', va='center', fontsize=20) if 0 else ax.text(95, 85, 'hard', color=RED, ha='right', fontsize=20); ax.text(2350, 85, 'soft (ZVS)', color=BLUE, ha='right', fontsize=20)
    for x, c, n in ((fh, RED, '110 kHz'), (fz, BLUE, '2.3 MHz')): ax.plot([x / 1e3], [PMAX], 'o', color=c, ms=9, zorder=5); ax.plot([x / 1e3] * 2, [0, PMAX], color=c, lw=1.2, ls=DASH); ax.text(x / 1e3 * 1.08, 34 if c == RED else 6, n, color=c, ha='left', va='center')
    ax.text(12, 3.5, 'conduction', color=GREY, fontsize=15); return f

@fig('EE464/B16_zvs_zcs')
def zvs_zcs():
    """turn-on at zero voltage, turn-off at zero current"""
    f, ax = bare(12.5, 7.2, (-1.0, 14.0), (-4.75, 1.95)); t = np.linspace(0, 5.6, 3000)
    v1 = np.where(t < 1, 1, np.where(t < 2.4, np.cos((t - 1) / 1.4 * pi / 2), 0)); i1 = np.where(t < 2.4, 0, np.where(t < 4.8, -.35 + 1.35 * (t - 2.4) / 2.4, 1)); g1 = t > 2.75; w = 1 / .35; z = 2.3
    i2 = np.where(t < z, np.where(t < .9, 1, np.cos((t - .9) / (z - .9) * pi / 2)), np.where(t < z + 1.2, -.35 * np.sin((t - z) / 1.2 * pi), 0)); v2 = np.where(t < z + 1.2, 0, 1 - np.exp(-(t - z - 1.2) / .16)); g2 = t < z + .55
    for x0, v, i, g, n in ((0, v1, i1, g1, 'ZVS: turn on when $v=0$'), (7.6, v2, i2, g2, 'ZCS: turn off when $i=0$')):
        lab(ax, x0 + 2.9, 1.75, n, fontsize=20, fontweight='bold'); y = -1.9; yg = -4.3; ax.plot(x0 + t, v, color=BLUE, lw=3); tax(ax, x0, x0 + 5.9, 0, '$t$', zero=False); ax.plot(x0 + t, y + i, color=RED, lw=3); tax(ax, x0, x0 + 5.9, y, '$t$', zero=False); ax.fill_between(x0 + t, y, y + i, where=i < 0, color=PURPLE, alpha=.35, lw=0); ax.plot(x0 + t, yg + .8 * g, color=INK); tax(ax, x0, x0 + 5.9, yg, '$t$', zero=False)
        s = t[np.argmax(g)] if x0 == 0 else t[len(g) - 1 - np.argmax(g[::-1])]; guide(ax, x0 + s, yg, 1.15)
    for y, n, c in ((.95, '$v$', BLUE), (-.95, '$i$', RED), (-3.6, 'gate', INK)): lab(ax, -.2, y, n, c, ha='right', fontsize=20)
    note(ax, 'diode conducts', (2.85, -2.0), (1.3, -2.75), PURPLE); note(ax, 'diode conducts', (7.6 + 2.6, -2.05), (7.6 + 1.1, -2.75), PURPLE); return f

@fig('EE464/B16_tank_position')
def tank_position():
    """where the LC circuit sits in the three groups"""
    f, ax = canvas(10, 8.6, (0, 11), (0, 9.4)); w, h = 2.1, 1.15
    def row(y, title, items):
        ax.text(.1, y + 1.15, title, fontsize=19, fontweight='bold', va='center'); x = .1
        for k, (n, c) in enumerate(items):
            ww = w if n else 0; ax.add_patch(FancyBboxPatch((x, y - h / 2), ww, h, boxstyle='round,pad=0,rounding_size=.08', fc='#f3ecf7' if c == PURPLE else 'white', ec=c, lw=2.6 if c == PURPLE else 1.9)); ax.text(x + ww / 2, y, n, ha='center', va='center', color=c, fontsize=17)
            if k < len(items) - 1: wire(ax, (x + ww, y), (x + ww + .78, y), head=True)
            x += ww + .78
    T_ = '$L_r$, $C_r$'; row(7.4, 'Resonant switch', (('dc source', INK), ('switch\nwith ' + T_, PURPLE), ('$LC$ filter', INK), ('load', INK))); row(4.2, 'Load resonant', (('inverter', INK), ('tank\n' + T_, PURPLE), ('rectifier', INK), ('load', INK))); row(1.0, 'Resonant dc link', (('dc source', INK), ('link with\n' + T_, PURPLE), ('inverter', INK), ('ac load', INK))); return f

@fig('EE464/B16_rlc_impedance')
def rlc_impedance():
    R, L, C = 5., 100e-6, 100e-9; f0 = 1 / (2 * pi * np.sqrt(L * C)); Z0 = np.sqrt(L / C); print('f0', f0, 'Z0', Z0, 'Q', Z0 / R, 'I', 10 / R, 'VC', 10 * Z0 / R); fs = np.logspace(-.75, .75, 1201) * f0; w = 2 * pi * fs; X = w * L - 1 / (w * C); Z = np.hypot(R, X); k = fs / 1e3
    f, (a, b) = plt.subplots(2, 1, figsize=(8.4, 8.2), sharex=True, gridspec_kw=dict(hspace=.14, height_ratios=[1.6, 1])); chart(a, '', 'Impedance (Ω)'); chart(b, 'Frequency (kHz)', r'Phase of $Z$ (degrees)', RED); a.loglog(k, Z, color=INK, lw=3.2); a.loglog(k, w * L, color=PURPLE, lw=1.7, ls=DASH); a.loglog(k, 1 / (w * C), color=ORANGE, lw=1.7, ls=DASH); a.set_ylim(3, 300); a.set_xlim(k[0], k[-1]); a.axhline(R, color=GREY, lw=1.2, ls=DASH); a.set_yticks([5, 10, 30, 100, 300]); a.set_yticklabels(['5', '10', '30', '100', '300']); a.minorticks_off()
    a.text(155, 135, r'$\omega L$', color=PURPLE, ha='center'); a.text(15.5, 135, r'$1/\omega C$', color=ORANGE, ha='center') if 0 else a.text(24, 80, r'$1/\omega C$', color=ORANGE, ha='left'); a.plot([f0 / 1e3], [Z0], 'o', color=PURPLE, ms=8); a.text(f0 / 1e3, 1.25 * Z0, '$Z_0=31.6$ Ω', color=PURPLE, ha='center', va='bottom'); a.text(20, 5.3, '$R=5$ Ω', color=GREY, va='bottom'); a.text(140, 40, '$|Z|$', ha='center') if 0 else a.text(63, 10, '$|Z|$', ha='left')
    b.semilogx(k, np.degrees(np.arctan2(X, R)), color=RED); b.set_ylim(-100, 100); b.set_yticks([-90, 0, 90]); b.axhline(0, color=INK, lw=1); b.axvline(f0 / 1e3, color=GREY, lw=1.2, ls=DASH); a.axvline(f0 / 1e3, color=GREY, lw=1.2, ls=DASH); b.set_xticks([10, 20, 50, 100, 200]); b.set_xticklabels(['10', '20', '50', '100', '200']); b.minorticks_off(); b.text(17, 40, 'capacitive:\ncurrent leads', ha='center', va='center', fontsize=15); b.text(135, -45, 'inductive:\ncurrent lags', ha='center', va='center', fontsize=15); return f

X0 = .6
def zcs_axes(part=None, x=X0, Tn=8.2, pulses=(0,), marks=True, w=9.2, h=7.6):
    """i_L and v_C of the zero-current switch; part = (t0, t1) is drawn strong"""
    t1, t2, t3, i, v = zcs(x); t = np.linspace(0, Tn, 8000); I = sum(i(t - p) for p in pulses); V = sum(v(t - p) for p in pulses); f, ax = bare(w, h, (-1.25, Tn + 1.05), (-3.35, 1.95)); y = -2.75; k = 1.0
    for q, o, c, n in ((I, 0, RED, '$i_L$'), (V, y, BLUE, '$v_C$')):
        ax.plot(t, o + k * q, color=c, lw=2.6 if part is None else 1.8, alpha=1 if part is None else .35); tax(ax, 0, Tn + .55, o, '$t$')
        if part: s = (t >= part[0]) & (t <= part[1]); ax.plot(t[s], o + k * q[s], color=c, lw=4)
        lab(ax, -.15, o + (1.78 if o == 0 else 2.42), n, c, ha='right', fontsize=20)
    if part: ax.add_patch(Rectangle((part[0], y), part[1] - part[0], 4.6, fc=GREY, alpha=.13, ec='none', zorder=0))
    if marks:
        dots(ax, 0, t2 + .6, x, RED); lab(ax, -.15, x, '$I_o$', RED, ha='right'); (dots(ax, 0, t1 + pi, y + 2, BLUE), lab(ax, -.15, y + 2, '$2V_s$', BLUE, ha='right')) if part is None or part[0] >= t1 else None
        for q, n in ((t1, '$t_1$'), (t2, '$t_2$'), (t3, '$t_3$')): guide(ax, q, y, max(.0, float(i(q)))); lab(ax, q, y - .28, n)
    return f, ax, (t1, t2, t3, i, v, y)
@fig('EE464/B16_zcs_part1')
def part1():
    t1, *_ = zcs(X0); f, ax, (t1, t2, t3, i, v, y) = zcs_axes((0, t1)); note(ax, r'slope $\dfrac{V_s}{L_r}$', (.42, .42), (1.55, .2), RED, ha='left', fontsize=20) if 0 else ax.annotate(r'slope $V_s/L_r$', (.42, .42), (2.15, .28), color=RED, ha='center', va='center', arrowprops=dict(arrowstyle='-', color=RED, lw=1.1)); ax.annotate('$v_C=0$: diode on', (.4, y), (2.0, y + .42), color=BLUE, ha='center', va='center', arrowprops=dict(arrowstyle='-', color=BLUE, lw=1.1), bbox=dict(fc='white', ec='none', pad=1)); return f
@fig('EE464/B16_zcs_part2')
def part2():
    t1, t2, *_ = zcs(X0); f, ax, (t1, t2, t3, i, v, y) = zcs_axes((t1, t2)); m = t1 + pi / 2; ax.annotate('', (m, X0 + 1), (m, X0), arrowprops=dict(arrowstyle='<|-|>', color=PURPLE, lw=1.4, shrinkA=0, shrinkB=0)); lab(ax, m + .1, X0 + .22, r'$V_s/Z_0$', PURPLE, ha='left', fontsize=17); lab(ax, 6.0, 1.35, r'peak $I_o+\dfrac{V_s}{Z_0}$', RED); lab(ax, -.15, y + 1, '$V_s$', BLUE, ha='right'); dots(ax, 0, t2, y + 1, BLUE); return f
@fig('EE464/B16_zcs_part2v')
def part2v():
    t1, t2, *_ = zcs(X0); f, ax, (t1, t2, t3, i, v, y) = zcs_axes((t1, t2)); lab(ax, -.15, y + 1, '$V_s$', BLUE, ha='right'); dots(ax, 0, t2 + .8, y + 1, BLUE); m = t1 + pi; guide(ax, m, y, X0); ax.plot([m], [y + 2], 'o', color=BLUE, ms=9); lab(ax, m + .35, y + 2.28, 'peak when $i_L=I_o$ again', BLUE, ha='left', bbox=dict(fc='white', ec='none', pad=1)); ax.plot([m], [X0], 'o', color=RED, ms=9); return f
@fig('EE464/B16_zcs_part3')
def part3():
    t1, t2, t3, *_ = zcs(X0); f, ax, (t1, t2, t3, i, v, y) = zcs_axes((t2, t3)); v2 = float(v(t2)); ax.annotate(r'slope $-I_o/C_r$', (t2 + 1.0, y + v2 - X0), (t3 + .2, y + 2.0), color=BLUE, ha='center', va='center', arrowprops=dict(arrowstyle='-', color=BLUE, lw=1.1)); ax.annotate('switch off at $i_L=0$', (t2, 0), (t2 + 1.6, .95), color=RED, ha='center', va='center', arrowprops=dict(arrowstyle='-', color=RED, lw=1.1)); return f
@fig('EE464/B16_zcs_part4')
def part4():
    """same pulse, two switching frequencies"""
    t1, t2, t3, i, v = zcs(X0); f, ax = bare(10, 7.4, (-1.5, 26.5), (-3.9, 2.6)); t = np.linspace(0, 24, 9000)
    for y, T_, n in ((0, 7.4, 'high $f_s$'), (-3.4, 12., 'low $f_s$')):
        V = sum(v(t - k * T_) for k in range(4)); ax.fill_between(t, y, y + V, color=BLUE, alpha=.18, lw=0); ax.plot(t, y + V, color=BLUE); tax(ax, 0, 25, y, '$t$'); m = np.trapezoid(v(np.linspace(0, T_, 4000)), np.linspace(0, T_, 4000)) / T_; dots(ax, 0, 24, y + m, GREEN); lab(ax, 24.3, y + m, '$V_o$', GREEN, ha='left'); lab(ax, -.3, y + 1.9, '$v_C$', BLUE, ha='right'); lab(ax, 12, y + 2.4, n, fontsize=19); print(n, m, 1 / T_ * (t1 / 2 + t3 - t1))
        for k in range(3 if T_ < 10 else 2): ax.plot([k * T_, k * T_], [y, y + .0], color=INK)
        span(ax, 0, T_, y - .42, '$T$'); 
        if T_ > 10: span(ax, t3, T_, y + .5, 'wait', fs=15)
    return f

@fig('EE464/B16_zcs_ringing')
def ringing():
    """what happens if the switch stays closed, x = 0.6"""
    x = X0; t1, t2, t3, i, v = zcs(x); t = np.linspace(0, 11.5, 6000); q = np.where(t < t1, t, x + np.sin(t - t1)); z2 = t1 + 2 * pi - np.arcsin(x); f, ax = bare(9.2, 5.6, (-1.3, 12.6), (-1.55, 2.1)); on = t <= t2; ax.plot(t[~on], q[~on], color=GREY, lw=2, ls=DASH); ax.plot(t[on], q[on], color=RED, lw=3.6); s = (t >= t2) & (t <= z2); ax.fill_between(t[s], 0, q[s], color=PURPLE, alpha=.3, lw=0); tax(ax, 0, 12, 0, '$t$'); yaxis(ax, -.9, 1.95, '$i_L$', RED); dots(ax, 0, 11.5, x, RED); lab(ax, -.15, x, '$I_o$', RED, ha='right'); lab(ax, -.15, x + 1, r'$I_o+\frac{V_s}{Z_0}$', RED, ha='right') if 0 else None
    ax.plot([t2], [0], 'o', color=RED, ms=11, zorder=5); note(ax, 'open the switch here', (t2, 0), (t2 + 1.3, 1.25), RED, ha='left') if 0 else ax.annotate('open the\nswitch here', (t2, 0), (t2 + 1.0, 1.25), color=RED, ha='center', va='center', arrowprops=dict(arrowstyle='-', color=RED, lw=1.1)); lab(ax, 8.9, -1.05, 'switch still closed:\nringing goes on', GREY); lab(ax, (t2 + z2) / 2, -.95, 'back to\nthe source', PURPLE, fontsize=15) if 0 else ax.annotate('current back\nto the source', ((t2 + z2) / 2, -.2), (3.1, -.95), color=PURPLE, ha='center', va='center', arrowprops=dict(arrowstyle='-', color=PURPLE, lw=1.1)); return f

def plane(kind):
    """state plane: v in V_s, Z0 i in V_s"""
    f, ax = canvas(9.4, 7, (-.75, 3.35), (-.95, 2.35) if kind == 'zcs' else (-1.95, 1.95)); s = dict(arrowstyle='-|>', color=INK, lw=1.6, mutation_scale=18, shrinkA=0, shrinkB=0); lo = -.75 if kind == 'zcs' else -1.8; hi = 2.3 if kind == 'zcs' else 1.9; ax.annotate('', (3.2, 0), (-.3, 0), arrowprops=s); ax.annotate('', (0, hi), (0, lo), arrowprops=s); ax.text(3.2, -.17, '$v_C$', color=BLUE, ha='center', va='center', fontsize=21); ax.text(.1, hi - .02, '$Z_0i_L$', color=RED, ha='left', va='center', fontsize=21); return f, ax
def way(ax, vs, is_, c, lw=3, at=.5):
    ax.plot(vs, is_, color=c, lw=lw); k = int(at * (len(vs) - 2)); ax.annotate('', (vs[k + 1], is_[k + 1]), (vs[k], is_[k]), arrowprops=dict(arrowstyle='-|>', color=c, lw=lw, mutation_scale=22, shrinkA=0, shrinkB=0))
@fig('EE464/B16_zcs_state_plane')
def zcs_plane():
    x = .6; f, ax = plane('zcs'); t1, t2, t3, i, v = zcs(x); u = np.linspace(t1, t2, 200); L = np.linspace(0, 1, 60); full = np.linspace(0, 2 * pi, 300); ax.plot(1 + np.cos(full), x + np.sin(full), color=GREY, lw=1.3, ls=DASH); way(ax, 0 * L, x * L, RED); way(ax, v(u), i(u), RED, at=.42); way(ax, float(v(t2)) * (1 - L), 0 * L, RED)
    xb = 1.25; ax.plot(1 + np.cos(full), xb + np.sin(full), color=ORANGE, lw=1.8, ls=DASH) ; ax.plot([1], [x], 'o', color=INK, ms=8); ax.annotate('', (1 + np.cos(2.0), x + np.sin(2.0)), (1, x), arrowprops=dict(arrowstyle='-|>', color=PURPLE, lw=2, mutation_scale=16, shrinkA=0, shrinkB=0)); ax.text(.98, x + .52, 'radius $V_s$', color=PURPLE, ha='left', va='center') if 0 else ax.text(.93, x + .42, '$V_s$', color=PURPLE, ha='left', va='center', fontsize=20)
    ax.text(1.08, x - .02, '$(V_s,\\ Z_0I_o)$', ha='left', va='center'); w = dict(fontsize=19, ha='center', va='center')
    ax.text(-.13, x, '$t_1$', ha='right', va='center', fontsize=19); ax.text(float(v(t2)) + .1, -.15, '$t_2$', **w); ax.text(-.13, -.15, '$t_3$', **w); ax.text(2.1, 2.05, '$Z_0I_o>V_s$:\nnever reaches zero', color=ORANGE, ha='left', va='center'); ax.text(2.3, .28, '$i_L=0$: switch off', color=RED, ha='left', va='center') if 0 else ax.annotate('$i_L=0$:\nswitch off', (float(v(t2)), 0), (2.55, .42), color=RED, ha='center', va='center', arrowprops=dict(arrowstyle='-', color=RED, lw=1.1)); return f

@fig('EE464/B16_zcs_energy')
def zcs_energy():
    """charge from the source in one pulse"""
    t1, t2, t3, i, v = zcs(X0); t = np.linspace(0, 8.2, 8000); I = i(t); x = X0; f, ax = bare(9.2, 5.6, (-1.3, 9.2), (-.95, 1.95)); a = t < t2; ax.fill_between(t, 0, np.minimum(I, x), color=BLUE, alpha=.22, lw=0); ax.fill_between(t, x, np.maximum(I, x), color=PURPLE, alpha=.3, lw=0); s = (t > t1 + pi) & (t < t2); ax.fill_between(t[s], I[s], x, color=PURPLE, alpha=.16, lw=0, hatch='///', edgecolor=PURPLE); ax.add_patch(Rectangle((t2, 0), t3 - t2, x, fc=PURPLE, alpha=.12, ec=PURPLE, lw=1.4, ls=DASH)); ax.plot(t, I, color=RED, lw=3); tax(ax, 0, 8.7, 0, '$t$'); yaxis(ax, -.1, 1.85, '$i_L$', RED); dots(ax, 0, 8, x, RED); lab(ax, -.15, x, '$I_o$', RED, ha='right')
    q = np.trapezoid((I - x)[(t >= t1) & (t <= t2)], t[(t >= t1) & (t <= t2)]); print('charge into C', q, 'I_o(t3-t2)', x * (t3 - t2)); lab(ax, 2.1, .3, 'load current', BLUE); lab(ax, 2.15, .95, 'charges $C_r$', PURPLE); lab(ax, (t2 + t3) / 2, .3, '$C_r$ feeds\nthe load', PURPLE)
    for q, n in ((t1, '$t_1$'), (t2, '$t_2$'), (t3, '$t_3$')): lab(ax, q, -.2, n); guide(ax, q, 0, x)
    return f

@fig('EE464/B16_hart_example')
def hart_example():
    """12 V, 10 uH, 0.1 uF, 1 A, 100 kHz"""
    x = 1 * 10 / 12.; t1, t2, t3, i, v = zcs(x); t = np.linspace(0, 20, 12000); u = t % 10; f, (a, b) = plt.subplots(2, 1, figsize=(8.6, 7.6), sharex=True, gridspec_kw=dict(hspace=.14)); chart(a, '', '$i_L$ (A)', RED); chart(b, 'Time (µs)', '$v_C$ (V)', BLUE); a.plot(t, i(u) * 1.2, color=RED); V = 12 * v(u); b.plot(t, V, color=BLUE); b.fill_between(t, 0, V, color=BLUE, alpha=.15, lw=0); m = V[t < 10].mean(); print('times', t1, t2, t3, 'Vo', m, 'peak', V.max(), (i(u) * 1.2).max()); b.axhline(m, color=GREEN, ls=DASH, lw=2); b.text(20.2, m, '7.69 V', color=GREEN, va='center'); a.axhline(1, color=GREY, ls=DASH, lw=1.3); a.text(20.2, 1, '$I_o$', va='center', color=GREY); a.set_xlim(0, 20); a.set_ylim(0, 2.6); b.set_ylim(0, 27)
    a.set_xticks([0, 5, 10, 15, 20]); return f

@fig('EE464/B16_second_branch')
def second_branch():
    """which solution of sin(q) = -Z0 Io / Vs is t2"""
    x = X0; q = np.linspace(-1.2, 7.2, 3000); f, ax = bare(9.2, 6, (-2.0, 8.4), (-1.55, 1.65)); on = (q >= 0) & (q <= pi + np.arcsin(x)); ax.plot(q, np.sin(q), color=GREY, lw=1.8, ls=DASH); ax.plot(q[on], np.sin(q[on]), color=RED, lw=3.6); tax(ax, -1.3, 7.5, 0, r'$\omega_0(t-t_1)$', zero=False); ax.plot([-1.2, 7.2], [-x, -x], color=PURPLE, lw=1.6, ls=DASH); lab(ax, -1.3, -x, r'$-\dfrac{I_oZ_0}{V_s}$', PURPLE, ha='right'); a = np.arcsin(x)
    lab(ax, 1.55, 1.18, r'$\sin\omega_0(t-t_1)$', RED); ax.plot([-a], [-x], 'o', color=GREY, ms=10, zorder=5); ax.plot([pi + a], [-x], 'o', color=RED, ms=11, zorder=5); note(ax, 'calculator:\nbefore $t_1$', (-a, -x), (-.35, -1.28), GREY); note(ax, r'$t_2$: $\pi+\sin^{-1}\dfrac{I_oZ_0}{V_s}$', (pi + a, -x), (4.6, .78), RED, bbox=dict(fc='white', ec='none', pad=1)); guide(ax, pi, 0, 0); lab(ax, pi - .1, -.2, r'$\pi$', ha='right'); lab(ax, .12, -.2, '0', ha='left'); span(ax, pi, pi + a, -1.15, '', fs=12); lab(ax, pi + a / 2, -1.38, r'$\sin^{-1}\frac{I_oZ_0}{V_s}$', fontsize=19); guide(ax, pi, -1.15, 0); guide(ax, pi + a, -1.15, 0); return f

"""EE464/02 Regulated power supplies, waveforms and characteristics (linear regulator, flyback, forward)"""
from kit import *
from B13_lib import thin, shade
DASH = (0, (4, 4)); AR = dict(arrowstyle='<|-|>', color=INK, lw=1.2, mutation_scale=11, shrinkA=0, shrinkB=0)
def bare(axs):
    for a in axs: a.spines[:].set_visible(False); a.set_xticks([]); a.set_yticks([])
def vd(ax, x, y0, y1, s, color=INK, ha='left', dx=.02): ax.annotate('', (x, y1), (x, y0), arrowprops={**AR, 'color': color}); ax.text(x + (dx if ha == 'left' else -dx), (y0 + y1) / 2, s, ha=ha, va='center', color=color)
def lab(ax, x, y, s, **k): ax.text(x, y, s, bbox=dict(fc='white', ec='none', pad=1.5), **{**dict(ha='center', va='center'), **k})

@fig('EE464/B13_linear_power')
def linear_power():
    """5 V, 1 A: power taken from the unregulated supply at three grid voltages; 8 V is the least that is needed"""
    g = np.array([.85, 1, 1.1]); V = 8 * g / .85; print('Vd', V, 'eta', 5 / V, 'loss', V - 5); f, a = plt.subplots(figsize=(8.2, 5.8)); a.spines[['top', 'right']].set_visible(False); x = np.arange(3)
    a.bar(x, [5] * 3, .56, color='#b9cbe8', ec=BLUE, lw=1.6); a.bar(x, V - 5, .56, bottom=5, color='#f6d3a6', ec=ORANGE, lw=1.6)
    for k in range(3): a.text(k, 2.5, 'load\n5 W', ha='center', va='center', color=BLUE); a.text(k, 5 + (V[k] - 5) / 2, f'heat {V[k] - 5:.1f} W', ha='center', va='center', color=ORANGE); a.text(k, V[k] + .2, f'$\\eta$ = {500 / V[k]:.0f} %', ha='center', va='bottom', fontweight='bold')
    a.set_xticks(x, [f'grid $-15$ %\n$V_d$ = {V[0]:.1f} V', f'nominal\n$V_d$ = {V[1]:.1f} V', f'grid $+10$ %\n$V_d$ = {V[2]:.1f} V']); a.set_ylabel('Power from $V_d$ (W)'); a.set_ylim(0, 12); a.tick_params(length=0, axis='x'); return f

@fig('EE464/B13_flyback_balance')
def flyback_balance():
    """flux and primary voltage of the flyback converter in CCM, D = 0.4"""
    D = .4; T = [0, D, 1, 1 + D, 2]; ph = [.55, 1, .55, 1, .55]; r = D / (1 - D); f, (a, b) = waves(2, w=8.4, h=3.3, ratios=[1, 1.1]); a.plot(T, ph, color=PURPLE); axis(a, '$\\Phi$', '$t$', x=(0, 2), y=(0, 1), color=PURPLE)
    a.plot([1, 1 + D + .12], [1, 1], color=GREY, lw=1, ls=DASH); [a.plot([D, 1 + D + .12], [1, 1], color=GREY, lw=1, ls=DASH)]; a.plot([0, 1.1], [.55, .55], color=GREY, lw=1, ls=DASH, zorder=0); vd(a, 1.0, .55, 1, '$\\Delta\\Phi$', ha='right'); a.text(.22, .36, 'slope $\\dfrac{V_d}{N_1}$', ha='center', va='center', color=PURPLE); a.text(.78, .36, 'slope $-\\dfrac{V_o}{N_2}$', ha='center', va='center', color=PURPLE)
    t = np.linspace(0, 2, 4001); v = np.where(t % 1 < D, 1, -r); v[-1] = -r; b.plot(t, v, color=BLUE); shade(b, t, np.maximum(v, 0), color=BLUE); shade(b, t, np.minimum(v, 0), color=RED); axis(b, '$v_1$', '$t$', x=(0, 2), y=(-r, 1.3), color=BLUE); ymark(b, 1, '$V_d$'); ymark(b, -r, r'$-V_o\dfrac{N_1}{N_2}$'); b.text(D / 2, .5, 'A', ha='center', va='center', fontsize=20); b.text(D + (1 - D) / 2, -r / 2, 'A', ha='center', va='center', fontsize=20)
    [a.plot([x, x], [0, y], color=GREY, lw=1, ls=DASH, zorder=0) for x, y in ((D, 1), (1, .55))]; xmarks(a, {D: '$DT_s$', 1: '$T_s$'}); return f

@fig('EE464/B13_flyback_stress')
def flyback_stress():
    """switch current and voltage, D = 0.4"""
    D = .4; t = np.linspace(0, 2, 8001); q = t % 1; av, r = 1, .5; i = np.where(q < D, av - r / 2 + r * q / D, 0); v = np.where(q < D, 0, 1 / (1 - D)); i[-1] = 0; v[-1] = v[-2]
    f, (a, b) = waves(2, w=8.6, h=3.4, ratios=[1, 1.15]); f.subplots_adjust(hspace=.36); a.plot(t, i, color=RED); shade(a, t, i); axis(a, '$i_{sw}$', '$t$', x=(0, 2), y=(0, 1.25), color=RED); a.plot([0, .62], [av, av], color=GREY, lw=1.1, ls=DASH); a.plot([D, .9], [av + r / 2] * 2, color=GREY, lw=1.1, ls=DASH); a.annotate('', (.55, av), (.55, 0), arrowprops=AR); a.text(.57, .5, '$\\dfrac{1}{1-D}\\,\\dfrac{N_2}{N_1}I_o$', va='center'); a.annotate('$\\dfrac{\\Delta i}{2}$', (.55, av + r / 4), (.7, av + r / 4 - .01), va='center', ha='left', arrowprops=dict(arrowstyle='-', color=INK, lw=1)); a.annotate('', (.55, av + r / 2), (.55, av), arrowprops=dict(AR, mutation_scale=8)); a.text(.93, av + r / 2, '$\\hat I_{sw}$', color=RED, va='center')
    b.plot(t, v, color=BLUE); shade(b, t, v, color=BLUE, alpha=.12); axis(b, '$v_{sw}$', '$t$', x=(0, 2), y=(0, 1.67), color=BLUE); b.plot([0, 2], [1, 1], color=GREY, lw=1.1, ls=DASH); b.annotate('', (.55, 1), (.55, 0), arrowprops=AR); b.text(.57, .5, '$V_d$', va='center'); b.annotate('', (.55, 1 / (1 - D)), (.55, 1), arrowprops=AR); b.text(.57, 1.33, r'$\dfrac{N_1}{N_2}V_o$', va='center'); xmarks(b, {D: '$DT_s$', 1: '$T_s$'}); return f

LK, CO, I0, VD, VR, RW = 5e-6, 100e-12, 1.5, 325, 100, 20
def turnoff(Vsn=None, T=1.4e-6, h=2e-11):
    """drain voltage and leakage current after turn-off: the secondary holds L_m at -V_r, L_lk rings with C_oss; Vsn = ideal RCD clamp"""
    n = int(T / h); v = np.zeros(n); i = np.zeros(n); d = np.zeros(n); i[0] = I0; on = False
    for k in range(n - 1):
        on = on or v[k] >= VD + VR; vk = v[k] + h * i[k] / CO; d[k] = 0
        if Vsn and vk >= VD + Vsn and i[k] > 0: vk = VD + Vsn; d[k] = i[k]
        v[k + 1] = vk; i[k + 1] = i[k] + h * (VD + VR - vk - RW * i[k]) / LK if on else I0
    return tuple(z[::25] for z in (np.arange(n) * h * 1e9, v, i, d))

@fig('EE464/B13_flyback_spike')
def flyback_spike():
    t, v, i, _ = turnoff(); print('peak', v.max(), 'Z', np.sqrt(LK / CO), 'f MHz', 1e-6 / 2 / np.pi / np.sqrt(LK * CO), 'E uJ', .5e6 * LK * I0 ** 2); f, a = plot(8, 5.8, 'Time after turn-off (ns)', '$v_{DS}$ (V)'); a.plot(np.r_[-120, 0, t], np.r_[0, 0, v], color=BLUE); a.set_xlim(-120, 1300); a.set_ylim(0, 860)
    for y, s, c in ((325, '$V_d$', GREY), (425, '$V_d+\\frac{N_1}{N_2}V_o$', INK)): a.axhline(y, color=c, lw=1.2, ls=DASH, zorder=1); a.text(1310, y, s, va='center', ha='left', color=c)
    a.axhline(650, color=RED, lw=1.6, ls=DASH); a.text(1290, 662, 'rating of a 650 V transistor', color=RED, ha='right', va='bottom'); m = v.argmax(); a.annotate(f'{v.max():.0f} V', (t[m], v[m]), (t[m] + 90, 790), color=PURPLE, va='center', arrowprops=dict(arrowstyle='-', color=PURPLE, lw=1.1)); a.text(620, 190, '$L_{lk}$ rings with $C_{oss}$', color=PURPLE, ha='center'); return f

@fig('EE464/B13_rcd_clamp')
def rcd_clamp():
    Vs = 200; t, v, i, dd = turnoff(Vs); print('clamp time', (dd > 0).sum() * .5, 'theory', LK * I0 / (Vs - VR) * 1e9, 'E uJ', Vs * dd.sum() * 5e-10 * 1e6, 'theory', .5e6 * LK * I0 ** 2 * Vs / (Vs - VR))
    f, (a, b) = plt.subplots(2, 1, figsize=(8, 6.6), sharex=True, gridspec_kw=dict(height_ratios=[1.5, 1], hspace=.16)); T = np.r_[-60, 0, t]; a.plot(T, np.r_[0, 0, v], color=BLUE); b.plot(t, dd, color=RED); b.plot([-60, 0], [0, 0], color=RED); shade(b, t, dd)
    for q in (a, b): q.spines[['top', 'right']].set_visible(False); q.grid(color=SOFT); q.set_axisbelow(True)
    a.set_xlim(-60, 600); a.set_ylim(0, 620); a.set_ylabel('$v_{DS}$ (V)', color=BLUE); b.set_ylabel('$i_{clamp}$ (A)', color=RED); b.set_xlabel('Time after turn-off (ns)'); b.set_ylim(0, 1.8)
    a.axhline(425, color=INK, lw=1.2, ls=DASH, zorder=1); a.axhline(325, color=GREY, lw=1.2, ls=DASH, zorder=1); a.plot([0, 600], [525, 525], color=PURPLE, lw=1.2, ls=DASH, zorder=1); a.text(606, 325, '$V_d$', color=GREY, va='center'); a.text(606, 425, '$V_d+V_r$', va='center'); a.text(606, 525, '$V_d+V_{sn}$', color=PURPLE, va='center')
    k = np.nonzero(dd)[0]; t0, t1 = t[k[0]], t[k[-1]]; b.annotate('', (t1, .16), (t0, .16), arrowprops=dict(AR, mutation_scale=9)); b.text(t1 + 12, .24, '$\\Delta t$', va='center'); b.text(t0 + 26, 1.45, 'slope $-\\dfrac{V_{sn}-V_r}{L_{lk}}$', color=RED, va='center'); return f

@fig('EE464/B13_flyback_dcm_gain')
def dcm_gain():
    """output voltage against load resistance, 48 V, N1:N2 = 2:1, Lm*fs = 9.5 ohm (190 uH, 50 kHz)"""
    Vd, n, X = 48, .5, 190e-6 * 5e4; R = np.linspace(2, 60, 900); f, a = plot(8, 5.8, 'Load resistance $R$ ($\\Omega$)', '$V_o$ (V)')
    for D, c, al in ((.3, GREY, .8), (.4, BLUE, 1), (.5, GREY, .8)):
        Rb = 2 * X * n * n / (1 - D) ** 2; cc = Vd * n * D / (1 - D); V = np.where(R < Rb, cc, Vd * D * np.sqrt(R / 2 / X)); a.plot(R, V, color=c, alpha=al, lw=2.8 if D == .4 else 1.8); a.plot(Rb, cc, 'o', color=c, ms=8); a.text(61, V[-1], f'$D$ = {D}', va='center', color=c); print(D, Rb, cc, Vd * D * np.sqrt(40 / 2 / X))
    a.set_xlim(0, 60); a.set_ylim(0, 45); a.text(6.6, 18, 'CCM', color=BLUE, ha='center'); a.text(33, 12.5, 'DCM: rises with $\\sqrt{R}$', color=BLUE, ha='left'); a.annotate('boundary 13.2 $\\Omega$', (13.2, 16), (17, 6), color=BLUE, ha='left', va='center', arrowprops=dict(arrowstyle='-', color=BLUE, lw=1.1)); return f

@fig('EE464/B13_flyback_ccm_dcm')
def ccm_dcm():
    """same 30 W, 48 V to 16 V, 50 kHz, N1:N2 = 2:1: 500 uH (CCM) and 60 uH (DCM)"""
    Vd, Vo, P, fs, n = 48, 16, 30, 5e4, .5; Io = P / Vo; t = np.linspace(0, 1.9999, 8000); q = t % 1; f, axs = plt.subplots(2, 2, figsize=(10, 6.6), sharex=True, sharey='row', gridspec_kw=dict(hspace=.42, wspace=.12)); bare(axs.flat)
    for c, (L, nm) in enumerate(((500e-6, 'CCM, $L_m$ = 500 $\\mu$H'), (60e-6, 'DCM, $L_m$ = 60 $\\mu$H'))):
        if not c: D = .4; d = Vd * D / L / fs; m = Io * n / (1 - D); i1 = np.where(q < D, m - d / 2 + d * q / D, 0); i2 = np.where(q >= D, m + d / 2 - d * (q - D) / (1 - D), 0) / n
        else: D = np.sqrt(2 * P * L * fs) / Vd; p = Vd * D / L / fs; D2 = D * Vd * n / Vo; i1 = np.where(q < D, p * q / D, 0); i2 = np.where((q >= D) & (q < D + D2), p * (1 - (q - D) / D2), 0) / n
        rs = lambda x: np.sqrt((x ** 2).mean()); print(nm, 'D', D, 'pk', i1.max(), i2.max(), 'rms', rs(i1), rs(i2), 'P', Vd * i1.mean(), Vo * i2.mean(), 'E mJ', .5e3 * L * i1.max() ** 2)
        for ax, i, y, s in ((axs[0, c], i1, '$i_{sw}$', 4.47), (axs[1, c], i2, '$i_D$', 8.94)):
            col = RED if s < 5 else ORANGE; ax.plot(t, i, color=col); shade(ax, t, i, color=col); axis(ax, y, '$t$', x=(0, 2), y=(0, s), color=col); ax.text(1.05, s * 1.19, f'peak {i.max():.1f} A, rms {rs(i):.1f} A', ha='center', va='bottom')
        axs[0, c].set_title(nm, fontweight='bold', color=INK if not c else RED, pad=34)
    return f

@fig('EE464/B13_forward_vx')
def forward_vx():
    """forward converter 48 V to 5 V with N1:N2 = 4:1, D = 0.417"""
    D = 5 / 12; t = np.linspace(0, 1.9999, 8000); on = t % 1 < D; vx = on * 12.; vL = vx - 5; f, (a, b) = waves(2, w=8.4, h=3.2, ratios=[1, 1.15]); a.plot(t, vx, color=BLUE); shade(a, t, vx, color=BLUE, alpha=.13); axis(a, '$v_x$', '$t$', x=(0, 2), y=(0, 15), color=BLUE); ymark(a, 12, r'$\dfrac{N_2}{N_1}V_d$'); a.plot([0, 2], [5, 5], color=INK, ls=DASH, lw=1.6); a.text(2.02, 5, '$V_o$', va='center'); lab(a, .71, 8.2, 'average = $D\\dfrac{N_2}{N_1}V_d$', fontsize=16)
    b.plot(t, vL, color=RED); shade(b, t, np.maximum(vL, 0), color=BLUE); shade(b, t, np.minimum(vL, 0), color=RED); axis(b, '$v_L$', '$t$', x=(0, 2), y=(-5, 9.5), color=RED); ymark(b, 7, r'$\dfrac{N_2}{N_1}V_d-V_o$'); ymark(b, -5, '$-V_o$'); [b.text(x, y, 'A', ha='center', va='center', fontsize=20) for x, y in ((D / 2, 3.5), (D + (1 - D) / 2, -2.5))]; a.set_zorder(-1); xmarks(a, {D: '$DT_s$', 1: '$T_s$'}); return f

@fig('EE464/B13_forward_reset')
def forward_reset():
    """volt-second balance of the magnetizing inductance, N3 = 0.75 N1, D = 0.4"""
    D, r = .4, .75; X = D * r; t = np.linspace(0, 1.9999, 8000); q = t % 1; v = np.where(q < D, 1, np.where(q < D + X, -1 / r, 0)); i = np.interp(q, [0, D, D + X, 1], [0, 1, 0, 0]); sw = 1 - v; f, axs = waves(3, w=8.6, h=2.5, ratios=[1.25, .85, 1.1]); a, b, c = axs; f.subplots_adjust(hspace=.36)
    a.plot(t, v, color=BLUE); shade(a, t, np.maximum(v, 0), color=BLUE); shade(a, t, np.minimum(v, 0), color=RED); axis(a, '$v_1$', '$t$', x=(0, 2), y=(-1 / r, 1.6), color=BLUE); ymark(a, 1, '$V_s$'); ymark(a, -1 / r, r'$-\dfrac{N_1}{N_3}V_s$', x1=D); a.text(D / 2, .47, 'A', ha='center', va='center', fontsize=19); a.text(D + X / 2, -.68, 'A', ha='center', va='center', fontsize=19)
    b.plot(t, i, color=RED); shade(b, t, i, alpha=.12); axis(b, '$i_{L_m}$', '$t$', x=(0, 2), y=(0, 1), color=RED); xmarks(b, {D: '$DT$', 1: '$T$'}); dim(b, D, D + X, -.5, '$\\Delta T_x$', above=False); b.plot([D + X] * 2, [-.6, 0], color=GREY, lw=1); b.plot([D, D], [-.6, -.42], color=GREY, lw=1); b.set_ylim(-.95, 1.2)
    c.plot(t, sw, color=BLUE); shade(c, t, sw, color=BLUE, alpha=.12); axis(c, '$v_{SW}$', '$t$', x=(0, 2), y=(0, 1.35 + 1.35 / r), color=BLUE); ymark(c, 1, '$V_s$', x1=D + X); ymark(c, 1 + 1 / r, r'$V_s\left(1+\dfrac{N_1}{N_3}\right)$', x1=None); c.plot([0, D], [1 + 1 / r] * 2, color=GREY, lw=1.1, ls=DASH); return f

@fig('EE464/B13_forward_dmax')
def forward_dmax():
    D = np.linspace(.2, .8, 300); f, a = plot(7.6, 6, 'Largest duty cycle $D_{max}$', 'Switch voltage  $V_{sw}\\,/\\,V_d$'); a.plot(D, 1 / (1 - D), color=BLUE); a.set_xlim(.2, .8); a.set_ylim(0, 5)
    for r, s, dx, ha in ((2, '$N_3=2N_1$', .02, 'left'), (1, '$N_3=N_1$', .02, 'left'), (.5, '$N_3=\\frac{1}{2}N_1$', .02, 'left')): x = 1 / (1 + r); y = 1 + 1 / r; a.plot([x, x, .2], [0, y, y], color=GREY, lw=1.1, ls=DASH, zorder=1); a.plot(x, y, 'o', color=RED, ms=11, zorder=4); a.text(x + dx, y - .28, s, color=RED, ha=ha, va='center'); print(r, x, y)
    a.text(.36, 3.9, '$\\dfrac{V_{sw}}{V_d}=\\dfrac{1}{1-D_{max}}$', color=BLUE, ha='center', va='center', fontsize=20); a.set_xticks([.2, 1 / 3, .5, 2 / 3, .8], ['0.2', '0.33', '0.5', '0.67', '0.8']); return f

@fig('EE464/B13_output_current')
def output_current():
    """current into the output capacitor and load, 48 V to 16 V, 30 W: flyback (500 uH) and forward (30 % ripple)"""
    Io = 30 / 16; t = np.linspace(0, 1.9999, 8000); q = t % 1; D = .4; d = 48 * D / 500e-6 / 5e4 / .5; m = Io / (1 - D); fb = np.where(q >= D, m + d / 2 - d * (q - D) / (1 - D), 0); r = .3 * Io; fw = np.where(q < D, Io - r / 2 + r * q / D, Io + r / 2 - r * (q - D) / (1 - D)); f, axs = waves(2, w=8.4, h=3.2); rs = lambda x: np.sqrt(((x - x.mean()) ** 2).mean())
    for ax, i, n, c, w in zip(axs, (fw, fb), ('$i_L$', '$i_D$'), (RED, ORANGE), ('Forward', 'Flyback')):
        print(w, i.mean(), rs(i)); ax.plot(t, i, color=c); shade(ax, t, i, Io, color=c, alpha=.25); axis(ax, n, '$t$', x=(0, 2), y=(0, 3.9), color=c); ax.plot([0, 2], [Io, Io], color=INK, ls=DASH, lw=1.5); ax.text(2.02, Io, '$I_o$', va='center'); ax.text(.02 if w == 'Forward' else .02, 3.75, f'{w}: capacitor current {rs(i):.2f} A rms', va='center', ha='left', fontweight='bold', bbox=dict(fc='white', ec='none', pad=2))
    axs[1].set_ylim(-.3, 5.2); axs[1].texts[-1].set_y(4.7); return f

@fig('EE464/B13_forward_flyback')
def forward_flyback():
    f, (a, b) = plt.subplots(2, 1, figsize=(7.6, 7.6), gridspec_kw=dict(hspace=.42)); [(q.spines[['top', 'right']].set_visible(False), q.grid(color=SOFT), q.set_axisbelow(True)) for q in (a, b)]; x = np.linspace(1e-4, 1.4, 900)
    for D, c in ((.2, GREY), (.4, BLUE)): y = np.where(x < 4 * D * (1 - D), D * D / (D * D + x / 4), D); a.plot(x, y, color=c); a.text(1.42, D, f'$D$ = {D}', va='center', color=c); a.plot(4 * D * (1 - D), D, 'o', color=c, ms=8)
    a.set_xlim(0, 1.4); a.set_ylim(0, 1.05); a.set_xticks([0], ['0']); a.set_xlabel('Load current'); a.set_ylabel('$V_o\\,/\\,V_{o,max}$'); a.annotate('DCM: $V_o$ climbs to $V_{o,max}=\\frac{N_2}{N_1}V_d$', (.12, .57), (.36, .82), va='center', arrowprops=dict(arrowstyle='-', color=INK, lw=1.1))
    D = np.linspace(0, .7, 200); b.plot(D, 1 / (1 - D), color=ORANGE); b.plot([0, .5], [2, 2], color=BLUE); b.plot(.5, 2, 'o', color=BLUE, ms=8); b.set_xlim(0, .7); b.set_ylim(0, 3.4); b.set_xlabel('Duty cycle $D$'); b.set_ylabel('$V_{sw}\\,/\\,V_d$'); b.text(.22, 2.2, 'forward ($N_3=N_1$)', color=BLUE, ha='center'); b.text(.36, 1.2, 'flyback $\\dfrac{1}{1-D}$', color=ORANGE, ha='left', va='center'); return f

@fig('EE464/B13_two_switch_voltage')
def two_switch_voltage():
    """voltage of one switch, ideal parts, D = 0.35: single-switch forward with N3 = N1 and two-switch forward"""
    D = .35; t = np.linspace(0, 1.9999, 8000); q = t % 1; f, axs = waves(2, w=8.4, h=3.1)
    for ax, u, w, m in zip(axs, ((0, 2, 1), (0, 1, .5)), ('One switch, reset winding', 'Two switches, each'), ((2, 1), (1, .5))):
        v = np.where(q < D, u[0], np.where(q < 2 * D, u[1], u[2])); ax.plot(t, v, color=BLUE); shade(ax, t, v, color=BLUE, alpha=.13); axis(ax, '', '$t$', x=(0, 2), y=(0, 2)); [ymark(ax, y, {2: '$2V_d$', 1: '$V_d$', .5: '$V_d/2$'}[y], x1=2) for y in m]; ax.text(1.02, 2.3, w, ha='center', va='bottom', fontweight='bold')
    [axs[0].text(x, .5, s, ha='center', va='center', fontsize=15) for x, s in ((D / 2, 'on'), (1.5 * D, 'reset'), (.85, 'rest'))]; xmarks(axs[1], {D: '$DT_s$', 2 * D: '$2DT_s$', 1: '$T_s$'}); return f

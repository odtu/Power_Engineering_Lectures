"""EE464/04 waveforms and characteristics: bridge converters, current-fed gain, PFC, PWM ripple, dead time"""
from kit import *
from B13_lib import thin, shade
DASH = (0, (4, 4)); AR = dict(arrowstyle='<|-|>', color=INK, lw=1.2, mutation_scale=11, shrinkA=0, shrinkB=0)
def boxed(axs):
    for q in axs: q.spines[['top', 'right']].set_visible(False); q.grid(color=SOFT); q.set_axisbelow(True)

@fig('EE464/B13_bridge_vsw')
def bridge_vsw():
    """voltage of one switch over a period, D = 0.33"""
    D = .33; t = np.linspace(0, 1.9999, 6000); q = t % 1; f, axs = waves(2, w=8.4, h=3.1)
    for ax, m, w in zip(axs, (1, .5), ('Push-pull, switch $Sw_1$', 'Full bridge, switch $Sw_1$')):
        v = np.where(q < D, 0, np.where((q >= .5) & (q < .5 + D), 2 * m, m)); ax.plot(t, v, color=BLUE); shade(ax, t, v, color=BLUE, alpha=.13); axis(ax, '', '$t$', x=(0, 2), y=(0, 2)); [ymark(ax, y, {2: '$2V_s$', 1: '$V_s$', .5: '$V_s/2$'}[y], x1=2) for y in (2 * m, m)]; ax.text(1, 2.35, w, ha='center', va='bottom', fontweight='bold')
    [axs[0].text(x, y, s, ha='center', va='center', fontsize=15) for x, y, s in ((D / 2, .45, 'on'), (.5 + D / 2, 1.5, '$Sw_2$ on'))]; xmarks(axs[1], {D: '$DT$', .5: r'$\dfrac{T}{2}$', 1: '$T$'}); return f

@fig('EE464/B13_bridge_leakage')
def bridge_leakage():
    """400 V, 8:1, 40 A, 100 kHz, D = 0.4, 20 uH: the primary current needs L*I/V = 250 ns before the pulse reaches the output"""
    Vs, n, Io, Lk, T, D = 400, 1 / 8, 40, 20e-6, 1e-5, .4; I = n * Io; d = Lk * I / Vs / T; print('lost', d * T * 1e9, 'ns; dVo', 2 * n * Vs * d, 'Vo', 2 * n * Vs * (D - d)); t = np.linspace(0, .99999, 20000); h = t % .5; s = np.where(t < .5, 1, -1)
    vp = np.where(h < D, 1., np.where(h < D + d, -1, 0)) * s; ip = np.interp(h, [0, d, D, D + d, .5], [0, 1, 1, 0, 0]) * s; vx = ((h > d) & (h < D)) * 1.; f, axs = waves(3, w=8.8, h=2.4, ratios=[1.2, 1.1, 1]); f.subplots_adjust(hspace=.36); a, b, c = axs; T_ = t * 10
    a.plot(T_, vp, color=BLUE); shade(a, T_, vp, color=BLUE, alpha=.13); axis(a, '$v_P$', '$t$', x=(0, 10), y=(-1, 1.45), color=BLUE); ymark(a, 1, '$V_s$'); ymark(a, -1, '$-V_s$'); b.plot(T_, ip, color=RED); shade(b, T_, ip); axis(b, '$i_P$', '$t$', x=(0, 10), y=(-1, 1.75), color=RED); ymark(b, 1, r'$\frac{N_S}{N_P}I_o$')
    c.plot(T_, vx, color=BLUE); shade(c, T_, vx, color=BLUE, alpha=.13); axis(c, '$v_x$', '$t$', x=(0, 10), y=(0, 1.6), color=BLUE); ymark(c, 1, r'$\frac{N_S}{N_P}V_s$')
    for x in (0, 5): c.fill_between([x, x + 10 * d], 0, 1, color=PURPLE, alpha=.45, lw=0)
    c.annotate('lost: $\\Delta t$ = 250 ns', (.14, .5), (.75, .5), color=PURPLE, va='center', ha='left', arrowprops=dict(arrowstyle='-', color=PURPLE, lw=1.1)); b.annotate('slope $V_s/L_{lk}$', (.17, .7), (.9, .45), color=PURPLE, va='center', ha='left', arrowprops=dict(arrowstyle='-', color=PURPLE, lw=1.1)); xmarks(c, {4: '4 µs', 5: '5 µs', 10: '10 µs'}); return f

@fig('EE464/B13_half_full')
def half_full():
    """primary voltage and current for the same power: 400 V, 1 kW, D = 0.4"""
    D = .4; t = np.linspace(0, 1.9999, 8000); s = (t % 1 < D) * 1. - ((t % 1 >= .5) & (t % 1 < .5 + D)); P = 1000; V = (400, 200); f, axs = plt.subplots(2, 2, figsize=(9.6, 6.4), sharex=True, sharey='row', gridspec_kw=dict(hspace=.3, wspace=.12))
    for c, (v, n) in enumerate(zip(V, ('Full bridge', 'Half bridge'))):
        i = P / (2 * D * v) + 1e-9; rms = i * np.sqrt(2 * D); print(n, i, rms)
        for ax, y, m, k, nm in ((axs[0, c], v * s, 400, BLUE, '$v_P$'), (axs[1, c], i * s, 6.25, RED, '$i_P$')):
            ax.spines[:].set_visible(False); ax.set_xticks([]); ax.set_yticks([]); ax.plot(t, y, color=k); shade(ax, t, y, color=k); axis(ax, nm, '$t$', x=(0, 2), y=(-m, m * 1.25), color=k); ax.text(1.4, m * 1.03, f'{v} V' if k == BLUE else f'{i:.1f} A', ha='left', va='bottom', color=k) if (v == 400) == (k == BLUE) else ax.text(1.4, m * .55, f'{v} V' if k == BLUE else f'{i:.1f} A', ha='left', va='bottom', color=k)
        axs[0, c].set_title(n, fontweight='bold', pad=12)
    return f

@fig('EE464/B13_switch_stress')
def switch_stress():
    """blocking voltage of the switch from a 400 V dc link, without spikes"""
    r = [('Flyback, $D$ = 0.4', 1 / .6), ('Forward, $N_3=N_1$', 2), ('Push-pull', 2), ('Half bridge', 1), ('Full bridge', 1)]; f, a = plt.subplots(figsize=(7.4, 6.2)); a.spines[['top', 'right']].set_visible(False); y = np.arange(5)[::-1]; v = np.array([400 * q for _, q in r]); a.barh(y, v, .56, color=['#e48a99'] * 3 + ['#b9cbe8'] * 2, ec=[RED] * 3 + [BLUE] * 2, lw=1.6); a.axvline(400, color=INK, lw=1.4, ls=DASH, zorder=3); a.text(400, 4.62, 'dc link', ha='center', va='bottom')
    [a.text(q + 14, k, f'{q:.0f} V', va='center', fontweight='bold') for q, k in zip(v, y)]; a.set_yticks(y, [n for n, _ in r]); a.set_xlabel('Switch blocks (V), without spikes'); a.set_xlim(0, 960); a.set_ylim(-.6, 4.6); a.tick_params(axis='y', length=0); return f

@fig('EE464/B13_currentfed_gain')
def currentfed_gain():
    f, (a, b) = plt.subplots(2, 1, figsize=(8, 7.4), gridspec_kw=dict(height_ratios=[1, 1.5], hspace=.35)); D = .67; g = 1 / 2 / (1 - D); t = np.linspace(0, .99999, 6000); h = t % .5; ov = h < D - .5; v = np.where(ov, 1, 1 - g); a.spines[:].set_visible(False); a.set_xticks([]); a.set_yticks([]); a.plot(t, v, color=BLUE); shade(a, t, np.maximum(v, 0), color=BLUE); shade(a, t, np.minimum(v, 0), color=RED); axis(a, '$v_{L_x}$', '$t$', x=(0, 1), y=(1 - g, 1.5), color=BLUE); ymark(a, 1, '$V_s$'); ymark(a, 1 - g, r'$V_s-V_o\frac{N_P}{N_S}$')
    for x in (0, .5): a.text(x + (D - .5) / 2, .5, 'A', ha='center', va='center', fontsize=18); a.text(x + (D - .5 + .5) / 2, (1 - g) / 2, 'A', ha='center', va='center', fontsize=18)
    a.text((D - .5) / 2, 1.08, 'both on', ha='center', va='bottom', color=GREY, fontsize=15); a.text(.34, .1, 'one on', ha='center', va='bottom', color=GREY, fontsize=15); boxed((b,)); x = np.linspace(0, .5, 50); b.plot(x, 2 * x, color=GREY); x = np.linspace(.5, .9, 300); b.plot(x, 1 / 2 / (1 - x), color=RED); b.plot(.5, 1, 'o', color=INK, ms=8); b.set_xlim(0, 1); b.set_ylim(0, 5); b.set_xlabel('Duty cycle $D$ of one switch'); b.set_ylabel(r'$V_o\,/\,(V_s N_S/N_P)$'); b.text(.24, .95, 'voltage-fed: $2D$', color=GREY, ha='center'); b.text(.71, 2.7, 'current-fed: $\\dfrac{1}{2(1-D)}$', color=RED, ha='right', va='center'); return f

VP, VO, W0 = 230 * np.sqrt(2), 400, 2 * np.pi * 50
@fig('EE464/B13_pfc_duty')
def pfc_duty():
    """duty cycle and ripple of a CCM PFC over half a mains period: 230 V, 400 V, 1 kW, 500 uH, 100 kHz"""
    t = np.linspace(0, .01, 2001); v = VP * np.abs(np.sin(W0 * t)); d = 1 - v / VO; r = v * d / 500e-6 / 1e5; i = np.sqrt(2) * 1000 / 230 * np.abs(np.sin(W0 * t)); print('dmin', d.min(), 'ripple max', r.max(), 'at v', v[r.argmax()], 'ripple at peak', r[1000], 'ipk', i.max()); f, axs = plt.subplots(3, 1, figsize=(8, 8), sharex=True, gridspec_kw=dict(hspace=.22)); boxed(axs); a, b, c = axs; x = t * 1e3
    a.plot(x, v, color=BLUE); a.plot([0, 10], [400, 400], color=INK, ls=DASH, lw=1.6); a.text(10.1, 400, '$V_o$', va='center'); a.set_ylabel('$|v_s|$ (V)', color=BLUE); a.set_ylim(0, 450); a.set_yticks([0, 200, 400]); b.plot(x, d, color=INK); b.set_ylabel('$D$'); b.set_ylim(0, 1.05); b.set_yticks([0, .5, 1]); b.annotate(f'{d.min():.2f}', (5, d.min()), (5, .42), ha='center', arrowprops=dict(arrowstyle='-', color=INK, lw=1))
    c.fill_between(x, np.maximum(i - r / 2, 0), i + r / 2, color=RED, alpha=.25, lw=0); c.plot(x, i, color=RED); c.set_ylabel('$i_L$ (A)', color=RED); c.set_ylim(0, 8); c.set_xlabel('Time (ms)'); c.set_xlim(0, 10); c.annotate('band = ripple $\\Delta i_L$', (3.0, i[600] - r[600] / 2 + .2), (5, 2.2), ha='center', color=RED, arrowprops=dict(arrowstyle='-', color=RED, lw=1)); return f

@fig('EE464/B13_pfc_capacitor')
def pfc_capacitor():
    """power balance of the output capacitor, 1 kW constant power load, 400 V, 470 uF (exact solution)"""
    P, C = 1000, 470e-6; t = np.linspace(0, .02, 3001); p = P * (1 - np.cos(2 * W0 * t)); v = np.sqrt(VO ** 2 - P / C / W0 * np.sin(2 * W0 * t)); print('pp', np.ptp(v), 'formula', P / W0 / C / VO); f, (a, b) = plt.subplots(2, 1, figsize=(8, 6.8), sharex=True, gridspec_kw=dict(hspace=.2)); boxed((a, b)); x = t * 1e3
    a.plot(x, p / 1e3, color=ORANGE); a.plot([0, 20], [1, 1], color=INK, ls=DASH, lw=1.8); a.fill_between(x, p / 1e3, 1, where=p >= P, color=BLUE, alpha=.22, lw=0); a.fill_between(x, p / 1e3, 1, where=p <= P, color=RED, alpha=.2, lw=0); a.text(20.2, 1, '$P_o$', va='center'); a.set_ylabel('Power (kW)', color=ORANGE); a.set_ylim(0, 2.3); a.text(5, 1.42, 'charge', ha='center', color=BLUE); a.text(10, .55, 'discharge', ha='center', color=RED); a.text(1.9, 1.95, '$p_s$', color=ORANGE)
    b.plot(x, v, color=BLUE); b.set_ylabel('$v_o$ (V)', color=BLUE); b.set_xlabel('Time (ms)'); b.set_xlim(0, 20); b.set_ylim(385, 415); b.annotate('', (10, v.max()), (10, v.min()), arrowprops=AR); b.text(10.3, 404.5, '17 V', va='center'); [b.axhline(y, color=GREY, lw=1, ls=DASH, zorder=1) for y in (v.min(), v.max())]; return f

@fig('EE464/B13_pwm_transfer')
def pwm_transfer():
    f, a = plot(7.8, 6, '$v_{control}\\,/\\,\\hat V_{tri}$', '$V_o\\,/\\,V_d$'); a.plot([-1.4, -1, 1, 1.4], [-1, -1, 1, 1], color=BLUE); a.set_xlim(-1.4, 1.4); a.set_ylim(-1.15, 1.15); a.axhline(0, color=INK, lw=1); a.axvline(0, color=INK, lw=1); a.set_xticks([-1, -.5, 0, .5, 1]); a.set_yticks([-1, -.5, 0, .5, 1]); a.plot([.6, .6, -1.4], [-1.15, .6, .6], color=GREY, lw=1.2, ls=DASH, zorder=1); a.plot(.6, .6, 'o', color=RED, ms=11); a.text(.68, .5, '$D_1=0.8$', color=RED, ha='left', va='center'); a.text(-.75, -.98, '$D_1=0$', color=BLUE, va='center', ha='left'); a.text(-.08, .1, '$D_1=0.5$', color=BLUE, ha='right', va='bottom'); a.text(1.2, .88, 'limit', color=GREY, ha='center', va='center'); a.text(-1.2, -.88, 'limit', color=GREY, ha='center', va='center'); return f

def ripple_wave(mode, x=.4, Vd=100, L=1e-3, fs=5e3, N=4000):
    """steady-state current ripple of a load with L and a constant back-emf equal to the average voltage"""
    t = np.arange(2 * N) / N; tri = 1 - 4 * np.abs(((t - .75) % 1) - .5); A, B = (x > tri) * 1., (-x > tri) * 1.; v = Vd * (2 * A - 1 if mode == 'b' else A - B); i = np.r_[0, np.cumsum(v[:-1] - x * Vd)] / fs / N / L; return t / fs * 1e6, v, i - i[:N].mean()
@fig('EE464/B13_ripple_waves')
def ripple_waves():
    f, axs = plt.subplots(2, 2, figsize=(10, 6.6), sharex=True, sharey='row', gridspec_kw=dict(hspace=.16, wspace=.08)); boxed(axs.flat)
    for c, (m, n) in enumerate((('b', 'Bipolar'), ('u', 'Unipolar'))):
        t, v, i = ripple_wave(m); print(n, 'mean', v.mean(), 'pp', np.ptp(i)); a, b = axs[:, c]; a.plot(t, v, color=BLUE); a.axhline(40, color=INK, lw=1.5, ls=DASH); a.set_title(n, fontweight='bold', color=INK if not c else RED); a.set_ylim(-118, 118); a.set_yticks([-100, 0, 100]); b.plot(t, i, color=RED); b.set_ylim(-5.4, 5.4); b.set_yticks([-4, 0, 4]); b.set_xlabel('Time (µs)'); b.set_xlim(0, 400); b.text(200, 4.95, f'{np.ptp(i):.1f} A peak to peak', ha='center', va='center', bbox=dict(fc='white', ec='none', pad=2))
    axs[0, 0].set_ylabel('$v_o$ (V)', color=BLUE); axs[1, 0].set_ylabel('$i_o-I_o$ (A)', color=RED); axs[0, 1].text(200, -30, 'dashed: average 40 V', ha='center', va='center', fontsize=15, bbox=dict(fc='white', ec='none', pad=1)); return f

@fig('EE464/B13_ripple_pp')
def ripple_pp():
    x = np.linspace(-1, 1, 801); f, a = plot(7.8, 6, '$V_o\\,/\\,V_d$', '$\\Delta i_o$  in units of  $V_d\\,/\\,(2Lf_s)$'); a.plot(x, 1 - x ** 2, color=BLUE); a.plot(x, abs(x) * (1 - abs(x)), color=RED); a.set_xlim(-1, 1); a.set_ylim(0, 1.12); a.set_xticks([-1, -.5, 0, .5, 1])
    for m, k in (('b', BLUE), ('u', RED)):
        for q in (.4, .7): _, _, i = ripple_wave(m, q); print(m, q, np.ptp(i) / 10); a.plot(q, np.ptp(i) / 10, 'o', color=k, ms=9)
    a.text(.44, .87, '8.4 A', color=BLUE, ha='left'); a.text(.4, .13, '2.4 A', color=RED, ha='center'); a.text(-.5, .84, 'bipolar', color=BLUE, ha='right'); a.text(-.5, .29, 'unipolar', color=RED, ha='center'); return f

@fig('EE464/B13_dead_time_pulses')
def dead_time_pulses():
    """one leg with positive load current: every pulse becomes shorter by the dead time, a pulse shorter than it disappears"""
    td = .16; T = [(0.35, 1.05), (1.55, 1.95), (2.55, 2.67)]; t = np.linspace(0, 3.2, 12801); idl = sum(((t >= a) & (t < b)) * 1. for a, b in T); up = sum(((t >= a + td) & (t < b)) * 1. for a, b in T); lo = np.ones_like(t)
    for a, b in T: lo[(t >= a) & (t < b + td)] = 0
    f, axs = waves(4, w=8.8, h=1.75); f.subplots_adjust(hspace=.34); an = r'$v_{AN}$'
    for ax, y, n, c in zip(axs, (idl, up, lo, up), ('ideal', '$T_{A+}$', '$T_{A-}$', an), (GREY, INK, INK, BLUE)):
        ax.plot(t, y, color=c); shade(ax, t, y, color=c, alpha=.15); axis(ax, n, '$t$', x=(0, 3.2), y=(0, 1), color=c)
    for a, b in T:
        for ax in axs[1:3]: ax.axvspan(a, a + td, color=PURPLE, alpha=.18, lw=0); ax.axvspan(b, b + td, color=PURPLE, alpha=.18, lw=0)
        axs[3].fill_between([a, min(a + td, b)], 0, 1, color=PURPLE, alpha=.35, lw=0)
    axs[3].text(2.62, 1.12, 'pulse lost', ha='center', va='bottom', color=PURPLE, fontsize=16); axs[3].text(.35 + td / 2, 1.12, '$-t_\\Delta$', ha='center', va='bottom', color=PURPLE); axs[3].text(1.55 + td / 2, 1.12, '$-t_\\Delta$', ha='center', va='bottom', color=PURPLE); axs[3].text(3.25, .55, '$i_o>0$', ha='right', color=RED); return f

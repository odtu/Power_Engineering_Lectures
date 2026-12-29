"""EE464/06 controller design, first half: time budget, loop regions, small-signal pictures, averaging, filter, PWM and delay"""
from B14_lib import *

@fig('EE464/B14_time_budget')
def time_budget():
    f, ax = plot(8.4, 5.4, 'Time (µs)', ''); ax.set_xscale('log'); ax.set_xlim(.1, 100); ax.set_ylim(-.6, 3.7); ax.spines['left'].set_visible(False)
    for k, (n, t) in enumerate((('2 MHz', .5), ('500 kHz', 2), ('100 kHz', 10), ('20 kHz', 50))): c = RED if t < 3 else GREEN; ax.barh(k, t - .1, left=.1, height=.55, color=c, alpha=.3, lw=0); ax.plot([t, t], [k - .275, k + .275], color=c, lw=3); ax.text(.093, k, n, va='center', ha='right', fontweight='bold'); ax.text(t * .92, k, f'{t:g} µs', va='center', ha='right', color=c, fontsize=18)
    ax.axvline(3, color=INK, lw=2, ls=(0, (5, 3)), ymax=.93); ax.text(3, 3.62, 'sample + convert + calculate, about 3 µs', ha='center', va='center', fontsize=16); ax.set_yticks([]); ax.grid(False); ax.set_xticks([.1, 1, 10, 100], ['0.1', '1', '10', '100']); ax.set_title('Switching period', fontsize=19, loc='left', pad=12); return f

@fig('EE464/B14_loop_regions')
def loop_regions():
    q = np.logspace(1, 6, 1500); T0 = T3(q); f, ax = plot(9.6, 6.4, 'Frequency (Hz)', 'Loop gain (dB)'); ax.set_xscale('log'); ax.set_xlim(10, 1e6); ax.set_ylim(-70, 70)
    for a, b, c in ((10, 2e3, GREEN), (8e3, 5e4, BLUE), (1e5, 1e6, RED)): ax.axvspan(a, b, color=c, alpha=.09, lw=0)
    ax.plot(q, db(T0), color=INK, lw=3); ax.axhline(0, color=GREY, lw=1.4); ax.plot([FC], [0], 'o', color=BLUE, ms=11); ax.axvline(FSW, color=RED, lw=1.3, ls=(0, (5, 4)), ymax=.53); ax.text(2.2e5, -62, '$f_s$', color=RED, fontsize=20)
    ax.text(140, -30, 'high gain:\nsmall error', color=GREEN, ha='center', va='center', fontsize=19); ax.text(FC, -48, 'crossover:\nphase margin', color=BLUE, ha='center', va='center', fontsize=19); ax.text(3.2e5, 24, 'low gain:\nno ripple', color=RED, ha='center', va='center', fontsize=19)
    print('loop gain at 10, 100 Hz and fs', db(T3(10.)), db(T3(100.)), db(T3(FSW))); ax.set_xticks(list(hz), list(hz.values())); return f

def Qpm(p): c = np.radians(p); return np.sqrt(np.cos(c)) / np.sin(c)
@fig('EE464/B14_pm_overshoot')
def pm_overshoot():
    """loop w0/s/(1 + s/w2): the closed loop is of second order with Q = sqrt(cos pm)/sin pm"""
    from scipy.signal import TransferFunction, step
    f, (a, b) = plt.subplots(2, 1, figsize=(8, 7.8), gridspec_kw=dict(hspace=.42)); [clean(x) for x in (a, b)]
    for p, c in ((15, RED), (45, BLUE), (70, GREEN)):
        Q = Qpm(p); w2 = np.tan(np.radians(p)); w0 = np.sqrt(1 + 1 / w2 ** 2)   # crossover at 1 rad/s: atan(1/w2) = 90 - pm
        t, y = step(TransferFunction([1], [1 / (w0 * w2), 1 / w0, 1]), T=np.linspace(0, 22, 3000)); a.plot(t, y, color=c); print(p, 'Q', Q, 'check', np.sqrt(w0 / w2), 'peak', y.max(), 'formula', 1 + np.exp(-np.pi / np.sqrt(4 * Q * Q - 1)) if Q > .5 else 1)
        note(a, f'{p}°', *{15: ((3.4, 1.63), (5.4, 1.7)), 45: ((3.6, 1.2), (8.2, 1.52)), 70: ((1.3, .62), (3.0, .3))}[p], c, fontsize=19)
    a.set_xlim(0, 22); a.set_ylim(0, 1.85); a.set_xlabel('$\\omega_c t$'); a.set_ylabel('$v_o/V_{ref}$'); p = np.linspace(5, 76.3, 500); Q = Qpm(p); os = 100 * np.exp(-np.pi / np.sqrt(4 * Q * Q - 1)); b.plot(np.r_[p, 90], np.r_[os, 0], color=INK, lw=3)
    for q, c in ((15, RED), (45, BLUE), (60, ORANGE)): v = 100 * np.exp(-np.pi / np.sqrt(4 * Qpm(q) ** 2 - 1)); b.plot([q], [v], 'o', color=c, ms=10); b.text(q + 2, v + 5, f'{v:.0f} %', color=c)
    b.set_xlim(0, 90); b.set_xticks(range(0, 91, 15)); b.set_ylim(0, 100); b.set_xlabel('Phase margin (degrees)'); b.set_ylabel('Overshoot (%)'); return f

@fig('EE464/B14_small_signal')
def small_signal():
    f, axs = waves(3, 7.4, 2.3, ratios=[1.5, 1, 1]); t = np.linspace(0, 4 * np.pi, 800); v = .16 * np.sin(t); a, b, c = axs
    a.plot(t, 1 + v, color=BLUE); a.plot(t, 1 + 0 * t, color=GREY, lw=1.6, ls=(0, (5, 4))); b.plot(t, 1 + 0 * t, color=INK); c.plot(t, v, color=RED)
    axis(a, '$x$', '$t$', y=(0, 1.2), color=BLUE); axis(b, '$X$', '$t$', y=(0, 1.1)); axis(c, '$\\tilde{x}$', '$t$', y=(-.4, .4), color=RED); a.text(12.9, .42, 'total', ha='right', color=BLUE); b.text(12.9, .42, 'operating point', ha='right'); c.text(12.9, .33, 'small variation', ha='right', color=RED); return f

@fig('EE464/B14_buck_signals')
def buck_signals():
    """switched simulation: the duty cycle varies as a sine of 5 kHz around 0.688; the first cycles are left out"""
    f0, D0, dd = 5e3, .6875, .04; x0 = [25, 5.0]; t, i, v, d = switched_buck(lambda u: D0 + dd * np.sin(2 * np.pi * f0 * u), 10 / f0, x0, 100); n = int(round(1 / f0 / TS)) * 100; s = slice(-2 * n - 1, None); T_ = (t[s] - t[s][0]) * 1e6
    av = lambda y: np.convolve(y, np.r_[.5, np.ones(99), .5] / 100, 'same')[s]
    f, axs = plt.subplots(3, 1, figsize=(8.2, 7.8), sharex=True, gridspec_kw=dict(hspace=.3)); [clean(x) for x in axs]
    dn = np.r_[d, d[-1]][s]; axs[0].plot(T_, dn, color=INK); axs[0].axhline(D0, color=GREY, lw=1.6, ls=(0, (5, 4)))
    for ax, y, c, m in ((axs[1], i, RED, 25), (axs[2], v, BLUE, 5)): ax.plot(T_, y[s], color=c, lw=1, alpha=.55); ax.plot(T_[:-50], av(y)[:-50], color=c, lw=3); ax.axhline(av(y)[:-50].mean(), color=GREY, lw=1.6, ls=(0, (5, 4))); print('mean', av(y)[:-50].mean(), 'range', av(y)[:-50].min(), av(y)[:-50].max())
    for ax, n1, n2 in zip(axs, ('$d$', '$i_L$ (A)', '$v_o$ (V)'), ('$D$', '$I_L$', '$V_o$')): ax.set_ylabel(n1, fontsize=20)
    for ax, n2, y in ((axs[0], '$D$', D0), (axs[1], '$I_L$', 25), (axs[2], '$V_o$', 5)): ax.text(405, y, n2, va='center', fontsize=20, color=GREY)
    axs[0].set_ylim(.63, .75); axs[2].set_xlim(0, 400); axs[2].set_xlabel('Time (µs)'); return f

@fig('EE464/B14_averaging')
def averaging():
    f, axs = waves(3, 7.6, 2.5, ratios=[1, 1, 1]); D = .4; t = np.array([0, D, D, 1, 1, 1 + D, 1 + D, 2]); a, b, c = axs
    a.plot(np.r_[t], [1, 1, 0, 0, 1, 1, 0, 0], color=BLUE); shade(a, [0, D], [1, 1], color=BLUE); a.plot([0, 2], [D, D], color=INK, lw=1.8, ls=(0, (5, 3))); axis(a, '$v_x$', '$t$', x=(0, 2), y=(0, 1.3), color=BLUE); ymark(a, 1, '$v_s$'); a.text(1.72, D + .06, '$d\\,v_s$', fontsize=20, ha='center')
    i = [.8, 1.2, 1.2, .8, .8, 1.2, 1.2, .8]; b.plot(t, i, color=RED); b.plot([0, 2], [1, 1], color=INK, lw=1.8, ls=(0, (5, 3))); axis(b, '$i_L$', '$t$', x=(0, 2), y=(0, 1.2), color=RED); b.text(1.72, 1.12, '$I_L$', fontsize=20, ha='center')
    for k in (0, 1): c.plot([k, k, k + D, k + D], [0, .8, 1.2, 0], color=RED); shade(c, [k, k + D], [.8, 1.2], color=RED); c.plot([k + D, k + 1], [0, 0], color=RED)
    c.plot([0, 2], [D, D], color=INK, lw=1.8, ls=(0, (5, 3))); axis(c, '$i_s$', '$t$', x=(0, 2), y=(0, 1.2), color=RED); c.text(1.72, D + .08, '$d\\,I_L$', fontsize=20, ha='center'); xmarks(c, {D: '$dT_s$', 1: '$T_s$', 2: '$2T_s$'})
    for ax in axs: [ax.plot([q, q], [0, 1.2], color=GREY, lw=1, ls=(0, (4, 4)), zorder=0) for q in (D, 1)]
    return f

@fig('EE464/B14_product_area')
def product_area():
    f, ax = cv(-1.5, 9.4, -1.4, 7.0, .82); V, D, v, d = 6.2, 4.2, 1.1, .85
    for x, y, w, h, c, s in ((0, 0, V, D, SOFT, '$V_s D$'), (V, 0, v, D, '#c9d6ee', ''), (0, D, V, d, '#f6c9cf', '$V_s\\,\\tilde{d}$'), (V, D, v, d, '#e3d3ee', '')): ax.add_patch(Rectangle((x, y), w, h, fc=c, ec=INK, lw=1.8)); T(ax, x + w / 2, y + h / 2, s, fs=23)
    T(ax, V + v / 2, D / 2, '$\\tilde{v}_s D$', BLUE, fs=23); note(ax, '$\\tilde{v}_s\\,\\tilde{d}$', (V + v / 2, D + d / 2), (V + v + 1.1, D + d + .9), PURPLE, fontsize=23); T(ax, V + v + 1.1, D + d + 1.5, 'ignored', PURPLE, fs=17)
    for a, b, s in ((0, V, '$V_s$'), (V, V + v, '$\\tilde{v}_s$')): ar(ax, (a, -.4), (b, -.4), style='<|-|>', lw=1.3, ms=10); T(ax, (a + b) / 2, -.9, s, fs=22)
    for a, b, s in ((0, D, '$D$'), (D, D + d, '$\\tilde{d}$')): ar(ax, (-.4, a), (-.4, b), style='<|-|>', lw=1.3, ms=10); T(ax, -.9, (a + b) / 2, s, fs=22)
    return f

@fig('EE464/B14_input_current')
def input_current():
    f, (a, b) = waves(2, 7.8, 2.9); D, dd, I, di = .45, .12, 1.0, .16
    for ax, D1, I1 in ((a, D, I), (b, D + dd, I + di)):
        for k in range(3): ax.plot([k, k, k + D1, k + D1, k + 1], [0, I1, I1, 0, 0], color=RED); shade(ax, [k, k + min(D, D1)], [I, I], color=RED)
        ax.plot([0, 3], [D1 * I1] * 2, color=INK, lw=1.8, ls=(0, (5, 3)))
    for k in range(3): shade(b, [k, k + D], [I + di] * 2, I, color=BLUE, alpha=.5); shade(b, [k + D, k + D + dd], [I, I], color=ORANGE, alpha=.55); shade(b, [k + D, k + D + dd], [I + di] * 2, I, color=PURPLE, alpha=.6)
    axis(a, '$i_s$', '$t$', x=(0, 3), y=(0, 1.2), color=RED); axis(b, '$i_s$', '$t$', x=(0, 3), y=(0, 1.2), color=RED); a.text(2.72, D * I + .06, '$I_L D$', ha='center', fontsize=20); note(b, '$\\tilde{i}_L D$', (1.22, I + di / 2), (.79, 1.22), BLUE, fontsize=20); note(b, '$I_L\\,\\tilde{d}$', (1 + D + dd / 2, .75), (1.79, .9), ORANGE, fontsize=20); xmarks(a, {D: '$DT_s$', 1: '$T_s$'}); xmarks(b, {D + dd: '$(D+\\tilde{d})T_s$', 1.02: '$\\;\\;\\;\\;\\;T_s$'}); return f

@fig('EE464/B14_lc_bode')
def lc_bode():
    cs = [(.05, GREEN), (.2, BLUE), (2, RED)]; f, a, b = bode2([(lambda q, R=R: Tp(q, R=R, rC=0, rL=0), c, '-') for R, c in cs]); f0 = W0 / 2 / np.pi; a.axvline(f0, color=GREY, lw=1.3, ls=(0, (5, 4))); b.axvline(f0, color=GREY, lw=1.3, ls=(0, (5, 4)))
    for R, c in cs: print('R', R, 'xi', np.sqrt(L_ / C_) / 2 / R, 'peak dB', db(Tp(np.logspace(2, 5, 20001), R=R, rC=0, rL=0)).max())
    a.text(1800, 44, '$R = 2\\ \\Omega$', color=RED, va='center'); a.text(1150, 27, '0.2 Ω', color=BLUE, ha='right', va='center'); a.text(1000, 9, '0.05 Ω', color=GREEN, ha='right', va='center'); a.text(2.4e4, -13, '−40 dB/decade'); a.text(110, 22, '$20\\,\\log V_s$', va='bottom'); b.axhline(-180, color=GREY, lw=1.3, ls=(0, (5, 4))); return f

@fig('EE464/B14_real_filter')
def real_filter():
    f, ax = cv(-1.1, 9.9, -.6, 5.0, .85); t = 4.0; term(ax, (0, t), (0, 0)); L(ax, (.09, t), (.5, t)); ind(ax, (.5, t), (3, t), 1.4); res(ax, (3, t), (5, t), 1.15, PURPLE); L(ax, (5, t), (8.6, t), (8.6, 3.2)); res(ax, (8.6, .8), (8.6, 3.2), 1.15); L(ax, (8.6, .8), (8.6, 0), (.09, 0)); res(ax, (6, 2.1), (6, t), 1.1, PURPLE); cap(ax, (6, 0), (6, 2.1), 1.2); dots(ax, (6, t), (6, 0))
    T(ax, 1.75, t + .65, '$L$', fs=21); T(ax, 4, t + .65, '$r_L$', PURPLE, fs=21); T(ax, 5.35, 3.05, '$r_C$', PURPLE, fs=21); T(ax, 5.35, 1.05, '$C$', fs=21); T(ax, 9.2, 2, '$R$', fs=21); T(ax, 0, 3.3, '+', BLUE, fs=20); T(ax, 0, 2, '$v_x$', BLUE, fs=22); T(ax, 0, .7, '\u2212', BLUE, fs=20); T(ax, 7.6, 3.2, '+', BLUE, fs=20); T(ax, 7.6, 2, '$v_o$', BLUE, fs=22); T(ax, 7.6, .8, '\u2212', BLUE, fs=20); return f

@fig('EE464/B14_esr_bode')
def esr_bode():
    f, a, b = bode2([(lambda q: Tp(q, rC=1e-9, rL=0), GREY, (0, (5, 3))), (lambda q: Tp(q, rL=0), BLUE, '-')], gy=(-90, 30)); fz = WZ / 2 / np.pi
    for x in (a, b): x.axvline(fz, color=PURPLE, lw=1.3, ls=(0, (5, 4)))
    a.text(fz * 1.1, 21, '$f_z = 1/(2\\pi r_C C)$', color=PURPLE, va='center'); a.text(2.2e5, -30, 'with ESR', color=BLUE, ha='center'); a.text(4.5e4, -64, 'without ESR', color=GREY, ha='center'); b.axhline(-180, color=GREY, lw=1, ls=(0, (2, 3))); print('phase at 20 kHz', np.degrees(np.angle(Tp(2e4, rL=0))), np.degrees(np.angle(Tp(2e4, rL=0, rC=1e-9)))); return f

@fig('EE464/B14_pwm_ramp')
def pwm_ramp():
    f, (a, b) = waves(2, 8, 2.8, ratios=[1.5, 1]); t = np.linspace(0, 2.999, 3000); s = t % 1; [a.plot([k, k + 1, k + 1], [0, 1, 0], color=INK, lw=2.2) for k in range(3)]
    a.plot([0, 2], [.4, .4], color=BLUE); a.plot([2, 2, 3], [.4, .7, .7], color=BLUE); on = (s < np.where(t < 2, .4, .7)); b.plot(t, on * 1., color=RED); shade(b, t, on * 1., color=RED)
    axis(a, '', '$t$', x=(0, 3), y=(0, 1)); axis(b, 'gate', '$t$', x=(0, 3), y=(0, 1), color=RED); ymark(a, 1, '$V_p$', x1=3); ymark(a, .4, '$v_c$', color=BLUE); xmarks(b, {.4: '$dT_s$', 1: '$T_s$', 2: '$2T_s$'})
    for q in (.4, 1.4, 2.7): a.plot([q, q], [0, q % 1], color=GREY, lw=1.1, ls=(0, (4, 4))); a.plot([q], [q % 1], 'o', color=BLUE, ms=8)
    return f

@fig('EE464/B14_digital_delay')
def digital_delay():
    f, (a, b) = plt.subplots(2, 1, figsize=(8.4, 7.8), gridspec_kw=dict(height_ratios=[1.15, 1], hspace=.42)); a.spines[:].set_visible(False); a.set_xticks([]); a.set_yticks([])
    for k in range(3): a.plot([k, k + 1, k + 1], [1.2, 2.2, 1.2], color=GREY, lw=1.8); a.plot([k], [2.62], 'v', color=BLUE, ms=11); a.plot([k, k], [0, 2.5], color=GREY, lw=1, ls=(0, (4, 4)), zorder=0)
    a.plot([3, 3], [0, 2.5], color=GREY, lw=1, ls=(0, (4, 4)), zorder=0); a.add_patch(Rectangle((0, .62), .2, .4, fc=BLUE, alpha=.45, lw=0)); a.add_patch(Rectangle((.2, .62), .5, .4, fc=ORANGE, alpha=.5, lw=0)); a.text(.1, .3, 'ADC', ha='center', va='center', color=BLUE, fontsize=15); a.text(.46, .3, 'calculate', ha='center', va='center', color=ORANGE, fontsize=15)
    a.add_patch(Rectangle((1, .62), 1, .4, fc=RED, alpha=.35, lw=0)); a.text(1.5, .82, 'new duty cycle acts', ha='center', va='center', color=RED, fontsize=16); a.text(.06, 2.68, 'sample', color=BLUE, va='center', fontsize=16)
    for x0, x1, y, s in ((0, 1, -.25, '$T_s$ : wait for the update'), (1, 1.5, -.25, '$T_s/2$')): a.annotate('', (x1, y), (x0, y), arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=1.3, shrinkA=0, shrinkB=0)); a.text((x0 + x1) / 2, y - .12, s, ha='center', va='top', fontsize=16)
    a.plot([1.5, 1.5], [-.35, .6], color=GREY, lw=1, ls=(0, (4, 4))); a.set_xlim(-.05, 3.05); a.set_ylim(-.8, 2.85)
    clean(b); q = np.linspace(0, .25, 200); b.plot(q, 540 * q, color=RED); b.plot(q, 180 * q, color=GREY, ls=(0, (5, 4))); b.set_xlim(0, .25); b.set_ylim(0, 135); b.set_yticks([0, 45, 90, 135]); b.set_xticks([0, .05, .1, .15, .2, .25], ['0', '1/20', '1/10', '', '1/5', '1/4']); b.set_xlabel('Crossover / switching frequency'); b.set_ylabel('Lost phase (deg)'); b.plot([.1], [54], 'o', color=RED, ms=10); b.text(.096, 62, '54°', color=RED, ha='right'); b.text(.19, 114, 'digital, $1.5\\,T_s$', color=RED, ha='right'); b.text(.2, 24, '$0.5\\,T_s$', color=GREY); return f

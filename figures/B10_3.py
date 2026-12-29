"""EE463/05 Three Phase Diode Rectifiers, second pass. 400 V, 50 Hz grid."""
from B10_lib import *
VL = 400 * 2 ** .5; VP = VL / 3 ** .5; wt = 100 * PI
def ph(k, t): return VP * np.cos(t - 2 * PI * k / 3)
def volt(a, x, y): bare(a); axis(a, '', x=x, y=y)
def lev(a, y, s, x=0, x1=None, c=INK): ymark(a, y, s, x0=x, x1=x1, color=c)

@fig('EE463/B10_half_wave_3ph')
def half_wave():
    """output of the three-phase half-wave rectifier, origin at the peak of phase a"""
    t = np.linspace(-.5 * PI, 2.2 * PI, 9001); f, a = plt.subplots(figsize=(8, 6)); v = [ph(k, t) for k in range(3)]; e = np.max(v, 0); [a.plot(t, v[k], color=PHASE[k], lw=1.7, ls=(0, (5, 3))) for k in range(3)]; a.plot(t, e, color=INK, lw=3.4); shade(a, t, np.where(np.abs(t) < PI / 3, e, 0), color=RED, alpha=.18); m = np.trapezoid(np.where(np.abs(t) < PI / 3, e, 0), t) / (2 * PI / 3); print('half wave avg', m, 'min', VP / 2, 'peak', VP)
    bare(a); axis(a, '$v_d$', x=(-.5 * PI, 2.2 * PI), y=(-VP, VP)); a.plot([-.5 * PI, 2.2 * PI], [m, m], color=BLUE, lw=2, ls=(0, (6, 4))); a.text(2.22 * PI, m, f'{m:.0f} V', color=BLUE, va='center'); a.text(.06, .4 * VP, '120°', ha='left', fontsize=19)
    [a.annotate(s, (x, 0), (0, -6), textcoords='offset points', ha='center', va='top') for x, s in ((-PI / 3, r'$-\dfrac{\pi}{3}$'), (PI / 3, r'$\dfrac{\pi}{3}$'))]; [a.text(2 * PI * k / 3, VP * 1.03, '$v_{%sn}$' % 'abc'[k], color=PHASE[k], ha='center' if k else 'left', va='bottom') for k in range(3)]; return f

@fig('EE463/B10_pulse_number')
def pulse_number():
    f, a = plot(8, 6.2, 'pulses per period, $m$', 'output / peak value'); ms = np.array([2, 3, 6, 12]); av, mn = ms / PI * np.sin(PI / ms), np.cos(PI / ms); print(dict(zip(ms.tolist(), zip(av.round(4), mn.round(4), ((1 - mn) / av).round(3)))))
    for k, (x, y) in enumerate(zip(av, mn)): a.add_patch(Rectangle((k - .25, y), .5, 1 - y, fc=BLUE, alpha=.18, lw=0)); a.plot([k - .25, k + .25], [x, x], color=RED, lw=4); a.text(k + .29, x, f'{x:.3f}', color=RED, va='center', ha='left')
    a.set_xticks(range(4), ['2', '3', '6', '12']); a.set_xlim(-.5, 3.85); a.set_ylim(0, 1.06); a.text(0, .3, 'ripple', color=BLUE, ha='center'); a.text(0, .67, 'average', color=RED, ha='center'); return f

@fig('EE463/B10_dc_in_transformer')
def dc_transformer():
    """phase current of the half-wave rectifier and what its DC part does to the core"""
    f, (a, b) = plt.subplots(2, 1, figsize=(8, 8), gridspec_kw=dict(hspace=.28, height_ratios=(1, 1.7))); t = np.linspace(0, 4 * PI, 8001); u = t % (2 * PI); i = np.where((u > PI / 6) & (u < 5 * PI / 6), 1., 0); a.plot(t, i, color=RED); bare(a); axis(a, '$i_a$', x=(0, 4 * PI), y=(0, 1.1)); a.plot([0, 4 * PI], [1 / 3] * 2, color=INK, lw=2, ls=(0, (6, 4))); a.text(1.42 * PI, .38, 'average $I_d/3$', ha='center', va='bottom'); ymark(a, 1, '$I_d$', x1=PI / 6, color=RED)
    B = np.linspace(-1.82, 1.82, 2001); H = lambda b: .12 * b + 1.1 * (np.abs(b) / 1.75) ** 14 * np.sign(b); bare(b); b.plot(H(B), B, color=GREY, lw=2); axis(b, '$B$', '$H$', x=(-1.6, 2.3), y=(-1.9, 1.9)); b1 = np.linspace(-1.2, 1.2, 400); b2 = b1 + .55; b.plot(H(b1), b1, color=BLUE, lw=7, alpha=.8); b.plot(H(b2) + .05, b2, color=RED, lw=7, alpha=.6)
    b.text(-.35, -.75, 'AC only', color=BLUE, ha='right', fontsize=19); b.text(1.0, 1.15, 'with DC: the core saturates,\nlarge magnetizing current', color=RED, ha='left', va='center', fontsize=18) if 0 else b.text(.5, .95, 'with DC: saturation,\nlarge magnetizing current', color=RED, ha='left', va='center', fontsize=18); return f

@fig('EE463/B10_two_groups')
def two_groups():
    t = np.linspace(0, 2 * PI, 9001); v = [ph(k, t) for k in range(3)]; P, N = np.max(v, 0), np.min(v, 0); f, a = plt.subplots(figsize=(8, 7.4)); [a.plot(t, v[k], color=PHASE[k], lw=1.4, ls=(0, (5, 3))) for k in range(3)]; a.plot(t, P, color=INK, lw=3); a.plot(t, N, color=INK, lw=3); a.plot(t, P - N, color=BLUE, lw=3); bare(a); axis(a, '', x=(0, 2 * PI), y=(-VP, VL)); m = P.mean(); print('groups', m, N.mean(), (P - N).mean())
    for y, s, c in ((m, '+270 V', INK), (-m, '−270 V', INK), (2 * m, '540 V', BLUE)): a.plot([0, 2 * PI], [y, y], color=c, lw=1.6, ls=(0, (6, 4))); a.text(2 * PI + .1, y, s, color=c, va='center')
    a.text(-.12, m, '$v_{Pn}$', ha='right', va='center', fontsize=20); a.text(-.12, -m, '$v_{Nn}$', ha='right', va='center', fontsize=20); a.text(-.12, 2 * m, '$v_d$', ha='right', va='center', fontsize=20, color=BLUE); a.set_xlim(-.1, 2 * PI * 1.07); return f

@fig('EE463/B10_one_pulse')
def one_pulse():
    """one 60 degree pulse of v_d; the voltage axis starts at zero"""
    t = np.linspace(-1.75, 1.75, 6001); q = np.abs(t) < PI / 6; f, a = plt.subplots(figsize=(8, 6.6)); s = VL * np.cos(t); a.plot(t, s, color=BLUE, lw=1.6, ls=(0, (5, 4))); a.plot(t[q], s[q], color=BLUE, lw=4); shade(a, t[q], s[q], color=BLUE, alpha=.2); bare(a); axis(a, '', x=(-1.75, 1.75), y=(-60, 600)); m = 3 / PI * VL
    a.plot([-PI / 6 - .1, 1.0], [m, m], color=RED, lw=2.4, ls=(0, (6, 4))); a.text(1.03, m, 'average 540 V', color=RED, va='center'); a.text(.06, VL + 14, 'peak $\\sqrt{2}\\,V_{l-l}$ = 566 V', color=BLUE, va='bottom'); a.plot([PI / 6, .85], [VL * np.cos(PI / 6)] * 2, color=GREY, lw=1.1, ls=(0, (4, 4))); a.text(.88, VL * np.cos(PI / 6) - 8, '490 V', color=BLUE, va='center'); a.text(-1.33, 230, '$v_{ab}$', color=BLUE, ha='right')
    for x, n in ((-PI / 6, r'$-\dfrac{\pi}{6}$'), (PI / 6, r'$\dfrac{\pi}{6}$')): a.plot([x, x], [0, VL * np.cos(x)], color=GREY, lw=1.3, ls=(0, (4, 4))); below(a, x, n)
    a.text(0.02, 240, 'width $\\pi/3$', ha='center', va='center', bbox=dict(fc='white', ec='none', alpha=.8, pad=2)); print('avg', m, np.trapezoid(s[q], t[q]) / (PI / 3)); return f

@fig('EE463/B10_line_current')
def line_current():
    t = np.linspace(0, 2 * PI, 9001); u = t; i = np.where((u > PI / 6) & (u < 5 * PI / 6), 1., 0) - np.where((u > 7 * PI / 6) & (u < 11 * PI / 6), 1., 0); i1 = 2 * 3 ** .5 / PI * np.sin(t); r2 = np.mean(i[:-1] ** 2); I1 = 6 ** .5 / PI; print('Irms^2', r2, 'I1', I1, 'DF', I1 / r2 ** .5, 'THD', (r2 / I1 ** 2 - 1) ** .5)
    f, (a, b) = plt.subplots(2, 1, figsize=(8, 7), sharex=True, gridspec_kw=dict(hspace=.2, height_ratios=(1.5, 1))); a.plot(t, i, color=RED); a.plot(t, i1, color=INK, lw=2, ls=(0, (5, 3))); bare(a); axis(a, '$i_a$', x=(0, 2 * PI), y=(-1.1, 1.1), color=RED); ymark(a, 1, '$I_d$', x1=PI / 6, color=RED); a.text(2.75, .72, '$i_{a1}$'); [a.annotate('', (x + 2 * PI / 3, y), (x, y), arrowprops=dict(arrowstyle='<|-|>', color=GREY, lw=1.2, mutation_scale=12, shrinkA=0, shrinkB=0)) for x, y in ((PI / 6, .18),)]; a.text(PI / 2, .24, '120°', ha='center', va='bottom', color=GREY)
    b.plot(t, i ** 2, color=ORANGE); shade(b, t, i ** 2, color=ORANGE, alpha=.22); bare(b); axis(b, '$i_a^2$', x=(0, 2 * PI), y=(0, 1.1), color=ORANGE); b.plot([0, 2 * PI], [r2, r2], color=INK, lw=2, ls=(0, (6, 4)), zorder=5); b.text(PI / 2, r2 - .06, r'average $\frac{2}{3}I_d^2$', ha='center', va='top', fontsize=20); return f

@fig('EE463/B10_compare_outputs')
def compare_outputs():
    f, ax = plt.subplots(1, 3, figsize=(14.6, 4.3), sharey=True, gridspec_kw=dict(wspace=.1)); t = np.linspace(0, 2 * PI, 6001); v = [ph(k, t) for k in range(3)]; g = t * 1e3 / wt
    for a, y, n, c in zip(ax, (230 * 2 ** .5 * np.abs(np.cos(t)), np.max(v, 0), np.max(v, 0) - np.min(v, 0)), ('Single phase', 'Three-phase half-wave', 'Three-phase bridge'), (GREEN, ORANGE, BLUE)): open_axes(a); a.plot(g, y, color=c, lw=3); m = y[:-1].mean(); shade(a, g, y, y.min(), color=c, alpha=.15); a.plot([0, 20], [m, m], color=INK, lw=1.8, ls=(0, (6, 4))); a.text(10, 40 if y.min() > 100 else 385, f'{m:.0f} V, ripple {np.ptp(y):.0f} V', ha='center', va='center', fontsize=19, color=c); a.set_title(n, fontsize=19, fontweight='bold'); a.set_xlim(0, 20); a.set_ylim(0, 620); a.set_xticks([0, 5, 10, 15, 20]); a.set_xlabel('Time (ms)')
    ax[0].set_ylabel('$v_d$ (V)'); return f

LS, ID = 2e-3, 40; XX = wt * LS; U = np.arccos(1 - 2 * XX * ID / VL)
@fig('EE463/B10_comm_angle')
def comm_angle():
    print('u', np.degrees(U), 'ms', U / wt * 1e3, 'dV', 3 / PI * XX * ID); t = np.linspace(-.25, 1.0, 4001); on = (t >= 0) & (t < U); s = np.sin(t); iu = np.where(t < 0, 0, np.where(on, (1 - np.cos(t)) / (1 - np.cos(U)), 1)); f, (a, b) = plt.subplots(2, 1, figsize=(8, 7), sharex=True, gridspec_kw=dict(hspace=.16)); X = (-.25, 1.0)
    a.plot(t, s, color=BLUE); shade(a, t, np.where(on, s, 0), color=GREEN, alpha=.35); bare(a); axis(a, '$v_{comm}$', x=X, y=(-.25, .85), color=BLUE); a.text(.66, .48, '$v_{an} - v_{cn}$', color=BLUE); a.annotate('$2\\,\\omega L_s I_d$', (.72 * U, .12), (.12, .55), color=GREEN, ha='center', fontsize=20, arrowprops=dict(arrowstyle='-', color=GREEN, lw=1.3)); below(a, U, '$u$')
    b.plot(t, iu, color=RED, lw=3); b.plot(t, 1 - iu, color=BLUE, lw=3); bare(b); axis(b, '', x=X, y=(0, 1.1)); ymark(b, 1, '$I_d$', x0=-.25); below(b, U, '$u$'); b.text(.7, .9, '$i_a = i_u$', color=RED, va='top', ha='center'); b.text(-.13, .9, '$i_c$', color=BLUE, va='top', ha='center'); b.text(.7, .1, '$i_c = I_d - i_u$', color=BLUE, ha='center', va='bottom'); [x.plot([U, U], [0, y], color=GREY, lw=1.1, ls=(0, (4, 4)), zorder=0) for x, y in ((a, np.sin(U)), (b, 1))]; return f

@fig('EE463/B10_vd_notches')
def vd_notches():
    t = np.linspace(-PI / 6, 2 * PI - PI / 6, 12001); w = (t + PI / 6) % (PI / 3); id_ = VL * np.cos(w - PI / 6); v = np.where(w < U, id_ - VL * np.sin(w) / 2, id_); m = v[:-1].mean(); print('mean', m, id_[:-1].mean(), 540.19 - 3 / PI * XX * ID, 'min', v.min())
    f, a = plot(8, 6.4, '$\\omega t$ (degrees)', '$v_d$ (V)'); g = np.degrees(t + PI / 6); q = g <= 240; a.plot(g[q], id_[q], color=GREY, lw=1.8, ls=(0, (5, 4))); a.plot(g[q], v[q], color=BLUE); a.fill_between(g[q], v[q], id_[q], color=GREEN, alpha=.4, lw=0); a.axhline(540.2, color=GREY, lw=1.4, ls=(0, (2, 3))); a.axhline(m, color=RED, lw=2, ls=(0, (6, 4))); a.set_xticks(range(0, 241, 60)); a.set_xlim(0, 240); a.set_ylim(360, 585); a.text(243, 541, '540 V', color=GREY, va='center'); a.text(243, m - 2, f'{m:.0f} V', color=RED, va='center'); a.annotate('$A_u = \\omega L_sI_d$', (66, 465), (100, 395), color=GREEN, fontsize=20, ha='left', arrowprops=dict(arrowstyle='-', color=GREEN, lw=1.3)); return f

def bridge3(Ls, C=1e-3, R=29.2, cyc=8, dmp=.02):
    """three-phase bridge with line inductors, capacitor and resistor, solved as an ODE; a diode leg is a steep limiter around zero current"""
    from scipy.integrate import solve_ivp
    e = .03; sat = lambda i: np.tanh(i / e)
    def rhs(x, y):
        i = np.array([y[0], y[1], -y[0] - y[1]]); s = sat(i); v = VP * np.cos(wt * x - 2 * PI * np.arange(3) / 3) - dmp * i - s * y[2] / 2; v = v - v.mean(); return [v[0] / Ls, v[1] / Ls, (np.sum(i * s) / 2 - y[2] / R) / C]
    T = .02; n = 4000; z = solve_ivp(rhs, (0, cyc * T), [0, 0, 545], method='LSODA', max_step=1e-5, rtol=1e-6, atol=1e-5, t_eval=(cyc - 1) * T + np.arange(n) * T / n); return z.y
@fig('EE463/B10_cap_3ph')
def cap_3ph():
    f, ax = plt.subplots(2, 1, figsize=(8.2, 7.2), sharex=True, sharey=True, gridspec_kw=dict(hspace=.3)); open_axes(*ax)
    for a, L_, c in zip(ax, (.2e-3, 1.5e-3), (RED, GREEN)):
        y = bridge3(L_); i = y[0]; n = len(i); r = np.mean(i ** 2) ** .5; hs = {h: abs(2 * np.mean(i * np.exp(-2j * PI * h * np.arange(n) / n))) / 2 ** .5 for h in (1, 5, 7, 11, 13)}; thd = (r * r - hs[1] ** 2) ** .5 / hs[1]; v = y[2]; P = np.mean(v ** 2) / 29.2; print(L_, 'THD', thd, 'peak', i.max(), 'rms', r, 'I1', hs[1], {h: round(hs[h] / hs[1], 3) for h in hs}, 'Vd', v.mean(), v.min(), v.max(), 'P', P, 'PF', P / (3 ** .5 * 400 * r), 'Idc', v.mean() / 29.2)
        g = np.arange(n) / n * 20; k = np.r_[i, i]; k = np.roll(i, n // 4); a.plot(g, 60 * np.sin(2 * PI * g / 20), color=BLUE, lw=1.4, ls=(0, (5, 4))); a.plot(g, k, color=c, lw=3); a.axhline(0, color=INK, lw=1.2); a.set_ylabel('$i_a$ (A)', color=RED); a.set_title(f'$L_s$ = {L_ * 1e3:g} mH:  THD {100 * thd:.0f} %', fontsize=20, color=c, fontweight='bold'); a.set_xlim(0, 20)
    ax[1].set_xlabel('Time (ms)'); ax[1].set_xticks(range(0, 21, 5)); ax[0].text(7.6, 52, '$v_{an}$', color=BLUE); return f

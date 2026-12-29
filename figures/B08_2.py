"""EE362/16: control of induction motors, models and limits"""
from B08_h import *
from scipy.optimize import brentq

@fig('EE362/B08_speed_problems')
def speed_problems():
    n = np.linspace(0, 1.06, 600); f, axs = plt.subplots(1, 3, figsize=(12.6, 4.6), gridspec_kw=dict(wspace=.18)); T = lambda n, fr, k=1: np.clip(ss(n, V1 * fr * k, fr)[0] / TN, -1, 9)
    def cr(fr, L): return brentq(lambda q: float(ss(q, V1 * fr, fr)[0]) / TN - L, .85 * fr, fr * .9999)
    for a, t in zip(axs, ('1. New speed, same load', '2. Same speed, new load', '3. Both change')):
        a.spines[:].set_visible(False); a.set_xticks([]); a.set_yticks([]); a.plot(n[n <= 1], T(n[n <= 1], 1), color=LIGHT if False else GREY, lw=2); axis(a, '$T$', '$\\omega$', x=(0, 1.06), y=(0, 2.8)); a.set_title(t, fontsize=FS, pad=10, fontweight='bold')
    A = (cr(1, 1), 1.); B = [(.6, 1.), (A[0], 1.9), (.6, 1.9)]
    for a, b in zip(axs, B):
        a.plot(*A, 'o', color=BLUE, ms=11, zorder=6); a.plot(*b, 'o', color=RED, ms=11, zorder=6); a.annotate('', b, A, arrowprops=dict(arrowstyle='-|>', color=RED, lw=2.4, mutation_scale=20, shrinkA=8, shrinkB=8), zorder=5); a.plot([b[0]] * 2, [0, b[1]], color=GREY, lw=1.1, ls=DASH); a.plot([0, b[0]], [b[1]] * 2, color=GREY, lw=1.1, ls=DASH)
        fr = brentq(lambda q: float(ss(b[0], V1 * q, q)[0]) / TN - b[1], b[0] * 1.001, b[0] * 1.15); m = n[n <= fr]; a.plot(m, T(m, fr), color=RED, lw=1.6, ls=DASH)
    tx(axs[0], .12, .42, 'grid curve', GREY, ha='left', fontsize=15); tx(axs[0], .06, 2.5, 'curve we need', RED, ha='left', fontsize=15); return f

@fig('EE362/B08_thevenin')
def thevenin(): return thev(False)
@fig('EE362/B08_thevenin_small_slip')
def thevenin2(): return thev(True)
def thev(small):
    f, ax = canvas(7.8, 4.6, (-1.3, 9.6), (-.8, 5.6)); G = LIGHT if small else INK; T, B = 4, .4
    src(ax, 0, 2.2, .55); wire(ax, (0, 2.75), (0, T), (.6, T)); wire(ax, (0, 1.65), (0, B), (8, B), (8, .9)); tx(ax, -.85, 2.2, '$V_{th}$', BLUE)
    if small: wire(ax, (.6, T), (7, T), (8, T), (8, 3.6)); tx(ax, 3.8, 4.55, '$R_{th},\\;X_{th},\\;X_2^{\\prime}$: negligible', GREY)
    else:
        res(ax, (.6, T), (2.6, T)); lc(ax, (2.6, T), (4.8, T)); lc(ax, (4.8, T), (7, T)); wire(ax, (7, T), (8, T), (8, 3.6))
        for x, s in ((1.6, '$R_{th}$'), (3.7, '$X_{th}$'), (5.9, '$X_2^{\\prime}$')): tx(ax, x, 4.75, s)
    res(ax, (8, .9), (8, 3.6), ORANGE); tx(ax, 8.95, 2.25, '$\\frac{r_2^{\\prime}}{s}$', '#a85a00', fontsize=26); vec(ax, (6.2, 3.3), (7.5, 3.3), '$I_2^{\\prime}$', RED, at=.5, off=(0, -17), lw=2)
    if small: tx(ax, 4, 1.6, '$I_2^{\\prime}\\approx\\dfrac{V_{th}}{r_2^{\\prime}/s}$', RED, fontsize=21)
    else: tx(ax, 4, 1.6, 'power in $\\frac{r_2^{\\prime}}{s}$  =  air-gap power', '#a85a00', fontsize=18)
    return f

@fig('EE362/B08_linear')
def linear():
    s = np.linspace(1e-5, .3, 600); T = ss(1 - s)[0] / TN; zt = 1j * XM / (R1 + 1j * (XM + X / 2)); Vt = V1 * abs(zt); L_ = 3 * Vt ** 2 * s / (R2 * WS) / TN; f, ax = plot(7.4, 6, 'Slip $s$', 'Torque / rated'); ax.plot(s, T, color=BLUE); ax.plot(s, L_, color=RED, ls=DASH); ax.set_xlim(0, .3); ax.set_ylim(0, 3.2); ax.axvspan(0, .05, color=GREEN, alpha=.13, lw=0); tx(ax, .062, .3, 'normal operation', GREEN, ha='left')
    tx(ax, .092, 2.95, '$ks$', RED, ha='left', fontsize=20); tx(ax, .2, 2.62, 'exact', BLUE); print('lin', [(q, float(np.interp(q, s, L_) / np.interp(q, s, T))) for q in (.01, .03, .05, .15)]); return f

@fig('EE362/B08_saturation')
def saturation():
    im = lambda p: .65 * p + .35 * np.sign(p) * np.abs(p) ** 9; p = np.linspace(0, 1.3, 300); f, (a, b) = plt.subplots(2, 1, figsize=(7.4, 7.4), gridspec_kw=dict(hspace=.38)); a.plot(im(p), p, color=INK); style(a, 'Magnetizing current (peak, pu)', 'Flux $\\Phi$ (pu)'); a.set_xlim(0, 4.2); a.set_ylim(0, 1.45)
    for q, c, s, d in ((1, BLUE, '50 Hz', (.28, -.14)), (1.25, RED, '40 Hz, same $V$', (-1.95, .06))): a.plot(im(q), q, 'o', color=c, ms=10, zorder=5); a.text(im(q) + d[0], q + d[1], s, color=c); a.plot([0, im(q), im(q)], [q, q, 0], color=c, lw=1.1, ls=DASH)
    t = np.linspace(0, 50, 1500)
    for q, fr, c in ((1, 50, BLUE), (1.25, 40, RED)): i = im(q * np.sin(2 * np.pi * fr * t * 1e-3)); b.plot(t, i, color=c); print(fr, i.max(), np.sqrt(np.mean(i[t <= 1e3 / fr] ** 2)))
    style(b, 'Time (ms)', '$i_m$ (pu)'); b.set_xlim(0, 50); return f

@fig('EE362/B08_slip_loss')
def slip_loss():
    n = np.linspace(0, .972, 400); f, ax = plot(7.4, 6, 'Speed $\\omega/\\omega_s$', 'Rotor loss (% of rated power)'); y = 100 * (n ** 2 - n ** 3) / .972 ** 3; z = 100 * .028 * (n / .972) ** 4 / .972; ax.plot(n, y, color=RED); ax.plot(n, z, color=GREEN); ax.fill_between(n, 0, y, color=RED, alpha=.1, lw=0); ax.set_xlim(0, 1); ax.set_ylim(0, 19); k = np.argmax(y); print('max', n[k], y[k]); ax.plot(n[k], y[k], 'o', color=INK, ms=9); tx(ax, .5, 17.6, 'fixed $\\omega_s$, large slip', RED); tx(ax, .42, 2.0, 'variable frequency, small slip', GREEN); return f

@fig('EE362/B08_slip_speed')
def slip_speed():
    f, ax = plot(7.4, 6, 'Slip speed $n_s-n$ (rpm)', 'Torque (N·m)'); d = np.linspace(.01, 140, 400)
    for fr, c, ls in ((50, BLUE, '-'), (30, ORANGE, '--'), (15, RED, ':')): q = fr / 50; ax.plot(d, ss(q - d / 1500, V1 * q, q, r1=0)[0], color=c, ls=ls, lw=3.2, label=f'{fr} Hz')
    k = 3 * (V1 / WS) ** 2 / R2; ax.plot(d, k * d * np.pi / 30, color=GREY, lw=1.6, ls=DASH); print('k', k, 'rpm for 98 Nm', TN / k * 30 / np.pi); ax.set_xlim(0, 140); ax.set_ylim(0, 300); ax.legend(frameon=False, loc='lower right'); ax.plot([0, 42, 42], [98, 98, 0], color=INK, lw=1.2, ls=DASH); tx(ax, 58, 285, '$\\propto\\omega_{sl}$', GREY, ha='right'); return f

@fig('EE362/B08_boost')
def boost():
    f, axs = plt.subplots(2, 1, figsize=(7.6, 7.4), sharex=True, gridspec_kw=dict(hspace=.2)); n = np.linspace(0, 1, 3000); vb = lambda q: V1 * q + 8 * (1 - q)
    for a, v, s in ((axs[0], lambda q: V1 * q, 'V/f = constant'), (axs[1], vb, 'V/f with 8 V boost')):
        for fr in (3, 5, 10, 25, 50): q = fr / 50; m = n[n < q * .9999]; T = ss(m, v(q), q)[0]; a.plot(np.r_[m, q] * 1500, np.r_[T, 0], color=RED if fr == 5 else BLUE); print(s, fr, v(q), T.max()); tx(a, 1500 * q - (25 if fr > 10 else 0), -28, f'{fr}', RED if fr == 5 else BLUE, fontsize=14)
        a.axhline(TN, color=INK, lw=1.4, ls=DASH); style(a, '', 'Torque (N·m)'); a.set_ylim(-45, 300); a.set_xlim(0, 1550); a.set_yticks([0, 100, 200, 300]); tx(a, 1540, 285, s, ha='right', fontweight='bold'); tx(a, 900, TN - 17, 'rated torque', ha='left', fontsize=15)
    axs[1].set_xlabel('Speed (rpm)'); return f

@fig('EE362/B08_fw_limit')
def fw_limit():
    w = np.linspace(.35, 4, 300); n = np.linspace(.0, .99999, 1500); tm = np.array([ss(q * n, V1 * min(1, q), q)[0].max() for q in w]) / TN; tm0 = tm[np.argmin(abs(w - 1))]; f, ax = plot(7.6, 6.2, 'Speed $\\omega/\\omega_{base}$', 'Torque / rated'); tn = np.where(w < 1, 1, 1 / w); i = np.argmax((w > 1) & (tm < tn)); print('Tmax', tm0, 'crossing', w[i], 1 / w[i]); ax.plot(w, np.where(w < 1, tm0, tm), color=BLUE); ax.plot(w, tn, color=GREY, lw=1.6, ls=DASH); u = np.minimum(tn, tm); ax.plot(w, u, color=RED, lw=3.4); ax.fill_between(w, 0, u, color=RED, alpha=.1, lw=0)
    ax.plot(w[i], 1 / w[i], 'o', color=INK, ms=10, zorder=5); [ax.plot([q, q], [0, y], color=GREY, lw=1.2, ls=DASH) for q, y in ((1, tm0), (w[i], 1 / w[i]))]; ax.set_xlim(0.35, 4); ax.set_ylim(0, 3); ax.set_xticks([1, 2, 3, 4]); tx(ax, 1.75, 2.0, '$T_{max}\\propto 1/\\omega^2$', BLUE, ha='left'); tx(ax, 1.12, .25, 'constant power, $T\\propto 1/\\omega$', RED, ha='left'); note(ax, '$\\omega_{BT}$', (w[i], 1 / w[i]), (3.1, 1.12)); return f

@fig('EE362/B08_dfig')
def dfig():
    n = np.linspace(.7, 1.3, 200); P = 2 * (n / 1.3) ** 3; Ps = P / n; Pr = P - Ps; print('Ps, Pr at 1.3, .7', Ps[-1], Pr[-1], Ps[0], Pr[0]); f, ax = plot(7.6, 6.2, 'Speed $n/n_s$', 'Power to the grid (MW)'); ax.plot(n, P, color=INK); ax.plot(n, Ps, color=BLUE); ax.plot(n, Pr, color=RED); ax.fill_between(n, 0, Pr, color=RED, alpha=.18, lw=0); ax.axhline(0, color=INK, lw=1.2); ax.axvline(1, color=GREY, lw=1.2, ls=DASH); ax.set_xlim(.7, 1.3); ax.set_ylim(-.4, 2.1)
    tx(ax, 1.15, 1.68, 'total', ha='right'); tx(ax, 1.23, 1.18, 'stator', BLUE, ha='left'); tx(ax, 1.2, .47, 'rotor', RED); tx(ax, .85, -.27, 'below $n_s$: into the rotor', RED); return f

@fig('EE362/B08_crane_step')
def crane_step():
    Vf = 400 / np.sqrt(3); xl, r2, J = 2., .5, 2.; T = lambda n, fr: 3 * (Vf * fr / 50) ** 2 * (r2 / (1 - n / (20 * fr))) / ((r2 / (1 - n / (20 * fr))) ** 2 + (xl * fr / 50) ** 2) / (fr * 20 * np.pi / 30); nA = brentq(lambda n: T(n, 50) - 91, 900, 999.9); nB = brentq(lambda n: T(n, 60) - 91, 1100, 1199.9); print('A', nA, 'B', nB)
    h = 1e-4; t = np.arange(-.1, .5, h); n = np.empty_like(t); te = np.empty_like(t); q = nA
    for k, x in enumerate(t): fr = 50 if x < 0 else 60; te[k] = T(q, fr); n[k] = q; q += h * (te[k] - 91) / J * 30 / np.pi
    f = plt.figure(figsize=(12.4, 5.9)); G = f.add_gridspec(3, 2, width_ratios=[1.15, 1], wspace=.25, hspace=.3); a = f.add_subplot(G[:, 0]); m = np.linspace(600, 1199.99, 900)
    for fr, c in ((50, BLUE), (60, RED)): x = m[m < 20 * fr]; a.plot(x, T(x, fr), color=c); tx(a, 20 * fr - (92 if fr == 50 else 170), 395, f'{fr} Hz', c)
    a.axhline(91, color=INK, lw=1.8); tx(a, 620, 104, '$T_{load}$ = 91 N·m', ha='left'); p = np.linspace(nA, nB, 200); a.plot([nA, nA], [91, T(nA, 60)], color=GREEN, lw=5, alpha=.6); a.plot(p, T(p, 60), color=GREEN, lw=7, alpha=.5); a.plot([nA, nB], [91, 91], 'o', color=INK, ms=10, zorder=5); tx(a, nA - 22, 115, 'A', fontweight='bold', fontsize=20); tx(a, nB - 26, 115, 'B', fontweight='bold', fontsize=20); style(a, 'Speed (rpm)', 'Torque (N·m)'); a.set_xlim(600, 1210); a.set_ylim(0, 420)
    for k, (y, c, s) in enumerate(((n, GREEN, '$n$ (rpm)'), (te, BLUE, '$T_{elec}$ (N·m)'), (te * n * np.pi / 30e3, ORANGE, '$P_{mech}$ (kW)'))): b = f.add_subplot(G[k, 1]); b.plot(t, y, color=c); style(b, 'Time (s)' if k == 2 else '', s, c); b.set_xlim(-.1, .5); b.set_xticklabels([]) if k < 2 else None; b.yaxis.label.set_fontsize(15); print(s, y[0], y.max(), y[-1])
    return f

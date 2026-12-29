"""EE463/10 Harmonics and filters: spectra, LC filter, damping, real parts, traps, EMI filter."""
from kit import *
from scipy.integrate import solve_ivp
from scipy.optimize import minimize_scalar
import A12_lib as A
two, poly, dot, T = A.two, A.poly, A.dot, A.T
def clean(*axs):
    for q in axs: q.spines[['top', 'right']].set_visible(False); q.grid(color=SOFT); q.set_axisbelow(True)
def over(w, h, r, x, y, hs=.12):
    """circuit on top (range x, y), chart below"""
    f, (a, b) = plt.subplots(2, 1, figsize=(w, h), gridspec_kw=dict(height_ratios=r, hspace=hs)); clean(b); d = circuit(); return f, a, b, d, lambda: A.panel(a, d, x, y)
dB = lambda h: 20 * np.log10(np.abs(h))

def cap_rectifier(C=470e-6, R=100., L=1.2e-3, Rs=.4, Vm=325., f=50.):
    """bridge with capacitor behind a small grid inductance, steady state of the source current"""
    h = 2e-6; n = int(.02 / h); w = 2 * np.pi * f; v, i = 300., 0.; out = np.zeros(n)
    for k in range(12 * n):
        s = abs(Vm * np.sin(w * k * h)); i = max(0., i + h * (s - v - Rs * i) / L); v += h * (i - v / R) / C
        if k >= 11 * n: out[k - 11 * n] = i * np.sign(np.sin(w * k * h))
    return out
@fig('EE463/B12_three_currents')
def three_currents():
    n = 10000; w = np.linspace(0, 2 * np.pi, n, endpoint=False); sq = np.where(w < np.pi, 1., -1.); b = np.where((w > np.pi / 6) & (w < 5 * np.pi / 6), 1., np.where((w > 7 * np.pi / 6) & (w < 11 * np.pi / 6), -1., 0.)); c = cap_rectifier()
    f, axs = plt.subplots(3, 2, figsize=(7.6, 7.0), gridspec_kw=dict(hspace=.5, wspace=.16, width_ratios=[1, 1.15]))
    for (a, s), y, col, nm in zip(axs, (sq, b, c), (BLUE, GREEN, RED), ('1-phase, large L', '3-phase, large L', '1-phase, C filter')):
        F = np.abs(np.fft.rfft(y))[1:26]; F = F / F[0] * 100; thd = np.sqrt(np.sum((np.abs(np.fft.rfft(y))[2:2000] / np.abs(np.fft.rfft(y))[1]) ** 2)); print(nm, 'THD', thd, F[[2, 4, 6]], 'peak', np.max(y))
        a.spines[:].set_visible(False); a.set_xticks([]); a.set_yticks([]); a.plot(np.linspace(0, 1, n), y / np.max(y), color=col, lw=2.4); a.plot([0, 1.04], [0, 0], color=INK, lw=1.2); a.set_ylim(-1.15, 1.2); a.set_title(nm, fontsize=16, fontweight='bold', pad=6)
        k = np.arange(1, 26); s.bar(k, F, .75, color=[GREY] + [col] * 24); s.set_ylim(0, 108); s.set_xticks([1, 5, 7, 11, 13, 17, 19, 23, 25] if nm[0] == '3' else [1, 3, 5, 7, 9, 11, 13, 17, 21, 25]); s.tick_params(labelsize=12); s.set_yticks([0, 50, 100]); clean(s); s.text(25.4, 78, f'THD {100 * thd:.0f} %', ha='right', color=col, fontweight='bold')
    axs[2, 1].set_xlabel('harmonic order', fontsize=15); axs[1, 1].set_ylabel('% of the fundamental', fontsize=15); axs[1, 1].yaxis.set_label_position('right'); return f

# ---------- the LC filter ----------
def lc(d, R=False):
    dot(d, (0, 3), (0, 0), open=True); two(d, 'L', (0.1, 3), (4.6, 3), '$j\\omega L$', (0, .75)); poly(d, (4.6, 3), (8.0 if R else 7.4, 3)); two(d, 'C', (5.2, 3), (5.2, 0), '$\\dfrac{1}{j\\omega C}$', (.55, 0)); poly(d, (.1, 0), (8.0 if R else 7.4, 0)); dot(d, (5.2, 3), (5.2, 0))
    if R: two(d, 'R', (8.0, 3), (8.0, 0), '$R$', (.45, 0)); T(d, 9.7, 1.5, '$V_o$', color=BLUE)
    else: dot(d, (7.5, 3), (7.5, 0), open=True); T(d, 7.8, 1.5, '$V_o$', color=BLUE)
    T(d, -.2, 1.5, '$V_i$', color=BLUE)
@fig('EE463/B12_lc_divider')
def lc_divider():
    f, a, b, d, show = over(7.2, 7, (1, 1.55), (-1, 9), (-.4, 4.4)); lc(d); show(); u = np.logspace(-1, 2, 4000); b.semilogx(u, dB(1 / (1 - u ** 2)), color=BLUE); b.plot([.1, 1, 100], [0, 0, -80], color=GREY, lw=1.6, ls=(0, (5, 4)))
    b.set_xlim(.1, 100); b.set_ylim(-85, 32); b.set_xticks([.1, 1, 10, 100], ['0.1 $f_o$', '$f_o$', '10 $f_o$', '100 $f_o$']); b.set_yticks([-80, -40, 0]); b.set_ylabel('$|H|$ (dB)'); b.text(1.25, 20, 'without damping: $\\infty$', color=BLUE); b.text(11.5, -33, '\u221240 dB per decade'); b.plot(10, -40, 'o', color=INK, ms=8); b.text(.115, 7, 'DC passes', color=INK); return f
@fig('EE463/B12_lc_step')
def lc_step():
    f, a, b, d, show = over(7.2, 7, (1, 1.55), (-1, 10.4), (-.4, 4.4)); lc(d, True); show(); t = np.linspace(0, 3.2, 1200); w = 2 * np.pi
    for z, c in ((.1, RED), (.3, ORANGE), (.707, BLUE)): wd = w * np.sqrt(1 - z * z); y = 1 - np.exp(-z * w * t) * (np.cos(wd * t) + z * w / wd * np.sin(wd * t)); b.plot(t, y, color=c); print('zeta', z, 'overshoot', y.max(), np.exp(-np.pi * z / np.sqrt(1 - z * z)))
    b.set_xlim(0, 3.2); b.set_ylim(0, 1.95); b.axhline(1, color=GREY, lw=1.2, ls=(0, (4, 4))); b.set_xlabel('$t \\cdot f_o$'); b.set_ylabel('$v_o\\,/\\,V_i$ after a step'); b.text(.62, 1.72, '$\\zeta$ = 0.1: +73 %', color=RED); note(b, '$\\zeta$ = 0.3', (.63, 1.33), (1.0, 1.42), ORANGE, ha='left'); note(b, '$\\zeta$ = 0.707: +4 %', (.42, .87), (.9, .28), BLUE, ha='left'); return f

@fig('EE463/B12_cable_resonance')
def cable_resonance():
    f, ax = plot(7.6, 6.2, 'Real ceramic capacitance (µF)', 'Ripple in the cable (A peak)'); C = np.logspace(0, 2, 6000); L, R = 1e-6, .02; w = 2e5 * np.pi; I1 = 10 / np.pi; H = lambda C: I1 / np.abs(1 - w * w * L * C * 1e-6 + 1j * w * R * C * 1e-6); ax.semilogx(C, H(C), color=RED); print('resonant C', 1 / (w * w * L) * 1e6, [(c, float(H(np.array(c)))) for c in (47., 22., 10., 4.7, 2.2)])
    for c in (47, 22, 10, 4.7): ax.plot(c, H(np.array(c * 1.)), 'o', color=INK, ms=9, zorder=5); ax.annotate(f'{c:g} µF', (c, H(np.array(c * 1.))), (6, 9), textcoords='offset points')
    ax.axvline(1 / (w * w * L) * 1e6, color=GREY, lw=1.2, ls=(0, (4, 4))); ax.text(3.9, 13.4, 'resonance with $f_{sw}$\nat 2.5 µF', color=RED, va='center'); ax.annotate('', (4.9, 7), (9.6, 7), arrowprops=dict(arrowstyle='-|>', color=PURPLE, lw=2.4, mutation_scale=18)); ax.text(8.6, 7.5, '10 µF X7R at 48 V', color=PURPLE, ha='center', va='bottom'); ax.set_ylim(0, 15); ax.set_xlim(1, 100); ax.set_xticks([1, 2, 5, 10, 20, 50, 100], ['1', '2', '5', '10', '20', '50', '100']); ax.minorticks_off(); return f

@fig('EE463/B12_negative_resistance')
def negative_resistance():
    """20 V supply, input filter 10 uH and 22 uF, converter with constant power 60 W after a step from 30 W"""
    Vs, L, C, R, P = 20., 10e-6, 22e-6, .02, 60.; Ce, Re = 100e-6, .3; g = lambda t: P if t > .1e-3 else P / 2
    def run(el):
        def fn(t, y): i, v, e = y; p = g(t) / max(v, 6.); q = (v - e) / Re if el else 0; return [(Vs - R * i - v) / L, (i - p - q) / C, q / Ce if el else 0]
        v0 = Vs - R * P / 2 / Vs; return solve_ivp(fn, (0, 1.2e-3), [P / 2 / Vs, v0, v0], max_step=5e-7, rtol=1e-7, dense_output=True)
    t = np.linspace(0, 1.2e-3, 4000); f, (a, b) = plt.subplots(2, 1, figsize=(7.2, 6.8), sharex=True, gridspec_kw=dict(hspace=.3)); clean(a, b); r = Vs ** 2 / P; print('r', r, 'needed R', L / (C * r), 'fo', 1 / 2 / np.pi / np.sqrt(L * C))
    for q, el, c, n in ((a, 0, RED, 'filter alone: oscillation grows'), (b, 1, BLUE, 'with 100 µF electrolytic, 0.3 Ω')): v = run(el).sol(t)[1]; q.plot(t * 1e3, v, color=c); q.set_ylim(4, 36); q.set_yticks([10, 20, 30]); q.set_title(n, color=c, fontsize=17, fontweight='bold'); q.set_ylabel('$v_{in}$ (V)'); q.axvline(.1, color=GREY, lw=1.2, ls=(0, (4, 4)))
    a.text(.115, 32.5, '30 W → 60 W', color=GREY, va='center'); b.set_xlabel('Time (ms)'); b.set_xlim(0, 1.2); return f

def Hdamp(u, n, r):
    """parallel damped filter: u = f/fo, n = Cd/C, r = Rd/Z0"""
    s = 1j * u; Y = s + 1 / (r + 1 / (n * s)); return 1 / (1 + s * Y)
@fig('EE463/B12_damping_choice')
def damping_choice():
    r = np.logspace(-1.2, 1.2, 400); u = np.logspace(-1, .7, 3000); f, ax = plot(7.2, 6.5, '$R_d\\,/\\,\\sqrt{L/C}$', 'Highest gain of the filter'); ax.set_xscale('log')
    for n, c in ((1, GREY), (2, ORANGE), (4, BLUE), (10, GREEN)):
        p = np.array([np.abs(Hdamp(u, n, x)).max() for x in r]); k = np.argmin(p); print('n', n, 'best r', r[k], 'gain', p[k], 'at 1', np.interp(1, r, p)); ax.plot(r, p, color=c); ax.plot(r[k], p[k], 'o', color=c, ms=8); ax.text(7.2, {1: 3, 2: 2.45, 4: 1.9, 10: 1.35}[n], f'$C_d$ = {n} $C$', color=c, va='center')
    x, n = .3 / np.sqrt(1 / 22), 100 / 22; y = np.abs(Hdamp(u, n, x)).max(); print('project', x, n, y); ax.axvline(1, color=INK, lw=1.2, ls=(0, (4, 4)), zorder=1); ax.set_ylim(.8, 5); ax.set_xlim(.063, 42); ax.set_xticks([.1, .3, 1, 3, 10], ['0.1', '0.3', '1', '3', '10']); ax.minorticks_off(); return f

@fig('EE463/B12_hot_plug')
def hot_plug():
    V, L, C, R, Ce, Re = 48., 1e-6, 10e-6, .03, 100e-6, .3; t = np.linspace(0, 100e-6, 3000); f, ax = plot(7.4, 6.2, 'Time after plugging in (µs)', 'Voltage on the board (V)')
    for el, c in ((0, RED), (1, BLUE)):
        fn = lambda t, y: [(V - R * y[0] - y[1]) / L, (y[0] - (y[1] - y[2]) / Re * el) / C, (y[1] - y[2]) / Re / Ce * el]; v = solve_ivp(fn, (0, 1e-4), [0, 0, 0], max_step=1e-7, dense_output=True).sol(t)[1]; ax.plot(t * 1e6, v, color=c); print('hot plug', el, v.max()); k = np.argmax(v)
        if el: note(ax, f'with electrolytic: {v[k]:.0f} V', (t[k] * 1e6, v[k]), (58, 12), c)
        else: ax.annotate(f'10 µF ceramic alone: {v[k]:.0f} V', (t[k] * 1e6, v[k]), (9, 4), textcoords='offset points', color=c, va='center')
    ax.axhline(48, color=GREY, lw=1.2, ls=(0, (4, 4))); ax.axhline(80, color=INK, lw=1.4, ls=(0, (6, 3))); ax.text(100, 80.8, '80 V MOSFET', ha='right', va='bottom', fontsize=15); ax.set_ylim(0, 100); ax.set_xlim(0, 100); return f

# ---------- real parts ----------
def Zc(f, C, R, L): return R + 1j * (2 * np.pi * f * L - 1 / (2 * np.pi * f * C))
@fig('EE463/B12_real_capacitor')
def real_capacitor():
    f, a, b, d, show = over(7.2, 5.5, (1, 3.2), (-.6, 9.6), (-.7, 1.5), .02); two(d, 'C', (0, 0), (2.8, 0), '$C$', (0, .85)); two(d, 'R', (2.8, 0), (5.8, 0), 'ESR', (0, .8), PURPLE); two(d, 'L', (5.8, 0), (8.8, 0), 'ESL', (0, .8), PURPLE); dot(d, (0, 0), (8.8, 0), open=True); show()
    F = np.logspace(3, 8, 1500); E, K = Zc(F, 100e-6, .3, 15e-9), Zc(F, 10e-6, 5e-3, 1.5e-9)
    b.loglog(F, abs(E), color=ORANGE); b.loglog(F, abs(K), color=BLUE); b.loglog(F, abs(E * K / (E + K)), color=INK, lw=1.8, ls=(0, (5, 3))); fr = 1 / 2 / np.pi / np.sqrt(10e-6 * 1.5e-9); print('SRF', fr, 'electrolytic', 1 / 2 / np.pi / np.sqrt(100e-6 * 15e-9)); b.set_ylim(2e-3, 30); b.set_xlim(1e3, 1e8)
    b.set_xticks([1e3, 1e4, 1e5, 1e6, 1e7, 1e8], ['1 k', '10 k', '100 k', '1 M', '10 M', '100 M']); b.set_yticks([.01, .1, 1, 10], ['0.01', '0.1', '1', '10']); b.set_xlabel('Frequency (Hz)'); b.set_ylabel('$|Z|$ (Ω)'); b.text(4e3, .34, 'electrolytic\n100 µF', color=ORANGE, va='top', ha='center', fontsize=15) if 0 else note(b, 'electrolytic 100 µF', (3e6, abs(Zc(3e6, 100e-6, .3, 15e-9))), (5.5e5, 4), ORANGE); note(b, 'ceramic 10 µF', (5e3, abs(Zc(5e3, 10e-6, .005, 1.5e-9))), (4e4, 13), BLUE); note(b, 'parallel', (1.6e4, np.interp(1.6e4, F, abs(E * K / (E + K)))), (6e3, .05), INK)
    b.annotate('1.3 MHz', (fr, 5e-3), (0, -8), textcoords='offset points', color=BLUE, ha='center', va='top'); return f
@fig('EE463/B12_real_inductor')
def real_inductor():
    f, a, b, d, show = over(7.2, 5.5, (1, 3.2), (-.6, 9.6), (-1.6, 2.1), .02); two(d, 'L', (1, 0), (4.6, 0), '$L$', (0, -.75)); two(d, 'R', (4.6, 0), (7.8, 0), '$R_{Cu}$', (0, -.95), PURPLE); poly(d, (0, 0), (1, 0)); poly(d, (7.8, 0), (8.8, 0)); poly(d, (1, 0), (1, 1.3), (3.4, 1.3), color=PURPLE); two(d, 'C', (3.2, 1.3), (5.6, 1.3), '', color=PURPLE); T(d, 5.0, 1.75, '$C_w$', 'left', color=PURPLE); poly(d, (5.4, 1.3), (7.8, 1.3), (7.8, 0), color=PURPLE); dot(d, (0, 0), (8.8, 0), open=True); dot(d, (1, 0), (7.8, 0)); show()
    F = np.logspace(3, 8, 3000); w = 2j * np.pi * F; zl = w * 10e-6 + .02 + .004 * np.sqrt(F / 1e3) * 0; Z = 1 / (1 / (zl + 1e-3 * 0) + w * 20e-12 + 1 / 2e4); fr = 1 / 2 / np.pi / np.sqrt(10e-6 * 20e-12); print('inductor SRF', fr); b.loglog(F, abs(Z), color=RED); b.loglog(F, abs(zl), color=GREY, lw=1.6, ls=(0, (5, 4))); b.set_ylim(1e-2, 1e5); b.set_xlim(1e3, 1e8)
    b.set_xticks([1e3, 1e4, 1e5, 1e6, 1e7, 1e8], ['1 k', '10 k', '100 k', '1 M', '10 M', '100 M']); b.set_yticks([.1, 10, 1e3], ['0.1', '10', '1 k']); b.set_xlabel('Frequency (Hz)'); b.set_ylabel('$|Z|$ (Ω)'); b.text(1.6e4, 6, 'inductor 10 µH', color=RED, ha='center'); b.text(1.0e7, 2.6e4, '11 MHz', color=RED, ha='center', va='bottom'); b.text(9e7, 25, 'a capacitor\nfrom here on', color=PURPLE, ha='right', va='center'); return f

# ---------- grid side ----------
@fig('EE463/B12_trap_grid')
def trap_grid():
    """share of the harmonic current that reaches the grid: Lg = 1 mH, trap 100 uF, 4.05 mH, Q = 60"""
    f = np.linspace(100, 700, 6001); w = 2j * np.pi * f; C = 100e-6; L = 1 / ((2 * np.pi * 250) ** 2 * C); R = 2 * np.pi * 250 * L / 60; Lg, Rg = 1e-3, .05
    def share(C): Zt = R + w * L + 1 / (w * C); return np.abs(Zt / (Zt + Rg + w * Lg))
    a, b = share(C), share(.85 * C); print('L', L, 'R', R, 'par', 1 / 2 / np.pi / np.sqrt((L + Lg) * C), 'aged tuned', 1 / 2 / np.pi / np.sqrt(L * .85 * C), 'aged par', 1 / 2 / np.pi / np.sqrt((L + Lg) * .85 * C)); [print(q, np.interp(q, f, a), np.interp(q, f, b)) for q in (225, 250, 350, 550)]
    F, ax = plot(7.6, 6.3, 'Frequency (Hz)', 'Share that reaches the grid'); ax.semilogy(f, a, color=RED); ax.semilogy(f, b, color=GREY, ls=(0, (5, 3)), lw=2.2); ax.axhline(1, color=INK, lw=1.2); ax.set_ylim(.01, 60); ax.set_yticks([.01, .1, 1, 10], ['1 %', '10 %', '100 %', '×10']); ax.set_xlim(100, 650); ax.set_xticks([150, 250, 350, 550], ['150\n3rd', '250\n5th', '350\n7th', '550\n11th'])
    y = np.interp(250, f, a); ax.plot(250, y, 'o', color=RED, ms=10); ax.annotate(f'5th: {100 * y:.0f} %', (250, y), (-12, 0), textcoords='offset points', color=RED, va='center', ha='right'); note(ax, 'parallel resonance\nwith $L_g$, 224 Hz', (226, 9), (300, 27), PURPLE, ha='left'); note(ax, 'capacitor aged, \u221215 %', (300, np.interp(300, f, b)), (430, .13), GREY) if 0 else ax.text(400, .16, 'dashed: capacitor\naged by 15 %', color=GREY, va='center'); return F

@fig('EE463/B12_emi_equivalent')
def emi_equivalent():
    f = plt.figure(figsize=(14, 5.4)); gs = f.add_gridspec(2, 2, width_ratios=[1.12, 1], hspace=.1, wspace=.14); b = f.add_subplot(gs[:, 1]); clean(b)
    for k, (n, c, l, C) in enumerate((('Differential mode', RED, '$L_{leak}$ = 20 µH', '$C_X$ = 0.47 µF'), ('Common mode', PURPLE, '$L_{CM}$ = 2 mH', '$2\\,C_Y$ = 4.4 nF'))):
        a = f.add_subplot(gs[k, 0]); d = circuit(fontsize=17); poly(d, (0, 0), (0, 2.4), (1.2, 2.4)); two(d, 'L', (1.2, 2.4), (5.2, 2.4), l, (0, .72), c); poly(d, (5.2, 2.4), (11, 2.4)); two(d, 'C', (6.2, 2.4), (6.2, 0), C, (.5, 0), c); d.add(source_i((11, 0), (11, 2.4))); T(d, 11.75, 1.2, 'noise', 'left'); poly(d, (0, 0), (11, 0)); dot(d, (6.2, 2.4), (6.2, 0)); T(d, .3, 1.2, 'grid', 'left', color=GREY); T(d, 1.4, 1.2, n, 'left', color=c, size=15) if 0 else T(d, 2.0, 1.2, n.split()[0], 'left', color=c, size=18); A.panel(a, d, (-.6, 13.4), (-.5, 3.9))
    F = np.logspace(3.7, 7, 6000)
    for L, C, c, n in ((20e-6, .47e-6, RED, 'DM'), (2e-3, 4.4e-9, PURPLE, 'CM')): fo = 1 / 2 / np.pi / np.sqrt(L * C); H = 1 / (1 - (F / fo) ** 2 + 1j * F / fo * .06); b.semilogx(F, dB(H), color=c, ls='-' if n == 'DM' else (0, (5, 3))); print(n, 'fo', fo, 'at 150k', dB(1 / (1 - (150e3 / fo) ** 2)), 'at 1M', dB(1 / (1 - (1e6 / fo) ** 2)))
    b.set_xlim(5e3, 1e7); b.set_ylim(-95, 32); b.set_yticks([-80, -60, -40, -20, 0, 20]); b.set_xticks([1e4, 1e5, 1e6, 1e7], ['10 k', '100 k', '1 M', '10 M']); b.set_xlabel('Frequency (Hz)'); b.set_ylabel('Noise into the grid (dB)'); b.axvspan(150e3, 1e7, color=GREEN, alpha=.1, lw=0); b.text(1.8e5, 24, 'limits from 150 kHz', color=GREEN, va='center'); b.text(1.15e6, -47, '\u221251 dB at 1 MHz', va='bottom'); b.plot(1e6, -51, 'o', color=INK, ms=8); return f

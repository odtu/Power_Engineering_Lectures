from A03_h import *
from scipy.optimize import brentq, fsolve
DASH = (0, (5, 4))
def _shunt(ax, x, h, on, val=True):
    c = ORANGE if on else LIGHT; w = 3 if on else 2; wire(ax, (x + 1.1, h), (x + 1.1, h - .6), color=c, lw=w); wire(ax, (x + 1.1, .6), (x + 1.1, 0), color=c, lw=w)
    for y in (h - .6, .6): wire(ax, (x, y), (x + 2.2, y), color=c, lw=w)
    res(ax, (x, h - .6), (x, .6), L=1.2, color=c, lw=w); ind(ax, (x + 2.2, h - .6), (x + 2.2, .6), L=1.3, color=c, lw=w); T(ax, x - .65, h / 2, '$R_c$', c if on else GREY); T(ax, x + 2.95, h / 2, '$X_m$', c if on else GREY)

@fig('EE361/B03_two_tests')
def two_tests():
    """which part of the equivalent circuit each test sees"""
    f, axs = cvs([(-1.6, 12.8, -.5, 4.6)] * 2, False, .35, .62); h = 3
    for ax, short in zip(axs, (0, 1)):
        a, b = (LIGHT, 2) if not short else (ORANGE, 3); wire(ax, (0, 0), (10.6, 0)); wire(ax, (0, h), (6, h)); wire(ax, (6, h), (10.6, h), color=INK if short else LIGHT)
        ax.plot([6.0, 9.6], [h, h], color='white', lw=5, zorder=2.8); res(ax, (6, h), (7.8, h), color=a, lw=b); ind(ax, (7.8, h), (9.8, h), color=a, lw=b); T(ax, 6.9, h + .6, '$R_{eq}$', ORANGE if short else GREY); T(ax, 8.8, h + .7, '$X_{eq}$', ORANGE if short else GREY)
        _shunt(ax, 2.6, h, not short); term(ax, (0, 0), (0, h)); ar(ax, (.35, h), (1.35, h), RED, 2.2); T(ax, .85, h + .45, '$I_{sc} = I_{rated}$' if short else '$I_0$ small', RED); T(ax, -.75, h / 2, '$V_{sc}$\nsmall' if short else '$V_{rated}$', BLUE)
        if short: wire(ax, (10.6, h), (10.6, 0), lw=3); T(ax, 11.1, h / 2, 'short', ha='left')
        else: term(ax, (10.6, 0), (10.6, h)); T(ax, 11.1, h / 2, 'open', ha='left')
        T(ax, 5.6, 4.35, 'Short circuit: the series branch' if short else 'Open circuit: the parallel branch', fontsize=19, fontweight='bold')
    return f

V0, I0, P0 = 230, 2.0, 100; Vs, Is, Ps = 92, 4.35, 190
@fig('EE361/B03_oc_phasor')
def oc_phasor():
    """phasor diagram of the no-load current, to scale (230 V, 2 A, 100 W)"""
    Ic = P0 / V0; Im = np.sqrt(I0 ** 2 - Ic ** 2); print('OC: Rc', V0 ** 2 / P0, 'Ic', Ic, 'Im', Im, 'Xm', V0 / Im, 'pf', P0 / V0 / I0, 'phi', np.degrees(np.arctan2(Im, Ic)))
    f, ax = cv(-1.6, 7.2, -5.9, 1.2, .82); k = 2.6; c, m = Ic * k, Im * k
    vec(ax, (0, 0), (6.2, 0), '$V_1$', BLUE, off=(4, 16)); vec(ax, (0, 0), (0, -m), '$I_m$', PURPLE, at=.6, off=(-20, 0)); vec(ax, (0, 0), (c, 0), '$I_c$', ORANGE, at=.65, off=(0, 16), lw=3.4); vec(ax, (0, 0), (c, -m), '$I_0$', RED, at=.72, off=(40, 0), lw=3)
    ax.plot([c, c], [0, -m], color=GREY, ls=DASH, lw=1.3); ax.plot([0, c], [-m, -m], color=GREY, ls=DASH, lw=1.3); angle(ax, (0, 0), 1.8, 0, -np.degrees(np.arctan2(m, c)), r'$\varphi_0$', rl=2.2)
    T(ax, 3.4, -1.4, 'core loss', ORANGE, ha='left'); curve(ax, (3.35, -1.25), (.95, -.08), .15, ORANGE); T(ax, 3.4, -3.9, 'makes the flux', PURPLE, ha='left'); curve(ax, (3.35, -4.05), (.12, -4.6), -.18, PURPLE); return f

@fig('EE361/B03_sc_triangle')
def sc_triangle():
    """impedance triangle of the short-circuit test, to scale (92 V, 4.35 A, 190 W)"""
    R, Z = Ps / Is ** 2, Vs / Is; X = np.sqrt(Z * Z - R * R); print('SC: Req', R, 'Zeq', Z, 'Xeq', X, 'angle', np.degrees(np.arctan2(X, R)))
    f, ax = cv(-1.2, 7.2, -1.1, 6.6, .8); k = 5.6 / X; r = R * k
    vec(ax, (0, 0), (r, 0), '$R_{eq}$', ORANGE, at=.5, off=(0, -18)); vec(ax, (r, 0), (r, X * k), '$X_{eq}$', GREEN, at=.5, off=(26, 0)); vec(ax, (0, 0), (r, X * k), '$Z_{eq}$', BLUE, at=.3, off=(-24, 8), lw=3)
    ax.plot([r - .3, r - .3, r], [0, .3, .3], color=INK, lw=1.3); T(ax, 4.6, .5, 'from the\nwattmeter', ORANGE, ha='left'); curve(ax, (4.5, .5), (2.4, .1), .2, ORANGE); T(ax, -.9, 5.6, 'from voltmeter\nand ammeter', BLUE, ha='left'); curve(ax, (.7, 5.0), (1.35, 3.0), .1, BLUE); T(ax, 4.9, 4.4, 'what is left', GREEN, ha='left'); curve(ax, (4.8, 4.4), (3.4, 3.9), .15, GREEN); return f

def _core():
    """magnetizing curve i = a psi + b psi^13 (per unit, rated flux = 1), fitted to 1.95 A rms at rated voltage, a quarter of the peak from the steep term"""
    w = np.linspace(0, 2 * np.pi, 4001)[:-1]; s = np.sin(w); shape = lambda v: .6 * v * s + .4 * (v * s) ** 13; k = np.sqrt(I0 ** 2 - (P0 / V0) ** 2) / np.sqrt(np.mean(shape(1) ** 2)); return w, s, lambda v: k * shape(v)
@fig('EE361/B03_oc_voltage')
def oc_voltage():
    """no-load current and power against the applied voltage"""
    w, s, im = _core(); v = np.linspace(0, 1.2, 200); I = np.array([np.sqrt(np.mean(im(x) ** 2) + (P0 / V0 * x) ** 2) for x in v]); P = P0 * v ** 2; i = lambda x: np.interp(x, v, I); print('I0 at 1.0, 1.1, 1.2:', i(1), i(1.1), i(1.2), 'P at 1.1', P0 * 1.21)
    f, (a, b) = plt.subplots(2, 1, figsize=(7.4, 7.2), sharex=True, gridspec_kw=dict(height_ratios=[1.5, 1], hspace=.14))
    for q in (a, b): q.spines[['top', 'right']].set_visible(False); q.grid(color=SOFT); q.set_axisbelow(True); q.axvline(100, color=GREY, ls=DASH, lw=1.4)
    a.plot(v * 100, I, color=RED); a.set_ylabel('$I_0$ (A)', color=RED); b.plot(v * 100, P, color=ORANGE); b.set_ylabel('$P_0$ (W)', color=ORANGE); b.set_xlabel('Applied voltage (% of rated)'); a.set_xlim(0, 121); a.set_ylim(0); b.set_ylim(0)
    a.plot([100, 110], [i(1), i(1.1)], 'o', color=RED); a.text(98, i(1) + .35, f'{i(1):.1f} A', color=RED, ha='right'); a.text(111.5, i(1.1) - .55, f'{i(1.1):.1f} A', color=RED, ha='left'); a.text(97, I[-1] * .86, 'rated voltage', color=GREY, ha='right'); note(a, 'the core saturates', (115, i(1.15)), (68, I[-1] * .66)); b.plot(100, P0, 'o', color=ORANGE); b.text(97, P0 + 8, '100 W', color=ORANGE, ha='right'); b.text(50, 62, r'$P_0 \propto V^2$', color=ORANGE, ha='center'); return f

@fig('EE361/B03_sc_rated')
def sc_rated():
    """short circuit at rated voltage: L di/dt + R i = v, switched at the zero crossing (Z = 4 %, X/R of the example)"""
    R, X = 10.04, 18.61; w = 2 * np.pi * 50; Z = np.hypot(R, X); ph = np.arctan2(X, R); t = np.linspace(0, .08, 4000); n = 2300 / Z / Is; st = np.sqrt(2) * n * np.sin(w * t - ph); dc = np.sqrt(2) * n * np.sin(ph) * np.exp(-t * w * R / X); i = st + dc; print('steady x rated', n, 'peak of rated-current peak', i.max() / np.sqrt(2), 'peak/steady peak', i.max() / np.sqrt(2) / n, 'force', (i.max() / np.sqrt(2)) ** 2)
    f, ax = plot(8, 5.6, 'Time (ms)', r'$i\,/\,\hat{I}_{rated}$'); q = np.sqrt(2); tt = np.linspace(-.03, 0, 800); ax.plot(tt * 1e3, np.sin(w * tt), color=GREY, lw=2); ax.plot(t * 1e3, i / q, color=RED); ax.plot(t * 1e3, dc / q, color=PURPLE, ls=DASH, lw=1.8); ax.axhline(0, color=INK, lw=1.2)
    m = np.argmax(i); note(ax, f'first peak: {i[m] / q:.0f}×', (t[m] * 1e3, i[m] / q), (30, i[m] / q), RED); ax.text(60, n + 2.5, f'then {n:.0f}× rated', color=RED, ha='center'); ax.text(-1, 21, 'dc part', color=PURPLE, ha='right'); ax.text(-15, 3, 'rated current', color=GREY, ha='center'); ax.set_xlim(-30, 80); return f

@fig('EE361/B03_body_current')
def body_current():
    """effect of 50 Hz current through the body for about a second (orders of magnitude, IEC 60479)"""
    f, ax = plt.subplots(figsize=(9.2, 5.4)); ax.set_xscale('log'); ax.spines[['top', 'right', 'left']].set_visible(False); ax.set_yticks([]); ax.set_xlim(.3, 1200); ax.set_ylim(0, 5.6)
    for k, (a, b, c, s) in enumerate(((.5, 10, '#f3d9a8', 'you feel it'), (10, 30, '#f0b36a', 'you cannot let go'), (30, 80, '#e57a4a', 'breathing stops'), (80, 1200, '#cf0a2c', 'the heart can fibrillate'))): ax.barh(k + .55, b - a, left=a, height=.8, color=c); ax.text(a * .86 if k else 2.2, k + .55, s, ha='right' if k else 'center', va='center', zorder=5, bbox=dict(fc='white' if k else 'none', ec='none', pad=2))
    ax.axvline(30, color=GREEN, lw=2, ls=DASH, ymax=.88); ax.text(27, 5.05, 'RCD trips: 30 mA', color=GREEN, ha='right', va='center'); ax.axvline(230, color=INK, lw=2, ymax=.85); ax.text(230, 5.36, '230 V / 1 kΩ\n= 230 mA', ha='center', va='center'); ax.set_xticks([1, 10, 100, 1000]); ax.set_xticklabels(['1', '10', '100', '1000']); ax.set_xlabel('Current through the body (mA)'); return f

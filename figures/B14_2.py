"""EE464/03 magnetic design: skin effect in round wire, leakage field, real coil at an LCR meter, turns ratio"""
from A14_lib import *
from scipy.special import iv
MU0, RHO = 4e-7 * np.pi, 2.3e-8                                      # copper at 100 degrees C
delta = lambda f: np.sqrt(RHO / (np.pi * MU0 * f))
def Rac(d, f):
    """resistance per metre of a round wire with skin effect: exact solution with Bessel functions"""
    k = (1 + 1j) / delta(f); a = d / 2; z = k * a; big = np.abs(z) > 300; z0 = np.where(big, 1 + 1j, z); q = np.where(big, 1 + .5 / z, iv(0, z0) / iv(1, z0)); return np.real(k * RHO / (2 * np.pi * a) * q)

@fig('EE464/B14_skin_sections')
def skin_sections():
    """|J| in a 1 mm copper wire that carries the same total current at three frequencies"""
    from matplotlib.colors import LinearSegmentedColormap
    cm = LinearSegmentedColormap.from_list('j', ['#ffffff', '#f6c9b0', '#e4572e', '#a00820']); f, ax = cv(-1.75, 9.65, -4.6, 1.9, .95); a = .5e-3; r = np.linspace(0, a, 61); J = []
    for fr in (1e4, 1e5, 1e6): k = (1 + 1j) / delta(fr); J.append(np.abs(iv(0, k * r) / iv(1, k * a) * k / (2 * np.pi * a)) * np.pi * a ** 2); print(f'{fr:g} Hz delta mm', delta(fr) * 1e3, 'surface and centre J / mean', J[-1][-1], J[-1][0], 'Rac/Rdc', Rac(1e-3, fr) / (RHO / (np.pi * a * a)))
    top = 4.2
    for n, (fr, j, s) in enumerate(zip((1e4, 1e5, 1e6), J, ('10 kHz', '100 kHz', '1 MHz'))):
        x = 3.95 * n
        for i in range(60, 0, -1): ax.add_patch(Circle((x, 0), 1.5 * i / 60, fc=cm(min(1, (j[i] + j[i - 1]) / 2 / top)), ec='none'))
        ax.add_patch(Circle((x, 0), 1.5, fc='none', ec=INK, lw=1.6)); T(ax, x, 1.75, s, fs=20, fontweight='bold'); u = np.r_[-r[::-1], r] / a * 1.5; y0 = -4.0; ax.fill_between(x + u, y0, y0 + np.r_[j[::-1], j] * .42, color=RED, alpha=.2, lw=0); ax.plot(x + u, y0 + np.r_[j[::-1], j] * .42, color=RED); L(ax, (x - 1.6, y0), (x + 1.6, y0), lw=1.4)
        T(ax, x, y0 - .4, f'$\\delta$ = {delta(fr) * 1e3:.2f} mm', fs=19)
    T(ax, 0, -2.75, '$|J|$', RED, fs=20); return f

@fig('EE464/B14_wire_choice')
def wire_choice():
    f, ax = plot(8.2, 6.6, 'Wire diameter $d$ (mm)', 'Resistance per metre (mΩ/m)'); ax.set_xscale('log'); ax.set_yscale('log'); d = np.logspace(-1, np.log10(4), 300) * 1e-3
    ax.plot(d * 1e3, 1e3 * RHO / (np.pi * d ** 2 / 4), color=GREY, ls=(0, (5, 4)))
    for fr, c, n in ((2e4, ORANGE, '20 kHz'), (1e5, RED, '100 kHz'), (5e5, PURPLE, '500 kHz')): ax.plot(d * 1e3, 1e3 * Rac(d, fr), color=c); ax.text(4.15, 1e3 * Rac(4e-3, fr), n, color=c, va='center')
    ax.text(4.15, 1e3 * 4 * RHO / (np.pi * 4e-3 ** 2), 'dc', color=GREY, va='center'); D = 2e-3; dc = RHO / (np.pi * D ** 2 / 4); ac = Rac(D, 1e5); n = 64; s = Rac(.25e-3, 1e5) / n
    print('2 mm: dc', dc * 1e3, '100 kHz', ac * 1e3, ac / dc, 'thin-shell', RHO / (np.pi * D * delta(1e5)) * 1e3, '64 x 0.25', s * 1e3, 'strand ratio', Rac(.25e-3, 1e5) / (RHO / (np.pi * .25e-3 ** 2 / 4)), 'strand area', n * np.pi * .25 ** 2 / 4, '4 mm/2 mm', Rac(4e-3, 1e5) / ac)
    ax.plot([2], [ac * 1e3], 'o', color=RED, ms=10, zorder=5); ax.plot([2], [dc * 1e3], 'o', color=GREY, ms=10, zorder=5); ax.annotate('', (2, dc * 1e3 * 1.08), (2, ac * 1e3 / 1.08), arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=1.3)); note(ax, f'× {ac / dc:.1f}', (1.97, 11.2), (1.25, 4.6))
    ax.set_xlim(.1, 4); ax.set_ylim(1, 4000); ax.set_xticks([.1, .2, .5, 1, 2, 4], ['0.1', '0.2', '0.5', '1', '2', '4']); ax.set_yticks([1, 10, 100, 1000], ['1', '10', '100', '1000']); ax.minorticks_off(); return f

@fig('EE464/B14_leakage_calc')
def leakage_calc():
    f, ax = cv(-1.5, 9.0, -6.4, 4.4, .8); h1, g, h2 = 2.9, .9, 2.9; x = [0, 0, h1, h1 + g, h1 + g + h2]; X = x[-1]; H = 3.1
    ax.add_patch(Rectangle((-.35, 0), X + .7, H, fc='#fbfbfb', ec=INK, lw=2)); ax.add_patch(Rectangle((-.35, H), X + .7, .55, fc=STEEL, ec=INK, lw=1.4)); ax.add_patch(Rectangle((-.35, -.55), X + .7, .55, fc=STEEL, ec=INK, lw=1.4))
    ax.add_patch(Rectangle((0, .12), h1, H - .24, fc='#fbe3c4', ec=ORANGE, lw=2)); ax.add_patch(Rectangle((h1 + g, .12), h2, H - .24, fc='#d3e8d4', ec=GREEN, lw=2)); T(ax, h1 / 2, H / 2, '$N_1$', ORANGE, fs=22); T(ax, h1 + g + h2 / 2, H / 2, '$N_2$', GREEN, fs=22)
    ar(ax, (-.75, .05), (-.75, H - .05), style='<|-|>', lw=1.4); T(ax, -1.1, H / 2, '$l_w$', fs=20)
    for a, b, n in ((0, h1, '$h_1$'), (h1, h1 + g, '$g_i$'), (h1 + g, X, '$h_2$')): ar(ax, (a, 3.95), (b, 3.95), style='<|-|>', lw=1.3, ms=10); T(ax, (a + b) / 2, 4.25, n, fs=19)
    y1, y2 = -3.0, -5.7; u = np.linspace(0, X, 400); h = np.interp(u, [0, h1, h1 + g, X], [0, 1, 1, 0])
    for y, q, c, n in ((y1, h, BLUE, '$H$'), (y2, h ** 2, PURPLE, '$H^2$')): ar(ax, (0, y), (0, y + 2.1)); ar(ax, (0, y), (X + .9, y)); ax.fill_between(u, y, y + 1.6 * q, color=c, alpha=.2, lw=0); ax.plot(u, y + 1.6 * q, color=c); T(ax, -.25, y + 1.95, n, c, ha='right', fs=20)
    for q in (0, h1, h1 + g, X): L(ax, (q, -.6), (q, y2), color=GREY, lw=1.1, ls=(0, (4, 4)), z=1)
    T(ax, X + .85, y1 - .3, '$x$'); T(ax, X + .85, y2 - .3, '$x$')
    T(ax, h1 / 2, y2 - .38, '$h_1/3$', PURPLE, fs=18); T(ax, h1 + g / 2, y2 - .38, '$g_i$', PURPLE, fs=18); T(ax, h1 + g + h2 / 2, y2 - .38, '$h_2/3$', PURPLE, fs=18)
    N, m, l, a, b, c = 30, 59e-3, 20e-3, 2.4e-3, .3e-3, 2.4e-3; k = MU0 * N * N * m / l; print('L_leak uH', 1e6 * k * (b + (a + c) / 3), 'sandwich', 1e6 * k * (2 * b + (a + c) / 3) / 4); return f

@fig('EE464/B14_real_coil')
def real_coil():
    Lx, Rs, Rp, C = 100e-6, .05, 30e3, 20e-12; fr = np.logspace(3, 7.7, 1500); w = 2 * np.pi * fr; Z = Rs + 1 / (1 / Rp + 1 / (1j * w * Lx) + 1j * w * C); f0 = 1 / (2 * np.pi * np.sqrt(Lx * C)); print('SRF', f0 / 1e6, 'error at 1 MHz', 1 / (1 - (1e6 / f0) ** 2), 'at SRF/10', 1 / (1 - .01))
    f, (a, b) = plt.subplots(2, 1, figsize=(8.4, 7), sharex=True, gridspec_kw=dict(hspace=.14, height_ratios=[1.25, 1]))
    for x in (a, b): x.set_xscale('log'); x.spines[['top', 'right']].set_visible(False); x.grid(color=SOFT, lw=1.2); x.set_axisbelow(True); x.axvline(f0, color=PURPLE, lw=1.3, ls=(0, (5, 4)))
    a.set_yscale('log'); a.plot(fr, np.abs(Z), color=INK); a.set_ylabel('$|Z|$ (Ω)'); a.text(1.4e4, 45, 'inductor', ha='center'); a.text(3.2e7, 1.3e3, 'capacitor', ha='center', color=PURPLE); a.text(f0 * .8, 6e4, 'self-resonance', color=PURPLE, ha='right', va='center')
    a.set_ylim(.4, 1e5); a.set_yticks([1, 100, 1e4], ['1', '100', '10k']); a.minorticks_off(); l = np.imag(Z) / w * 1e6; b.plot(np.where(fr < .93 * f0, fr, np.nan), np.where(l > 400, np.nan, l), color=RED); b.plot(np.where(fr > f0, fr, np.nan), np.where(l < -200, np.nan, l), color=RED); b.set_ylim(-200, 400); b.axhline(0, color=INK, lw=1.1); b.set_ylabel('$L_s$ reading (µH)'); b.set_xlabel('Frequency')
    b.set_xlim(1e3, 5e7); b.set_xticks([1e3, 1e4, 1e5, 1e6, 1e7], ['1 kHz', '10 kHz', '100 kHz', '1 MHz', '10 MHz']); b.set_yticks([-200, 0, 100, 200, 400]); return f
@fig('EE464/B14_real_coil_circuit')
def real_coil_circuit():
    f, ax = cv(-.2, 8.2, -1.7, 2.6, .8); term(ax, (0, 0), (8, 0)); L(ax, (.09, 0), (.5, 0)); res(ax, (.5, 0), (2.5, 0), 1.3); T(ax, 1.5, .6, '$R_s$'); L(ax, (2.5, 0), (3.2, 0)); ind(ax, (3.2, 0), (7, 0), 1.7); L(ax, (7, 0), (7.91, 0)); T(ax, 5.1, .75, '$L$')
    L(ax, (3.2, 0), (3.2, 1.7)); res(ax, (3.2, 1.7), (7, 1.7), 1.3); L(ax, (7, 1.7), (7, 0)); T(ax, 5.1, 2.25, '$R_p$'); L(ax, (3.2, 0), (3.2, -1.2), color=PURPLE); cap(ax, (3.2, -1.2), (7, -1.2), 1.4, PURPLE); L(ax, (7, -1.2), (7, 0), color=PURPLE); T(ax, 5.75, -.8, '$C$', PURPLE); dots(ax, (3.2, 0), (7, 0)); return f

@fig('EE464/B14_turns_ratio')
def turns_ratio():
    f, ax = cv(-1.6, 9.6, -.5, 5.4, .9); src(ax, (0, .6), (0, 4.4), 1.25, 'sin'); t = np.linspace(0, 1, 40); L(ax, *zip(-.3 + .6 * t, 2.5 + .22 * np.sin(2 * np.pi * t)), z=6)
    a, b, c, d = trafo(ax, 5.2, 2.5, 2.6, 1.1, 5, dc=False); L(ax, (0, 4.4), (a[0], 4.4), a); L(ax, (0, .6), (b[0], .6), b); L(ax, c, (c[0], 4.4), (8.4, 4.4)); L(ax, d, (d[0], .6), (8.4, .6)); term(ax, (8.4, 4.4), (8.4, .6)); T(ax, 4.1, 2.5, '$N_1$', fs=21); T(ax, 6.35, 2.5, '$N_2$', fs=21)
    for x, n in ((2.4, '$v_1$'), (8.4, '$v_2$')): T(ax, x, 3.7, '+', BLUE, fs=20); T(ax, x, 1.3, '\u2212', BLUE, fs=20); T(ax, x, 2.5, n, BLUE, fs=22)
    T(ax, 8.4, 4.9, 'open', GREY, fs=18); ar(ax, (.8, 4.75), (1.8, 4.75), RED); T(ax, 1.3, 5.1, '$i_m$ only', RED, fs=18); return f

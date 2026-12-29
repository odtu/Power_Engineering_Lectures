"""Package B02, part 7: EE361/24 magnetic energy."""
from B02_lib import *
N, LC, AC = 200, .5, 2.5e-3
lam = lambda i: N * AC * bsat(N * i / LC)

@fig('EE361/B02_energy_ramp')
def energy_ramp():
    """10 mH at 50 V for 1 ms, then the current stays"""
    t = np.linspace(0, 1.6, 1601); i = 5 * np.minimum(t, 1); v = np.where(t < 1, 50, 0); p = v * i; W = .5 * 10e-3 * i ** 2 * 1e3; f, axs = plt.subplots(3, 1, figsize=(8, 7.6), sharex=True, gridspec_kw=dict(hspace=.22))
    for a, y, c, n, m in zip(axs, (i, p, W), (RED, ORANGE, PURPLE), ('$i$ (A)', '$p=v\\,i$ (W)', '$W$ (mJ)'), (5, 250, 125)): nocap(a); a.plot(t, y, color=c, lw=3.2); a.set_ylabel(n, color=c); a.set_ylim(0, m * 1.18); a.set_yticks([0, m]); a.axvline(1, color=GREY, lw=1.1, ls=(0, (4, 4)), zorder=0)
    shade(axs[1], t, p, color=ORANGE, alpha=.3); axs[1].text(.7, 65, 'area = 125 mJ', ha='center', va='center'); axs[2].text(1.3, 88, 'energy stays\nin the field', ha='center', va='center', color=PURPLE); axs[2].set_xlabel('Time (ms)'); axs[2].set_xlim(0, 1.6); axs[2].set_xticks([0, .5, 1, 1.5]); print(W[-1]); return f

@fig('EE361/B02_energy_strip')
def energy_strip():
    f, ax = plot(8, 5.8, r'$\mathcal{F}$', '', False); F = np.linspace(0, 1000, 800); P = lambda F: bsat(F / LC) * AC * 1e3; x1 = 800; y1 = P(x1); m = F <= x1; ax.fill_betweenx(P(F[m]), 0, F[m], color=BLUE, alpha=.16, lw=0); ax.plot(F, P(F), color=BLUE, lw=3.4); ax.plot([0, x1], [y1, y1], color=GREY, lw=1.2, ls=(0, (4, 4))); ya = 2.55; dy = .16; xa = np.interp(ya + dy / 2, P(F), F); ax.add_patch(Rectangle((0, ya), xa, dy, fc=RED, alpha=.65, ec='none')); ax.annotate(r'$d\Phi$', (0, ya + dy / 2), (-14, 0), textcoords='offset points', ha='right', va='center', color=RED, fontsize=20); ax.annotate(r'$dw=\mathcal{F}\,d\Phi$', (xa, ya + dy / 2), (330, 1.9), color=RED, fontsize=21, va='center', arrowprops=dict(arrowstyle='-', color=RED, lw=1.1)); ax.text(95, 3.15, '$W$', color=BLUE, fontsize=25, ha='center', va='center'); ax.annotate(r'$\Phi_2$', (0, y1), (-8, 0), textcoords='offset points', ha='right', va='center', fontsize=20); ax.annotate(r'$\Phi_1 = 0$', (0, 0), (-8, 0), textcoords='offset points', ha='right', va='center', fontsize=20); ax.text(-22, 4.2, r'$\Phi$', ha='right', va='center', fontsize=20); ax.set_xticks([]); ax.set_yticks([]); ax.set_xlim(0, 1000); ax.set_ylim(0, 4.3); return f

@fig('EE361/B02_energy_saturation')
def energy_saturation():
    i = np.linspace(0, 2.5, 5000); q = lam(i); W = np.trapezoid(i, q); L = q[-1] / 2.5; k = np.argmin(abs(i - 2.5)); L0 = N * N * MU0 * 4000 * AC / LC; print('lam', q[-1], 'W', W, 'half L i2 with L=lam/i', .5 * L * 6.25, 'with L0', .5 * L0 * 6.25); f, ax = plot(8, 5.8, '$i$ (A)', r'$\lambda$ (Wb)'); ax.fill_betweenx(q, 0, i, color=BLUE, alpha=.25, lw=0); ax.plot(i, q, color=BLUE, lw=3.4); ax.plot([0, 2.5], [0, q[-1]], color=RED, lw=2.6, ls=(0, (6, 4))); ax.plot([0, 2.5], [q[-1]] * 2, color=GREY, lw=1.2, ls=(0, (4, 4))); ax.plot(2.5, q[-1], 'o', color=INK, ms=9, clip_on=False, zorder=5)
    ax.text(.13, .55, f'stored:\n{W:.2f} J', color=BLUE, va='center', fontsize=19); ax.annotate(r'$\frac{1}{2}Li^2$ with $L=\lambda/i$:' + f'\n{.5 * L * 6.25:.2f} J', (1.25, q[-1] / 2), (1.75, .2), color=RED, ha='center', va='center', arrowprops=dict(arrowstyle='-', color=RED, lw=1.1)); ax.set_xlim(0, 2.6); ax.set_ylim(0, .8); return f

@fig('EE361/B02_iron_air_energy')
def iron_air_energy():
    f, axs = plt.subplots(1, 2, figsize=(10.6, 5.2), sharey=True, gridspec_kw=dict(wspace=.18))
    for ax, m, c, n, u, k in ((axs[0], 4000, BLUE, 'Iron, $\\mu_r$ = 4000', 'A/m', 1), (axs[1], 1, ORANGE, 'Air', 'kA/m', 1e3)):
        h = 1 / (MU0 * m) / k; w = 1 / (2 * MU0 * m); nocap(ax); ax.fill([0, h, 0], [0, 1, 1], color=c, alpha=.3, lw=0); ax.plot([0, 1.15 * h], [0, 1.15], color=c, lw=3.2); ax.plot([0, h, h], [1, 1, 0], color=GREY, lw=1.2, ls=(0, (4, 4))); ax.set_xlim(0, 1.2 * h); ax.set_ylim(0, 1.2); ax.set_xticks([0, h]); ax.set_xticklabels(['0', f'{h:.0f}']); ax.set_xlabel(f'$H$ ({u})'); ax.set_title(n, fontweight='bold', color=c); ax.text(.33 * h, .7, f'{w:.0f} J/m\u00b3' if w < 1e4 else f'{w / 1e3:.0f} kJ/m\u00b3', ha='center', va='center', fontsize=21); print(n, h, w)
    axs[0].set_ylabel('$B$ (T)'); axs[0].set_yticks([0, .5, 1]); return f

@fig('EE361/B02_gap_energy')
def gap_energy():
    """core of the lectures up to 1.4 T, linear, without gap and with 1 mm"""
    B = 1.4; q = N * AC * B; f, ax = plot(8.4, 5.8, '$i$ (A)', r'$\lambda$ (Wb)')
    for g, c, n in ((1e-3, ORANGE, 'gap 1 mm'), (0, BLUE, 'no gap')): i = B * (LC / 4000 + g) / (MU0 * N); W = i * q / 2; print(g, i, q, W, 'L', q / i); ax.fill([0, i, 0], [0, q, q], color=c, alpha=.28 if g else .5, lw=0); ax.plot([0, i], [0, q], color=c, lw=3.2); ax.plot(i, q, 'o', color=c, ms=9, zorder=5); ax.text(*((2.2, .55) if g else (3.3, .13)), f'{n}: {W:.2f} J', color='#a85a00' if g else BLUE, ha='left' if not g else 'center', va='center', fontsize=20)
    ax.annotate('', (.42, .5), (3.2, .14), arrowprops=dict(arrowstyle='-', color=BLUE, lw=1.1)); ax.axhline(q, color=RED, lw=1.8, ls=(0, (6, 4)), zorder=0); ax.text(6.7, q + .02, 'limit of the core: 1.4 T', color=RED, ha='right', va='bottom'); ax.set_xlim(0, 6.8); ax.set_ylim(0, .82); return f

@fig('EE361/B02_gap_design')
def gap_design():
    """24 turns, 83 mm2, l = 74 mm, mu_r = 2000, saturation 0.39 T"""
    n, A, l, m, Bs = 24, 83e-6, 74e-3, 2000, .39; f, ax = plot(8.4, 5.8, 'Current (A)', '$B$ (T)'); i = np.linspace(0, 8, 2000)
    for g, c, q in ((0, BLUE, 'no gap'), (.25e-3, PURPLE, '0.25 mm'), (.564e-3, ORANGE, '0.56 mm')): k = MU0 * n / (l / m + g); s = Bs / k; print(g, 'L uH', n * n * MU0 * A / (l / m + g) * 1e6, 'isat', s, 'B at 5.75', k * 5.75); ax.plot(i, np.minimum(k * i, Bs + (i - s) * MU0 * n / (l + g) * 1), color=c, lw=3.2, label=q)
    ax.plot(5.75, MU0 * n * 5.75 / (l / m + .564e-3), 'o', color=ORANGE, ms=12, zorder=5); ax.plot([5.75, 5.75], [0, .29], color=GREY, lw=1.2, ls=(0, (4, 4))); ax.text(5.9, .245, 'peak current\n5.75 A: 0.29 T', va='top'); ax.text(.62, .425, 'no gap', color=BLUE, va='center'); ax.text(1.75, .3, '0.25 mm', color=PURPLE, ha='right', va='center') ; ax.text(3.6, .16, '0.56 mm', color='#a85a00', va='center', ha='left'); ax.text(7.95, .425, 'ferrite saturates', color=GREY, ha='right', va='center'); ax.set_xlim(0, 8); ax.set_ylim(0, .46); return f

@fig('EE361/B02_dc_bias')
def dc_bias():
    """inductance against DC field: powder (fit of the maker) and gapped ferrite with the same effective permeability 60"""
    h = np.linspace(1, 160, 1600); pw = 1 / (.01 + 2.142e-6 * h ** 1.855) ; Bs, m, n = .42, 2000, 6; H = np.logspace(-2, 5.5, 6000); B = MU0 * H + (Bs) * (MU0 * (m - 1) * H / Bs) / (1 + (MU0 * (m - 1) * H / Bs) ** n) ** (1 / n); s = 1 / 60 - 1 / m; Ha = H + B / MU0 * s; mu = np.gradient(B, Ha) / MU0 / 60 * 100; fe = np.interp(h * 79.577, Ha, mu)
    f, ax = plot(8.4, 5.8, 'DC field $NI/l$ (kA/m)', 'Inductance (% of the value at $I=0$)'); x = h * .079577; ax.plot(x, fe, color=BLUE, lw=3.2); ax.plot(x, pw, color=ORANGE, lw=3.2); print('powder at 4,5,6,8 kA/m', np.interp([2, 4, 5.3, 6, 8], x, pw), 'ferrite', np.interp([2, 4, 5.3, 6, 8], x, fe)); ax.text(5.9, 90, 'gapped ferrite', color=BLUE, va='center'); ax.text(7.3, 62, 'powder core,\nKool Mu 60', color='#a85a00', va='center'); ax.set_xlim(0, 12); ax.set_ylim(0, 108); return f

@fig('EE361/B02_material_map')
def material_map():
    """typical values of the notes of the slide before"""
    f, ax = plot(11, 5.8, 'Frequency', 'Saturation flux density $B_s$ (T)'); ax.set_xscale('log')
    for n, f0, f1, b0, b1, c, dx in (('Silicon steel', 40, 1e3, 1.9, 2.05, INK, 0), ('Amorphous iron', 40, 3e4, 1.48, 1.62, BLUE, 0), ('Nanocrystalline', 40, 1e5, 1.13, 1.27, PURPLE, 0), ('Powder cores (gap built in)', 3e3, 5e5, .7, 1.5, ORANGE, 0), ('MnZn ferrite', 2e4, 3e6, .38, .52, RED, 0)):
        ax.fill([f0, f1, f1, f0], [b0, b0, b1, b1], color=c, alpha=.28 if c != INK else .2, lw=0); ax.plot([f0, f1, f1, f0, f0], [b0, b0, b1, b1, b0], color=c, lw=2); ax.text(np.sqrt(f0 * f1) if n[0] != 'N' else 400, (b0 + b1) / 2 if n[0] != 'P' else .9, n, ha='center', va='center', color=c if c != ORANGE else '#a85a00', fontsize=18)
    ax.minorticks_off(); ax.set_xticks([50, 1e3, 1e4, 1e5, 1e6]); ax.set_xticklabels(['50 Hz', '1 kHz', '10 kHz', '100 kHz', '1 MHz']); ax.set_xlim(35, 4e6); ax.set_ylim(0, 2.2); return f

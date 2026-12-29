"""Package B02, part 2: EE361/06 magnetic losses."""
from B02_lib import *
from scipy.special import jve
RFE = 4.7e-7                                                         # electrical steel, ohm m

def depth(f, rho=RHO, mur=1): return np.sqrt(2 * rho / (2 * np.pi * f * MU0 * mur))
def bessel(a, f, r):
    """round copper wire of radius a: complex density relative to the surface, and Rac/Rdc (exact solution)"""
    k = (1 - 1j) / depth(f); z = k * a; J = jve(0, k * r) / jve(0, z) * np.exp((abs((k * r).imag) - abs(z.imag))); return J, (z / 2 * jve(0, z) / jve(1, z)).real
ratio = lambda a, f: bessel(a, f, 0.)[1]
def loop(H, Hc, w, Bs=1.):
    m = np.abs(H).max(); g = lambda h: Bs * np.tanh((h - Hc) / w); e = (-g(-m) - g(m)) / 2; up = g(H) + e; return up, -up[::-1]

@fig('EE361/B02_air_iron')
def air_iron():
    """what comes back when H returns to zero: everything from air, a part from iron"""
    f, axs = plt.subplots(1, 2, figsize=(11, 5.2), gridspec_kw=dict(wspace=.12)); H = np.linspace(-1, 1, 1401); s = dict(arrowstyle='-|>', color=INK, lw=1.4, mutation_scale=15, shrinkA=0, shrinkB=0); up, dn = loop(H, .2, .38)
    for k, ax in enumerate(axs):
        ax.axis('off'); ax.annotate('', (1.25, 0), (-1.2, 0), arrowprops=s); ax.annotate('', (0, 1.3), (0, -1.15), arrowprops=s); ax.text(1.2, -.2, '$H$', fontsize=20, ha='center'); ax.text(.06, 1.22, '$B$', fontsize=20); ax.set_xlim(-1.3, 1.35); ax.set_ylim(-1.55, 1.4)
        if k: ax.fill(np.r_[H, H[::-1]], np.r_[up, dn[::-1]], color=RED, alpha=.18, lw=0); [ax.plot(H, q, color=BLUE, lw=3) for q in (up, dn)]
        else: ax.plot(H, .85 * H, color=GREEN, lw=3)
        for q, d, x in ((dn, -1, .5), (up, 1, -.5)) if k else (): i = np.argmin(abs(H - x)); ax.annotate('', (H[i + 9 * d], q[i + 9 * d]), (H[i], q[i]), arrowprops=dict(arrowstyle='-|>', color=BLUE, mutation_scale=22))
        ax.text(0, -1.4, ('Air: up and down on the same line,\nall energy returns', 'Iron: two different paths,\nthe loop area becomes heat')[k], ha='center', va='center', color=(GREEN, RED)[k])
    return f

def steel_loops():
    big = {1.7: [(138, 1.7), (75, 1.675), (40, 1.645), (0, 1.59), (-12, 1.45), (-18, 1.2), (-21, .7), (-22, 0), (-24, -.4), (-29, -.9), (-37, -1.25), (-50, -1.45), (-75, -1.57), (-105, -1.65), (-138, -1.7)],
           1.5: [(46, 1.49), (41, 1.5), (25, 1.49), (10, 1.45), (-3, 1.34), (-11, 1.08), (-16, .6), (-19.6, 0), (-22, -.5), (-26, -.95), (-33, -1.25), (-41, -1.41), (-46, -1.49)],
           1.2: [(27.5, 1.17), (25, 1.2), (12, 1.16), (0, 1.06), (-8, .84), (-14, .4), (-17.8, 0), (-20, -.45), (-23, -.82), (-26.5, -1.07), (-27.5, -1.17)]}      # read from the figure of the same slide (A02_1.py)
    sh = lambda x, y: abs(np.sum(x * np.roll(y, -1) - np.roll(x, -1) * y)) / 2; t = np.linspace(0, 2 * np.pi, 2000); r = {}
    for b, q in big.items(): q = np.array(q, float); L = np.r_[q, -q[1:]]; r[b] = sh(*L.T)
    for b, Ht, Hc in ((1.0, 14, 14.8), (.8, 10.5, 12), (.5, 8, 8.8), (.3, 5.5, 5.8)): r[b] = sh(Ht * np.sin(t) + Hc * np.sign(np.cos(t)) * abs(np.cos(t)) ** .9, b * np.sin(t))
    return r
@fig('EE361/B02_steinmetz')
def steinmetz():
    """areas of the seven loops of the slide before, with the power law"""
    r = steel_loops(); b, w = np.array(sorted(r)), np.array([r[k] for k in sorted(r)]); n, c = np.polyfit(np.log(b), np.log(w), 1); print('areas', dict(zip(b, w.round(1))), 'n', n, 'k', np.exp(c))
    f, ax = plot(8, 5.8, '$B_{max}$ (T)', 'Loop area (J/m\u00b3 per cycle)'); x = np.linspace(.25, 1.9, 50); ax.plot(x, np.exp(c) * x ** n, color=RED, lw=2.4); ax.plot(b, w, 'o', color=BLUE, ms=11, zorder=5); ax.set_xscale('log'); ax.set_yscale('log'); ax.minorticks_off()
    ax.set_xticks([.3, .5, .8, 1, 1.2, 1.7]); ax.set_xticklabels(['0.3', '0.5', '0.8', '1.0', '1.2', '1.7']); ax.set_yticks([5, 10, 20, 50, 100, 200]); ax.set_yticklabels(['5', '10', '20', '50', '100', '200']); ax.set_xlim(.26, 1.95); ax.set_ylim(3.5, 200)
    ax.text(.62, 45, f'slope $n = {n:.1f}$', color=RED, ha='center', fontsize=20); ax.text(1.05, 13, 'loops of the\nlast slide', color=BLUE, ha='left', va='center'); return f

@fig('EE361/B02_lenz')
def lenz():
    f, ax = canvas(10.4, 6, (-5.6, 5.6), (-3.1, 3.4))
    for c, up, t in ((-2.8, 1, r'$\Phi$ grows'), (2.8, 0, r'$\Phi$ falls')):
        a, b = 1.75, .6; oval(ax, (c, -.4), a, b, 180, 360, ORANGE, 7, z=4); oval(ax, (c, -.4), a, b, 0, 180, ORANGE, 7, z=1)
        for x, y in ((-.95, .05), (-.25, -.2), (.45, .05)): ax.annotate('', (c + x, 1.9 + y), (c + x, -2.1 + y), arrowprops=dict(arrowstyle='-|>', color=BLUE, lw=2.6, mutation_scale=20, shrinkA=0, shrinkB=0), zorder=2)
        oval(ax, (c, -.4), a + .3, b + .32, *((228, 285) if up else (235, 312)), RED, 3, z=5); u = np.radians(228 if up else 312); tip(ax, (c + (a + .3) * np.cos(u), -.4 + (b + .32) * np.sin(u)), (-1, .28) if up else (1, .28), RED, 26, 6); ax.text(c, -1.72, '$i$', color=RED, fontsize=22, ha='center', va='center', bbox=dict(fc='white', ec='none', pad=1), zorder=6)
        q = (1.35, -1.55) if up else (-.1, 1.35); ax.annotate('', (c + 1.05, q[1] + .1), (c + 1.05, q[0] + .1), arrowprops=dict(arrowstyle='-|>', color=PURPLE, lw=4, mutation_scale=26, shrinkA=0, shrinkB=0), zorder=3); ax.text(c + 1.3, 1.25, r"$\Phi_i$", color=PURPLE, fontsize=21, va='center')
        ax.text(c, 2.95, t, color=BLUE, fontsize=22, ha='center', va='center'); ax.text(c, -2.75, '$i$ works against the flux' if up else '$i$ tries to keep the flux', ha='center', va='center', color=PURPLE)
    return f

@fig('EE361/B02_rac_freq')
def rac_freq():
    f, ax = plot(8.2, 5.6, 'Frequency', '$R_{ac}/R_{dc}$'); F = np.logspace(1, 6, 400)
    for d, c, n, x in ((10, RED, '10 mm', 1.6e4), (3, ORANGE, '3 mm', 1.4e5), (1, BLUE, '1 mm', 6e5)): y = np.array([ratio(d * .5e-3, v) for v in F]); ax.plot(F, y, color=c, lw=3); i = np.argmin(abs(F - x)); ax.annotate(n, (F[i], y[i]), (-10, 4), textcoords='offset points', ha='right', va='bottom', color=c); print(n, {v: round(ratio(d * .5e-3, v), 2) for v in (50, 1e3, 1e4, 1e5, 1e6)})
    ax.set_xscale('log'); ax.set_yscale('log'); ax.minorticks_off(); ax.set_xticks([10, 50, 1e3, 1e4, 1e5, 1e6]); ax.set_xticklabels(['10 Hz', '50 Hz', '1 kHz', '10 kHz', '100 kHz', '1 MHz']); ax.set_yticks([1, 2, 5, 10, 20, 40]); ax.set_yticklabels(['1', '2', '5', '10', '20', '40']); ax.set_xlim(10, 1e6); ax.set_ylim(.9, 45)
    ax.plot([50, 50], [.9, 45], color=GREY, lw=1.2, ls=(0, (4, 4))); ax.text(70, 30, 'round copper wire', va='center'); return f

@fig('EE361/B02_skin_decay')
def skin_decay():
    f, ax = plot(8, 5.6, 'Depth below the surface $d$', '$J/J_S$'); x = np.linspace(0, 5, 400); y = np.exp(-x); ax.plot(x, y, color=RED, lw=3.2); shade(ax, x, y, color=RED, alpha=.12)
    ax.add_patch(Rectangle((0, 0), 1, 1, fc='none', ec=BLUE, lw=2, ls=(0, (5, 4)))); ax.text(1.08, .93, 'same area:\n$J_S$ down to $\\sigma$, then nothing', color=BLUE, va='center')
    for k in (1, 2, 3): ax.plot(k, np.exp(-k), 'o', color=RED, ms=9, zorder=5); ax.annotate(f'{100 * np.exp(-k):.0f} %', (k, np.exp(-k)), (10, 8), textcoords='offset points', color=RED, va='bottom')
    ax.set_xticks(range(6)); ax.set_xticklabels(['0', r'$\sigma$', r'$2\sigma$', r'$3\sigma$', r'$4\sigma$', r'$5\sigma$']); ax.set_yticks([0, .5, 1]); ax.set_xlim(0, 5); ax.set_ylim(0, 1.08); return f

@fig('EE361/B02_skin_wave')
def skin_wave():
    """density at four moments inside a thick flat conductor: it decays and lags"""
    f, ax = plot(8, 5.6, 'Depth below the surface $x$', '$J(t)/J_S$'); x = np.linspace(0, 5, 500); [ax.plot(x, s * np.exp(-x), color=GREY, lw=1.6, ls=(0, (5, 4))) for s in (1, -1)]
    for w, c in ((0, RED), (45, ORANGE), (90, BLUE), (135, PURPLE)): ax.plot(x, np.exp(-x) * np.cos(np.radians(w) - x), color=c, lw=2.8, label=f'$\\omega t$ = {w}\u00b0')
    ax.axhline(0, color=INK, lw=1.2); ax.legend(frameon=False, loc='upper right'); ax.set_xticks(range(6)); ax.set_xticklabels(['0', r'$\sigma$', r'$2\sigma$', r'$3\sigma$', r'$4\sigma$', r'$5\sigma$']); ax.set_yticks([-1, 0, 1]); ax.set_yticklabels(['\u22121', '0', '1']); ax.set_xlim(0, 5); ax.set_ylim(-1, 1.08); return f

@fig('EE361/B02_skin_discs')
def skin_discs():
    """10 mm copper wire, amplitude of the current density, exact solution"""
    from matplotlib.colors import LinearSegmentedColormap as C
    f, axs = plt.subplots(2, 3, figsize=(10, 7.2), gridspec_kw=dict(wspace=.05, hspace=.42)); cm = C.from_list('q', ['#ffffff', '#f7c9a0', ORANGE, RED]); g = np.linspace(-5.2, 5.2, 700); X, Y = np.meshgrid(g, g); R = np.hypot(X, Y)
    for ax, F, n, e in zip(axs.flat, (50, 1e3, 1e4, 1e5, 1e6), ('50 Hz', '1 kHz', '10 kHz', '100 kHz', '1 MHz'), ('9.3 mm', '2.1 mm', '0.66 mm', '0.21 mm', '66 \u00b5m')):
        J, k = bessel(5e-3, F, np.minimum(R, 5) * 1e-3); ax.imshow(np.where(R <= 5, abs(J), np.nan), extent=(-5.2, 5.2, -5.2, 5.2), cmap=cm, vmin=0, vmax=1, origin='lower'); ax.add_patch(Circle((0, 0), 5, fc='none', ec=INK, lw=1.4)); ax.axis('off'); ax.set_title(n, fontweight='bold'); ax.text(0, -6.3, f'$R_{{ac}}/R_{{dc}}$ = {k:.2f}' if k < 10 else f'$R_{{ac}}/R_{{dc}}$ = {k:.0f}', ha='center', va='center', fontsize=16)
    ax = axs.flat[5]; ax.axis('off'); ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.imshow(np.linspace(1, 0, 200)[:, None], extent=(.16, .26, .1, .85), cmap=cm, vmin=0, vmax=1, aspect='auto', origin='upper'); ax.add_patch(Rectangle((.16, .1), .1, .75, fc='none', ec=INK, lw=1.2)); ax.text(.33, .85, 'as at the surface', va='center', fontsize=15); ax.text(.33, .1, 'no current', va='center', fontsize=15); ax.text(.33, .5, 'copper wire,\n10 mm', va='center'); ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.set_aspect('auto'); return f

@fig('EE361/B02_rac_diameter')
def rac_diameter():
    f, ax = plot(8.2, 5.4, 'Diameter of a round copper conductor (mm)', '$R_{ac}/R_{dc}$ at 50 Hz'); d = np.linspace(.5, 50, 300); y = [ratio(v * .5e-3, 50) for v in d]; ax.plot(d, y, color=RED, lw=3.2); x = np.interp(1.1, y, d); print('1.1 at mm', x, {v: round(ratio(v * .5e-3, 50), 3) for v in (10, 20, 28, 40, 50)})
    ax.plot([0, x, x], [1.1, 1.1, 1], color=GREY, lw=1.4, ls=(0, (4, 4))); ax.plot(x, 1.1, 'o', color=RED, ms=10); ax.text(x + 1.2, 1.09, f'1.1 at {x:.0f} mm\n({np.pi * x * x / 4:.0f} mm\u00b2)', va='top'); ax.set_xlim(0, 50); ax.set_ylim(1, 1.75); ax.set_xticks(range(0, 51, 10)); return f

@fig('EE361/B02_eddy_sheet')
def eddy_sheet():
    """section of one sheet with the loop at x, and the current density over the thickness"""
    f, a = canvas(8, 7.6, (-4.6, 4), (-6.6, 3.8)); a.add_patch(Rectangle((-2, -2.9), 4, 5.8, fc=STEEL, ec=INK, lw=1.8))
    for x in (-1.65, -.55, .55, 1.65):
        for y in (-2, 0, 2): out(a, x, y, .13)
    q = 1.1; a.add_patch(FancyBboxPatch((-q, -2.45), 2 * q, 4.9, boxstyle='round,pad=0,rounding_size=.25', fc='none', ec=RED, lw=2.8, zorder=4)); tip(a, (-q, 1.05), (0, 1), RED, 24, 5); tip(a, (q, -1.05), (0, -1), RED, 24, 5)
    dim(a, -2, 2, 3.2, '$d$'); a.annotate('', (q, .95), (0, .95), arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=1.2, mutation_scale=11, shrinkA=0, shrinkB=0), zorder=6); a.text(q / 2, 1.05, '$x$', ha='center', va='bottom', fontsize=20); a.plot([0, 0], [-6.2, 2.9], color=GREY, lw=1.1, ls=(0, (6, 3, 1, 3))); a.annotate('', (2.5, 2.45), (2.5, -2.45), arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=1.2, mutation_scale=12, shrinkA=0, shrinkB=0)); a.text(2.7, 0, r'$h \gg d$', va='center', fontsize=20); a.text(-2.25, 0, '$B(t)$\ngrows', color=BLUE, ha='right', va='center', fontsize=20)
    z = -4.7; x = np.linspace(-2, 2, 100); a.plot([-2.5, 2.5], [z, z], color=INK, lw=1.4); a.plot(x, z - x * .65, color=RED, lw=3); a.fill_between(x, z, z - x * .65, color=RED, alpha=.18, lw=0); [a.plot([v, v], [-6.2, -2.9], color=GREY, lw=1.1, ls=(0, (4, 4)), zorder=0) for v in (-2, 2)]; a.text(-2.2, z + .75, r'$|J| = \dfrac{x}{\rho}\,\dfrac{dB}{dt}$', color=RED, ha='right', va='center', fontsize=20); return f

@fig('EE361/B02_eddy_thickness')
def eddy_thickness():
    p = lambda d, F, B=1.5: np.pi ** 2 * B ** 2 * (d * 1e-3) ** 2 * F ** 2 / (6 * RFE) / 7650; f, ax = plot(8, 5.6, 'Sheet thickness $d$ (mm)', 'Eddy loss (W/kg) at 1.5 T'); d = np.linspace(0, .7, 200)
    for F, c, x in ((50, BLUE, .6), (100, ORANGE, .5), (200, RED, .3)): ax.plot(d, p(d, F), color=c, lw=3); ax.annotate(f'{F} Hz', (x, p(x, F)), (-10, 6), textcoords='offset points', color=c, ha='right', va='bottom'); print(F, {q: round(p(q, F), 2) for q in (.23, .35, .5, 5)})
    for q in (.35, .5): ax.plot(q, p(q, 50), 'o', color=BLUE, ms=9); ax.annotate(f'{p(q, 50):.2f}', (q, p(q, 50)), (4, -8), textcoords='offset points', color=BLUE, va='top')
    ax.set_xlim(0, .7); ax.set_ylim(-.35, 6); ax.set_xticks([0, .1, .2, .35, .5, .7]); return f

@fig('EE361/B02_loss_split')
def loss_split():
    """60 W hysteresis + 40 W eddy loss at 50 Hz, constant peak flux density"""
    F = np.linspace(0, 100, 300); h, e = 60 * F / 50, 40 * (F / 50) ** 2; f, (a, b) = plt.subplots(2, 1, figsize=(8.2, 7.2), sharex=True, gridspec_kw=dict(hspace=.22)); nocap(a); nocap(b)
    a.fill_between(F, 0, h, color=BLUE, alpha=.3, lw=0); a.fill_between(F, h, h + e, color=RED, alpha=.3, lw=0); a.plot(F, h, color=BLUE); a.plot(F, h + e, color=RED); a.set_ylabel('$P_{core}$ (W)'); a.set_ylim(0, 300); a.text(80, 40, 'hysteresis', color=BLUE, ha='center', va='center'); a.text(80, 128, 'eddy', color=RED, ha='center', va='center')
    for x, y in ((50, 100), (100, 280)): a.plot(x, y, 'o', color=INK, ms=8, zorder=5, clip_on=False); a.annotate(f'{y} W', (x, y), (-10, 4), textcoords='offset points', ha='right', va='bottom')
    y = 1.2 + .016 * F; b.fill_between(F, 0, 1.2, color=BLUE, alpha=.3, lw=0); b.fill_between(F, 1.2, y, color=RED, alpha=.3, lw=0); b.plot(F, y, color=INK, lw=3); b.set_ylabel('$P_{core}/f$ (W/Hz)'); b.set_ylim(0, 3.2); b.set_xlabel('Frequency (Hz), constant $B_{max}$'); b.set_xlim(0, 100); b.text(50, .6, 'intercept: hysteresis', color=BLUE, ha='center', va='center'); b.text(60, 2.55, 'slope: eddy', color=RED, ha='center', va='center'); return f

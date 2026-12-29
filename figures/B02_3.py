"""Package B02, part 3: EE361/07 AC excitation and mutual inductance."""
from B02_lib import *
from scipy.special import ellipk, ellipe
N, LC, AC = 200, .5, 2.5e-3                                          # core of the lectures

@fig('EE361/B02_electric_magnetic')
def electric_magnetic():
    """the way from the current through the core back to the voltage"""
    f, ax = canvas(10, 6.4, (0, 11), (0, 7)); ax.add_patch(FancyBboxPatch((.2, .3), 3.6, 6.2, boxstyle='round,pad=0,rounding_size=.15', fc='#fbeef0', ec='none')); ax.add_patch(FancyBboxPatch((7.2, .3), 3.6, 6.2, boxstyle='round,pad=0,rounding_size=.15', fc='#e8edf6', ec='none')); ax.text(2, 6.05, 'Electric circuit', ha='center', va='center', fontweight='bold'); ax.text(9, 6.05, 'Magnetic circuit', ha='center', va='center', fontweight='bold')
    for x, y, t, c in ((2, 4.6, '$i$', RED), (9, 4.6, r'$\mathcal{F}$', INK), (9, 1.4, r'$\Phi$', GREEN), (2, 1.4, '$V_L$', BLUE)): box(ax, x - .9, y - .55, 1.8, 1.1, t, c, fontsize=26)
    s = dict(arrowstyle='-|>', lw=2.6, mutation_scale=22, shrinkA=0, shrinkB=0); ax.annotate('', (8.05, 4.6), (2.95, 4.6), arrowprops=dict(color=INK, **s)); ax.annotate('', (9, 2.0), (9, 4.0), arrowprops=dict(color=INK, **s)); ax.annotate('', (2.95, 1.4), (8.05, 1.4), arrowprops=dict(color=INK, **s)); ax.annotate('', (2, 2.0), (2, 4.0), arrowprops=dict(color=PURPLE, ls='--', **s))
    ax.text(5.5, 4.95, r'$\mathcal{F}=N\,i$', ha='center', fontsize=20); ax.text(5.5, 4.2, 'Ampere', ha='center', va='center', color=GREY); ax.text(5.5, 1.75, r'$V_L=N\,\dfrac{d\Phi}{dt}$', ha='center', fontsize=20); ax.text(5.5, 1.0, 'Faraday', ha='center', va='center', color=GREY); ax.text(8.8, 3.0, r'$\Phi=\mathcal{F}/\mathcal{R}$', ha='right', va='center', fontsize=20); ax.text(9.2, 3.0, 'core', color=GREY, va='center'); ax.text(2.2, 3.0, r'$V_L=L\,\dfrac{di}{dt}$', color=PURPLE, va='center', fontsize=20); return f

@fig('EE361/B02_lambda_i')
def lambda_i():
    lam = lambda i: N * AC * bsat(N * i / LC); f, ax = plot(8, 5.8, '$i$ (A)', r'$\lambda$ (Wb)'); i = np.linspace(0, 2.5, 500); L0 = N * N * MU0 * 4000 * AC / LC; ax.plot(i, L0 * i, color=GREEN, lw=2.6); ax.plot(i, lam(i), color=BLUE, lw=3.4); p, h = 1., 1e-4; s = (lam(p + h) - lam(p - h)) / 2 / h; print('L0', L0, 'lam/i', lam(p) / p, 'dlam/di', s)
    ax.plot([0, p], [0, lam(p)], color=INK, lw=1.6, ls=(0, (5, 4))); x = np.array([.45, 1.75]); ax.plot(x, lam(p) + s * (x - p), color=RED, lw=2.4); ax.plot(p, lam(p), 'o', color=BLUE, ms=10, zorder=5); ax.text(.72, .8, f'linear core:\n$L$ = {L0:.1f} H', color=GREEN, ha='right', va='center'); ax.text(1.78, .735, f'slope $d\\lambda/di$ = {s:.2f} H', color=RED, va='bottom', ha='center'); ax.text(.72, .24, f'$\\lambda/i$ = {lam(p) / p:.2f} H', va='center'); ax.text(1.75, .52, 'core that saturates', color=BLUE, ha='center', va='center')
    ax.set_xlim(0, 2.5); ax.set_ylim(0, 1); return f

@fig('EE361/B02_inductor_geometry')
def inductor_geometry():
    f, ax = canvas(9, 6.6, (-3.2, 8.2), (-.9, 7.5)); D = (1.1, .75); W, H, t = 6, 6, 1.4; solid(ax, [(0, 0), (W, 0), (W, H), (0, H)], [[(t, t), (W - t, t), (W - t, H - t), (t, H - t)]], depth=D); m = t / 2
    ax.plot([m, W - m, W - m, m, m], [m, m, H - m, H - m, m], color=BLUE, lw=2.2, ls=(0, (6, 4)), zorder=2.15); tip(ax, (3.2, H - m), (1, 0), BLUE, 20, 4); ax.text(3.2, m + .1, 'mean path $l$', color=BLUE, ha='center', va='center', bbox=dict(fc=STEEL, ec='none', pad=2), zorder=4)
    lo, hi = coil3d(ax, 0, t, 1.7, 4.4, 7, D, lead=2.2); ax.text(-1.0, 3.05, '$N$ turns', color=ORANGE, ha='right', va='center'); vec(ax, (-2.2, hi[1] + .35), (-1.1, hi[1] + .35), '$I$', RED, at=.5, off=(0, 13))
    q = np.array([(W - t, 3), (W, 3), (W + D[0], 3 + D[1]), (W - t + D[0], 3 + D[1])]); ax.add_patch(Polygon([(W - t, 3), (W, 3), (W, 3.0), (W - t, 3.0)], fc=RED, ec=RED)); ax.add_patch(Polygon(q, fc=RED, alpha=.35, ec=RED, lw=2, zorder=3)); note(ax, 'area $A$', (W + .8, 3.55), (W + 1.75, 4.6), RED, fontsize=20); return f

@fig('EE361/B02_gap_inductance')
def gap_inductance():
    f, ax = plot(8.4, 5.8, 'Air gap $g$ (mm)', 'Inductance $L$ (H)'); g = np.linspace(0, 1, 500); L = lambda g, m: N * N / (LC / (MU0 * m * AC) + g * 1e-3 / (MU0 * AC))
    for m, c in ((8000, ORANGE), (4000, RED), (2000, PURPLE)): ax.plot(g, L(g, m), color=c, lw=3, label=f'$\\mu_r$ = {m}'); print(m, L(0, m), L(1, m), L(.5, m))
    ax.plot(g[8:], N * N * MU0 * AC / (g[8:] * 1e-3), color=GREY, lw=2, ls=(0, (5, 4)), label='gap alone: $N^2\\mu_0A/g$'); ax.legend(frameon=False, loc='upper right'); ax.annotate('three cores,\nalmost one value', (.97, .13), (.8, .62), ha='center', arrowprops=dict(arrowstyle='-', color=INK, lw=1.1)); ax.set_xlim(-.01, 1); ax.set_ylim(0, 2.2); return f

def kcoax(d, R=.1, a=5e-3):
    k2 = 4 * R * R / (4 * R * R + d * d); k = np.sqrt(k2); M = MU0 * R * ((2 / k - k) * ellipk(k2) - 2 / k * ellipe(k2)); return M / (MU0 * R * (np.log(8 * R / a) - 1.75))
@fig('EE361/B02_coupling')
def coupling():
    f, ax = plot(8.4, 5.8, 'Distance between the coils (cm)', 'Coupling coefficient $k$'); d = np.linspace(1.2, 30, 400); ax.plot(d, kcoax(d * 1e-2), color=RED, lw=3.4); ax.plot([0, 30], [.99, .99], color=BLUE, lw=3); ax.text(15, .94, 'both on one iron core', color=BLUE, ha='center', va='top'); print({v: round(kcoax(v * 1e-2), 3) for v in (2, 5, 10, 20, 30)})
    for v in (2, 5, 10, 20): ax.plot(v, kcoax(v * 1e-2), 'o', color=RED, ms=9); ax.annotate(f'{kcoax(v * 1e-2):.2f}', (v, kcoax(v * 1e-2)), (9, 6), textcoords='offset points', color=RED, va='bottom')
    for y in (.44, .56): ax.add_patch(matplotlib.patches.Ellipse((21, y + .04), 7, .05, fc='none', ec=ORANGE, lw=4))
    ax.annotate('', (25.3, .60), (25.3, .48), arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=1.2, mutation_scale=11, shrinkA=0, shrinkB=0)); ax.text(25.8, .54, 'distance', va='center', fontsize=15); ax.text(21, .36, 'two rings in air,\n20 cm diameter', color=ORANGE, ha='center', va='center'); ax.set_xlim(0, 30); ax.set_ylim(0, 1.05); return f

@fig('EE361/B02_series_coils')
def series_coils():
    d = circuit(fontsize=20)
    for y, s, n in ((0, 1, 'aiding'), (-4.6, -1, 'opposing')):
        d += (a := elm.Line().at((0, y)).to((1.6, y))); d += current(a, '$i$', start=False); d += elm.Inductor2(loops=4).endpoints((1.6, y), (4.8, y)).label('$L_1$'); d += elm.Line().at((4.8, y)).to((6, y)); d += elm.Inductor2(loops=4).endpoints((6, y), (9.2, y)).label('$L_2$'); d += elm.Line().at((9.2, y)).to((10.6, y)); d += elm.Dot(radius=.11).at((2.3, y + .45)); d += elm.Dot(radius=.11).at((6.7 if s > 0 else 8.5, y + .45)); open_term(d, (0, y)); open_term(d, (10.6, y))
        q = '+' if s > 0 else '\u2212'
        for x, m in ((3.2, '1'), (7.6, '2')): d += elm.Label().at((x, y - .95)).label(rf'$L_{m}\frac{{di}}{{dt}} {"+" if s > 0 else "-"} M\frac{{di}}{{dt}}$', color=BLUE, halign='center', valign='center', fontsize=22)
        d += elm.Label().at((0, y + 1.5)).label(f'Series {n}: ' + ('the current enters both dots' if s > 0 else 'it enters one dot and leaves the other'), halign='left', valign='center', fontsize=17)
    return d

@fig('EE361/B02_two_coil_energy')
def two_coil_energy():
    """10 mH, 10 mH, 8 mH; first i1 = 2 A, then i2 = 1 A"""
    t = np.linspace(0, 2.4, 600); i1, i2 = 2 * np.clip(t, 0, 1), np.clip(t - 1.1, 0, 1); a, b, m = 5 * i1 ** 2, 5 * i2 ** 2, 8 * i1 * i2; f, (p, q) = plt.subplots(2, 1, figsize=(8.2, 6.8), sharex=True, gridspec_kw=dict(height_ratios=[1, 1.7], hspace=.16)); nocap(p); nocap(q)
    p.plot(t, i1, color=RED, lw=3); p.plot(t, i2, color=ORANGE, lw=3); p.set_ylabel('Current (A)'); p.text(.45, 1.35, '$i_1$', color=RED, fontsize=21, ha='center'); p.text(1.52, .75, '$i_2$', color=ORANGE, fontsize=21, ha='center'); p.set_ylim(0, 2.3); p.set_yticks([0, 1, 2])
    z = 0 * t
    for v, c, n in ((a, RED, r'$\frac{1}{2}L_1i_1^2$ = 20 mJ'), (b, ORANGE, r'$\frac{1}{2}L_2i_2^2$ = 5 mJ'), (m, PURPLE, r'$M\,i_1i_2$ = 16 mJ')): q.fill_between(t, z, z + v, color=c, alpha=.3, lw=0); q.plot(t, z + v, color=c, lw=2); y = z[-1] + v[-1] / 2; q.text(2.45, y, n, color=c, va='center', fontsize=19); z = z + v
    q.set_ylabel('Energy (mJ)'); q.set_xlabel('Time (ms)'); q.set_ylim(0, 45); q.set_xlim(0, 2.4); print('total', z[-1]); return f

@fig('EE361/B02_volt_seconds')
def volt_seconds():
    """half a period of voltage turns the flux from -max to +max"""
    x = np.linspace(-np.pi / 2, 2 * np.pi, 900); f, (a, b) = waves(2, w=8.4, h=2.9); v, p = np.cos(x), np.sin(x); a.plot(x, v, color=BLUE, lw=3.2); m = x <= np.pi / 2; shade(a, x[m], v[m], color=BLUE, alpha=.2); axis(a, '$e$', x=(-2.3, 6.6), y=(-1, 1), color=BLUE); b.plot(x, p, color=GREEN, lw=3.2); axis(b, r'$\Phi$', x=(-2.3, 6.6), y=(-1, 1), color=GREEN)
    a.text(-.12, .2, 'area', ha='right', va='center', color=BLUE); a.text(.08, .2, r'$2N\Phi_{max}$', va='center', color=BLUE, fontsize=15); a.annotate(r'$\hat{e}=N\omega\Phi_{max}$', (0, 1), (1.75, 1.0), va='center', color=BLUE, arrowprops=dict(arrowstyle='-', color=BLUE, lw=1.1)); a.text(3.6, .66, 'rms: $\\hat{e}/\\sqrt{2}$', color=BLUE, ha='center', va='top'); a.plot([-np.pi / 2, 2 * np.pi], [.7071] * 2, color=BLUE, lw=1.2, ls=(0, (4, 4)), zorder=0)
    [q.plot([s * np.pi / 2] * 2, [-1, 1], color=GREY, lw=1.1, ls=(0, (4, 4)), zorder=0) for q in (a, b) for s in (1, -1)]; b.text(-1.65, -1, r'$-\Phi_{max}$', color=GREEN, ha='right', va='center'); b.text(np.pi / 2 + .25, 1.06, r'$+\Phi_{max}$', color=GREEN, va='center'); return f

@fig('EE361/B02_excitation')
def excitation():
    """230 V, 0.5 A, 30 W: loss component and peaked magnetizing component"""
    t = np.linspace(0, 40, 2000); w = 2 * np.pi / 20; v = np.sin(w * t); ph = -np.cos(w * t); Ic = 30 / 230; Im = np.sqrt(.5 ** 2 - Ic ** 2); im = .3 * ph + .7 * ph ** 7; im *= Im / np.sqrt(np.mean(im ** 2)); ic = np.sqrt(2) * Ic * v; print('Ic', Ic, 'Im', Im, 'P', 230 * np.sqrt(2) * np.mean(v * (ic + im)), 'peak im', im.max())
    f, (a, b) = plt.subplots(2, 1, figsize=(8.4, 6.8), sharex=True, gridspec_kw=dict(height_ratios=[1, 1.9], hspace=.16)); nocap(a); nocap(b); a.plot(t, 325 * v, color=BLUE, lw=3); a.set_ylabel('$v$ (V)', color=BLUE); a.set_yticks([-325, 0, 325]); a.set_yticklabels(['\u2212325', '0', '325']); b.plot(t, ic + im, color=RED, lw=3.4, label='$i_e$'); b.plot(t, im, color=PURPLE, lw=2.2, ls=(0, (6, 3)), label='$i_m$'); b.plot(t, ic, color=ORANGE, lw=2.6, label='$i_c$'); [q.axhline(0, color=INK, lw=1.2) for q in (a, b)]
    b.set_ylabel('Current (A)'); b.set_xlabel('Time (ms)'); b.yaxis.set_major_formatter(lambda v, _: f'{v:g}'.replace('-', '\u2212')); b.legend(frameon=False, ncol=3, loc='upper left', bbox_to_anchor=(0, 1.08), fontsize=20); b.set_ylim(-1.35, 1.75); b.set_yticks([-1, 0, 1]); b.set_xlim(0, 40); [q.axvline(x, color=GREY, lw=1.1, ls=(0, (4, 4)), zorder=0) for q in (a, b) for x in (5, 10)]; return f

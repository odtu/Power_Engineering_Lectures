"""EE362/02: energy and torque with two coils, a relay that closes"""
from kit import *
from A06_lib import rot, cond, midarrow, bow, inductor, resistor

def curves(kind):
    """inductances and torque against theta: M = 100 mH cos, L = 250 + 40 cos 2 theta mH for the coil that sees saliency, i1 = 4 A, i2 = 5 A"""
    th = np.linspace(-180, 180, 800); q = np.radians(th); i1, i2, M, L2 = 4, 5, .1, .04; Ts = -i1 * i2 * M * np.sin(q); v = L2 * np.cos(2 * q); z = 0 * q
    L11, L22 = (300 if kind == 'ss' else 250) + 1e3 * (v if kind == 'sr' else z), 200 + 1e3 * (v if kind == 'ss' else z); ir = dict(rr=0, ss=i2, sr=i1)[kind]; Tr = -ir ** 2 * L2 * np.sin(2 * q); T = Ts + Tr; print(kind, 'Trel', ir ** 2 * L2, 'Tmax', T.max(), 'at', th[T.argmax()])
    f, (a, b) = plt.subplots(2, 1, figsize=(8, 6.6), sharex=True, gridspec_kw=dict(hspace=.14))
    for x in (a, b): x.spines[['top', 'right']].set_visible(False); x.grid(color=SOFT); x.set_axisbelow(True); x.axhline(0, color=INK, lw=1.1)
    a.plot(th, L11, color=BLUE); a.plot(th, L22, color=GREEN); a.plot(th, 1e3 * M * np.cos(q), color=PURPLE); a.set_ylabel('Inductance (mH)'); a.set_ylim(-120, 345)
    for y, n, c in ((L11[-1], '$L_{11}$', BLUE), (L22[-1], '$L_{22}$', GREEN), (-100, '$M$', PURPLE)): a.text(184, y, n, color=c, va='center', fontsize=20)
    if ir: b.plot(th, Ts, color=PURPLE, lw=2, ls=(0, (6, 3))); b.plot(th, Tr, color=GREEN if kind == 'ss' else BLUE, lw=2, ls=(0, (6, 3))); b.text(184, .45, '$M$ part', color=PURPLE, va='center', fontsize=16); b.text(184, -.45, 'reluctance\npart', color=GREEN if kind == 'ss' else BLUE, va='center', fontsize=16)
    b.plot(th, T, color=RED, lw=3); b.set_ylabel('$T$ (Nm)', color=RED); b.set_ylim(-3, 3); b.set_xticks(range(-180, 181, 90)); b.set_xticklabels(['\u2212180°', '\u221290°', '0°', '90°', '180°']); b.set_xlabel(r'$\theta$'); b.set_xlim(-180, 180); b.plot(0, 0, 'o', color=INK, ms=8, zorder=5); f.align_ylabels([a, b]); return f
@fig('EE362/B06_curves_rr')
def c1(): return curves('rr')
@fig('EE362/B06_curves_ss')
def c2(): return curves('ss')
@fig('EE362/B06_curves_sr')
def c3(): return curves('sr')

@fig('EE362/B06_two_fluxes')
def two_fluxes():
    """the flux linkage of coil 1 has a part from its own current and a part from the current of coil 2"""
    f, ax = canvas(9.4, 6.4, (-1.9, 9.1), (-.45, 6.7)); solid(ax, [(0, 0), (6.4, 0), (6.4, 5), (0, 5)], [[(1.3, 1.2), (5.1, 1.2), (5.1, 3.8), (1.3, 3.8)]], depth=(.8, .55), z=2)
    coil3d(ax, 0, 1.3, 1.5, 3.5, turns=5, depth=(.8, .55), z=2, lead=1.2); e = coil3d(ax, 5.1, 1.3, 1.5, 3.5, turns=5, depth=(.8, .55), z=2, lead=0, reverse=True)
    for y in (3.5, 1.5): ax.plot([6.42, 7.75], [y, y], color=ORANGE, lw=4, zorder=1.9)
    r = lambda k: [(k, .9), (k, 4.7 - k * .55), (k + .3, 5 - k * .55), (6.1 - k, 5 - k * .55), (6.4 - k, 4.7 - k * .55), (6.4 - k, .3 + k * .55), (6.1 - k, k * .55), (k + .3, k * .55), (k, .3 + k * .55), (k, .9)]
    for k, c, ls in ((.4, RED, '-'), (.9, BLUE, (0, (5, 3)))): p = np.array(r(k)); ax.plot(p[:, 0], p[:, 1], color=c, lw=2.4, ls=ls, zorder=2.15); y = 5 - k * .55; midarrow(ax, (2.7, y), (3.7, y), .5, c, z=2.16)
    t = np.linspace(-1, 1, 60); ax.plot(1.32 + .85 * (1 - t ** 4), 2.5 + 1.25 * t, color=RED, lw=2, zorder=2.15); midarrow(ax, (2.17, 2.7), (2.17, 2.3), .5, RED, z=2.16)
    ax.text(3.35, 2.5, 'leakage', color=RED, ha='center', va='center', zorder=5); midarrow(ax, (-1.1, 3.5), (-.1, 3.5), .5, RED); midarrow(ax, (7.75, 3.5), (6.9, 3.5), .5, BLUE)
    ax.text(-.8, 3.95, '$i_1$', color=RED, ha='center', va='center', fontsize=22); ax.text(7.55, 3.95, '$i_2$', color=BLUE, ha='center', va='center', fontsize=22)
    ax.text(3.6, 6.35, r'$\lambda_1 = L_{11}\,i_1$', color=RED, ha='right', va='center', fontsize=23); ax.text(3.7, 6.35, r'$+\;L_{12}\,i_2$', color=BLUE, ha='left', va='center', fontsize=23); return f

@fig('EE362/B06_two_ramps')
def two_ramps():
    """power into the two terminals when first i1, then i2 is raised: 40 mH, 30 mH, M = 20 mH, 5 A, 4 A"""
    La, Lb, M, I1, I2, T = .040, .030, .020, 5, 4, .010; t = np.linspace(0, .024, 4801); i1 = np.interp(t, [0, T], [0, I1]); i2 = np.interp(t, [T, 2 * T], [0, I2]); d1 = np.where(t < T, I1 / T, 0); d2 = np.where((t >= T) & (t < 2 * T), I2 / T, 0)
    p1, p2 = i1 * (La * d1 + M * d2), i2 * (Lb * d2 + M * d1); tr = lambda y: np.sum((y[1:] + y[:-1]) / 2 * np.diff(t)); print('E1a', tr(np.where(t < T, p1, 0)), 'E1b', tr(np.where(t >= T, p1, 0)), 'E2', tr(p2))
    f, axs = plt.subplots(3, 1, figsize=(8, 7), sharex=True, gridspec_kw=dict(hspace=.2)); n = t * 1e3
    for ax, y, c, nme in ((axs[1], p1, RED, '$p_1$ (W)'), (axs[2], p2, BLUE, '$p_2$ (W)')): ax.plot(n, y, color=c); ax.fill_between(n, 0, y, color=c, alpha=.2, lw=0); ax.set_ylabel(nme, color=c); ax.set_ylim(0, 118)
    axs[0].plot(n, i1, color=RED); axs[0].plot(n, i2, color=BLUE); axs[0].set_ylabel('$i$ (A)'); axs[0].set_ylim(0, 6); axs[0].text(4.2, 3.0, '$i_1$', color=RED, fontsize=20, ha='center'); axs[0].text(14.4, 2.6, '$i_2$', color=BLUE, fontsize=20, ha='center')
    for ax in axs: ax.spines[['top', 'right']].set_visible(False); ax.grid(color=SOFT); ax.set_axisbelow(True)
    axs[1].text(6.9, 24, r'$\frac{1}{2}L_{11}i_1^2$', ha='center', va='center', fontsize=21, color=RED); axs[1].text(15, 20, '$M\\,i_1i_2$', ha='center', va='center', fontsize=20, color=RED); axs[2].text(17.4, 14, r'$\frac{1}{2}L_{22}i_2^2$', ha='center', va='center', fontsize=19, color=BLUE)
    note(axs[1], '$i_1$ constant,\nbut coil 1 takes energy', (15, 40), (17.2, 88), color=RED, fontsize=16); axs[2].set_xlabel('Time (ms)'); axs[2].set_xlim(0, 24); f.align_ylabels(axs); return f

@fig('EE362/B06_energy_split')
def energy_split():
    f, ax = canvas(8, 5, (-.6, 9.6), (-.4, 6.2)); from matplotlib.path import Path; from matplotlib.patches import PathPatch
    def band(y0, y1, c, d):
        P = [(3.2, y0), (4.6, y0), (4.6, y0 + d), (6.2, y0 + d), (6.2, y1 + d), (4.6, y1 + d), (4.6, y1), (3.2, y1), (3.2, y0)]; ax.add_patch(PathPatch(Path(P, [1, 4, 4, 4, 2, 4, 4, 4, 79]), fc=c, ec='none', alpha=.85))
        m = (y0 + y1) / 2 + d; h = (y1 - y0) / 2; ax.add_patch(Polygon([(6.19, m - h - .22), (6.95, m), (6.19, m + h + .22)], fc=c, ec='none', alpha=.85))
    ax.add_patch(Rectangle((0, 1.8), 3.21, 2, fc=BLUE, alpha=.85, lw=0)); band(2.8, 3.8, GREEN, 1.0); band(1.8, 2.8, PURPLE, -1.0)
    ax.text(1.6, 2.8, r'$\mathbf{I}_t\,d\mathbf{L}\,\mathbf{I}$', color='white', ha='center', va='center', fontsize=25); ax.text(1.6, 4.2, 'electrical input', color=BLUE, ha='center', va='center', fontsize=19)
    ax.text(7.15, 4.6, 'motion:', color=GREEN, ha='left', va='center', fontsize=19); ax.text(7.15, 3.95, r'$\frac{1}{2}\,\mathbf{I}_t\,d\mathbf{L}\,\mathbf{I}$', color=GREEN, ha='left', va='center', fontsize=23)
    ax.text(7.15, 1.6, 'field:', color=PURPLE, ha='left', va='center', fontsize=19); ax.text(7.15, .95, r'$\frac{1}{2}\,\mathbf{I}_t\,d\mathbf{L}\,\mathbf{I}$', color=PURPLE, ha='left', va='center', fontsize=23); return f

@fig('EE362/B06_inertia')
def inertia():
    """2 kg, 4 N during 1 s"""
    t = np.linspace(0, 2, 2001); F = np.where((t >= .3) & (t < 1.3), 4., 0); h = t[1] - t[0]; v = np.cumsum(F) / 2 * h; x = np.cumsum(v) * h; print('v', v[-1], 'x', x[-1])
    f, axs = plt.subplots(3, 1, figsize=(7.4, 6.6), sharex=True, gridspec_kw=dict(hspace=.24))
    for ax, y, c, n in zip(axs, (F, v, x), (RED, BLUE, GREEN), ('$F$ (N)', '$v$ (m/s)', '$x$ (m)')): ax.plot(t, y, color=c); ax.set_ylabel(n, color=c); ax.spines[['top', 'right']].set_visible(False); ax.grid(color=SOFT); ax.set_axisbelow(True); ax.set_ylim(0, y.max() * 1.25)
    axs[0].text(1.38, 3.2, 'the force may jump', color=RED); axs[1].text(1.38, .9, 'the velocity cannot', color=BLUE); axs[2].set_xlabel('Time (s)'); axs[2].set_xlim(0, 2); f.align_ylabels(axs); return f

@fig('EE362/B06_actuator')
def actuator():
    """magnet, mass, spring, damper and load: the forces of the equation of motion"""
    f, ax = canvas(9.6, 5.4, (-.3, 11.9), (-1.1, 5.4)); ax.add_patch(Rectangle((-.1, .1), 11.8, -.3, fc=SOFT, ec='none')); ax.plot([-.1, 11.7], [.1, .1], color=INK, lw=1.8); ax.add_patch(Rectangle((-.1, .1), .35, 4.6, fc=SOFT, ec='none')); ax.plot([.25, .25], [.1, 4.7], color=INK, lw=1.8)
    solid(ax, [(4.6, .1), (6.3, .1), (6.3, 3.6), (4.6, 3.6)], depth=(.55, .4), z=3); ax.text(5.45, 1.85, '$M$', ha='center', va='center', fontsize=24, zorder=6)
    solid(ax, [(8.2, .1), (10.8, .1), (10.8, 3.6), (8.2, 3.6), (8.2, 2.6), (9.8, 2.6), (9.8, 1.1), (8.2, 1.1)], depth=(.55, .4), z=2.5); 
    for y in np.linspace(1.35, 2.35, 5): ax.plot([9.8, 10.8], [y, y - .08], color=ORANGE, lw=4, zorder=4, solid_capstyle='round')
    n = 7; x = np.r_[.25, .8, .8 + np.arange(1, 2 * n) * (3.2 / (2 * n)), 4.0, 4.6]; y = np.r_[0, 0, [.28 * (-1) ** k for k in range(2 * n - 1)], 0, 0] + 2.9; ax.plot(x, y, color=INK, lw=2.4, solid_joinstyle='round', zorder=2); ax.text(2.4, 3.6, '$k$', ha='center', va='center', fontsize=22)
    wire(ax, (.25, 1.1), (2.1, 1.1), lw=2.4); ax.plot([3.1, 1.8, 1.8, 3.1], [1.55, 1.55, .65, .65], color=INK, lw=2.4); ax.plot([2.4, 2.4], [.78, 1.42], color=INK, lw=3.4); ax.plot([.25, 1.8], [1.1, 1.1], color=INK, lw=2.4); ax.add_patch(Rectangle((1.84, 1.0), .5, .2, fc='white', ec='none', zorder=2)); wire(ax, (2.4, 1.1), (4.6, 1.1), lw=2.4); ax.text(3.5, 1.5, '$B$', ha='center', va='center', fontsize=22)
    vec(ax, (6.87, 1.8), (8.05, 1.8), '', BLUE, lw=3.2); ax.text(7.42, 2.2, '$f_{mech}$', color=BLUE, ha='center', va='center', fontsize=20, zorder=8); vec(ax, (4.6, 2.05), (3.45, 2.05), '', RED, lw=3); ax.text(3.0, 2.08, '$f_{external}$', color=RED, ha='right', va='center', fontsize=20)
    vec(ax, (5.45, 4.45), (6.9, 4.45), '$x$', off=(14, 0), lw=2); ax.plot([5.45] * 2, [4.25, 4.65], color=INK, lw=1.8); ax.set_ylim(-.3, 5.1); return f

@fig('EE362/B06_relay_closing')
def relay_closing():
    """24 V on a relay: v = R i + d(L i)/dt and M x'' + B x' + k x + F0 = i^2/2 dL/dx, perfectly inelastic stop"""
    from scipy.integrate import solve_ivp
    mu0 = 4e-7 * np.pi; N, A, V, R, g0, gr, m, k, F0, Bv = 2000, 1e-4, 24, 48, 2e-3, .4e-3, .02, 800, 1.5, 1.; c = mu0 * N * N * A / 2; L = lambda x: c / (gr + g0 - x); fm = lambda lam: lam ** 2 / (2 * c)       # f = i^2/2 dL/dx = lam^2 / 2c
    t = np.linspace(0, .04, 80001); h = t[1]; lam = x = v = 0.; o = []
    for q in t:
        i = lam / L(x); o.append((i, x, fm(lam), k * x + F0)); lam += h * (V - R * i); a = (fm(lam) - F0 - k * x - Bv * v) / m
        if x <= 0 and a < 0: v = 0.
        elif x >= g0 and a > 0: v = 0.; x = g0
        else: v += h * a; x = min(max(x + h * v, 0), g0)
    o = np.array(o); i, x, fmg, fs = o.T; k0 = np.argmax(x >= g0 - 1e-9); km = np.argmax(x > 1e-7); s = slice(km, k0); pk = np.argmax(i[:k0]); print('starts', t[km], 'closed', t[k0], 'peak', i[pk], t[pk], 'dip', i[k0], 'L', L(0), L(g0), 'B', mu0 * N * .5 / (2 * gr), 'f end', fmg[-1])
    free = V / R * (1 - np.exp(-t * R / L(0))); f, (a, b, d) = plt.subplots(3, 1, figsize=(8.4, 7.2), sharex=True, gridspec_kw=dict(hspace=.2, height_ratios=[1.25, 1, 1])); n = t * 1e3
    a.plot(n, free, color=GREY, lw=2, ls=(0, (6, 4))); a.plot(n, i, color=RED); a.set_ylabel('$i$ (A)', color=RED); a.set_ylim(0, .64); b.plot(n, x * 1e3, color=GREEN); b.set_ylabel('$x$ (mm)', color=GREEN); b.set_ylim(0, 2.5); d.plot(n, fmg, color=BLUE); d.plot(n, fs, color=GREY, lw=2, ls=(0, (6, 4))); d.set_ylabel('$f$ (N)', color=BLUE); d.set_xlabel('Time (ms)'); d.set_ylim(0, 24); d.set_xlim(0, 40)
    a.text(39.5, .535, 'part held open', color=GREY, ha='right'); note(a, 'closed', (n[k0], i[k0]), (n[k0] + 5.5, .09), color=RED, ha='left'); d.text(39.5, 4.4, 'spring', color=GREY, ha='right'); d.text(12.6, 18, 'magnet', color=BLUE, ha='left')
    for ax in (a, b, d): ax.spines[['top', 'right']].set_visible(False); ax.grid(color=SOFT); ax.set_axisbelow(True); ax.axvspan(n[km], n[k0], color=GREY, alpha=.13, lw=0)
    b.text(n[k0] + .6, .9, 'moving', color=GREY, va='center'); f.align_ylabels([a, b, d]); return f

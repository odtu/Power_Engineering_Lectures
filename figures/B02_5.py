"""Package B02, part 5: EE361/09 practical transformers."""
from B02_lib import *

@fig('EE361/B02_real_losses')
def real_losses():
    f, ax = plot(5.4, 3.7, 'Load', 'Loss', False); x = np.linspace(0, 1.15, 100); ax.fill_between(x, 0, 1, color=PURPLE, alpha=.25, lw=0); ax.fill_between(x, 1, 1 + 2.2 * x ** 2, color=ORANGE, alpha=.35, lw=0); ax.plot(x, 1 + 2.2 * x ** 2, color=INK, lw=2.6); ax.text(.55, .5, 'core', color=PURPLE, ha='center', va='center', fontsize=20); ax.text(.93, 1.75, 'copper', color='#a85a00', ha='center', va='center', fontsize=20); ax.set_xticks([0, .5, 1]); ax.set_xticklabels(['0', '50 %', '100 %']); ax.set_yticks([]); ax.set_xlim(0, 1.15); ax.set_ylim(0, 4); return f
@fig('EE361/B02_real_leakage')
def real_leakage():
    f, ax = canvas(5.4, 3.7, (-1.6, 8.2), (-.5, 6.2)); D = (.7, .45); solid(ax, [(0, 0), (6.4, 0), (6.4, 5), (0, 5)], [[(1.1, 1.1), (5.3, 1.1), (5.3, 3.9), (1.1, 3.9)]], depth=D); ax.plot([.55, 5.85, 5.85, .55, .55], [.55, .55, 4.45, 4.45, .55], color=BLUE, lw=2.4, ls=(0, (6, 3)), zorder=2.15); tip(ax, (3.2, 4.45), (1, 0), BLUE, 20)
    coil3d(ax, 0, 1.1, 1.4, 3.6, 5, D, lead=0, lw=3.4); coil3d(ax, 5.3, 1.1, 1.4, 3.6, 5, D, lead=0, lw=3.4)
    oval(ax, (.3, 2.5), 1.5, 1.75, 95, 265, PURPLE, 3, (180,), z=6); oval(ax, (6.7, 2.85), 1.35, 1.75, -85, 85, PURPLE, 3, (0,), rev=True, z=1); ax.set_xlim(-1.5, 8.4); return f
@fig('EE361/B02_real_current')
def real_current():
    f, ax = plt.subplots(figsize=(5.4, 3.7)); t = np.linspace(0, 4 * np.pi, 900); bare(ax); ax.plot(t, .9 * np.sin(t), color=BLUE, lw=2.6); p = -np.cos(t); ax.plot(t, .75 * (.3 * p + .7 * p ** 7), color=RED, lw=3); axis(ax, '', '$t$', y=(-.95, .95)); ax.text(2.0, 1.0, '$v$', color=BLUE, fontsize=21); ax.text(3.75, .62, '$i_m$', color=RED, fontsize=21); return f
@fig('EE361/B02_real_hysteresis')
def real_hysteresis():
    f, ax = plt.subplots(figsize=(5.4, 3.7)); bare(ax); H = np.linspace(-1, 1, 900); g = lambda h: np.tanh((h - .22) / .36); e = (-g(-1) - g(1)) / 2; up = g(H) + e; dn = -up[::-1]; ax.fill(np.r_[H, H[::-1]], np.r_[up, dn[::-1]], color=PURPLE, alpha=.25, lw=0); ax.plot(H, up, color=PURPLE, lw=3); ax.plot(H, dn, color=PURPLE, lw=3); s = dict(arrowstyle='-|>', color=INK, lw=1.4, mutation_scale=15, shrinkA=0, shrinkB=0); ax.annotate('', (1.3, 0), (-1.2, 0), arrowprops=s); ax.annotate('', (0, 1.35), (0, -1.15), arrowprops=s); ax.text(1.2, -.27, '$H$', fontsize=20, ha='center'); ax.text(.06, 1.17, '$B$', fontsize=20); ax.set_xlim(-1.3, 1.4); ax.set_ylim(-1.2, 1.4); return f

@fig('EE361/B02_window_copper')
def window_copper():
    """same copper area: 100 thin turns, 10 thick turns"""
    f, ax = canvas(8, 6.6, (-1.6, 10), (-1.6, 8)); r = .3; R = r * np.sqrt(10)
    [ax.add_patch(Circle((.45 + .66 * i, .45 + .66 * j), r, fc=ORANGE, ec=INK, lw=.9)) for i in range(5) for j in range(10)]; [ax.add_patch(Circle((5.9 + 1.95 * i, 1.05 + 1.94 * j), R, fc=ORANGE, ec=INK, lw=1.3)) for i, j in ((0, 0), (0, 1), (0, 2), (1, 0), (1, 1))]
    ax.text(1.77, 7.35, 'Primary: 50 turns', ha='center', va='center', fontsize=19); ax.text(6.9, 7.35, 'Secondary: 5 turns', ha='center', va='center', fontsize=19); ax.text(1.77, -.65, 'long and thin', ha='center', va='center', color=RED, fontsize=19); ax.text(6.9, -.65, 'short and thick', ha='center', va='center', color=RED, fontsize=19); return f

def leak_case(kind):
    q = 1e-3; x = np.arange(-90, 246, 1.) * q; y = np.arange(-70, 251, 1.) * q; X, Y = np.meshgrid(centres(x), centres(y)); W, H, c = 156 * q, 180 * q, 40 * q
    iron = (X > 0) & (X < W) & (Y > 0) & (Y < H) & ~((X > c) & (X < W - c) & (Y > c) & (Y < H - c)); h = (Y > c + 8 * q) & (Y < H - c - 8 * q); J = np.zeros(X.shape); F = 1000.; t = 14 * q; S = F / (t * 84 * q); B = []
    def coil(x0, s, col):
        nonlocal J
        J = J + np.where(h & (X > x0) & (X < x0 + t), s * S, 0); B.append((x0, t, col))
    if kind == 'limbs':                                               # both coils drive flux up: around the core they oppose each other, as in a loaded transformer
        coil(-3 * q - t, 1, ORANGE); coil(c + 3 * q, -1, ORANGE); coil(W - c - 3 * q - t, 1, RED); coil(W + 3 * q, -1, RED);
    else:
        coil(-3 * q - t, 1, ORANGE); coil(c + 3 * q, -1, ORANGE); coil(-3 * q - 2 * t - 4 * q, -1, RED); coil(c + 3 * q + t + 4 * q, 1, RED)
    A = solve2d(x, y, np.where(iron, 4000., 1.), J); hx, hy = np.diff(x), np.diff(y); Ac = (A[1:, 1:] + A[:-1, 1:] + A[1:, :-1] + A[:-1, :-1]) / 4; E = np.sum(Ac * J * hx[None] * hy[:, None]) / 2; return x, y, A, B, (W, H, c, 84 * q), E, 2 * E / F ** 2
@fig('EE361/B02_leakage_arrangement')
def leakage_arrangement():
    f, axs = plt.subplots(1, 2, figsize=(12.6, 6.4), gridspec_kw=dict(wspace=.03)); R = {k: leak_case(k) for k in ('limbs', 'concentric')}; g = R['limbs'][6] / R['concentric'][6]; print('leakage per N^2 and metre', R['limbs'][6], R['concentric'][6], 'ratio', g, 'formula window side', MU0 / .084 * (4 + 28 / 3) * 1e-3, 'x2 sides', 2 * MU0 / .084 * (4 + 28 / 3) * 1e-3)
    st = (R['limbs'][2].max() - R['limbs'][2].min()) / 22
    for ax, k, t in zip(axs, R, ('One winding on each limb', 'Both windings on one limb')):
        x, y, A, B, (W, H, c, h), E, L = R[k]; s = 1e3; ax.set_aspect('equal'); ax.axis('off'); W, H, c, h = W * s, H * s, c * s, h * s; ax.add_patch(Polygon([(0, 0), (W, 0), (W, H), (0, H)], fc=STEEL, ec=INK, lw=1.6)); ax.add_patch(Polygon([(c, c), (W - c, c), (W - c, H - c), (c, H - c)], fc='white', ec=INK, lw=1.6))
        for x0, b, col in B: ax.add_patch(Rectangle((x0 * s, c + 8), b * s, h, fc=col, alpha=.45, ec=INK, lw=1.2, zorder=2))
        ax.contour(x * s, y * s, A, levels=st * (np.arange(-14, 14) + .5), colors=[BLUE], linewidths=1.7, linestyles='solid', zorder=3); ax.set_xlim(-60, 216); ax.set_ylim(-52, 206); ax.set_title(t, fontsize=20, fontweight='bold'); ax.text(W / 2, -41, 'leakage 100 %' if k == 'limbs' else f'leakage {100 / g:.0f} %', ha='center', va='center', color=RED, fontsize=21, bbox=dict(fc='white', ec='none', pad=3), zorder=6)
    return f

@fig('EE361/B02_leakage_field')
def leakage_field():
    """window with two windings and the field between them"""
    f, ax = canvas(8.4, 7.4, (-1.5, 9.8), (-4.6, 5.6)); b1, s, b2 = 2.6, 1.1, 2.6; x0 = 1.4; ax.add_patch(Rectangle((-.6, 0), 1.6, 5, fc=STEEL, ec=INK, lw=1.8)); ax.text(.2, 2.5, 'core', ha='center', va='center', rotation=90); X = [x0, x0 + b1, x0 + b1 + s, x0 + b1 + s + b2]
    for a, w, c, n, k in ((X[0], b1, ORANGE, '$N_1 I_1$', out), (X[2], b2, RED, '$N_2 I_2$', into)):
        ax.add_patch(Rectangle((a, .3), w, 4.4, fc=c, alpha=.25, ec=INK, lw=1.6)); [k(ax, a + w * u, .3 + 4.4 * v, .2, INK) for u in (.2, .8) for v in (.12, .37, .63, .88)]; ax.text(a + w / 2, 2.5, n, ha='center', va='center', fontsize=21, color='#a85a00' if c == ORANGE else RED)
    for u in (.3, .7): ax.annotate('', (X[1] + s * u, 4.6), (X[1] + s * u, .4), arrowprops=dict(arrowstyle='-|>', color=BLUE, lw=2.2, mutation_scale=17, shrinkA=0, shrinkB=0))
    ax.annotate('', (9.1, 4.7), (9.1, .3), arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=1.2, mutation_scale=12, shrinkA=0, shrinkB=0)); ax.text(9.3, 2.5, '$h$', va='center', fontsize=21)
    [ax.annotate('', (q, 5.05), (p, 5.05), arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=1.2, mutation_scale=11, shrinkA=0, shrinkB=0)) for p, q in zip(X[:-1], X[1:])]; [ax.text((p + q) / 2, 5.35, n, ha='center', va='center', fontsize=20) for p, q, n in zip(X[:-1], X[1:], ('$b_1$', '$s$', '$b_2$'))]
    z, m = -3.7, 2.6; ax.plot([1, 9.4], [z, z], color=INK, lw=1.4); P = [(X[0], z), (X[1], z + m), (X[2], z + m), (X[3], z)]; ax.add_patch(Polygon(P, fc=BLUE, alpha=.16, ec='none')); ax.plot(*np.array(P).T, color=BLUE, lw=3); [ax.plot([v, v], [z, .3], color=GREY, lw=1.1, ls=(0, (4, 4)), zorder=0) for v in X]; ax.text(X[0] + 1.15, z + m * .72, '$H$', color=BLUE, fontsize=22, ha='right', va='center'); ax.text(X[2] + .75, z + m * .97, r'$\hat{H}=\dfrac{N_1I_1}{h}$', color=BLUE, va='center', fontsize=20, bbox=dict(fc='white', ec='none', pad=1)) ; ax.text(9.5, z - .1, '$x$', va='top', fontsize=20); return f

@fig('EE361/B02_excitation_phasor')
def excitation_phasor():
    d = circuit(fontsize=20); open_term(d, (0, 3)); open_term(d, (0, 0)); d += (a := elm.Line().at((0, 3)).to((2.4, 3))); d += current(a, '$I_e$ = 0.40 A', start=False); d += elm.Line().at((2.4, 3)).to((6, 3)); d += elm.Line().at((0, 0)).to((6, 0)); d += (r := elm.Resistor().endpoints((3.2, 3), (3.2, 0)).label('$R_c$', loc='bottom')); d += (l := elm.Inductor2(loops=4).endpoints((6, 3), (6, 0)).label('$X_m$', loc='bottom')); d += current(r, '$I_c$', ORANGE); d += current(l, '$I_m$', PURPLE); pm(d, (0, 2.5), (0, .5), '230 V'); return d
@fig('EE361/B02_excitation_triangle')
def excitation_triangle():
    f, ax = canvas(5.4, 4.6, (-.6, 6.2), (-5.3, 1.0)); k = 11.5; c, m = .1 * k, np.sqrt(.4 ** 2 - .1 ** 2) * k; vec(ax, (0, 0), (5.6, 0), '$V$', BLUE, off=(-4, 16)); vec(ax, (0, 0), (c, 0), '', ORANGE, lw=4); vec(ax, (0, 0), (0, -m), '', PURPLE, lw=4); vec(ax, (0, 0), (c, -m), '', RED, lw=3.4); ax.plot([c, c, 0], [0, -m, -m], color=GREY, lw=1.2, ls=(0, (4, 4))); ax.texts[-1].set_fontsize(21)
    ax.text(c * .5, .4, '$I_c$ = 0.10 A', color=ORANGE, ha='center', va='center') ; ax.text(-.15, -m / 2, '$I_m$', color=PURPLE, ha='right', va='center', fontsize=20); ax.text(c + .15, -m * .62, '$I_e$ = 0.40 A', color=RED, va='center'); ax.text(c + .15, -m, '$I_m$ = 0.39 A', color=PURPLE, va='center'); return f

def inrush_solve(theta, B0, T=.4, R=1.5, Lair=2.3e-3, dt=1e-5):
    """230 V, 50 Hz, 300 turns, 25 cm2, 0.5 m; switched at the phase theta with the residual flux density B0"""
    N, A, l = 300, 2.5e-3, .5; I = np.r_[-np.logspace(3.3, -4, 3000), 0, np.logspace(-4, 3.3, 3000)]; LAM = N * A * bsat(N * I / l) + Lair * I; cur = lambda q: np.interp(q, LAM, I); t = np.arange(0, T, dt); v = 230 * np.sqrt(2) * np.sin(2 * np.pi * 50 * t + theta); q = np.empty_like(t); q[0] = N * A * B0
    for k in range(len(t) - 1): a = v[k] - R * cur(q[k]); b = v[k + 1] - R * cur(q[k] + dt * a); q[k + 1] = q[k] + dt * (a + b) / 2
    return t, v, q / (N * A), cur(q)
@fig('EE361/B02_inrush')
def inrush():
    f, (a, b) = plt.subplots(2, 1, figsize=(8.6, 7), sharex=True, gridspec_kw=dict(hspace=.16, height_ratios=[1, 1.25])); nocap(a); nocap(b)
    t, v, B, i = inrush_solve(0, .6); _, _, B2, i2 = inrush_solve(np.pi / 2, 0); k = t < .1; w = 2 * np.pi * 50; Bm = 230 * np.sqrt(2) / w / 300 / 2.5e-3; print('Bm', Bm, 'ideal peak', 2 * Bm + .6, 'peak B', B.max(), 'peak i', i.max(), 'after .1 s', i[(t > .08) & (t < .1)].max(), 'after .4', i[t > .38].max(), 'good', abs(i2).max(), 'no residual', inrush_solve(0, 0)[3].max(), inrush_solve(0, 0)[2].max())
    a.plot(t[k] * 1e3, B2[k], color=GREEN, lw=2.6); a.plot(t[k] * 1e3, B[k], color=RED, lw=3); a.set_ylabel(r'$\Phi/A$ (T)'); a.axhspan(1.6, 3.2, color=ORANGE, alpha=.14, lw=0); a.text(99, 2.55, 'saturated', color='#a85a00', ha='right', va='center'); a.set_ylim(-1.8, 2.8); a.set_yticks([-1, 0, 1, 2]); a.axhline(0, color=INK, lw=1.1); a.yaxis.set_major_formatter(lambda v, _: f'{v:g}'.replace('-', '\u2212'))
    b.plot(t[k] * 1e3, i[k], color=RED, lw=3); b.plot(t[k] * 1e3, i2[k], color=GREEN, lw=2.6); b.set_ylabel('Current (A)'); b.set_xlabel('Time after switching on (ms)'); b.set_xlim(0, 100); m = np.argmax(i); b.annotate(f'{i[m]:.0f} A', (t[m] * 1e3, i[m]), (12, -2), textcoords='offset points', color=RED, va='center', fontsize=20); b.text(97, i.max() * .72, 'switched at $v=0$, residual 0.6 T', color=RED, ha='right', va='center', fontsize=16); b.text(97, i.max() * .58, 'switched at the peak of $v$', color=GREEN, ha='right', va='center', fontsize=16); b.set_ylim(-8, i.max() * 1.12); return f

def _eq(kind):
    f, ax = canvas(5.2, 1.75, (0, 10.4), (0, 3.5)); L = lambda *p: wire(ax, *p, lw=2.6); B = lambda x, y, w, h, t, c=INK: box(ax, x, y, w, h, t, c, fontsize=21, lw=2.4)
    L((.3, .4), (10.1, .4)); [ax.plot(x, y, 'o', mfc='white', mec=INK, ms=8, mew=2, zorder=5) for x in (.3, 10.1) for y in (.4, 2.8)]; L((.45, 2.8), (9.95, 2.8))
    if kind == 'exact': X = [(1.3, '$Z_1$', 1.9), (7.2, "$Z_2'$", 1.9)]; b = 5.2
    elif kind == 'moved': X = [(5, r'$R_{eq}+jX_{eq}$', 4)]; b = 2.4
    elif kind == 'series': X = [(5, r'$R_{eq}+jX_{eq}$', 4)]; b = None
    else: X = [(5.8, r'$jX_{eq}$', 2.4)]; b = None
    [B(x, 2.25, w, 1.1, t) for x, t, w in X]
    if b: L((b, .4), (b, 2.8)); B(b - 1.15, .95, 2.3, 1.05, r'$R_c\,||\,X_m$', PURPLE)
    return f
@fig('EE361/B02_eq_exact')
def eq1(): return _eq('exact')
@fig('EE361/B02_eq_moved')
def eq2(): return _eq('moved')
@fig('EE361/B02_eq_series')
def eq3(): return _eq('series')
@fig('EE361/B02_eq_x')
def eq4(): return _eq('x')

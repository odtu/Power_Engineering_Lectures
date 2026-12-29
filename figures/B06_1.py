"""EE362/01: energy, force, a relay with saturation, mechanical side"""
from kit import *
from A06_lib import rot, arcarrow, cond, midarrow
MU0 = 4e-7 * np.pi
steel_H = lambda B: 100 * B + 20 * B ** 9               # A/m, a typical electrical steel with its knee near 1.5 T

@fig('EE362/B06_energy_density')
def energy_density():
    """energy per volume of steel and air at the same flux density"""
    f, axs = plt.subplots(1, 2, figsize=(9.4, 5.6), sharey=True, gridspec_kw=dict(wspace=.22)); B = np.linspace(0, 1.72, 400); q = np.linspace(0, 1.5, 300)
    for ax, H, s, u, n in ((axs[0], steel_H, 1, 'A/m', 'Steel'), (axs[1], lambda b: b / MU0, 1e-6, 'MA/m', 'Air')):
        w = np.trapezoid(H(q), q) if hasattr(np, 'trapezoid') else np.trapz(H(q), q); print(n, 'W/V', w, 'H', H(1.5))
        ax.spines[['top', 'right']].set_visible(False); ax.grid(color=SOFT); ax.set_axisbelow(True); ax.fill_betweenx(q, 0, H(q) * s, color=ORANGE, alpha=.3, lw=0); ax.plot(H(B) * s, B, color=BLUE); ax.set_title(n, fontsize=20, fontweight='bold', pad=12)
        ax.plot([0, H(1.5) * s], [1.5, 1.5], color=GREY, lw=1.2, ls=(0, (5, 4))); ax.plot(H(1.5) * s, 1.5, 'o', color=BLUE, ms=8); ax.set_xlabel(f'$H$ ({u})'); ax.set_xlim(0); ax.set_ylim(0, 1.75)
        t = f'{w:.0f} J/m³' if w < 1e4 else f'{w / 1e3:.0f} kJ/m³'
        if n == 'Air': ax.text(.36, 1.12, t, color='#9a4f00', ha='center', fontsize=20, fontweight='bold')
        else: ax.set_xlim(0, 2400); note(ax, t, (150, 1.27), (1250, .75), color='#9a4f00', fontsize=20, fontweight='bold')
    axs[0].set_ylabel('$B$ (T)'); return f

@fig('EE362/B06_linear_energy')
def linear_energy():
    f, ax = plt.subplots(figsize=(7.4, 5.8)); ax.axis('off'); ax.add_patch(Polygon([(0, 0), (4, 3), (0, 3)], fc='#bfcfe8', ec='none')); ax.add_patch(Polygon([(0, 0), (4, 3), (4, 0)], fc='#f7d9b0', ec='none')); ax.plot([0, 4, 4], [3, 3, 0], color=INK, lw=1.4)
    ax.plot([0, 4.8], [0, 3.6], color=INK, lw=3); axis(ax, r'$\lambda$', '$i$', x=(0, 5.1), y=(0, 3.7)); ax.text(5.0, 3.72, r'$\lambda=Li$', ha='center', va='bottom', fontsize=20); ax.plot(4, 3, 'o', color=INK, ms=8)
    ax.text(1.32, 2.3, 'energy\n' + r'$\frac{\lambda^2}{2L}$', color=BLUE, ha='center', va='center', fontsize=22); ax.text(2.72, .72, 'coenergy  ' + r'$\frac{1}{2}Li^2$', color='#9a4f00', ha='center', va='center', fontsize=21)
    ax.text(-.12, 3, r'$\lambda_0$', ha='right', va='center', fontsize=20); ax.text(4, -.1, '$I_0$', ha='center', va='top', fontsize=20); ax.set_xlim(-.45, 5.6); ax.set_ylim(-.4, 4.4); return f

def move(kind):
    """two positions of the moving part in the flux linkage - current plane"""
    f, ax = plt.subplots(figsize=(7.4, 5.8)); ax.axis('off'); a, b = .5, .8; i0, l0 = 5.2, 2.8
    ax.plot([0, 6.1], [0, a * 6.1], color=GREY, lw=2.6); ax.plot([0, 5.25], [0, b * 5.25], color=INK, lw=2.6); axis(ax, r'$\lambda$', '$i$', x=(0, 6.3), y=(0, 4.3))
    ax.text(6.15, a * 6.1 + .04, '$x$', color=GREY, fontsize=21, ha='left', va='center'); ax.text(5.2, b * 5.25 + .08, '$x+dx$', fontsize=21, ha='center', va='bottom')
    if kind == 'flux':
        A, B = (l0 / a, l0), (l0 / b, l0); ax.add_patch(Polygon([(0, 0), A, B], fc='#b9dcbc', ec='none', zorder=0)); ax.plot([0, A[0]], [l0, l0], color=BLUE, lw=1.4, ls=(0, (5, 4))); ax.text(-.12, l0, r'$\lambda$', color=BLUE, ha='right', va='center', fontsize=21)
        note(ax, '$f\\,dx$\ntaken from the field', (3.3, 2.2), (4.6, .95), color=GREEN, fontsize=20); vec(ax, A, (B[0] + .12, B[1]), color=GREEN)
    else:
        i0 = 4.2; A, B = (i0, a * i0), (i0, b * i0); ax.add_patch(Polygon([(0, 0), A, B], fc='#b9dcbc', ec='none', zorder=0)); ax.plot([i0, i0], [0, a * i0], color=RED, lw=1.4, ls=(0, (5, 4))); ax.text(i0, -.1, '$i$', color=RED, ha='center', va='top', fontsize=21)
        for q, n in ((A, r'$L\,i$'), (B, r'$(L+dL)\,i$')): ax.plot([0, i0], [q[1]] * 2, color=GREY, lw=1.1, ls=(0, (4, 4)), zorder=0); ax.text(-.12, q[1], n, ha='right', va='center', fontsize=18)
        note(ax, '$f\\,dx=\\frac{1}{2}i^2\\,dL$', (3.6, 2.35), (5.6, 1.35), color=GREEN, fontsize=21); vec(ax, A, (B[0], B[1] - .1), color=GREEN)
    for q in (A, B): ax.plot(*q, 'o', color=INK, ms=8, zorder=5)
    ax.set_xlim(-.4 if kind == 'flux' else -1.5, 7.1); ax.set_ylim(-.45, 5.0); return f
@fig('EE362/B06_move_flux')
def move_flux(): return move('flux')
@fig('EE362/B06_move_current')
def move_current(): return move('current')

@fig('EE362/B06_relay_force')
def relay_force():
    """force of the double-gap relay: N = 500, 1 A, 4 cm2, 0.2 m of steel; exact solution of H_fe l + 2 g B / mu0 = N i"""
    from scipy.optimize import brentq
    N, i, A, l = 500, 1.0, 4e-4, .2; g = np.linspace(.02e-3, 2e-3, 400); B0 = MU0 * N * i / (2 * g); B = np.array([brentq(lambda b: steel_H(b) * l + 2 * x * b / MU0 - N * i, 0, 4) for x in g]); F = lambda b: b * b * A / MU0
    f, ax = plot(8, 5.6, 'Air gap $g$ (mm)', 'Force $f$ (N)'); ax.plot(g * 1e3, F(B0), color=GREY, lw=2.2, ls=(0, (6, 4))); ax.plot(g * 1e3, F(B), color=RED, lw=3.2); ax.set_yscale('log'); ax.set_ylim(5, 2e4); ax.set_xlim(0, 2)
    ax.set_yticks([10, 100, 1000, 10000]); ax.set_yticklabels(['10', '100', '1000', '10 000']); ax.minorticks_off(); k = np.argmin(abs(g - 1e-3)); print('1 mm', B0[k], B[k], F(B0[k]), F(B[k]), ' 0.1 mm', *[np.interp(1e-4, g, z) for z in (B0, B, F(B0), F(B))], ' 0.02 mm', B0[0], B[0], F(B[0]))
    ax.plot(1, F(B0[k]), 'o', color=INK, ms=8, zorder=5); ax.annotate('1 mm: 31 N', (1, F(B0[k])), (12, 14), textcoords='offset points'); note(ax, 'ideal iron: $1/g^2$', (.115, 2400), (.62, 5500), color=GREY); note(ax, 'steel saturates:\n$B$ stays below 1.7 T', (.05, F(np.interp(5e-5, g, B))), (.72, 700), color=RED); return f

@fig('EE362/B06_hoist')
def hoist():
    """one power, two pairs of variables: drum with a rope"""
    f, ax = canvas(8, 6.4, (-.6, 8.6), (-2.6, 4.7)); from matplotlib.patches import Ellipse
    ax.add_patch(Rectangle((.0, 2.52), 1.5, .36, fc=STEEL_SIDE, ec=INK, lw=1.6, zorder=1)); cylinder(ax, 1.5, 5.0, 2.7, 1.25, squash=.3, z=2); cylinder(ax, 5.0, 6.5, 2.7, .18, squash=.35, fc=STEEL_SIDE, z=3)
    for x in np.linspace(2.0, 3.35, 5): t = np.linspace(-np.pi / 2, np.pi / 2, 40); ax.plot(x + .375 * np.cos(t), 2.7 + 1.25 * np.sin(t), color=ORANGE, lw=4, zorder=2.6)
    X = 3.35 + .375 + .08; ax.plot([X, X], [2.7, -.6], color=ORANGE, lw=4, zorder=2.7)
    solid(ax, [(X - .75, -1.9), (X + .55, -1.9), (X + .55, -.75), (X - .75, -.75)], depth=(.4, .28), z=2); ax.text(X - .1, -1.33, '100 kg', ha='center', va='center', fontsize=17, zorder=5); vec(ax, (X + 1.35, -1.8), (X + 1.35, -.6), '$v$ = 1 m/s', BLUE, off=(52, -18)); vec(ax, (X, .35), (X, 1.15), '', RED); ax.text(X + .25, .75, '$F$ = 981 N', color=RED, va='center')
    ax.annotate('', (5.0, 3.95), (5.0, 2.7), arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=1.3, mutation_scale=12, shrinkA=0, shrinkB=0), zorder=6); ax.text(5.55, 3.75, '$r$ = 0.2 m', va='center', zorder=6)
    t = np.linspace(-2.2, 2.0, 60); ax.plot(6.75 + .22 * np.cos(t), 2.7 + .62 * np.sin(t), color=BLUE, lw=2.4, zorder=6); ax.annotate('', (6.75 + .22 * np.cos(2.0) - .06, 2.7 + .62 * np.sin(2.0)), (6.75 + .22 * np.cos(1.7), 2.7 + .62 * np.sin(1.7)), arrowprops=dict(arrowstyle='-|>', color=BLUE, lw=2.4, mutation_scale=18), zorder=6)
    ax.text(7.15, 2.95, r'$\omega$ = 5 rad/s', color=BLUE, va='center'); ax.text(7.15, 2.35, '$T$ = 196 Nm', color=RED, va='center'); ax.set_xlim(-.2, 9.3); return f

@fig('EE362/B06_run_up')
def run_up():
    """J = 0.1 kgm2, 20 Nm motor torque against a load of 5 Nm until 150 rad/s"""
    J, w1, Te, TL = .1, 150., 20., 5.; t1 = J * w1 / (Te - TL); t = np.linspace(0, 1.6, 2000); w = np.minimum((Te - TL) / J * t, w1); T = np.where(t < t1, Te, TL); print('t1', t1, 'energy', .5 * J * w1 ** 2)
    f, axs = plt.subplots(3, 1, figsize=(7.4, 6.8), sharex=True, gridspec_kw=dict(hspace=.22))
    for ax, y, c, n in ((axs[0], T, RED, '$T$ (Nm)'), (axs[1], w, BLUE, r'$\omega$ (rad/s)'), (axs[2], T * w / 1e3, ORANGE, '$P$ (kW)')): ax.plot(t, y, color=c); ax.set_ylabel(n, color=c); ax.spines[['top', 'right']].set_visible(False); ax.grid(color=SOFT); ax.set_axisbelow(True); ax.set_ylim(0, y.max() * 1.18)
    a, b, p = axs; a.fill_between(t, TL, T, where=t < t1, color=RED, alpha=.16, lw=0); a.axhline(TL, color=GREY, lw=1.6, ls=(0, (5, 4))); a.text(.5, 12.5, r'$T_e-T_L=J\,\frac{d\omega}{dt}$', ha='center', va='center', fontsize=20); a.text(1.58, 6.2, '$T_L$', ha='right', color=GREY); a.text(1.02, 20.2, '$T_e$', color=RED, va='center'); a.set_ylim(0, 25)
    p.fill_between(t, TL * w / 1e3, T * w / 1e3, where=t < t1, color=ORANGE, alpha=.3, lw=0); p.text(.72, 1.05, r'$\frac{1}{2}J\omega^2$', color='#9a4f00', ha='center', va='center', fontsize=20); p.set_xlabel('Time (s)'); p.set_xlim(0, 1.6); f.align_ylabels(axs); return f

@fig('EE362/B06_reluctance_curves')
def reluctance_curves():
    """L = L0 + L2 cos 2 theta with 60 mH and 20 mH, i = 5 A"""
    f = plt.figure(figsize=(8, 7)); th = np.linspace(-90, 180, 600); q = np.radians(th); L = 60 + 20 * np.cos(2 * q); T = -25 * .020 * np.sin(2 * q); print('T max', T.max())
    a, b = f.add_axes([.12, .47, .85, .27]), f.add_axes([.12, .08, .85, .30])
    for ax, y, c, n in ((a, L, BLUE, '$L$ (mH)'), (b, T, RED, '$T$ (Nm)')): ax.plot(th, y, color=c); ax.set_ylabel(n, color=c); ax.spines[['top', 'right']].set_visible(False); ax.grid(color=SOFT); ax.set_axisbelow(True); ax.set_xlim(-90, 180); ax.set_xticks(range(-90, 181, 45))
    a.set_xticklabels([]); a.set_ylim(30, 88); b.set_ylim(-.62, .62); b.set_xticklabels([f'{k}°'.replace('-', '\u2212') for k in range(-90, 181, 45)]); b.set_xlabel(r'$\theta$'); b.axhline(0, color=INK, lw=1.2); f.align_ylabels([a, b])
    for x, m in ((0, 'stable'), (180, ''), (-90, ''), (90, 'unstable')): b.plot(x, 0, 'o', color=GREEN if x % 180 == 0 else 'white', mec=GREEN if x % 180 == 0 else RED, mew=2, ms=10, zorder=5, clip_on=False); b.text(x + 5, .1 if x == 0 else -.17, m, color=GREEN if x == 0 else RED, ha='left', fontsize=16)
    for x in (-90, -45, 0, 45, 90, 135, 180):                  # rotor position above the curves: stator axis horizontal
        c = f.add_axes([.12 + .85 * (x + 90) / 270 - .055, .79, .11, .13]); c.set_xlim(-1.7, 1.7); c.set_ylim(-1.7, 1.7); c.set_aspect('equal'); c.axis('off')
        for s in (1, -1): c.add_patch(Polygon([(s * 1.65, -.45), (s * 1.0, -.45), (s * .93, 0), (s * 1.0, .45), (s * 1.65, .45)], fc=STEEL, ec=INK, lw=1.3))
        c.add_patch(Polygon(rot([(-.82, -.3), (.82, -.3), (.87, 0), (.82, .3), (-.82, .3), (-.87, 0)], x), fc=STEEL_SIDE, ec=INK, lw=1.3)); c.add_patch(Circle((0, 0), .07, fc=INK))
    return f

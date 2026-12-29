"""Package B02, part 1: EE361/05 magnetic circuits 2."""
from B02_lib import *

W0, WIN, GAP = 50e-3, 75e-3, 10e-3                                   # limb, window, gap of the core of the lecture (gap longer, to be seen)
def ccore(g):
    q = 1e-3; x = np.arange(-120, 296, 1.) * q; y = np.arange(-120, 296, 1.) * q; X, Y = np.meshgrid(centres(x), centres(y)); S = 2 * W0 + WIN
    iron = (X > 0) & (X < S) & (Y > 0) & (Y < S) & ~((X > W0) & (X < W0 + WIN) & (Y > W0) & (Y < W0 + WIN)); iron &= ~((X > W0 + WIN) & (abs(Y - S / 2) < g / 2))
    c = (Y > W0 + 8 * q) & (Y < W0 + WIN - 8 * q); a, b = c & (X > -10 * q) & (X < -2 * q), c & (X > W0 + 2 * q) & (X < W0 + 10 * q); F = 50.; area = 8 * q * (WIN - 16 * q)
    return x, y, solve2d(x, y, np.where(iron, 4000., 1.), np.where(a, F / area, 0) - np.where(b, F / area, 0)), S

@fig('EE361/B02_assumptions')
def assumptions():
    """the assumed flux against the solved field of a gapped core"""
    A3 = ccore(3e-3); v = A3[2]; J = np.argmin(abs(A3[1] - A3[3] / 2)); I = lambda q: np.argmin(abs(A3[0] - q)); print('3 mm: gap face / coil limb', (v[J, I(W0 + WIN)] - v[J, I(A3[3])]) / (v[J, I(W0)] - v[J, I(0)]))
    x, y, A, S = ccore(GAP); f, axs = plt.subplots(1, 2, figsize=(13.2, 5.6), gridspec_kw=dict(wspace=.03, width_ratios=[202, 288])); s = 1e3
    i = lambda v: np.argmin(abs(x - v)); j = np.argmin(abs(y - S / 2)); fl = lambda a, b, r=j: A[r, i(a)] - A[r, i(b)]; pc, pg = abs(fl(0, W0)), abs(fl(W0 + WIN, S)); print('flux coil limb', pc, 'gap face', pg, 'ratio', pg / pc, 'ideal', 50 / ((4 * (W0 + WIN) - GAP) / (4000 * MU0 * W0) + GAP / (MU0 * W0)))
    for k, ax in enumerate(axs):
        ax.set_aspect('equal'); ax.axis('off'); c = W0 * s; w = WIN * s; T = S * s; gx = (T - GAP * s) / 2
        P = [(0, 0), (T, 0), (T, gx), (T - c, gx), (T - c, c), (c, c), (c, c + w), (T - c, c + w), (T - c, T - gx), (T, T - gx), (T, T), (0, T)]; ax.add_patch(Polygon(P, fc=STEEL, ec=INK, lw=1.8, zorder=1))
        for q in (-10, c + 2): ax.add_patch(Rectangle((q, c + 8), 8, w - 16, fc='#f6d9b0', ec=ORANGE, lw=1.6, zorder=1))
        if k == 0:
            for d in np.linspace(5, 45, 5): ax.plot([d, T - d, T - d, d, d], [d, d, T - d, T - d, d], color=BLUE, lw=1.7, zorder=2)
            for d in (5, 25, 45): tip(ax, (75, T - d), (1, 0), BLUE, 13); tip(ax, (100, d), (-1, 0), BLUE, 13)
            ax.set_title('Assumed', fontweight='bold', fontsize=20)
        else:
            A0 = abs(A).max(); lo, hi = A.min(), A.max(); st = (hi - lo) / 11; ax.contour(x * s, y * s, A, levels=np.arange(lo + st / 2, hi, st), colors=[BLUE], linewidths=1.7, linestyles='solid', zorder=2); ax.set_title('Solved field', fontweight='bold', fontsize=20, color=RED)
            note(ax, 'leakage', (87, 92), (87, 122), RED, zorder=6, bbox=dict(fc='white', ec='none', pad=1)); note(ax, 'fringing', (T + 9, T / 2 + 2), (T + 34, T / 2 + 34), RED); ax.annotate('crowded at the\ninner corner', (T - c + 1, c - 1), (T + 38, 18), color=RED, ha='center', va='center', arrowprops=dict(arrowstyle='-', color=RED, lw=1.1), zorder=6)
        ax.set_xlim(*((-12, 190) if k == 0 else (-42, 246))); ax.set_ylim(-14, T + 14)
    return f

def gaplines(ax, w, g, starts, ytop, color=BLUE, lw=1.8, step=None, F=None):
    """flux lines from the middle plane of the gap to the iron"""
    F = F or gapfield(w, g)[2]; h = step or g / 60
    for x0 in starts:
        P = [(x0, 1e-9)]
        while len(P) < 6000:
            x, y = P[-1]; u = np.array([float(v) for v in F(x, y)]); u /= np.hypot(*u); m = np.array([float(v) for v in F(x + h / 2 * u[0], y + h / 2 * u[1])]); m /= np.hypot(*m); x, y = x + h * m[0], y + h * m[1]
            if (0 <= x <= w and y >= g / 2) or y > ytop: break
            P.append((x, y))
        P = np.array(P); e = P[-1].copy()
        if 0 <= e[0] <= w: e[1] = g / 2
        else: e[0] = 0 if e[0] < 0 else w
        P = np.r_[P, [e]] if e[1] < ytop else P; ax.plot(np.r_[P[::-1, 0], P[:, 0]], np.r_[P[::-1, 1], -P[:, 1]], color=color, lw=lw, zorder=2); tip(ax, (x0, -.05 * g), (0, -1), color, 13)

@fig('EE361/B02_fringing')
def fringing():
    """gap enlarged: the flux uses a wider area than the core"""
    w, g = 50, 8; x, y, F = gapfield(w, g); q = np.linspace(-6 * g, w + 6 * g, 6000); hy = F(q, 0 * q)[1]; c = np.r_[0, np.cumsum((hy[1:] + hy[:-1]) / 2 * np.diff(q))]; at = lambda v: np.interp(v, q, c); H0 = np.interp(w / 2, q, hy)
    print('H0 g', H0 * g, 'effective width inside one gap length', (at(w + g) - at(-g)) / H0, 'all to 6g', c[-1] / H0, 'rule', w + g)
    f, ax = canvas(8.6, 6.0, (-21, 71), (-31, 31)); [ax.add_patch(Rectangle((0, u), 50, 27, fc=STEEL, ec=INK, lw=1.8, zorder=1)) for u in (4, -31)]
    m = at(w / 2); st = 4.1 * H0; gaplines(ax, w, g, np.interp(m + st * np.arange(-7, 8), c, q), 27, F=F)
    dim(ax, 0, 50, 20, '$w$'); ax.annotate('', (64, 4), (64, -4), arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=1.2, mutation_scale=12, shrinkA=0, shrinkB=0)); [ax.plot([50, 66], [v, v], color=GREY, lw=1) for v in (4, -4)]; ax.text(66, 0, '$g$', va='center', fontsize=20)
    dim(ax, -4, 54, -24, r'effective width $\approx w+g$', RED); [ax.plot([v, v], [-25, 0], color=RED, lw=1.2, ls=(0, (4, 4)), zorder=4) for v in (-4, 54)]; ax.text(25, 12, 'iron', ha='center', va='center'); return f

@fig('EE361/B02_linear')
def linear():
    """H doubled in air and in iron"""
    f, axs = plt.subplots(1, 2, figsize=(11, 4.9), gridspec_kw=dict(wspace=.28)); H = np.linspace(0, 1000, 400)
    for ax, B, c, t, u in ((axs[0], lambda h: MU0 * h * 1e3, GREEN, 'Air: linear', '$B$ (mT)'), (axs[1], bsat, BLUE, 'Iron: non-linear', '$B$ (T)')):
        ax.plot(H, B(H), color=c, lw=3.2); nocap(ax); ax.set_title(t, fontweight='bold', color=c); ax.set_xlabel('$H$ (A/m)', loc='right'); ax.set_ylabel(u); a, b = B(400.), B(800.); ax.set_xlim(0, 1040); ax.set_ylim(0, B(1000.) * 1.12); ax.set_xticks([0, 400, 800])
        for h, v in ((400, a), (800, b)): ax.plot([0, h, h], [v, v, 0], color=GREY, lw=1.3, ls=(0, (4, 4))); ax.plot(h, v, 'o', color=c, ms=9)
        ax.text(790, b * .45, rf'$H\times 2$' + '\n' + rf'$B\times{b / a:.2g}$', color=RED, ha='right', va='center', fontsize=20); print(t, a, b)
    return f

@fig('EE361/B02_faraday_loop')
def faraday_loop():
    f, ax = canvas(8, 6.2, (-4.6, 4.8), (-3.4, 3.9)); a, b = 3, 1.0
    for x, y in ((-1.7, .15), (0, .5), (1.7, .15), (-.9, -.35), (.9, -.35)):
        ax.plot([x, x], [-2.6, y], color=BLUE, lw=2.4, ls=(0, (4, 3)), zorder=1); ax.annotate('', (x, y + 2.5), (x, y), arrowprops=dict(arrowstyle='-|>', color=BLUE, lw=2.8, mutation_scale=20, shrinkA=0, shrinkB=0), zorder=4); ax.plot(x, y, 'o', color=BLUE, ms=5, zorder=4)
    ax.add_patch(matplotlib.patches.Ellipse((0, 0), 2 * a, 2 * b, fc='#e8edf6', ec='none', alpha=.85, zorder=2)); oval(ax, (0, 0), a, b, color=INK, lw=3, z=3); ax.text(3.25, .15, 'contour $C$', va='center')
    oval(ax, (0, 0), a + .55, b + .42, 215, 325, color=ORANGE, lw=3, arrows=(222,), rev=True, z=5); oval(ax, (0, 0), a + .55, b + .42, 40, 140, color=ORANGE, lw=3, arrows=(48,), rev=True, z=1); ax.text(0, -1.95, r'$\vec{E}$', color=ORANGE, fontsize=24, ha='center', va='center', bbox=dict(fc='white', ec='none', pad=2), zorder=6)
    ax.text(.3, 3.35, r'$\vec{B}$ grows', color=BLUE, fontsize=21, va='center'); return f

@fig('EE361/B02_flux_steps')
def flux_steps():
    """flux of one turn and the voltage it induces"""
    t = np.linspace(0, 7, 7001); p = np.interp(t, [0, 1, 3, 5, 6, 7], [0, 0, 2, 2, 0, 0]); e = -np.where((t > 1) & (t < 3), 1, 0) + np.where((t > 5) & (t < 6), 2, 0); f, (a, b) = plt.subplots(2, 1, figsize=(8.4, 6.4), sharex=True, gridspec_kw=dict(hspace=.24))
    a.plot(t, p, color=GREEN, lw=3); b.plot(t, e, color=BLUE, lw=3); shade(b, t, e, color=BLUE, alpha=.15)
    for q, n, c in ((a, r'$\Phi$ (mWb)', GREEN), (b, '$e$ (V)', BLUE)): nocap(q); q.set_ylabel(n, color=c)
    a.set_yticks([0, 1, 2]); a.set_ylim(-.15, 2.4); b.set_yticks([-1, 0, 1, 2]); b.set_yticklabels(['\u22121', '0', '1', '2']); b.set_ylim(-1.5, 2.4); b.axhline(0, color=INK, lw=1.2); b.set_xlabel('Time (ms)'); b.set_xlim(0, 7)
    a.text(4, 2.12, 'constant flux', ha='center', va='bottom', fontsize=16); b.text(4, .12, 'no voltage', ha='center', va='bottom', fontsize=16); b.text(5.5, 1.0, '2 mWb', ha='center', va='center', color=BLUE, rotation=90, fontsize=15); b.text(2, -.5, '2 mWb', ha='center', va='center', color=BLUE, fontsize=15); return f

@fig('EE361/B02_way_ac')
def way_ac():
    f, ax = canvas(6, 4.2, (-3.4, 3.4), (-2.3, 2.5)); oval(ax, (-.6, -.5), 1.9, .62, 180, 360, color=ORANGE, lw=5, z=3); oval(ax, (-.6, -.5), 1.9, .62, 0, 180, color=ORANGE, lw=5, z=1)
    for x in (-1.6, -.6, .4): ax.annotate('', (x, 1.5), (x, -1.9), arrowprops=dict(arrowstyle='<|-|>', color=BLUE, lw=2.6, mutation_scale=18, shrinkA=0, shrinkB=0), zorder=2)
    t = np.linspace(0, 1, 100); ax.plot(1.75 + 1.4 * t, 1.55 + .42 * np.sin(4 * np.pi * t), color=BLUE, lw=2.4); ax.text(2.45, .75, '$B(t)$', color=BLUE, ha='center', fontsize=20); return f
@fig('EE361/B02_way_move')
def way_move():
    f, ax = canvas(6, 4.2, (-3.4, 3.4), (-2.3, 2.5))
    for x in np.arange(-2.2, 2.6, .92):
        for y in (-1, 0, 1): into(ax, x, y, .13)
    ax.plot([-2.9, 2.9], [1.6, 1.6], color=GREY, lw=4); ax.plot([-2.9, 2.9], [-1.6, -1.6], color=GREY, lw=4); ax.plot([-2.9, -2.9], [-1.6, 1.6], color=GREY, lw=4); ax.plot([.55, .55], [-1.95, 1.95], color=ORANGE, lw=8, zorder=4, solid_capstyle='butt'); vec(ax, (.65, .5), (2.2, .5), '$v$', INK, off=(12, 0)); return f
@fig('EE361/B02_way_rotate')
def way_rotate():
    f, ax = canvas(6, 4.2, (-3.4, 3.4), (-2.3, 2.5)); NP, SP = '#d9465c', '#4f78bd'
    for s, c, n in ((-1, NP, 'N'), (1, SP, 'S')): solid(ax, [(s * 2.1 - .75, -1.5), (s * 2.1 + .75, -1.5), (s * 2.1 + .75, 1.3), (s * 2.1 - .75, 1.3)], depth=(.4, .3), fc=c, top=c, side=c); ax.text(s * 2.1, -.1, n, color='white', fontsize=26, fontweight='bold', ha='center', va='center', zorder=5)
    [ax.annotate('', (1.25, y), (-1.0, y), arrowprops=dict(arrowstyle='-|>', color=BLUE, lw=1.6, mutation_scale=14, shrinkA=0, shrinkB=0), zorder=1) for y in (-1.1, -.1, .9)]
    u = np.array([np.cos(np.radians(55)), np.sin(np.radians(55))]) * .95; c = np.array([.05, -.1]); d = np.array([.55, .42]); P = [c + u - d, c + u + d, c - u + d, c - u - d]; ax.add_patch(Polygon(P, fc='none', ec=ORANGE, lw=5, zorder=4, joinstyle='round')); oval(ax, c, 1.0, 1.55, 40, 100, INK, 1.8, (98,), z=5); ax.text(.75, 1.75, r'$\omega$', fontsize=20, ha='center', va='center'); return f
@fig('EE361/B02_way_deform')
def way_deform():
    f, ax = canvas(6, 4.2, (-3.4, 3.4), (-2.3, 2.5))
    for x in np.arange(-2.4, 2.6, .8):
        for y in (-1.2, -.4, .4, 1.2): into(ax, x, y, .12)
    oval(ax, (0, 0), 1.75, 1.7, color=ORANGE, lw=2.4, ls=(0, (4, 3)), z=4); oval(ax, (0, 0), 1.9, .72, color=ORANGE, lw=5, z=4)
    for s in (1, -1): ax.annotate('', (0, s * .8), (0, s * 2.1), arrowprops=dict(arrowstyle='-|>', color=RED, lw=3, mutation_scale=22, shrinkA=0, shrinkB=0), zorder=6)
    return f

@fig('EE361/B02_blv')
def blv():
    """bar on rails in a field towards the reader"""
    f, ax = canvas(8.4, 5.8, (-4.4, 4.6), (-2.9, 3.0)); ax.add_patch(Rectangle((-3.2, -1.7), 4.2, 3.4, fc='#e8edf6', ec='none', zorder=0)); ax.add_patch(Rectangle((1, -1.7), .8, 3.4, fc=BLUE, alpha=.28, ec='none', zorder=0))
    for x in np.arange(-2.6, 4, .95):
        for y in (-1.05, 0, 1.05): out(ax, x, y, .14)
    for y in (1.7, -1.7): ax.plot([-3.2, 4.1], [y, y], color=GREY, lw=4)
    ax.plot([-3.2, -3.2], [-1.7, 1.7], color=GREY, lw=4); ax.plot([1, 1], [-2, 2], color=ORANGE, lw=9, zorder=4, solid_capstyle='butt'); ax.plot([1.8, 1.8], [-2, 2], color=ORANGE, lw=4, ls=(0, (2, 1.5)), zorder=4)
    vec(ax, (1.1, .52), (3.1, .52), '$v$', INK, off=(12, 0)); ax.texts[-1].set_fontsize(22); dim(ax, -3.2, 1, -2.45, '$x$', above=False); dim(ax, 1, 1.8, 2.35, '$v\\,dt$', BLUE); ax.annotate('', (-3.65, 1.7), (-3.65, -1.7), arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=1.2, mutation_scale=12, shrinkA=0, shrinkB=0)); ax.text(-3.95, 0, '$l$', fontsize=22, ha='center', va='center')
    ax.annotate('', (1.0, -1.0), (1.0, 1.0), arrowprops=dict(arrowstyle='-|>', color=RED, lw=2.6, mutation_scale=20, shrinkA=0, shrinkB=0), zorder=6); ax.text(.68, -.52, '$i$', color=RED, fontsize=22, ha='center', va='center'); ax.text(-1.2, .5, '$B$', color=BLUE, fontsize=22, ha='center', va='center'); return f

@fig('EE361/B02_two_voltmeters')
def two_voltmeters():
    """1 V induced in a loop of 100 and 900 ohm: i = 1 mA"""
    f, ax = canvas(9.6, 6, (-5.4, 5.4), (-3.3, 3.4)); ax.add_patch(Circle((0, 0), 1.05, fc='#e8edf6', ec=BLUE, lw=1.8)); [into(ax, x, y, .15) for x, y in ((-.45, .4), (.45, .4), (-.45, -.4), (.45, -.4))]; ax.text(0, -1.42, r'$d\Phi/dt = 1$ V', color=BLUE, ha='center', va='center')
    ax.plot([-1.9, -1.9, 1.9, 1.9, -1.9, -1.9], [.7, 2.2, 2.2, -2.2, -2.2, -.7], color=INK, lw=2.4); ax.plot([1.9, 1.9], [-.7, .7], color='white', lw=5)
    def res(x, n, s): y = np.linspace(.7, -.7, 9); z = np.r_[0, .2, -.2, .2, -.2, .2, -.2, .2, 0]; ax.plot(x + z, np.r_[.7, np.linspace(.6, -.6, 7), -.7], color=INK, lw=2.4); ax.text(x + s * .42, .0, n, ha='left' if s > 0 else 'right', va='center', fontsize=16)
    res(-1.9, '100 $\\Omega$', -1); res(1.9, '900 $\\Omega$', 1)
    for s, v in ((-1, '+0.1 V'), (1, '\u22120.9 V')):
        X = s * 4.2; ax.plot([0 if 0 else s * 1.9, X, X], [2.2, 2.2, .62], color=PURPLE, lw=2.2); ax.plot([s * 1.9, X, X], [-2.2, -2.2, -.62], color=PURPLE, lw=2.2); ax.add_patch(Circle((X, 0), .62, fc='white', ec=PURPLE, lw=2.4, zorder=3)); ax.text(X, 0, 'V', color=PURPLE, fontsize=22, ha='center', va='center', zorder=4); ax.text(X + s * .1, 1.0 if 0 else 2.65, v, color=PURPLE, fontsize=22, fontweight='bold', ha='center', va='center'); ax.text(X + s * .3, .95, '+', color=PURPLE, ha='center', va='center'); ax.text(X + s * .3, -.95, '\u2212', color=PURPLE, ha='center', va='center')
    for y, n, d in ((2.2, 'A', .38), (-2.2, 'B', -.38)): [ax.plot(x, y, 'o', color=INK, ms=8, zorder=5) for x in (-1.9, 1.9)]; ax.text(0, y + d, n, ha='center', va='center', fontsize=20)
    ax.annotate('', (.3, 2.2), (.9, 2.2), arrowprops=dict(arrowstyle='-|>', color=RED, lw=2.4, mutation_scale=20)); ax.text(.95, 1.78, '$i$ = 1 mA', color=RED, ha='center', va='center', fontsize=16); return f

@fig('EE361/B02_coil_voltage')
def coil_voltage():
    """200 turns, 5 mWb peak, 50 Hz"""
    t = np.linspace(0, 40, 1000); w = 2 * np.pi * 50e-3; f, (a, b) = plt.subplots(2, 1, figsize=(8.4, 6), sharex=True, gridspec_kw=dict(hspace=.2)); a.plot(t, 5 * np.sin(w * t), color=GREEN, lw=3); b.plot(t, 200 * 5e-3 * w * 1e3 * np.cos(w * t), color=BLUE, lw=3); print('peak V', 200 * 5e-3 * w * 1e3)
    for q in (a, b): nocap(q); q.axhline(0, color=INK, lw=1.2); q.yaxis.set_major_formatter(lambda v, _: f'{v:g}'.replace('-', '\u2212')); [q.axvline(v, color=GREY, lw=1.1, ls=(0, (4, 4)), zorder=0) for v in (5, 10)]
    a.set_ylabel(r'$\Phi$ (mWb)', color=GREEN); b.set_ylabel('$V_{coil}$ (V)', color=BLUE); a.set_yticks([-5, 0, 5]); b.set_yticks([-314, 0, 314]); b.set_xlabel('Time (ms)'); b.set_xlim(0, 40); a.set_ylim(-6, 7.4); a.text(5, 5.5, 'peak flux: $V=0$', fontsize=16, ha='left', va='bottom'); b.set_ylim(-380, 460); b.text(20, 345, 'steepest flux: peak voltage', fontsize=16, ha='center', va='bottom'); return f

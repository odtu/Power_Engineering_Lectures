"""EE362/04: parts, winding factor, induced voltage, saturation"""
from kit import *
from A06_lib import rot, cond, midarrow, arcarrow, COPPER
C, S = lambda d: np.cos(np.radians(d)), lambda d: np.sin(np.radians(d)); MU0 = 4e-7 * np.pi
steel_H = lambda B: 100 * B + 20 * B ** 9

def stator(ax, R=3, g=1.72):
    """two poles, 12 slots, two slots per pole and phase; positive currents"""
    ax.add_patch(Circle((0, 0), R, fc=STEEL, ec=INK, lw=1.8)); ax.add_patch(Circle((0, 0), g, fc='white', ec=INK, lw=1.8))
    for k in range(12):
        t = 75 + 30 * k; ph, s = [(0, 1), (0, 1), (2, -1), (2, -1), (1, 1), (1, 1), (0, -1), (0, -1), (2, 1), (2, 1), (1, -1), (1, -1)][k]; p = rot([(g - .06, -.2), (g + .62, -.2), (g + .62, .2), (g - .06, .2)], t); ax.add_patch(Polygon(p, fc='white', ec=INK, lw=1.4)); ax.add_patch(Polygon(rot([(g - .1, -.18), (g + .05, -.18), (g + .05, .18), (g - .1, .18)], t), fc='white', ec='none')); cond(ax, *rot((g + .34, 0), t)[0], .17, s, PHASE[ph])
@fig('EE362/B06_machine_parts')
def machine_parts():
    f, ax = canvas(12.6, 6.4, (-6.6, 10.4), (-3.9, 4.0)); from matplotlib.transforms import Affine2D
    for k, x0 in enumerate((0, 7.2)):
        a = ax.inset_axes([x0 - 3.1, -3.1, 6.2, 6.2], transform=ax.transData); a.set_xlim(-3.1, 3.1); a.set_ylim(-3.1, 3.1); a.set_aspect('equal'); a.axis('off'); stator(a)
        if k == 0:
            a.add_patch(Circle((0, 0), 1.5, fc=STEEL_SIDE, ec=INK, lw=1.7))
            for s in (0, 180):
                for q in (-48, -24, 0, 24, 48): p = rot([(1.05, -.13), (1.5, -.13), (1.5, .13), (1.05, .13)], s + q); a.add_patch(Polygon(p, fc=COPPER, ec=INK, lw=1.2)); cond(a, *rot((1.27, 0), s + q)[0], .1, -1 if s == 0 else 1, INK)
            for y, n in ((1.1, 'N'), (-1.1, 'S')): a.text(0, y, n, ha='center', va='center', fontsize=20)
        else:
            t = np.linspace(np.pi / 2 + .8, np.pi / 2 - .8, 30); cap = [(1.5 * np.cos(q), 1.5 * np.sin(q)) for q in t]; w = .5; T = [(-w, .85), (cap[0][0], .85), *cap, (cap[-1][0], .85), (w, .85)]
            for s in (-1, 1): a.add_patch(Rectangle((s * .72 - .22, -.75), .44, 1.5, fc=COPPER, ec=INK, lw=1.3)); [cond(a, s * .72, y, .15, -s, INK) for y in (-.45, 0, .45)]
            a.add_patch(Polygon(T + [(-x, -y) for x, y in T], fc=STEEL_SIDE, ec=INK, lw=1.7, joinstyle='round'))
            for y, n in ((1.12, 'N'), (-1.12, 'S')): a.text(0, y, n, ha='center', va='center', fontsize=20)
        a.add_patch(Circle((0, 0), .24, fc='white', ec=INK, lw=1.6, zorder=8)); ax.text(x0, 3.6, ('Cylindrical rotor', 'Salient pole rotor')[k], ha='center', va='center', fontsize=21, fontweight='bold')
    L = lambda t, xy, xt, c=INK, ha='right': ax.annotate(t, xy, xt, color=c, ha=ha, va='center', arrowprops=dict(arrowstyle='-', color=c, lw=1.2), zorder=20, fontsize=20)
    L('stator core', (-2.55, 1.2), (-3.3, 2.3)); L('armature\n(3-phase)', (-1.55, 1.55), (-3.3, .75), RED); L('air gap', (-1.6, -.1), (-3.3, -.75)); L('field winding\n(dc)', (-1.2, -.5), (-3.3, -2.2), '#9a4f00'); ax.text(3.6, -3.55, 'same stator, two kinds of rotor', ha='center', va='center', color=GREY); return f

@fig('EE362/B06_winding_factor')
def winding_factor():
    """voltage phasors of q = 3 coils 20 degrees apart; the two sides of a coil shortened to 8/9"""
    f, axs = plt.subplots(2, 1, figsize=(7.6, 6), gridspec_kw=dict(hspace=.22, height_ratios=[1.1, 1]))
    a, b = axs; [(x.set_aspect('equal'), x.axis('off')) for x in axs]; cl = (RED, '#e0506a', '#ec8a9b'); L = 2.3; p = np.zeros(2); P = [p]
    for k in range(3): e = p + L * np.array([C(-20 + 20 * k), S(-20 + 20 * k)]); vec(a, tuple(p), tuple(e), '', RED, lw=3.6); m = (p + e) / 2; n = np.array([S(-20 + 20 * k), -C(-20 + 20 * k)]) * (.34 if k != 1 else -.3); a.text(*(m + n), f'$e_{k + 1}$', color=RED, ha='center', va='center', fontsize=21); p = e; P.append(p)
    print('kd', p[0] / 3 / L, 'kp', S(80), 'kw', p[0] / 3 / L * S(80)); vec(a, (0, .0), tuple(p), '', INK, lw=2.8); a.text(3.3, .3, r'sum $= k_d\cdot 3e$', ha='center', va='center', fontsize=20)
    a.plot([P[1][0], P[1][0] + 1.4], [P[1][1]] * 2, color=GREY, lw=1.2, ls=(0, (4, 3))); q = P[1]; a.plot([q[0], q[0] + 1.35 * C(-20)], [q[1], q[1] + 1.35 * S(-20)], color=GREY, lw=1.2, ls=(0, (4, 3))); angle(a, tuple(q), 1.15, -20, 0, '', INK); a.text(q[0] + 2.0, q[1] - .32, r'$\alpha = 20°$'.replace('°$', '$°'), ha='center', va='center', fontsize=18)
    a.set_title('Distribution: 3 slots per pole and phase', fontsize=18, fontweight='bold', loc='left', pad=0); a.set_xlim(-.2, 7.2); a.set_ylim(-1.45, .75)
    e1, e2 = 3.2 * np.array([C(10), S(10)]), 3.2 * np.array([C(-10), S(-10)]); vec(b, (0, 0), tuple(e1), '', RED, lw=3.6); vec(b, tuple(e1), tuple(e1 + e2), '', BLUE, lw=3.6); vec(b, (0, 0), tuple(e1 + e2), '', INK, lw=2.8); b.text(1.45, .62, 'side 1', color=RED, ha='center', va='center'); b.text(5.55, .5, 'side 2', color=BLUE, ha='center', va='center'); b.text(3.15, -.3, r'sum $= k_p\cdot 2e$', ha='center', va='center', fontsize=20)
    b.plot([e1[0], e1[0] + 1.5 * C(10)], [e1[1], e1[1] + 1.5 * S(10)], color=GREY, lw=1.2, ls=(0, (4, 3))); angle(b, tuple(e1), 1.25, -10, 10, '', INK); b.text(e1[0] + 1.62, e1[1] + .02, r'20°', ha='center', va='center', fontsize=17); b.set_title('Pitch: coil spans 160° instead of 180°', fontsize=18, fontweight='bold', loc='left', pad=0); b.set_xlim(-.2, 7.2); b.set_ylim(-.6, 1.2); return f

def mmf_wave(q, span, n=7200):
    """MMF of a two-pole three-phase double-layer winding with current of phase a at its maximum; exact staircase, normalised to its fundamental"""
    Q = 6 * q; th = (np.arange(n) + .5) * 360 / n; I = np.zeros(Q)
    for k, i in enumerate((1, -.5, -.5)):
        for j in range(q):
            for s in (0, Q // 2): sg = 1 if s == 0 else -1; I[(k * 2 * q + j + s) % Q] += sg * i; I[(k * 2 * q + j + s + span) % Q] -= sg * i
    F = np.zeros(n)
    for m in range(Q): F += I[m] * (th > m * 360 / Q)
    F -= F.mean(); c = np.fft.rfft(F) * 2 / n; return th, F / abs(c[1]), abs(c) / abs(c[1]), np.degrees(np.angle(c[1]))
@fig('EE362/B06_kw_harmonics')
def kw_harmonics():
    f = plt.figure(figsize=(8, 7.4)); a = f.add_axes([.08, .55, .88, .43]); b = f.add_axes([.08, .1, .88, .34]); ns = [3, 5, 7, 9, 11, 13]; H = []
    for (q, sp, c, l) in ((1, 3, GREY, '$q=1$, full pitch'), (3, 8, RED, '$q=3$, pitch 8/9')):
        th, F, h, ph = mmf_wave(q, sp); x = (th + ph) % 360; o = np.argsort(x); a.plot(np.r_[x[o] - 360, x[o]], np.r_[F[o], F[o]], color=c, lw=2.6, label=l); H.append(h[ns]); print(q, 'h', dict(zip(ns, np.round(100 * h[ns], 2))), 'kw', [round(float(abs(S(n * q * 30 / q) / (q * S(n * 30 / q)) * S(n * sp * 30 / q)) ), 4) for n in [1] + ns])
    a.plot(np.arange(-90, 271), C(np.arange(-90, 271)), color=BLUE, lw=1.8, ls=(0, (6, 3))); a.set_xlim(-90, 270); a.axhline(0, color=INK, lw=1); a.set_xticks(range(-90, 271, 90)); a.set_xticklabels(['\u221290°', '0°', '90°', '180°', '270°']); a.set_yticks([]); a.set_ylabel('MMF'); a.set_ylim(-1.2, 1.25)
    a.text(178, .95, '$q=1$, full pitch', color=GREY, ha='center', va='center', fontsize=19); a.text(178, .62, '$q=3$, pitch 8/9', color=RED, ha='center', va='center', fontsize=19)
    k = np.arange(6); 
    for j, (h, c) in enumerate(zip(H, (GREY, RED))): b.bar(k + (j - .5) * .38, 100 * h, width=.36, color=c); [b.text(m + (j - .5) * .38, 100 * v + .6, ('0' if v < 1e-6 else f'{100 * v:.0f}' if v > .05 else f'{100 * v:.1f}'), ha='center', fontsize=15, color=c) for m, v in zip(k, h)]
    b.set_xticks(k); b.set_xticklabels([str(n) for n in ns]); b.set_yticks([]); b.set_ylim(0, 25); b.set_xlabel('Harmonic (% of the fundamental)')
    for q in (a, b): q.spines[['top', 'right', 'left']].set_visible(False)
    return f

@fig('EE362/B06_flux_linkage')
def flux_linkage():
    """sinusoidal flux density over one coil; flux linkage and voltage against time"""
    f = plt.figure(figsize=(8, 7.6)); a = f.add_axes([.06, .5, .9, .48]); b = f.add_axes([.06, .04, .9, .36]); a.axis('off'); b.axis('off'); x = np.linspace(-150, 330, 700); a.fill_between(np.linspace(-90, 90, 200), 0, C(np.linspace(-90, 90, 200)), color=BLUE, alpha=.2, lw=0); a.plot(x, C(x), color=BLUE)
    axis(a, '', r'$\theta$', x=(-150, 330), y=(-1.05, 1.1)); a.text(-8, 1.33, '$B$', color=BLUE, ha='right', va='center', fontsize=20); ymark(a, 1, '', 0); a.text(14, 1.1, '$B_m$', color=BLUE, ha='left', va='center', fontsize=19); a.text(0, .42, r'$\Phi=\frac{2}{\pi}B_m\,\tau\,l$', color=BLUE, ha='center', va='center', fontsize=23, zorder=9, bbox=dict(fc='#d2dcec', ec='none', pad=1))
    for s, d in ((-90, -1), (90, 1)): a.plot([s, s], [-.55, 0], color=RED, lw=1.4, ls=(0, (3, 3)), zorder=0); a.plot(s, -.62, 'o', mfc='#f6c9d1', mec=RED, mew=2.4, ms=20, zorder=5, clip_on=False)
    a.annotate('', (78, -.62), (-78, -.62), arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=1.3, mutation_scale=12, shrinkA=4, shrinkB=4)); a.text(0, -.78, r'coil, pole pitch $\tau=\pi D/p$', ha='center', va='top', zorder=9, bbox=dict(fc='white', ec='none', pad=1)); vec(a, (190, .72), (262, .72), '', GREEN, lw=2.6); a.text(226, .9, 'moves with the rotor', color=GREEN, ha='center', va='center', fontsize=16); a.set_ylim(-1.1, 1.45)
    t = np.linspace(0, 2 * np.pi * 1.25, 600); b.plot(t, np.cos(t), color=BLUE); b.plot(t, np.sin(t), color=RED); axis(b, '', r'$\omega t$', x=(0, 2.5 * np.pi), y=(-1, 1)); b.text(.25, 1.12, r'$\lambda = N k_w \Phi\cos\omega t$', color=BLUE, ha='left', va='center', fontsize=20); b.text(2.95, 1.12, r'$e=\omega N k_w\Phi\sin\omega t$', color=RED, ha='left', va='center', fontsize=20); return f

G, LFE, KT = .1, 1.5, 1.7         # generator of the example: gap 100 mm, 1.5 m of steel with 1.7 times the air-gap flux density
gap = lambda e: e * G / MU0; iron = lambda e: steel_H(KT * e) * LFE      # e = air-gap flux density in T = voltage in per unit of 12.7 kV
@fig('EE362/B06_occ_parts')
def occ_parts():
    e = np.linspace(0, 1.32, 500); f, ax = plot(8, 6, 'Field MMF $F_f$ (kA)', '$E_f$ (per unit)'); a, b = gap(e) / 1e3, (gap(e) + iron(e)) / 1e3
    ax.fill_betweenx(e, 0, a, color=BLUE, alpha=.12, lw=0); ax.fill_betweenx(e, a, b, color=PURPLE, alpha=.25, lw=0); ax.plot(a, e, color=GREY, lw=2.2, ls=(0, (6, 4))); ax.plot(b, e, color=BLUE, lw=3.2); ax.set_xlim(0, 150); ax.set_ylim(0, 1.4)
    for v in (1, 1.2): x = (gap(v) + iron(v)) / 1e3; print('E', v, 'gap', gap(v), 'iron', iron(v), x); ax.plot([0, x, x], [v, v, 0], color=INK, lw=1.2, ls=(0, (4, 3))); ax.plot(x, v, 'o', color=BLUE, ms=8, zorder=5); ax.annotate(f'{x:.0f}', (x, 0), (6 if v > 1 else -4, 6), textcoords='offset points', ha='left' if v > 1 else 'right', va='bottom')
    ax.text(26, .74, 'air gap', color=BLUE, ha='center', va='center', fontsize=19); note(ax, 'iron', (101, 1.18), (132, .95), color=PURPLE, fontsize=19); ax.text(94, 1.33, 'air-gap line', color=GREY, ha='right', va='center'); return f

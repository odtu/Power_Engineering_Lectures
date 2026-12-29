"""EE362/03: induction, three phases, the rotating MMF and its derivation"""
from kit import *
from A06_lib import rot, cond, midarrow, bow, arcarrow
C, S = lambda d: np.cos(np.radians(d)), lambda d: np.sin(np.radians(d))

@fig('EE362/B06_three_inductions')
def three_inductions():
    f = plt.figure(figsize=(13, 4.9)); P = []
    for k in range(3): a = f.add_axes([k / 3, 0, 1 / 3 - .01, 1]); a.set_xlim(-.3, 7.7); a.set_ylim(-1.7, 7.4); a.set_aspect('equal'); a.axis('off'); P.append(a)
    a, b, c = P                                                       # 1: transformer with an ac source
    solid(a, [(1.3, 1), (5.7, 1), (5.7, 4.6), (1.3, 4.6)], [[(2.2, 1.9), (4.8, 1.9), (4.8, 3.7), (2.2, 3.7)]], depth=(.65, .45), z=2)
    coil3d(a, 1.3, .9, 1.95, 3.6, turns=4, depth=(.65, .45), z=2, lead=.75); coil3d(a, 4.8, .9, 1.95, 3.6, turns=4, depth=(.65, .45), z=2, lead=0, color=BLUE, reverse=True)
    a.plot([.55, .55], [3.6, 3.2], color=ORANGE, lw=3); a.plot([.55, .55], [1.95, 2.3], color=ORANGE, lw=3); a.add_patch(Circle((.55, 2.76), .44, fc='white', ec=INK, lw=2, zorder=3)); x = np.linspace(-1, 1, 50); a.plot(.55 + .26 * x, 2.76 + .13 * np.sin(np.pi * x), color=INK, lw=1.8, zorder=4)
    for y in (3.6, 1.95): a.plot([5.7, 7.0], [y, y], color=BLUE, lw=4, zorder=1.9); a.plot(7.05, y, 'o', mfc='white', mec=INK, mew=1.8, ms=9, zorder=5)
    a.text(7.05, 2.78, '$e$', color=BLUE, ha='center', va='center', fontsize=23); q = [(1.75, 1.45), (1.75, 4.15), (5.25, 4.15), (5.25, 1.45), (1.75, 1.45)]; a.plot(*zip(*q), color=RED, lw=1.8, ls=(0, (5, 3)), zorder=2.15); midarrow(a, (3, 4.15), (4, 4.15), .5, RED, z=2.2); a.text(4.35, 6.0 - .55, r'$\Phi(t)$', color=RED, ha='center', va='center', fontsize=20)
    for x in (.9, 2.0, 5.0, 6.0, 6.9):
        for y in (1.75, 2.8, 3.85):
            if not (x == 5.0 and y == 2.8): cond(b, x, y, .14, -1, GREY, 1)
    for y in (1, 4.6): b.plot([.4, 7.1], [y, y], color=INK, lw=4, solid_capstyle='round')
    b.add_patch(Rectangle((3.65, .75), .32, 4.1, fc=ORANGE, ec=INK, lw=1.6, zorder=4)); vec(b, (4.0, 2.8), (5.5, 2.8), '$v$', GREEN, at=.55, off=(0, 15), lw=3.2); vec(b, (3.4, 1.9), (3.4, 3.7), '', RED, lw=2.4); b.text(2.95, 2.8, '$e$', color=RED, ha='center', va='center', fontsize=23, bbox=dict(fc='white', ec='none', pad=1), zorder=3); b.text(6.9, 5.1, r'$B$ into the page', color=GREY, ha='right', va='center')
    for s, n in ((-1, 'N'), (1, 'S')):                                # 3: coil turning between two poles, field left to right
        x0 = 3.75; q = np.linspace(-38, 38, 30); arcp = [(x0 + s * 2.05 * C(t), 2.8 + 2.05 * S(t)) for t in q]; c.add_patch(Polygon([(x0 + s * 3.4, 2.8 - 1.27), *arcp, (x0 + s * 3.4, 2.8 + 1.27)], fc=STEEL, ec=INK, lw=1.8)); c.text(x0 + s * 2.75, 2.8, n, ha='center', va='center', fontsize=24)
    for y in (1.9, 2.8, 3.7): c.annotate('', (5.35, y), (2.1, y), arrowprops=dict(arrowstyle='-|>', color=BLUE, lw=1.4, mutation_scale=13), zorder=1)
    th = 40; e = 1.6 * np.array([-S(th), C(th)]); m = np.array([3.75, 2.8]); c.plot(*np.array([m - e, m + e]).T, color=ORANGE, lw=4, zorder=4); cond(c, *(m + e), .25, 1, RED); cond(c, *(m - e), .25, -1, RED); vec(c, m, m + 1.7 * np.array([C(th), S(th)]), '', INK, lw=2); c.text(5.25, 4.35, '$A$', ha='center', va='center', fontsize=20); angle(c, m, .75, 0, th, '', INK); c.text(4.8, 3.13, r'$\omega t$', ha='center', va='center', fontsize=17); arcarrow(c, m, 2.35, 62, 112, GREEN, 2.4); c.text(3.75, 5.55, r'$\omega$', color=GREEN, ha='center', va='center', fontsize=20)
    for q, n, t, k in ((a, 'Transformer', r'$e = N\,\frac{d\Phi}{dt}$', 3.6), (b, 'Bar on rails', r'$e = B\,l\,v$', 3.75), (c, 'Generator', r'$e = N B A\,\omega\,\sin\omega t$', 3.75)): q.text(k, 6.9, n, ha='center', va='center', fontsize=21, fontweight='bold'); q.text(k, -.65, t, ha='center', va='center', fontsize=24)
    return f

@fig('EE362/B06_why_three')
def why_three():
    """six wires or three wires for the same power; power of one phase and of three phases, cos phi = 0.9"""
    f = plt.figure(figsize=(10, 7)); 
    for k in range(2):
        a = f.add_axes([.5 * k, .52, .48, .42]); a.set_xlim(-.6, 10); a.set_ylim(-.6, 6); a.axis('off'); a.set_title(('3 × single phase: 6 wires', 'Three phase: 3 wires')[k], fontsize=19, fontweight='bold', color=(INK, RED)[k])
        for j in range(3):
            y = 4.4 - 1.9 * j; a.add_patch(Rectangle((8, y - .4), .9, 1.2, fc=SOFT, ec=INK, lw=1.8, zorder=3)); a.add_patch(Circle((.9, y + .2), .0, fc='w')); a.plot([.3, 8], [y + .55, y + .55], color=PHASE[j], lw=3.4); midarrow(a, (3.5, y + .55), (4.7, y + .55), .5, PHASE[j]); a.text(.05, y + .55, 'abc'[j], color=PHASE[j], ha='center', va='center', fontsize=19)
            if k == 0: a.plot([.3, 8], [y - .15, y - .15], color=PHASE[j], lw=3.4); midarrow(a, (4.7, y - .15), (3.5, y - .15), .5, PHASE[j])
        if k: a.plot([8.9, 9.5, 9.5, 8.9], [4.6, 4.6, .8, .8], color=INK, lw=1.8); a.plot([8.9, 9.5], [2.7, 2.7], color=INK, lw=1.8); a.plot(9.5, 2.7, 'o', color=INK, ms=7); a.text(4.1, -.35, '$i_a+i_b+i_c=0$', ha='center', va='center', fontsize=20)
    wt = np.linspace(0, 720, 1200); phi = np.degrees(np.arccos(.9)); p = [2 * np.cos(np.radians(wt - 120 * k)) * np.cos(np.radians(wt - 120 * k - phi)) for k in range(3)]; print('sum', sum(p).min(), sum(p).max())
    b = f.add_axes([.09, .08, .86, .37]); [b.plot(wt, p[k], color=PHASE[k], lw=1.8) for k in range(3)]; b.plot(wt, sum(p), color=INK, lw=3.4); b.spines[['top', 'right']].set_visible(False); b.grid(color=SOFT); b.set_axisbelow(True); b.set_xlim(0, 720); b.set_ylim(-.3, 3.3); b.set_xticks(range(0, 721, 180)); b.set_xticklabels([f'{q}°' for q in range(0, 721, 180)]); b.set_xlabel(r'$\omega t$'); b.set_ylabel('Power / $V_{ph}I_{ph}$')
    b.text(360, 2.83, r'$p_a+p_b+p_c = 3\,V_{ph}I_{ph}\cos\varphi$', ha='center', va='bottom', fontsize=19); return f

@fig('EE362/B06_mmf_harmonics')
def mmf_harmonics():
    f = plt.figure(figsize=(8, 7)); a = f.add_axes([.1, .47, .86, .5]); b = f.add_axes([.1, .1, .86, .24]); x = np.linspace(-90, 270, 1441); sq = np.where(np.abs(x) < 90, 1., -1.); h = lambda n: 4 / np.pi / n * np.sin(n * np.pi / 2) * np.cos(n * np.radians(x))
    a.plot([-90, -90, 90, 90, 270, 270], [-1, 1, 1, -1, -1, 1], color=RED, solid_joinstyle='miter'); a.plot(x, h(1), color=BLUE, lw=3); a.plot(x, h(3), color=GREEN, lw=1.8); a.plot(x, h(5), color=PURPLE, lw=1.8); a.plot(x, h(1) + h(3) + h(5), color=GREY, lw=1.8, ls=(0, (5, 3)))
    a.axhline(0, color=INK, lw=1.1); a.set_xlim(-90, 270); a.set_ylim(-1.45, 1.62); a.set_xticks(range(-90, 271, 90)); a.set_xticklabels(['\u221290°', '0°', '90°', '180°', '270°']); a.set_yticks([-1, 0, 1]); a.set_yticklabels(['$-Ni/2$', '0', '$Ni/2$']); a.set_xlabel(r'$\theta$', labelpad=0)
    a.text(0, 1.4, 'fundamental', color=BLUE, ha='center', va='center'); a.text(150, .62, '1 + 3 + 5', color=GREY, ha='center', va='center'); a.plot([75, 126], [(h(1) + h(3) + h(5))[660], .62], color=GREY, lw=1)
    n = np.arange(1, 14, 2); b.bar(n, 1 / n, width=.7, color=[BLUE, GREEN, PURPLE] + [LIGHT] * 4); [b.text(k, 1 / k + .04, f'{100 / k:.0f} %', ha='center', fontsize=15) for k in n]; b.set_xticks(n); b.set_yticks([]); b.set_ylim(0, 1.25); b.set_xlabel('Harmonic')
    for q in (a, b): q.spines[['top', 'right']].set_visible(False)
    b.spines['left'].set_visible(False); a.grid(color=SOFT); a.set_axisbelow(True); return f

@fig('EE362/B06_coils_currents')
def coils_currents():
    """displacement in space and in time"""
    f = plt.figure(figsize=(8, 8.2)); a = f.add_axes([.14, .38, .72, .62]); a.set_xlim(-3.6, 3.9); a.set_ylim(-3.6, 3.6); a.set_aspect('equal'); a.axis('off')
    a.add_patch(Circle((0, 0), 2.9, fc=STEEL, ec=INK, lw=1.8)); a.add_patch(Circle((0, 0), 1.95, fc='white', ec=INK, lw=1.8)); a.add_patch(Circle((0, 0), 1.72, fc=STEEL_TOP, ec=INK, lw=1.8))
    for k, n in enumerate('ABC'):                              # axis at 120 k; conductors 90 degrees ahead (out) and behind (in)
        t = 120 * k; r = 2.3; cond(a, r * C(t + 90), r * S(t + 90), .24, 1, PHASE[k]); cond(a, r * C(t - 90), r * S(t - 90), .24, -1, PHASE[k]); vec(a, (0, 0), (3.35 * C(t), 3.35 * S(t)), '', PHASE[k], lw=2.6); a.text(3.62 * C(t) + (.1 if k == 0 else 0), 3.62 * S(t) * .93 + (.12 if k else 0) * np.sign(S(t) + .01), n, color=PHASE[k], ha='center', va='center', fontsize=24)
    arcarrow(a, (0, 0), .85, 4, 114, INK, 1.8); a.text(.72, 1.05, '120°', ha='center', va='center', fontsize=18, zorder=7)
    b = f.add_axes([.07, .02, .9, .32]); b.axis('off'); x = np.linspace(0, 2 * np.pi, 500); [b.plot(x, np.cos(x - k * 2 * np.pi / 3), color=PHASE[k]) for k in range(3)]; axis(b, '$i$', r'$\omega t$', x=(0, 2 * np.pi), y=(-1, 1.25))
    for k, n in enumerate(('$I_A$', '$I_B$', '$I_C$')): b.text(2 * np.pi * k / 3 + (.62 if k == 0 else 0), 1.17 if k else 1.1, n, color=PHASE[k], ha='center', va='center', fontsize=20)
    dim(b, 0, 2 * np.pi / 3, -1.12, '120°', above=False); dim(b, 2 * np.pi / 3, 4 * np.pi / 3, -1.12, '120°', above=False); [b.plot([q, q], [-1.25, 1], color=GREY, lw=1.1, ls=(0, (4, 4)), zorder=0) for q in (2 * np.pi / 3, 4 * np.pi / 3)]; b.set_ylim(-1.55, 1.6); return f

@fig('EE362/B06_three_instants')
def three_instants():
    f, axs = plt.subplots(3, 1, figsize=(8, 7.4), sharex=True, gridspec_kw=dict(hspace=.24)); th = np.linspace(-90, 270, 721)
    for ax, wt in zip(axs, (0, 40, 80)):
        ph = [np.cos(np.radians(th - 120 * k)) * C(wt - 120 * k) for k in range(3)]; s = sum(ph); print(wt, s.max(), th[s.argmax()]); [ax.plot(th, ph[k], color=PHASE[k], lw=1.9) for k in range(3)]; ax.plot(th, s, color=INK, lw=3.4); ax.axhline(0, color=INK, lw=1)
        ax.axvline(wt, color=GREY, lw=1.3, ls=(0, (4, 3)), ymax=.93); ax.plot(wt, 1.5, 'o', color=INK, ms=8, zorder=5); ax.spines[['top', 'right']].set_visible(False); ax.grid(color=SOFT); ax.set_axisbelow(True); ax.set_xlim(-90, 270); ax.set_ylim(-1.7, 1.95); ax.set_yticks([-1.5, 0, 1.5]); ax.set_yticklabels(['$-1.5F_m$', '0', '$1.5F_m$'], fontsize=15); ax.text(266, 1.6, rf'$\omega t =$ {wt}°', ha='right', va='center', fontsize=20)
    axs[0].annotate('sum', (0, 1.5), (16, 8), textcoords='offset points', va='center'); axs[2].set_xticks(range(-90, 271, 90)); axs[2].set_xticklabels(['\u221290°', '0°', '90°', '180°', '270°']); axs[2].set_xlabel(r'$\theta$'); return f

@fig('EE362/B06_fwd_bwd')
def fwd_bwd():
    """the halves of the three waves as phasors: equal phase angles for theta - wt, 120 degrees apart for theta + wt"""
    f, ax = canvas(8, 6.6, (-.3, 9.5), (-3.7, 4.4)); f0 = 1.95
    ax.text(0, 4.0, r'$\cos(\theta-\omega t)$: in phase', color=GREEN, ha='left', va='center', fontsize=22); y = 2.5
    for k in range(3): vec(ax, (k * f0 * 1.3 + .2, y), ((k + 1) * f0 * 1.3 + .2, y), '', PHASE[k], lw=4); ax.text((k + .5) * f0 * 1.3 + .2, y + .5, r'$\frac{1}{2}F_m$', color=PHASE[k], ha='center', va='center', fontsize=21)
    ax.annotate('', (3 * f0 * 1.3 + .2, y - .5), (.2, y - .5), arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=1.4, mutation_scale=13, shrinkA=0, shrinkB=0)); ax.text(1.5 * f0 * 1.3 + .2, y - .98, r'$\frac{3}{2}F_m$', ha='center', va='center', fontsize=24)
    ax.text(0, .6, r'$\cos(\theta+\omega t)$: 120° apart', color=GREY, ha='left', va='center', fontsize=22); c = np.array([2.2, -1.9])
    for k in range(3): a = -240 * k; e = c + 1.55 * np.array([C(a), S(a)]); vec(ax, tuple(c), tuple(e), '', PHASE[k], lw=3.4); q = c + 1.95 * np.array([C(a), S(a)]); ax.text(*q, 'ABC'[k], color=PHASE[k], ha='center', va='center', fontsize=20)
    p = np.array([5.9, -2.6])
    for k in range(3): a = -240 * k; e = p + 2.0 * np.array([C(a), S(a)]); vec(ax, tuple(p), tuple(e), '', PHASE[k], lw=3.4); p = e
    ax.text(4.75, -1.9, '=', ha='center', va='center', fontsize=26); ax.text(6.9, -3.15, 'closed: sum = 0', ha='center', va='center', fontsize=19); return f

@fig('EE362/B06_n_phase')
def n_phase():
    """phase vectors at one instant, added head to tail, for 2, 3 and 5 phases"""
    f, axs = plt.subplots(1, 3, figsize=(12.6, 4.7), gridspec_kw=dict(wspace=.04)); wt = 35
    for ax, N in zip(axs, (2, 3, 5)):
        d = 90 if N == 2 else 360 / N; R = N / 2; ax.set_aspect('equal'); ax.axis('off'); ax.set_xlim(-2.85, 2.85); ax.set_ylim(-3.45, 3.1); ax.add_patch(Circle((0, 0), R, fc='none', ec=GREY, lw=1.6, ls=(0, (5, 4)))); p = np.zeros(2); cl = (RED, ORANGE, BLUE, GREEN, PURPLE)
        for k in range(N): e = p + C(wt - d * k) * np.array([C(d * k), S(d * k)]); ax.annotate('', e, p, arrowprops=dict(arrowstyle='-|>', color=cl[k] if N > 2 else (RED, BLUE)[k], lw=2.8, mutation_scale=11, shrinkA=0, shrinkB=0)); p = e
        print(N, np.hypot(*p), np.degrees(np.arctan2(p[1], p[0]))); vec(ax, (0, 0), tuple(p), '', INK, lw=2.6); ax.set_title(f'{N} phases', fontsize=20, fontweight='bold', pad=2); ax.text(0, -3.1, ('$F_m$', r'$\frac{3}{2}F_m$', r'$\frac{5}{2}F_m$')[(2, 3, 5).index(N)], ha='center', va='center', fontsize=25)
        arcarrow(ax, (0, 0), R + .17, wt + 8, wt + 42, INK, 1.8)
    return f

@fig('EE362/B06_ellipse')
def ellipse():
    """locus of the resultant MMF for balanced currents, phase a 40 % lower, and phase a open (ib = -ic, wye without neutral)"""
    f, axs = plt.subplots(1, 3, figsize=(12.6, 5), gridspec_kw=dict(wspace=.04)); t = np.radians(np.linspace(0, 360, 721)); ax3 = np.exp(1j * np.radians([0, 120, 240])); cs = lambda k: np.cos(t - 2 * np.pi * k / 3)
    for ax, i, n, c in ((axs[0], (cs(0), cs(1), cs(2)), 'balanced', INK), (axs[1], (.6 * cs(0), cs(1), cs(2)), '$F_A$ 40 % too small', ORANGE), (axs[2], (0 * t, np.cos(t), -np.cos(t)), 'phase A open', RED)):
        F = sum(a * q for a, q in zip(ax3, i)); m = np.fft.fft(F[:-1]) / 720; print(n, 'max', abs(F).max(), 'min', abs(F).min(), 'fwd', abs(m[1]), 'bwd', abs(m[-1]))
        ax.set_aspect('equal'); ax.axis('off'); ax.set_xlim(-2, 2); ax.set_ylim(-2.35, 2.05); ax.add_patch(Circle((0, 0), 1.5, fc='none', ec=LIGHT, lw=1.6, ls=(0, (5, 4)))); ax.plot(F.real, F.imag, color=c, lw=3.4)
        if c != RED: [vec(ax, (0, 0), (F[k].real, F[k].imag), '', c, lw=1.7) for k in range(0, 720, 60)]
        else: vec(ax, (0, 0), (0, F[0].imag), '', c, lw=2.4); vec(ax, (0, 0), (0, -F[0].imag), '', c, lw=2.4)
        ax.set_title(n, fontsize=20, fontweight='bold', color=c, pad=4); ax.text(0, -2.1, f'forward {abs(m[1]):.2f}   backward {abs(m[-1]):.2f}', ha='center', va='center', fontsize=18)
    return f

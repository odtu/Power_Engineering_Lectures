"""diagrams in place of web pictures that no longer load"""
from kit import *
from A06_lib import *

@fig('EE362/A06_single_coil_mmf')
def coil_mmf():
    f = plt.figure(figsize=(11.4, 4.5)); a = f.add_axes([0, 0, .37, 1]); a.set_xlim(-3.2, 4.4); a.set_ylim(-3.2, 3.2); a.set_aspect('equal'); a.axis('off')
    a.add_patch(Circle((0, 0), 3.1, fc=STEEL, ec=INK, lw=1.8)); a.add_patch(Circle((0, 0), 2.15, fc='white', ec=INK, lw=1.8)); a.add_patch(Circle((0, 0), 1.9, fc=STEEL, ec=INK, lw=1.8))
    from scipy.interpolate import splprep, splev
    for s in (1, -1):                                     # closed flux lines around each coil side: right through the rotor, back through the stator
        for x, y in (([-1.5, 0, 1.5, 2.2, 1.95, 0, -1.95, -2.2], [.62, .5, .62, 1.05, 1.95, 2.83, 1.95, 1.05]), ([-1.05, 0, 1.05, 1.42, 1.1, 0, -1.1, -1.42], [1.2, 1.1, 1.2, 1.65, 2.22, 2.6, 2.22, 1.65])):
            x, y = x + x[:1], y + y[:1]; q = splev(np.linspace(0, 1, 300), splprep([x, y], s=0, per=1)[0]); a.plot(q[0], s * q[1], color=BLUE, lw=1.8, zorder=3); m = y[1]; midarrow(a, (-.3, s * m), (.3, s * m), .5, BLUE)
        cond(a, 0, s * 2.36, .2, s, RED, 6)
    a.annotate('', (3.9, 0), (0, 0), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.5, mutation_scale=16)); a.text(3.75, .38, r'$\theta=0$', ha='center', va='center', fontsize=16); t = np.radians(38); a.plot([0, 1.8 * np.cos(t)], [0, 1.8 * np.sin(t)], color=INK, lw=1.2, ls=(0, (4, 3)), zorder=4); arcarrow(a, (0, 0), .95, 0, 38, z=5); a.text(1.2, .33, r'$\theta$', ha='center', va='center', zorder=6)
    b = f.add_axes([.45, .08, .53, .88]); b.axis('off'); x = np.linspace(-90, 270, 721); sq = np.where(np.abs(x) < 90, 1., -1.); b.plot([-90, -90, 90, 90, 270, 270], [0, 1, 1, -1, -1, 0], color=RED, lw=2.8, solid_joinstyle='miter'); b.plot(x, 4 / np.pi * np.cos(np.radians(x)), color=BLUE, lw=3)
    axis(b, '', r'$\theta$', x=(-100, 285), y=(-1.4, 1.35)); b.annotate('MMF', (0, 1.72), (12, -2), textcoords='offset points', ha='left', va='top')
    for q in (-90, 90, 180, 270): b.plot([q, q], [-.04, .04], color=INK, lw=1.5); b.text(q + (16 if q == 90 else 0), -.1 if q < 0 else .1, f'{q}°'.replace('-', '\u2212'), ha='center', va='top' if q < 0 else 'bottom', zorder=5)
    b.text(112, .62, r'$\frac{4}{\pi}\,\frac{Ni}{2}\,\cos\theta = F_m\cos\theta$', color=BLUE, ha='left', va='center', fontsize=20); b.plot([52, 108], [4 / np.pi * np.cos(np.radians(52)), .62], color=BLUE, lw=1.1); ymark(b, 1, r'$\frac{Ni}{2}$', -92, color=RED); ymark(b, -1, r'$-\frac{Ni}{2}$', 90, color=RED); return f

@fig('EE362/A06_coenergy')
def coenergy():
    f, ax = plt.subplots(figsize=(9, 6.3)); ax.axis('off'); lam = lambda i: np.where(i < 6, i * .75, 4.5 + 1.55 * (1 - np.exp(-(i - 6) * .75 / 1.55))); i = np.linspace(0, 9.6, 300)
    ax.add_patch(Polygon([(0, 0), (6, 4.5), (0, 4.5)], fc='#bfcfe8', ec='none')); ax.add_patch(Polygon([(0, 0), (6, 4.5), (6, 0)], fc='#f7d9b0', ec='none')); ax.plot([0, 6, 6], [4.5, 4.5, 0], color=INK, lw=1.4); ax.plot(i, lam(i), color=INK, lw=1.8); ax.plot([0, 6], [0, 4.5], color=INK, lw=4)
    for q in (4.1, 4.7): ax.plot([0, q, q], [.75 * q, .75 * q, 0], color=INK, lw=1.4, ls=(0, (4, 3)))
    axis(ax, r'$\lambda$', '$i$', x=(0, 9.9), y=(0, 5.6))
    for x, y, t in ((-.3, -.3, 'O'), (-.35, 4.5, 'B'), (5.9, 4.85, 'A'), (6.05, -.32, 'C')): ax.text(x, y, t, ha='center', va='center', fontsize=20)
    for x, y in ((0, 0), (0, 4.5), (6, 4.5), (6, 0)): ax.plot(x, y, 'o', color=INK, ms=6, zorder=5, clip_on=False)
    ax.text(1.7, 2.75, 'energy', ha='center', va='center', color=BLUE, fontsize=21); ax.text(3.0, .75, 'coenergy', ha='center', va='center', color='#9a4f00', fontsize=21); ax.text(-.45, 3.3, r'd$\lambda$', ha='center', va='center'); ax.text(4.4, -.32, r'd$i$', ha='center', va='center'); note(ax, 'linear part', (5.2, 3.9), (3.4, 5.35)); ax.set_xlim(-.8, 10.6); ax.set_ylim(-.6, 6.5); return f

@fig('EE362/A06_three_phase_alternator')
def three_phase_alternator():
    f = plt.figure(figsize=(12, 5.4)); a = f.add_axes([0, 0, .54, 1]); a.set_xlim(-4.6, 6.3); a.set_ylim(-4.1, 4.5); a.set_aspect('equal'); a.axis('off')
    a.add_patch(Circle((0, 0), 2.6, fc=STEEL, ec=INK, lw=1.8)); a.add_patch(Circle((0, 0), 2.0, fc='white', ec=INK, lw=1.8)); t = np.linspace(np.pi / 2 + .5, np.pi / 2 - .5, 30); cap = [(1.85 * np.cos(q), 1.85 * np.sin(q)) for q in t]; w = .5
    top = [(-w, 1.3), (cap[0][0], 1.45), *cap, (cap[-1][0], 1.45), (w, 1.3)]; a.add_patch(Polygon(top + [(-x, -y) for x, y in top], fc=STEEL_SIDE, ec=INK, lw=1.8, joinstyle='round', zorder=2)); a.text(0, 1.5, 'S', ha='center', va='center', fontsize=20, zorder=4); a.text(0, -1.5, 'N', ha='center', va='center', fontsize=20, zorder=4)
    for k, y in enumerate(np.linspace(.95, -.75, 7)):     # front strands run right to left: flux down, N at the lower end
        a.plot([w, -w], [y, y - .12], color=RED, lw=2.6, zorder=3); q = np.linspace(-np.pi / 2, np.pi / 2, 16); a.plot(-w - .09 * np.cos(q), y - .185 + .065 * np.sin(q), color=RED, lw=2.6, zorder=3)
        if k: a.plot(w + .09 * np.cos(q), y + .065 * np.sin(q) + .06, color=RED, lw=2.6, zorder=3)
    X = 5.0; a.plot([w, X, X], [.95, .95, .42], color=RED, lw=2, zorder=5); a.plot([w, X, X], [-.95, -.95, -.42], color=RED, lw=2, zorder=5); a.plot([X] * 2, [.42, .22], color=INK, lw=2); a.plot([X] * 2, [-.42, -.22], color=INK, lw=2)
    for y, h in ((.22, .38), (.07, .2), (-.07, .38), (-.22, .2)): a.plot([X - h, X + h], [y, y], color=INK, lw=2.4)
    a.annotate('', (X + .55, .65), (X - .55, -.65), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.6, mutation_scale=15)); a.text(X + .3, .85, '+', color=BLUE, ha='center', va='center'); a.text(X - .72, 0, '$V_f$', color=BLUE, ha='center', va='center'); midarrow(a, (4.3, .95), (3.1, .95), .5, RED); a.text(3.7, 1.75, 'Excitation\ncurrent $I_f$', ha='center', va='center', color=RED, fontsize=16); a.text(5.1, -1.55, 'Excitation\nvoltage', ha='center', va='center', color=BLUE, fontsize=16)
    for k, (n, th) in enumerate((('A', 90), ('B', 210), ('C', 330))):
        c = 3.42 * np.array([np.cos(np.radians(th)), np.sin(np.radians(th))]); u = np.linspace(0, 9 * np.pi, 400); P = np.c_[.27 * np.sin(u), (u / (9 * np.pi) - .5) * 1.05 + .09 * np.cos(u)]; P = np.r_[[(.75, P[0, 1])], P[12:-12], [(.75, P[-1, 1])]]; P = rot(P, th - 90, c); a.plot(P[:, 0], P[:, 1], color=PHASE[k], lw=2.2, zorder=4)
        for q in (P[0], P[-1]): a.plot(*q, 'o', color=PHASE[k], ms=6, zorder=5)
        q = rot((-.65, 0), th - 90, c)[0] if n != 'A' else np.array([-.75, 3.42]); q = np.array([4.0, -2.3]) if n == 'C' else q; a.text(*q, n, color=PHASE[k], ha='center', va='center', fontsize=21)
    arcarrow(a, (0, 0), 1.55, 128, 165); arcarrow(a, (0, 0), 3.1, 240, 300); a.text(0, -3.6, 'Three stator windings 120° apart', ha='center', va='center', fontsize=16); note(a, '2-pole\nrotor', (-.75, 1.62), (-2.9, 2.9))
    b = f.add_axes([.6, .13, .39, .74]); b.axis('off'); x = np.linspace(0, 360, 500)
    for k, n in enumerate('ABC'): b.plot(x, np.cos(np.radians(x - 120 * (k + 1))), color=PHASE[k]); b.text(120 * (k + 1) - (0 if k < 2 else 8), .8 if k < 2 else .74, n, color=PHASE[k], ha='center', va='center', fontsize=20)
    axis(b, '', r'$\omega t$', x=(0, 370), y=(-1.15, 1.25)); ymark(b, 1, '$+V$'); ymark(b, -1, '$-V$'); b.text(180, 1.62, 'Stator coil outputs', ha='center', va='center', clip_on=False); b.text(180, -1.25, 'Three-phase supply', ha='center', va='center')
    for k in range(3): dim(b, 120 * k, 120 * k + 120, 1.13, '120°')
    for q in (120, 240, 360): b.plot([q, q], [1, 1.2], color=INK, lw=1)
    return f

@fig('EE362/A06_open_circuit_curve')
def occ():
    f, ax = plot(8.6, 5.6, 'Field current $I_f$', 'Open-circuit voltage $E_f$', grid=False); ax.set_xticks([]); ax.set_yticks([]); i = np.linspace(0, 3.2, 300); e = lambda i: .06 + np.where(i < .75, .94 * i, .705 + .52 * (1 - np.exp(-(i - .75) * .94 / .52)))
    ax.axvspan(0, .75, color=GREEN, alpha=.1, lw=0); ax.plot(i, .06 + .94 * i, color=GREY, lw=2, ls=(0, (6, 4))); ax.plot(i, e(i), color=BLUE, lw=3.2); ax.set_xlim(0, 3.3); ax.set_ylim(0, 1.6)
    ax.text(.375, 1.42, 'linear\nregion', color=GREEN, ha='center', va='center'); ax.text(1.72, 1.52, 'air-gap line', color=GREY, ha='left', va='center'); ax.text(2.65, 1.06, 'saturation', color=BLUE, ha='center', va='center'); ax.text(1.75, .5, 'constant speed,\nno load', ha='center', va='center')
    note(ax, 'residual magnetism', (0.01, .06), (.95, .13), ha='left', color=RED); ax.plot(0, .06, 'o', color=RED, ms=9, clip_on=False, zorder=5); return f

def pole2(ax):
    c = (0, 0); R, g, r = 3, 2.17, 2.02; ax.add_patch(Circle(c, R, fc=STEEL, ec=INK, lw=1.7)); ax.add_patch(Circle(c, g, fc='white', ec=INK, lw=1.7)); th = 60    # the N pole points to the upper left
    for s, i in ((1, 1), (-1, -1)): ax.add_patch(Rectangle((s * 2.4 - .24, -.24), .48, .48, fc='white', ec=INK, lw=1.6, zorder=2)); cond(ax, s * 2.4, 0, .19, 0, RED, 3)
    t = np.linspace(np.pi / 2 + .52, np.pi / 2 - .52, 30); cap = [(r * np.cos(q), r * np.sin(q)) for q in t]; w = .55; T = [(-w, 1.3), (cap[0][0], 1.4), *cap, (cap[-1][0], 1.4), (w, 1.3)]; hub = [(.95 * np.cos(q), .95 * np.sin(q)) for q in np.linspace(np.pi / 2 - .62, -np.pi / 2 + .62, 25)]
    ax.add_patch(Polygon(rot(T + hub + [(-x, -y) for x, y in T] + [(-x, -y) for x, y in hub], th), fc=STEEL_SIDE, ec=INK, lw=1.7, joinstyle='round', zorder=2)); ax.add_patch(Circle(c, .13, fc='white', ec=INK, lw=1.6, zorder=3))
    for x in (.79, -.79):
        for y in (1.07, -1.07):
            q = rot([(x - .19, y - .19), (x + .19, y - .19), (x + .19, y + .19), (x - .19, y + .19)], th); ax.add_patch(Polygon(q, fc=COPPER, ec=INK, lw=1.5, zorder=3)); cond(ax, *rot((x, y), th)[0], .15, -np.sign(x), INK, 4)
    for s in (1, -1):
        x = [s * v for v in (.27, .27, .27, .27, .6, 1.6, 2.6 * np.cos(np.radians(20)), 2.6 * np.cos(np.radians(-20)), 1.6, .6, .27, .27, .27, .27)]; y = [0, .7, 1.4, 2.0, 2.45, 2.1, 2.6 * np.sin(np.radians(20)), -2.6 * np.sin(np.radians(20)), -2.1, -2.45, -2.0, -1.4, -.7, 0]
        from scipy.interpolate import splprep, splev
        q = np.array(splev(np.linspace(0, 1, 300), splprep([x, y], s=0, per=1, k=3)[0])).T; q = rot(q, th); ax.plot(q[:, 0], q[:, 1], color=BLUE, lw=1.6, ls=(0, (5, 3)), zorder=3.5)
        midarrow(ax, *rot([(s * .27, -.1), (s * .27, .7)], th), .5, BLUE); midarrow(ax, *rot([(s * 2.63, .2), (s * 2.63, -.2)], th), .5, BLUE)
    for p, n in (((0, 1.62), 'N'), ((0, -1.62), 'S')): ax.text(*rot(p, th)[0], n, ha='center', va='center', fontsize=15, zorder=5)
    ax.text(-3.3, 0, '$a$', color=RED, ha='center', va='center', fontsize=19); ax.text(3.4, 0, '$-a$', color=RED, ha='center', va='center', fontsize=19)
def pole4(ax):
    R, g, r = 3, 2.17, 2.02; ax.add_patch(Circle((0, 0), R, fc=STEEL, ec=INK, lw=1.7)); ax.add_patch(Circle((0, 0), g, fc='white', ec=INK, lw=1.7))
    for q, n in ((180, '$a_1$'), (90, '$-a_1$'), (0, '$a_2$'), (-90, '$-a_2$')):
        p = 2.4 * np.array([np.cos(np.radians(q)), np.sin(np.radians(q))]); ax.add_patch(Rectangle(p - .24, .48, .48, fc='white', ec=INK, lw=1.6, zorder=2)); cond(ax, *p, .19, 0, RED, 3); ax.text(*(p * (3.36 if q % 180 == 0 else 3.3) / 2.4), n, color=RED, ha='center', va='center', fontsize=19)
    t = np.linspace(np.pi / 2 + .42, np.pi / 2 - .42, 30); cap = [(r * np.cos(q), r * np.sin(q)) for q in t]; w = .46; A = [(-w, w), (-w, 1.45), (cap[0][0], 1.55), *cap, (cap[-1][0], 1.55), (w, 1.45)]; P = np.r_[A, rot(A, -90), rot(A, 180), rot(A, 90)]
    ax.add_patch(Polygon(P, fc=STEEL_SIDE, ec=INK, lw=1.7, joinstyle='round', zorder=2))
    for q, n in ((180, 'N'), (90, 'S'), (0, 'N'), (-90, 'S')): p = 1.72 * np.array([np.cos(np.radians(q)), np.sin(np.radians(q))]); ax.text(*p, n, ha='center', va='center', fontsize=15, zorder=5)
    for sx in (1, -1):
        for sy in (1, -1):
            i = 1 if (sx, sy) in ((1, 1), (-1, -1)) else -1
            for x, y in ((.68, 1.14), (1.14, .68)): ax.add_patch(Rectangle((sx * x - .19, sy * y - .19), .38, .38, fc=COPPER, ec=INK, lw=1.4, zorder=3)); cond(ax, sx * x, sy * y, .15, i, INK, 4)
            from scipy.interpolate import splprep, splev
            x = [.23, .23, .4, 1.1, 1.82, 2.3, 2.05, 1.3, .5, .25, .23]; y = [1.1, .5, .25, .23, .23, .75, 1.75, 2.3, 2.42, 1.9, 1.1]; q = splev(np.linspace(0, 1, 300), splprep([x, y], s=0, per=1)[0]); ax.plot(sx * q[0], sy * q[1], color=BLUE, lw=1.6, ls=(0, (5, 3)), zorder=3.5)
            midarrow(ax, (sx * .23, sy * 1.35), (sx * .23, sy * .85), .5, BLUE); midarrow(ax, (sx * .85, sy * .23), (sx * 1.35, sy * .23), .5, BLUE)
@fig('EE362/A06_2pole_4pole')
def poles():
    f = plt.figure(figsize=(11, 7.8))
    for k, fn in enumerate((pole2, pole4)):
        a = f.add_axes([.02 + .5 * k, .4, .46, .6]); a.set_xlim(-3.9, 3.9); a.set_ylim(-3.6, 3.6); a.set_aspect('equal'); a.axis('off'); fn(a)
        b = f.add_axes([.05 + .5 * k, .03, .42, .34]); b.axis('off'); x = np.linspace(0, 2 * np.pi, 600); m = k + 1; b.plot(x, np.sin(m * x), color=BLUE); b.plot(x, np.cos(m * x), color=RED); axis(b, '', r'$\theta_m$', y=(-1.05, 1.05), x=(0, 2 * np.pi))
        for q in range(1, 5):
            z = q * np.pi / 2; b.plot([z, z], [-.05, .05], color=INK, lw=1.4); N = {1: r'\pi/2', 2: r'\pi', 3: r'3\pi/2', 4: r'2\pi'}[q]; E = {1: r'\pi/2', 2: r'\pi', 3: r'3\pi/2', 4: r'2\pi'}[q] if m == 1 else {1: r'\pi', 2: r'2\pi', 3: r'3\pi', 4: r'4\pi'}[q]
            b.text(z, -1.42, f'${N}$', ha='center', va='center', fontsize=15); b.text(z, -1.78, f'${E}$', ha='center', va='center', fontsize=15, color=RED)
        b.text(-.12, -1.42, r'$\theta_m$', ha='right', va='center', fontsize=16); b.text(-.12, -1.78, r'$\omega t$', ha='right', va='center', fontsize=16, color=RED); b.text(.95 if m == 1 else .28, 1.2, r'$B(\theta)$', color=BLUE, ha='left', va='center', fontsize=17); b.text(np.pi * (1.72 if m == 1 else .98), 1.2, r'$e(\omega t)$', color=RED, ha='center', va='center', fontsize=17); b.set_ylim(-1.95, 1.4)
    return f

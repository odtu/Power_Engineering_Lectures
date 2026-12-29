"""Package C3: EE361/14, 16, 17. Motor family in cross-sections, linear and rotary motion, one torque from two slopes, open-circuit test"""
from B04_lib import *

TOOTH = '#c3cad4'
def body(ax, c, r, fc=STEEL, z=2, lw=1.6): ax.add_patch(Circle(c, r, fc=fc, ec=INK, lw=lw, zorder=z))
def slots(ax, c, n, r, cols, rs=.15, a0=0., signs=None, z=4):
    """round slots with their conductors on the radius r"""
    for k in range(n):
        a = np.radians(a0 + 360 * k / n); col = cols[k % len(cols)]
        if col: sign(ax, c[0] + r * np.cos(a), c[1] + r * np.sin(a), signs[k % len(signs)] if signs else 1, r=rs, color=col, z=z)
def stator(ax, c, ri=1.18, ro=1.95): body(ax, c, ro); body(ax, c, ri, 'white')
def cage(ax, c, r=1.08):
    body(ax, c, r, TOOTH)
    for k in range(16): a = 2 * np.pi * k / 16; ax.add_patch(Circle((c[0] + .86 * r * np.cos(a), c[1] + .86 * r * np.sin(a)), .1, fc=COPPER, ec=INK, lw=1.1, zorder=3))
    body(ax, c, .28, STEEL_SIDE, 3)

@fig('EE361/C3_motor_types')
def motor_types():
    f, ax = canvas(17, 8.7, (-.3, 25.3), (-2.25, 10.8)); X = [2.2, 7.4, 12.5, 17.6, 22.8]; Y = 1.95; H = lambda x, y, s, col=INK, w=3.4: box(ax, x - w / 2, y - .42, w, .84, s, color=col, fontsize=18)
    def tree(x, y, kids):
        m = y - .42 - .38; wire(ax, (x, y - .42), (x, m)); wire(ax, (min(k[0] for k in kids + [(x, 0)]), m), (max(k[0] for k in kids + [(x, 0)]), m))
        for a, b in kids: wire(ax, (a, m), (a, b), head=True)
    top = 4.05; xa, xi = (X[1] + (X[2] + X[3]) / 2) / 2, (X[2] + X[3]) / 2
    tree(12.5, 10.2, [(X[0], top), (xa, 8.82), (X[4], top)]); tree(xa, 8.4, [(X[1], top), (xi, 7.02)]); tree(xi, 6.6, [(X[2], top), (X[3], top)])
    H(12.5, 10.2, 'Motor', w=2.6); H(xa, 8.4, 'AC motor'); H(xi, 6.6, 'Induction motor', w=4.3)
    for x, s, col in ((X[0], 'DC motor', RED), (X[1], 'Synchronous motor', INK), (X[2], '3-phase induction', INK), (X[3], '1-phase induction', INK), (X[4], 'Special motor', INK)): ax.text(x, -.42, s, ha='center', va='center', fontsize=19, fontweight='bold', color=col)
    for x, s in zip(X, ('commutator switches\nthe rotor current', 'the magnet follows\nthe rotating field', 'the field induces the\ncurrent of the rotor bars', 'main winding and\nstarting winding', 'no winding on the rotor:\nonly iron teeth')): ax.text(x, -1.45, s, ha='center', va='center', fontsize=16, color=GREY)
    # dc: poles with field coils, armature, commutator, brushes
    c = (X[0], Y); body(ax, c, 1.95); body(ax, c, 1.68, 'white')
    for k in (-1, 1):
        shoe = np.r_[ring_pts(1.08, -50, 50), [(1.36, .62), (1.36, .4), (1.74, .4), (1.74, -.4), (1.36, -.4), (1.36, -.62)]] * (k, 1); ax.add_patch(Polygon(shoe + np.array(c), fc=STEEL, ec=INK, lw=1.4, zorder=2.5))
        for t in (1, -1): ax.add_patch(Rectangle((c[0] + k * 1.53 - .15, c[1] + t * .56 - .13), .3, .26, fc=COPPER, ec=INK, lw=1.1, zorder=3))
    body(ax, c, 1.0, TOOTH, 2.6)
    for k in range(10): a = np.radians(18 + 36 * k); x, y = .82 * np.cos(a), .82 * np.sin(a); sign(ax, c[0] + x, c[1] + y, -1 if x < -.01 else 1, r=.13, z=4)
    body(ax, c, .5, COPPER, 3, 1.2); [ax.plot([c[0] + .22 * np.cos(a), c[0] + .5 * np.cos(a)], [c[1] + .22 * np.sin(a), c[1] + .5 * np.sin(a)], color='white', lw=1.4, zorder=3.1) for a in np.radians(np.arange(0, 360, 36))]; body(ax, c, .2, STEEL_SIDE, 3.2, 1.2)
    for t in (1, -1): ax.add_patch(Rectangle((c[0] - .1, c[1] + (.5 if t > 0 else -.74)), .2, .24, fc='#444444', ec=INK, lw=1, zorder=5))
    # three-phase stators: a, -c, b, -a, c, -b
    P3, S3 = [RED, BLUE, ORANGE, RED, BLUE, ORANGE], [1, -1, 1, -1, 1, -1]; c = (X[1], Y); stator(ax, c); slots(ax, c, 6, 1.42, P3, .17, 0, S3); body(ax, c, 1.08, TOOTH); d = 60
    for t, col, s in ((d, '#e79aa7', 'N'), (d + 180, '#9db4dd', 'S')): ax.add_patch(Wedge(c, 1.08, t - 65, t + 65, width=.5, fc=col, ec=INK, lw=1.4, zorder=3)); a = np.radians(t); ax.text(c[0] + .83 * np.cos(a), c[1] + .83 * np.sin(a), s, ha='center', va='center', fontsize=16, fontweight='bold', zorder=5)
    body(ax, c, .28, STEEL_SIDE, 3); c = (X[2], Y); stator(ax, c); slots(ax, c, 6, 1.42, P3, .17, 0, S3); cage(ax, c)
    for x in X[1:3]: turn(ax, (x, Y), 1.72, 60, 118, GREEN, 3, 6)
    c = (X[3], Y); stator(ax, c)
    for a, s in ((-18, 1), (0, 1), (18, 1), (162, -1), (180, -1), (198, -1)): sign(ax, c[0] + 1.42 * np.cos(np.radians(a)), c[1] + 1.42 * np.sin(np.radians(a)), s, r=.17, color=RED, z=4)
    for a, s in ((90, 1), (270, -1)): sign(ax, c[0] + 1.42 * np.cos(np.radians(a)), c[1] + 1.42 * np.sin(np.radians(a)), s, r=.15, color=ORANGE, z=4)
    cage(ax, c)
    # switched reluctance: 6 stator teeth, 4 rotor teeth, phase A on (horizontal)
    c = np.array((X[4], Y)); body(ax, c, 1.95); body(ax, c, 1.6, 'white')
    for k in range(6):
        a = np.radians(60 * k); R = np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]]); on = k % 3 == 0
        ax.add_patch(Polygon((np.r_[ring_pts(1.0, -14, 14), [(1.66, .25), (1.66, -.25)]] @ R.T)[[*range(60), 60, 61]] + c, fc=STEEL, ec=STEEL, lw=1, zorder=2.5)); q = np.array([(1.585, -.25), (1.0 * np.cos(np.radians(14)), -.242), *ring_pts(1.0, -14, 14), (1.585, .25)]) @ R.T + c; ax.plot(q[:, 0], q[:, 1], color=INK, lw=1.4, zorder=2.6)
        for t in (1, -1): ax.add_patch(Polygon(np.array([(1.12, t * .28), (1.5, t * .28), (1.5, t * .5), (1.12, t * .5)]) @ R.T + c, fc=RED if on else '#e8cfae', ec=INK, lw=1.1, zorder=3))
    r = []
    for k in range(4): r += [*ring_pts(.95, 90 * k - 14 - 22, 90 * k + 14 - 22, 12), *ring_pts(.5, 90 * k + 30 - 22, 90 * k + 60 - 22, 12)]
    ax.add_patch(Polygon(np.array(r) + c, fc=TOOTH, ec=INK, lw=1.6, joinstyle='round', zorder=3)); body(ax, c, .2, STEEL_SIDE, 4, 1.2); turn(ax, c, .36, 120, 245, GREEN, 2.6, 6)
    return f

@fig('EE361/C3_linear_rotary')
def linear_rotary():
    f, ax = canvas(9.4, 8.6, (-.2, 11.2), (-.55, 10)); G = 5.95
    ax.plot([.2, 10.8], [G, G], color=INK, lw=2.2); [ax.plot([x, x - .28], [G, G - .28], color=GREY, lw=1.2) for x in np.arange(.6, 10.9, .45)]
    ax.add_patch(Polygon([(1, G), (3.1, G), (3.1, G + 1.6), (1, G + 1.6)], fc='white', ec=LIGHT, lw=1.6, ls=(0, (5, 4)))); solid(ax, [(4.6, G), (6.7, G), (6.7, G + 1.6), (4.6, G + 1.6)], depth=(.6, .4)); ax.text(5.65, G + .8, 'm', ha='center', va='center', fontsize=20, style='italic')
    vec(ax, (7.3, G + 1.0), (9.5, G + 1.0), '', GREEN, lw=5); ax.text(7.55, G + 1.45, '$F$ = 100 N', color=GREEN, fontsize=18)
    vec(ax, (4.6, G + 2.45), (6.6, G + 2.45), '', RED, lw=3); ax.text(6.8, G + 2.45, '$v$ = 2 m/s', color=RED, va='center', fontsize=18); dim(ax, 1, 4.6, G + .28, ''); ax.text(3.85, G + .55, '$x$', fontsize=20, ha='center')
    ax.text(.2, 9.75, 'Linear', fontweight='bold', fontsize=20, va='center'); ax.text(10.9, G - .95, r'$P = 100 \cdot 2$ = 200 W', ha='right', fontsize=19)
    y = 2.1; ax.text(.2, 4.4, 'Rotational', fontweight='bold', fontsize=20, va='center'); cylinder(ax, .9, 3.3, y, .32, z=2); cylinder(ax, 3.2, 6.1, y, 1.45, z=3); cylinder(ax, 6.1, 8.2, y, .32, z=4)
    for x0, r, col, s, lab, w in ((7.1, 1.05, RED, 1, r'$\omega$ = 157 rad/s', 3), (1.9, 1.05, GREEN, 1, '$T$ = 10 N·m', 5)):
        q = np.radians(np.linspace(-150, 95, 90)); P = np.c_[x0 + .38 * r * np.cos(q), y + r * np.sin(q)]; vis = P[:-4]; ax.plot(vis[:, 0], vis[:, 1], color=col, lw=w, zorder=6 if s else 1); ax.annotate('', P[-1], P[-8], arrowprops=dict(arrowstyle='-|>', color=col, lw=w, mutation_scale=24, shrinkA=0, shrinkB=0), zorder=6)
        ax.text(x0 + (.5 if col == RED else -.2), y + 1.42 if col == RED else y - 1.45, lab, color=col, fontsize=18, ha='left' if col == RED else 'center', va='center')
    for a in (1.75, 6.95): ax.add_patch(Rectangle((a, y - .32), .75, .64, fc=STEEL, ec='none', zorder=6.9)); [ax.plot([a, a + .75], [y + k * .32] * 2, color=INK, lw=1.6, zorder=7) for k in (1, -1)]      # the far half of the round arrow passes behind the shaft
    ax.text(5.0, y, '$J$', ha='center', va='center', fontsize=22, zorder=8); ax.text(10.9, -.15, r'$P = 10 \cdot 157$ = 1571 W', ha='right', fontsize=19); return f

@fig('EE361/C3_two_slopes')
def two_slopes():
    """L = 0.3 + 0.2 cos 2 theta (H), N = 100, 5 A, at 30 degrees: both formulas give the same torque"""
    th = np.linspace(-90, 90, 721); r = np.radians(th); N, I, a = 100., 5., 30.; L = lambda q: .3 + .2 * np.cos(2 * np.radians(q)); dL = -.4 * np.sin(2 * np.radians(a)); R = lambda q: N * N / L(q) / 1e3; phi = N * I / (R(a) * 1e3); dR = -N * N / L(a) ** 2 * dL
    print('T from L', .5 * I * I * dL, 'T from R', -.5 * phi ** 2 * dR, 'phi', phi, 'dR', dR); f, axs = plt.subplots(2, 1, figsize=(8.6, 8.4), sharex=True, gridspec_kw=dict(hspace=.24)); f.subplots_adjust(top=.84)
    for ax, y, s, col, n, u in ((axs[0], R, dR / 1e3, BLUE, r'$\mathcal{R}(\theta)$  (1000/H)', (0, 110)), (axs[1], L, dL, PURPLE, r'$L(\theta)$  (H)', (0, .62))):
        ax.spines[['top', 'right']].set_visible(False); ax.grid(color=SOFT); ax.set_axisbelow(True); ax.plot(th, y(th), color=col, lw=3); d = 26; k = np.array((a - d, a + d)); ax.plot(k, y(a) + s * np.radians(k - a), color=RED, lw=3); ax.plot(a, y(a), 'o', color=RED, ms=11, zorder=6); ax.set_ylim(*u); ax.set_xlim(-90, 90); ax.set_xticks(range(-90, 91, 30)); ax.set_ylabel(n, color=col); ax.axvline(a, color=GREY, ls=(0, (5, 4)), lw=1.3)
    axs[0].text(-62, 88, r'slope +21.7 per rad, $\Phi$ = 20 mWb' + '\n' + r'$T = -\frac{1}{2}\Phi^2\,\frac{d\mathcal{R}}{d\theta}$ = $-$4.3 N·m', color=RED, va='center', fontsize=17, bbox=dict(fc='white', ec='none', pad=2)); axs[1].text(-58, .09, r'slope $-$0.35 H per rad, $i$ = 5 A' + '\n' + r'$T = \frac{1}{2}i^2\,\frac{dL}{d\theta}$ = $-$4.3 N·m', color=RED, va='center', fontsize=17, bbox=dict(fc='white', ec='none', pad=2)); axs[1].set_xlabel(r'Rotor angle $\theta$ (degrees)')
    from matplotlib.patches import Ellipse
    for t in (-90, -45, 0, 30, 90):
        q = axs[0].inset_axes([t - 17, 1.06, 34, .36], transform=axs[0].get_xaxis_transform()); q.set_xlim(-1.7, 1.7); q.set_ylim(-1.7, 1.7); q.set_aspect('equal'); q.axis('off'); on = t == 30
        for k in (-1, 1): q.add_patch(Rectangle((-.5, k * 1.4 - .3), 1, .6, fc=STEEL, ec=INK, lw=1.2))
        q.add_patch(Ellipse((0, 0), 2.0, .8, angle=90 - t, fc='#f3b8c1' if on else STEEL_TOP, ec=RED if on else INK, lw=2 if on else 1.4))
    return f

@fig('EE361/C3_open_circuit')
def open_circuit():
    f, ax = canvas(10.4, 6.6, (0, 13.4), (-.2, 8.3)); y = 2.3
    def machine(x0, x1, r, fc, end, z=2):
        for x in (x0 + .35, x1 - 1.05): ax.add_patch(Polygon([(x, y - r + .25), (x + .7, y - r + .25), (x + .9, .35), (x - .2, .35)], fc=STEEL_SIDE, ec=INK, lw=1.5, zorder=z - .1))
        cylinder(ax, x0, x1, y, r, fc=fc, end=end, z=z)
        for k in np.linspace(-.72, .72, 7): ax.plot([x0 + .75, x1 - .35], [y + k * r] * 2, color=INK, lw=.8, alpha=.45, zorder=z + .25)
    ax.plot([0, 13.2], [.35, .35], color=INK, lw=2); machine(.9, 4.5, 1.5, '#f3cf9f', '#fbe7cd'); cylinder(ax, 4.6, 7.4, y, .24, z=3); cylinder(ax, 5.55, 6.05, y, .55, fc=STEEL_SIDE, z=3.3); cylinder(ax, 6.05, 7.7, y, .24, z=3.6)
    machine(7.9, 12.0, 1.5, STEEL, STEEL_TOP, 4.2)
    q = np.radians(np.linspace(-140, 120, 80)); P = np.c_[6.75 + .3 * np.cos(q), y + .82 * np.sin(q)]; ax.plot(P[:-4, 0], P[:-4, 1], color=GREEN, lw=3, zorder=3.4); ax.annotate('', P[-1], P[-7], arrowprops=dict(arrowstyle='-|>', color=GREEN, lw=3, mutation_scale=20, shrinkA=0, shrinkB=0), zorder=5); ax.text(6.35, y + 1.35, '1500 rpm', color=GREEN, ha='center', fontsize=18)
    ax.text(2.6, 4.2, 'drive motor', ha='center', color=ORANGE, fontsize=18)
    solid(ax, [(9.1, 3.72), (10.9, 3.72), (10.9, 4.5), (9.1, 4.5)], depth=(.35, .25), z=5)
    for x in (9.55, 10.45): ax.add_patch(Circle((x, 4.12), .13, fc='white', ec=INK, lw=1.8, zorder=6))
    wire(ax, (9.55, 4.25), (9.55, 5.3), (7.7, 5.3), (7.7, 6.9), (9.3, 6.9)); wire(ax, (10.45, 4.25), (10.45, 5.3), (12.3, 5.3), (12.3, 6.9), (10.7, 6.9)); [l.set_zorder(6) for l in ax.lines[-2:]]
    ax.add_patch(Circle((10, 6.9), .72, fc='white', ec=INK, lw=2.2, zorder=6)); ax.text(10, 6.9, 'V', ha='center', va='center', fontsize=22, zorder=7); ax.text(8.95, 7.25, '+', color=BLUE, fontsize=19, ha='center'); ax.text(11.05, 7.25, '−', color=BLUE, fontsize=19, ha='center'); ax.text(10, 7.95, '190 V = $E_a$', color=BLUE, ha='center', fontsize=19, va='center'); ax.text(7.45, 6.1, '$I_a$ = 0', color=RED, ha='right', va='center', fontsize=19); ax.text(9.9, y, 'machine under test', ha='center', va='center', fontsize=16, zorder=7, bbox=dict(fc=STEEL, ec='none', pad=2)); return f

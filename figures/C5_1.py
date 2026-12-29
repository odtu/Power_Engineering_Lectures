"""EE362 lectures 1 and 2: energy conversion device instead of a box, linear and rotary force, three torque terms."""
from kit import *
MU = 4e-7 * np.pi
MINUS = '\u2212'
def _axes(f, r, x, y):
    a = f.add_axes(r); a.set_xlim(*x); a.set_ylim(*y); a.set_aspect('equal'); a.axis('off'); return a
def relay(ax, x0, y0, g, s=1., turns=7, lead=1.1, flux=True):
    """C core with winding and a movable iron plate at the distance g (3D); returns the ends of the leads and the x of the plate"""
    P = lambda *q: [(x0 + s * a, y0 + s * b) for a, b in q]; D = (.95 * s, .65 * s)
    solid(ax, P((3 + g, 0), (3.85 + g, 0), (3.85 + g, 3.8), (3 + g, 3.8)), depth=D, z=2)
    solid(ax, P((0, 0), (3, 0), (3, .95), (.95, .95), (.95, 2.85), (3, 2.85), (3, 3.8), (0, 3.8)), depth=D, z=3)
    q = coil3d(ax, x0, .95 * s, y0 + 1.02 * s, y0 + 2.78 * s, turns, D, lw=4.2 * s, lead=lead * s, z=3)
    if flux:
        for k in (0, .22): a, b, c, d = .36 + k, 3.42 - k, 3.44 - k, .36 + k; p = P((a, d), (3.62 + g - k, d), (3.62 + g - k, c), (a, c), (a, d)); ax.plot(*zip(*p), color=GREEN, lw=1.8, zorder=3.15)
        m = P((1.7, 3.42), (2.1, 3.42)); ax.annotate('', m[1], m[0], arrowprops=dict(arrowstyle='-|>', color=GREEN, lw=1.8, mutation_scale=18, shrinkA=0, shrinkB=0), zorder=3.2)
        m = P((2.1, .38), (1.7, .38)); ax.annotate('', m[1], m[0], arrowprops=dict(arrowstyle='-|>', color=GREEN, lw=1.8, mutation_scale=18, shrinkA=0, shrinkB=0), zorder=3.2)
    return q
def bar(r, w, th, n=14):
    """iron bar with round ends, turned by th degrees clockwise from the vertical"""
    a = np.arcsin(w / r); t = np.linspace(np.pi / 2 + a, np.pi / 2 - a, n); p = [(r * np.cos(q), r * np.sin(q)) for q in t]; p += [(-x, -y) for x, y in p]; c, s = np.cos(np.radians(th)), np.sin(np.radians(th)); return [(x * c + y * s, -x * s + y * c) for x, y in p]
def round_solid(ax, pts, z, small, **kw):
    """solid with curved faces: the thin strips of a curve get no edges, only the curve behind is drawn"""
    n = len(ax.patches); solid(ax, pts, z=z, **kw)
    for p in list(ax.patches)[n:]:
        if not isinstance(p, Polygon): continue
        v = p.get_xy()
        if np.hypot(*(v[1] - v[0])) < small: p.set_edgecolor(p.get_facecolor()); p.set_linewidth(.8); ax.plot(*zip(v[2], v[3]), color=INK, lw=1.6, zorder=z + .01)
def reluct(ax, x0, y0, th, s=1., i2=False, lead=1.1):
    """core with a turning iron bar between two round poles (3D); centre of the rotor returned"""
    R = 1.22; cx, cy = 3.3, 2.15; h = .72; a = np.degrees(np.arccos(h / R)); t = np.radians(np.linspace(180 - a, a, 20)); up = [(cx + R * np.cos(q), cy + R * np.sin(q)) for q in t]; dn = [(cx + R * np.cos(q), cy - R * np.sin(q)) for q in t[::-1]]
    P = lambda q: [(x0 + s * u, y0 + s * v) for u, v in q]; D = (.95 * s, .65 * s)
    round_solid(ax, P([(0, 0), (cx + h, 0), *dn, (cx - h, .85), (.95, .85), (.95, 3.45), (cx - h, 3.45), *up, (cx + h, 4.3), (0, 4.3)]), 3, .2 * s, depth=D)
    round_solid(ax, P([(cx + u, cy + v) for u, v in bar(1.1, .42, th)]), 3.04, .2 * s, depth=D, fc='#aeb6c2', side='#8f98a6')
    q = coil3d(ax, x0, .95 * s, y0 + 1.15 * s, y0 + 3.15 * s, 7, D, lw=4.2 * s, lead=lead * s, z=3); return q, (x0 + s * cx, y0 + s * cy)
def term(ax, p, l, dx=-.32):
    ax.plot(*p, 'o', mfc='white', mec=INK, mew=1.8, ms=9, zorder=9); ax.text(p[0] + dx, p[1], l, ha='center', va='center', fontsize=20, color=BLUE)
def curl(ax, c, r, a0, a1, color, lw=3):
    t = np.radians(np.linspace(a0, a1, 40)); x, y = c[0] + r * np.cos(t), c[1] + r * np.sin(t); ax.plot(x[:-3], y[:-3], color=color, lw=lw, zorder=8); ax.annotate('', (x[-1], y[-1]), (x[-5], y[-5]), arrowprops=dict(arrowstyle='-|>', color=color, lw=lw, mutation_scale=22, shrinkA=0, shrinkB=0), zorder=8)
def ledger(ax, xs, y, rows):
    """three quantities on one line, with = and + between them"""
    for x, (f, t, c) in zip(xs, rows): ax.text(x, y, f, ha='center', va='center', fontsize=25, color=c); ax.text(x, y - .62, t, ha='center', va='center', fontsize=18, color=c)
    for a, b, k in zip(xs[:-1], xs[1:], '=+'): ax.text((a + b) / 2, y, k, ha='center', va='center', fontsize=26)

@fig('EE362/C5_energy_link')
def energy_link():
    f, ax = canvas(14, 6.3, (-3.2, 10.8), (-1.95, 4.75)); (lo, hi) = relay(ax, 1.2, 0, .75, lead=2.2)
    ax.add_patch(FancyBboxPatch((.55, -.35), 6.6, 5.05, boxstyle='round,pad=0,rounding_size=.15', fc='#f1f7f1', ec=GREEN, lw=1.8, ls=(0, (6, 4)), zorder=0))
    term(ax, hi, '+'); term(ax, lo, MINUS); vec(ax, (-.75, hi[1] + .28), (.25, hi[1] + .28), '$i$', RED, .5, (0, 14)); ax.text(-1.95, 1.9, r'$\lambda,\ e$', color=BLUE, ha='center', va='center', fontsize=25)
    ax.text(-1.95, 3.9, 'Electrical\nterminal', ha='center', va='center', fontsize=20); ax.text(9.35, 3.9, 'Mechanical\nterminal', ha='center', va='center', fontsize=20)
    ax.add_patch(Rectangle((6.75, 1.98), 3.1, .24, fc=STEEL_SIDE, ec=INK, lw=1.6, zorder=2.6)); ax.add_patch(Rectangle((9.8, 1.72), .16, .76, fc=STEEL_SIDE, ec=INK, lw=1.6, zorder=2.6))
    ax.annotate('', (7.45, 2.72), (9.25, 2.72), arrowprops=dict(arrowstyle='-|>', color=PURPLE, lw=4.5, mutation_scale=30, shrinkA=0, shrinkB=0)); ax.text(8.4, 3.12, r'$f_{fld}$', color=PURPLE, ha='center', va='center', fontsize=25)
    vec(ax, (9.25, 1.45), (7.85, 1.45), '$x$', INK, .5, (0, -15), lw=2); ax.text(3.85, -.62, 'lossless magnetic energy storage system', color=GREEN, ha='center', va='center', fontsize=18)
    ledger(ax, (-1.6, 3.85, 9.0), -1.3, ((r'$i\,d\lambda$', '', RED), (r'$dW_{fld}$', '', GREEN), (r'$f_{fld}\,dx$', '', PURPLE))); return f

@fig('EE362/C5_energy_link2')
def energy_link2():
    f, ax = canvas(14, 6.3, (-3.2, 10.8), (-1.95, 4.75)); th = 32; (q, c) = reluct(ax, 1.35, .05, th, lead=2.35); lo, hi = q
    ax.add_patch(FancyBboxPatch((.55, -.35), 6.6, 5.4, boxstyle='round,pad=0,rounding_size=.15', fc='#f1f7f1', ec=GREEN, lw=1.8, ls=(0, (6, 4)), zorder=0)); ax.set_ylim(-1.95, 5.15)
    term(ax, hi, '+'); term(ax, lo, MINUS); vec(ax, (-.75, hi[1] + .28), (.25, hi[1] + .28), '$i_1$', RED, .5, (0, 15)); ax.text(-1.75, 2.2, r'$\lambda_1$', color=BLUE, ha='center', va='center', fontsize=25)
    u = np.array([np.sin(np.radians(th)), np.cos(np.radians(th))]); n = np.array([u[1], -u[0]]); c = np.array(c); w = []                    # rotor winding: strands across the front of the bar
    from kit import _tube
    for k in range(5): m = c + u * (-.44 + .22 * k); _tube(ax, [tuple(m - .5 * n - .05 * u), tuple(m + .5 * n + .05 * u)], RED, 4, 3.3); w.append(m)
    a, b = w[-1] + .5 * n + .05 * u, w[0] - .5 * n - .05 * u; px = 7.75
    _tube(ax, [tuple(a), (a[0] + .75, a[1]), (px, 3.0)], RED, 3.4, 3.25); _tube(ax, [tuple(b), (b[0] + .1, b[1] - .3), (5.95, 1.15), (px, 1.15)], RED, 3.4, 3.02)
    term(ax, (px, 3.0), '+', .36); term(ax, (px, 1.15), MINUS, .36); ax.annotate('', (6.35, 3.3), (7.35, 3.3), arrowprops=dict(arrowstyle='-|>', color=RED, lw=2.6, mutation_scale=20, shrinkA=0, shrinkB=0)); ax.text(6.85, 3.62, '$i_2$', color=RED, ha='center', va='center', fontsize=FS + 4, zorder=9); ax.text(7.95, 2.08, r'$\lambda_2$', color=BLUE, ha='center', va='center', fontsize=25)
    ax.plot([c[0], c[0] + 1.75 * u[0]], [c[1], c[1] + 1.75 * u[1]], color=INK, lw=1.4, ls=(0, (6, 4)), zorder=8); ax.plot([c[0], c[0]], [c[1], c[1] + 1.95], color=INK, lw=1.4, ls=(0, (6, 4)), zorder=8); curl(ax, c, 1.62, 88, 90 - th + 3, INK, 1.8); ax.text(c[0] + .3, c[1] + 1.3, r'$\theta$', ha='center', va='center', fontsize=23, zorder=9)
    ax.text(-1.95, 4.3, 'Electric\nterminal 1', ha='center', va='center', fontsize=20); ax.text(8.6, 4.3, 'Electric\nterminal 2', ha='center', va='center', fontsize=20)
    g = np.array([9.75, 2.05]); ax.add_patch(Circle(g, .3, fc=STEEL_SIDE, ec=INK, lw=1.8)); curl(ax, g, .72, 215, -40, PURPLE, 4); ax.text(9.75, 3.12, r'$T_{fld},\ \theta$', color=PURPLE, ha='center', va='center', fontsize=23); ax.text(9.75, 1.0, 'Mechanical\nterminal: shaft', ha='center', va='center', fontsize=18)
    ax.text(3.85, -.62, 'lossless magnetic energy storage system', color=GREEN, ha='center', va='center', fontsize=18)
    ledger(ax, (-1.2, 3.85, 9.0), -1.3, ((r'$i_1\,d\lambda_1+i_2\,d\lambda_2$', '', RED), (r'$dW_{fld}$', '', GREEN), (r'$T_{fld}\,d\theta$', '', PURPLE))); return f

# ---- L(x) and L(theta) with the slope that gives the force
def lin_curve(ax, fs=19):
    N, A = 500, 4e-4; g = np.linspace(.35, 4, 300); L = lambda q: N * N * MU * A / (2 * q * 1e-3) * 1e3; x = 1.5; ax.plot(g, L(g), color=BLUE); s = -L(x) / x; d = .85; ax.plot([x - d, x + d], [L(x) - s * -d * -1, L(x) + s * d], color=PURPLE, lw=3); ax.plot(x, L(x), 'o', color=PURPLE, ms=10)
    ax.set_xlim(0, 4.1); ax.set_ylim(0, 130); ax.set_xlabel('gap $x$ (mm)'); ax.set_ylabel('$L$ (mH)', color=BLUE); ax.text(1.95 if fs > 17 else 1.75, 72, r'slope $\dfrac{dL}{dx}$ gives $F$', color=PURPLE, va='center', fontsize=fs); print('lin', L(x), 'mH, slope', s, 'mH/mm, F at 1 A', .5 * s, 'N')
def rot_curve(ax, fs=19):
    t = np.linspace(-90, 90, 300); L = lambda q: 60 + 20 * np.cos(np.radians(2 * q)); x = 40; ax.plot(t, L(t), color=BLUE); s = -40 * np.sin(np.radians(2 * x)) * np.pi / 180; d = 26; ax.plot([x - d, x + d], [L(x) - s * d, L(x) + s * d], color=PURPLE, lw=3); ax.plot(x, L(x), 'o', color=PURPLE, ms=10)
    ax.set_xlim(-90, 90); ax.set_ylim(30, 104); ax.set_xticks(range(-90, 91, 45)); ax.set_xticklabels(['\u221290°', '\u221245°', '0', '45°', '90°']); ax.set_xlabel(r'rotor angle $\theta$'); ax.set_ylabel('$L$ (mH)', color=BLUE); ax.text(12 if fs > 17 else -30, 95, r'slope $\dfrac{dL}{d\theta}$ gives $T$', color=PURPLE, va='center', ha='left', fontsize=fs) ; print('rot', L(x), s * 180 / np.pi, 'mH/rad')
def _chart(f, r): a = f.add_axes(r); a.spines[['top', 'right']].set_visible(False); a.grid(color=SOFT, lw=1.2); a.set_axisbelow(True); return a
def lin_dev(ax):
    relay(ax, 0, 0, .8, lead=.9); ax.add_patch(Rectangle((5.6, 1.98), .8, .24, fc=STEEL_SIDE, ec=INK, lw=1.6, zorder=2.6)); dim(ax, 3, 3.8, -.3, '$x$', above=False); ax.plot([3, 3], [-.45, 0], color=INK, lw=1); ax.plot([3.8, 3.8], [-.45, 0], color=INK, lw=1)
    ax.annotate('', (5.75, 2.75), (7.35, 2.75), arrowprops=dict(arrowstyle='-|>', color=PURPLE, lw=4.5, mutation_scale=28, shrinkA=0, shrinkB=0)); ax.text(6.6, 3.15, '$F$', color=PURPLE, ha='center', va='center', fontsize=25); ax.text(-.75, 3.15, '$I$', color=RED, ha='center', va='center', fontsize=23)
def rot_dev(ax):
    q, c = reluct(ax, 0, 0, 40, lead=.9); u = np.array([np.sin(np.radians(40)), np.cos(np.radians(40))]); c = np.array(c); ax.plot([c[0], c[0] + 2.0 * u[0]], [c[1], c[1] + 2.0 * u[1]], color=INK, lw=1.4, ls=(0, (6, 4)), zorder=8); ax.plot([c[0], c[0]], [c[1] - 1.9, c[1] + 2.0], color=INK, lw=1.4, ls=(0, (6, 4)), zorder=8); curl(ax, c, 1.7, 88, 53, INK, 1.8); ax.text(c[0] + .48, c[1] + 1.36, r'$\theta$', ha='center', va='center', fontsize=23, zorder=9)
    curl(ax, c, 1.75, -12, 28, PURPLE, 4.5); ax.text(c[0] + 2.1, c[1] + .15, '$T$', color=PURPLE, ha='center', va='center', fontsize=25); ax.text(-.75, 3.55, '$I$', color=RED, ha='center', va='center', fontsize=23)
@fig('EE362/C5_linear')
def linear():
    f = plt.figure(figsize=(8, 7.6)); lin_dev(_axes(f, [.02, .48, .96, .52], (-1.4, 7.6), (-.95, 4.6))); lin_curve(_chart(f, [.13, .1, .84, .35])); return f
@fig('EE362/C5_rotary')
def rotary():
    f = plt.figure(figsize=(8, 7.6)); rot_dev(_axes(f, [.02, .47, .96, .53], (-1.9, 7.1), (-.1, 5.05))); rot_curve(_chart(f, [.13, .1, .84, .34])); return f
@fig('EE362/C5_linear_row')
def linear_row():
    f = plt.figure(figsize=(9.2, 3.7)); lin_dev(_axes(f, [0, .0, .56, 1], (-1.2, 7.6), (-.95, 4.6))); lin_curve(_chart(f, [.64, .2, .35, .74]), 17); return f
@fig('EE362/C5_rotary_row')
def rotary_row():
    f = plt.figure(figsize=(9.2, 3.7)); rot_dev(_axes(f, [0, .0, .56, 1], (-1.3, 7.1), (-.1, 5.05))); rot_curve(_chart(f, [.64, .2, .35, .74]), 17); return f

@fig('EE362/C5_tries')
def tries():
    """a relay closes at constant flux: gap 2, 1 and 0.2 mm; R = 2g/(mu0 A) + iron, L = N^2/R, W = Phi^2 R / 2 with Phi = 0.2 mWb"""
    N, A, PHI, RI = 500, 4e-4, 2e-4, .35e6; G = (2, 1, .2); R = [2 * g * 1e-3 / MU / A + RI for g in G]; L = [N * N / r * 1e3 for r in R]; W = [.5 * PHI ** 2 * r * 1e3 for r in R]; print('tries', np.round(np.array(R) / 1e6, 2), np.round(L), np.round(W, 1))
    f = plt.figure(figsize=(9.4, 7.4))
    for k, (g, s) in enumerate(zip(G, (1.15, .62, .12))):
        a = _axes(f, [.115 + .295 * k, .62, .3, .38], (-.5, 6.2), (-1.0, 4.7)); relay(a, 0, 0, s, lead=.45, turns=6); a.text(3 + s / 2, -.55, f'{g} mm', ha='center', va='center', fontsize=18)
    for j, (v, n, c, fm, u) in enumerate(((W, '$W_{magnetic}$', GREEN, '{:.0f}', ' mJ'), (L, '$L$', BLUE, '{:.0f}', ' mH'), (R, r'$\mathcal{R}$', ORANGE, '{:.1f}', r' MA/Wb'))):
        y = .43 - .19 * j; f.text(.0, y + .06, n, fontsize=23, color=c, ha='left', va='center')
        for k in range(3): a = f.add_axes([.155 + .295 * k, y, .27, .13]); a.axis('off'); a.set_xlim(0, 1); a.set_ylim(0, 1); w = v[k] / max(v) * .98; a.add_patch(Rectangle((0, .0), .98, .42, fc=SOFT)); a.add_patch(Rectangle((0, .0), w, .42, fc=c)); a.text(0, .72, fm.format(v[k] / (1e6 if j == 2 else 1)) + u, fontsize=18, color=INK, va='center', fontweight='bold')
    return f

# ---- small two-pole machines, seen from the front; stator axis upright, rotor turned clockwise by th
def ring(ax, c, R=1.25, th=35, st='round', ro='round', i1=0, i2=0, field=None):
    c = np.array(c, float); ri, rr = .74 * R, (.67 if st == 'round' else .56) * R; ax.add_patch(Circle(c, R, fc=STEEL, ec=INK, lw=1.8)); ax.add_patch(Circle(c, ri if st == 'round' else .86 * R, fc='white', ec=INK, lw=1.6)); M = np.radians(-th); rot = lambda p: [c + np.array([x * np.cos(M) - y * np.sin(M), x * np.sin(M) + y * np.cos(M)]) for x, y in p]
    if st == 'sal':
        for s in (1, -1): t = np.linspace(np.pi / 2 - .75, np.pi / 2 + .75, 20); ax.add_patch(Polygon([c + s * R * np.array(q) for q in [(.2, .885), (.2, .74), (.5, .57), *[(.61 * np.cos(k), .61 * np.sin(k)) for k in t], (-.5, .57), (-.2, .74), (-.2, .885)]], fc=STEEL, ec=INK, lw=1.6)); ax.add_patch(Rectangle(c + np.array([-.19 * R, .85 * R if s > 0 else -.9 * R]), .38 * R, .05 * R, fc=STEEL, ec='none', zorder=1.5))
    if ro == 'round': ax.add_patch(Circle(c, rr, fc=STEEL_SIDE, ec=INK, lw=1.7))
    else:
        t = np.linspace(np.pi / 2 + .72, np.pi / 2 - .72, 24); T = [(-.2 * R, .36 * R), *[(rr * np.cos(q), rr * np.sin(q)) for q in t], (.2 * R, .36 * R)]; ax.add_patch(Polygon(rot(T + [(-x, -y) for x, y in T]), fc=STEEL_SIDE, ec=INK, lw=1.7, joinstyle='round'))
    def cd(p, d, col, r=.075):
        ax.add_patch(Circle(p, r * R, fc='white', ec=col, lw=1.8, zorder=6)); q = .62 * r * R
        if d > 0: ax.add_patch(Circle(p, .38 * r * R, fc=col, ec='none', zorder=7))
        elif d < 0: ax.plot([p[0] - q, p[0] + q], [p[1] - q, p[1] + q], color=col, lw=1.8, zorder=7); ax.plot([p[0] - q, p[0] + q], [p[1] + q, p[1] - q], color=col, lw=1.8, zorder=7)
    if i1:
        for s in (-1, 1):
            for b in (-20, 0, 20) if st == 'round' else (0,): q = np.radians((180 if s < 0 else 0) + b); cd(c + .87 * R * np.array([np.cos(q), np.sin(q)]) if st == 'round' else c, -s, RED)
    if i2:
        for s in (-1, 1):
            for b in (-1, 0, 1): q = np.radians((180 if s < 0 else 0) + 22 * b); cd(rot([(.8 * rr * np.cos(q), .8 * rr * np.sin(q)) if ro == 'round' else (s * .3 * R, .2 * R * b)])[0], -s, BLUE)
    if i1: ax.annotate('', c + np.array([0, .62 * R]), c, arrowprops=dict(arrowstyle='-|>', color=RED, lw=3.4, mutation_scale=20, shrinkA=0, shrinkB=0), zorder=8)
    if i2: ax.annotate('', rot([(0, .9 * rr)])[0], c, arrowprops=dict(arrowstyle='-|>', color=BLUE, lw=3.4, mutation_scale=20, shrinkA=0, shrinkB=0), zorder=8)
    return rot
@fig('EE362/C5_three_terms')
def three_terms():
    f, ax = canvas(8.6, 8.2, (-1.75, 7.1), (-1.5, 7.0)); th = 38
    for y, st, ro, i1, i2, m, t, col in ((5.55, 'round', 'sal', 1, 0, r'$\dfrac{1}{2}\,\dfrac{dL_{11}}{d\theta}\,i_1^2$', 'coil 1 pulls the\nsalient rotor', RED), (2.75, 'sal', 'round', 0, 1, r'$\dfrac{1}{2}\,\dfrac{dL_{22}}{d\theta}\,i_2^2$', 'coil 2 pulls itself to\nthe salient stator', BLUE), (-.05, 'round', 'round', 1, 1, r'$\dfrac{dM}{d\theta}\,i_1i_2$', 'the two coils turn\ntowards each other', PURPLE)):
        ring(ax, (0, y), 1.27, th, st, ro, i1, i2); curl(ax, (0, y), 1.47, 38, 76, PURPLE, 3.6); ax.text(1.38, y + 1.12, '$T$', color=PURPLE, fontsize=22, ha='center', va='center')
        ax.text(2.2, y + .3, m, color=col, fontsize=25, ha='left', va='center'); ax.text(4.35, y + .28, t, fontsize=18, ha='left', va='center')
    return f

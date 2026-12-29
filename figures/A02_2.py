"""Package A02, part 2: EE361/06 to 09, coupling, AC excitation, transformers, laminations."""
from kit import *
import importlib.util, os, kit
_s = importlib.util.spec_from_file_location('A02_1_h', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'A02_1.py')); _k = dict(kit.FIGS); kit.FIGS.clear(); _m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m); kit.FIGS.clear(); kit.FIGS.update(_k)
tube, tip, oval, helix, field = _m.tube, _m.tip, _m.oval, _m.helix, _m.field

def coil3dr(ax, x, w, y0, y1, turns=7, depth=(1.1, .75), color=ORANGE, lw=4, lead=1.4, z=2):
    """like coil3d, for the right-hand limb: the leads leave to the right. A current entering the upper lead drives flux DOWN the limb. Returns lead ends (lower, upper)."""
    p = (y1 - y0) / turns; dx, dy = depth; e = min(.09, .25 * w); T = kit._tube; r = x + w
    for k in range(turns):
        y = y1 - k * p; b = y - p                                                               # front strand from right to left, back, then the side strand returns to the front right edge
        T(ax, ([(r + lead, y)] if k == 0 else []) + [(r, y), (x + .3 * e, y - .3 * p), [(x - e, y - .33 * p), (x - .6 * e, y - .3 * p + .1 * dy)]], color, lw, z + .2 + .02 * k)
        T(ax, [(r + dx - .6 * e, b + dy + .02), [(r + dx + e, b + dy), (r + dx - .2 * e, b + .82 * dy)], (r + .6 * e, b + .04), [(r + .2 * e, b), (r - .2 * e, b - .01)]], color, lw, z + .19 + .02 * k)
    T(ax, [(r, y0), (r + lead, y0)], color, lw, z + .4); return (r + lead, y0), (r + lead, y1)

# ---------- lecture 06, 07 ----------
@fig('EE361/A02_foil')
def foil():
    f, ax = canvas(12, 4.9, (-.1, 14.6), (0, 5.8)); d = .16
    ax.add_patch(Circle((2.1, 3), 1.55, fc='#f6d9b0', ec=INK, lw=1.8)); th = np.linspace(0, 2 * np.pi, 200)
    ax.add_patch(Circle((2.1, 3), 1.55, fc=ORANGE, ec=INK, lw=1.8)); ax.add_patch(Circle((2.1, 3), 1.0, fc='#fdf3e3', ec=GREY, lw=1.4, ls=(0, (4, 3)))); ax.text(2.1, 3, 'hardly any\ncurrent', ha='center', va='center', fontsize=15)
    ax.annotate('', (3.1, 3), (3.65, 3), arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=1.3, mutation_scale=11, shrinkA=0, shrinkB=0)); ax.text(3.38, 3.16, r'$\delta$', ha='center', va='bottom', fontsize=20); ax.text(2.1, .75, 'Solid round conductor,\nmuch thicker than $\\delta$', ha='center', va='center')
    # foil winding: thin layers on both sides of the core limb
    ax.add_patch(Rectangle((8.8, .9), 1.7, 4.2, fc=STEEL, ec=INK, lw=1.8)); ax.text(9.65, 3, 'Core\nlimb', ha='center', va='center')
    for s in (-1, 1):
        for k in range(7): x = (8.8 - .32 - k * .27) if s < 0 else (10.5 + .16 + k * .27); ax.add_patch(Rectangle((x, 1.2), d, 3.6, fc=ORANGE, ec=INK, lw=.9))
    note(ax, 'Copper foil,\nthinner than $\\delta$', (6.75, 4.2), (5.4, 5.2)); note(ax, 'Insulation\nbetween layers', (12.3, 3.9), (13.4, 5.2)); ax.text(9.65, .3, 'Foil conductor: one turn per layer, the whole section carries current', ha='center', va='center'); return f

@fig('EE361/A02_mutual_flux')
def mutual_flux():
    f, ax = canvas(8.8, 8, (-5.7, 5.1), (-4.1, 6)); R, n, p = 1.1, 5, .3; h2 = 3.5
    (a, b) = helix(ax, 0, -p * n / 2, R, .28, p, n, lead=2.2, lw=3.4), helix(ax, 0, h2 - p * n / 2, R, .28, p, n, lead=2.2, lw=3.4)
    loops = [(R, p * (k - (n - 1) / 2)) for k in range(n)]; ax.plot([0, 0], [-4, 5.9], color=BLUE, lw=2, zorder=4)
    for y in (-3, 1.6, 5.4): tip(ax, (0, y), (0, 1), BLUE, 18, 4.2)
    for L in field(loops, (.28, .55, .8, .95), 14, 14):
        x, y = L.T; closed = np.hypot(x[0] - x[-1], y[0] - y[-1]) < .1; i = np.argmax(x) if closed else 0
        for m in (1, -1):
            ax.plot(m * x, y, color=BLUE, lw=2, zorder=4)
            if closed and x.max() < 5: tip(ax, (m * x[i], y[i]), (0, -1), BLUE, 18, 4.2)
            else:
                for q in (-2.6, 1.75, 5.3):
                    j = np.argmin(abs(y - q) + 9 * (x > 4)); 
                    if x[j] < 4: tip(ax, (m * x[j], y[j]), (m * (x[j + 2] - x[j - 2]), y[j + 2] - y[j - 2]), BLUE, 18, 4.2)
    bb = dict(fc='white', ec='none', pad=1.5); ax.text(-3.45, 0, 'Coil 1', ha='right', va='center', bbox=bb, zorder=6); ax.text(-3.45, h2, 'Coil 2', ha='right', va='center', bbox=bb, zorder=6); ax.text(1.45, .1, '$N_1$', va='center', fontsize=20, bbox=bb, zorder=6); ax.text(1.45, h2, r'$N_2\,\Phi_{21}$', va='center', fontsize=20, bbox=bb, zorder=6)
    ax.annotate('', (-2.0, -1.2), (-3.3, -1.2), arrowprops=dict(arrowstyle='-|>', color=RED, lw=2.6, mutation_scale=20)); ax.text(-2.7, -1.62, '$I_1$', color=RED, fontsize=20, ha='center', va='center', bbox=bb, zorder=6); ax.text(.3, -3.7, r'$\vec{B}_1$', color=BLUE, fontsize=20, va='center', bbox=bb, zorder=6)
    ax.set_xlim(-4.9, 4.9); return f

@fig('EE361/A02_twisted_pair')
def twisted():
    f, ax = canvas(13, 5.6, (-2.4, 14.2), (-2.6, 4.6)); ax.plot([0, 12], [3, 3], color=RED, lw=6, solid_capstyle='butt'); ax.text(-.3, 3, 'Power\ncable', ha='right', va='center'); tip(ax, (12.15, 3), (1, 0), RED, 30); ax.text(12.5, 3, '$i$', color=RED, fontsize=20, va='center')
    for x in (2.4, 5.6, 8.8):
        for a, b in ((.32, .85), (.5, 1.35)): oval(ax, (x, 3), a, b, 90, 270, GREY, 1.8, (215,), rev=True, z=1, ls=(0, (2, 2))); oval(ax, (x, 3), a, b, -90, 90, GREY, 1.8, (20,), rev=True, z=5, ls=(0, (2, 2)))
    n, L = 6, 1.7; x0 = 1.0; x = np.linspace(x0, x0 + n * L, 1200); y = .62 * np.sin(np.pi * (x - x0) / L)
    for k in range(n):                                                                          # wires swap at every crossing: alternate which one is on top
        m = (x >= x0 + (k - .5) * L) & (x <= x0 + (k + .5) * L)
        for q, c, z in ((y, BLUE, 2 + (k % 2)), (-y, ORANGE, 3 - (k % 2))): ax.plot(x[m], q[m], color='white', lw=8, zorder=z, solid_capstyle='butt'); ax.plot(x[m], q[m], color=c, lw=4, zorder=z + .1)
    m = x >= x0 + (n - .5) * L; ax.plot(x[m], y[m], color=BLUE, lw=4); ax.plot(x[m], -y[m], color=ORANGE, lw=4)
    ax.plot([0, x0], [-.0, 0], alpha=0); xe = x0 + n * L
    for c, s in ((BLUE, -1), (ORANGE, 1)): ax.plot([-.1, .45, x0], [s * .62, s * .62, 0], color=c, lw=4, solid_joinstyle='round'); ax.plot([xe, xe + .5, xe + 1.2], [0, -s * .62, -s * .62], color=c, lw=4, solid_joinstyle='round')
    ax.text(-.3, 0, 'Signal\ncable', ha='right', va='center'); ax.text(xe + 1.4, 0, 'pick-up\n$\\approx 0$', va='center')
    for k in range(n): oval(ax, (x0 + (k + .5) * L, 0), .33, .27, 25, 335, INK, 1.8, (325,), z=5)
    for k, c in ((1, INK), (2, INK)): ax.plot([x0 + (k + .5) * L, 4.4], [-.75, -1.5], color=c, lw=1.2)
    ax.text(4.4, -1.75, 'induced voltage has the same sense in every loop', ha='center', va='center')
    ax.text(6.2, -2.35, 'Along one wire it alternates $+\\,-\\,+\\,-$ from loop to loop and cancels', ha='center', va='center'); return f

def exc(sat):
    f, ax = plt.subplots(figsize=(12, 4.6)); ax.axis('off'); t = np.linspace(0, 4 * np.pi, 1500); ph = -np.cos(t); i = .78 * (.3 * ph + .7 * ph ** 7) if sat else .8 * ph
    ax.plot([-.3, 4 * np.pi + .3], [0, 0], color=INK, lw=1.4)
    for y, c, n, x, h in ((np.sin(t), BLUE, '$e$', 1.75, 1.13), (ph, GREEN, r'$\Phi$', 3.5, 1.12), (i, RED, '$i$', 3.14, .55 if sat else .62)): ax.plot(t, y, color=c, lw=3); ax.text(x, h, n, color=c, fontsize=22, ha='center', va='center')
    for x, n, c in ((1.2, '$e$ = voltage', BLUE), (5.0, r'$\Phi$ = magnetic flux', GREEN), (9.4, '$i$ = coil current', RED)): ax.text(x, 1.55, n, color=c, fontsize=19, va='center')
    ax.set_ylim(-1.1, 1.75); return f
@fig('EE361/A02_ac_linear')
def ac_linear(): return exc(False)
@fig('EE361/A02_ac_saturated')
def ac_saturated(): return exc(True)

@fig('EE361/Magnetization-curve-of-the-non-linear-inductor')
def mag_curve():
    f, ax = plot(7.6, 6, '$H$ (A/m)', '$B$ (T)'); q = np.array([(0, 0), (8, .04), (20, .17), (35, .5), (50, .85), (68, 1.11), (80, 1.25), (100, 1.36), (115, 1.43), (160, 1.53), (200, 1.59), (300, 1.665), (400, 1.7)]); x = np.linspace(0, 400, 800)
    ax.plot(x, _m.PchipInterpolator(*q.T)(x), color=BLUE, lw=3.2); ax.plot([5, 88], [0, 1.6 + .02], color=RED, lw=2.2, ls=(0, (4, 3))); ax.plot([145, 400], [1.7, 1.715], color=RED, lw=2.2, ls=(0, (4, 3)))
    ax.text(182, 1.76, '$B_{sat}$', ha='center', va='center', fontsize=20); ax.text(280, 1.56, 'Saturation', ha='center', va='center', rotation=5); ax.text(118, 1.25, 'Knee', ha='center', va='center', rotation=40); ax.text(62, .62, 'Linear region', ha='center', va='center', rotation=71)
    ax.set_xlim(0, 405); ax.set_ylim(0, 1.85); ax.set_xticks(range(0, 401, 50)); ax.set_yticks(np.arange(0, 1.81, .2)); return f

# ---------- lecture 08 ----------
@fig('EE361/transformer_symbol', 'EE464/transformer_symbol')
def transformer_symbol():
    f, ax = canvas(9, 5.4, (-5.2, 5.2), (-2.9, 3.6))
    for s, n in ((-1, '1'), (1, '2')):
        k = 8; t = np.linspace(0, k * 2 * np.pi, 1200); y = 1.55 - 3.1 * t / t[-1] - .13 * np.sin(t); x = s * (.62 - .2 * (1 - np.cos(t)))        # loops towards the core
        ax.plot(np.r_[s * 4.2, s * .62, x, s * .62, s * 4.2], np.r_[2.3, 2.3, y, -2.3, -2.3], color=INK, lw=2.4, solid_joinstyle='round'); ax.plot(s * .3, 1.95, 'o', color=INK, ms=10)
        a = -4.4 if s < 0 else 2.9; vec(ax, (a, 2.75), (a + 1.4, 2.75), f'$i_{n}$', RED, at=.5, off=(0, 18)); ax.texts[-1].set_fontsize(22)
        for y, g, z in ((1.85, '+', 20), (-1.85, '\u2212', 20), (0, f'$v_{n}$', 23)): ax.text(s * 4.1, y, g, color=BLUE, ha='center', va='center', fontsize=z)
        ax.text(s * .6, 2.95, f'$N_{n}$', ha='center', va='center', fontsize=22)
    return f

def core_frame(ax, W, H, t, D): solid(ax, [(0, 0), (W, 0), (W, H), (0, H)], [[(t, t), (W - t, t), (W - t, H - t), (t, H - t)]], depth=D)
@fig('EE361/A02_ideal_transformer')
def ideal_transformer():
    f, ax = canvas(13, 6.2, (-4.7, 12.3), (-.7, 7.6)); D = (.9, .6); W, H, t = 6.4, 6, 1.2; core_frame(ax, W, H, t, D)
    m = t / 2; ax.plot([m, W - m, W - m, m, m], [m, m, H - m, H - m, m], color=BLUE, ls=(0, (5, 4)), lw=2, zorder=2.15); tip(ax, (2.6, H - m), (1, 0), BLUE, 20, 4); ax.text(3.6, H - m + .3, r'$\phi$', color=BLUE, ha='center', va='center', fontsize=20, zorder=4)
    lo, hi = coil3d(ax, 0, t, 1.5, 4.5, 6, D, lead=2.7); rl, rh = coil3dr(ax, W - t, t, 1.7, 4.4, 5, D, lead=3.9)
    ax.text(.5, 6.95, 'Primary', ha='center'); ax.text(W + .3, 6.95, 'Secondary', ha='center')
    x = lo[0]; ym = (lo[1] + hi[1]) / 2; wire(ax, lo, (x, ym - .5), color=ORANGE, lw=3); wire(ax, hi, (x, ym + .5), color=ORANGE, lw=3); ax.add_patch(Circle((x, ym), .5, fc='white', ec=INK, lw=2)); s = np.linspace(-.28, .28, 50); ax.plot(x + s, ym + .16 * np.sin(s / .28 * np.pi), color=INK, lw=2); ax.text(x - .75, ym, '$v_1$', color=BLUE, fontsize=20, ha='right', va='center')
    X = rl[0]; Y = (rl[1] + rh[1]) / 2; wire(ax, rl, (X, Y - .7), color=ORANGE, lw=3); wire(ax, rh, (X, Y + .7), color=ORANGE, lw=3); ax.add_patch(Rectangle((X - .2, Y - .7), .4, 1.4, fc='white', ec=INK, lw=2)); ax.text(X + .4, Y, 'Load\n$\\bar{Z}$', va='center')
    A = lambda q, a, b, n, dx: (ax.annotate('', (q, b - .15), (q, a + .15), arrowprops=dict(arrowstyle='<|-|>' if n[1] != 'F' else '-|>', color=BLUE, lw=1.6, mutation_scale=15, shrinkA=0, shrinkB=0), zorder=6), ax.text(q + dx, (a + b) / 2, n, color=BLUE, fontsize=20, ha='center', va='center', zorder=6))
    A(-1.1, lo[1], hi[1], '$e_1$', -.35); A(8.05, rl[1], rh[1], '$e_2$', .4); A(9.35, rl[1], rh[1], '$v_2$', .4)
    A(2.65, 2.6, 4.1, '$F_1$', .42); A(4.55, 2.6, 4.1, '$F_2$', -.42)
    ax.text(2.7, 2.25, '$N_1$', fontsize=20, ha='center', va='center', zorder=6); ax.text(4.6, 2.25, '$N_2$', fontsize=20, ha='center', va='center', zorder=6)
    ax.plot(-.35, hi[1] + .4, 'o', color=INK, ms=10); ax.plot(W + D[0] + .35, rh[1] + .4, 'o', color=INK, ms=10)
    vec(ax, (-2.3, hi[1] + .35), (-1.2, hi[1] + .35), '$i_1$', RED, at=.5, off=(0, 14)); vec(ax, (8.4, rh[1] + .35), (9.5, rh[1] + .35), '$i_2$', RED, at=.5, off=(0, 14)); return f

# ---------- lecture 09 ----------
@fig('EE361/A02_core_flux')
def core_flux():
    f, ax = canvas(11.4, 7.2, (-3.4, 10.9), (-1.5, 7.9)); D = (.9, .6); W, H, t = 6.6, 6, 1.5; core_frame(ax, W, H, t, D)
    from matplotlib.patches import FancyBboxPatch as FB
    for k in (.35, .75, 1.15): ax.add_patch(FB((k + .3, k + .3), W - 2 * k - .6, H - 2 * k - .6, boxstyle='round,pad=.3,rounding_size=.45', fc='none', ec=BLUE, lw=1.8, ls=(0, (6, 3)), zorder=2.15))
    for k in (.35, .75, 1.15): tip(ax, (3.4, H - k), (1, 0), BLUE, 15, 4); tip(ax, (3.2, k), (-1, 0), BLUE, 15, 4)
    lo, hi = coil3d(ax, 0, t, 1.8, 4.3, 7, D, lead=2.6); rl, rh = coil3dr(ax, W - t, t, 1.8, 4.3, 7, D, lead=2.8)
    # leakage: leaves the limb, returns through air next to the winding
    for k, (xo, y0, y1) in enumerate(((-.55, 1.35, 4.7), (-.95, 1.05, 5.0))):
        for m in (1, -1):
            c = lambda x: x if m > 0 else W - x; q = .35 + .1 * k; sh = 0 if m > 0 else 0
            xs = [q, q, xo if m > 0 else xo - .95, xo if m > 0 else xo - .95, q, q]; ax.plot([c(v) for v in xs], [2, y0, y0, y1, y1, 4], color=GREEN, lw=1.8, ls=(0, (2, 2)), zorder=2.6, solid_joinstyle='round')
            tip(ax, (c(xs[2]), .65), (0, -1), GREEN, 15, 7) if False else tip(ax, (c(xs[2]), 3.35), (0, -1 if m > 0 else 1), GREEN, 15, 7)
    ar = lambda n, p, q, c=INK: ax.annotate(n, p, q, color=c, ha='center', va='center', arrowprops=dict(arrowstyle='-|>', color=c, lw=1.6, mutation_scale=16), zorder=8)
    ar('Core', (3.6, 6.35), (3.9, 7.55)); ar('Primary winding', (.6, 4.35), (-.7, 7.2), ORANGE); ar('Secondary winding', (6.1, 4.35), (8.6, 7.2), ORANGE); ar('Leakage flux', (-.75, 1.0), (-1.7, -.6), GREEN); ar('Main flux', (3.3, .3), (3.3, -1.0), BLUE)
    return f

ISO = lambda x, d, y: (.81 * x + .78 * d, -.45 * x + .46 * d + y)
def face(ax, pts, c, z=2, lw=1.4, ec=INK, **k): ax.add_patch(Polygon([ISO(*p) for p in pts], fc=c, ec=ec, lw=lw, joinstyle='round', zorder=z, **k))
@fig('EE361/eddy_lamination')
def eddy_pendulum():
    f, ax = canvas(10.6, 7.6, (-.8, 11.2), (-2.6, 6.9)); w, g, H, h, Dp = 1.05, .95, 2.2, .75, 1.25; T = 2 * w + g
    for case, ox in ((0, 0), (1, 5.6)):
        P = lambda x, d, y: (ISO(x, d, y)[0] + ox, ISO(x, d, y)[1]); F = lambda pts, c, z=2, lw=1.4, ec=INK, **k: ax.add_patch(Polygon([P(*p) for p in pts], fc=c, ec=ec, lw=lw, joinstyle='round', zorder=z, **k))
        F([(w, 0, h), (w, Dp, h), (w, Dp, H), (w, 0, H)], STEEL_SIDE, 2); F([(w, 0, h), (w + g, 0, h), (w + g, Dp, h), (w, Dp, h)], '#a3aab6', 1.9)
        F([(0, 0, H), (w, 0, H), (w, Dp, H), (0, Dp, H)], STEEL_TOP, 2.1); q = w + g
        F([(q, 0, H), (T, 0, H), (T, Dp, H), (q, Dp, H)], STEEL_TOP, 4); F([(T, 0, 0), (T, Dp, 0), (T, Dp, H), (T, 0, H)], STEEL_SIDE, 4)
        F([(0, 0, 0), (T, 0, 0), (T, 0, H), (q, 0, H), (q, 0, h), (w, 0, h), (w, 0, H), (0, 0, H)], '#8d95a3', 4)
        for x, n in ((w / 2, 'S'), (q + w / 2, 'N')): ax.text(*P(x - (.12 if n == 'S' else 0), Dp * (.72 if n == 'S' else .5), H), n, ha='center', va='center', zorder=7, fontsize=20)
        xp = w + g / 2; yp, L, s = 5.75, 3.55, .62; dp = Dp / 2
        def plate(th, z, dash):
            th = np.radians(th); e, n = np.array([np.sin(th), -np.cos(th)]), np.array([np.cos(th), np.sin(th)]); at = lambda u, v: P(xp, dp + u * e[0] + v * n[0], yp + u * e[1] + v * n[1]); ls = (0, (4, 3)) if dash else '-'
            ax.plot(*zip(at(0, 0), at(L - s, 0)), color='#8a5a1f', lw=6, zorder=z, solid_capstyle='butt'); ax.plot(*zip(at(0, 0), at(L - s, 0)), color='#e0b978', lw=3.5, zorder=z + .01, ls=ls)
            ax.add_patch(Polygon([at(L - s, -s), at(L - s, s), at(L + s, s), at(L + s, -s)], fc='#f3dfb8', ec='#8a5a1f' if not dash else INK, lw=1.8, ls=ls, zorder=z + .02))
            if case == 0:
                a = np.radians(np.linspace(35, 325, 80)); q = np.array([at(L - .38 * np.sin(t), .38 * np.cos(t)) for t in a]); ax.plot(*q.T, color=RED, lw=2.4, zorder=z + .03); tip(ax, q[-1], q[-1] - q[-4], RED, 18, z + .04)
            else:
                for v in np.linspace(-.42, .42, 5): ax.add_patch(Polygon([at(L - .45, v - .055), at(L - .45, v + .055), at(L + .45, v + .055), at(L + .45, v - .055)], fc=INK if not dash else '#6b5a3c', ec='none', zorder=z + .03))
            return at
        A0, A1 = -26, (-6, 27)[case]; a1 = plate(A1, 3, True) if case == 0 else plate(A1, 1, True); a0 = plate(A0, 6, False)
        ax.add_patch(Polygon([np.array(P(xp, dp, yp)) + q for q in ((-.95, -.1), (.95, .5), (.95, .95), (-.95, .35))], fc='#d9b27a', ec='#8a5a1f', lw=1.4, zorder=5)); ax.plot(*P(xp, dp, yp), 'o', color=INK, ms=11, zorder=8); ax.text(P(xp, dp, yp)[0] + .4, P(xp, dp, yp)[1] - .35, 'Pivot', va='center')
        arc = np.array([P(xp, dp + 1.5 * np.sin(t), yp - 1.5 * np.cos(t)) for t in np.radians(np.linspace(A0 + 2, A1 - 3, 40))]); ax.plot(*arc.T, color=INK, lw=1.8, zorder=7); tip(ax, arc[-1], arc[-1] - arc[-3], INK, 18, 7)
        if case: u = np.radians(A1); s0 = np.array(a1(L, .7)); v = np.array(P(0, np.cos(u), np.sin(u))) - np.array(P(0, 0, 0)); ax.annotate('', s0 + 1.1 * v, s0, arrowprops=dict(arrowstyle='-|>', color=GREEN, lw=3.2, mutation_scale=24), zorder=8); ax.text(*(s0 + 1.35 * v), r'$\mathbf{v}$', color=GREEN, fontsize=22, ha='center', va='center')
        ax.text(P(T / 2, 0, 0)[0], -2.35, ('(a)', '(b)')[case], ha='center', va='center')
    return f

@fig('EE361/eddy_lamination2')
def eddy_lam2():
    f, ax = canvas(11.4, 6, (-.2, 13.4), (-.9, 6.1)); h = 3.2; y = 2.6
    def lp(cx, a, b, n=''):
        t = np.radians(np.linspace(235, -55, 120)); e = lambda v: np.sign(v) * abs(v) ** .8; X, Y = cx + a * e(np.cos(t)), y + h / 2 + b * e(np.sin(t)); ax.plot(X, Y, color=RED, lw=2.2); tip(ax, (X[-1], Y[-1]), (X[-1] - X[-4], Y[-1] - Y[-4]), RED, 17); n and ax.text(cx, y + h / 2, '$i$', color=RED, ha='center', va='center', fontsize=19)
    for x, k, w, n in ((.4, 1, 2.6, 'Solid\ncore'), (5, 2, 2.6, 'Thick\nlaminations'), (9.8, 6, 2.6, 'Thin\nlaminations')):
        q = w / k
        for j in range(k): ax.add_patch(Rectangle((x + j * q, y), q, h, fc=STEEL if j == 0 else 'white', ec=INK, lw=1.6)); lp(x + (j + .5) * q, .3 * q if k > 1 else .8, .8 if k == 1 else 1.0 if k == 2 else 1.25, 'i' if j == 0 and k < 6 else '')
        ax.text(x + w / 2, y - .65, n, ha='center', va='center', fontsize=19, linespacing=1.05)
    ax.annotate('', (12.6, .55), (.4, .55), arrowprops=dict(arrowstyle='simple,head_length=1.5,head_width=2,tail_width=.9', fc=RED, ec='none', mutation_scale=20)); ax.text(6.5, -.35, 'Decreasing eddy losses', color=RED, ha='center', va='center', fontsize=20); return f

@fig('EE361/transformer_core')
def transformer_core():
    f, ax = canvas(15, 6, (-1.6, 18.3), (-1.3, 6.9)); wd = lambda x, w: [ax.add_patch(Rectangle((x + k * w / 2, 1.1), w / 2, 2.6, fc=c, ec=INK, lw=1.4, hatch='///', zorder=3)) for k, c in enumerate(('#f0b65f', '#d98a2b'))]
    plt.rcParams['hatch.linewidth'] = .6
    def core(x, W, legs, t):
        ax.add_patch(Rectangle((x, 0), W, 4.8, fc=STEEL, ec=INK, lw=1.8)); [ax.add_patch(Rectangle((a, t), b - a, 4.8 - 2 * t, fc='white', ec=INK, lw=1.8, zorder=2)) for a, b in legs]
        ax.text(x + W / 2, 4.42, 'CORE', ha='center', va='center', fontsize=15, zorder=5, bbox=dict(fc=STEEL, ec='none', pad=1.5))
    D = lambda *p: ax.plot(*zip(*p), color=BLUE, lw=1.8, ls=(0, (5, 3)), zorder=2.5); T = lambda p, d: tip(ax, p, d, BLUE, 17, 4)
    core(0, 4.6, [(.8, 3.8)], .8); D((.4, .4), (4.2, .4), (4.2, 4.42), (.4, 4.42), (.4, .4)); [T(*q) for q in (((.4, 1.6), (0, -1)), ((.4, 3.4), (0, -1)), ((2.4, .4), (1, 0)), ((4.2, 1.6), (0, 1)), ((4.2, 3.4), (0, 1)), ((3.7, 4.42), (-1, 0)))]
    for x in (-1.1, .9, 2.6, 4.7): wd(x, 1.0 if x not in (.9, 2.6) else 1.1)
    ax.text(-1.0, 4.05, 'HV', ha='center', va='center', fontsize=15); ax.text(-.4, .75, 'LV', ha='center', va='center', fontsize=15); ax.text(1.3, 5.5, r'$\Phi$', color=BLUE, ha='center', va='center', fontsize=20); ax.plot([1.3, 1.1], [5.2, 4.45], color=BLUE, lw=1.1, zorder=5)
    x = 7.7; core(x, 4.6, [(x + .5, x + 1.8), (x + 2.8, x + 4.1)], .6); wd(x + .62, 1.06); wd(x + 2.92, 1.06); c = x + 2.3
    for s in (-1, 1): D((c + s * .17, .3), (c + s * 2.05, .3), (c + s * 2.05, 4.42), (c + s * .17, 4.42), (c + s * .17, .3)); [T(*q) for q in (((c + s * 2.05, 1.6), (0, -1)), ((c + s * 2.05, 3.4), (0, -1)), ((c + s * .17, 1.8), (0, 1)), ((c + s * .17, 3.3), (0, 1)), ((c + s * 1.1, .3), (-s, 0)))]; ax.text(c + s * 2.85, 2.4, r'$\Phi/2$', color=BLUE, ha='center', va='center')
    ax.text(c + .6, 5.5, r'$\Phi$', color=BLUE, ha='center', va='center', fontsize=20); ax.plot([c + .5, c + .17], [5.2, 4.1], color=BLUE, lw=1.1, zorder=5)
    ax.text(6.1, 5.75, 'Primary and secondary\nwindings', ha='center', va='center', fontsize=16); [ax.plot([a, b], [5.3, e], color=INK, lw=1.1, zorder=6) for a, b, e in ((5.6, 5.1, 3.4), (5.3, 3.3, 3.5), (6.6, x + .9, 3.4), (6.9, x + 1.4, 3.5))]
    ax.text(6.15, -.55, 'Magnetic lines\nof flux', ha='center', va='center', fontsize=16, color=BLUE); [ax.plot([a, b], [-.12, e], color=BLUE, lw=1.1, zorder=6) for a, b, e in ((5.2, 4.1, .4), (7.1, c - 1.6, .3))]
    ax.text(2.0, -.55, 'Core-type construction', ha='center', va='center', fontsize=16); ax.text(c + .2, -.55, 'Shell-type construction', ha='center', va='center', fontsize=16)
    # laminated stack and one E and I sheet pulled out to the front
    S = lambda x, d, y: (14.35 + .62 * x + .62 * d, 2.2 - .4 * x + .3 * d + y); P = lambda pts, c, z, lw=1.3: ax.add_patch(Polygon([S(*p) for p in pts], fc=c, ec=INK, lw=lw, joinstyle='round', zorder=z)); W, H, t, d = 3, 3, .5, 2.6
    P([(W, 0, 0), (W, d, 0), (W, d, H), (W, 0, H)], STEEL_SIDE, 2); P([(0, 0, H), (W, 0, H), (W, d, H), (0, d, H)], STEEL_TOP, 2); P([(0, 0, 0), (W, 0, 0), (W, 0, H), (0, 0, H)], STEEL, 2)
    for k in np.linspace(0, d, 14)[1:-1]: ax.plot(*zip(S(0, k, H), S(W, k, H), S(W, k, 0)), color=INK, lw=.7, zorder=2.1)
    for a in (t, 2 * t + .5 + .5): P([(a, 0, t), (a + .5 + .0, 0, t), (a + .5, 0, H - t), (a, 0, H - t)], '#8d95a3', 2.2)
    e = -1.55; P([(0, e, t), (t, e, t), (t, e, H - t), (t + .5, e, H - t), (t + .5, e, t), (2 * t + 1, e, t), (2 * t + 1, e, H - t), (W - t, e, H - t), (W - t, e, t), (W, e, t), (W, e, H), (0, e, H)], STEEL_TOP, 4); P([(0, e, -.35), (W, e, -.35), (W, e, t - .35), (0, e, t - .35)], STEEL_TOP, 4)
    ax.text(14.9, 6.35, 'Laminated\nsteel core', ha='center', va='center', fontsize=16); ax.plot([15.5, 16.2], [5.8, 5.2], color=INK, lw=1.1, zorder=6); ax.text(13.6, -.75, 'Individual\nlaminations', ha='center', va='center', fontsize=16); ax.plot([13.7, 13.9], [-.3, .9], color=INK, lw=1.1, zorder=6); return f

@fig('EE361/A02_eddy_brake')
def eddy_brake():
    f, ax = canvas(11, 5.2, (.2, 14.4), (.4, 7)); Q = lambda x, d, y=0: (1.0 + x + .75 * d, 1.0 + .62 * d - .0 * x + y)
    ax.add_patch(Polygon([Q(0, 0), Q(8.4, 0), Q(8.4, 0, -.3), Q(0, 0, -.3)], fc=STEEL, ec=INK, lw=1.5)); ax.add_patch(Polygon([Q(8.4, 0), Q(8.4, 4), Q(8.4, 4, -.3), Q(8.4, 0, -.3)], fc=STEEL_SIDE, ec=INK, lw=1.5)); ax.add_patch(Polygon([Q(0, 0), Q(8.4, 0), Q(8.4, 4), Q(0, 4)], fc=STEEL_TOP, ec=INK, lw=1.8))
    # sheet moves right, field down: under the pole the current flows to the back; it returns on both sides
    for s, x0 in ((-1, 3.1), (1, 5.3)):
        for a, b in ((.45, .55), (.75, 1.0), (1.05, 1.45)):
            t = np.linspace(0, 2 * np.pi, 160); q = np.array([Q(x0 + s * (a - .35) * .45 + a * np.cos(u), 2 + b * np.sin(u)) for u in t]); ax.plot(*q.T, color=RED, lw=2.2, zorder=3)
            for u in (0, 80): d = q[u + 1] - q[u - 1 if u else -2]; d = d if s < 0 else -d; tip(ax, q[u], d, RED, 15, 3.1)
    c, e = 4.2, (.95, 1.0); B = [(c - e[0], 2 - e[1]), (c + e[0], 2 - e[1]), (c + e[0], 2 + e[1]), (c - e[0], 2 + e[1])]; y0, y1 = 1.7, 3.1
    for p in [(c + a * .8, 2 + b * .8) for a in (-1, 0, 1) for b in (1, -1)]: ax.annotate('', Q(*p), Q(*p, y0 + .05), arrowprops=dict(arrowstyle='-|>', color=BLUE, lw=2.2, mutation_scale=17, shrinkA=0, shrinkB=0), zorder=4)
    F = lambda i, j, col: ax.add_patch(Polygon([Q(*B[i], y0), Q(*B[j], y0), Q(*B[j], y1), Q(*B[i], y1)], fc=col, ec=INK, lw=1.6, zorder=5)); F(0, 1, '#b9c4d6'); F(1, 2, '#98a5bb'); ax.add_patch(Polygon([Q(*b, y1) for b in B], fc='#dfe6f2', ec=INK, lw=1.6, zorder=5)); ax.text(*Q(c, 2 - e[1], (y0 + y1) / 2), 'N', fontsize=24, ha='center', va='center', zorder=6)
    ax.text(*Q(c + 1.25, 2.9, 1.0), '$B$', color=BLUE, fontsize=22, va='center'); ax.text(*Q(1.05, 2), '$I$', color=RED, fontsize=22, ha='center', va='center')
    for x, d in ((2.55, 0), (5.85, 1)): p = Q(x, 2); ax.annotate('', (p[0], p[1] + (.75 if not d else -.75)), (p[0], p[1] - (.0 if not d else -.0)), arrowprops=dict(arrowstyle='-|>', color=GREEN, lw=3.6, mutation_scale=20, shrinkA=0, shrinkB=0), zorder=4.5)
    for d in (.9, 3.0): p = Q(8.9, d); ax.annotate('', (p[0] + 1.5, p[1]), p, arrowprops=dict(arrowstyle='-|>', color=INK, lw=4.5, mutation_scale=28), zorder=4)
    ax.text(*Q(9.1, 2.0), '$v$', fontsize=22, va='center'); note(ax, 'field of the\neddy currents', (Q(2.55, 2)[0] - .05, Q(2.55, 2)[1] + .55), (1.7, 5.2), GREEN); return f

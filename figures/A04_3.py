"""Package A04, machines and drives: armature reaction (computed field), motor with load, electric powertrain, locomotives"""
from kit import *
from matplotlib.patches import Ellipse, FancyArrowPatch, PathPatch, Wedge
from matplotlib.path import Path
import functools

# ---------- magnetic field of a two-pole DC machine: div(nu grad A) = -J on a square grid ----------
RG, GAP, HALF, BODY, YI, YO = 1.0, .09, 56, .62, 2.75, 3.25     # rotor radius, air gap, half pole arc (deg), half height of the pole body, yoke radii
CON = [q + s for q in (0, 180) for s in (-60, -36, -12, 12, 36, 60)]     # angles of the 12 conductors
@functools.lru_cache(None)
def solve(shift=0, n=561):
    """A of the field winding (N left, S right) and of the armature (left side into the page, right side out), as functions on the grid"""
    from scipy.sparse import coo_matrix
    from scipy.sparse.linalg import splu
    g = np.linspace(-3.5, 3.5, n); h = g[1] - g[0]; X, Y = np.meshgrid(g, g)
    def iron(X, Y): r = np.hypot(X, Y); a = np.abs(np.degrees(np.arctan2(Y, X))); return (r < RG) | (r > RG + GAP) & (r < 1.42) & (np.minimum(a, 180 - a) < HALF) | (r > 1.3) & (r < YI + .05) & (abs(Y) < BODY) | (r > YI) & (r < YO)
    o = (np.arange(6) - 2.5) / 6 * h; part = sum(iron(X + dx, Y + dy) for dx in o for dy in o) / 36        # iron share of every cell, so that the round gap has no steps
    r = np.hypot(X, Y); a = np.degrees(np.arctan2(Y, X)); ax_ = np.abs(X)
    u = (a + shift + 180) % 360 - 180; con = np.zeros_like(X)                       # armature currents as a thin layer on the rotor surface, 78 degrees to both sides of the brush axis normal
    for m, c in (((abs(u) < 78) & (r > RG) & (r < RG + .03), 1), ((abs(u) > 102) & (r > RG) & (r < RG + .03), -1)): con[m] = c / m.sum()
    fld = np.zeros_like(X); w = (ax_ > 1.6) & (ax_ < 2.4)
    for s in (1, -1): m = w & (s * Y > BODY + .06) & (s * Y < BODY + .3); fld[m] = s / m.sum() * 2
    mu = 1 / (part / 1500 + 1 - part); N = n * n; idx = np.arange(N).reshape(n, n); I, J, V = [], [], []; D = np.zeros(N)
    for p, q, k in ((idx[:, :-1], idx[:, 1:], 2 / (mu[:, :-1] + mu[:, 1:])), (idx[:-1], idx[1:], 2 / (mu[:-1] + mu[1:]))):
        p, q, k = p.ravel(), q.ravel(), k.ravel(); I += [p, q]; J += [q, p]; V += [-k, -k]; np.add.at(D, p, k); np.add.at(D, q, k)
    edge = np.zeros((n, n), bool); edge[[0, -1]] = True; edge[:, [0, -1]] = True; D[edge.ravel()] += 1e6
    M = coo_matrix((np.concatenate(V + [D]), (np.concatenate(I + [np.arange(N)]), np.concatenate(J + [np.arange(N)]))), shape=(N, N)).tocsc(); lu = splu(M)
    return g, lu.solve(fld.ravel()).reshape(n, n), lu.solve(con.ravel()).reshape(n, n)
def gapfield(g, A, r=RG + GAP / 2, m=721):
    """radial flux density in the middle of the air gap: B_r = dA/dtheta / r"""
    from scipy.interpolate import RectBivariateSpline
    t = np.linspace(0, 2 * np.pi, m); a = RectBivariateSpline(g, g, A).ev(r * np.sin(t), r * np.cos(t)); return t, np.gradient(a, t) / r
def norm():
    """factors that make the average gap field of the field winding 1, and the armature currents 1 per conductor in the same unit"""
    g, F, C = solve(); t, b = gapfield(g, F); k = np.cos(t) > np.cos(np.radians(45)); return 1 / np.mean(b[k])
def lines(ax, g, A, lv, col, arrows=(), ext=2.05, lw=1.5, z=3):
    k = (abs(g) < ext + .1); G = g[k]; Q = A[np.ix_(k, k)]; X, Y = np.meshgrid(G, G); Q = np.ma.array(Q, mask=(abs(X) > ext) | (np.hypot(X, Y) > 1.44) & (abs(Y) > BODY + .02))
    ax.contour(G, G, Q, levels=lv, colors=col, linewidths=lw, linestyles='solid', zorder=z)
    from scipy.interpolate import RectBivariateSpline
    s = RectBivariateSpline(g, g, A)
    for x, y in arrows:
        u = np.array([s.ev(y, x, dx=1), -s.ev(y, x, dy=1)]); u /= np.hypot(*u); ax.annotate('', (x + .08 * u[0], y + .08 * u[1]), (x - .08 * u[0], y - .08 * u[1]), arrowprops=dict(arrowstyle='-|>', color=col, mutation_scale=20, lw=1, shrinkA=0, shrinkB=0), zorder=z + .1)
def poles(ax, x0=2.0, names=True, fade=False, D=(0, 0)):
    """the two pole shoes with their depth, N on the left"""
    r0, r1 = RG + GAP, 1.42; h = np.radians(HALF); b = np.arcsin(BODY / r1)
    for s, n, c in ((-1, 'N', RED), (1, 'S', BLUE)):
        i = np.linspace(-h, h, 60); o1 = np.linspace(h, b, 20); p = [(s * r0 * np.cos(q), r0 * np.sin(q)) for q in i] + [(s * r1 * np.cos(q), r1 * np.sin(q)) for q in o1] + [(s * x0, BODY), (s * x0, -BODY)] + [(s * r1 * np.cos(q), -r1 * np.sin(q)) for q in o1[::-1]]
        ax.add_patch(Polygon(p, fc='#eef0f3' if fade else STEEL, ec=LIGHT if fade else INK, lw=1.6, joinstyle='round', zorder=1))
        if names: ax.text(s * (x0 - .22), 0, n, color=LIGHT if fade else c, ha='center', va='center', fontsize=22, fontweight='bold', zorder=6)
def rotor(ax, shift=0, cur=1, shaft=True):
    ax.add_patch(Circle((0, 0), RG, fc='#eef0f3', ec=INK, lw=1.8, zorder=1.5))
    if shaft: ax.add_patch(Circle((0, 0), .16, fc=STEEL_SIDE, ec=INK, lw=1.4, zorder=4))
    for q in CON:
        c = np.array([.87 * np.cos(np.radians(q - shift)), .87 * np.sin(np.radians(q - shift))]); ax.add_patch(Circle(c, .085, fc='white', ec=ORANGE, lw=2, zorder=5))
        if not cur: continue
        if abs(q) < 90: ax.add_patch(Circle(c, .028, fc=ORANGE, ec='none', zorder=5.1))
        else: [ax.plot([c[0] - .052, c[0] + .052], [c[1] - k * .052, c[1] + k * .052], color=ORANGE, lw=1.9, zorder=5.1) for k in (1, -1)]
IA = 1.8                                                         # armature current of one side relative to the ampere-turns of a pole (2): strong, so that the distortion is easy to see
def tilt(shift=0, ia=None):
    """angle by which the neutral axis (no radial flux at the rotor surface) turns clockwise from the vertical"""
    g, F, C = solve(shift); t, b = gapfield(g, F + (IA if ia is None else ia) * C, RG - .02); q = np.degrees(t); k = np.nonzero((q[:-1] > 25) & (q[1:] < 150) & (b[:-1] * b[1:] <= 0))[0]
    return 90 - q[k[0]] if len(k) else np.nan

@fig('EE361/A04_armature_reaction')
def reaction():
    f = plt.figure(figsize=(14, 7.9)); g, F, C = solve(); k = norm(); F, C = F * k, IA * C * k; d = tilt()
    a = f.add_axes([.0, .5, .4, .5]); b = f.add_axes([.0, .0, .4, .5]); c = f.add_axes([.4, .06, .6, .86]); lv = np.arange(-1.5, 1.5, .115) + .0575
    for ax in (a, b, c): ax.set_aspect('equal'); ax.axis('off'); ax.set_xlim(-2.15, 2.15); ax.set_ylim(-1.75, 1.72)
    poles(a); rotor(a, cur=0); lines(a, g, F, lv, GREEN, [(-1.04, y) for y in (-.3, 0.02, .3)] + [(1.04, y) for y in (-.3, .02, .3)]); a.plot([0, 0], [-1.35, 1.35], color=INK, lw=1.3, ls=(0, (6, 4)), zorder=4); a.text(0, 1.42, 'GNA = MNA', ha='center', va='bottom'); a.text(0, -1.45, 'Main field flux', ha='center', va='top', fontweight='bold')
    poles(b, fade=True); rotor(b); lines(b, g, C, lv, PURPLE, [(0, -.6), (0, .6), (-.35, .1), (.35, .1)]); b.plot([0, 0], [-1.35, 1.35], color=INK, lw=1.3, ls=(0, (6, 4)), zorder=4); b.text(0, 1.42, 'GNA', ha='center', va='bottom'); b.text(0, -1.45, 'Armature flux', ha='center', va='top', fontweight='bold')
    poles(c); rotor(c); lines(c, g, F + C, lv, GREEN, [(0, .02 + y) for y in (-.45, .45)] + [(-.5, .3), (.5, -.3), (-1.04, .55), (1.04, -.55)]); c.plot([0, 0], [-1.35, 1.35], color=INK, lw=1.3, ls=(0, (6, 4)), zorder=4); t = np.radians(90 - d); c.plot([-1.4 * np.cos(t), 1.4 * np.cos(t)], [-1.4 * np.sin(t), 1.4 * np.sin(t)], color=RED, lw=2, ls=(0, (6, 4)), zorder=4); c.text(-.06, 1.4, 'GNA', ha='right', va='bottom'); c.text(1.43 * np.cos(t) + .05, 1.4, 'MNA', ha='left', va='bottom', color=RED); c.text(0, -1.5, 'Total: main field distorted by the armature flux', ha='center', va='top', fontweight='bold')
    return f
@fig('EE361/A04_brush_shift')
def brush():
    f, ax = canvas(9.4, 6.2, (-2.3, 2.3), (-1.7, 1.75)); d = tilt()
    for _ in range(3): d = round(tilt(d))
    g, F, C = solve(d); k = norm(); lv = np.arange(-1.5, 1.5, .23) + .115; poles(ax, 2.2); rotor(ax, d, shaft=False); lines(ax, g, (F + IA * C) * k, lv, BLUE, [(-1.04, .5), (1.04, -.5), (-1.04, .1), (1.04, -.1)], ext=2.2, z=2)
    t = np.radians(90 - d); u = np.array([np.cos(t), np.sin(t)]); n = np.array([u[1], -u[0]]); ax.plot(*np.array([-1.5 * u, 1.5 * u]).T, color=INK, lw=1.6, ls=(0, (6, 4)), zorder=4)
    for s, q in ((1, '+'), (-1, '\u2212')): c = s * 1.12 * u; ax.add_patch(Polygon([c + .12 * n - .11 * u, c + .12 * n + .13 * u, c - .12 * n + .13 * u, c - .12 * n - .11 * u], fc=INK, ec=INK, zorder=6)); ax.text(*(s * 1.36 * u - s * .2 * n), q, ha='center', va='center', fontsize=24)
    vec(ax, tuple(-.45 * n), tuple(.5 * n), '', GREEN, lw=5); ax.text(*(.02 * n - .24 * u), 'resultant\nflux', color=GREEN, ha='center', va='center', fontsize=15, zorder=7, bbox=dict(fc='#eef0f3', ec='none', pad=1)); ax.text(*(1.58 * u + .1 * n), 'magnetic neutral axis', ha='left', va='center', fontsize=16)
    return f

@fig('EE361/motor')
def motor():
    f, ax = canvas(11, 7, (-.9, 10.3), (0, 7.3)); y1, y0 = 4.5, .5; ax.add_patch(Circle((.4, 2.5), .5, fc='white', ec=INK, lw=2.2, zorder=3)); ax.text(.4, 2.72, '+', ha='center', va='center', zorder=4, color=BLUE); ax.text(.4, 2.24, '\u2212', ha='center', va='center', zorder=4, color=BLUE); ax.text(-.35, 2.5, '$v$', ha='center', va='center', color=BLUE, fontsize=20)
    wire(ax, (.4, 3), (.4, y1), (1.7, y1)); x = np.linspace(1.7, 2.9, 13); z = [y1] + [y1 + .2 * (1 if k % 2 else -1) for k in range(1, 12)] + [y1]; ax.plot(x, z, color=INK, lw=2.2, solid_joinstyle='round'); wire(ax, (2.9, y1), (3.5, y1)); q = np.linspace(np.pi, 0, 30)
    for k in range(4): ax.plot(3.7 + .4 * k + .2 * np.cos(q), y1 + .22 * np.sin(q), color=INK, lw=2.2)
    wire(ax, (5.1, y1), (6, y1), (6, 3.35)); wire(ax, (6, 1.65), (6, y0), (.4, y0), (.4, 2)); ax.text(2.3, y1 + .5, '$R$', ha='center', va='center', fontsize=20); ax.text(4.3, y1 + .5, '$L$', ha='center', va='center', fontsize=20)
    for s in (1, -1): ax.add_patch(Rectangle((5.8, 2.5 + s * .72 - .16), .4, .32, fc=STEEL_SIDE, ec=INK, lw=1.8, zorder=2))
    cylinder(ax, 6.2, 7.9, 2.5, .09, z=1); ax.add_patch(Circle((6, 2.5), .62, fc=STEEL, ec=INK, lw=2.2, zorder=3)); ax.text(5.55, 3.4, '+', color=BLUE, ha='center', va='center'); ax.text(5.55, 1.6, '\u2212', color=BLUE, ha='center', va='center'); ax.text(5.1, 2.5, '$e$', color=BLUE, ha='center', va='center', fontsize=20)
    ax.text(2.45, 2.75, 'Armature\ncircuit', ha='center', va='center'); ax.add_patch(FancyArrowPatch((3.45, 3.35), (3.35, 1.45), connectionstyle='arc3,rad=-.75', arrowstyle='-|>', mutation_scale=20, lw=2.2, color=RED)); ax.text(3.0, 1.4, '$i$', color=RED, ha='center', va='center', fontsize=20)
    cylinder(ax, 7.95, 8.5, 2.5, 1.25, squash=.32, z=2); ax.text(8.5, 2.5, '$J$', ha='center', va='center', fontsize=22, zorder=5); ax.text(8.2, .75, 'Rotor', ha='center', va='center')
    for x, y0_, y1_, c in ((7.15, 3.65, 2.72, GREEN), (7.4, 3.45, 2.72, INK), (7.3, 1.35, 2.28, RED)): ax.add_patch(FancyArrowPatch((x + .2, y0_), (x, y1_), connectionstyle=f'arc3,rad={.22 if y0_ > y1_ else -.22}', arrowstyle='-|>', mutation_scale=17, lw=2, color=c, zorder=6))
    ax.text(7.12, 3.95, '$T$', color=GREEN, ha='center', va='center', fontsize=20); ax.text(7.68, 3.72, r'$\theta$', ha='center', va='center', fontsize=20); ax.text(7.35, 1.08, r'$b\dot{\theta}$', color=RED, ha='center', va='center', fontsize=20)
    a = np.radians(-42); u, n = np.array([np.cos(a), np.sin(a)]), np.array([-np.sin(a), np.cos(a)]); o = np.array([6.7, 5.55]); p = [o + 1.5 * n]             # fixed field: winding next to the armature, tilted
    for k in range(4): p += [o + u * (.52 * k + .26 - .26 * np.cos(w)) - n * .3 * np.sin(w) for w in np.linspace(0, np.pi, 20)]
    p += [o + u * 2.08 + 1.5 * n]; p = np.array(p); ax.plot(*p.T, color=INK, lw=2.2, solid_joinstyle='round'); ax.text(*(o + u * 1.04 + n * .85), 'Fixed\nfield', ha='center', va='center'); return f

@fig('EE361/motor_mechanical_system')
def powertrain():
    f, ax = canvas(16, 6.8, (-.1, 14.75), (-.1, 6.1)); S = 14
    def B(x, y, w, h, t='', fs=S): ax.add_patch(Rectangle((x, y), w, h, fc='white', ec=INK, lw=1.8, zorder=3)); ax.text(x + w / 2, y + h / 2, t, ha='center', va='center', fontsize=fs, zorder=4)
    for a, b, t in ((0, 7.85, 'Electrical power system'), (7.95, 14.6, 'Mechanical power system')): ax.annotate('', (b, 5.75), (a, 5.75), arrowprops=dict(arrowstyle='<|-|>', color=BLUE, lw=1.4, shrinkA=0, shrinkB=0)); ax.text((a + b) / 2, 5.75, t, color=BLUE, ha='center', va='center', bbox=dict(fc='white', ec='none', pad=4), fontsize=16)
    ax.plot([7.9, 7.9], [.5, 6], color=GREY, lw=1.3, ls=(0, (4, 4))); B(0, 3.95, 2.1, 1.1, 'Driver commands\n(speed profile)'); wire(ax, (1.05, 3.95), (1.05, 3.4), head=True, lw=2.6); ax.text(1.2, 3.69, '$v_{cmd}$', ha='left', va='center')
    B(0, 2.0, 3, 1.4); ax.text(1.5, 3.17, 'Electronic controller', ha='center', va='center', fontsize=S, zorder=4); B(.12, 2.15, 1.25, .75, 'Speed/torque\ncontrol', 11.5); B(1.95, 2.15, .95, .75, 'Inverter\ncontrol', 11.5)
    for y, t in ((2.7, '$i_d$'), (2.33, '$i_q$')): ax.plot([1.37, 1.95], [y, y], color=INK, lw=1.4, zorder=4); ax.text(1.66, y + .03, t, color=BLUE, ha='center', va='bottom', fontsize=13, zorder=5)
    ax.plot([3, 3.8], [2.6, 2.6], color=INK, lw=3); ax.text(3.4, 2.66, 'Gating', ha='center', va='bottom', fontsize=12.5); ax.text(3.4, 2.53, 'signals', ha='center', va='top', fontsize=12.5); B(3.8, 2.0, 1.4, 1.3, 'Power\nconverter')
    for y, t in ((3.1, '$i_a$'), (2.65, '$i_b$'), (2.2, '$i_c$')): ax.plot([5.2, 5.9], [y, y], color=INK, lw=1.5); ax.text(5.55, y + .03, t, color=RED, ha='center', va='bottom', fontsize=15)
    B(5.9, 2.0, 1.5, 1.3); ax.text(6.65, 2.9, 'Electric motor', ha='center', va='center', fontsize=S, zorder=4); ax.text(6.65, 2.4, r'$T_m,\ \omega_m,\ J_m$', ha='center', va='center', fontsize=15, zorder=4); wire(ax, (6.65, 3.3), (6.65, 4.15), (2.55, 4.15), (2.55, 3.4), head=True, lw=2.6); ax.text(4.6, 4.22, r'$i_a,\ i_b,\ \theta_m$', ha='center', va='bottom')
    B(3.8, .5, 1.4, 1.0, 'Battery\nstorage'); [ax.plot([x, x], [1.5, 2.0], color=INK, lw=1.5) for x in (4.15, 4.85)]; ax.text(4.02, 1.75, '+', color=BLUE, ha='right', va='center'); ax.text(4.98, 1.75, '\u2212', color=BLUE, ha='left', va='center')
    ax.plot([7.4, 7.8], [2.6, 2.6], color=INK, lw=3); [ax.plot([x, x], [2.35, 2.85], color=INK, lw=6, solid_capstyle='butt') for x in (7.8, 8.0)]; ax.plot([8.0, 8.45], [2.6, 2.6], color=INK, lw=3); ax.text(7.9, 3.32, 'Motor\nclutch', ha='center', va='center', fontsize=S, bbox=dict(fc='white', ec='none', pad=1)); ax.text(7.93, 2.08, r'$T_{cl},\ \eta_{cl}$', ha='center', va='center', fontsize=15, bbox=dict(fc='white', ec='none', pad=1))
    B(8.45, 1.9, 2.1, 1.4); ax.text(9.5, 2.88, 'Transmission\n(gearbox)', ha='center', va='center', fontsize=S, zorder=4); ax.text(9.5, 2.2, r'$T_{gb}, J_{gb}, G_{gb}, \eta_{gb}, \omega_{gb}$', ha='center', va='center', fontsize=13, zorder=4); ax.plot([10.55, 11.2], [2.6, 2.6], color=INK, lw=3)
    c = np.array([12.15, 2.6]); u = np.array([.19, .98])
    def bar(a, b, w, fc): n = np.array([u[1], -u[0]]) * w; p = [c + a * u - n, c + b * u - n, c + b * u + n, c + a * u + n]; ax.add_patch(Polygon(p, fc=fc, ec=INK, lw=1.6, zorder=2)); ax.add_patch(Polygon([c + a * u + .35 * n, c + b * u + .35 * n, c + b * u + n, c + a * u + n], fc='#8d949f', ec='none', zorder=2.1))
    def tyre(s, front):
        o = c + s * u; w = .42 * u; A, H = .92, .36; t = np.linspace(0, 2 * np.pi, 90); e = lambda p, k=1: np.c_[p[0] + k * A * np.cos(t), p[1] + k * H * np.sin(t)]; lo, hi = o - w / 2, o + w / 2; z = 4 if front else 1.5
        ax.add_patch(Polygon(e(hi), fc='#33363b', ec=INK, lw=1.4, zorder=z)); ax.add_patch(Polygon([lo + (-A, 0), hi + (-A, 0), hi + (A, 0), lo + (A, 0)], fc='#33363b', ec='none', zorder=z)); ax.add_patch(Polygon(e(lo), fc='#4a4e55', ec=INK, lw=1.4, zorder=z + .1)); ax.add_patch(Polygon(e(lo, .62), fc=STEEL, ec=INK, lw=1.2, zorder=z + .2)); ax.add_patch(Polygon(e(lo, .2), fc=STEEL_SIDE, ec=INK, lw=1, zorder=z + .3))
        for q in np.arange(5) * 2 * np.pi / 5 + .3: ax.plot([lo[0] + .2 * A * np.cos(q), lo[0] + .6 * A * np.cos(q)], [lo[1] + .2 * H * np.sin(q), lo[1] + .6 * H * np.sin(q)], color=INK, lw=1.6, zorder=z + .25)
    tyre(2.05, False); bar(.5, 1.85, .16, STEEL); bar(-1.9, -.5, .16, STEEL); tyre(-2.05, True)
    ax.add_patch(Ellipse(c, 2.0, 1.3, fc='white', ec=INK, lw=1.8, zorder=5)); ax.text(c[0], 2.95, 'Differential', ha='center', va='center', fontsize=S, zorder=6); ax.text(c[0], 2.62, r'$T_{df}, J_{df}, G_{df}$', ha='center', va='center', fontsize=14, zorder=6); ax.text(c[0], 2.28, r'$\omega_{df}, \eta_{df}$', ha='center', va='center', fontsize=14, zorder=6)
    ax.text(12.5, 5.32, 'Wheel', ha='center', va='center', fontsize=S); ax.text(13.05, 5.32, r'$T_w,\ \omega_w,\ J_w$', ha='left', va='center', fontsize=15); note(ax, 'Axle shaft\n$T_{as},\\ J_{as}$', (12.05, 1.35), (12.55, 1.3), ha='left', fontsize=S)
    o = (13.45, 2.6); vec(ax, o, (13.45, 3.65), '$F_z$', RED, off=(14, -4)); vec(ax, o, (14.7, 2.6), '', RED); ax.text(14.7, 2.78, r'$F_x,\ v_x,\ a_x$', color=RED, ha='right', va='bottom', fontsize=15); ax.text(13.45, 2.45, 'Vehicle\ndynamic outputs', color=RED, ha='left', va='top', fontsize=13)
    q = np.array([9.0, 4.35]); vec(ax, q, q + (.75, 0), '$x$', off=(9, 0), lw=1.5); vec(ax, q, q + (0, .75), '$z$', off=(0, 9), lw=1.5); vec(ax, q, q + (.42, .36), '$y$', off=(9, 3), lw=1.5); return f

@fig('EE361/A04_locomotives')
def loco():
    f, axs = plt.subplots(3, 1, figsize=(13, 11.6), gridspec_kw=dict(hspace=.02)); TEAL = '#bfe0e4'; GN = '#cfe8d0'; OR = '#fbe0bf'
    for ax, k in zip(axs, 'abc'):
        ax.set_aspect('equal'); ax.axis('off'); ax.set_xlim(-.1, 15); ax.set_ylim(-.95, 3.35)
        R = lambda x, y, w, h, fc='white', z=2, **q: ax.add_patch(Rectangle((x, y), w, h, fc=fc, ec=INK, lw=1.8, zorder=z, **q)); P = lambda *p, c=INK, lw=1.8, z=3: ax.plot(*np.array(p, float).T, color=c, lw=lw, zorder=z, solid_joinstyle='round')
        T = lambda x, y, t, fs=16, **q: ax.text(x, y, t, ha=q.pop('ha', 'center'), va='center', fontsize=fs, zorder=8, **q)
        ax.add_patch(Polygon([(1.08, 1.1), (1.08, 3.04), (13.3, 3.04), (13.5, 2.92), (13.5, 2.14), (14.2, 2.14), (14.2, 1.1)], fc='white', ec=INK, lw=2, joinstyle='round', zorder=1)); T(.45, 2.05, f'({k})', 20)
        R(.7, .78, 13.85, .32, TEAL); P((.5, 0), (14.75, 0), lw=2); R(1.53, 2.57, 2.33, .47, hatch='xx'); R(9.5, 2.52, 1.85, .52, hatch='\\\\\\')
        P((1.9, 1.75), (4.0, 1.75)); P((1.9, 1.67), (4.0, 1.67)); R(1.5, 1.6, .45, .32); R(2.45, 1.55, .5, .42); P((2.7, 1.97), (2.7, 2.38), lw=5)            # cooling fan, compressor
        for s in (1, -1): ax.add_patch(Ellipse((2.7 + s * .32, 2.4), .6, .24, angle=-s * 8, fc='white', ec=INK, lw=1.6, zorder=3)); ax.add_patch(Polygon([(1.725 + s * .02, 1.92), (1.725 + s * .16, 2.12), (1.725 + s * .28, 2.03), (1.725 + s * .14, 1.92)], fc=STEEL_SIDE, ec=INK, lw=1.3, zorder=3))
        R(4.0, 1.12, 3.45, 1.38); T(5.72, 1.82, 'Diesel engine', 18); R(7.45, 1.68, .17, .26); R(7.62, 1.23, .52, 1.13); R(8.14, 1.68, .18, .26); R(8.32, 1.58, .46, .46)
        for x in (11.35, 11.76): R(x, 1.1, .41 if x < 11.5 else .41, 1.94); P((x, 1.1), (x + .41, 3.04), lw=1.4); P((x + .41, 1.1), (x, 3.04), lw=1.4)
        P((12.17, 1.6), (13.5, 1.6)); P((13.5, 1.1), (13.5, 2.14)); R(12.36, 1.66, .43, 1.2); [P((12.36, 1.66 + .05 * j), (12.79, 1.66 + .05 * j), lw=1) for j in range(1, 4)]; R(12.82, 2.55, .2, .31); R(13.1, 2.55, .32, .31); R(13.03, 1.12, .47, .32, OR); R(13.5, 1.12, .46, .32, OR)
        R(5.35, .12, 4.7, .66, STEEL); T(7.7, .45, 'Fuel tank', 18)
        for xs in ((2.3, 3.5, 4.65), (11.02, 12.22, 13.35)):
            P((xs[0] - .8, .78), (xs[0] - .62, .62), (xs[0] - .62, .5)); P((xs[2] + .62, .78), (xs[2] + .47, .5)); P((xs[0], .5), (xs[2], .5), lw=1.4, z=1.5)
            for x in xs: R(x - .65, .1, .5, .52, STEEL_SIDE); ax.add_patch(Circle((x, .37), .37, fc='white', ec=INK, lw=2, zorder=4)); ax.add_patch(Circle((x, .37), .26, fc=STEEL, ec=INK, lw=1.6, zorder=4.1)); ax.add_patch(Circle((x - .34, .37), .1, fc='white', ec=INK, lw=1.6, zorder=4.2))
        def bus(y=.94):
            P((1.82, .62), (1.82, y), (12.9, y), (12.9, .62), c=RED, lw=2.4, z=5)
            for x in (3.05, 4.2, 10.57, 11.77): P((x, y), (x, .62), c=RED, lw=2.4, z=5); ax.plot(x, y, 'o', color=RED, ms=7, zorder=6)
        def ph(x, y, n, vert=False):
            for j in range(n): q = (j - (n - 1) / 2) * .09; ax.plot(*(((x + q - .06, x + q + .06), (y - .11, y + .11)) if not vert else ((x - .11, x + .11), (y + q - .06, y + q + .06))), color=INK, lw=1.8, zorder=7)
        def conv(x, y, a, b, fc):
            s = .78; R(x, y, s, .66, fc, 4); P((x, y), (x + s, y + .66), z=5); w = np.linspace(-1, 1, 30)
            for (cx, cy), q in (((x + .22, y + .48), a), ((x + .57, y + .17), b)):
                if q == '~': ax.plot(cx + .13 * w, cy + .06 * np.sin(np.pi * w), color=INK, lw=2, zorder=6)
                else: [ax.plot([cx - .11, cx + .11], [cy + e, cy + e], color=INK, lw=2, zorder=6) for e in (.04, -.04)]
        bus(); D = lambda p, q, c=INK: (ax.plot(*p, 'o', color=c, ms=7, zorder=7), P(p, q, z=7, lw=1.5))
        if k == 'a': P((7.88, 1.23), (7.88, .94), c=RED, lw=2.4, z=5); ax.plot(7.88, .94, 'o', color=RED, ms=7, zorder=6); T(7.2, 2.78, 'DC main generator'); T(10.0, 1.77, 'Auxiliary\ngenerator'); D((8.78, 1.8), (9.25, 1.9)); D((7.8, 2.34), (7.65, 2.6)); ph(7.05, .94, 2)
        else:
            T(7.1, 2.78, 'AC main generator'); D((7.8, 2.34), (7.65, 2.6)); T(9.3, 1.3, 'Aux. generator', 15); D((8.72, 1.62), (8.95, 1.44))
            if k == 'b': P((8.14, 2.17), (9.3, 2.17), c=RED, lw=2.4); ph(8.95, 2.17, 3); conv(9.3, 1.62, '~', '=', GN); P((10.08, 2.0), (11.22, 2.0), (11.22, .94), c=RED, lw=2.4, z=5); ph(10.6, 2.0, 2); ax.plot(11.22, .94, 'o', color=RED, ms=7, zorder=6); T(10.2, 3.22, 'Rectifier'); D((9.8, 2.28), (10.05, 3.06)); ph(7.95, .94, 2)
            else: P((8.14, 2.17), (9.05, 2.17), c=RED, lw=2.4); ph(8.6, 2.17, 3); conv(9.05, 1.62, '~', '=', GN); P((9.83, 1.95), (10.4, 1.95), c=RED, lw=2.4); ph(10.1, 1.95, 2); conv(10.4, 1.62, '=', '~', OR); P((10.8, 1.62), (10.8, .94), c=RED, lw=2.4, z=5); ax.plot(10.8, .94, 'o', color=RED, ms=7, zorder=6); ph(10.8, 1.3, 3, True); T(9.1, 3.22, 'Rectifier'); D((9.42, 2.28), (9.2, 3.06)); T(10.95, 3.22, 'Inverter'); D((10.75, 2.28), (10.9, 3.06)); ph(7.95, .94, 3)
        T(7.6, -.42, ('AC' if k == 'c' else 'DC') + ' traction motors', 18); D((4.2, .14), (5.9, -.36)); D((10.55, .14), (9.3, -.36))
    return f

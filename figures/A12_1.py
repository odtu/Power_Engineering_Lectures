from A12_lib import *

@fig('EE463/thermal')
def thermal():
    f, ax = canvas(14, 4.6, (-.3, 20.6), (-.4, 6.6)); H = dict(ec=INK, lw=1.5)
    R = lambda x, y, w, h, c, z=2, **k: ax.add_patch(Rectangle((x, y), w, h, fc=c, zorder=z, **{**H, **k}))
    ax.add_patch(Polygon([(0, 2.3), (0, 4.3), (.35, 4.3), (.35, 3), (.7, 3), (.7, 4.3), (1.05, 4.3), (1.05, 3), (1.4, 3), (1.4, 4.3), (1.75, 4.3), (1.75, 3), (8.4, 3), (8.4, 2.3)], fc=STEEL_SIDE, **H, zorder=2))
    R(2.6, 3, 5.2, .28, '#f5d9a8')                                                      # mica
    R(1.5, 3.62, 1.5, .12, INK); ax.add_patch(Polygon([(2.9, 3.4), (2.9, 4.25), (4.4, 4.25), (5, 3.85), (7.3, 3.85), (7.3, 3.4)], fc='#555b66', **H, zorder=2.2))
    R(2.9, 3.28, 4.4, .16, STEEL_TOP, 2.3); R(3.3, 3.44, .95, .22, RED, 2.4)                # metal case, die
    R(5.35, 1.98, 2.1, .32, '#f5d9a8', 2); R(5.65, 1.76, 1.5, .22, STEEL, 2); R(5.8, 1.3, 1.2, .46, STEEL_TOP, 2); ax.plot([6.12] * 2, [1.3, 1.76], color=INK, lw=1.2, zorder=2.5); ax.plot([6.68] * 2, [1.3, 1.76], color=INK, lw=1.2, zorder=2.5)
    R(6.05, 2.3, .7, 1.55, '#f5d9a8', 2.5, lw=0); R(6.2, 1.05, .4, 2.85, STEEL_TOP, 3)
    for y in np.arange(1.15, 3.8, .16): ax.plot([6.2, 6.6], [y, y + .08], color=INK, lw=.9, zorder=3.1)
    ax.add_patch(matplotlib.patches.Wedge((6.4, 3.87), .62, 0, 180, fc=STEEL_TOP, **H, zorder=3)); K = dict(zorder=6)
    for t, p, q, ha in (('Plastic package', (3.95, 4.15), (4.3, 5.9), 'left'), ('Semiconductor die', (3.55, 3.6), (1.95, 5.05), 'left'), ('Screw', (6.6, 4.4), (7.3, 5.1), 'left'), ('Metal case', (7.25, 3.38), (8.8, 4.2), 'left'), ('Mica insulator', (7.75, 3.12), (8.8, 3.4), 'left'), ('Heat sink', (8.3, 2.6), (8.8, 2.6), 'left'), ('Insulating\nshoulder washer', (7.4, 2.1), (8.8, 1.4), 'left'), ('Metal washer', (5.7, 1.85), (4.6, 1.75), 'right'), ('Nut', (5.85, 1.45), (4.6, 1), 'right')): note(ax, t, p, q, ha=ha, **K)
    x, ys = 17.6, (5.8, 4.2, 2.6, 1.0); names = (('J', 'Junction'), ('C', 'Case'), ('S', 'Heat sink'), ('A', 'Ambient'))
    for y, (s, n) in zip(ys, names): ax.text(x - .75, y, f'$T_{s}$, {n}', ha='right', va='center'); vec(ax, (x - .65, y), (x - .1, y), lw=1.6)
    for y, s in zip(ys[:-1], ('JC', 'CS', 'SA')):
        k = np.linspace(0, 1, 15); z = np.where(np.arange(15) % 2, .16, -.16); z[[0, 1, -2, -1]] = 0; wire(ax, *zip(x + z, y - 1.6 * (.12 + .76 * k))); wire(ax, (x, y), (x, y - .2)); wire(ax, (x, y - 1.4), (x, y - 1.6)); ax.text(x + .32, y - .8, f'$\\theta_{{{s}}}$', va='center')
    for y in ys: ax.plot(x, y, 'o', color=INK, ms=6)
    wire(ax, (x, 5.8), (x + 2.4, 5.8), (x + 2.4, 3.6)); wire(ax, (x + 2.4, 2.4), (x + 2.4, 1), (x, 1), (x, .7)); ax.add_patch(Circle((x + 2.4, 3), .6, fc='white', ec=INK, lw=2.2)); vec(ax, (x + 2.4, 2.58), (x + 2.4, 3.42), lw=2.2); ax.text(x + 2.2, 4, '$P_D$', color=RED, ha='right', va='center')
    for k, w in enumerate((.42, .26, .1)): wire(ax, (x - w, .7 - .16 * k), (x + w, .7 - .16 * k))
    return f

@fig('EE463/thermal2')
def thermal2():
    f, ax = canvas(12, 5.4, (-1.6, 14.8), (-.6, 6.9)); H = dict(ec=INK, lw=1.6)
    ax.add_patch(Rectangle((1, 2.6), 6.6, 1.1, fc=STEEL, **H)); ax.add_patch(Rectangle((1.05, 4.2), 1.7, .24, fc='#e8c97a', **H))
    ax.add_patch(Polygon([(2.7, 3.8), (2.75, 4.85), (5.7, 4.85), (5.82, 4.02), (6.75, 4.02), (6.75, 3.8)], fc='#555b66', **H)); ax.add_patch(Polygon([(3.85, 4.85), (4.05, 4.5), (3.9, 4.2), (4.15, 3.86), (5.4, 3.86), (5.4, 4.85)], fc='white', ec=INK, lw=1.2)); ax.add_patch(Rectangle((3.98, 4.24), .95, .2, fc='#f3b9c3', **H))
    ax.add_patch(Rectangle((2.7, 3.72), 4.05, .1, fc=STEEL_TOP, ec=INK, lw=1.2))
    for x, c in ((1.9, -1), (2.8, -.8), (3.75, -.4), (4.85, .4), (5.8, .8), (6.7, 1)): ax.annotate('', (x + c * (1.0 if abs(c) > .5 else .9), 2.45 - (1.5 if abs(c) < .5 else 1.25 if abs(c) < 1 else .7)), (x, 2.35), arrowprops=dict(arrowstyle='-|>', color=GREY, lw=1.8, mutation_scale=16, connectionstyle=f'arc3,rad={-.28 * np.sign(c)}'))
    ax.text(4.3, .1, 'Ambient air', color=GREY, ha='center', va='center')
    note(ax, 'Package', (2.9, 4.6), (.9, 5.7)); note(ax, 'Silicon die', (4.2, 4.42), (3.6, 6.1)); note(ax, 'Heat sink', (1.1, 3.1), (-.6, 3.1))
    X = 11; pts = [((4.45, 4.34), 5.35), ((4.45, 3.9), 4.2), ((4.45, 3.6), 3.05), ((4.45, 2.62), 1.9), ((4.45, 1.35), .75)]
    for (a, y) in pts: ax.annotate('', a, (X, y), arrowprops=dict(arrowstyle='-|>', color=BLUE, lw=1.3, mutation_scale=13)); ax.plot(*a, 'o', color=RED, ms=7, zorder=5)
    for (y0, y1), s in zip(((5.35, 4.2), (4.2, 3.05), (3.05, 1.9), (1.9, .75)), ('junction-case', 'case-heat sink', 'heat sink', 'heat sink-ambient')):
        k = np.linspace(0, 1, 15); z = np.where(np.arange(15) % 2, .16, -.16); z[[0, 1, -2, -1]] = 0; wire(ax, (X, y0), *zip(X + z, y0 + (y1 - y0) * (.12 + .76 * k)), (X, y1)); ax.text(X + .4, (y0 + y1) / 2, rf'$R_{{\theta\,\mathrm{{{s.replace(" ", chr(92) + " ").replace("-", "{-}")}}}}}$', va='center', fontsize=19)
    for _, y in pts: ax.plot(X, y, 'o', color=INK, ms=6, zorder=5)
    box(ax, X - 1.6, 5.95, 3.2, .7, 'Power dissipated', color=RED); wire(ax, (X, 5.95), (X, 5.35), color=RED, head=True); wire(ax, (X, .75), (X, .35))
    for k, w in enumerate((.42, .26, .1)): wire(ax, (X - w, .35 - .16 * k), (X + w, .35 - .16 * k))
    return f

def board(ax, o, U=5.2, V=6.2): cuboid(ax, 0, 0, -.18, U, V, .18, o, **BOARD, zo=1)
def strap_coil(ax, u, v, o, zo):
    can(ax, u, v, 0, .85, .95, o, hole=0, fc='#e7a65c', top='#f3cd9d', zo=zo); cuboid(ax, u - .22, v - 1.15, .95, .44, 2.3, .28, o, zo=zo + 1); cuboid(ax, u - .22, v + .87, 0, .44, .28, .95, o, zo=zo + .9)

@fig('EE463/thermal_tips1')
def tips1():
    f, ax = canvas(13, 5.2, (-1.7, 21.8), (-5.2, 4.2))
    for o, good in (((0, 0), True), ((11.6, 0), False)):
        board(ax, o)
        if good: strap_coil(ax, 4, 1.5, o, 2); can(ax, 1.3, 1.3, 0, .85, 1.9, o, zo=5); heatsink(ax, 1.5, 3.6, 0, o, zo=7)
        else: strap_coil(ax, 1.9, 1.3, o, 2); heatsink(ax, 3, 3.3, 0, o, zo=4); can(ax, 1.2, 4.3, 0, .85, 1.9, o, zo=7)
        airflow(ax, o[0] - .4, -3.1 + .1); verdict(ax, o[0] + 4.9, -4.3, good)
    return f

@fig('EE463/thermal_tips2')
def tips2():
    f, ax = canvas(13, 5.2, (-1.7, 21.8), (-5.2, 4.2))
    for o, good in (((0, 0), True), ((11.6, 0), False)):
        board(ax, o)
        if good: heatsink(ax, 1.4, .7, 0, o, zo=3); heatsink(ax, 1.4, 3.3, 0, o, zo=5)
        else: heatsink(ax, 3.1, 1.6, 0, o, zo=3); heatsink(ax, .6, 1.6, 0, o, zo=5)
        airflow(ax, o[0] - .4, -3.1 + .1); verdict(ax, o[0] + 4.9, -4.3, good)
    return f

@fig('EE463/thermal_tips3')
def tips3():
    f, ax = canvas(11, 5.8, (-.8, 15.6), (-4.5, 4.6)); L, n, t = 1.9, 8, .07
    for o, good in (((0, 0), True), ((9, 0), False)):
        cuboid(ax, 0, 0, -.2, .18, 5.4, 4.6, o, **BOARD, zo=1)
        cuboid(ax, -.3, 2.4, .55, .3, L, L, o, zo=3)
        for k in range(n):
            q = k * (L - t) / (n - 1)
            if good: cuboid(ax, -1.15, 2.4 + q, .55, .85, t, L, o, lw=1, zo=3.1)
            else: cuboid(ax, -1.15, 2.4, .55 + q, .85, L, t, o, lw=1, zo=3.1)
        for k in range(4):
            x, y = iso(-.7, 2.75 + .4 * k, .55 + L + .15, o); s = np.linspace(0, 1, 40); ax.plot(x + .1 * np.sin(2 * np.pi * 1.6 * s), y + (.95 if good else .6) * s, color=RED, lw=2.2, zorder=5)
        verdict(ax, o[0] + 2.4, -4, good)
    return f

def surfaces(gap, fill, w=8, h=4.8):
    f, ax = canvas(w, h, (0, 10), (0, 6)); x = np.linspace(0, 10, 500)
    from scipy.interpolate import PchipInterpolator, CubicSpline
    r = PchipInterpolator((0, .7, 2.4, 3.6, 5.4, 6.9, 7.9, 9.3, 10), (.35, 0, .7, .22, .7, 0, .5, 0, .35))(x); r = np.convolve(np.pad(r, 12, 'edge'), np.ones(25) / 25, 'valid'); r = np.clip(r - .012, 0, 9); c = 3; up, lo = c + gap / 2 + r, c - gap / 2 - r
    ax.fill_between(x, up, 6, color=STEEL, lw=0); ax.fill_between(x, 0, lo, color=STEEL, lw=0); P = '#f0b35a'
    ax.fill_between(x, lo, up if fill else c, color=P, lw=0); [ax.plot(x, q, color=INK, lw=1.8) for q in (up, lo)]
    ax.text(5, 5.2, 'Device case', ha='center', va='center'); ax.text(5, .8, 'Heat sink', ha='center', va='center'); return f, ax
@fig('EE463/thermal_tips4')
def tips4():
    f, ax = surfaces(0, False); ax.plot([0, 10], [3, 3], color='#b9791d', lw=1.6); note(ax, 'Air', (2.4, 3.35), (3.6, 4.6)); note(ax, 'Thermal paste', (2.4, 2.65), (3.9, 1.6)); return f
@fig('EE463/thermal_tips5')
def tips5():
    f, ax = surfaces(0, True); note(ax, 'Thermal paste', (5.4, 2.75), (7, 1.5)); note(ax, 'Metal to metal', (6.9, 3), (7.6, 4.5)); return f
@fig('EE463/thermal_tips6')
def tips6():
    f, ax = surfaces(1.5, True, 8, 4.8); ax.text(5, 3, 'Thermal paste', ha='center', va='center'); ax.annotate('', (6.9, 3.76), (6.9, 2.24), arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=1.4, mutation_scale=13, shrinkA=0, shrinkB=0)); return f

@fig('EE463/thermal_tips7')
def tips7():
    f, ax = canvas(11, 4.8, (-2.2, 13.2), (-.9, 5.8)); H = dict(ec=INK, lw=1.8)
    ax.add_patch(Rectangle((.8, 1.4), 9.2, 1.5, fc=STEEL, **H)); ax.text(6.4, 2.1, 'Heat sink', ha='center', va='center')
    ax.add_patch(Polygon([(2.3, 1.4), (2.3, 2.6), (2, 2.9), (3.9, 2.9), (3.6, 2.6), (3.6, 1.4)], fc='white', **H))
    a = np.radians(3.5); R = lambda x, y: (3.6 + (x - 3.6) * np.cos(a) - (y - 2.93) * np.sin(a), 2.93 + (x - 3.6) * np.sin(a) + (y - 2.93) * np.cos(a))
    ax.add_patch(Polygon([R(x, y) for x, y in ((3.45, 2.93), (8.6, 2.93), (8.45, 4.9), (4.95, 4.9), (4.75, 3.6), (3.45, 3.6))], fc='#8d939e', **H)); ax.text(6.7, 4.1, 'Package', ha='center', va='center', color='white', fontweight='bold')
    ax.add_patch(Rectangle((1.7, 2.93), .75, .67, fc='#8d939e', **H)); ax.add_patch(Polygon([R(8.55, 3.95), R(11.4, 3.95), R(11.4, 4.25), R(8.52, 4.25)], fc='#e8c97a', **H))
    ax.add_patch(Rectangle((1.75, 3.62), 2.4, .3, fc='#d9c6ea', **H)); ax.add_patch(matplotlib.patches.Wedge((2.95, 3.92), .95, 0, 180, fc=STEEL_TOP, **H))
    ax.add_patch(Rectangle((2.5, -.3), .9, 4.2, fc=STEEL_TOP, **H)); ax.add_patch(Rectangle((1.75, .6), 2.4, .8, fc=STEEL_TOP, **H)); [ax.plot([q, q], [.6, 1.4], color=INK, lw=1.5) for q in (2.35, 3.55)]
    for y in np.arange(-.2, .55, .17): ax.plot([2.5, 3.4], [y, y + .08], color=INK, lw=1.2)
    for y in np.arange(1.5, 3.8, .17): ax.plot([2.5, 3.4], [y, y + .08], color=INK, lw=1.2)
    for t, p, y in (('Screw', (2.3, 4.5), 5.2), ('Washer', (1.7, 3.75), 4), ('Nut', (1.7, 1), 1)): ax.text(-.3, y, t, ha='right', va='center'); vec(ax, (-.15, y), p, lw=1.6)
    ax.add_patch(Polygon([(3.95, 2.92), R(8.6, 2.93), (8.62, 2.92)], fc='#f7c3cc', ec=RED, lw=1.4)); ax.text(11.1, 2.2, 'Bad thermal\ncontact', color=RED, ha='left', va='center'); vec(ax, (11, 2.4), (8.75, 3.02), color=RED, lw=1.8)
    vec(ax, (2.95, 5.75), (2.95, 4.95), color=RED, lw=3); return f

@fig('EE463/A12_charger_density')
def chargers():
    f, ax = plot(10, 3.6, grid=False); P, m = (65, 61, 65), (312, 193, 145); ax.spines[:].set_visible(False); ax.set_yticks([]); ax.set_xticks([])
    for k, (p, g, c) in enumerate(zip(P, m, (GREY, GREY, RED))):
        y = 2 - k; ax.barh(y, g, .62, color=c if k == 2 else LIGHT); ax.text(-6, y, f'{p} W charger', ha='right', va='center', fontsize=19); ax.text(g - 6, y, f'{g} g', ha='right', va='center', color='white' if k == 2 else INK, fontsize=19, fontweight='bold'); ax.text(g + 6, y, f'{p / g:.2f} W/g', ha='left', va='center', fontsize=19, color=c if k == 2 else INK)
    ax.set_xlim(-90, 380); return f

@fig('EE463/A12_thermal_resistance')
def th_res():
    d = circuit(fontsize=20); dot(d, (0, 0), (9, 0)); r = two(d, 'Z', (1.6, 0), (6.2, 0)); poly(d, (0, 0), (1.6, 0)); poly(d, (6.2, 0), (9, 0)); head(d, (6.2, 0), (7.6, 0), .4, RED)
    T(d, 3.9, .95, '$R_{th}$ [°C/W]', size=22); T(d, 7.5, .65, '$P\\,$ [W]', color=RED, size=22); T(d, 0, -.75, '$T_{winding}$', size=22); T(d, 9, -.75, '$T_{ambient}$', size=22); return S(d)

@fig('EE463/A12_thermal_rc')
def th_rc():
    d = circuit(); X = (2.6, 5.8, 9, 11.8)
    d.add(source_i((0, 0), (0, 3))); T(d, -.75, 1.5, 'Heat\nsource', 'right', color=RED); poly(d, (0, 3), (2.6, 3))
    for (a, b), n in zip(zip(X[:-1], X[1:]), ('$R_{th,jc}$', '$R_{th,cs}$', '$R_{th,sa}$')): two(d, 'Z', (a, 3), (b, 3), n, (0, .75))
    for x, n in zip(X[:-1], ('$C_{junction}$', '$C_{case}$', '$C_{heat\\,sink}$')): two(d, 'C', (x, 3), (x, 0), n, (.5, -.05))
    for x, n, dx in zip(X, ('$T_j$', '$T_{case}$', '$T_{hs}$', '$T_{amb}$'), (0, 0, 0, .25)): dot(d, (x, 3)); T(d, x + dx, 3.55, n, color=RED)
    poly(d, (11.8, 3), (11.8, 0)); T(d, 12.15, 1.5, 'Ambient', 'left'); poly(d, (0, 0), (11.8, 0)); gnd(d, 5.8, -.35); poly(d, (5.8, 0), (5.8, -.35)); dot(d, (2.6, 0), (5.8, 0), (9, 0)); return S(d)

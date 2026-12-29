"""EE463/08 Thermal design, part 1: temperature and loss, conduction, convection."""
from kit import *
from scipy.optimize import brentq, minimize_scalar
from scipy.integrate import solve_ivp
import A12_lib as A
HOT, COLD = RED, BLUE

# ---------- loss and temperature ----------
def rds(T): return ((T + 273) / 298) ** 2.3                                  # silicon MOSFET, relative to 25 C
@fig('EE463/B12_resistance_temperature')
def resistance_temperature():
    f, ax = plot(7.6, 5.6, 'Temperature (°C)', '$R(T)$ / $R$(25 °C)'); T = np.linspace(0, 175, 200)
    ax.plot(T, 1 + .003862 * (T - 25), color=ORANGE); ax.plot(T, rds(T), color=BLUE); ax.set_xlim(0, 178); ax.set_ylim(.7, 2.75)
    for y, c, t, dy in ((1 + .3862, ORANGE, '+39 %', -.17), (rds(125), BLUE, f'×{rds(125):.1f}', .16)): ax.plot(125, y, 'o', color=c, ms=9); ax.text(129, y - (.17 if c == ORANGE else .14), t, color=c, va='center')
    ax.axvline(125, color=GREY, lw=1.2, ls=(0, (4, 4)), zorder=1); ax.set_xticks([0, 25, 50, 75, 100, 125, 150, 175]); ax.text(174, 1.75, 'copper', color=ORANGE, ha='right'); ax.text(118, 2.32, 'MOSFET $R_{DS(on)}$', color=BLUE, ha='right'); return f

@fig('EE463/B12_thermal_runaway')
def thermal_runaway():
    """loss I^2 R(T) against the heat that the cooling removes: 20 A, 50 mOhm at 25 C, 40 C ambient"""
    f, ax = plot(8, 6.2, 'Junction temperature $T_j$ (°C)', 'Power (W)'); T = np.linspace(40, 260, 500); P = 20 * rds(T); Ta = 40; ax.plot(T, P, color=RED)
    g = lambda T, R: 20 * rds(T) * R - (T - Ta); m = minimize_scalar(lambda T: 20 * rds(T) / (T - Ta), bounds=(60, 600), method='bounded'); Rc = 1 / m.fun
    Tw = brentq(lambda T: g(T, 1.5), 40, 150); print('1.5 K/W: T', Tw, 'P', 20 * rds(Tw), 'R for 150 C', 110 / 20 / rds(150), 'critical R', Rc, 'at', m.x, 'loop gain', 20 * rds(Tw) * 2.3 / (Tw + 273) * 1.5)
    for t in (100, 125): print(t, 20 * rds(t))
    x = Tw; it = [25]
    for _ in range(5): it.append(Ta + 1.5 * 20 * rds(it[-1]))
    print('iteration', it)
    for R, c, ls in ((1.5, BLUE, '-'), (3, GREY, '--')): ax.plot(T, (T - Ta) / R, color=c, ls=ls)
    ax.plot(Tw, 20 * rds(Tw), 'o', color=INK, ms=10, zorder=5); ax.plot([Tw, Tw], [0, 20 * rds(Tw)], color=INK, lw=1.2, ls=(0, (4, 4))); ax.annotate(f'{Tw:.0f} °C', (Tw, 0), (8, 8), textcoords='offset points')
    ax.set_xlim(40, 232); ax.set_ylim(0, 100); ax.text(226, 82, 'loss $I^2R(T)$', color=RED, ha='right', va='bottom', rotation=0) if 0 else note(ax, 'loss $I^2R(T)$', (205, 20 * rds(205)), (196, 84), RED)
    note(ax, 'removed, 1.5 K/W', (165, 125 / 1.5), (118, 92), BLUE); note(ax, 'removed, 3 K/W:\nnever enough', (180, 140 / 3), (205, 27), GREY); note(ax, 'stable', (Tw + 1, 20 * rds(Tw) + 1), (70, 58), INK); return f

# ---------- thermal and electrical circuit ----------
@fig('EE463/B12_thermal_circuit')
def thermal_circuit():
    f, ax = canvas(8, 7, (0, 10), (0, 8.75)); d = (.9, .6)
    solid(ax, [(2, 5.2), (6.2, 5.2), (6.2, 6.9), (2, 6.9)], depth=d, z=2); ax.text(4.1, 5.75, 'mass, $C_{th}$', ha='center', va='center', zorder=5); ax.text(4.1, 6.4, '$T$', color=RED, ha='center', va='center', zorder=5, fontsize=22)
    ax.annotate('', (1.95, 6.05), (.5, 6.05), arrowprops=dict(arrowstyle='simple,head_width=1.5,head_length=1,tail_width=.7', color=ORANGE), zorder=6); ax.text(1.15, 6.65, '$P$', color=ORANGE, ha='center', fontsize=21)
    for y in (5.75, 6.45, 7.1): s = np.linspace(0, 1, 60); ax.plot(7.25 + 1.0 * s, y + .1 * np.sin(4 * np.pi * s), color=RED, lw=2); ax.annotate('', (8.6, y), (8.2, y + .02), arrowprops=dict(arrowstyle='-|>', color=RED, lw=2, mutation_scale=16, shrinkA=0, shrinkB=0))
    ax.text(9.35, 6.45, '$T_a$', color=BLUE, fontsize=22, ha='center', va='center'); ax.text(7.9, 7.65, '$R_{th}$', color=RED, ha='center')
    y0, y1 = .9, 3.6; wire(ax, (1.3, y0), (1.3, 1.7)); wire(ax, (1.3, 2.8), (1.3, y1), (5.2, y1)); wire(ax, (1.3, y0), (9, y0), (9, 1.7)); ax.add_patch(Circle((1.3, 2.25), .55, fc='white', ec=INK, lw=2.2)); vec(ax, (1.3, 1.85), (1.3, 2.65), color=ORANGE, lw=2.4); ax.text(.5, 2.25, '$P$', color=ORANGE, ha='center', va='center', fontsize=21)
    wire(ax, (4.1, y1), (4.1, 2.4)); wire(ax, (4.1, 2.1), (4.1, y0)); [wire(ax, (3.6, y), (4.6, y), lw=3) for y in (2.4, 2.1)]; ax.text(4.85, 2.25, '$C_{th}$', va='center', fontsize=20)
    k = np.linspace(0, 1, 15); z = np.where(np.arange(15) % 2, .2, -.2); z[[0, 1, -2, -1]] = 0; wire(ax, (5.2, y1), *zip(5.2 + 2.4 * k, y1 + z), (9, y1), (9, 2.8)); ax.text(6.4, 4.1, '$R_{th}$', color=RED, ha='center', fontsize=20)
    ax.add_patch(Circle((9, 2.25), .55, fc='white', ec=INK, lw=2.2)); ax.text(9, 2.5, '+', ha='center', va='center', fontsize=17); ax.text(9, 1.98, '\u2212', ha='center', va='center', fontsize=17); ax.text(8.2, 2.25, '$T_a$', color=BLUE, ha='center', va='center', fontsize=20)
    for x in (4.1,): ax.plot([x, x], [y1, y0], 'o', color=INK, ms=7)
    ax.text(4.1, 4.05, '$T$', color=RED, ha='center', fontsize=21); return f

# ---------- conduction ----------
@fig('EE463/B12_conduction_block')
def conduction_block():
    """bar with length l and cross-section A; heat flows along it"""
    f, ax = canvas(8, 5.4, (-1.7, 10.6), (-1.7, 6)); D = np.array((1.7, 1.25)); n = 60; cm = plt.get_cmap('coolwarm_r')
    for k in range(n):                                                      # colour falls from hot to cold
        a, b = 7 * k / n, 7 * (k + 1) / n + .02; c = np.array(cm(k / n)); c[:3] = .55 * c[:3] + .45; e = c.copy(); e[:3] = .5 * e[:3] + .5
        ax.add_patch(Rectangle((a, 0), b - a, 2.3, fc=c, ec='none', zorder=2)); ax.add_patch(Polygon([(a, 2.3), (b, 2.3), (b + D[0], 2.3 + D[1]), (a + D[0], 2.3 + D[1])], fc=e, ec='none', zorder=2))
    ax.add_patch(Polygon([(7, 0), (7 + D[0], D[1]), (7 + D[0], 2.3 + D[1]), (7, 2.3)], fc='#aebfdd', ec=INK, lw=1.8, zorder=3)); ax.text(7.85, 1.8, '$A$', ha='center', va='center', zorder=4, fontsize=22)
    wire(ax, (0, 0), (7, 0), lw=1.8); wire(ax, (0, 0), (0, 2.3), (7, 2.3), lw=1.8); wire(ax, (0, 2.3), tuple(D + (0, 2.3)), tuple(D + (7, 2.3)), lw=1.8); ax.lines[-1].set_zorder(4)
    for l in ax.lines: l.set_zorder(4)
    B = lambda x: ax.annotate('', (x + 1.5, 1.15), (x, 1.15), arrowprops=dict(arrowstyle='simple,head_width=1.5,head_length=1,tail_width=.7', color=ORANGE), zorder=6)
    B(-1.6); B(8.95) if 0 else ax.annotate('', (10.5, 1.85), (8.95, 1.85), arrowprops=dict(arrowstyle='simple,head_width=1.5,head_length=1,tail_width=.7', color=ORANGE), zorder=6); ax.text(-.95, 1.75, '$P$', color=ORANGE, ha='center', fontsize=22); ax.text(9.65, 2.45, '$P$', color=ORANGE, ha='center', fontsize=22)
    ax.text(1.0, 1.15, '$T_2$', color=RED, ha='center', va='center', zorder=5, fontsize=23); ax.text(6.2, 1.15, '$T_1$', color=BLUE, ha='center', va='center', zorder=5, fontsize=23); ax.text(3.6, 1.15, 'conductivity $k$', ha='center', va='center', zorder=5)
    dim(ax, 0, 7, -.6, '$l$', above=False); return f

K = [('Copper', 400, 'm'), ('Gold', 310, 'm'), ('Aluminum', 200, 'm'), ('Iron', 80, 'm'), ('Ice', 2.2, 'n'), ('Concrete', 1.25, 'n'), ('Water', .58, 'n'), ('Epoxy', .35, 'm'), ('Wood', .12, 'n'), ('Asbestos', .08, 'n'), ('Still air', .026, 'x')]
def conductivities(which):
    f, ax = plt.subplots(figsize=(8, 5.9)); R = [r for r in K if r[2] in which]
    for y, (n, k, w) in enumerate(R[::-1]):
        c = {'m': ORANGE, 'n': BLUE, 'x': GREY}[w]; ax.barh(y, np.log10(k) + 2, .62, color=c, alpha=.85); ax.text(np.log10(k) + 2.06, y, f'{k:g}' if n != 'Concrete' else '1–1.5', va='center', color=c); ax.text(-.08, y, n, ha='right', va='center')
    ax.set_yticks([]); ax.set_xticks(range(5), ['0.01', '0.1', '1', '10', '100']); ax.set_xlim(0, 5.1); ax.spines[['top', 'right', 'left']].set_visible(False); ax.grid(axis='x', color=SOFT); ax.set_axisbelow(True); ax.set_xlabel('Thermal conductivity $k$ (W/(m·K)), logarithmic scale'); return f
@fig('EE463/B12_conductivity_nonmetals')
def cond_n(): return conductivities('nx')
@fig('EE463/B12_conductivity_all')
def cond_a(): return conductivities('mnx')

@fig('EE463/B12_conduction_profile')
def conduction_profile():
    """temperature along a bar: a straight line, its slope is P/(kA)"""
    f, (a, b) = plt.subplots(2, 1, figsize=(8, 5.8), gridspec_kw=dict(height_ratios=[1, 2.6], hspace=.12), sharex=True); a.axis('off'); a.set_ylim(0, 1.25); cm = plt.get_cmap('coolwarm_r')
    for k in range(80): c = np.array(cm(k / 80)); c[:3] = .55 * c[:3] + .45; a.add_patch(Rectangle((k / 80, .15), 1 / 80 + .002, .7, fc=c, ec='none'))
    a.add_patch(Rectangle((0, .15), 1, .7, fc='none', ec=INK, lw=1.8)); a.text(.5, .5, 'resistance  $R=l/(kA)$', ha='center', va='center')
    for x in (-.17, 1.02): a.annotate('', (x + .15, .5), (x, .5), arrowprops=dict(arrowstyle='simple,head_width=1.3,head_length=.8,tail_width=.6', color=ORANGE)); a.text(x + .06, .8, '$P$', color=ORANGE, ha='center', fontsize=20)
    b.spines[:].set_visible(False); b.set_xticks([]); b.set_yticks([]); b.plot([0, 1], [1, .3], color=RED); b.plot([-.17, 0], [1, 1], color=LIGHT, lw=2); b.plot([1, 1.17], [.3, .3], color=LIGHT, lw=2); b.set_xlim(-.3, 1.25); b.set_ylim(-.12, 1.2)
    vec(b, (-.2, 0), (1.22, 0), lw=1.4); vec(b, (-.2, 0), (-.2, 1.15), lw=1.4); b.text(-.23, 1.12, '$T$', ha='right', va='center'); b.text(1.2, -.1, '$x$', ha='center'); b.text(-.05, 1.05, '$T_2$', color=RED, fontsize=21, ha='center'); b.text(1.08, .36, '$T_1$', color=BLUE, fontsize=21, ha='center')
    for x in (0, 1): b.plot([x, x], [0, 1.2], color=GREY, lw=1.1, ls=(0, (4, 4)), zorder=0)
    b.annotate('', (1.0, .3), (1.0, 1), arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=1.3, mutation_scale=13, shrinkA=0, shrinkB=0)); b.plot([0, 1], [1, 1], color=GREY, lw=1.1, ls=(0, (4, 4)), zorder=0); b.text(1.03, .72, '$\\Delta T = P\\,R$', va='center'); b.text(.27, .42, 'slope $-\\,P/(kA)$', color=RED, ha='center', rotation=0); return f

LAY = [('silicon', .12e-3, 110), ('solder', .05e-3, 50), ('copper', 2e-3, 390)]
def stack(P=40, a=6.3e-3, Apkg=2.5e-4):
    """layers below a 40 mm2 chip; heat spreads at 45 degrees in the copper; grease and mica over the whole package"""
    r = [LAY[0][1] / (LAY[0][2] * a * a), LAY[1][1] / (LAY[1][2] * a * a), LAY[2][1] / (LAY[2][2] * a * (a + 2 * LAY[2][1]))]
    return r + [50e-6 / (2 * Apkg), 100e-6 / (.5 * Apkg)]
@fig('EE463/B12_layers')
def layers():
    r = stack(); print('layers K/W', [round(x, 3) for x in r], 'junction-case', sum(r[:3]))
    f, (ax, b) = plt.subplots(1, 2, figsize=(13.6, 5.8), gridspec_kw=dict(width_ratios=[1, 1.3], wspace=.02)); ax.set_xlim(-.2, 9.3); ax.set_ylim(-.2, 7.4); ax.axis('off'); H = dict(ec=INK, lw=1.5)
    Y = [(5.6, 6.5, 'silicon chip, 0.12 mm', '#f3b9c3', 3.3, 5.7), (5.0, 5.6, 'solder, 0.05 mm', LIGHT, 3.3, 5.7), (3.1, 5.0, 'copper, 2 mm', '#e9b27a', .6, 8.4), (2.6, 3.1, 'grease, 0.05 mm', '#f5e3a6', .6, 8.4), (1.9, 2.6, 'mica, 0.1 mm', '#cfe3ee', .6, 8.4), (0, 1.9, 'heat sink', STEEL, 0, 9)]
    for y0, y1, n, c, x0, x1 in Y: ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, fc=c, **H, zorder=2))
    for s in (-1, 0, 1): ax.annotate('', (4.5 + s * 2.9, .7), (4.5 + s * .8, 5.9), arrowprops=dict(arrowstyle='-|>', color=RED, lw=2.4, mutation_scale=18), zorder=5)
    b.set_xlim(-.8, 1.0); b.set_ylim(-.2, 7.4); b.axis('off')
    for (y0, y1, n, c, x0, x1), q in zip(Y, r + [None]):
        y = (y0 + y1) / 2; b.text(-.76, y, n, va='center', fontsize=20)
        if q is not None: h = .34; b.add_patch(Rectangle((0, y - h / 2), q * .95, h, fc=ORANGE if n[:4] != 'mica' else RED)); b.text(q * .95 + .02, y, f'{q:.2f}', va='center', fontsize=20, color=RED if n[:4] == 'mica' else INK)
    b.text(0, 6.95, 'thermal resistance (K/W)', fontweight='bold', va='center', fontsize=20); return f

# ---------- convection ----------
def blasius(Pr=.7):
    s = solve_ivp(lambda e, y: [y[1], y[2], -.5 * y[0] * y[2]], (0, 10), [0, 0, .33206], dense_output=True, rtol=1e-9); e = np.linspace(0, 10, 800); fpp = np.maximum(s.sol(e)[2], 0)
    g = np.cumsum(fpp ** Pr) * (e[1] - e[0]); return e, s.sol(e)[1], 1 - g / g[-1]
@fig('EE463/B12_boundary_layer')
def boundary_layer():
    """laminar layer on a hot plate, exact profiles (Blasius, Pr = 0.7): thickness grows with the square root of the distance"""
    e, u, th = blasius(); f, ax = plt.subplots(figsize=(8, 5.6)); ax.axis('off'); ax.set_xlim(-1.9, 11.4); ax.set_ylim(-2.6, 6.4); x = np.linspace(0, 10, 300); S = 1.12
    F = th[None, :]; X, Yy = np.meshgrid(np.linspace(.01, 10, 300), np.linspace(0, 5.6, 200)); Tq = np.interp(Yy / (S * np.sqrt(X) / 5 * 1.0) , e, th); ax.imshow(Tq, extent=(0, 10, 0, 5.6), origin='lower', cmap='Reds', vmin=0, vmax=1.5, aspect='auto', alpha=.8, zorder=1)
    ax.add_patch(Rectangle((0, -.7), 10, .7, fc=STEEL, ec=INK, lw=1.8, zorder=3)); ax.text(5, -.36, 'hot surface', ha='center', va='center', zorder=4, color=RED); ax.plot(x, S * np.sqrt(x) , color=BLUE, lw=1.8, ls=(0, (5, 4)), zorder=4)
    for y in (.6, 1.9, 3.2, 4.5): vec(ax, (-1.8, y), (-.35, y), color=BLUE, lw=2)
    ax.text(-1.1, 5.1, 'cool air, $v$', color=BLUE, ha='center')
    for x0 in (2.2, 6.6):
        yy = np.linspace(0, 5.2, 10); uu = 1.75 * np.interp(yy / (S * np.sqrt(x0) / 5), e, u); ax.plot([x0, x0], [0, 5.2], color=INK, lw=1.1, zorder=5); yf = np.linspace(0, 5.2, 200); ax.plot(x0 + 1.75 * np.interp(yf / (S * np.sqrt(x0) / 5), e, u), yf, color=BLUE, lw=1.4, zorder=5)
        for a, b in zip(yy[1:], uu[1:]): ax.annotate('', (x0 + b, a), (x0, a), arrowprops=dict(arrowstyle='-|>', color=BLUE, lw=1.6, mutation_scale=13, shrinkA=0, shrinkB=0), zorder=6)
    note(ax, 'slow, warm layer', (9.2, 2.3), (8.9, 6.0), RED); ax.lines[-1].set_zorder(5) if ax.lines else 0
    for x0 in (1.2, 3.7, 6.2, 8.7): ax.annotate('', (x0, .05) if 0 else (x0, -.72), (x0, -1.75), arrowprops=dict(arrowstyle='-|>', color=ORANGE, lw=2.6, mutation_scale=18), zorder=4)
    ax.text(5, -2.35, 'heat $P$', color=ORANGE, ha='center', va='center'); return f

@fig('EE463/B12_natural_forced')
def natural_forced():
    f, ax = canvas(8, 5, (-2.9, 14.6), (-4.7, 5.3))
    o = (-1.6, 0)                                                            # vertical heat sink on a board: warm air rises
    A.cuboid(ax, 0, 0, -.2, .18, 4.2, 4.2, o, **A.BOARD, zo=1); L, n, t = 2.4, 8, .07; A.cuboid(ax, -.3, .9, .5, .3, L, L, o, zo=3)
    for k in range(n): A.cuboid(ax, -1.25, .9 + k * (L - t) / (n - 1), .5, .95, t, L, o, lw=1, zo=3.1)
    for k in range(4): x, y = A.iso(-.8, 1.2 + .55 * k, .5 + L + .25, o); s = np.linspace(0, 1, 40); ax.plot(x + .12 * np.sin(2 * np.pi * 1.5 * s), y + 1.2 * s, color=RED, lw=2.4, zorder=6); ax.annotate('', (x, y + 1.55), (x, y + 1.15), arrowprops=dict(arrowstyle='-|>', color=RED, lw=2.4, mutation_scale=16, shrinkA=0, shrinkB=0), zorder=6)
    for k in range(4): x, y = A.iso(-.8, 1.2 + .55 * k, .3, o); ax.annotate('', (x, y - .15), (x, y - 1.15), arrowprops=dict(arrowstyle='-|>', color=BLUE, lw=2.4, mutation_scale=16), zorder=6)
    o = (6.6, -.2); A.cuboid(ax, -.9, -.4, -.2, 4.9, 3.6, .2, o, **A.BOARD, zo=1); A.heatsink(ax, .9, .2, 0, o, 2.4, 2.4, n=9, zo=3)
    c = A.iso(-.35, 1.4, .85, o); from matplotlib.patches import Ellipse
    P = [A.iso(-.35, 1.4 + p, .85 + q, o) for p, q in ((-1.05, -.85), (1.05, -.85), (1.05, 1.0), (-1.05, 1.0))]; ax.add_patch(Polygon(P, fc=STEEL_TOP, ec=INK, lw=1.6, zorder=5, joinstyle='round')); th = np.linspace(0, 2 * np.pi, 80); R = lambda r, t: np.array([A.iso(-.35, 1.4 + r * np.cos(q), .92 + r * np.sin(q), o) for q in np.atleast_1d(t)])
    ax.add_patch(Polygon(R(.82, th), fc='white', ec=INK, lw=1.4, zorder=5.1))
    for k in range(5): q = np.linspace(0, .85, 12) + k * 2 * np.pi / 5; ax.add_patch(Polygon(np.vstack([R(.18, q[0]), R(.76, q), R(.18, q[-1] + .3)]), fc='#8d939e', ec=INK, lw=.9, zorder=5.2))
    ax.add_patch(Polygon(R(.2, th), fc=STEEL, ec=INK, lw=1.2, zorder=5.3))
    for v in (.75, 2.0): a, b = A.iso(-2.6, v, .85, o), A.iso(-1.1, v, .85, o); ax.annotate('', b, a, arrowprops=dict(arrowstyle='-|>', color=BLUE, lw=3, mutation_scale=22), zorder=4)
    for v in (.75, 2.0): a, b = A.iso(3.45, v, .8, o), A.iso(4.9, v, .8, o); ax.annotate('', b, a, arrowprops=dict(arrowstyle='-|>', color=RED, lw=3, mutation_scale=22), zorder=4)
    ax.text(.2, -4.2, 'Natural: warm air rises', ha='center', va='center', fontweight='bold'); ax.text(8.9, -4.2, 'Forced: a fan pushes', ha='center', va='center', fontweight='bold'); return f

@fig('EE463/B12_flow_types')
def flow_types():
    f, axs = plt.subplots(2, 1, figsize=(8, 5.8), gridspec_kw=dict(hspace=.28)); rng = np.random.default_rng(4); X, Y = np.meshgrid(np.linspace(0, 10, 500), np.linspace(-1, 1, 160))
    for ax, turb in zip(axs, (0, 1)):
        ax.axis('off'); ax.set_xlim(-.1, 13.2); ax.set_ylim(-1.35, 1.75); psi = Y - Y ** 3 / 3 if not turb else np.sign(Y) * (1 - (1 - np.abs(Y)) ** (8 / 7)) * .62
        if turb:                                                            # eddies added to the stream function; they vanish at the walls
            for _ in range(46): x0, y0, s = rng.uniform(0, 10), rng.uniform(-.8, .8), rng.uniform(.16, .4); psi = psi + rng.choice([-1, 1]) * .42 * s * np.exp(-((X - x0) ** 2 / 2.4 + (Y - y0) ** 2) / (2 * s * s)) * (1 - Y ** 4)
        ax.contour(X, Y, psi, levels=np.linspace(-.63, .63, 12 if not turb else 14), colors=[BLUE], linewidths=1.8, linestyles='solid')
        for s in (-1, 1): ax.add_patch(Rectangle((0, 1 if s > 0 else -1.22), 10, .22, fc='#f3b9c3', ec=INK, lw=1.4))
        y = np.linspace(-1, 1, 200); u = 1 - y ** 2 if not turb else (1 - np.abs(y)) ** (1 / 7) * .82; x0 = 10.7; ax.plot(x0 + 1.9 * u, y, color=BLUE, lw=2.4); ax.plot([x0, x0], [-1, 1], color=INK, lw=1.2)
        for q in np.linspace(-.8, .8, 7): w = 1.9 * np.interp(q, y, u); ax.annotate('', (x0 + w, q), (x0, q), arrowprops=dict(arrowstyle='-|>', color=BLUE, lw=1.3, mutation_scale=11, shrinkA=0, shrinkB=0))
        ax.text(0, 1.52, ('Laminar: layers do not mix', 'Turbulent: eddies carry heat away from the wall')[turb], fontweight='bold', va='center')
    axs[1].text(11.6, -1.35, 'mean velocity', color=BLUE, ha='center', va='center', fontsize=15); axs[0].text(11.6, -1.35, 'velocity', color=BLUE, ha='center', va='center', fontsize=15); return f

@fig('EE463/B12_fins_area')
def fins_area():
    f, ax = canvas(8, 5.8, (-.6, 14.2), (-6.6, 4.2)); o1, o2 = (0, 0), (6.6, 0)
    A.cuboid(ax, 0, 0, 0, 3.4, 3.4, .3, o1, zo=2); A.cuboid(ax, 0, 0, 0, 3.4, 3.4, .3, o2, zo=2); t = .1
    for k in range(10): A.cuboid(ax, 0, k * (3.4 - t) / 9, .3, 3.4, t, 1.05, o2, lw=1, zo=2.1)
    for x, n, a, r in ((2.95, 'Flat plate', '$A$ = 0.01 m²', '14 K/W'), (9.55, '10 fins, 30 mm high', '$A$ = 0.07 m²', '2 K/W')): ax.text(x, -2.7, n, ha='center', va='center', fontweight='bold'); ax.text(x, -3.8, a, ha='center', va='center', color=BLUE); ax.text(x, -5, r, ha='center', va='center', color=RED, fontsize=24, fontweight='bold')
    ax.text(6.3, -6.2, 'base 100 mm × 100 mm, $h$ = 7 W/(m²·K)', ha='center', va='center', color=GREY, fontsize=15); return f

def h_plate(v, L, k=.0263, nu=1.6e-5, Pr=.71): return .664 * k / L * np.sqrt(v * L / nu) * Pr ** (1 / 3)
@fig('EE463/B12_h_speed')
def h_speed():
    f, ax = plot(8, 5.8, 'Air speed $v$ (m/s)', '$h$ (W/(m²·K))'); v = np.linspace(0, 10, 400); print('h 2 m/s 0.1 m', h_plate(2, .1), 'factor', h_plate(1, 1), 'Re', 2 * .1 / 1.6e-5)
    ax.axhspan(5, 10, color=GREY, alpha=.25, lw=0); ax.text(9.9, 7.4, 'natural convection', color=GREY, ha='right', va='center')
    for L, c in ((.05, RED), (.1, BLUE), (.2, GREEN)): ax.plot(v[8:], h_plate(v[8:], L), color=c); ax.text(10.15, h_plate(10, L), f'$L$ = {1000 * L:.0f} mm', color=c, va='center')
    ax.plot(2, h_plate(2, .1), 'o', color=BLUE, ms=10); ax.annotate('17', (2, h_plate(2, .1)), (-6, 10), textcoords='offset points', color=BLUE, ha='right'); ax.set_xlim(0, 10); ax.set_ylim(0, 60); return f

@fig('EE463/B12_h_ranges')
def h_ranges():
    f, ax = plt.subplots(figsize=(8, 4.6)); ax.set_xscale('log'); ax.set_xlim(3, 4e4); ax.set_ylim(-.6, 2.7); ax.spines[['top', 'right', 'left']].set_visible(False); ax.set_yticks([]); ax.grid(axis='x', color=SOFT); ax.set_axisbelow(True)
    for y, (a, b, n, c) in enumerate(((50, 20000, 'liquid, forced', BLUE), (10, 300, 'air, forced', ORANGE), (5, 10, 'air, natural', GREY))): ax.barh(y, b - a, .42, left=a, color=c); ax.text(a, y + .32, n, color=c if c != GREY else INK, va='bottom', ha='left'); ax.text(b * 1.12, y, f'{a}–{b:,}'.replace(',', ' '), va='center') if b < 1e4 else ax.text(b * .85, y, f'{a}–{b:,}'.replace(',', ' '), va='center', ha='right', color='white')
    ax.set_xlabel('$h$ (W/(m²·K)), logarithmic scale'); return f

@fig('EE463/B12_fin_efficiency')
def fin_efficiency():
    """temperature along an aluminium fin of 1 mm: cosh(m(H-x))/cosh(mH), m = sqrt(2h/(k t))"""
    k, t = 200, 1e-3; f, (a, b) = plt.subplots(2, 1, figsize=(8, 6.6), gridspec_kw=dict(hspace=.42, height_ratios=[1, 1.15])); H = 60; x = np.linspace(0, H, 200)
    for q in (a, b): q.spines[['top', 'right']].set_visible(False); q.grid(color=SOFT); q.set_axisbelow(True)
    for h, c, n in ((7, BLUE, '$h$ = 7 (natural)'), (50, RED, '$h$ = 50 (fan)')):
        m = np.sqrt(2 * h / (k * t)); a.plot(x, 100 * np.cosh(m * (H - x) / 1e3) / np.cosh(m * H / 1e3), color=c); L = np.linspace(.5, 100, 200); b.plot(L, 100 * np.tanh(m * L / 1e3) / (m * L / 1e3), color=c); b.text(101, 100 * np.tanh(m * .1) / (m * .1), n, color=c, va='center')
        for q in (30, 60, 100): print('h', h, 'm', round(m, 1), 'H', q, 'eta', np.tanh(m * q / 1e3) / (m * q / 1e3), 'mH', m * q / 1e3)
        if h == 50: m1 = m
    a.set_ylim(0, 108); a.set_xlim(0, 60); a.set_ylabel('$\\Delta T(x)/\\Delta T_{base}$ (%)', fontsize=15); a.set_xlabel('Position $x$ along a 60 mm fin (mm)'); b.set_ylim(0, 108); b.set_xlim(0, 100); b.set_ylabel('Fin efficiency $\\eta$ (%)', fontsize=15); b.set_xlabel('Fin height $H$ (mm)')
    y = 100 * np.tanh(m1 * .03) / (m1 * .03); b.plot(30, y, 'o', color=RED, ms=9); b.annotate(f'{y:.0f} %', (30, y), (0, -24), textcoords='offset points', color=RED, ha='center'); return f

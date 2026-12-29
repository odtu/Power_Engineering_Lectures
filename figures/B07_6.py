"""Package B07, part 6: equivalent circuit and tests of the induction machine (EE362/11)"""
from kit import *
from matplotlib.patches import Wedge
def P(r, deg): return np.array([r * np.cos(np.radians(deg)), r * np.sin(np.radians(deg))])
def L_(d, *pts, c=INK):
    for a, b in zip(pts[:-1], pts[1:]): d += elm.Line().at(a).to(b).color(c)
def txt(d, xy, s, color=INK, **kw): d += elm.Label().at(xy).label(s, color=color, halign=kw.pop('ha', 'center'), valign=kw.pop('va', 'center'), **kw)

@fig('EE362/B07_transformer_analogy')
def analogy():
    f, ax = canvas(12.6, 5.6, (0, 25.2), (0, 11.2)); x, y, W, H, w = 2.6, 1.7, 6.4, 6.4, 1.35; dp = (.9, .6)
    solid(ax, [(x, y), (x + W, y), (x + W, y + H), (x, y + H)], holes=[[(x + w, y + w), (x + W - w, y + w), (x + W - w, y + H - w), (x + w, y + H - w)]], depth=dp)
    a = coil3d(ax, x, w, y + 1.8, y + 4.6, turns=6, depth=dp, color=RED, lead=1.5); m = x + W - w; b = coil3d(ax, m, w, y + 1.8, y + 4.6, turns=6, depth=dp, color=BLUE, lead=.9)
    ax.plot([b[0][0], b[0][0]], [b[0][1], b[1][1]], color=BLUE, lw=4, zorder=2.4, solid_capstyle='round'); ax.text(1.0, y + 3.2, '$V_1$', ha='right', va='center', color=BLUE, fontsize=21); [ax.add_patch(Circle(q, .12, fc='white', ec=INK, lw=1.5, zorder=5)) for q in a]; ax.text(x + W / 2 + .3, .55, 'secondary short-circuited', ha='center', va='center'); ax.text(x + W / 2 + .3, 10.3, 'Transformer', ha='center', va='center', fontsize=20, fontweight='bold')
    c = np.array([18.6, 5.3]); ax.add_patch(Circle(c, 4.1, fc=STEEL, ec=INK, lw=1.7)); ax.add_patch(Circle(c, 2.95, fc='white', ec=INK, lw=1.5)); ax.add_patch(Circle(c, 2.72, fc=STEEL_TOP, ec=INK, lw=1.7)); ax.add_patch(Circle(c, .6, fc=STEEL_SIDE, ec=INK, lw=1.4))
    for k in range(24): ax.add_patch(Circle(c + P(3.25, 7.5 + 15 * k), .23, fc='#f3b6c0', ec=RED, lw=1.5, zorder=4))
    for k in range(18): ax.add_patch(Circle(c + P(2.35, 20 * k), .23, fc='#b9cbe8', ec=BLUE, lw=1.5, zorder=4))
    ax.text(18.6, 10.3, 'Induction machine, $s=1$', ha='center', va='center', fontsize=20, fontweight='bold'); note(ax, 'stator winding\n= primary', c + P(3.25, 37.5), (24.1, 9.2), color=RED); note(ax, 'rotor bars\n= secondary', c + P(2.35, -20), (24.4, 1.6), color=BLUE); ax.set_xlim(0, 26.2); return f

@fig('EE362/B07_air_gap_mmf')
def air_gap_mmf():                   # B = 0.8 T, gap 0.5 mm crossed twice; iron 0.4 m at 200 A/m
    Fg, Fi = .8 * 1e-3 / (4e-7 * np.pi), .4 * 200; print('gap', Fg, 'iron', Fi); f, (a, b) = plt.subplots(1, 2, figsize=(11.4, 5.4), gridspec_kw=dict(width_ratios=[1, 1], wspace=.1)); a.set_aspect('equal'); a.axis('off'); a.set_xlim(-4.6, 4.6); a.set_ylim(-4.6, 4.6)
    a.add_patch(Circle((0, 0), 4.3, fc=STEEL, ec=INK, lw=1.7)); a.add_patch(Circle((0, 0), 2.8, fc='#ffe9b8', ec=INK, lw=1.5)); a.add_patch(Circle((0, 0), 2.45, fc=STEEL_TOP, ec=INK, lw=1.7))
    for s in (-1, 1):
        t = np.radians(np.linspace(80, -80, 60)); x, y = s * 3.6 * np.cos(t), 3.6 * np.sin(t); a.plot(np.r_[s * .5, s * .5, x, s * .5], np.r_[-2.2, 3.1, y, -3.1], color=GREEN, lw=2.3)
        a.annotate('', (s * .5, .6), (s * .5, -.4), arrowprops=dict(arrowstyle='-|>', color=GREEN, lw=2.3, mutation_scale=18)); a.plot([s * .5] * 2, [-3.3, -2], color=GREEN, lw=2.3)
    note(a, 'air gap', P(2.62, 145), (-4.4, 4.2), ha='center'); b.spines[['top', 'right', 'bottom']].set_visible(False); b.bar([0, 1], [Fg, Fi], width=.55, color=['#e7a92c', STEEL_SIDE], edgecolor=INK, lw=1.3); b.set_xticks([0, 1], ['air gap\n2 x 0.5 mm', 'iron\n0.4 m']); b.set_yticks([]); b.tick_params(length=0); b.spines['left'].set_visible(False); b.axhline(0, color=INK, lw=1.4)
    for x, v in ((0, Fg), (1, Fi)): b.text(x, v + 12, '%.0f A' % v, ha='center', va='bottom', fontsize=20)
    b.set_ylim(0, 740); b.set_xlim(-.6, 1.6); b.set_title('MMF needed for 0.8 T', fontsize=19); return f

@fig('EE362/B07_rotor_quantities')
def rotor_quantities():              # X2 = 5 R2
    f, axs = plt.subplots(1, 3, figsize=(11, 4.6), gridspec_kw=dict(wspace=.12)); X = 5; S = (1, .5, .05)
    Z = [np.hypot(1, s * X) for s in S]; I = [s / z for s, z in zip(S, Z)]
    for a, n, v, c in zip(axs, ('Voltage $sE_2$', 'Impedance', 'Current $I_2$'), (S, np.array(Z) / Z[0], np.array(I) / I[0]), ('#9db4da', '#cdb3dd', '#eb9aa6')):
        print(n, np.round(v, 3)); a.bar(range(3), v, width=.62, color=c, edgecolor=INK, lw=1.2); a.set_xticks(range(3), ['$s=%g$' % s for s in S]); a.set_yticks([]); a.tick_params(length=0); a.spines[['top', 'right', 'left']].set_visible(False); a.set_ylim(0, 1.18); a.set_title(n, fontsize=19); [a.text(k, q + .02, '%.0f %%' % (100 * q), ha='center', va='bottom') for k, q in enumerate(v)]
    return f

@fig('EE362/B07_r2_over_s')
def r2_over_s():
    f, ax = plot(8.4, 5.6, 'Rotor speed (% of $n_s$)', r"$R'_2/s$ ($\Omega$)"); n = np.linspace(0, .989, 500); ax.plot(n * 100, .596 / (1 - n), color=RED); ax.fill_between(n * 100, .596, .596 / (1 - n), color=GREEN, alpha=.16, lw=0); ax.fill_between(n * 100, 0, .596, color=RED, alpha=.2, lw=0); ax.set_ylim(0, 24); ax.set_xlim(0, 100)
    for s, t, p in ((1, 'standstill: 0.6 $\\Omega$', (12, 4.2)), (.05, '5 % slip: 11.9 $\\Omega$', (68, 13.2)), (.03, '3 % slip: 19.9 $\\Omega$', (70, 20.5))): ax.plot([100 * (1 - s)], [.596 / s], 'o', color=RED, ms=8, zorder=5, clip_on=False); note(ax, t, (100 * (1 - s), .596 / s), p, color=INK)
    ax.text(63, 7.2, 'mechanical power', color=GREEN, ha='center'); ax.annotate("$R'_2$ itself: heat", (45, .3), (42, 3.1), color=RED, ha='center', va='center', arrowprops=dict(arrowstyle='-', color=RED, lw=1.1)); return f

def eq(d, x0, off):
    """approximate circuit; the branch `off` carries no current and is drawn pale"""
    y = 4.2; p = '#d2d2d2'; c1, c2 = (p, INK) if off == 'shunt' else (INK, p); L_(d, (x0, y), (x0 + 2.4, y)); L_(d, (x0 + 2.4, y), (x0 + 2.4, 3.3), c=c1); L_(d, (x0 + 1.7, 3.3), (x0 + 3.1, 3.3), c=c1); L_(d, (x0 + 1.7, .8), (x0 + 3.1, .8), c=c1); L_(d, (x0 + 2.4, .8), (x0 + 2.4, 0), c=c1)
    d += elm.Resistor().endpoints((x0 + 1.7, 3.3), (x0 + 1.7, .8)).color(c1); d += elm.Inductor().endpoints((x0 + 3.1, .8), (x0 + 3.1, 3.3)).color(c1); txt(d, (x0 + 1.35, 2.05), '$R_c$', c1, ha='right'); txt(d, (x0 + 3.5, 2.05), '$X_m$', c1, ha='left')
    d += elm.Resistor().endpoints((x0 + 2.4, y), (x0 + 5.2, y)).color(c2).label("$R_1$", color=c2); d += elm.Inductor().endpoints((x0 + 5.2, y), (x0 + 8, y)).color(c2).label("$X_1+X'_2$", color=c2); d += elm.Resistor().endpoints((x0 + 8, y), (x0 + 8, 0)).color(c2); txt(d, (x0 + 7.5, 2.1), "$R'_2/s$", c2, ha='right'); L_(d, (x0 + 8, 0), (x0 + 2.4, 0), c=c2); L_(d, (x0 + 2.4, 0), (x0, 0)); txt(d, (x0 - .2, 2.1), '$V_1$', BLUE, ha='right'); open_term(d, (x0, y)); open_term(d, (x0, 0))
@fig('EE362/B07_two_tests')
def two_tests():
    d = circuit(fontsize=18); eq(d, 0, 'series'); eq(d, 11.6, 'shunt'); txt(d, (4, 6.3), 'No load: $s\\approx 0$', fontsize=20); txt(d, (15.6, 6.3), 'Locked rotor: $s=1$', fontsize=20); txt(d, (4, -1.0), 'rotor branch open', RED); txt(d, (15.6, -1.0), 'parallel branch negligible', RED); return d

def setup(lock):
    f, ax = canvas(11, 5.2, (0, 22), (0, 10.4)); ys = (6.9, 6.1, 5.3)
    for y, c in zip(ys, PHASE): ax.plot([.4, 14.6], [y, y], color=c, lw=2.2, zorder=1)
    box(ax, 2, 4.5, 3.8, 3.2, 'Variable\ntransformer' if lock else 'Rated\nvoltage'); 
    for x, t, y in ((7.6, 'A', ys[0]), (10, 'W', ys[0]), (10, 'W', ys[2])): ax.add_patch(Circle((x, y), .62, fc='white', ec=INK, lw=1.8, zorder=4)); ax.text(x, y, t, ha='center', va='center', zorder=5)
    ax.plot([10, 10], [ys[0] - .62, ys[2] + .62], color=GREY, lw=1.6, zorder=2); ax.add_patch(Circle((10, ys[1]), .11, fc=GREY, ec=GREY, zorder=5)); ax.plot([12.3, 12.3], [ys[0], ys[1]], color=INK, lw=1.8); ax.plot([12.3, 12.3], [ys[0], 8.4], color=INK, lw=1.8); ax.plot([13.1, 13.1], [ys[1], 8.4], color=INK, lw=1.8) if False else None
    ax.lines[-1].remove(); ax.lines[-1].remove(); ax.add_patch(Circle((12.4, 8.9), .62, fc='white', ec=INK, lw=1.8, zorder=4)); ax.text(12.4, 8.9, 'V', ha='center', va='center', zorder=5); wire(ax, (11.78, 8.9), (11.3, 8.9), (11.3, ys[0]), lw=1.8); wire(ax, (13.02, 8.9), (13.6, 8.9), (13.6, ys[1]), lw=1.8); [ax.add_patch(Circle(q, .11, fc=INK, ec=INK, zorder=5)) for q in ((11.3, ys[0]), (13.6, ys[1]))]
    cylinder(ax, 15, 18.2, 6.1, 1.75, squash=.3); cylinder(ax, 18.3, 20.6, 6.1, .32, squash=.3, z=4); ax.text(16.5, 6.1, 'Motor', ha='center', va='center', zorder=6)
    if lock: ax.add_patch(Rectangle((19.5, 5.2), .85, 1.8, fc=RED, ec=INK, lw=1.6, zorder=6)); ax.plot([19.92, 19.92], [5.2, 3.3], color=INK, lw=4); ax.plot([18.9, 21], [3.3, 3.3], color=INK, lw=2.4); ax.text(19.9, 7.6, 'locked', color=RED, ha='center', va='center')
    else: t = np.radians(np.linspace(-120, 130, 60)); ax.plot(20.0 + .55 * np.cos(t), 6.1 + 1.1 * np.sin(t), color=GREEN, lw=2.4, zorder=7); ax.annotate('', (20.0 + .55 * np.cos(t[-1]) - .05, 6.1 + 1.1 * np.sin(t[-1])), (20.0 + .55 * np.cos(t[-8]), 6.1 + 1.1 * np.sin(t[-8])), arrowprops=dict(arrowstyle='-|>', color=GREEN, lw=2.4, mutation_scale=17), zorder=7); ax.text(20, 8.0, 'nothing on\nthe shaft', color=GREEN, ha='center', va='center')
    y = 2.6; ax.text(.6, y, 'About 10 to 15 % voltage, rated current' if lock else 'Rated voltage, about 30 % current', va='center', color=BLUE); ax.text(.6, y - 1.3, 'Power: copper losses' if lock else 'Power: core loss, friction and windage', va='center', color=ORANGE); ax.set_ylim(.6, 10); return f
@fig('EE362/B07_locked_setup')
def s1(): return setup(True)
@fig('EE362/B07_noload_setup')
def s2(): return setup(False)

@fig('EE362/B07_z_triangle')
def z_triangle():
    f, ax = canvas(7.6, 6.4, (-1.2, 9.6), (-1.6, 7.8)); r, x = 2.7, 6.8; k = .5; ax.add_patch(Polygon([(0, 0), (r, 0), (r, x)], fc='#f6f7fa', ec='none')); ax.plot([0, r], [0, 0], color=RED, lw=5); ax.plot([r, r], [0, x], color=PURPLE, lw=5); ax.plot([0, r], [0, x], color=BLUE, lw=5); ax.plot([r - .35, r - .35, r], [0, .35, .35], color=INK, lw=1.2); ax.plot(r, x / 2, 'o', color=PURPLE, ms=11)
    ax.text(r / 2, -.7, "$r_1+r'_2=P_{phase}/I_1^2$", color=RED, ha='center', va='center', fontsize=20); ax.text(r + .4, x * .75, "$X'_2$", color=PURPLE, va='center', fontsize=21); ax.text(r + .4, x * .25, '$X_1$', color=PURPLE, va='center', fontsize=21); ax.text(r + 1.7, x / 2, r'$\sqrt{Z_{eq}^2-(r_1+r^\prime_2)^2}$', color=PURPLE, va='center', fontsize=20); ax.text(r / 2 - .5, x / 2 + .5, r'$Z_{eq}=\dfrac{V_1}{I_1}$', color=BLUE, ha='right', va='center', fontsize=20); ax.set_xlim(-2.4, 9.8); return f

@fig('EE362/B07_friction')
def friction():
    f, ax = plot(8.4, 5.6, r'$V_1^2$ ($10^3$ V$^2$)', 'No-load power without copper loss (W)'); V = np.array([415, 370, 320, 260, 200, 150]); g = lambda q: 1150 + 500 * q / 415 ** 2; x = np.linspace(0, 415 ** 2, 50); ax.plot(V ** 2 / 1e3, g(V ** 2.), 'o', color=BLUE, ms=10, zorder=5); lo = 150 ** 2; m = x >= lo; ax.plot(x[m] / 1e3, g(x[m]), color=BLUE); ax.plot([0, lo / 1e3], [1150, g(lo)], color=BLUE, ls=(0, (4, 4))); ax.fill_between(x / 1e3, 0, 1150, color=GREY, alpha=.2, lw=0); ax.fill_between(x / 1e3, 1150, g(x), color=ORANGE, alpha=.25, lw=0)
    ax.text(90, 550, 'friction and windage: 1150 W', ha='center', va='center'); ax.text(118, 1270, 'core loss', color=ORANGE, ha='center', va='center'); ax.annotate('rated voltage', (415 ** 2 / 1e3, 1650), (150, 1840), ha='center', va='center', arrowprops=dict(arrowstyle='-', color=INK, lw=1.1)); ax.set_xlim(0, 185); ax.set_ylim(0, 2000); return f

"""Package B07, part 5: slip, rotor frequency, force on a bar (EE362/10)"""
from kit import *
from matplotlib.patches import Wedge
def P(r, deg): return np.array([r * np.cos(np.radians(deg)), r * np.sin(np.radians(deg))])
def turn(ax, c, r, t0, t1, color=INK, lw=2.4):
    t = np.radians(np.linspace(t0, t1, 120)); x, y = c[0] + r * np.cos(t), c[1] + r * np.sin(t); ax.plot(x[:-2], y[:-2], color=color, lw=lw); ax.annotate('', (x[-1], y[-1]), (x[-6], y[-6]), arrowprops=dict(arrowstyle='-|>', color=color, lw=lw, mutation_scale=18, shrinkA=0, shrinkB=0))

@fig('EE362/B07_pole_fields')
def pole_fields():
    f, ax = canvas(11, 6.4, (0, 22), (0, 12.8)); R = 4
    for c, n, a, b in (((5.6, 7.4), 2, 'one turn per period', '3000 rpm at 50 Hz'), ((16.4, 7.4), 4, 'half a turn per period', '1500 rpm at 50 Hz')):
        c = np.array(c); ax.add_patch(Circle(c, R, fc=STEEL, ec=INK, lw=1.6)); ax.add_patch(Circle(c, 2.9, fc='white', ec=INK, lw=1.2)); ax.add_patch(Circle(c, 2.45, fc=STEEL_TOP, ec=INK, lw=1.6)); w = 360 / n
        for k in range(n): q = 90 + k * w; N = k % 2 == 0; ax.add_patch(Wedge(c, 3.75, q - .36 * w, q + .36 * w, width=.85, fc='#f3b6c0' if N else '#b9cbe8', ec=INK, lw=1.2)); ax.text(*(c + P(3.32, q)), 'N' if N else 'S', ha='center', va='center')
        if n == 2:
            for x in (-1.2, 0, 1.2): vec(ax, c + (x, 2.65), c + (x, -2.7), color=GREEN, lw=2)
        else:
            for k in (0, 2):
                for s in (-1, 1): a0, a1 = c + P(2.65, 90 + k * 90 + s * 16), c + P(2.7, 90 + k * 90 + s * 74); ax.annotate('', a1, a0, arrowprops=dict(arrowstyle='-|>', color=GREEN, lw=2, mutation_scale=17, shrinkA=0, shrinkB=0, connectionstyle='arc3,rad=%g' % (-.5 * s)))
        turn(ax, c, 4.6, 92, 450 if n == 2 else 268, RED); ax.text(c[0], 1.55, a, ha='center', va='center', color=RED, fontsize=19); ax.text(c[0], .55, b, ha='center', va='center', fontsize=19); ax.text(c[0] - 4.9, 12.2, '%d poles' % n, ha='center', va='center', fontsize=20, fontweight='bold')
    return f

@fig('EE362/B07_slip_second')
def slip_second():
    f, ax = canvas(10, 5.4, (0, 20), (0, 10.8)); R = 3
    for c, n, sub, d, col in (((5, 5.6), 'Field', '1500 rpm: 25 turns', 90, GREEN), ((15, 5.6), 'Rotor', '1455 rpm: 24.25 turns', 180, BLUE)):
        c = np.array(c); ax.add_patch(Circle(c, R, fc=STEEL_TOP if n == 'Rotor' else 'white', ec=INK, lw=1.8))
        if n == 'Rotor':
            for k in range(16): ax.add_patch(Circle(c + P(2.55, 22.5 * k), .24, fc=RED if k == 8 else STEEL_SIDE, ec=INK, lw=1, zorder=4))
            ax.plot(*zip(c, c + P(3.4, 90)), color=GREY, lw=1.4, ls=(0, (5, 4))); turn(ax, c, 1.2, 180, 446, GREY, 1.8)
        vec(ax, c, c + P(2.25 if n == 'Rotor' else 2.9, d), color=col, lw=3.4); turn(ax, c, 3.55, 200, 150 + 360 - 250, INK); ax.text(c[0], 9.9, n, ha='center', va='center', fontsize=21, fontweight='bold'); ax.text(c[0], 1.3, sub, ha='center', va='center', fontsize=19)
    ax.text(10, .25, 'after one second, both started upwards', ha='center', va='center', color=GREY); return f

@fig('EE362/B07_slip_line')
def slip_line():
    f, ax = canvas(12, 3.7, (-6.5, 17.5), (-3, 4.4)); L = 10
    for a, b, c, t in ((-4.5, 0, '#f3d6da', 'braking'), (0, L, '#dbe6f5', 'motor'), (L, 14.5, '#e0efe1', 'generator')): ax.add_patch(Rectangle((a, -.45), b - a, .9, fc=c, ec='none')); ax.text((a + b) / 2 - (2.4 if t == 'motor' else 0), 0, t, ha='center', va='center', fontsize=19)
    ax.annotate('', (15.4, -.45), (-4.7, -.45), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.6, mutation_scale=16)); ax.text(15.6, -.45, '$n_r$', va='center', fontsize=20)
    for x, s, n in ((0, '1', '0'), (5, '0.5', '750'), (L, '0', '1500 rpm')): ax.plot([x, x], [-.6, .6], color=INK, lw=2); ax.text(x, 1.2, '$s=%s$' % s, ha='center', va='center', fontsize=20); ax.text(x, -1.25, n, ha='center', va='center', fontsize=18)
    ax.plot([9.7], [0], 'o', color=RED, ms=9, zorder=5); ax.annotate('rated load\n$s=0.03$, 1455 rpm', (9.7, .15), (8.0, 3.2), ha='center', va='center', color=RED, arrowprops=dict(arrowstyle='-', color=RED, lw=1.2)); ax.text(0, -2.2, 'standstill', ha='center', va='center', color=GREY); ax.text(L, -2.2, 'synchronous', ha='center', va='center', color=GREY); ax.text(-2.3, 1.2, '$s>1$', ha='center', va='center', fontsize=20, color=GREY); ax.text(12.6, 1.2, '$s<0$', ha='center', va='center', fontsize=20, color=GREY); return f

@fig('EE362/B07_rotor_field')
def rotor_field():
    f, ax = canvas(10, 5.6, (-3.2, 17), (-2.3, 9)); k = 15 / 1500
    for y, s in ((6.4, 1), (3.6, .3), (.8, .03)):
        r = 1500 * (1 - s); ax.add_patch(Rectangle((0, y), r * k, 1.3, fc='#dbe6f5', ec=INK, lw=1.4)); ax.add_patch(Rectangle((r * k, y), (1500 - r) * k, 1.3, fc='#f7cdd4', ec=INK, lw=1.4)); ax.text(-.3, y + .65, '$s=%g$' % s, ha='right', va='center', fontsize=20)
        if r: ax.text(r * k / 2, y + .65, 'rotor %d rpm' % r, ha='center', va='center', color=BLUE)
        if s > .1: ax.text((r + 1500) / 2 * k, y + .65, ('rotor field on the rotor: 1500 rpm, 50 Hz' if s == 1 else '450 rpm, 15 Hz'), ha='center', va='center', color=RED)
        else: ax.annotate('45 rpm, 1.5 Hz', (14.8, y), (13.2, y - 1.1), ha='center', va='center', color=RED, arrowprops=dict(arrowstyle='-', color=RED, lw=1.1))
    ax.plot([15, 15], [.4, 8.3], color=GREEN, lw=2, ls=(0, (5, 4))); ax.text(15, 8.6, '$n_s$ = 1500 rpm', color=GREEN, ha='center', va='center'); return f

@fig('EE362/B07_rotor_emf')
def rotor_emf():
    t = np.linspace(0, 200, 4000); f, axs = plt.subplots(3, 1, figsize=(9, 6.6), sharex=True, gridspec_kw=dict(hspace=.12))
    for a, s, n in zip(axs, (1, .3, .1), ('standstill', '', '')): a.plot(t, s * np.sin(2 * np.pi * 50 * s * t / 1000), color=BLUE, lw=2.2); a.axhline(0, color=INK, lw=1.1); a.spines[:].set_visible(False); a.set_yticks([]); a.set_ylim(-1.15, 1.15); a.set_xlim(0, 200); a.tick_params(length=0); a.text(-5, .22, '$s=%g$' % s, ha='right', va='center', fontsize=20); a.text(-5, -.35, '%g Hz' % (50 * s), ha='right', va='center')
    axs[2].set_xlabel('Time (ms)'); axs[0].set_title('Induced voltage in the rotor', color=BLUE, fontsize=18); return f

@fig('EE362/B07_bar_force')
def bar_force():
    f, ax = canvas(11.5, 6.6, (0, 23), (0, 13.2)); w = 9; X = np.linspace(1, 19, 400); B = lambda x: np.sin(np.pi * (x - 1) / w); ax.add_patch(Rectangle((1, 9.0), 18, 1.6, fc=STEEL, ec=INK, lw=1.6)); ax.text(10, 9.8, 'Stator', ha='center', va='center'); ax.add_patch(Rectangle((1, 1.6), 18, 3.6, fc=STEEL, ec=INK, lw=1.6)); ax.text(10, 2.4, 'Rotor', ha='center', va='center')
    for x in np.arange(1.75, 19, 1.5):                      # field lines in the gap, length = flux density
        b = B(x); h = 1.55 * abs(b); y = 7.1
        if h > .3: vec(ax, (x, y + h * np.sign(b)), (x, y - h * np.sign(b)), color=GREEN, lw=2)
    for x in np.arange(1.75, 19, 1.5):                      # bars, current out of the page below the N pole
        b = B(x); r = .52; ax.add_patch(Circle((x, 4.45), r, fc='white', ec=ORANGE, lw=2.4, zorder=4)); m = abs(b)
        if b > .1: ax.add_patch(Circle((x, 4.45), .08 + .16 * m, fc=RED, ec='none', zorder=5))
        elif b < -.1: k = .12 + .2 * m; [ax.plot([x - k, x + k], [4.45 - s * k, 4.45 + s * k], color=RED, lw=1.6 + 1.2 * m, zorder=5) for s in (1, -1)]
    for x in (5.5, 14.5): vec(ax, (x + .62, 3.35), (x + 2.9, 3.35), color=ORANGE, lw=3.4); ax.text(x - .1, 3.3, '$F$', color=ORANGE, ha='center', va='center', fontsize=22)
    vec(ax, (7.2, 11.5), (13.4, 11.5), color=GREEN, lw=3.4); ax.text(13.8, 11.5, 'field: $v_s$', color=GREEN, va='center', fontsize=20); vec(ax, (7.2, .8), (12.4, .8), color=BLUE, lw=3.4); ax.text(12.8, .8, r'rotor: $v_r<v_s$', color=BLUE, va='center', fontsize=20); ax.text(19.5, 7.1, '$B$', color=GREEN, va='center', fontsize=22); ax.text(19.5, 4.45, '$i$ in the bars', color=RED, va='center'); ax.text(5.5, 11.3, 'N pole', ha='center', va='center') if False else None; return f

@fig('EE362/B07_speed_split')
def speed_split():
    f, ax = canvas(11, 3.7, (-.5, 21), (-2.6, 4.6)); x = 20 * .97; ax.add_patch(Rectangle((0, 0), x, 1.7, fc='#dbe6f5', ec=INK, lw=1.5)); ax.add_patch(Rectangle((x, 0), 20 - x, 1.7, fc='#f7cdd4', ec=INK, lw=1.5)); ax.text(x / 2, .85, '$n_r=(1-s)\\,n_s$ = 1455 rpm', color=BLUE, ha='center', va='center', fontsize=21); ax.annotate('$s\\,n_s$ = 45 rpm', (19.7, 0), (17.6, -1.6), color=RED, ha='center', va='center', fontsize=21, arrowprops=dict(arrowstyle='-', color=RED, lw=1.2)); dim(ax, 0, 20, 2.6, '$n_s$ = 1500 rpm', GREEN); return f

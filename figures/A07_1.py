"""Package A07, part 1: synchronous generator, stand-alone and in parallel (EE362/05, 06)"""
from kit import *
from matplotlib.patches import Ellipse, FancyArrowPatch

LB, LR = '#7595cc', '#e07585'          # the state before the change (pale voltage blue, pale current red)
def P(r, deg): return np.array([r * np.cos(np.radians(deg)), r * np.sin(np.radians(deg))])
def V_of(XI, th):                      # terminal voltage for E = 1 and the voltage drop XI at the angle th (lag positive)
    th = np.radians(th); return np.sqrt(1 - (XI * np.cos(th)) ** 2) - XI * np.sin(th)

def standalone(ax, th, xi, S, ki):
    """phasors for two loads with |E| constant; returns the points V, E, I for both"""
    out = []
    for XI, cv, ci in ((xi[0], LB, LR), (xi[1], BLUE, RED)):
        V = np.array([V_of(XI, th) * S, 0]); E = V + P(XI * S, 90 - th); I = P(XI * ki, -th)
        out.append((V, E, I, cv, ci))
    for V, E, I, cv, ci in out[::-1]:
        vec(ax, V, E, color=cv, lw=2.4); vec(ax, (0, 0), E, color=cv, lw=2.6)
    return out
def ends(ax, S, a0, a1):               # the circle on which the tip of E moves
    t = np.radians(np.linspace(a0, a1, 60)); ax.plot(S * np.cos(t), S * np.sin(t), color=GREY, lw=1.4, ls=(0, (5, 4)))

@fig('EE362/sync_unity_pf')
def unity():
    S = 12; f, ax = canvas(9, 4.2, (-.4, 13.6), (-1.5, 5.1)); (V, E, I, *_), (V1, E1, I1, *_) = standalone(ax, 0, (.24, .36), S, 10.5)
    ends(ax, S, 11, 24); ax.plot([0, V[0]], [0, 0], color=BLUE, lw=2.6)
    vec(ax, (0, 0), V, color=LB); vec(ax, (0, 0), V1, color=BLUE); vec(ax, (0, 0), I1, color=RED, lw=3.4); vec(ax, (0, 0), I, color=LR, lw=3.4)
    d, d1 = (np.degrees(np.arctan2(e[1], e[0])) for e in (E, E1)); angle(ax, (0, 0), 1.9, 0, d); angle(ax, (0, 0), 3.6, 0, d1)
    ax.text(1.75, .95, r'$\delta$', ha='center'); ax.text(3.3, 1.65, r"$\delta'$", ha='center')
    ax.text(E[0] + .3, E[1] - .1, '$E_A$', color=LB, va='center'); ax.text(E1[0] + .35, E1[1] + .25, "$E'_A$", color=BLUE, va='center')
    ax.text(I[0], -.75, '$I_A$', color=LR, ha='center', va='center'); ax.text(I1[0] + .1, -.75, "$I'_A$", color=RED, ha='center', va='center')
    ax.text(V1[0] - .25, -.8, r"$V'_\phi$", color=BLUE, ha='center', va='center'); ax.text(V[0] + .45, -.8, r'$V_\phi$', color=LB, ha='center', va='center')
    ax.text(V1[0] - .25, 1.3, r"$jX_SI'_A$", color=BLUE, ha='right', va='center'); ax.text(V[0] + .25, 1.3, '$jX_SI_A$', color=LB, va='center'); return f

@fig('EE362/sync_lagging_pf')
def lagging():
    S = 12; th = 45; f, ax = canvas(8.4, 6.2, (-.4, 14), (-7.2, 3.4)); (V, E, I, *_), (V1, E1, I1, *_) = standalone(ax, th, (.17, .30), S, 9)
    ends(ax, S, 4.5, 16.5); foot = P(V[0] * np.cos(np.radians(th)), -th); u = P(1, -th)
    ax.plot(*zip((0, 0), foot + .9 * u), color=GREY, lw=1.4, ls=(0, (5, 4))); ax.plot(*zip(V, foot - 1.0 * P(1, 90 - th)), color=GREY, lw=1.4, ls=(0, (5, 4)))
    n = P(1, 90 - th); q = .55; ax.plot(*zip(foot - q * u, foot - q * u + q * n, foot + q * n), color=INK, lw=1.4)
    vec(ax, (0, 0), V, color=LB); vec(ax, (0, 0), V1, color=BLUE); vec(ax, (0, 0), I1, color=RED, lw=3.4); vec(ax, (0, 0), I, color=LR, lw=3.4)
    d, d1 = (np.degrees(np.arctan2(e[1], e[0])) for e in (E, E1)); angle(ax, (0, 0), 4.2, 0, d); angle(ax, (0, 0), 5.6, 0, d1); angle(ax, (0, 0), 1.2, -th, 0, r'$\theta$', rl=1.75)
    ax.text(4.0, -.62, r'$\delta$', ha='center', va='center'); ax.text(5.5, -.62, r"$\delta'$", ha='center', va='center')
    ax.text(E[0] + .35, E[1] - .1, '$E_A$', color=LB, va='center'); ax.text(E1[0] + .4, E1[1] + .2, "$E'_A$", color=BLUE, va='center')
    ax.text(I[0] - .55, I[1] - .3, '$I_A$', color=LR, ha='center', va='center'); ax.text(I1[0] + .75, I1[1] + .05, "$I'_A$", color=RED, ha='center', va='center')
    ax.text(V1[0] - .1, -.75, r"$V'_\phi$", color=BLUE, ha='center', va='center'); ax.text(V[0] + .35, -.75, r'$V_\phi$', color=LB, ha='center', va='center')
    note(ax, r"$jX_SI'_A$", V1 + .45 * (E1 - V1), (7.6, 3.1), color=BLUE); ax.text(11.45, .5, '$jX_SI_A$', color=LB, va='center'); return f

@fig('EE362/sync_leading_pf')
def leading():
    S = 10; th = -40; f, ax = canvas(9, 4.7, (-.4, 14.6), (-1.5, 6.4)); (V, E, I, *_), (V1, E1, I1, *_) = standalone(ax, th, (.25, .42), S, 7.5)
    ends(ax, S, 8, 24); ax.plot(*zip((0, 0), P(9.4, -th)), color=GREY, lw=1.4, ls=(0, (5, 4))); ax.plot([V1[0], 14.4], [0, 0], color=GREY, lw=1.4, ls=(0, (5, 4)))
    vec(ax, (0, 0), V1, color=BLUE); vec(ax, (0, 0), V, color=LB); vec(ax, (0, 0), I1, color=RED, lw=3.4); vec(ax, (0, 0), I, color=LR, lw=3.4)
    d, d1 = (np.degrees(np.arctan2(e[1], e[0])) for e in (E, E1)); angle(ax, (0, 0), 3.7, 0, d); angle(ax, (0, 0), 2.7, 0, d1)
    ax.text(2.6, -.55, r"$\delta'$", ha='center', va='center'); ax.text(3.7, -.55, r'$\delta$', ha='center', va='center')
    ax.text(E[0] - .75, E[1] - .62, '$E_A$', color=LB, ha='center', va='center'); ax.text(E1[0] - .95, E1[1] + .3, "$E'_A$", color=BLUE, ha='center', va='center')
    ax.text(I[0] - .55, I[1] + .15, '$I_A$', color=LR, ha='center', va='center'); ax.text(I1[0] - .5, I1[1] + .35, "$I'_A$", color=RED, ha='center', va='center')
    ax.text(V[0] - .1, -.8, r'$V_\phi$', color=LB, ha='center', va='center'); ax.text(V1[0] + .35, -.8, r"$V'_\phi$", color=BLUE, ha='center', va='center')
    m = .55 * E1 + .45 * V1; ax.text(m[0] + .3, m[1] + .25, r"$jX_SI'_A$", color=BLUE, va='center'); m = .45 * E + .55 * V; note(ax, '$jX_SI_A$', m, (13.1, 1.0), color=LB, ha='left'); return f

OCC = np.array([(0, 0), (.25, 31), (.75, 95), (1.25, 162), (1.75, 229), (2.25, 291), (2.75, 347), (3.25, 396.5), (3.75, 438.5), (4.25, 471), (4.75, 497), (5.25, 521), (5.75, 538.5), (6.25, 553.5), (6.75, 564.5), (7.25, 571), (7.75, 577.5), (8.25, 582), (8.75, 586), (9.25, 589), (9.75, 591.5), (10, 593)])   # read off the scan
@fig('EE362/generator_OCC')
def occ():
    c = np.polyfit(OCC[1:, 0], OCC[1:, 1] / OCC[1:, 0], 7); x = np.linspace(0, 10, 300)
    f, ax = plot(7.4, 7, 'Field current, A', 'Open-circuit terminal voltage, V'); ax.plot(x, np.polyval(c, x) * x, color=BLUE, lw=3); ax.set_xlim(0, 10); ax.set_ylim(0, 600)
    ax.set_xticks(range(11)); ax.set_yticks(range(0, 601, 50), [str(v) if v % 100 == 0 else '' for v in range(0, 601, 50)]); ax.set_xticks(np.arange(0, 10.1, .5), minor=True); ax.grid(which='both', color='#dcdcdc', lw=1); ax.grid(which='major', axis='x', color='#c4c4c4', lw=1.2); return f

@fig('EE362/generator_phasor')
def gen_phasor():                     # Vphi = 480, Ia = 692.8 at -36.87 deg, Ra = .015, Xs = .1 (ohmic drop drawn 3 times longer, or it would be a dot)
    V, th = 480, 36.87; s = 1 / 48; f, ax = canvas(9, 4.6, (-.4, 14.4), (-4.9, 3.6)); v = np.array([V * s, 0]); r = v + P(692.8 * .015 * s * 5, -th); e = r + P(692.8 * .1 * s * 2.8, 90 - th)
    vec(ax, (0, 0), v, color=BLUE); vec(ax, v, r, color=BLUE); vec(ax, r, e, color=BLUE); vec(ax, (0, 0), e, color=BLUE); vec(ax, (0, 0), P(4.3, -th), color=RED, lw=3.2)
    d = np.degrees(np.arctan2(e[1], e[0])); angle(ax, (0, 0), 4.6, 0, d, r'$\delta$', rl=5.1); angle(ax, (0, 0), 1.7, -th, 0, r'$\theta$', rl=2.25)
    ax.text(e[0] + .1, e[1] + .55, '$E_A$', color=BLUE, ha='center', va='center'); ax.text(9.4, -.62, r'$V_\phi$', color=BLUE, ha='center', va='center'); note(ax, '$R_AI_A$', (v + r) / 2 + (-.05, -.1), (10.2, -1.9), color=BLUE)
    m = (r + e) / 2; ax.text(m[0] + .3, m[1] - .3, '$jX_SI_A$', color=BLUE, va='center'); q = P(4.3, -th); ax.text(q[0] - .3, q[1] - .75, r'$I_A = 692.8\,\angle -36.87^\circ$ A', color=RED, va='center'); return f

def power_flow(remarks):
    f, ax = canvas(10, 5 if not remarks else 5.6, (-.3, 17), (-1.9 if remarks else -1.6, 7)); T = 5.4; blue = '#dbe6f5'; lv = [0, .55, 1.1, 1.65]; xs = [2.6, 4.9, 7.2, 10.4]; w = .62
    top, bot = [(0, T)], [(0, .9)]; y = .9
    for k, x in enumerate(xs):        # the lower edge rises by the width of each loss arrow, which bends downwards
        bot += [(x, y)]; y += w; bot += [(x + .9, y)]
    ax.add_patch(Polygon([(0, T), (12.4, T), (12.4, T + .75), (14, (T + y) / 2), (12.4, y - .75), (12.4, y), *[p for p in reversed([(xs[-1] + .9, y)])], *bot[::-1][1:]], fc=blue, ec='none'))
    y = .9; ax.plot([0, 12.4, 12.4, 14, 12.4, 12.4], [T, T, T + .75, (T + .9 + 4 * w) / 2, .9 + 4 * w - .75, .9 + 4 * w], color=BLUE, lw=2.2); prev = 0
    names = ['Stray\nlosses', 'Friction\nand windage\nlosses', 'Core\nlosses', '$I^2R$ losses\n(copper losses)']
    for x, n in zip(xs, names):
        t = np.linspace(0, np.pi / 2, 30); R, r = w + .28, .28; cx, cy = x, y - .28            # quarter turn: outer radius touches the main flow
        o = np.c_[cx + R * np.sin(t), cy + R * np.cos(t)]; i = np.c_[cx + r * np.sin(t), cy + r * np.cos(t)]; yb = cy - .45
        tip = [(cx + R, yb), (cx + R + .22, yb), (cx + (R + r) / 2, yb - .5), (cx + r - .22, yb), (cx + r, yb)]
        ax.add_patch(Polygon([(cx, y), (cx, y + w), *o, *tip, *i[::-1]], fc='#f7cdd4', ec='none', zorder=2)); ax.plot(*zip((prev, y), *i, *tip[::-1], *o[::-1]), color=RED, lw=1.8, zorder=3) if False else None
        ax.plot([prev, x], [y, y], color=BLUE, lw=2.2); ax.plot(*zip(*i, *tip[::-1], *o[::-1]), color=RED, lw=1.8, zorder=3)
        ax.text(cx + (R + r) / 2, yb - .7, n, ha='center', va='top', linespacing=1.0, color=RED); prev = x; y += w
    ax.plot([xs[-1], 12.4], [y, y], color=BLUE, lw=2.2)
    ax.plot([9.3, 9.3], [2.0, 6.3], color=INK, lw=1.4, ls=(0, (5, 4))); ax.text(9.3, 6.4, r'$P_{conv}$' + (r' $= P_{em}$' if remarks else ''), ha='center', va='bottom')
    ax.text(.15, 3.2, r'$P_{in} = \tau_{app}\,\omega_m$', va='center'); ax.text(9.1, 4.35, r'$\tau_{ind}\,\omega_m$', ha='right', va='center'); ax.text(14.2, 4.35, r'$P_{out} = \sqrt{3}\,V_LI_L\cos\theta$', va='center')
    if remarks:
        ax.text(9.1, 3.62, r'$= T_{em}\,\omega_m$', ha='right', va='center', color=GREEN); ax.annotate('line-to-line', (16.45, 4.0), (16.3, 2.6), color=GREEN, ha='center', arrowprops=dict(arrowstyle='-|>', color=GREEN, lw=1.6))
        ax.plot([9.5, 9.6, 11.45, 11.6, 11.75, 14.2, 14.3], [-.35, -.65, -.65, -.95, -.65, -.65, -.35], color=GREEN, lw=1.8); ax.text(11.6, -1.1, 'Equivalent circuit', color=GREEN, ha='center', va='top')
    return f
@fig('EE362/generator_power_flow')
def pf1(): return power_flow(False)
@fig('EE362/sync_losses')
def pf2(): return power_flow(True)

# ---------- three-phase connections on a canvas ----------
def hop(ax, x, y0, y1, cross=(), color=INK, r=.22, lw=2.2):
    """vertical wire from y0 up to y1 that jumps over the horizontal wires at the heights `cross`"""
    pts = [(x, y0)]
    for c in sorted(cross): t = np.linspace(-np.pi / 2, np.pi / 2, 20); pts += [(x + r * np.cos(a), c + r * np.sin(a)) for a in t]
    ax.plot(*zip(*pts, (x, y1)), color=color, lw=lw)
def gen(ax, x, y, r, text): ax.add_patch(Circle((x, y), r, fc='white', ec=INK, lw=2.2, zorder=3)); ax.text(x, y, text, ha='center', va='center', zorder=4)
def dot(ax, x, y, c=INK): ax.add_patch(Circle((x, y), .11, fc=c, ec=c, zorder=5))
def term(ax, x, y, c=INK, r=.11): ax.add_patch(Circle((x, y), r, fc='white', ec=c, lw=1.8, zorder=5))

def two_generators(lamps):
    f, ax = canvas(10, 5.2, (0, 15), (0, 7.6)); R = 1.55; gen(ax, 1.8, 5.8, R, 'Generator 1'); gen(ax, 1.8, 1.9, R, 'Generator 2')
    ya, yb, xt = (6.5, 5.8, 5.1), (2.7, 1.9, 1.1), (8.6, 9.6, 10.6)
    for k, c in enumerate(PHASE):
        ax.plot([1.8 + np.sqrt(R ** 2 - (ya[k] - 5.8) ** 2), 12.4], [ya[k]] * 2, color=c, lw=2.2); ax.plot([1.8 + np.sqrt(R ** 2 - (yb[k] - 1.9) ** 2), 5.6], [yb[k]] * 2, color=c, lw=2.2)
        ax.text(3.75, ya[k] + .1, '$%s$' % 'abc'[k], color=c, va='bottom', ha='center'); ax.text(3.75, yb[k] + .1, "$%s'$" % 'abc'[k], color=c, va='bottom', ha='center')
        ax.plot([5.6, 6.65], [yb[k], yb[k] + .42], color=c, lw=2.6); ax.plot([6.75, xt[k]], [yb[k]] * 2, color=c, lw=2.2); hop(ax, xt[k], yb[k], ya[k], ya[k + 1:], c); dot(ax, xt[k], ya[k], c)
        if lamps:
            for x in (4.75, 7.35): dot(ax, x, yb[k], c)
    return f, ax, ya, yb
@fig('EE362/synch_parallel')
def parallel2():
    f, ax, ya, yb = two_generators(False); box(ax, 12.4, 4.7, 2.4, 2.2, 'Load', lw=2.2); ax.plot([6.15, 6.15], [1.35, 3.0], color=GREY, lw=1.3, ls=(0, (4, 3))); ax.text(6.15, 3.45, '$S_1$', ha='center', va='center'); return f
@fig('EE362/A07_sync_lamps')
def parallel_lamps():
    f, ax = canvas(10, 5.4, (0, 15), (-.8, 7.6)); R = 1.55; ya, yb, xt = (6.5, 5.8, 5.1), (3.05, 1.8, .55), (9.4, 10.4, 11.4); gen(ax, 1.8, 5.8, R, 'Generator 1'); gen(ax, 1.8, 1.8, R, 'Generator 2'); box(ax, 12.4, 4.4, 2.4, 2.8, 'System\nload', lw=2.2)
    for k, c in enumerate(PHASE):
        ax.plot([1.8 + np.sqrt(R ** 2 - (ya[k] - 5.8) ** 2), 12.4], [ya[k]] * 2, color=c, lw=2.2); ax.plot([1.8 + np.sqrt(R ** 2 - (yb[k] - 1.8) ** 2), 5.6], [yb[k]] * 2, color=c, lw=2.2)
        ax.text(3.75, ya[k] + .1, '$%s$' % 'abc'[k], color=c, va='bottom', ha='center'); ax.text(3.75, yb[k] + .1, "$%s'$" % 'abc'[k], color=c, va='bottom', ha='center')
        ax.plot([5.6, 6.65], [yb[k], yb[k] + .3], color=c, lw=2.6); ax.plot([6.75, xt[k]], [yb[k]] * 2, color=c, lw=2.2); hop(ax, xt[k], yb[k], ya[k], ya[k + 1:], c); dot(ax, xt[k], ya[k], c)
        y = yb[k] + .72; ax.plot([4.75, 4.75, 5.9], [yb[k], y, y], color=c, lw=1.8); ax.plot([6.5, 7.6, 7.6], [y, y, yb[k]], color=c, lw=1.8); [dot(ax, x, yb[k], c) for x in (4.75, 7.6)]
        ax.add_patch(Circle((6.2, y), .3, fc='#ffe9a8', ec=INK, lw=1.8, zorder=4)); q = .21; ax.plot([6.2 - q, 6.2 + q], [y - q, y + q], color=INK, lw=1.5, zorder=5); ax.plot([6.2 - q, 6.2 + q], [y + q, y - q], color=INK, lw=1.5, zorder=5)
    ax.text(6.2, 4.6, 'Synchronizing lamps', ha='center', va='center'); ax.text(6.2, -.25, '3-phase switch', ha='center', va='center'); return f
@fig('EE362/A07_parallel_gens')
def parallel3():
    f, ax = canvas(9.4, 5.2, (0, 15), (-.1, 8.3)); ys = (7.2, 4.1, 1.0); L = (4.55, 4.1, 3.65); x1, x2 = (7.6, 6.8, 6.0), (3.9, 4.6, 5.3)
    for k, c in enumerate(PHASE):
        d = .45 * (1 - k); ax.plot([1.2, 11], [L[k]] * 2, color=c, lw=2.2); ax.plot([1.2, x1[k]], [7.2 + d] * 2, color=c, lw=2.2); hop(ax, x1[k], L[k], 7.2 + d, L[:k], c); ax.plot([1.2, x2[k]], [1.0 + d] * 2, color=c, lw=2.2); hop(ax, x2[k], 1.0 + d, L[k], L[k + 1:], c); dot(ax, x1[k], L[k], c); dot(ax, x2[k], L[k], c)
    for y in ys: gen(ax, 1.2, y, .95, 'G')
    box(ax, 11, 2.9, 3.6, 2.4, 'LOAD', lw=2.2); return f

def sine(ax, x, y, w=.45, h=.3, color=INK, z=6): t = np.linspace(0, 2 * np.pi, 60); ax.plot(x - w + w * t / np.pi, y + h * np.sin(t), color=color, lw=2, zorder=z)
def trafo(ax, x, y, r=.62): ax.add_patch(Circle((x - .42, y), r, fc='white', ec=INK, lw=2, zorder=3)); ax.add_patch(Circle((x + .42, y), r, fc='none', ec=INK, lw=2, zorder=4))
@fig('EE362/ac_transmission')
def transmission():
    f, ax = canvas(11, 4.6, (0, 18), (-.5, 7.2)); lines = (5.35, 5.0, 4.65)
    for x, n in ((.3, '1'), (15.2, '2')):
        ax.add_patch(Rectangle((x, 1.6), 2.5, 4.6, fc='white', ec=INK, lw=2.2, zorder=3)); ax.add_patch(Circle((x + 1.25, 5), .85, fc='white', ec=INK, lw=2, zorder=4)); sine(ax, x + 1.25, 5); ax.text(x + 1.25, 2.75, 'AC system\n#' + n, ha='center', va='center', zorder=5)
    for y in lines: ax.plot([2.8, 15.2], [y, y], color=INK, lw=1.8, zorder=1)
    for x in (4.2, 13.8): ax.add_patch(Rectangle((x - 1.05, 4.35), 2.1, 1.3, fc='white', ec='none', zorder=2)); trafo(ax, x, 5); [ax.plot([x + s * 1.02, x + s * 1.4], [y, y], color=INK, lw=1.8, zorder=2) for y in lines for s in (-1, 1)]
    for x in (5.8, 12.2): ax.plot([x, x], [3.8, 6.2], color=INK, lw=5, solid_capstyle='butt', zorder=5)
    c = 9.0; S = '#555c66'; half = lambda y: 1.0 * (1 - y / 4.4) + .42 if y < 4.4 else .42                              # lattice tower
    for a, b in zip(np.linspace(0, 6.3, 10)[:-1], np.linspace(0, 6.3, 10)[1:]):
        p, q = half(a), half(b); ax.plot([c - p, c - q], [a, b], [c + p, c + q], [a, b], [c - p, c + q], [a, b], [c + p, c - q], [a, b], [c - q, c + q], [b, b], color=S, lw=1.5, zorder=6)
    for s in (-1, 1):
        ax.plot([c + s * .42, c + s * 2.5, c + s * .42], [6.3, 5.95, 5.6], color=S, lw=1.6, zorder=6); ax.plot([c + s * .42, c + s * 1.1, c + s * 1.1, c + s * 1.8, c + s * 1.8], [5.6, 6.18, 5.72, 6.06, 5.84], color=S, lw=1.2, zorder=6); ax.plot([c + s * 2.3] * 2, [5.95, 5.35], color=S, lw=2.4, zorder=6); ax.plot([c + s * 1.4] * 2, [5.77, 5.0], color=S, lw=2.4, zorder=6)
    ax.plot([c, c], [5.6, 4.65], color=S, lw=2.4, zorder=6); ax.plot([c - .42, c, c + .42], [6.3, 7.0, 6.3], color=S, lw=1.6, zorder=6); return f

@fig('EE362/A07_infinite_bus')
def inf_bus():
    f, ax = canvas(10.5, 4.4, (0, 17), (0, 7)); y = 3.7; ax.plot([1.6, 13.9], [y, y], color=INK, lw=2.2, zorder=1); ax.add_patch(Circle((1.6, y), 1.05, fc='white', ec=INK, lw=2.2, zorder=3)); sine(ax, 1.6, y, .55, .36)
    ax.plot([4.2, 4.2], [y - 1.2, y + 1.2], color=INK, lw=5, solid_capstyle='butt'); ax.add_patch(Rectangle((5, y - .3), 2.1, .6, fc='white', ec='none', zorder=2)); trafo(ax, 6.05, y); ax.add_patch(Rectangle((8.6, y - .3), 4.2, .6, fc='white', ec='none', zorder=2))
    ax.plot([8.6, 8.6, 12.8, 12.8], [y, y + .75, y + .75, y], color=INK, lw=2.2, zorder=3); ax.plot([8.6, 8.6, 12.8, 12.8], [y, y - .75, y - .75, y], color=INK, lw=2.2, zorder=3); [ax.plot([x, x], [y - 1.2, y + 1.2], color=INK, lw=5, solid_capstyle='butt', zorder=4) for x in (8.6, 12.8)]
    ax.plot([14, 14], [y - 2, y + 2], color=RED, lw=11, solid_capstyle='butt', zorder=4)
    ax.text(1.6, 1.95, 'Synchronous\nmachine', ha='center', va='center'); ax.text(6.05, 1.95, 'Transformer', ha='center', va='center'); ax.text(10.7, 1.95, 'Transmission lines', ha='center', va='center'); ax.text(1.6, 5.35, r'$E_f\,\angle\,\delta$', color=BLUE, ha='center', va='center'); ax.text(4.2, 5.35, r'$V_t$', color=BLUE, ha='center', va='center')
    ax.text(14, 1.15, 'Infinite bus', color=RED, ha='center', va='center', weight='bold'); ax.text(14.45, 4.5, r'$V_\infty\,\angle\,0^\circ$', color=BLUE, va='center'); ax.text(14.45, 3.7, '$V$ constant', va='center'); ax.text(14.45, 2.95, '$f$ constant', va='center')
    vec(ax, (9.6, 5.05), (11.8, 5.05), '$P,\\ Q$', at=.5, off=(0, 14), lw=2); return f

def zcoil(ax, a, b, n=4, r=.2, color=INK, lw=2.2, side=1):
    """winding symbol between two points"""
    a, b = np.array(a, float), np.array(b, float); L = np.hypot(*(b - a)); u = (b - a) / L; m = np.array([-u[1], u[0]]) * side; w = 2 * r * n; s0 = (L - w) / 2; pts = [a]
    for k in range(n): pts += [a + u * (s0 + r + 2 * r * k - r * np.cos(t)) + m * 1.25 * r * np.sin(t) for t in np.linspace(0, np.pi, 24)]
    ax.plot(*zip(*pts, b), color=color, lw=lw, solid_joinstyle='round')
def zres(ax, a, b, n=6, h=.2, L0=1.3, color=INK, lw=2.2):
    a, b = np.array(a, float), np.array(b, float); L = np.hypot(*(b - a)); u = (b - a) / L; m = np.array([-u[1], u[0]]); s0 = (L - L0) / 2; pts = [a, a + u * s0]
    for k in range(n): pts.append(a + u * (s0 + L0 * (k + .5) / n) + m * h * (1 if k % 2 == 0 else -1))
    ax.plot(*zip(*pts, a + u * (s0 + L0), b), color=color, lw=lw, solid_joinstyle='miter')
@fig('EE362/A07_bus_connection')
def bus_connection():
    f, ax = canvas(10.5, 4.6, (0, 18.2), (0, 7.6)); term(ax, .4, 6.2); term(ax, .4, 1.9); zres(ax, (.5, 6.2), (3.5, 6.2)); ax.plot([1.15, 1.95, 1.95], [6.95, 6.95, 6.6], color=INK, lw=2); ax.annotate('', (1.95, 6.3), (1.95, 6.75), arrowprops=dict(arrowstyle='-|>', color=INK, lw=2, mutation_scale=15, shrinkA=0, shrinkB=0)); ax.plot([1.15, 1.15], [6.95, 6.2], color=INK, lw=2); dot(ax, 1.15, 6.2)
    zcoil(ax, (3.5, 6.2), (3.5, 1.9), 5, .27); ax.plot([.5, 3.5], [1.9, 1.9], color=INK, lw=2.2); vec(ax, (1.5, 1.0), (5.0, 5.7), color=INK, lw=2); ax.text(1.95, 4.05, 'Field\nwinding', ha='center', va='center')
    ax.annotate('', (1.9, .75), (1.15, 1.7), arrowprops=dict(arrowstyle='-|>', color=INK, lw=2, mutation_scale=16, connectionstyle='arc3,rad=-.45')); ax.text(2.2, .55, '$n_s$', ha='left', va='center')
    n = (7.4, 3.4); a, b, c = PHASE; zcoil(ax, n, (7.4, 6.6), 4, .27, color=a); zcoil(ax, n, (9.4, 1.95), 3, .27, color=b, side=1); zcoil(ax, n, (5.4, 1.95), 3, .27, color=c, side=-1); dot(ax, *n)
    ax.plot([7.4, 13], [6.6, 6.6], color=a, lw=2.2); ax.plot([9.4, 13], [1.95, 1.95], color=b, lw=2.2); ax.plot([5.4, 5.4, 13], [1.95, .75, .75], color=c, lw=2.2)
    for y, cc, l in ((6.6, a, 'a'), (1.95, b, 'b'), (.75, c, 'c')):
        term(ax, 13, y, cc); term(ax, 14.1, y, cc); ax.plot([13.1, 14.1], [y + .05, y + .5], color=cc, lw=2.6); ax.plot([14.2, 16], [y, y], color=cc, lw=2.2); ax.text(12.75, y + .18, l, color=cc, ha='right', va='bottom', style='italic'); ax.text(15.1, y + .18, l.upper(), color=cc, ha='center', va='bottom', style='italic')
    ax.plot([13.6, 13.6], [.98, 6.83], color=GREY, lw=1.4, ls=(0, (4, 3))); ax.text(13.6, 7.25, '$S$', ha='center', va='center'); ax.text(6.0, 7.2, 'Synchronous machine', ha='center', va='center')
    for x, t, h in ((11.2, r'$V_{machine}$', 'right'), (15.7, '$V_{bus}$', 'left')): ax.annotate('', (x, 6.5), (x, 2.05), arrowprops=dict(arrowstyle='<|-|>', color=BLUE, lw=1.6, mutation_scale=15, shrinkA=0, shrinkB=0)); ax.text(x + (.2 if h == 'left' else -.2), 4.3, t, color=BLUE, ha=h, va='center')
    ax.text(16.2, 6.6, '3-phase mains', va='center'); ax.text(16.2, 6.0, '(infinite bus)', va='center'); return f

@fig('EE362/A07_inf_bus_vf')
def inf_bus_vf():
    f, axs = plt.subplots(1, 2, figsize=(11, 4)); f.subplots_adjust(wspace=.25)
    for ax, y, s in zip(axs, ('$f_e$', '$V$'), 'PQ'):
        ax.set_xlim(-1.25, 1.25); ax.set_ylim(-.32, 1.25); ax.axis('off'); ax.annotate('', (1.15, 0), (-1.15, 0), arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=1.8, mutation_scale=18, shrinkA=0, shrinkB=0)); ax.annotate('', (0, 1.2), (0, 0), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.8, mutation_scale=18, shrinkA=0, shrinkB=0))
        ax.plot([-1.08, 1.08], [.8, .8], color=BLUE, lw=3); ax.text(.07, 1.14, y, va='center'); ax.text(-1.1, -.06, '$-%s$' % s, ha='center', va='top'); ax.text(1.1, -.06, '$+%s$' % s, ha='center', va='top'); ax.text(-.75, -.2, 'consumed', ha='center', va='top'); ax.text(.75, -.2, 'supplied', ha='center', va='top')
    return f

@fig('EE362/A07_governor')
def governor():
    f, ax = canvas(9.6, 6.2, (-5, 11.4), (-1.3, 8.4)); A = np.radians(38); top = 6.6; L = 4.4; l1 = 1.55                         # arms hang from the top of the spindle; balls out = sleeve up
    ax.add_patch(Rectangle((-.13, 0), .26, 7.0, fc=STEEL, ec=INK, lw=1.6, zorder=2)); ax.add_patch(Rectangle((-.45, 6.45), .9, .4, fc=STEEL, ec=INK, lw=1.6, zorder=4)); ys = top - 2 * l1 * np.cos(A)
    for s in (-1, 1):
        b = np.array([s * (.3 + L * np.sin(A)), top - L * np.cos(A)]); m = np.array([s * (.3 + l1 * np.sin(A)), top - l1 * np.cos(A)])
        ax.plot([s * .3, b[0]], [top, b[1]], color=INK, lw=4.4, zorder=3); ax.plot([s * .5, m[0]], [ys, m[1]], color=INK, lw=3.4, zorder=3); ax.add_patch(Circle(b, .62, fc='#c9a24a', ec=INK, lw=1.8, zorder=5)); ax.add_patch(Circle(m, .1, fc='white', ec=INK, lw=1.5, zorder=6))
        vec(ax, b + (s * .75, 0), b + (s * 1.55, 0), color=RED, lw=2.4)
    ax.add_patch(Rectangle((-.6, ys - .35), 1.2, .7, fc=STEEL_TOP, ec=INK, lw=1.8, zorder=5)); ax.text(-3.4, 2.0, 'Flyballs', color=INK, va='center'); note(ax, 'Sleeve', (-.6, ys - .1), (-2.2, .9))
    ax.add_patch(Rectangle((-1.5, .1), 3, .5, fc=STEEL_SIDE, ec=INK, lw=1.6, zorder=3)); ax.text(0, -.75, 'Driven by the shaft', ha='center', va='center'); ax.annotate('', (.75, 7.35), (-.75, 7.35), arrowprops=dict(arrowstyle='-|>', color=GREEN, lw=2.2, mutation_scale=17, connectionstyle='arc3,rad=-.5')); ax.text(1.1, 7.7, r'$\omega$', color=GREEN, va='center')
    py = ys; ax.plot([.6, 8.2], [py, py], color=INK, lw=4.4, zorder=3); px = 5.6; ax.add_patch(Polygon([(px, py), (px - .4, py - .9), (px + .4, py - .9)], fc=STEEL, ec=INK, lw=1.6, zorder=2)); ax.add_patch(Circle((px, py), .13, fc='white', ec=INK, lw=1.6, zorder=6)); ax.text(px + .5, py - .55, 'Pivot', ha='left', va='center')
    ax.plot([8.2, 8.2], [py, 1.75], color=INK, lw=3.4, zorder=3); ax.add_patch(Circle((8.2, py), .13, fc='white', ec=INK, lw=1.6, zorder=6))
    ax.add_patch(Rectangle((6, .2), 4.6, 1.5, fc='#e6eef8', ec='none', zorder=1)); [ax.plot([6, 10.6], [y, y], color=INK, lw=2.4, zorder=2) for y in (.2, 1.7)]; t = np.radians(55); ax.plot([7.3 - .72 * np.cos(t), 7.3 + .72 * np.cos(t)], [.95 + .72 * np.sin(t), .95 - .72 * np.sin(t)], color=RED, lw=5, zorder=4); ax.add_patch(Circle((7.3, .95), .13, fc='white', ec=INK, lw=1.6, zorder=6))
    ax.plot([8.2, 8.2, 7.3], [1.75, 1.3, .95], color=INK, lw=3.4, zorder=5); ax.add_patch(Circle((8.2, 1.3), .1, fc='white', ec=INK, lw=1.5, zorder=6)); vec(ax, (4.8, .75), (6.4, .75), color=BLUE, lw=2.6); vec(ax, (9.2, .95), (11, .95), color=BLUE, lw=2.6); ax.text(8.3, -.35, 'Throttle valve in the steam pipe', ha='center', va='center')
    vec(ax, (1.35, ys + .25), (1.35, ys + 1.2), color=RED, lw=2.4); vec(ax, (8.75, py - .1), (8.75, py - 1.05), color=RED, lw=2.4); ax.text(3.0, 6.3, 'Speed rises: balls move out,\nsleeve goes up, valve closes', color=RED, va='center'); return f

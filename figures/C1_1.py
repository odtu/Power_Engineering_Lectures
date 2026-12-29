"""Package C1: course outline, DC line, short line model and voltage regulation"""
from kit import *

def _t(ax, x, y, s, color=INK, **kw): return ax.text(x, y, s, color=color, ha=kw.pop('ha', 'center'), va=kw.pop('va', 'center'), **kw)
def _dot(ax, *p, r=.09, color=INK):
    for q in p: ax.add_patch(Circle(q, r, fc=color, ec=color, zorder=6))
def _src(ax, c, r=.5):
    ax.add_patch(Circle(c, r, fc='white', ec=INK, lw=2.4, zorder=4)); s = np.linspace(-1, 1, 60); ax.plot(c[0] + .55 * r * s, c[1] + .3 * r * np.sin(np.pi * s), color=INK, lw=2, zorder=5)
def _res(ax, a, b, color=INK, h=.2, n=6, lw=2.4):
    """zigzag from a to b"""
    a, b = np.array(a, float), np.array(b, float); L = np.hypot(*(b - a)); u = (b - a) / L; v = np.array([-u[1], u[0]])
    p = [a] + [a + u * L * (i + .75) / (n + .5) + v * h * (1 if i % 2 else -1) for i in range(n)] + [b]; ax.plot(*np.array(p).T, color=color, lw=lw, solid_joinstyle='round', zorder=4)
def _ind(ax, a, b, color=INK, h=.24, n=4, lw=2.4):
    a, b = np.array(a, float), np.array(b, float); L = np.hypot(*(b - a)); u = (b - a) / L; v = np.array([-u[1], u[0]]); s = np.linspace(0, 1, 160)
    p = a + np.outer(s * L, u) + np.outer(h * np.abs(np.sin(n * np.pi * s)), v); ax.plot(p[:, 0], p[:, 1], color=color, lw=lw, zorder=4)
def _iarrow(ax, x, y, l=.7, color=RED, d=1): ax.annotate('', (x + d * l / 2, y), (x - d * l / 2, y), arrowprops=dict(arrowstyle='-|>', color=color, lw=2.6, mutation_scale=20, shrinkA=0, shrinkB=0), zorder=6)
def _pylon(ax, x, y, h=2.6, w=1.0, z=1):
    """lattice tower"""
    c = '#8a8f98'; m = lambda t: w * (.14 + .86 * t) / 2
    for s in (-1, 1): ax.plot([x + s * m(1), x + s * m(0)], [y, y + h], color=c, lw=2, zorder=z)
    for i in range(6):
        a, b = i / 6, (i + 1) / 6
        for s in (-1, 1): ax.plot([x + s * m(a), x - s * m(b)], [y + h * (1 - a), y + h * (1 - b)], color=c, lw=1.1, zorder=z)

# ---------- 01: course outline ----------
@fig('EE361/C1_outline')
def outline():
    f, ax = canvas(14.6, 7.1, (0, 14.6), (0, 7.1)); X0, cw = 8.75, .4
    rows = [('I', 'Introduction to Power Systems', 'Power and energy, single-phase AC, three-phase AC', 1, 3, BLUE), ('II', 'Magnetic Circuits', 'Fields and materials, DC excitation, AC excitation', 4, 6, GREEN), ('III', 'Transformers', 'Single-phase, three-phase', 7, 9, ORANGE),
            ('IV', 'Electromechanical Energy Converters Basics', 'Fundamentals, DC machines', 10, 12, RED), ('V', 'Power Electronics', 'Introduction, DC-DC converters, diode rectifiers', 13, 14, PURPLE)]
    _t(ax, X0 - .25, 6.72, 'Week', color=GREY, ha='right')
    for k in range(14): _t(ax, X0 + cw * (k + .5), 6.72, str(k + 1), color=GREY, fontsize=16)
    for i, (n, name, sub, a, b, c) in enumerate(rows):
        y = 5.75 - 1.27 * i; ax.plot([0, 14.4], [y - .635] * 2, color=SOFT, lw=1.4, zorder=0) if i < 4 else None
        _t(ax, 1.95, y + .02, n, color=c, fontsize=25, weight='bold'); _t(ax, 2.45, y + .2, name, ha='left', weight='bold', fontsize=17.5); _t(ax, 2.45, y - .22, sub, ha='left', color=GREY, fontsize=16)
        for k in range(1, 15): on = a <= k <= b; ax.add_patch(Rectangle((X0 + cw * (k - 1) + .03, y - .28), cw - .06, .56, fc=c if on else '#f1f1f3', ec='none'))
        # small picture of the subject
        u = .78
        if i == 0:
            s = np.linspace(0, 1, 120)
            for p, q in zip(PHASE, (0, 120, 240)): ax.plot(u - .6 + 1.2 * s, y + .4 * np.sin(2 * np.pi * s - np.radians(q)), color=p, lw=2.2)
        elif i in (1, 2):
            l = u - .5; hole = [(l + .23, y - .2), (l + .63, y - .2), (l + .63, y + .14), (l + .23, y + .14)]
            if i == 2: solid(ax, [(l, y - .42), (l + .86, y - .42), (l + .86, y + .36), (l, y + .36)], [hole], depth=(.15, .1), lw=1.3)
            else: solid(ax, [(l, y - .42), (l + .86, y - .42), (l + .86, y - .09), (l + .63, y - .09), hole[1], hole[0], hole[3], hole[2], (l + .63, y + .04), (l + .86, y + .04), (l + .86, y + .36), (l, y + .36)], depth=(.15, .1), lw=1.3)
            for x, m in ((l, 4),) + (((l + .63, 3),) if i == 2 else ()):
                for q in np.linspace(y - .15, y + .1, m): ax.plot([x - .03, x + .26], [q, q], color=ORANGE, lw=2.6, zorder=4, solid_capstyle='round')
        elif i == 3:
            ax.add_patch(Circle((u, y), .5, fc=STEEL, ec=INK, lw=1.5)); ax.add_patch(Circle((u, y), .37, fc='white', ec=INK, lw=1.2)); ax.add_patch(Circle((u, y), .29, fc=STEEL_TOP, ec=INK, lw=1.4))
            for s, c2, t in ((-1, '#d6455d', 'N'), (1, '#4c74bd', 'S')):
                w = np.radians(np.linspace(-38, 38, 20)); o = np.r_[np.c_[s * .37 * np.cos(w), .37 * np.sin(w)], np.c_[s * .5 * np.cos(w[::-1]), .5 * np.sin(w[::-1])]]; ax.add_patch(Polygon(o + (u, y), fc=c2, ec=INK, lw=1.1))
            for w in np.radians(np.arange(20, 380, 45)): ax.add_patch(Circle((u + .21 * np.cos(w), y + .21 * np.sin(w)), .042, fc=ORANGE, ec='none'))
        else:
            q = np.array([(0, 0), (0, 1), (.5, 1), (.5, 0), (1, 0), (1, 1), (1.5, 1), (1.5, 0), (2, 0), (2, 1), (2.5, 1), (2.5, 0), (3, 0)]); ax.plot(u - .6 + q[:, 0] * .4, y - .35 + q[:, 1] * .7, color=PURPLE, lw=2.4); ax.plot([u - .6, u + .6], [y, y], color=INK, lw=1.8, ls=(0, (3, 2)))
    return f

# ---------- 01: DC line, worked example ----------
@fig('EE361/C1_dc_line')
def dc_line():
    f, ax = canvas(9, 7.6, (-.3, 9.6), (-.35, 8.0)); yt, yb = 7.0, 4.5; L, R = 1.1, 7.9
    for y in (yt, yb):
        wire(ax, (L, y), (3.3, y), lw=2.8); wire(ax, (5.7, y), (R, y), lw=2.8)
        for k in range(26, 0, -1): ax.add_patch(matplotlib.patches.Ellipse((4.5, y), 2.9 * k / 26, 1.0 * k / 26, fc='#f05a14', alpha=.022, ec='none', zorder=0))
        _res(ax, (3.3, y), (5.7, y), color=RED, h=.21)
    _t(ax, 4.5, yt + .55, '0.1 Ω,  drop 5 V'); _t(ax, 4.5, yb - .55, '0.1 Ω,  drop 5 V')
    wire(ax, (L, yb), (L, yt), lw=2.8); ax.add_patch(Circle((L, 5.75), .56, fc='white', ec=INK, lw=2.6, zorder=4)); _t(ax, L, 5.98, '+', zorder=5); _t(ax, L, 5.5, '−', zorder=5); _t(ax, L + .8, 5.75, '120 V', color=BLUE, ha='left', weight='bold')
    wire(ax, (R, yb), (R, yt), lw=2.8); ax.add_patch(Circle((R, 5.75), .5, fc='#ffe08a', ec=INK, lw=2.4, zorder=4)); q = .5 * np.sqrt(.5)
    for s in (-1, 1): ax.plot([R - q, R + q], [5.75 - s * q, 5.75 + s * q], color=INK, lw=2, zorder=5)
    _t(ax, R - .75, 5.75, '110 V', color=BLUE, ha='right', weight='bold'); _t(ax, R + .7, 5.98, '100', ha='left'); _t(ax, R + .7, 5.55, 'lamps', ha='left'); _iarrow(ax, 2.3, yt); _iarrow(ax, 6.7, yb, d=-1); _t(ax, 2.3, yt + .45, '50 A', color=RED, weight='bold'); _t(ax, 6.7, yb - .45, '50 A', color=RED, weight='bold')
    # powers to scale: 6 kW in, 0.5 kW lost, 5.5 kW out
    k = 1.5 / 6; x0, x1, xm = .55, 8.45, 4.5; y0 = .75; a, b = 6 * k, 5.5 * k
    ax.add_patch(Polygon([(x0, y0), (x1, y0), (x1, y0 + b), (x0, y0 + b)], fc='#dbe5f4', ec='none')); ax.add_patch(Polygon([(x0, y0 + b), (x0, y0 + a), (3.7, y0 + a), (4.5, y0 + a + .42), (4.62, y0 + a + .30), (4.05, y0 + b)], fc='#f3b37a', ec='none')); ax.add_patch(Polygon([(4.34, y0 + a + .54), (4.86, y0 + a + .56), (4.76, y0 + a + .06)], fc='#f3b37a', ec='none'))
    _t(ax, 1.95, y0 + .62, 'source\n6.0 kW', weight='bold', linespacing=1.15); _t(ax, 6.7, y0 + .62, 'lamps\n5.5 kW', weight='bold', linespacing=1.15); _t(ax, 5.05, y0 + a + .3, 'heat in the wires 0.5 kW', color='#b45309', ha='left', weight='bold'); _t(ax, 4.5, .2, 'Efficiency  5.5 / 6.0 = 91.7 %', fontsize=19)
    return f

# ---------- 03: short line, one phase ----------
@fig('EE361/C1_line_model')
def line_model():
    f, ax = canvas(8.6, 7.6, (-.2, 9.6), (-.4, 8.3))
    T = (1.0, 8.2); lev = (7.45, 6.9, 6.35)
    for x in T:
        _pylon(ax, x, 5.0, 2.9, 1.0)
        for y in lev: ax.plot([x - .5, x + .5], [y + .22] * 2, color='#8a8f98', lw=2.6, zorder=2); ax.plot([x + .42] * 2, [y + .22, y], color='#444444', lw=3.4, zorder=3)
    for y, c in zip(lev, PHASE):
        for a, b in ((T[0] - 7.2, T[0]), (T[0], T[1]), (T[1], T[1] + 7.2)): s = np.linspace(0, 1, 120); X = a + .42 + (b - a) * s; Y = y - .3 * 4 * s * (1 - s); m = (X > -.15) & (X < 9.5); ax.plot(X[m], Y[m], color=c, lw=3, zorder=4)
    for r in (.24, .42): ax.add_patch(matplotlib.patches.Ellipse((4.0, 6.06), .9 * r, 2 * r, fc='none', ec=GREEN, lw=1.7, zorder=5))
    _t(ax, 4.0, 5.38, 'flux around the wire: $X$', color=GREEN, fontsize=17); _t(ax, 6.75, 5.38, 'metal: $R$', color=RED, fontsize=17); _t(ax, 4.8, 7.75, 'three equal phases', color=GREY, fontsize=17)
    ax.annotate('', (4.7, 4.05), (4.7, 4.8), arrowprops=dict(arrowstyle='-|>', color=INK, lw=2.2, mutation_scale=20)); _t(ax, 4.95, 4.45, 'one phase and the neutral', ha='left', fontsize=16)
    yt, yb = 3.0, .55; L, R = 1.0, 8.5
    wire(ax, (L, yb), (L, yt), (2.4, yt), lw=2.6); _res(ax, (2.4, yt), (3.9, yt), color=RED); wire(ax, (3.9, yt), (4.5, yt), lw=2.6); _ind(ax, (4.5, yt), (6.1, yt), color=BLUE); wire(ax, (6.1, yt), (R, yt), (R, yb), (L, yb), lw=2.6)
    _src(ax, (L, 1.78), .48); ax.add_patch(Rectangle((R - .3, 1.15), .6, 1.25, fc='white', ec=INK, lw=2.4, zorder=4)); _t(ax, 3.15, yt + .55, '$R$', color=RED, fontsize=21); _t(ax, 5.3, yt + .55, '$jX$', color=BLUE, fontsize=21); _iarrow(ax, 1.75, yt); _t(ax, 1.75, yt + .5, '$\\mathbf{I}$', color=RED, fontsize=20)
    ax.annotate('', (2.0, yt - .3), (2.0, yb + .15), arrowprops=dict(arrowstyle='-|>', color=BLUE, lw=2, mutation_scale=17)); _t(ax, 2.35, 1.75, '$\\mathbf{V}_S$', color=BLUE, fontsize=21, ha='left'); ax.annotate('', (7.5, yt - .3), (7.5, yb + .15), arrowprops=dict(arrowstyle='-|>', color=BLUE, lw=2, mutation_scale=17)); _t(ax, 7.2, 1.75, '$\\mathbf{V}_R$', color=BLUE, fontsize=21, ha='right')
    _t(ax, L, .1, 'sending end', fontsize=16); _t(ax, R - .1, .1, 'receiving end', fontsize=16); return f

# ---------- 03: where the voltage drop comes from (drops drawn larger than in the example) ----------
@fig('EE361/C1_line_drop')
def line_drop():
    f, ax = canvas(8.6, 6.1, (-.35, 9.6), (-3.15, 3.9)); th = np.radians(36.87); Vr = 5.0; I = 3.0; r, x = 1.75, 3.1; O = np.zeros(2); A = np.array([Vr, 0]); i = np.array([np.cos(th), -np.sin(th)]); B = A + r * i; C = B + x * np.array([-i[1], i[0]])
    s = np.linspace(-.12, .42, 60); q = np.hypot(*C); ax.plot(q * np.cos(s), q * np.sin(s), color=LIGHT, lw=2, ls=(0, (5, 4)), zorder=0); ax.plot([Vr, 9.4], [0, 0], color=LIGHT, lw=1.6, zorder=0)
    vec(ax, O, A, color=BLUE, lw=4); vec(ax, O, C, color=INK, lw=4); vec(ax, O, I * i, color=RED, lw=3.4); vec(ax, A, B, color=RED, lw=3.2); vec(ax, B, C, color='#5b8ad6', lw=3.2)
    _t(ax, 2.9, -.36, '$\\mathbf{V}_R$', color=BLUE, fontsize=22); _t(ax, 3.7, 1.55, '$\\mathbf{V}_S$', fontsize=22); _t(ax, 2.05, -2.1, '$\\mathbf{I}$', color=RED, fontsize=22); _t(ax, 5.4, -.95, '$R\\mathbf{I}$', color=RED, fontsize=20); _t(ax, 7.0, .62, '$jX\\mathbf{I}$', color='#3f6fbf', fontsize=20)
    angle(ax, (0, 0), 1.3, 0, -36.87, r'$\theta$', rl=1.62); angle(ax, A, .8, 0, -36.87, r'$\theta$', rl=1.08); angle(ax, B, .75, 90, 53.13, r'$\theta$', rl=1.32); ax.plot([B[0]] * 2, [B[1], -2.1], color=PURPLE, lw=1.4, ls=(0, (4, 4))); ax.plot([Vr] * 2, [-.1, -2.1], color=PURPLE, lw=1.4, ls=(0, (4, 4))); ax.plot([C[0]] * 2, [C[1], -2.1], color=PURPLE, lw=1.4, ls=(0, (4, 4))); ax.plot([B[0]] * 2, [B[1], B[1] + .8], color=GREY, lw=1.3)
    for a, b, n in ((Vr, B[0], '$RI\\cos\\theta$'), (B[0], C[0], '$XI\\sin\\theta$')): ax.annotate('', (b, -1.95), (a, -1.95), arrowprops=dict(arrowstyle='-|>', color=PURPLE, lw=2.6, mutation_scale=17, shrinkA=0, shrinkB=0)); _t(ax, (a + b) / 2 + (-.12 if a == Vr else .12), -2.42, n, color=PURPLE, fontsize=18)
    _t(ax, (Vr + C[0]) / 2, -2.95, 'together $\\Delta V$', color=PURPLE, fontsize=18); _t(ax, 7.55, 3.35, 'circle with radius $|\\mathbf{V}_S|$', color=GREY, fontsize=16, ha='right'); return f

# ---------- 03: worked example, voltage and powers along the line ----------
@fig('EE361/C1_line_example')
def line_example():
    f, ax = canvas(8.8, 7.4, (-.2, 9.9), (-.3, 8.2)); yt, yb = 7.1, 5.3; L, R = 1.0, 8.6
    wire(ax, (L, yb), (L, yt), (2.7, yt), lw=2.6); _res(ax, (2.7, yt), (4.1, yt), color=RED); wire(ax, (4.1, yt), (4.6, yt), lw=2.6); _ind(ax, (4.6, yt), (6.1, yt), color=BLUE); wire(ax, (6.1, yt), (R, yt), (R, yb), (L, yb), lw=2.6); _src(ax, (L, 6.2), .45); ax.add_patch(Rectangle((R - .28, 5.65), .56, 1.1, fc='white', ec=INK, lw=2.4, zorder=4))
    _t(ax, 3.4, yt + .5, '4 Ω', color=RED); _t(ax, 5.35, yt + .5, '7 Ω', color=BLUE); _iarrow(ax, 1.85, yt); _t(ax, 1.85, yt + .45, '209 A', color=RED); _t(ax, 1.7, 6.2, '37.2 kV', color=BLUE, ha='left', weight='bold'); _t(ax, R - .5, 6.2, '34.5 kV', color=BLUE, ha='right', weight='bold'); _t(ax, R + .42, 6.42, '10 MW', ha='left', fontsize=16); _t(ax, R + .42, 5.98, 'PF 0.8', ha='left', fontsize=16)
    P, Q, V = 10e6 / 3, 2.5e6, 34.5e3 / np.sqrt(3); a, b, hgt = L + .3, R, 1.55
    for y, load, name, c in ((2.95, (1, .75), 'PF 0.8 lagging', RED), (.45, (1, 0), 'with 7.5 Mvar at the load: PF 1', PURPLE)):
        p, q = P * load[0], Q / .75 * load[1]; I = np.hypot(p, q) / V; dr = (4 * p + 7 * q) / V; dx = (7 * p - 4 * q) / V; vs = np.hypot(V + dr, dx); s3 = np.sqrt(3) / 1e3; vr = (vs / V - 1) * 100
        g = lambda v: y + (v - 34) / 3.6 * hgt; ax.plot([a, a], [y, y + hgt + .15], color=INK, lw=1.4); ax.plot([a, b + .2], [y, y], color=INK, lw=1.4)
        ax.fill_between([a, b], [g(34.5)] * 2, [g(vs * s3), g(34.5)], color=c, alpha=.14, lw=0); ax.plot([a, b], [g(vs * s3), g(34.5)], color=c, lw=3.6); ax.plot([a, b], [g(34.5)] * 2, color=GREY, lw=1.2, ls=(0, (4, 4)))
        _t(ax, a - .12, g(vs * s3), f'{vs * s3:.1f}', ha='right', color=c); _t(ax, a - .12, g(34.5) - .03, '34.5', ha='right', color=GREY, fontsize=16)
        _t(ax, 5.0, y + hgt + .02, name, color=c, ha='left', weight='bold', fontsize=16.5); _t(ax, 5.0, y + hgt - .42, f'regulation {vr:.1f} %,  loss {3 * I * I * 4 / 1e3:.0f} kW', ha='left', fontsize=16.5)
    _t(ax, a, 4.93, 'kV', color=GREY, fontsize=16); _t(ax, (a + b) / 2, 0.02, 'along the line, 20 km', color=GREY, fontsize=16); return f

from A14_lib import *
PI = np.pi; GR = '#4f8f1f'
ANG = lambda n: np.arcsin((np.arange(1, n + 1) - .5) / n)
def hop(ax, x, y, x0, x1, r=.13, color=INK):
    """horizontal wire that jumps over a vertical one at x"""
    th = np.linspace(PI, 0, 20); L(ax, (x0, y), (x - r, y), color=color); L(ax, *zip(x + r * np.cos(th), y + r * np.sin(th)), color=color); L(ax, (x + r, y), (x1, y), color=color)

@fig('EE464/multi_level_types')
def types():
    f, ax = cv(-.2, 13.2, -.2, 8.4, .8); B = [(6.6, 7.4, 3.6, 'Multilevel\nInverters', BLUE), (3.6, 4.2, 3.6, 'Common DC\nSources', INK), (9.9, 4.2, 3.6, 'Separate DC\nSources', INK), (1.7, 1, 3.2, 'Diode-\nClamped', INK), (5.4, 1, 3.2, 'Capacitor-\nClamped', INK), (9.9, 1, 3.6, 'Cascaded H-\nBridge', INK)]
    for x, y, w, s, c in B: bx(ax, x, y, w, 1.6, s, c, '#e8eef7' if c == BLUE else 'white', 20, r=.12)
    for (x0, y0), (x1, y1) in (((5.7, 6.6), (3.6, 5.0)), ((7.5, 6.6), (9.9, 5.0)), ((2.9, 3.4), (1.7, 1.8)), ((4.3, 3.4), (5.4, 1.8)), ((9.9, 3.4), (9.9, 1.8))): m = (y0 + y1) / 2 + .1; L(ax, (x0, y0), (x0, m), (x1, m), (x1, y1 + .1)); ar(ax, (x1, y1 + .3), (x1, y1), ms=18)
    return f

def _leg3(ax, xo, kind):
    """one leg of a three-level inverter: rails P and N, midpoint O, output A"""
    t = 9.6; m = 4.8; xc, xl = xo + 1, xo + 4.2; C = [8.4, 6.0, 3.6, 1.2]; L(ax, (xo, t), (xl, t), lw=2.6); L(ax, (xo, 0), (xl, 0), lw=2.6); cap(ax, (xc, m), (xc, t), 1.1); cap(ax, (xc, 0), (xc, m), 1.1); dots(ax, (xc, t), (xc, 0), (xc, m)); L(ax, (xl, t), (xl, C[0] + .6))
    for k, c in enumerate(C): igbt(ax, xl, c + .6, c - .6, 'l', 1.0, node=False); L(ax, (xl, c - .6), (xl, C[k + 1] + .6 if k < 3 else 0))
    L(ax, (xl, m), (xl + 1.1, m)); term(ax, (xl + 1.15, m)); dots(ax, (xl, m), (xl, 7.2), (xl, 2.4)); T(ax, xl + .8, m - .42, '$A$', fs=18)
    for y, s in ((t - .4, 'P'), (m + .4, 'O'), (.42, 'N')): T(ax, xo + .3, y, f'${s}$', fs=18)
    T(ax, xo + .3, 7.7, '+', BLUE); T(ax, xo + .25, 4.05, '$V_{dc}$', BLUE, fs=18); T(ax, xo + .3, 1.7, '\u2212', BLUE); x = xo + 2.5
    if kind == 'DNPC': L(ax, (xc, m), (x, m)); L(ax, (x, 7.2), (xl, 7.2)); L(ax, (x, 2.4), (xl, 2.4)); dio(ax, (x, m), (x, 7.2), 1.1, color=GR, fill='#d8ecc6'); dio(ax, (x, 2.4), (x, m), 1.1, color=GR, fill='#d8ecc6'); dots(ax, (x, m))
    if kind == 'ANPC':
        L(ax, (xc, m), (x, m)); L(ax, (x, 7.2), (xl, 7.2)); L(ax, (x, 2.4), (xl, 2.4)); dots(ax, (x, m))
        for c in (6.0, 3.6): igbt(ax, x, c + .6, c - .6, 'l', .9, color=GR, fill='#d8ecc6', node=False, dgap=.5); L(ax, (x, c + .6), (x, 7.2 if c > 5 else m), color=GR); L(ax, (x, c - .6), (x, m if c > 5 else 2.4), color=GR)
    if kind == 'FC': L(ax, (xc, m), (xo, m)); L(ax, (xl, 7.2), (x, 7.2), (x, 7.0)); L(ax, (xl, 2.4), (x, 2.4), (x, 2.6)); cap(ax, (x, 2.6), (x, 7.0), 1.2, color=GR)
@fig('EE464/multi_level_topo')
def topo():
    f, ax = cv(-.2, 26.3, -1.6, 10.1, .56)
    for x, k, n in ((0, 'DNPC', '(a) DNPC'), (6.6, 'ANPC', '(b) ANPC'), (13.2, 'FC', '(c) FC')): _leg3(ax, x, k); T(ax, x + 2.6, -1, n, fs=19)
    o = 20.0; xs = (o + 2.6, o + 4.7)
    for y, n in ((5.1, '1'), (0, '2')):
        t = y + 4.5; L(ax, (o, t), (xs[1], t), lw=2.6); L(ax, (o, y), (xs[1], y), lw=2.6); cap(ax, (o + 1, y), (o + 1, t), 1.1); dots(ax, (o + 1, t), (o + 1, y)); T(ax, o + .3, y + 3.6, '+', BLUE); T(ax, o + .3, y + 2.9, f'$V_{{dc{n}}}$', BLUE, fs=17); T(ax, o + .3, y + .9, '\u2212', BLUE)
        for x in xs:
            for c in (y + 3.65, y + .85): igbt(ax, x, c + .5, c - .5, 'l', .95, node=False, dgap=.5)
            L(ax, (x, t), (x, y + 4.15)); L(ax, (x, y + 3.15), (x, y + 1.35)); L(ax, (x, y + .35), (x, y))
    a, b = 7.6, 7.0; hop(ax, xs[1], a, xs[0], xs[1] + 1.35, .13); term(ax, (xs[1] + 1.35, a)); T(ax, xs[1] + 1.3, a + .45, '$A$', fs=18); xr = xs[1] + .85; L(ax, (xs[1], b), (xr, b), (xr, 2.6)); hop(ax, xs[1], 2.6, xs[0], xr, .13); L(ax, (xs[1], 1.9), (xs[1] + 1.35, 1.9)); term(ax, (xs[1] + 1.35, 1.9)); T(ax, xs[1] + 1.3, 1.45, '$N$', fs=18); dots(ax, (xs[0], a), (xs[1], b), (xs[0], 2.6), (xs[1], 1.9)); T(ax, o + 2.9, -1, '(d) Cascaded', fs=19); return f

@fig('EE464/diode_clamped_multilevel')
def npc():
    f, ax = cv(-1.2, 10.6, -.3, 10.3, .8); t = 10; m = 5; xa, xb = 4.5, 8.7; C = [8.9, 6.4, 3.6, 1.1]; xm = 2.9; L(ax, (0, 0), (xb, 0)); L(ax, (0, t), (xb, t)); batt(ax, (0, 0), (0, t), 1.15); T(ax, -.5, 5, '$V_{dc}$', BLUE, ha='right', fs=20); T(ax, -.35, 5.7, '+', BLUE); cap(ax, (1.7, m), (1.7, t), .9); cap(ax, (1.7, 0), (1.7, m), .9); L(ax, (1.7, m), (xm, m))
    for x, s, n in ((xa, 'l', (1, 2, 3, 4)), (xb, 'r', (5, 6, 7, 8))):
        L(ax, (x, t), (x, 9.5))
        for k, c in enumerate(C): igbt(ax, x, c + .6, c - .6, s, 1.0); L(ax, (x, c - .6), (x, C[k + 1] + .6 if k < 3 else 0)); T(ax, x + (.95 if s == 'l' else -.95), c, f'$S_{n[k]}$', ha='left' if s == 'l' else 'right', fs=18)
    L(ax, (xm, 7.95), (xm, 2.05)); dio(ax, (xm, 7.4), (xa, 7.4), .9); dio(ax, (xa, 2.6), (xm, 2.6), .9); hop(ax, xa, 7.95, xm, 6.3); dio(ax, (6.2, 7.95), (xb, 7.95), .9); hop(ax, xa, 2.05, xm, 6.3); dio(ax, (xb, 2.05), (6.2, 2.05), .9)
    L(ax, (xa, m), (5.9, m)); L(ax, (xb, m), (7.3, m)); term(ax, (5.9, m), (7.3, m)); T(ax, 5.9, 5.4, '+', BLUE); T(ax, 7.3, 5.4, '\u2212', BLUE); T(ax, 6.6, m, '$v_o$', BLUE, fs=20); dots(ax, (1.7, t), (1.7, 0), (1.7, m), (xm, m), (xa, t), (xa, 0), (xa, m), (xb, m), (xm, 7.4), (xm, 2.6), (xa, 7.4), (xa, 2.6), (xb, 7.95), (xb, 2.05)); return f
def _npcstate(on, v, path):
    f, ax = cv(-1.2, 7.4, -.3, 9.3, .8); t, m = 9, 4.5; x = 4.2; xm = 2.4; N = [t, 6.75, m, 2.25, 0]; L(ax, (0, 0), (x + 1.3, 0)); L(ax, (0, t), (x, t)); batt(ax, (0, 0), (0, t), 1.15); T(ax, -.5, m, '$V_{dc}$', BLUE, ha='right', fs=20); T(ax, -.35, m + .7, '+', BLUE); T(ax, -.35, m - .7, '\u2212', BLUE)
    for a, b in ((m, t), (0, m)): cap(ax, (1.5, a), (1.5, b), .95); T(ax, 1.1, (a + b) / 2 + 1.0, '+', BLUE, fs=15); T(ax, 1.1, (a + b) / 2 - 1.0, '\u2212', BLUE, fs=15); T(ax, 1.2, (a + b) / 2 + .42, '$V_{dc}/2$', BLUE, ha='right', fs=15) if on == (2, 3) else None
    if path: ax.plot(*zip(*path), color=RED, lw=9, alpha=.25, zorder=1.5, solid_joinstyle='round', solid_capstyle='round')
    for k in range(4): sw(ax, (x, N[k]), (x, N[k + 1]), 1.0, on=k + 1 in on, side=1); T(ax, x + .75, (N[k] + N[k + 1]) / 2, f'$S_{k + 1}$', RED if k + 1 in on else INK, ha='left', fs=19)
    L(ax, (1.5, m), (xm, m)); L(ax, (xm, 6.75), (xm, 2.25))
    if on == (2, 3): dio(ax, (xm, 6.75), (x, 6.75), 1); dio(ax, (x, 2.25), (xm, 2.25), 1)
    else:
        for y in (6.75, 2.25): L(ax, (xm, y), (3.0, y)); L(ax, (3.6, y), (x, y)); term(ax, (3.0, y), (3.6, y))
    L(ax, (x, m), (x + 1.3, m)); term(ax, (x + 1.35, m), (x + 1.35, 0)); T(ax, x + 1.35, m - .55, '+', BLUE); T(ax, x + 1.35, .55, '\u2212', BLUE); T(ax, x + 1.35, m / 2, v, BLUE, fs=19); dots(ax, (1.5, t), (1.5, 0), (1.5, m), (xm, m), (x, 6.75), (x, m), (x, 2.25), (x, 0)); return f
@fig('EE464/diode_clamped_multilevel_1')
def npc1(): return _npcstate((1, 2), '$v_1 = V_{dc}$', [(1.5, 9), (4.2, 9), (4.2, 4.5), (5.5, 4.5)])
@fig('EE464/diode_clamped_multilevel_2')
def npc2(): return _npcstate((3, 4), '$v_1 = 0$', [(5.5, 0), (4.2, 0), (4.2, 4.5), (5.5, 4.5)])
@fig('EE464/diode_clamped_multilevel_3')
def npc3(): return _npcstate((2, 3), '$v_1 = V_{dc}/2$', None)

@fig('EE464/seven_level_diode_clamped')
def seven():
    f, ax = cv(-2.3, 12.6, -.3, 15.1, .72); P = 2.42; C = [13.6 - P * k for k in range(6)]; t, b = 14.7, 0.2; N = [t] + [(C[k] + C[k + 1]) / 2 for k in range(5)] + [b]; xa, xb = 6.0, 10.2; m = N[3]; J = [t, 10.75, 4.15, b]; B2, B1 = 3.9, 3.0; L(ax, (-.9, b), (xb, b)); L(ax, (-.9, t), (xb, t)); batt(ax, (-.9, b), (-.9, t), 1.15); T(ax, -1.4, m, '$V_{dc}$', BLUE, ha='right', fs=19)
    for k in range(3): cap(ax, (1.4, J[k + 1]), (1.4, J[k]), 1); c = (J[k] + J[k + 1]) / 2; T(ax, .95, c, '$V_{dc}/3$', BLUE, ha='right', fs=17); T(ax, .75, c + .75, '+', BLUE, fs=15); T(ax, .75, c - .75, '\u2212', BLUE, fs=15)
    for x, s in ((xa, 'l'), (xb, 'r')):
        L(ax, (x, t), (x, C[0] + .6))
        for k, c in enumerate(C): igbt(ax, x, c + .6, c - .6, s, .95); L(ax, (x, c - .6), (x, C[k + 1] + .6 if k < 5 else b))
    d = .3; L(ax, (1.4, J[1]), (B2, J[1])); L(ax, (B2, N[1] + d), (B2, N[4] - d)); L(ax, (1.4, J[2]), (B1, J[2])); L(ax, (B1, N[2] + d), (B1, N[5] - d))
    for bus, k in ((B2, 1), (B1, 2), (B2, 4), (B1, 5)):
        y, z = (N[k] - .12, N[k] + d) if k < 3 else (N[k] + .12, N[k] - d); xs = 4.6
        for yy, xe in ((y, xa), (z, xb)):
            cr = [B2] if bus == B1 and N[4] - d < yy < N[1] + d else []; cr += [xa] if xe == xb else []; x0 = bus
            for c in cr: hop(ax, c, yy, x0, c + .25); x0 = c + .25
            u = (x0 + .15, x0 + 1.35) if xe == xa else (7.2, 8.6); u = (u[0], min(u[1], xe - .1)); L(ax, (x0, yy), (u[0], yy)); L(ax, (u[1], yy), (xe, yy)); dio(ax, (u[0], yy), (u[1], yy), .85) if k < 3 else dio(ax, (u[1], yy), (u[0], yy), .85); dots(ax, (bus, yy), (xe, yy))
    dots(ax, (1.4, t), (1.4, b), (1.4, J[1]), (1.4, J[2]), (B2, J[1]), (B1, J[2]), (xa, t), (xa, b), (xa, m), (xb, m)); L(ax, (xa, m), (7.3, m)); L(ax, (xb, m), (8.9, m)); term(ax, (7.3, m), (8.9, m)); T(ax, 7.3, m + .4, '+', BLUE); T(ax, 8.9, m + .4, '\u2212', BLUE); T(ax, 8.1, m, '$v_o$', BLUE, fs=20); return f

@fig('EE464/6level_diode_clamped')
def six():
    f, ax = cv(-1.6, 22.4, -.5, 18.3, .5); t, H = 18, 1.3; up = [17.1 - H * k for k in range(5)]; lo = [6.1 - H * k for k in range(5)]; X = (6.4, 13.0, 19.6); cx = .6; V = {5: t, 4: 14.4, 3: 10.8, 2: 7.2, 1: 3.6, 0: 0}; H4, H3, H2, H1 = 10.95, 10.35, 7.65, 7.05; FSs = 16
    L(ax, (cx, 0), (X[2], 0)); L(ax, (cx, t), (X[2], t)); L(ax, (cx, V[4]), (1.85, V[4]), (1.85, H4), (X[2] - 1.5, H4)); L(ax, (cx, V[1]), (1.85, V[1]), (1.85, H1), (X[2] - 3.75, H1)); y3, y2 = H3, H2; V[3], V[2] = y3, y2; L(ax, (cx, y3), (X[2] - 2.25, y3)); L(ax, (cx, y2), (X[2] - 3.0, y2))
    for k in range(5): cap(ax, (cx, V[k]), (cx, V[k + 1]), .9); m = (V[k] + V[k + 1]) / 2; T(ax, cx + .38, m, f'$C_{k + 1}$', ha='left', fs=FSs); T(ax, cx - .4, m, '$V_{dc}$', BLUE, ha='right', fs=FSs); T(ax, cx - .25, m + .5, '+', BLUE, fs=12); T(ax, cx - .25, m - .5, '\u2212', BLUE, fs=12)
    for k in range(6): dots(ax, (cx, V[k])); T(ax, cx + .15, V[k] - .42 if k else .42, f'$V_{k}$', ha='left', fs=FSs) if k not in (2, 3) else T(ax, cx + .15, V[k] - .45, f'$V_{k}$', ha='left', fs=FSs)
    for x, n, yo in zip(X, 'cba', (8.4, 9.0, 9.6)):
        for i, g in enumerate((up, lo)):
            for k, c in enumerate(g):
                igbt(ax, x, c + .42, c - .42, 'r', .72, node=False, dgap=.62, lead=.15); T(ax, x + .55, c, f"$S_{{{n}{5 - k}}}$" if i == 0 else f"$S_{{{n}'{5 - k}}}$", ha='left', fs=FSs)
                if k < 4: L(ax, (x, c - .42), (x, g[k + 1] + .42)); dots(ax, (x, c - H / 2))
        L(ax, (x, t), (x, up[0] + .4)); L(ax, (x, up[-1] - .4), (x, lo[0] + .4)); L(ax, (x, lo[-1] - .4), (x, 0)); dots(ax, (x, t), (x, 0), (x, yo)); L(ax, (x, yo), (21.2, yo)); T(ax, 21.35, yo, f'$V_{n}$', BLUE, ha='left', fs=17)
        for j, h in enumerate((H4, H3, H2, H1)):
            xd = x - 1.5 - .75 * j; ya, yb = up[j] - H / 2, lo[j] - H / 2; c = up[j + 1]; L(ax, (xd, ya), (x, ya)); dio(ax, (xd, c - .45), (xd, c + .45), .72, fill=INK); L(ax, (xd, c + .45), (xd, ya)); L(ax, (xd, c - .45), (xd, h)); c = lo[j]; L(ax, (xd, yb), (x, yb)); dio(ax, (xd, c - .4), (xd, c + .4), .72, fill=INK); L(ax, (xd, c - .4), (xd, yb)); L(ax, (xd, c + .4), (xd, h)); dots(ax, (xd, h)); T(ax, xd - .22, up[j + 1], f'$D_{j + 1}$', ha='right', fs=15); T(ax, xd + .2, lo[j] - .1, f'$D_{4 - j}$', ha='left', fs=15)
    return f
@fig('EE464/6level_diode_clamped2')
def six_table():
    f, ax = cv(0, 17.2, 0, 5.6, .8); w0, w, h = 3.2, 1.4, .7; bx(ax, w0 / 2, 4.9, w0, 1.4, 'Voltage $V_{a0}$', fs=19, lw=1.3, fill=SOFT); bx(ax, w0 + 5 * w, 5.25, 10 * w, h, 'Switch State', fs=19, lw=1.3, fill=SOFT)
    for j in range(10): bx(ax, w0 + w * (j + .5), 4.55, w, h, f"$S_{{a{5 - j}}}$" if j < 5 else f"$S_{{a'{10 - j}}}$", fs=19, lw=1.3, fill=SOFT)
    for i in range(6):
        k = 5 - i; y = 3.85 - h * i; bx(ax, w0 / 2, y, w0, h, f'$V_{k} = {k}V_{{dc}}$' if k > 1 else '$V_1 = V_{dc}$' if k else '$V_0 = 0$', fs=19, lw=1.3)
        for j in range(10): q = i <= j < i + 5; bx(ax, w0 + w * (j + .5), y, w, h, '', lw=1.3, fill='#dbe7f7' if q else 'white'); T(ax, w0 + w * (j + .5), y, '1' if q else '0', BLUE if q else GREY, fs=19)
    return f
@fig('EE464/6level_diode_clamped3')
def six_wave():
    a = ANG(5); t = np.linspace(0, 2 * PI, 9000); q = np.where(t < PI, t, t - PI); v = np.where(t < PI, 1, -1) * sum(((q > x) & (q < PI - x)) * 1. for x in a); f, ax = waves(1, 11, 5.6); ax.plot(t, v, color=BLUE, lw=2.8); ax.plot(t, 5 * np.sin(t), color=RED, lw=2.2, ls=(0, (6, 3))); axis(ax, '', r'$\omega t$', x=(0, 2 * PI))
    for k in range(-5, 6): ax.plot([-.03, .03], [k, k], color=INK, lw=1.3); ymark(ax, k, f'$V_{k}$' if k >= 0 else f'$-V_{-k}$')
    xmarks(ax, {PI / 2: r'$\pi/2$'}); [ax.annotate(s, (x, 0), (d, 7), textcoords='offset points', ha='center', va='bottom') for x, s, d in ((PI, r'$\pi$', 8), (1.5 * PI, r'$3\pi/2$', 0), (2 * PI, r'$2\pi$', 0))]; [ax.plot([x, x], [-.12, .12], color=INK, lw=1.3) for x in (PI / 2, PI, 1.5 * PI, 2 * PI)]; k = dict(arrowstyle='-|>', color=INK, lw=1.4); ax.annotate('$V_{ab}$', (a[3], 3.5), (1.35, 2.4), arrowprops=k, color=BLUE, va='center', fontsize=21); ax.annotate('Fundamental\ncomponent of $V_{ab}$', (2.55, 5 * np.sin(2.55)), (3.6, 3.7), arrowprops=k, color=RED, va='center', ha='left', fontsize=19); return f

@fig('EE464/h_bridge_nlevel2')
def level_shift():
    t = np.linspace(0, 1.5, 12001); tr = 1 - 2 * np.abs(t * 10 % 1 - .5); f, ax = plt.subplots(figsize=(11.5, 6.4)); ax.axis('off'); r = 1.84 * np.sin(2 * PI * t); ax.set_xlim(-.13, 1.62); ax.set_ylim(-2.35, 2.95)
    for k, c in ((1, BLUE), (0, GREEN), (-1, BLUE), (-2, GREEN)): ax.plot(t, k + tr, color=c, lw=2)
    ax.plot(t, r, color=RED, lw=3); ar(ax, (0, -2.3), (0, 2.6)); ar(ax, (0, 0), (1.58, 0)); T(ax, -.02, 2.75, '$v$'); T(ax, 1.6, -.15, '$t$')
    for y, s in ((2, '$V_{tri}$'), (1, '$V_{tri1} = V_{tri2}$'), (0, '0'), (-1, '$-V_{tri1} = -V_{tri2}$'), (-2, '$-V_{tri}$')): L(ax, (0, y), (1.5, y), color=LIGHT, lw=1.2, z=0); T(ax, -.012, y, s, ha='right')
    k = dict(arrowstyle='-|>', color=INK, lw=1.4); T(ax, .47, 2.6, 'Triangular carriers', fs=19); ar(ax, (.47, 2.42), (.5, 1.92 - .15), lw=1.4); ar(ax, (.45, 2.42), (.46, .75), lw=1.4); ax.annotate('Reference waveform', (1.1, 1.84 * np.sin(2.2 * PI)), (1.0, 2.6), arrowprops=k, ha='center', va='center', fontsize=19, color=RED); return f
@fig('EE464/5level_pwm')
def five_pwm():
    fc, V, ma = 3000, 25, .92; t = np.linspace(0, .1, 400001); tr = 2 * np.abs(t * fc % 1 - .5); ph = lambda d: V * sum(np.where(2 * ma * np.cos(100 * PI * t - d) > k + tr, 1, 0) for k in (1, 0, -1, -2)) - 2 * V; v = ph(PI / 6) - ph(PI / 6 + 2 * PI / 3); f, ax = plot(11, 5, 'Time (sec)', 'Voltage (V)'); ax.plot(t, v, color=BLUE, lw=.9); ax.set_xlim(0, .1); ax.set_ylim(-150, 150); ax.set_xticks(np.arange(11) / 100); ax.set_yticks(range(-150, 151, 50)); return f

def hexa(ax, n, R=1.0, c=(0, 0), color=INK, lw=1.4):
    """space vector diagram of an inverter with n + 1 levels: n triangles on each side, R = length of one side of a triangle"""
    e = [np.array([np.cos(a), np.sin(a)]) for a in (0, 2 * PI / 3, 4 * PI / 3)]; c = np.array(c, float); h = np.sqrt(3) / 2
    for a in (0, PI / 3, 2 * PI / 3):
        u, w = np.array([np.cos(a), np.sin(a)]), np.array([-np.sin(a), np.cos(a)])
        for k in range(-n, n + 1): l = n - abs(k) / 2; ax.plot(*zip(c + R * (k * h * w - l * u), c + R * (k * h * w + l * u)), color=color, lw=lw, zorder=2)
@fig('EE464/multilevel_svpwm')
def ml_svpwm():
    f, ax = cv(0, 19, 0, 8.6, .66)
    for n, x, y, R in ((1, 2.6, 2.9, 2.2), (2, 7.9, 5.4, 1.2), (4, 15.8, 5.2, .72)): hexa(ax, n, R, (x, y)); r = n * R * .72; ar(ax, (x, y), (x + r * np.cos(PI / 6), y + r * np.sin(PI / 6)), RED, lw=2.6, ms=18); T(ax, x + r * np.cos(PI / 6) + .32, y + r * np.sin(PI / 6) + .1, '$V_s$', RED, fs=18, bbox=dict(fc='white', ec='none', pad=.4, alpha=.8)); T(ax, x, y - n * R * .866 - .55, f'{n + 1}-level', fs=21)
    for a, b in (((4.2, 5.0), (5.3, 6.1)), ((10.8, 5.4), (12.4, 5.4))): ar(ax, a, b, lw=6, ms=32)
    return f
def _sv(n, tip):
    m = n; f, ax = cv(-m * 1.08, m * 1.12, -m * 1.0, m * 1.0, 7.2 / (2.2 * m)); ax.axis('on'); ax.spines[['top', 'right']].set_visible(False); hexa(ax, n, 1, color=BLUE, lw=1.8); q = range(-m, m + 1); ax.set_xticks(q); ax.set_yticks(q); ar(ax, (0, -m * .95), (0, m * .97), lw=1.6); ar(ax, (-m, 0), (m * 1.1, 0), lw=1.6); T(ax, m * .04, m * .96, '$q$', ha='left', fs=19); T(ax, m * 1.09, -m * .055, '$d$', fs=19); ar(ax, (0, 0), tip, RED, lw=3, ms=20); T(ax, tip[0] + .04 * m, tip[1] + .05 * m, r'$\vec{V}$', RED, fs=20, bbox=dict(fc='white', ec='none', pad=.5, alpha=.85)); T(ax, .05 * m, -.05 * m, 'O'); return f
@fig('EE464/3level_svpwm')
def sv3(): return _sv(2, (1.0, .72))
@fig('EE464/5level_svpwm')
def sv5(): return _sv(4, (1.95, 1.9))
@fig('EE464/6level_svpwm')
def sv6():
    n = 5; f, ax = cv(-5.7, 6.1, -5.3, 5.3, .76); hexa(ax, n, 1, color='#a9a9a9', lw=1.1); K = [INK, '#8a4b08', PURPLE, BLUE, GREEN, RED]
    for d, s, c, dy in ((0, 'a', RED, -.28), (2 * PI / 3, 'b', ORANGE, 0), (4 * PI / 3, 'c', BLUE, 0)): p = 5.65 * np.array([np.cos(d), np.sin(d)]); ar(ax, (0, 0), p, c, lw=2.6, ms=18, z=3); T(ax, p[0] + (.25 if s == 'c' else -.28 if s == 'b' else 0), p[1] + dy, f'${s}$', c, fs=20)
    for a in range(n + 1):
        for b in range(n + 1):
            for c in range(n + 1):
                if min(a, b, c) == 0: T(ax, a - (b + c) / 2 + .06, (b - c) * np.sqrt(3) / 2 + .17, f'{a},{b},{c}', K[max(a, b, c)], fs=13.5, bbox=dict(fc='white', ec='none', pad=.2, alpha=.75))
    return f

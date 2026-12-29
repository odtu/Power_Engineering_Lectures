from A03_h import *
S3 = 3 ** .5

@fig('EE361/delta_wye')
def delta_wye():
    f, ax = cv(-.4, 10.6, -1.2, 4.2); A, B, C = (2, 3.8), (0, .4), (4, .4)
    for a, b in ((A, B), (A, C), (B, C)): res(ax, a, b, 1.3, color=RED)
    dot(ax, A, B, C, color=RED, ms=11); T(ax, 2, -.6, r'Delta ($\Delta$)', fontsize=22); n = np.array((8, .4 + 4 / S3 / 2 * 1)); pts = [n + 2.31 * np.array([np.cos(t), np.sin(t)]) for t in np.radians([90, 210, 330])]
    for p in pts: res(ax, p, n, 1.2, color=BLUE)
    dot(ax, *pts, n, color=BLUE, ms=11); T(ax, 8, -.6, 'Wye (Y)', fontsize=22); return f

@fig('EE361/delta')
def delta():
    f, ax = cv(-3.7, 15.6, -2.6, 5.9, .6); A, B, C = (2.9, 5), (5.8, 0), (0, 0)
    wire(ax, A, (10.2, 5)); wire(ax, B, (10.2, 0)); wire(ax, C, (0, -1.8), (10.2, -1.8)); ind(ax, A, B, 1.2, side=1); ind(ax, C, A, 1.2, side=1); ind(ax, C, B, 1.2, side=1)
    term(ax, A, B, C, (10.2, 5), (10.2, 0), (10.2, -1.8))
    for p, s, o in ((A, 'A', (0, .45)), (B, 'B', (0, -.45)), (C, 'C', (-.45, 0))): T(ax, p[0] + o[0], p[1] + o[1], s)
    T(ax, 2.35, 4.75, '$c$'); T(ax, 5.95, .5, '$a$'); T(ax, .55, -.38, '$b$')
    for y, n in ((5, 'A'), (0, 'B'), (-1.8, 'C')): T(ax, 9, y + .35, f'Line {n}'); ar(ax, (8.7, y - .38), (9.6, y - .38), RED); T(ax, 9.95, y - .42, f'$I_{n}$', RED, ha='left'); T(ax, 8.55, y - .4, 'Line current', RED, ha='right')
    ar(ax, (4.55, 1.35), (3.95, 2.39), RED); T(ax, 3.85, 1.7, '$I_a$', RED); ar(ax, (1.55, 1.9), (.95, .86), RED); T(ax, 1.75, 1.35, '$I_c$', RED); ar(ax, (3.7, .32), (4.75, .32), RED); T(ax, 3.45, .5, '$I_b$', RED) 
    T(ax, 2.9, 2.9, 'Phase\ncurrents', RED)
    for x, y, s in ((3.98, 3.85, '+'), (5.22, 1.75, M), (.65, 1.75, '+'), (1.85, 3.85, M), (1.95, -.35, M), (3.85, -.35, '+')): T(ax, x, y, s, BLUE)
    T(ax, 5.3, 2.9, '$E_{Aa}$', BLUE); T(ax, .55, 2.9, '$E_{Cc}$', BLUE); T(ax, 2.9, -.45, '$E_{Bb}$', BLUE); T(ax, 2.9, -1.2, 'Phase voltage', BLUE); T(ax, -.1, 2.9, 'Phase\nvoltage', BLUE, ha='right'); T(ax, 5.95, 2.9, 'Phase\nvoltage', BLUE, ha='left')
    for x, a, b, s in ((10.65, 5, .1, 'AB'), (10.65, -.1, -1.8, 'BC'), (13.0, 5, -1.8, 'CA')):
        brace(ax, (x, a), (x, b), .4); T(ax, x + .55, (a + b) / 2, '$E_{%s}$' % s, BLUE, ha='left')
    T(ax, 11.2, 1.75, 'Line voltage', BLUE, ha='left', fontsize=15); T(ax, 11.2, -1.65, 'Line voltage', BLUE, ha='left', fontsize=15); T(ax, 13.55, .85, 'Line\nvoltage', BLUE, ha='left', fontsize=15); return f

@fig('EE361/A03_star_delta_windings')
def windings3():
    f, ax = cv(-.7, 11.8, -.9, 10.8, .6); col = PHASE
    for oy, star in ((5.9, True), (0, False)):
        T(ax, 5.2, oy + 4.35, 'Star connection' if star else 'Delta connection', fontsize=20)
        for k in range(3):
            x = 1.3 * k; ind(ax, (x, oy + .55), (x, oy + 3.3), 1.9, 6, 1, col[k]); term(ax, (x, oy + 3.4)); T(ax, x, oy + 3.85, 'ABC'[k]); T(ax, x - .3, oy + 2.9, '1', fontsize=14); T(ax, x - (.36 if star or k else -.3), oy + .72, "2", fontsize=14); T(ax, x + .3, oy + 1.9, f'${"abc"[k]}$', col[k])
        T(ax, 4.9, oy + 1.9, r'$\equiv$', fontsize=30)
        if star:
            wire(ax, (0, oy + .55), (2.6, oy + .55)); dot(ax, (1.3, oy + .55)); wire(ax, (1.3, oy + .55), (1.3, oy - .15), ls='--', color=GREY, lw=1.6); term(ax, (1.3, oy - .2), color=GREY); T(ax, 1.7, oy - .2, '$N$')
            n = (7.9, oy + 1.85); a, b, c = (7.9, oy + 3.7), (6.3, oy + .75), (9.5, oy + .75); ind(ax, n, a, 1.2, 4, -1, col[0]); ind(ax, n, b, 1.2, 4, 1, col[1]); ind(ax, n, c, 1.2, 4, -1, col[2]); dot(ax, n)
            wire(ax, a, (11, a[1])); wire(ax, c, (11, c[1])); wire(ax, b, (6.3, oy + .1), (11, oy + .1)); wire(ax, n, (11, n[1]), ls='--', color=GREY, lw=1.6); T(ax, 8.25, oy + 3, '$a$', col[0]); T(ax, 6.75, oy + 1.65, '$b$', col[1]); T(ax, 9.0, oy + 1.55, '$c$', col[2]); ends = ((a[1], 'A'), (n[1], 'N'), (c[1], 'C'), (oy + .1, 'B'))
        else:
            for k in (0, 1): wire(ax, (1.3 * k, oy + 3.3), (1.3 * k + .5, oy + 3.3), (1.3 * k + .8, oy + .55), (1.3 * k + 1.3, oy + .55))
            wire(ax, (0, oy + .55), (0, oy), (3.2, oy), (3.2, oy + 3.3), (2.6, oy + 3.3)); a, l, r = (7.9, oy + 3.7), (6.3, oy + .75), (9.5, oy + .75)
            ind(ax, l, a, 1.3, 4, 1, col[0]); ind(ax, a, r, 1.3, 4, 1, col[1]); ind(ax, l, r, 1.3, 4, 1, col[2]); wire(ax, a, (11, a[1])); wire(ax, r, (11, r[1])); wire(ax, l, (6.3, oy + .1), (11, oy + .1)); dot(ax, a, l, r)
            T(ax, 6.65, oy + 2.5, '$a$', col[0]); T(ax, 9.2, oy + 2.5, '$b$', col[1]); T(ax, 7.9, oy + 1.4, '$c$', col[2]); ends = ((a[1], 'A'), (r[1], 'B'), (oy + .1, 'C'))
        for y, s in ends: term(ax, (11, y), color=GREY if s == 'N' else INK); T(ax, 11.4, y, f'${s}$' if s == 'N' else s)
    return f

@fig('EE361/3phase_transformer_separate')
def separate():
    f, ax = cv(-1.9, 23, -.3, 8.6, .52); D = (.8, .55); w = 1.0
    def one(x, y, n):
        solid(ax, [(x + a, y + b) for a, b in ((0, 0), (3.6, 0), (3.6, 3.2), (0, 3.2))], [[(x + a, y + b) for a, b in ((w, .8), (3.6 - w, .8), (3.6 - w, 2.4), (w, 2.4))]], D, z=2)
        l = coil3d(ax, x, w, y + .92, y + 2.3, 4, D, ORANGE, 3.4, .7); r = coilR(ax, x + 3.6 - w, w, y + .92, y + 2.3, 4, D, BLUE, 3.4, .7); term(ax, *l, *r); T(ax, x - .75, y + 1.6, f'$N_{{P{n}}}$', ORANGE, fontsize=16); T(ax, x + 5.25, y + 1.95, f'$N_{{S{n}}}$', BLUE, fontsize=16)
    one(0, 4.6, 1); one(7.4, 4.6, 2); one(3.7, .1, 3)
    x, y = 14.9, .6; W, H = 7.2, 6.8; q = 1.1; g = (W - 3 * q) / 2
    solid(ax, [(x, y), (x + W, y), (x + W, y + H), (x, y + H)], [[(x + a, y + 1.0), (x + a + g, y + 1.0), (x + a + g, y + H - 1.0), (x + a, y + H - 1.0)] for a in (q, 2 * q + g)], D, z=2)
    for k in range(3):
        X = x + k * (q + g); ld = .75 if k else .9
        for y0, c, s in ((3.7, ORANGE, 'P'), (1.25, BLUE, 'S')):
            t = coil3d(ax, X, q, y + y0, y + y0 + 1.85, 5, D, c, 3.4, ld); term(ax, *t); T(ax, X - .62 - (.2 if not k else 0), y + y0 + .92, f'$N_{{{s}{k + 1}}}$', c, fontsize=16)
    return f

@fig('EE361/3ph_trans_matrix_2wind_1')
def matrix():
    f, ax = cv(-3.1, 19.4, -.3, 8.8, .54); D = (.9, .6); q = 1.4; g = 4.0; W = 3 * q + 2 * g; H = 7
    for y, s in ((4.0, 'winding 1'), (1.7, 'winding 2')): ax.add_patch(Rectangle((-3, y - .35), 21.9, 1.95, fc=SOFT, ec='none', zorder=0)); T(ax, 14.0, y + .6, 'Three-phase\n' + s, ha='left')
    solid(ax, [(0, 0), (W, 0), (W, H), (0, H)], [[(q + a, 1.2), (q + a + g, 1.2), (q + a + g, H - 1.1), (q + a, H - 1.1)] for a in (0, q + g)], D, z=2)
    for k in range(3):
        X = k * (q + g); T(ax, X + q / 2 + .4, H + 1.1, 'Phase ' + 'ABC'[k], fontsize=20)
        for y, c, n in ((4.0, ORANGE, k + 1), (1.7, BLUE, k + 4)):
            lo, hi = coil3d(ax, X, q, y, y + 1.15, 3, D, c, 3.6, 1.15); term(ax, lo, hi); T(ax, lo[0] - .75, y + .55, f'$V_{n}$', zorder=5); T(ax, lo[0] - .38, y + 1.15, '+', zorder=5); T(ax, lo[0] - .38, y - .02, M, zorder=5); tip(ax, (lo[0] + .3, y + 1.15), (lo[0] + 1.0, y + 1.15), RED, ms=20); T(ax, lo[0] + .5, y + 1.55, f'$I_{n}$', RED)
    return f

def _lab(ax, m, u, n, N, V, plus, gap=.62, out=1, e=.95):
    """names of a winding: N on one side, the voltage on the other, polarity marks at its ends (plus = direction of the + end)"""
    m, u, n = map(np.array, (m, u, n)); a = m + out * n * gap; b = m - out * n * gap * .95; T(ax, *b, N); T(ax, *a, V, BLUE); s = plus
    T(ax, *(m + s * u * e + out * n * .36), '+', BLUE); T(ax, *(m - s * u * e + out * n * .36), M, BLUE)
def winding_set(ax, x, kind, k, tri='up', L=1.35):
    """star or delta winding with the lines A C B (k = 1, left) or a b c (k = 2, right); x = its centre"""
    N = f'$N_{k}$'; V = [r'$\hat V_{%d%s}$' % (k, p) for p in 'abc']; left = k == 1; yT, yM, yB = 5.6, 1.9, -.4
    xl = x - 4.6 if left else x + 4.6; out = lambda p: wire(ax, p, (xl, p[1]))
    def w(a, b, i, side, sd):
        a, b = np.array(a, float), np.array(b, float); u = (b - a) / np.hypot(*(b - a)); ind(ax, a, b, L, 5, sd); _lab(ax, (a + b) / 2, u, np.array([-u[1], u[0]]) * side, N, V[i], -1)       # a is the + end
    if kind == 'Y':
        n = (x, 3.1); t, r, l = (x, 5.6), (x + 2.1, 1.9), (x - 2.1, 1.9); w(t, n, 0, 1, 1); w(r, n, 1, 1, 1); w(l, n, 2, 1, 1)
    elif tri == 'up':
        t, r, l = (x, 4.75), (x + 1.95, 1.37 + .53), (x - 1.95, 1.9); w(t, r, 0, 1, 1); w(r, l, 1, 1, 1); w(l, t, 2, 1, 1); wire(ax, t, (x, 5.6)); t = (x, 5.6)
    elif left:                                                              # delta with its corner C on the left, upright side on the right
        t, r, l = (x + .9, 4.6), (x + .9, 1.0), (x - 2.2, 2.8); w(t, r, 0, 1, 1); w(r, l, 1, 1, 1); w(l, t, 2, 1, 1); wire(ax, t, (t[0], 5.6)); t = (t[0], 5.6)
    else:
        t, r, l = (x + .9, 4.6), (x + .9, 1.0), (x - 2.2, 2.8); w(t, r, 0, 1, 1); w(r, l, 1, 1, 1); w(l, t, 2, 1, 1)
    if left: out(t); out(l); wire(ax, r, (r[0], yB), (xl, yB)); e = (('A', t[1]), ('C', l[1]), ('B', yB))
    else: out(t); out(r); wire(ax, l, (l[0], yB), (xl, yB)); e = (('a', t[1]), ('b', r[1]), ('c', yB))
    for s, y in e: T(ax, xl + (-.35 if left else .35), y, f'${s}$', fontsize=20)
    if left: curve(ax, (xl + .75, yB + .1), (xl + .75, 5.5), -.12, BLUE, 2, ms=18); ax.text(xl + .52, 3.95, r'$\hat V_{AB}$', color=BLUE, ha='center', va='center', zorder=9, bbox=dict(fc='white', ec='none', pad=2))
    else: q = (e[0][1], e[1][1]); T(ax, xl - .45, q[0] - .4, '+', BLUE); T(ax, xl - .45, q[1] + .4, M, BLUE); T(ax, xl - .45, sum(q) / 2, r'$\hat V_{ab}$', BLUE)
def connection(a, b):
    f, ax = cv(-5.3, 11.8, -.8, 6.1, .56); winding_set(ax, 0, a, 1, 'side' if (a, b) == ('D', 'Y') else 'up'); winding_set(ax, 6.4, b, 2, 'side' if (a, b) == ('Y', 'D') else 'up'); return f
@fig('EE361/wye_wye')
def yy(): return connection('Y', 'Y')
@fig('EE361/delta_delta')
def dd(): return connection('D', 'D')
@fig('EE361/wye_delta_t')
def yd(): return connection('Y', 'D')
@fig('EE361/delta_wye_t')
def dy(): return connection('D', 'Y')

@fig('EE361/A03_nameplate')
def nameplate():
    f, ax = cv(0, 20.2, -.1, 8.3, .62); ax.add_patch(FancyBboxPatch((.05, 0), 20.1, 8.2, boxstyle='round,pad=0,rounding_size=.25', fc='#f6f7f9', ec=INK, lw=2.4)); F = 15.5
    def row(x, y, k, v, xv, hot=False): T(ax, x, y, k, ha='left', fontsize=F); T(ax, xv, y, v, RED if hot else INK, ha='right', fontsize=F, fontweight='bold')
    T(ax, .5, 7.6, '3-phase transformer, IEC 60076-1', ha='left', fontsize=18, fontweight='bold')
    H = ['', 'Rated voltage [V]', 'Current [A]', 'Insulation level']; X = [.9, 3.7, 6.9, 9.4]
    for i, r in enumerate((H, ['HV', '11000 ± 2 x 2.5 %', '5.25', 'LI75 AC28'], ['LV', '415', '139.10', 'AC3'])):
        for x, s in zip(X, r): T(ax, x, 6.6 - .62 * i, s, GREY if i == 0 else INK, fontsize=F, fontweight='bold' if i else 'normal')
    for y in (7.1, 4.95): ax.plot([.3, 11], [y, y], color=INK, lw=1.4)
    T(ax, 1.6, 4.5, 'Tap no.', GREY, fontsize=F); T(ax, 4.2, 4.5, 'HV voltage [V]', GREY, fontsize=F)
    for i, v in enumerate((11550, 11275, 11000, 10725, 10450)): T(ax, 1.6, 3.85 - .6 * i, str(i + 1), fontsize=F); T(ax, 4.2, 3.85 - .6 * i, str(v), fontsize=F, fontweight='bold')
    ax.plot([6.2, 6.2], [.4, 4.95], color=INK, lw=1.4); row(6.5, 3.85, 'Ambient', '40 °C', 11); T(ax, 6.5, 3.1, 'Temperature rise', GREY, ha='left', fontsize=F); row(6.5, 2.5, 'Windings', '60 K', 11); row(6.5, 1.9, 'Oil', '55 K', 11)
    ax.plot([11.3, 11.3], [.4, 7.8], color=INK, lw=1.4)
    for i, (k, v, h) in enumerate((('Rated power', '100 kVA', 1), ('Connection symbol', 'Dyn11', 1), ('Short-circuit impedance', '3.88 %', 1), ('Load losses', '1750 W', 1), ('No-load losses', '145 W', 1), ('Rated frequency', '50 Hz', 0), ('Cooling', 'ONAN', 0), ('Total mass', '463 kg', 0), ('Mass of active part', '279 kg', 0), ('Mass of oil', '100 kg', 0), ('Winding material HV/LV', 'Al/Al', 0))): row(11.7, 7.6 - .7 * i, k, v, 19.8, h)
    return f

@fig('EE361/sen_ex1')
def sen1():
    f, ax = cv(-2.4, 15.6, -.5, 6.2, .56); ys = (5, 1.1, .2)
    def z(x0, x1, y): res(ax, (x0, y), (x0 + 1.4, y), .8); ind(ax, (x0 + 1.4, y), (x1, y), 1.2, 4)
    for y in ys: term(ax, (-.6, y)); z(-.5, 2.6, y)
    n = (4.7, 2.75); wire(ax, (2.6, 5), (4.7, 5)); ind(ax, (4.7, 5), n, 1.4, 5, 1); wire(ax, (2.6, 1.1), (3.0, 1.1)); ind(ax, (3.0, 1.1), n, 1.4, 5, 1); r = (6.4, 1.5); ind(ax, n, r, 1.4, 5, 1); wire(ax, r, (6.4, .2), (2.6, .2)); dot(ax, n)
    a, b, c = (10, 4.6), (10, 1.1), (7.3, 2.85); ind(ax, a, b, 1.6, 5, 1); ind(ax, c, a, 1.6, 5, -1); ind(ax, b, c, 1.6, 5, -1); dot(ax, a, b, c); wire(ax, c, (7.3, .2), (10, .2))
    for y in (4.6, 1.1, .2): z(10, 13.2, y)
    ax.add_patch(Rectangle((13.2, -.2), 1.9, 5.3, fc=SOFT, ec=INK, lw=2.2, zorder=4)); T(ax, 14.15, 2.45, '$3\\phi$\n230 V\n27 kVA\n0.9 pf\n(lag)'); T(ax, -1.4, 3, 'Supply'); T(ax, 1.05, 5.8, 'Feeder'); T(ax, 6.7, 5.8, 'Transformer'); T(ax, 11.6, 5.8, 'Feeder'); T(ax, 14.15, 5.8, 'Load'); return f

@fig('EE361/sen_ex2')
def sen2():
    f, ax = cv(-.9, 16.6, -.4, 4.1, .56); y = 3; term(ax, (0, 0), (0, y)); x = .1
    for s, k in (('0.8', 0), ('$j5$', 1), ('4.01', 0), ('$j8.36$', 1)): (ind if k else res)(ax, (x, y), (x + 1.85, y), 1.1); T(ax, x + .92, 3.6, s); x += 1.85
    wire(ax, (x, y), (8.2, y)); wire(ax, (.1, 0), (8.2, 0)); ind(ax, (8.2, y), (8.2, 0), 2.2, 6, 1); ind(ax, (9.3, y), (9.3, 0), 2.2, 6, -1); x = 9.3
    for q in (8.69, 8.81): wire(ax, (q, .4), (q, 2.6))
    for s, k in (('0.003', 0), ('$j0.015$', 1)): (ind if k else res)(ax, (x, y), (x + 1.95, y), 1.1); T(ax, x + .98, 3.6, s); x += 1.95
    wire(ax, (x, y), (15.3, y), (15.3, 0), (9.3, 0)); ax.add_patch(Rectangle((14.8, .95), 1, 1.1, fc='white', ec=INK, lw=2.2, zorder=5)); T(ax, 15.3, 1.5, '$V_L$', BLUE); tip(ax, (13.8, 3), (14.6, 3), RED); T(ax, 14.2, 3.6, '$I_L$', RED); T(ax, 8.75, 3.6, '10 : 1'); T(ax, 7.6, 1.5, '$V_1$', BLUE); T(ax, 9.95, 1.5, '$V_2$', BLUE); T(ax, 0, 1.5, '$V_S$', BLUE); return f

@fig('EE361/sen_ex3')
def sen3():
    f, ax = cv(-1.1, 11.8, -.4, 3.9, .62); term(ax, (0, 0), (0, 2.6), (9.5, 2.6), (9.5, 0)); res(ax, (.1, 2.6), (2.6, 2.6), 1.2); ind(ax, (2.6, 2.6), (5, 2.6), 1.4); wire(ax, (5, 2.6), (9.4, 2.6)); wire(ax, (.1, 0), (9.4, 0))
    T(ax, 1.35, 3.25, '0.051'); T(ax, 3.8, 3.25, '$j0.149$'); tip(ax, (6.6, 2.6), (7.6, 2.6), RED, ms=24); T(ax, 7.1, 3.25, r'$I_L = 67.67\,\angle{-25.8^\circ}$', RED); T(ax, 0, 1.3, "$V'_S$", BLUE, fontsize=20); T(ax, 9.5, 1.3, r'$V_L = 133\,\angle 0^\circ$', BLUE); return f

@fig('EE361/3phase_ex')
def ex3():
    f, ax = cv(-1.1, 17.6, -2.9, 4.1, .58); y = 3
    wire(ax, (0, 1.9), (0, y), (.5, y)); ind(ax, (.5, y), (2.7, y), 1.4); wire(ax, (2.7, y), (15.6, y), (15.6, 2.3)); term(ax, (3.4, y)); source(ax, 0, 1.4, .5, 'ac'); wire(ax, (0, .9), (0, .3)); ground(ax, 0, .3); T(ax, 1.6, 3.65, '$jX_s$'); T(ax, .9, 1.4, "$E_s$", BLUE)
    for x in (4.1, 7.0, 10.6, 14.6): wire(ax, (x, y - .6), (x, y + .6), lw=4)
    for x in (8.62, 9.1): ax.add_patch(Circle((x, y), .42, fc='white' if x < 9 else 'none', ec=INK, lw=2.2, zorder=5))
    ax.plot([8.2, 9.52], [y, y], color='white', lw=3.4, zorder=4.5)
    T(ax, 5.55, 2.05, 'Cable\n$X_c = 1\\ \\Omega$', va='top', linespacing=1.5); T(ax, 8.85, 2.05, '3 MVA\n$\\Delta$ / Y\n10 kV / 0.4 kV\n$X_{eqv} = j\\,(10/3)\\ \\Omega$\nper-phase wye', va='top', linespacing=1.45); T(ax, 12.6, 2.05, 'Feeder\n$X_f = 1\\ \\mathrm{m}\\Omega$', va='top', linespacing=1.5)
    ax.add_patch(Rectangle((15.35, 1.0), .5, 1.3, fc='white', ec=INK, lw=2.2, zorder=4)); wire(ax, (15.6, 1), (15.6, .3)); ground(ax, 15.6, .3); T(ax, 16.1, 1.65, '3-ph\nload', ha='left'); brace(ax, (3.4, -.35), (-.7, -.35), .45); T(ax, 1.35, -1.25, 'Utility grid'); return f

from kit import *
from A16_h import *
from scipy.optimize import fsolve
from matplotlib.patches import FancyArrowPatch

# ---------- series-loaded resonant dc-dc converter: exact steady state (voltages / (V_d/2), currents / (V_d/2Z0), angle w0 t) ----------
def arc_(v0, i0, c): return lambda q: (c + (v0 - c) * np.cos(q) + i0 * np.sin(q), -(v0 - c) * np.sin(q) + i0 * np.cos(q))
def slr(M, g):
    """g = half period w0 T/2; returns [(length, device, v0, i0, centre)] of the first half period"""
    if g > 2 * np.pi: return [(np.pi, 'T+', -2 * M, 0, 1 - M), (np.pi, 'D+', 2, 0, 1 + M), (g - 2 * np.pi, 'None', 2 * M, 0, None)]
    if g < np.pi:                                     # above resonance: starts at i = 0, T+ then D-
        def F(u): vc, a = u; v1, i1 = arc_(-vc, 0, 1 - M)(a); v2, i2 = arc_(v1, i1, -1 - M)(g - a); return v2 - vc, i2
        vc, a = fsolve(F, (2, .7 * g)); v1, i1 = arc_(-vc, 0, 1 - M)(a); return [(a, 'T+', -vc, 0, 1 - M), (g - a, 'D-', v1, i1, -1 - M)]
    def F(u): v0, i0, a = u; v1, i1 = arc_(v0, i0, 1 - M)(a); v2, i2 = arc_(v1, 0, 1 + M)(g - a); return i1, v2 + v0, i2 + i0
    v0, i0, a = fsolve(F, (-1, 1.6, 2.2)); v1, _ = arc_(v0, i0, 1 - M)(a); return [(a, 'T+', v0, i0, 1 - M), (g - a, 'D+', v1, 0, 1 + M)]
def slr_wave(S, n=300):
    q, v, i, t0 = [], [], [], 0
    for s in (1, -1):
        for (L, _, v0, i0, c) in S:
            u = np.linspace(0, L, n); a, b = arc_(v0, i0, c)(u) if c is not None else (v0 + 0 * u, 0 * u); q.append(t0 + u); v.append(s * a); i.append(s * b); t0 += L
    return np.concatenate(q), np.concatenate(v), np.concatenate(i), t0

def mini(ax, x, y, vab, sg, w=3.7, h=2.5, ends=True):
    """equivalent circuit of one interval: v_AB = vab V_d/2, sign sg of i_L"""
    lw = 2; L = lambda *p: ax.plot(*zip(*p), color=INK, lw=lw, solid_capstyle='round')
    xl, xr, yt, ym = x, x + w, y + h, y + h / 2
    L((xl, ym + .1), (xl, yt), (xl + .75, yt)); t = np.linspace(np.pi, 0, 20)
    for k in range(3): ax.plot(xl + .95 + .4 * k + .2 * np.cos(t), yt + .2 * np.sin(t), color=INK, lw=lw)
    L((xl + 1.95, yt), (xl + 2.68, yt)); L((xl + 2.68, yt - .28), (xl + 2.68, yt + .28)); L((xl + 2.82, yt - .28), (xl + 2.82, yt + .28)); L((xl + 2.82, yt), (xr, yt), (xr, ym + .1)); L((xl, ym - .1), (xl, y), (xr, y), (xr, ym - .1))
    for q, s in ((xl, vab), (xr, sg)):
        L((q - .32, ym + .1 * s), (q + .32, ym + .1 * s)); L((q - .18, ym - .1 * s), (q + .18, ym - .1 * s)); o = .28 if q == xl else -.28
        lab(ax, q + o, ym + .72, '+' if s > 0 else MIN, BLUE); lab(ax, q + o, ym - .72, MIN if s > 0 else '+', BLUE)
    lab(ax, xl + .42, ym, r'$\frac{V_d}{2}$', BLUE, ha='left', fontsize=20); lab(ax, xr + .4, ym, '$V_o$', BLUE, ha='left'); lab(ax, xl + 1.15, yt + .55, '$L_r$'); lab(ax, xl + 2.75, yt + .62, '$C_r$'); lab(ax, x + 1.85, ym, r'$i_L$' + (' > 0' if sg > 0 else ' < 0'), RED, fontsize=15)
    r = .82; a0, a1 = (60, -60) if sg > 0 else (-60, 60); u = np.radians(np.linspace(a0, a1, 40)); px, py = x + 1.95 + 1.0 * np.cos(u), ym + r * np.sin(u); ax.plot(px, py, color=RED, lw=1.8); ax.annotate('', (px[-1], py[-1]), (px[-4], py[-4]), arrowprops=dict(arrowstyle='-|>', color=RED, lw=1.8, mutation_scale=15, shrinkA=0, shrinkB=0))
    if ends:
        for p, n, o in (((xl, yt), '$A$', (-.05, .42)), ((xr, yt), "$B'$", (.1, .42)), ((x + w / 2, y), '$B$', (0, -.42))): ax.plot(*p, 'o', mfc='white', mec=INK, ms=7, mew=1.8, zorder=5); lab(ax, p[0] + o[0], p[1] + o[1], n)

def slr_fig(M, g, marks, k=1.35):
    S = slr(M, g); q, v, i, P = slr_wave(S); f, ax = bare(13, 9.6, (-1.7, 19.6), (-8.9, 5.7)); W0 = 13.2; T2 = 2 * P; X = lambda u: 2 + u * W0 / T2; ky = 2.9 / max(v.max(), i.max())
    qq = np.concatenate([q, q + P]); ax.plot(X(qq), ky * np.tile(v, 2), color=BLUE); ax.plot(X(qq), ky * np.tile(i, 2), color=RED); tax(ax, 2, X(T2) + .9, 0, r'$\omega_0 t$')
    ax.plot([X(0)] * 2, [-4.4, 4.9], color=INK, lw=1.3); ax.plot([X(P)] * 2, [-4.4, 4.9], color=INK, lw=1.3); span(ax, X(0), X(P), 4.35, '1 cycle'); t0 = 0; mids = []; L = [s[0] for s in S] * 2; N = [s[1] for s in S]; N = N + [{'T+': 'T-', 'D+': 'D-', 'D-': 'D+', 'None': 'None'}[n] for n in N]
    for l, n in zip(L, N):
        a, b = X(t0), X(t0 + l); ax.plot([b, b], [-4.4, .0 if n != 'None' else 0], color=INK, lw=1.1); mids.append((a + b) / 2); s = n if n == 'None' else f'${n[0]}_{{{n[1]}}}$'
        if n == 'None': lab(ax, (a + b) / 2, -2.75, 'None', rotation=90, fontsize=15, bbox=dict(fc='white', ec='none', pad=0))
        else: ax.annotate('', (b, -4), (a, -4), arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=1.2, mutation_scale=11, shrinkA=0, shrinkB=0)); lab(ax, (a + b) / 2, -3.62, s, bbox=dict(fc='white', ec='none', pad=1))
        t0 += l
    vab = {'T+': 1, 'D+': 1, 'T-': -1, 'D-': -1}; use = [(m, n) for m, n in zip(mids, N) if n != 'None']; sgn = {'T+': 1, 'D-': 1, 'T-': -1, 'D+': -1}
    for k, (m, n) in enumerate(use): x = -1.1 + 5.25 * k; mini(ax, x, -8.3, vab[n], sgn[n]); ax.plot([m, x + 1.95], [-4.2, -4.85], color=GREY, lw=1.3)
    return f, ax, X, ky, S, (q, v, i, P)

@fig('EE464/series_resonant1')
def sr1():
    f, ax, X, ky, S, (q, v, i, P) = slr_fig(.5, np.pi / 1.25, None); a = S[0][0]; note(ax, '$v_c$', (X(P * .56), ky * np.interp(P * .56, q, v)), (X(P * .66), 3.3), BLUE); note(ax, '$i_L$', (X(a * .75), ky * np.interp(a * .75, q, i)), (X(a * .4), 3.2), RED)
    for u, n, dx, dy in ((0, r'$\omega_0t_0$', .75, -.75), (a, r'$\omega_0t_1$', -.55, -1.5), (P / 2, r'$\omega_0t_2$', .85, -.75)): ax.annotate(n, (X(u), 0), (X(u) + dx, dy), ha='center', va='center', arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.1, shrinkB=0), bbox=dict(fc='white', ec='none', pad=1))
    return f
@fig('EE464/series_resonant2')
def sr2():
    f, ax, X, ky, S, (q, v, i, P) = slr_fig(.5, np.pi / .8, None); a = S[0][0]; note(ax, '$v_c$', (X(P * .42), ky * np.interp(P * .42, q, v)), (X(P * .55), 2.6), BLUE); note(ax, '$i_L$', (X(a * .55), ky * np.interp(a * .55, q, i)), (X(a * .98), 3.3), RED)
    for u, n, dx, dy in ((0, r'$\omega_0t_0$', .8, 1.0), (a, r'$\omega_0t_1$', -.85, -1.2), (P / 2, r'$\omega_0t_2$', -.55, -2.6)): ax.annotate(n, (X(u), 0), (X(u) + dx, dy), ha='center', va='center', arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.1, shrinkB=0), bbox=dict(fc='white', ec='none', pad=1))
    return f
@fig('EE464/series_resonant3')
def sr3():
    M = .52; f, ax, X, ky, S, (q, v, i, P) = slr_fig(M, 2.35 * np.pi, None); note(ax, '$v_c$', (X(4.4), ky * np.interp(4.4, q, v)), (X(5.9), 2.75), BLUE); note(ax, '$i_L$', (X(2.45), ky * np.interp(2.45, q, i)), (X(3.6), .85), RED)
    for y, s in ((2, '$V_d$'), (2 * M, '$2V_o$')): ax.plot([X(0), X(2 * np.pi if y < 2 else np.pi)], [ky * y] * 2, color=GREY, lw=1.1, ls=(0, (4, 4)), zorder=0); lab(ax, X(0) - .15, ky * y, s, BLUE, ha='right')
    lab(ax, X(0) - .15, -ky * 2 * M, '$V_{c0}$\n$(=-2V_o)$', BLUE, ha='right')
    for u, n, dx, dy in ((0, r'$\omega_0t_0$', .5, -2.6), (np.pi, r'$\omega_0t_1$', -.55, -1.5), (2 * np.pi, r'$\omega_0t_2$', .95, 1.15), (2.35 * np.pi, r'$\omega_0t_3$', 1.35, .55)): ax.annotate(n, (X(u), 0), (X(u) + dx, dy), ha='center', va='center', fontsize=15, arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.1, shrinkB=0), bbox=dict(fc='white', ec='none', pad=.5))
    for u in (np.pi / 2, 1.5 * np.pi): lab(ax, X(u), -4.42, '180°', fontsize=14, bbox=dict(fc='white', ec='none', pad=1), zorder=5)
    return f

@fig('EE464/parallel_resonant')
def parallel():
    d = circ(19); vs = elm.Battery().endpoints((0, 0), (0, 10)); d += vs; T(d, (-1, 6), '+', BLUE); T(d, (-1, 5), '$V_s$', BLUE); W(d, (0, 10), (4.4, 10)); W(d, (0, 0), (4.4, 0))
    E(d, elm.Capacitor, (2.3, 10), (2.3, 4.4)); E(d, elm.Capacitor, (2.3, 4.4), (2.3, 0)); 
    for y in (7.2, 2.2): T(d, (1.2, y), r'$\dfrac{V_s}{2}$', BLUE); T(d, (1.7, y + 1.3), '+', BLUE)
    for y0, y1, n, m in ((6.2, 10, '$S_1$', '$D_1$'), (0, 3.8, '$S_2$', '$D_2$')): contact(d, (4.4, y0 + .6), (4.4, y1 - .6), n, (-.65, .35)); W(d, (4.4, y0), (4.4, y0 + .6)); W(d, (4.4, y1 - .6), (4.4, y1)); W(d, (4.4, y0 + .6), (6.4, y0 + .6)); W(d, (4.4, y1 - .6), (6.4, y1 - .6)); d += elm.Diode().endpoints((6.4, y0 + .6), (6.4, y1 - .6)); T(d, (6.9, (y0 + y1) / 2), m, ha='left'); dot(d, (4.4, y0 + .6), (4.4, y1 - .6))
    W(d, (4.4, 6.2), (4.4, 3.8)); hop(d, 2.3, 14.4, 4.4, [4.4, 12.4]); W(d, (4.4, 5.9), (6.6, 5.9)); E(d, elm.Inductor2, (6.6, 5.9), (8.8, 5.9), '$L_r$'); W(d, (8.8, 5.9), (12.4, 5.9)); E(d, elm.Capacitor, (10.2, 5.9), (10.2, 4.4)); T(d, (9.7, 5.15), '$C_r$', ha='right'); T(d, (5.4, 5.45), '+', BLUE); T(d, (6, 5.15), '$v_a$', BLUE); T(d, (10.75, 5.45), '+', BLUE); T(d, (11.4, 5.15), '$v_b$', BLUE); ihead(d, (10.8, 6.3), (11.9, 6.3), '$i_b$')
    W(d, (12.4, 4.4), (12.4, 4.4)); d += elm.Diode().endpoints((12.4, 5.9), (12.4, 10)); W(d, (12.4, 5.9), (12.4, 4.6)); d += elm.Diode().endpoints((12.4, 0), (12.4, 4.2)); d += elm.Diode().endpoints((14.4, 4.4), (14.4, 10)); d += elm.Diode().endpoints((14.4, 0), (14.4, 4.4))
    W(d, (12.4, 10), (14.4, 10)); E(d, elm.Inductor2, (14.4, 10), (17.4, 10), '$L_o$'); W(d, (17.4, 10), (20, 10)); W(d, (12.4, 0), (20, 0)); E(d, elm.Capacitor, (17.8, 10), (17.8, 0)); T(d, (17.3, 5), '$C_o$', ha='right'); d += elm.Resistor().endpoints((20, 10), (20, 0)); T(d, (19.5, 5), '$R_L$', ha='right'); T(d, (21, 6), '+', BLUE); T(d, (21, 5), '$V_o$', BLUE); T(d, (21, 4), MIN, BLUE); T(d, (15.1, 9.2), '+', BLUE); T(d, (15.2, 5), '$v_x$', BLUE); T(d, (15.1, .8), MIN, BLUE); ihead(d, (15.7, 9.5), (16.9, 9.5), '$I_o$', off=(0, -.5))
    dot(d, (2.3, 10), (2.3, 0), (2.3, 4.4), (4.4, 5.9), (10.2, 5.9), (10.2, 4.4), (12.4, 5.9), (14.4, 4.4), (14.4, 10), (14.4, 0), (17.8, 10), (17.8, 0)); return d

@fig('EE464/resonant_dc_link_converter')
def rdcl():
    d = circ(20); H = 4.6; vsrc(d, (0, 0), (0, H), '$V_s$'); E(d, elm.Resistor, (0, H), (3.4, H), '$R$'); E(d, elm.Inductor2, (3.4, H), (6.4, H), '$L_r$'); ihead(d, (4.4, H - .55), (5.5, H - .55), '$i_L$', off=(0, -.5)); W(d, (6.4, H), (13.8, H)); W(d, (0, 0), (13.8, 0)); E(d, elm.Capacitor, (7, H), (7, 0)); T(d, (6.5, H / 2), '$C_r$', ha='right'); W(d, (9, 0), (9, 1)); W(d, (9, H), (9, H - 1)); contact(d, (9, 1), (9, H - 1)); d += elm.Diode().endpoints((11.2, 0), (11.2, H)); isrc(d, (13.8, H), (13.8, 0), '$I_o$')
    T(d, (8.2, H - .8), '+', BLUE); T(d, (8.1, H / 2), '$v_C$', BLUE); T(d, (8.2, .8), MIN, BLUE); dot(d, *[(x, y) for x in (7, 9, 11.2) for y in (0, H)]); return d

@fig('EE464/3ph_resonant_dc_link_converter')
def rdcl3():
    d = circ(20); H = 8; vsrc(d, (0, 0), (0, H), "$V_d'$"); W(d, (0, H), (1, H)); E(d, elm.Inductor2, (1, H), (3.6, H), '$L_r$'); W(d, (3.6, H), (15.2, H)); W(d, (0, 0), (15.2, 0)); E(d, elm.Capacitor, (4, H), (4, 0)); T(d, (3.5, H / 2), '$C_r$', ha='right'); T(d, (5, H - .7), '+', BLUE); T(d, (5, H / 2), '$v_d$', BLUE); T(d, (5, .7), MIN, BLUE); dot(d, (4, H), (4, 0))
    ys = (4.7, 4, 3.3); xs = (6.8, 10.1, 13.4)
    for x, y, n in zip(xs, ys, 'ABC'):
        for yb, yt in ((y, H), (0, y)):
            m = 6.2 if yt == H else 1.7; W(d, (x, yt), (x, m + .6)); W(d, (x, m - .6), (x, yb)); arr(d, (x, m + .6), (x - .7, m - .55)); d += elm.Diode().endpoints((x + 1.8, m - .8), (x + 1.8, m + .8)); W(d, (x + 1.8, yb), (x + 1.8, m - .8)); W(d, (x + 1.8, m + .8), (x + 1.8, yt))
        hop(d, x, 17.2, y, [c for x2 in xs if x2 > x for c in (x2, x2 + 1.8)]); T(d, (17.6, y), f'${n}$'); dot(d, (x, y), (x + 1.8, y), (x, H), (x, 0), (x + 1.8, H), (x + 1.8, 0))
    return d

@fig('EE464/wireless_resonant')
def wpt():
    d = circ(14); d += elm.Battery().endpoints((-.4, 0), (-.4, 7)); T(d, (-1.2, 3.6), r'$V_\mathrm{dc}$', BLUE, ha='right'); T(d, (-.95, 4.3), '+', BLUE); T(d, (-.95, 2.7), MIN, BLUE); W(d, (-.4, 7), (5.4, 7)); W(d, (-.4, 0), (5.4, 0))
    A, B = 4.3, 2.7
    for x, a, b in ((2.2, '$S_1$', '$S_2$'), (5.4, '$S_3$', '$S_4$')): y = A if x < 3 else B; switch(d, (x, 5.7), 'mosfet', None, a, h=2.6); switch(d, (x, .85), 'mosfet', None, b, h=1.7); W(d, (x, 4.4), (x, 1.7))
    hop(d, 2.2, 7.6, A, [5.4]); ihead(d, (6.1, A + .4), (7.2, A + .4), '$i_P$'); E(d, elm.Capacitor, (7.2, A), (9, A)); T(d, (8.1, A + .8), '$C_p$'); W(d, (9, A), (10.4, A)); W(d, (5.4, B - .5), (10.4, B - .5)); d += elm.Inductor2(loops=4).endpoints((10.4, A), (10.4, B - .5)); d += elm.Inductor2(loops=4).endpoints((12.2, B - .5), (12.2, A)); T(d, (9.8, 3), '$L_p, R_p$', ha='right'); T(d, (12.8, 3), '$L_s, R_s$', ha='left')
    carc(d, (11.3, A + .15), .85, .75, 175, 5); T(d, (11.3, A + 1.35), '$M$'); W(d, (12.2, A), (14.2, A)); ihead(d, (12.9, A + .4), (13.9, A + .4), '$i_S$'); E(d, elm.Capacitor, (14.2, A), (16, A)); T(d, (15.1, A + .8), '$C_s$'); W(d, (16, A), (17.4, A)); hop(d, 12.2, 19.4, B - .5, [17.4])
    W(d, (17.4, 2.0), (17.4, A)); d += elm.Diode().endpoints((17.4, A), (17.4, 7)); d += elm.Diode().endpoints((17.4, 0), (17.4, 2.0)); d += elm.Diode().endpoints((19.4, A), (19.4, 7)); W(d, (19.4, A), (19.4, 2.0)); d += elm.Diode().endpoints((19.4, 0), (19.4, 2.0)); W(d, (17.4, 7), (24.6, 7)); W(d, (17.4, 0), (24.6, 0))
    E(d, elm.Capacitor, (21, 7), (21, 0)); T(d, (20.5, 3.5), '$C_f$', ha='right'); d += elm.Resistor().endpoints((24.6, 7), (24.6, 0)); T(d, (25.1, 3.5), '$R_o$', ha='left'); T(d, (22, 4.5), '+', BLUE); T(d, (22, 3.5), '$V_{cf}$', BLUE); T(d, (22, 2.5), MIN, BLUE); T(d, (23.6, 4.5), '+', BLUE); T(d, (23.6, 3.5), '$V_o$', BLUE); T(d, (23.6, 2.5), MIN, BLUE); ihead(d, (19.8, 7.4), (20.8, 7.4), r'$|i_S|$'); ihead(d, (22.6, 7.4), (23.7, 7.4), '$I_o$'); ihead(d, (21.35, 6.6), (21.35, 5.5), '$i_{cf}$', off=(.15, 0), ha='left')
    for p, n in (((1.75, A), 'A'), ((5.8, B - .05), 'B'), ((17.75, A - .05), 'C'), ((19.8, 2.2), 'D')): T(d, p, n)
    dot(d, (2.2, 7), (2.2, 0), (2.2, A), (5.4, B - .5), (17.4, A), (19.4, B - .5), (19.4, 7), (19.4, 0), (21, 7), (21, 0))
    bx(d, (3, -2.9), 6.6, 1, 'DSP controller'); bx(d, (3, -5), 6.6, 1, 'Wireless receiver'); bx(d, (21, -2.9), 7.4, 1, 'Wireless transmitter')
    for k, x in enumerate((.9, 2.3, 3.7, 5.1)): ihead(d, (x, -2.4), (x, -1.3), '', INK); T(d, (x, -.8), f'$S_{k + 1}$')
    ihead(d, (3, -4.5), (3, -3.4), '$V_o$', INK, off=(.3, 0), ha='left'); ihead(d, (20, -.05), (20, -2.4), '$V_o$', INK, off=(-.25, 0), ha='right'); ihead(d, (22, -.05), (22, -2.4), '$I_o$', INK, off=(.25, 0), ha='left'); return d

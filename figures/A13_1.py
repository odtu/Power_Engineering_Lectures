from A13_lib import *

@fig('EE464/3ph_thyristor', 'EE463/3ph_thyristor')
def thyristor_bridge():
    d = circuit(); X = (4.6, 6.6, 8.6); Y = (6, 4, 2); top, bot, xd = 8.4, -.4, 11.8
    W(d, (0, Y[2]), (0, Y[0])); W(d, (X[0], top), (xd, top)); W(d, (X[0], bot), (xd, bot)); C(d, 'I', (xd, top), (xd, bot), '$I_d$', off=.75, tc=RED)
    for k, (p, q) in enumerate((('$T_1$', '$T_4$'), ('$T_3$', '$T_6$'), ('$T_5$', '$T_2$'))):
        y = Y[k]; C(d, 'AC', (0, y), (2, y)); HOP(d, (2, y), (X[k], y), X[:k]); O(d, (2, y)); T(d, (2, y + .45), 'abc'[k], color=PHASE[k]); I(d, (3.3, y + .32), 'r', f'$i_{"abc"[k]}$', color=PHASE[k])
        C(d, 'SCR', (X[k], Y[0] + .25), (X[k], top), p, off=.5); C(d, 'SCR', (X[k], bot), (X[k], Y[2] - .25), q, off=.5); W(d, (X[k], Y[0] + .25), (X[k], Y[2] - .25)); N(d, (X[k], y), (X[k], top) if k == 2 else (X[k], y), (X[k], bot) if k == 2 else (X[k], y))
    O(d, (0, Y[1]), (X[1], top), (X[1], bot)); T(d, (-.4, Y[1]), '$n$'); T(d, (X[1], top + .45), '$P$'); T(d, (X[1], bot - .5), '$N$'); V(d, (10.5, 7.7), (10.5, .4), '$v_d$'); return d

def var_r(d, a, b):
    C(d, 'R', a, b); x, y = (a[0] + b[0]) / 2, a[1]; A(d, (x - .5, y - .55), (x + .5, y + .6), lw=1.6, z=.22); O(d, a, b)
@fig('EE464/linear_power_supply')
def linear_supply():
    d = circ(.41); y1, y0, m = 6.4, 1.2, 3.8
    W(d, (0, m), (2.6, m)); T(d, (1, m - .85), 'Line input\n1-ϕ or 3-ϕ', fs=15); BOX(d, 2.6, m - 1, 4.8, m + 1); WIND(d, 3.25, m - .7, m + .7, 1, 4); WIND(d, 4.15, m - .7, m + .7, -1, 4); CORE(d, 3.7, m - .6, m + .6); T(d, (3.7, m - 1.65), '60-Hz\ntransformer', fs=15)
    W(d, (4.8, m), (6, m)); W(d, (7.1, m + 1), (7.1, y1), (10.6, y1)); W(d, (7.1, m - 1), (7.1, y0), (20.6, y0)); BOX(d, 6, m - 1, 8.2, m + 1); C(d, 'D', (7.1, m - .8), (7.1, m + .8)); T(d, (6.9, y0 - .5), 'Rectifier', fs=15)
    C(d, 'C', (9.2, y1), (9.2, y0)); N(d, (9.2, y1), (9.2, y0)); T(d, (9.4, y0 - .75), 'Filter\ncapacitor', fs=15); V(d, (9.75, y1 - .55), (9.75, y0 + .5), '$v_d$', at=(9.9, m))
    W(d, (10.6, y1), (11.05, y1 - .8)); W(d, (10.85, y1 - .82), (12.15, y1 - .82), lw=4); A(d, (11.95, y1 - .8), (12.4, y1), z=.3); W(d, (12.38, y1), (20.6, y1)); W(d, (11.5, y1 - .82), (11.5, m + .8)); T(d, (10.95, y1 - 1.35), '$B$')
    var_r(d, (10.4, y1 + 1.3), (12.6, y1 + 1.3)); T(d, (10, y1 + 1.3), '$C$'); T(d, (13, y1 + 1.3), '$E$'); V(d, (9.5, y1 + 1.75), (13.5, y1 + 1.75)); T(d, (11.5, y1 + 2.45), r'$v_{CE}=v_d-V_o$', BLUE)
    BOX(d, 10.4, m - .8, 12.6, m + .8, 'Base\ncontrol', fs=15); BOX(d, 14, m - .8, 16.2, m + .8, 'Error\nampl.', fs=15); A(d, (14, m), (12.6, m))
    A(d, (17.4, y1), (17.4, m + .4), (16.2, m + .4)); N(d, (17.4, y1)); T(d, (16.8, m + .9), '$V_o$', BLUE); A(d, (17.4, m - 1.5), (17.4, m - .4), (16.2, m - .4)); T(d, (16.6, m - 1.3), '$V_{o,ref}$', BLUE)
    O(d, (18.5, y1), (18.5, y0)); I(d, (19.5, y1 + .4), 'r', '$I_o$'); V(d, (18.5, y1 - .55), (18.5, y0 + .5), '$V_o$'); C(d, 'R', (20.6, y1), (20.6, y0), 'Load', off=.5); T(d, (20.15, m), '$R$', ha='right')
    # input voltage range of the regulator
    ox, oy, k = 3.2, -7.2, 2.1; t = np.linspace(.15 * np.pi, 3.0 * np.pi, 700); s = np.abs(np.sin(t)); v = s.copy()
    for i in range(1, len(t)): v[i] = max(s[i], v[i - 1] * np.exp(-(t[i] - t[i - 1]) * .28))
    X = ox + (t - t[0]) * 1.65; up, lo = oy + 1.2 + 4 * v, oy + 1.2 + 3 * v; b = np.argmax(t > .55 * np.pi)
    POLY(d, [*zip(X, up), *zip(X[::-1], lo[::-1])], '#d5dfef'); W(d, *zip(X, up), color=BLUE); W(d, *zip(X, lo), color=BLUE)
    A(d, (ox, oy), (ox + 16.2, oy)); A(d, (ox, oy + .5), (ox, oy + 6)); W(d, (ox, oy), (ox, oy + .3)); [W(d, (ox - .2, oy + q), (ox + .2, oy + q + .14), lw=1.6) for q in (.26, .44)]
    T(d, (ox + 16.6, oy), '$t$'); T(d, (ox - .35, oy + 5.8), '$v_d(t)$', BLUE, 'right'); T(d, (ox - .35, oy), '0', ha='right'); vo = oy + 1.9; W(d, (ox, vo), (X[-1], vo), color=GREEN, lw=2.6); A(d, (ox + 13.6, vo - .95), (ox + 13.6, vo - .05), lw=1.4, z=.2); T(d, (ox + 14.1, vo - .75), '$V_o$', GREEN)
    j = np.argmin(np.where((t > 1.6 * np.pi / 1.2) & (t < 2.4 * np.pi), lo, 99)); j = min(range(b, len(t) // 2), key=lambda q: lo[q]); W(d, (X[j], lo[j]), (X[j] + .8, lo[j] - .1), lw=1.4); T(d, (X[j] + .95, lo[j] - .12), '$V_{d,min}$', BLUE, 'left')
    q = np.argmin(abs(X - (ox + 9))); A(d, (ox + 9.5, oy + 6), (X[q], (up[q] + lo[q]) / 2), lw=1.4, z=.2); T(d, (ox + 9.7, oy + 6.3), '$v_d$ range', BLUE); return d

def smps_box(d, x, y):
    """switching converter: switch, diode, inductor, capacitor in a box centred at x, y (4 x 3.8)"""
    BOX(d, x - 2, y - 1.9, x + 2, y + 1.9); O(d, (x - 1.35, y + 1.2), (x + 1.35, y + 1.2), r=.1); W(d, (x - 1.25, y + 1.2), (x - .55, y + 1.2)); A(d, (x - .55, y + 1.2), (x + .55, y + 1.65), z=.22); W(d, (x + .6, y + 1.2), (x + 1.25, y + 1.2))
    C(d, 'L', (x - .7, y + .25), (x + 1.3, y + .25)); C(d, 'D', (x - 1.35, y - 1.45), (x - 1.35, y + .35)); O(d, (x - 1.35, y - 1.45), (x - 1.35, y + .35), r=.1); C(d, 'C', (x + .3, y - .05), (x + .3, y - 1.55))
@fig('EE464/smps')
def smps():
    d = circ(.41); y, q = 7.4, 1
    A(d, (0, y), (1.9, y)); T(d, (.85, y + .8), 'ac\n60 Hz', fs=15); BOX(d, 1.9, y - .9, 3.8, y + .9, 'EMI\nfilter', fs=15); A(d, (3.8, y), (4.9, y)); BOX(d, 4.9, y - 1.3, 7.3, y + 1.3, 'Rectifier\n+\nFilter', fs=15); A(d, (7.3, y), (10.8, y)); T(d, (9, y + .75), 'dc\n(unregulated)', fs=15)
    smps_box(d, 12.8, y); T(d, (15.9, y - 2.35), 'HF\ntransformer', fs=15)
    for c, h in ((y, 1.2), (q, 1.1)):
        W(d, (14.8, c + h), (15.4, c + h)); W(d, (14.8, c - h), (15.4, c - h)); WIND(d, 15.4, c - h, c + h, 1); WIND(d, 16.4, c - h, c + h, -1); CORE(d, 15.9, c - .9 * h, c + .9 * h); W(d, (16.4, c + h), (17, c + h)); W(d, (16.4, c - h), (17, c - h))
    BOX(d, 17, y - 1.6, 19.4, y + 1.6, 'Rectifier\n+\nFilter', fs=15); A(d, (19.4, y), (24.6, y)); N(d, (23.4, y)); T(d, (23.3, y + .8), 'dc\nregulated', fs=15); T(d, (24.5, y - .5), '$V_o$', BLUE)
    BOX(d, 10.8, q - 1.5, 14.8, q + 1.5, 'Switch\nbase/gate drive\ncircuit', fs=15); BOX(d, 17, q - 1.5, 19.4, q + 1.5, 'PWM\ncontroller', fs=15); BOX(d, 20.3, q - 1.5, 22.5, q + 1.5, 'Error\namplifier', fs=15); A(d, (20.3, q), (19.4, q)); A(d, (12.8, q + 1.5), (12.8, y - 1.9))
    A(d, (23.4, y), (23.4, q + .6), (22.5, q + .6)); A(d, (23.4, q - 2), (23.4, q - .6), (22.5, q - .6)); T(d, (22.6, q - 2.35), '$V_{o,ref}$', BLUE); T(d, (15.9, q - 2.1), 'HF signal\ntransformer', fs=15)
    BOX(d, 10.2, 4.3, 21, 10.6, ls='--', color=GREY, lw=1.6); BOX(d, 10.2, -1.9, 24.2, 3.5, ls='--', color=GREY, lw=1.6); T(d, (15.1, 11), 'dc-dc conversion with isolation', fs=15); T(d, (16.2, 10.1), 'Isolation boundary', RED, 'left', fs=15); T(d, (17.2, -2.3), 'Feedback', fs=15)
    for a, b in ((8.8, 10.6), (3.0, 4.3), (4.3, 4.5)): W(d, (15.9, a), (15.9, b), color=RED, ls='--', lw=1.8)
    return d
@fig('EE464/smps_multiple')
def smps_multiple():
    d = circ(.41); y = 5.4; A(d, (.6, y), (4, y)); T(d, (2.2, y + .8), 'dc\n(unregulated)', fs=15); smps_box(d, 6, y); W(d, (8, y + 1.3), (8.8, y + 1.3)); W(d, (8, y - 1), (8.8, y - 1)); WIND(d, 8.8, y - 1, y + 1.3, 1); CORE(d, 9.3, -.7, 7)
    for c, n, t in ((6, '$V_{o1}$', '(regulated)'), (3, '$V_{o2}$', '(unregulated)'), (0, '$V_{o3}$', '(unregulated)')):
        WIND(d, 9.8, c - .8, c + .8, -1); W(d, (9.8, c + .8), (10.5, c + .8)); W(d, (9.8, c - .8), (10.5, c - .8)); BOX(d, 10.5, c - 1.1, 12.7, c + 1.1, 'Rect.\n+\nFilter', fs=15); A(d, (12.7, c), (16, c)); T(d, (17.5, c + .28), n, BLUE); T(d, (17.5, c - .32), t, fs=14)
    BOX(d, 7, 8.6, 11, 10, 'Feedback', fs=15); A(d, (14.2, 6), (14.2, 8.95), (11, 8.95)); N(d, (14.2, 6)); A(d, (12.2, 10.5), (12.2, 9.65), (11, 9.65)); T(d, (12.2, 10.85), '$V_{o1,ref}$', BLUE); A(d, (7, 9.3), (6, 9.3), (6, y + 1.9)); return d

def fly(kind):
    d = circuit(); h = 4.6; C(d, 'V', (0, 0), (0, h), '$V_g$', off=.75, side=-1, tc=BLUE); MOS(d, (1.4, h), (3.8, h), side=-1, diode=False); W(d, (0, h), (1.4, h)); T(d, (2.6, h + .5), '$Q_1$')
    e = 5.2 if kind == 1 else 6.6; W(d, (3.8, h), (5.2, h)); W(d, (0, 0), (5.2, 0))
    if kind == 1: C(d, 'L', (5.2, h), (5.2, 0), '$L$', off=.35, side=-1)
    else:
        WIND(d, 5.2, 0, h, 1, 4, 1.3); WIND(d, 6.6, 0, h, -1, 4, 1.3); CORE(d, 5.9, 1.3, h - 1.3); PD(d, (4.95, h - 1.05), (6.85, h - 1.05)); T(d, (5.9, h - .75), '1:1')
        if kind == 2: W(d, (5.2, h), (6.6, h)); W(d, (5.2, 0), (6.6, 0)); T(d, (4.7, h / 2), '$L$', ha='right')
        else: T(d, (4.1, h / 2 + .35), '$L_M$'); A(d, (3.6, h / 2 - .1), (4.7, h / 2 - .1), lw=1.6, z=.22)
    C(d, 'D', (e + 3, h), (e, h), '$D_1$', off=.6); W(d, (e + 3, h), (e + 6, h)); W(d, (e, 0), (e + 6, 0)); C(d, 'C', (e + 3.4, h), (e + 3.4, 0)); C(d, 'R', (e + 6, h), (e + 6, 0)); V(d, (e + 4.7, .5), (e + 4.7, h - .5), '$V$'); N(d, (e + 3.4, h), (e + 3.4, 0)); return d
@fig('EE464/flyback1')
def flyback1(): return fly(1)
@fig('EE464/flyback2')
def flyback2():
    d = fly(2); N(d, (5.2, 4.6), (5.2, 0), (6.6, 4.6), (6.6, 0)); return d
@fig('EE464/flyback3')
def flyback3(): return fly(3)
@fig('EE464/flyback4')
def flyback4():
    d = circuit(); h = 4.8; y = -2.2; C(d, 'V', (0, y), (0, h), '$V_g$', off=.75, side=-1, tc=BLUE); W(d, (0, h), (3.8, h)); WIND(d, 3.8, .4, h, 1, 4, .9); W(d, (3.8, .4), (3.8, 0)); MOS(d, (3.8, .2), (3.8, y), side=-1, diode=False); W(d, (3.8, y), (0, y)); T(d, (2.5, -.55), '$Q_1$', ha='right')
    WIND(d, 5.2, .4, h, -1, 4, .9); CORE(d, 4.5, 1.4, 3.8); PD(d, (3.5, 3.8), (5.5, 1.4)); T(d, (4.5, 4.35), '1:$n$'); T(d, (2.6, 2.95), '$L_M$'); A(d, (2.1, 2.5), (3.2, 2.5), lw=1.6, z=.22)
    C(d, 'D', (5.2, h), (8.4, h), '$D_1$', off=.65, side=-1); W(d, (8.4, h), (11.4, h)); W(d, (5.2, .4), (11.4, .4)); C(d, 'C', (8.7, h), (8.7, .4), '$C$', side=-1); C(d, 'R', (11.4, h), (11.4, .4)); N(d, (8.7, h), (8.7, .4)); V(d, (10.1, h - .5), (10.1, .9), '$V$'); return d

# transformers
DEP = (1.1, .75)
from A03_h import coilR
def coil_l(ax, x, w, ys, lead):
    """winding on the left limb; ys = where the turns start. The lead at ys[0] crosses the front, the other comes from behind"""
    p = ys[1] - ys[0]; lo, hi = coil3d(ax, x, w, min(ys[0], ys[-1] + p), max(ys[0], ys[-1] + p), len(ys), depth=DEP, lead=lead, reverse=p > 0)
    return (hi, lo) if p < 0 else (lo, hi)
def coil_r(ax, x, w, ys, lead):
    """winding on the right limb. ys falling: the UPPER lead runs over the side and the front, the lower one comes from behind;
    ys rising: the lower lead does. The two senses have opposite dots."""
    from kit import _tube
    p = ys[1] - ys[0]; y0, y1 = min(ys[0], ys[-1] + p), max(ys[0], ys[-1] + p); n = len(ys); q = (y1 - y0) / n
    if p > 0: lo, hi = coilR(ax, x, w, y0, y1, n, depth=DEP, lead=lead); return lo, hi
    coil3d(ax, x, w, y0, y1, n, depth=DEP, lead=0, reverse=True); X = x + w + DEP[0]; a, b = y0 + (n - 1) * q + .6 * q + DEP[1], y0 + .1 * q + DEP[1] - .3 * q
    _tube(ax, [(X, a), (X + lead, a)], ORANGE, 4, 2.06); _tube(ax, [(X + lead, b), (X - .3, b)], ORANGE, 4, 1.95); return (X + lead, a), (X + lead, b)
def core3d(ax): solid(ax, [(0, 0), (7.4, 0), (7.4, 6.6), (0, 6.6)], holes=[[(1.7, 1.4), (5.7, 1.4), (5.7, 5.2), (1.7, 5.2)]], depth=DEP)
@fig('EE464/transformer_core')
def transformer_core():
    f, ax = canvas(9.3, 4.3, (-5, 13.6), (-.3, 7.6)); core3d(ax); a, b = coil_l(ax, 0, 1.7, np.linspace(4.9, 2.6, 4), 3.6); c, e = coil_r(ax, 5.7, 1.7, np.linspace(5.25, 2.6, 4), 4.6)
    for q in (a, b, c, e): ax.plot(*q, 'o', mfc='white', mec=ORANGE, ms=8, mew=2, zorder=5)
    s = dict(ha='center', va='center'); ax.text(3.4, 3.5, '$N_1$', zorder=5, fontsize=20, **s); ax.text(4.75, 3.5, '$N_2$', zorder=5, fontsize=20, **s)
    for x, (y1, y0), n in ((a[0] + .3, (a[1], b[1]), 'v_1'), (c[0] - .3, (c[1], e[1]), 'v_2')): ax.text(x, y1 - .5, '+', color=BLUE, **s); ax.text(x, y0 + .45, '\u2212', color=BLUE, **s); ax.text(x, (y1 + y0) / 2, f'${n}$', color=BLUE, fontsize=20, **s)
    vec(ax, (-2.6, 5.35), (-1.2, 5.35), '$i_1$', RED, at=.5, off=(0, 16)); vec(ax, (9.4, 5.35), (10.8, 5.35), '$i_2$', RED, at=.5, off=(0, 16)); return f
@fig('EE464/transformer_full')
def transformer_full():
    d = circuit(); h = 4.4; C(d, 'R', (0, h), (2.2, h), '$r_1$'); C(d, 'L', (2.2, h), (4.6, h), '$L_1$'); W(d, (4.6, h), (8.4, h)); W(d, (0, 0), (8.4, 0)); C(d, 'R', (5, h), (5, 0), '$r_m$', side=-1, off=.45); C(d, 'L', (6.8, h), (6.8, 0), '$L_m$', side=-1, off=.25); N(d, (5, h), (5, 0), (6.8, h), (6.8, 0))
    WIND(d, 8.4, 0, h, 1, 6, .9); WIND(d, 9.8, 0, h, -1, 6, .9); CORE(d, 9.1, .9, 3.5); PD(d, (8.72, 3.75), (9.48, 3.75)); T(d, (8.4, h + .5), '$N_1$'); T(d, (9.8, h + .5), '$N_2$'); C(d, 'R', (9.8, h), (12.4, h), '$r_2$'); C(d, 'L', (12.4, h), (14.8, h), '$L_2$'); W(d, (9.8, 0), (14.8, 0)); O(d, (0, h), (0, 0), (14.8, h), (14.8, 0)); return d
@fig('EE464/transformer_simple')
def transformer_simple():
    d = circuit(); h = 5; W(d, (0, h), (4.4, h)); W(d, (0, 0), (4.4, 0)); C(d, 'L', (2.4, h), (2.4, 0), '$L_m$', side=-1, off=.25); N(d, (2.4, h), (2.4, 0)); WIND(d, 4.4, 0, h, 1, 5, .9); WIND(d, 5.8, 0, h, -1, 5, .9); CORE(d, 5.1, 1, 4); PD(d, (4.72, 4.3), (5.48, 4.3)); T(d, (4.4, h + .5), '$N_1$'); T(d, (5.8, h + .5), '$N_2$')
    W(d, (5.8, h), (9.6, h)); W(d, (5.8, 0), (9.6, 0)); V(d, (.1, h - .5), (.1, .5), '$v_1$'); V(d, (9.5, h - .5), (9.5, .5), '$v_2$'); I(d, (2.4, h + .4), 'r', '$i_1$'); I(d, (7.6, h + .4), 'r', '$i_2$'); O(d, (0, h), (0, 0), (9.6, h), (9.6, 0)); return d
@fig('EE464/flyback_schematic')
def flyback_schematic():
    f, ax = canvas(9.8, 4.65, (-7, 16), (-2.4, 7.6)); core3d(ax); a, b = coil_l(ax, 0, 1.7, np.linspace(4.7, 2.6, 4), 1.2); c, e = coil_r(ax, 5.7, 1.7, np.linspace(2.2, 4.3, 4), 2)
    d = schemdraw.Drawing(canvas=ax, show=False); d.config(unit=2.6, fontsize=FS, lw=2.2, color=INK, font='Calibri', mathfont='cm')
    W(d, a, (-5.6, a[1]), (-5.6, 3.4)); C(d, 'V', (-5.6, -.4), (-5.6, 3.4), '$V_s$', off=.85, side=-1, tc=BLUE); W(d, b, (-3, b[1]), (-3, 1.4)); SW(d, (-3, 1.6), (-3, -.4)); W(d, (-3, -.4), (-3, -1.6), (-5.6, -1.6), (-5.6, -.4))
    yt, yb = e[1], c[1]; C(d, 'D', (e[0], yt), (11.4, yt)); W(d, (11.4, yt), (13.6, yt)); W(d, c, (13.6, yb)); C(d, 'C', (11.8, yt), (11.8, yb)); C(d, 'R', (13.6, yt), (13.6, yb)); N(d, (11.8, yt), (11.8, yb)); V(d, (14.5, yt - .2), (14.5, yb + .2), '$V_o$'); d.draw(show=False); ax.set_xlim(-7, 16); ax.set_ylim(-2.4, 7.6); ax.set_aspect('equal'); ax.axis('off'); return f

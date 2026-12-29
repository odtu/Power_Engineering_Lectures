"""EE463/04 single-phase diode rectifiers: circuits."""
from A10_kit import *

def half_wave(kind):
    """source, diode, (inductor,) load; the letters of the load: R, RL or E"""
    d = circuit(); x1, h = 8.4 if kind != 'R' else 7, 3.6; m = h / 2; xd = 2.9 if kind != 'R' else 3.3
    W(d, (0, 0), (0, h), (.8, h)); D(d, (.6, h), (2.6, h)); W(d, (0, 0), (x1, 0)); ac(d, (0, m)); T(d, (-1.0, m), '$v_s$', BLUE, 'right'); T(d, (-.85, m + .75), '+', BLUE); T(d, (-.85, m - .75), '\u2212', BLUE)
    polx(d, (1.6, h + .5), 1.5, '', BLUE); T(d, (1.6, h + 1.0), r'$v_{\mathrm{diode}}$', BLUE); pol(d, (xd, m), 2.6, '$v_d$')
    if kind != 'R': L(d, (3.4, h), (6.2, h)); polx(d, (4.8, h + .5), 2, '', BLUE); T(d, (4.8, h + .85), '$v_L$', BLUE); T(d, (4.8, h - .5), '$L$')
    else: W(d, (2.5, h), (6, h))
    W(d, (2.5, h), (3.5, h)); W(d, (6, h), (x1, h)); a = 6.5 if kind != 'R' else 4.5; AR(d, (a, h + .4), (a + 1.3, h + .4), color=RED); T(d, (a + .65, h + .85), '$i$', RED)
    if kind == 'E': bat(d, (x1, h), (x1, 0), w=.6); T(d, (x1 + .85, m), '$E_d$', BLUE, 'left'); T(d, (x1 + .6, m + .8), '+', BLUE); T(d, (x1 + .6, m - .8), '\u2212', BLUE)
    else:
        R(d, (x1, h), (x1, 0))
        if kind == 'R': T(d, (x1 + .5, m), '$R$', ha='left')
        else: T(d, (x1 - .45, m), '$R$', ha='right'); pol(d, (x1 + .7, m), 2, '$v_R$')
    return d
@fig('EE463/one_diode_R')
def one_r(): return half_wave('R')
@fig('EE463/one_diode_RL')
def one_rl(): return half_wave('RL')
@fig('EE463/one_diode_Ea')
def one_e(): return half_wave('E')

def bridge(d, h=7.2, xs=(3.4, 5.2), ya=4.3, yb=2.3, xsrc=0, names=('$D_1$', '$D_3$', '$D_4$', '$D_2$'), Ls=True, right=8.6, nodes=False):
    """single-phase bridge: D1 D3 on top, D4 D2 below; the source is on the left. Rails end at x = right."""
    a, b = xs; W(d, (a, h), (right, h)); W(d, (a, 0), (right, 0))
    for x, y in ((a, ya), (b, yb)): D(d, (x, h - 2.4), (x, h - .4)); W(d, (x, h - .5), (x, h)); D(d, (x, .4), (x, 2)); W(d, (x, 0), (x, .5)); W(d, (x, 1.9), (x, h - 2.3))
    hopx(d, (xsrc, yb), (b, yb), [a]); W(d, (xsrc, yb), (xsrc, ya), (xsrc + .5, ya)); m = (ya + yb) / 2; ac(d, (xsrc, m)); T(d, (xsrc - .75, m), '$v_s$', BLUE, 'right'); T(d, (xsrc - .55, m + .7), '+', BLUE); T(d, (xsrc - .55, m - .7), '\u2212', BLUE)
    if Ls: L(d, (xsrc + .4, ya), (a - .4, ya)); W(d, (a - .5, ya), (a, ya)); T(d, ((xsrc + a) / 2, ya + .55), '$L_s$')
    else: W(d, (xsrc, ya), (a, ya))
    c = (xsrc + a) / 2; AR(d, (c - .6, ya - .35), (c + .6, ya - .35), color=RED); T(d, (c, ya - .75), '$i_s$', RED); dot(d, (b, h), (b, 0)); (odot if nodes else dot)(d, (a, ya), (b, yb))
    for s, x, y in zip(names, (a, b, a, b), (h - 1.4, h - 1.4, 1.2, 1.2)):
        if s: T(d, (x - .45, y), s, ha='right')
    if nodes: T(d, (a + .35, ya), '$A$', ha='left'); T(d, (b + .35, yb), '$B$', ha='left')

@fig('EE463/single_phase_diode')
def spd_bridge():
    d = circuit(); bridge(d, names=('', '', '', ''), right=8.2); W(d, (8.2, 7.2), (8.2, 7.2)); AR(d, (8, 7.2), (11.2, 7.2)); AR(d, (8, 0), (11.2, 0)); C(d, (8, 7.2), (8, 0)); dot(d, (8, 7.2), (8, 0)); odot(d, (2.8, 4.3), (2.8, 2.3)); T(d, (7.45, 3.6), '$C_d$', ha='right')
    AR(d, (6, 7.6), (7.3, 7.6), color=RED); T(d, (6.65, 8.05), '$i_d$', RED); AR(d, (9, 7.6), (10.3, 7.6), color=RED); T(d, (9.65, 8.05), r'$i_{\mathrm{load}}$', RED); pol(d, (10, 3.6), 5.8, '$v_d$')
    W(d, (-.8, 1.9), (-.65, 1.5), (.95, 1.5), (1.1, 1.25), (1.25, 1.5), (2.75, 1.5), (2.9, 1.9), lw=1.6); T(d, (1.0, .65), 'Model of the\nutility supply'); return d

@fig('EE463/bridge_rectifier_id')
def bridge_id():
    d = circuit(); bridge(d, Ls=False, right=9); W(d, (9, 7.2), (9, 0)); isrc(d, (9, 3.6)); T(d, (9.75, 3.6), '$i_d$', RED, 'left'); pol(d, (7.3, 3.6), 5.8, '$v_d$'); odot(d, (6.2, 7.2), (6.2, 0)); T(d, (6.2, 7.65), '$P$'); T(d, (6.2, -.45), '$N$'); return d
@fig('EE463/bridge_rectifier_Ls')
def bridge_ls():
    d = circuit(); bridge(d, right=9); W(d, (9, 7.2), (9, 0)); isrc(d, (9, 3.6)); T(d, (9.75, 3.6), '$I_d$', RED, 'left'); pol(d, (7.3, 3.6), 5.8, '$v_d$'); return d
@fig('EE463/rectifier_Vdc')
def bridge_vdc():
    d = circuit(); bridge(d, right=9, nodes=True); bat(d, (9, 7.2), (9, 0), w=.55); pol(d, (8.2, 3.6), 1.8, ''); T(d, (8.05, 3.6), '$V_d$', BLUE, 'right'); AR(d, (6.4, 7.6), (7.7, 7.6), color=RED); T(d, (7.05, 8.05), '$i_d$', RED); return d

@fig('EE463/redrawn_single_phase_rectifier')
def redrawn():
    d = circuit(); y = (6.4, 3.9, 2.6, .2); x2, x1, xr = 1.9, 3.8, 7.4                      # heights of D1 D3 D4 D2
    W(d, (0, y[0]), (5, y[0])); W(d, (0, y[0]), (0, y[1])); W(d, (0, y[1]), (5, y[1])); ac(d, (0, 5.15)); T(d, (-.75, 5.15), '$v_s$', BLUE, 'right'); T(d, (-.55, 5.85), '+', BLUE); T(d, (-.55, 4.45), '\u2212', BLUE)
    for k, (n, x) in enumerate(zip(('$D_1$', '$D_3$', '$D_4$', '$D_2$'), (x1, x2, x1, x2))):
        if k < 2: D(d, (4.6, y[k]), (6.6, y[k])); W(d, (6.5, y[k]), (xr, y[k]))
        else: D(d, (6.6, y[k]), (4.6, y[k])); W(d, (6.5, y[k]), (xr, y[k])); W(d, (4.7, y[k]), (x, y[k]))
        T(d, (5.6, y[k] - .72), n)
    hopy(d, (x1, y[0]), (x1, y[2]), [y[1]]); W(d, (x2, y[1]), (x2, y[3])); W(d, (xr, y[0]), (xr, y[1])); W(d, (xr, y[2]), (xr, y[3])); dot(d, (x1, y[0]), (x2, y[1]), (xr, 5.15), (xr, 1.4))
    W(d, (xr, 5.15), (10.2, 5.15)); W(d, (xr, 1.4), (10.2, 1.4)); odot(d, (8.8, 5.15), (8.8, 1.4)); T(d, (8.8, 5.6), '$P$'); T(d, (8.8, .95), '$N$'); pol(d, (8.8, 3.27), 2.6, '$v_d$'); AR(d, (9.5, 4.75), (10.8, 4.75), color=RED); T(d, (10.15, 4.3), '$i_d$', RED); AR(d, (10.8, 1.8), (9.5, 1.8), color=RED); T(d, (10.15, 2.2), '$i_d$', RED)
    AR(d, (1.1, 6.8), (2.4, 6.8), color=RED); T(d, (1.75, 7.25), '$i_s$', RED); return d

@fig('EE463/single_phase_commutation')
def commutation():
    d = circuit(); h = 4; m = 2; W(d, (0, 0), (0, h), (.6, h)); L(d, (.4, h), (3.2, h)); W(d, (3.1, h), (4.3, h)); D(d, (4.1, h), (6.1, h)); W(d, (6, h), (9, h), (9, 0), (0, 0)); D(d, (6.3, 0), (6.3, h)); dot(d, (6.3, 0), (6.3, h)); ac(d, (0, m)); isrc(d, (9, m))
    T(d, (-.75, m), '$v_s$', BLUE, 'right'); T(d, (-.55, m + .8), '+', BLUE); T(d, (-.55, m - .8), '\u2212', BLUE); polx(d, (1.8, h + .45), 2, '', BLUE); T(d, (1.8, h + .85), '$v_L$', BLUE); T(d, (1.8, h - .5), '$L_s$'); AR(d, (3, h - .4), (4.2, h - .4), color=RED); T(d, (3.6, h - .85), '$i_s$', RED)
    T(d, (5.1, h + .65), '$D_1$'); T(d, (5.8, m), '$D_2$', ha='right'); pol(d, (7.4, m), 2.8, '$v_d$'); T(d, (9.75, m), '$I_d$', RED, 'left'); return d

@fig('EE463/rectct2')
def centre_tap():
    d = circuit(); P = px(28); t = np.linspace(0, 1, 200)
    W(d, P(0, 82), P(120, 82), color=GREY, lw=1.2, ls=DOT); W(d, *[P(6 + 114 * k, 82 - 38 * np.sin(2 * np.pi * 1.58 * k)) for k in t], color=BLUE, lw=2.6)
    x0, y0 = P(172, 82); w = dict(p1=(x0 - .62, y0 + 1.1), p2=(x0 - .62, y0 - 1.1), s1=(x0 + .62, y0 + 1.1), s2=(x0 + .62, y0 - 1.1)); xs = x0 + .62; Lv(d, x0 - .62, y0 - 1.1, y0 + 1.1, 1, 5); Lv(d, xs, y0 - 1.1, y0 + 1.1, -1, 4)
    for k in (-.08, .08): W(d, (x0 + k, y0 - 1.1), (x0 + k, y0 + 1.1))
    W(d, w['p1'], P(128, 82 - 1.1 * 28)); W(d, w['p2'], P(128, 82 + 1.1 * 28)); yt, yb = P(0, 19)[1], P(0, 145)[1]; xo = P(303, 0)[0]
    W(d, w['s1'], (xs, yt), (P(240, 0)[0], yt)); W(d, w['s2'], (xs, yb), (P(240, 0)[0], yb)); D(d, (P(225, 0)[0], yt), (P(280, 0)[0], yt), True); D(d, (P(225, 0)[0], yb), (P(280, 0)[0], yb), True); W(d, (P(275, 0)[0], yt), (xo, yt), (xo, yb), (P(275, 0)[0], yb))
    W(d, (xs, y0), P(228, 82), P(228, 106)); d.add(elm.Ground().at(P(228, 106))); dot(d, (xs, y0), (xo, y0)); W(d, (xo, y0), P(362, 82)); dot(d, P(329, 82))
    C(d, P(329, 82), P(329, 145)); R(d, P(362, 82), P(362, 145)); d.add(elm.Ground().at(P(329, 145))); d.add(elm.Ground().at(P(362, 145)))
    X, Y = (lambda a: 385 + 11.5 * a), (lambda v: 92 - 50 * v); a = np.linspace(0, 4 * np.pi, 1600); rc = 9.0; v = np.zeros(1600); v[0] = .8
    for k in range(1, 1600): v[k] = max(abs(np.sin(a[k])), v[k - 1] * np.exp(-(a[k] - a[k - 1]) / rc))
    v[0] = v[1]; W(d, P(380, 92), P(X(4.1 * np.pi), 92), color=GREY, lw=1.2, ls=DOT); W(d, *[P(X(k), Y(abs(np.sin(k)))) for k in a[::8]], color=GREY, lw=1.8, ls=DASH); q = a > .9; W(d, *[P(X(k), Y(j)) for k, j in zip(a[q][::6], v[q][::6])], color=BLUE, lw=2.8); return d

@fig('EE463/voltage_doubler')
def doubler():
    d = circuit(); P = px(72); L_, Tp, R_, Bt = P(222, 288), P(367, 143), P(511, 288), P(365, 433); yt, yb = P(0, 67)[1], P(0, 505)[1]
    for a, b in ((L_, Tp), (R_, Tp), (Bt, L_), (Bt, R_)): D(d, a, b)
    W(d, P(72, 288), L_); W(d, Tp, (Tp[0], yt)); W(d, Bt, (Bt[0], yb)); AR(d, (Tp[0], yt), P(1112, 67)); AR(d, (Bt[0], yb), P(1112, 505)); W(d, R_, P(708, 288)); W(d, P(808, 285), P(973, 285)); C(d, P(973, 67), P(973, 285)); C(d, P(973, 285), P(973, 505))
    hopy(d, P(609, 288), P(609, 580), [yb]); W(d, P(609, 580), P(72, 580)); W(d, P(708, 288), P(814, 272), lw=3.2); dot(d, L_, Tp, R_, Bt, P(609, 288), P(973, 67), P(973, 285), P(973, 505), P(708, 288), P(808, 285), P(786, 222))
    t = np.radians(np.linspace(50, -45, 20)); c = P(690, 288); r = 1.05; q = [(c[0] + r * np.cos(k), c[1] + r * np.sin(k)) for k in t]; W(d, *q, lw=1.6); head(d, q[1], q[0], z=.24); head(d, q[-2], q[-1], z=.24)
    T(d, P(790, 172), '230 V\nposition'); T(d, P(836, 336), '115 V\nposition'); T(d, P(334, 240), '$D_1$'); T(d, P(338, 338), '$D_2$'); T(d, P(1003, 176), '$C_1$', ha='left'); T(d, P(1003, 395), '$C_2$', ha='left')
    for y, s in ((100, '+'), (256, '\u2212'), (315, '+'), (476, '\u2212')): T(d, P(944, y), s, BLUE)
    pol(d, P(1095, 286), 4.7, '$v_d$'); AR(d, P(118, 392), P(118, 294), lw=1.6, color=BLUE); AR(d, P(118, 476), P(118, 574), lw=1.6, color=BLUE); T(d, P(118, 434), '115 V / 230 V\nac input', BLUE); return d

@fig('EE463/line_voltage_distortion')
def pcc():
    d = circuit(); P = px(58); xs, xp, xa, xb, xc, xr = [P(k, 0)[0] for k in (92, 220, 449, 537, 672, 804)]; yt, ya, yb, y0 = [P(0, k)[1] for k in (51, 176, 292, 415)]
    W(d, (xs, yb), (xs, ya), (xs + .3, ya)); L(d, (xs + .2, ya), (xp - .1, ya), r=.18); W(d, (xp - .2, ya), (xp + .3, ya)); L(d, (xp + .1, ya), P(325, 176), r=.18); R(d, P(320, 176), P(430, 176)); W(d, P(425, 176), (xa, ya)); hopx(d, (xs, yb), (xb, yb), [xa]); ac(d, (xs, (ya + yb) / 2))
    W(d, (xa, yt), (xr, yt)); W(d, (xa, y0), (xr, y0)); xo = P(140, 0)[0]; oy = P(0, 376)[1]
    for x, y in ((xa, ya), (xb, yb)): D(d, (x, yt - 1.9), (x, yt - .4)); W(d, (x, yt - .5), (x, yt)); D(d, (x, y0 + .35), (x, y0 + 1.7)); W(d, (x, y0), (x, y0 + .45)); W(d, (x, y0 + 1.6), (x, yt - 1.8))
    W(d, (xp, ya), P(140, 262)); hopy(d, P(140, 262), (xo, oy), [yb]); W(d, (xp, yb), (xp, oy)); B(d, P(76, 376), P(288, 454), 'Other equipment'); C(d, (xc, yt), (xc, y0)); R(d, (xr, yt), (xr, y0)); dot(d, (xp, ya), (xp, yb), (xa, ya), (xb, yb), (xb, yt), (xb, y0), (xc, yt), (xc, y0))
    m = (ya + yb) / 2; T(d, (xs - .7, m), '$v_s$', BLUE, 'right'); T(d, (xs - .5, m + .75), '+', BLUE); T(d, (xs - .5, m - .75), '\u2212', BLUE); pol(d, (xp, m), 1.35, ''); T(d, (xp + .08, m), r'$v_{\mathrm{PCC}}$', BLUE); T(d, P(156, 142), '$L_{s1}$'); T(d, P(284, 142), '$L_{s2}$'); T(d, P(378, 142), '$R_s$')
    AR(d, P(312, 202), P(364, 202), color=RED); T(d, P(338, 226), '$i_s$', RED); T(d, P(646, 233), '$C_d$', ha='right'); pol(d, P(738, 233), 5.3, '$v_d$'); T(d, P(828, 233), r'$R_{\mathrm{load}}$', ha='left'); AR(d, P(582, 28), P(634, 28), color=RED); T(d, P(608, 4), '$i_d$', RED); return d

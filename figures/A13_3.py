from A13_lib import *

@fig('EE464/practical_forward')
def practical_forward():
    d = circ(.45); h = 4.4; y = -2.6; W(d, (0, h), (5.4, h)); WIND(d, 3, .4, h, 1, 5, .5); WIND(d, 5.4, .4, h, 1, 5, .5); WIND(d, 7, .4, h, -1, 5, .5); CORE(d, 6.2, 1, 3.8); PD(d, (2.65, 3.85), (5.05, .95), (7.35, 3.85)); T(d, (2.65, 2.4), '$N_1$', ha='right'); T(d, (5.05, 2.4), '$N_3$', ha='right'); T(d, (7.4, 1.4), '$N_2$', ha='left')
    SW(d, (3, .4), (3, y), side=-1); C(d, 'D', (5.4, y), (5.4, .4), '$D_3$', off=.5); W(d, (0, y), (5.4, y)); N(d, (3, h), (3, y)); V(d, (.1, h - .5), (.1, y + .5), '$V_d$'); buck_out(d, 7, h, .4); return d

@fig('EE464/practical_forward_Lm')
def practical_forward_lm():
    d = circ(.43); h = 4.4; y = -2.8; b = .2; W(d, (0, h), (6.2, h)); W(d, (2.4, h), (2.4, 5.8), (8.2, 5.8), (8.2, h)); A(d, (6.4, 6.2), (5.2, 6.2), color=RED); T(d, (6.8, 6.25), '$i_3$', RED); I(d, (4.9, h + .4), 'r', '$i_1$')
    C(d, 'L', (3.9, h), (3.9, b), '$L_m$', off=.25, side=-1); I(d, (3.35, .95), 'd', '$i_m$', side=-1, ln=.9); W(d, (3.9, b), (6.2, b)); WIND(d, 6.2, b, h, 1, 5, .6); WIND(d, 8.2, b, h, 1, 5, .6); WIND(d, 9.9, b, h, -1, 5, .6); CORE(d, 7.15, 1, 3.6); CORE(d, 9.2, 1, 3.6)
    PD(d, (5.9, 3.75), (7.85, .85), (10.25, 3.75)); T(d, (6.45, .3), '$N_1$', ha='left'); T(d, (8.45, .3), '$N_3$', ha='left'); T(d, (10.2, .7), '$N_2$', ha='left'); V(d, (5.05, 3.6), (5.05, .8), '$v_1$')
    W(d, (3.9, b), (2.4, b)); SW(d, (2.4, b), (2.4, y)); I(d, (1.85, -.35), 'd', '$i_{sw}$', side=-1, ln=.8); V(d, (3.5, -.45), (3.5, y + .5), '$v_{sw}$'); W(d, (0, y), (8.2, y)); C(d, 'D', (8.2, y), (8.2, b), '$D_3$', off=.5); N(d, (2.4, h), (3.9, h), (3.9, b), (2.4, y)); V(d, (.1, h - .5), (.1, y + .5), '$V_d$')
    BOX(d, 5.5, -.5, 11.2, 5.1, ls='--', color=GREY, lw=1.6); T(d, (11.4, -.75), 'Ideal', ha='left'); W(d, (9.9, h), (11.5, h)); W(d, (9.9, b), (11.5, b)); I(d, (12.0, h - .45), 'r', '$i_2$', side=-1, ln=.9); a = buck_out(d, 11.5, h, b); V(d, (a - .95, h - .6), (a - .95, b + .5), '$v_{oi}$'); return d

def hart(d, mode='all'):
    """forward converter with the reset winding on top of the primary (all dots at the upper ends)"""
    h, m, b, y, S = 7.4, 3.6, 0, -3.6, dict(color=RED, lw=3.4); sc = lambda on: RED if on else INK
    on, off = mode == 'on', mode == 'off'; xs, x3, xm, xt = 0, 1.7, 4, 7
    C(d, 'V', (xs, -1.8), (xs, 1.8), '$V_s$', off=.75, side=-1, tc=BLUE); W(d, (xs, 1.8), (xs, m)); W(d, (xs, -1.8), (xs, y), (2.6 if on else 3, y))
    if mode != 'on': HOP(d, (xs, m), (xt, m), [x3]); W(d, (x3, y), (x3, h)); N(d, (x3, y))
    else: W(d, (xs, m), (xt, m))
    if mode == 'all': C(d, 'D', (x3, h), (xt - 1.6, h), '$D_3$', off=.6); W(d, (xt - 1.6, h), (xt, h)); T(d, (2.2, h - .55), '+', BLUE); T(d, (3.25, h - .62), '$v_{D_3}$', BLUE); T(d, (4.3, h - .55), '\u2212', BLUE); I(d, (5.6, h + .4), 'r', '$i_3$'); I(d, (.9, m + .4), 'r', '$i_s$')
    if off: W(d, (x3, h), (xt, h))
    if on: O(d, (xt - 2.2, h)); W(d, (xt - 2.08, h), (xt, h))
    WIND(d, xt, m, h, 1, 6, .4, sc(off)); WIND(d, xt, b, m, 1, 6, .4, sc(mode != 'all')); PD(d, (xt + .55, h - .45), (xt + .55, m - .45)); T(d, (xt + .85, h - .5), '$N_3$', ha='left'); T(d, (xt + .85, m - .5), '$N_1$', ha='left')
    C(d, 'L', (xm, m), (xm, b), '' if mode != 'all' else '$L_m$', off=.25, side=-1, color=sc(mode != 'all')); W(d, (3, b), (xt, b)); N(d, (xm, m), (xm, b), (xt, m))
    if mode == 'all':
        I(d, (xm + .6, 1.8), 'd', '$i_{L_m}$'); V(d, (xt - .6, h - .6), (xt - .6, m + .7), '$v_3$'); V(d, (xt - .6, m - .6), (xt - .6, .6), '$v_1$'); I(d, (xt + .75, 1.5), 'd', '$i_1$'); SW(d, (3, b), (3, y)); V(d, (4, -.8), (4, -2.9), r'$v_{SW}$')
    if on:
        W(d, (3, b), (2.6, b), (2.6, y)); I(d, (xm - .5, 1.8), 'd', '$i_{L_m}$', side=-1); T(d, (xt - .6, m - .6), '+', BLUE); T(d, (xt - .32, 1.8), '$v_1=V_s$', BLUE, 'right', fs=16); T(d, (xt - .6, .6), '\u2212', BLUE); I(d, (xt + .75, 1.5), 'd', '$i_1$')
        W(d, (xs, 1), (xs, m), (xt, m), **S); W(d, (xt, b), (2.6, b), (2.6, y), (xs, y), (xs, -.9), **S)
    if off:
        O(d, (3, -1), (3, -2.6)); W(d, (3, b), (3, -.88)); W(d, (3, -2.72), (3, y)); W(d, (xm, b), (xt, b), **S); W(d, (xm, m), (xt, m), **S); W(d, (xs, .5), (xs, m), (x3 - .2, m), **S); W(d, (x3 + .2, m), (xm, m), **S); W(d, (xs, -.5), (xs, y), (x3, y), (x3, h), (xt, h), **S)
        A(d, (xm + .75, 1.9), (xm + .75, .7), (xt - .75, .7), (xt - .75, 1.5), color=RED); T(d, (xm + 1.25, 1.55), '$i_{L_m}$', RED); I(d, (3.8, h + .4), 'r', '$i_3$'); A(d, (3.6, m + .45), (2.6, m + .45), color=RED); T(d, (3.95, m + .5), '$i_3$', RED)
    # secondary
    x, q = 10.4, 5.2; e = 1.2; WIND(d, x, e, q, 1 if 0 else -1, 6, .6, sc(on)); PD(d, (x - .4, q - .5)); T(d, (x - .75, q - .5), '$N_2$', ha='right'); a = x + 3.2; c = a + 4.2
    if mode == 'all':
        C(d, 'D', (x, q), (a, q), '$D_1$', off=.6); A(d, (x + .55, 3.7), (x + .55, 4.5), (x + 1.35, 4.5), color=RED); T(d, (x + 1.6, 4.3), '$i_2$', RED); V(d, (x + .55, 3.3), (x + .55, 1.7), '$v_2$'); C(d, 'D', (a, e), (a, q), '$D_2$', off=.45, side=-1); V(d, (a + .7, q - 1.25), (a + .7, e + .8), '$v_x$'); N(d, (a, q), (a, e))
    if on: W(d, (x, q), (a, q), **S); V(d, (x + .6, q - .7), (x + .6, e + .7)); T(d, (x + .45, 3.2), r'$v_2=V_s\left(\dfrac{N_2}{N_1}\right)=v_x$', BLUE, 'left')
    if off: W(d, (x, q), (x + .9, q)); W(d, (x + 2.1, q), (a, q)); O(d, (x + 1, q), (x + 2, q)); W(d, (a, q), (a, e), **S); N(d, (a, q), (a, e)); V(d, (a + .55, q - 1.2), (a + .55, e + .7)); T(d, (a + .4, 3.2), '$v_x=0$', BLUE, 'left')
    C(d, 'L', (a, q), (a + 3.4, q), '$L_x$', off=.62, color=sc(mode != 'all'), tc=INK); I(d, (a + 3.3, q + .42), 'r', '$i_{L_x}$'); T(d, (a + .7, q - .5), '+', BLUE); T(d, (a + 1.7, q - .57), '$v_{L_x}$', BLUE); T(d, (a + 2.7, q - .5), '\u2212', BLUE); W(d, (a + 3.4, q), (c + 2.2, q), color=sc(mode != 'all'), lw=2.2 if mode == 'all' else 3.4); W(d, (x if not off else a, e), (c + 2.2, e), color=sc(mode != 'all'), lw=2.2 if mode == 'all' else 3.4)
    if off: W(d, (x, e), (a, e))
    C(d, 'C', (c, q), (c, e), '$C$', side=-1); C(d, 'R', (c + 2.2, q), (c + 2.2, e), '$R$', off=.55, side=-1); N(d, (c, q), (c, e)); V(d, (c + 3, q - .3), (c + 3, e + .3), '$V_o$'); return d
@fig('EE464/forward1', 'EE464/forward_example2')
def forward1(): return hart(circ(.43))
@fig('EE464/forward2')
def forward2(): return hart(circ(.43), 'on')
@fig('EE464/forward3')
def forward3(): return hart(circ(.43), 'off')

# Waveforms of Hart's example 7-4 (Vs 48 V, D 0.4, N1:N2:N3 = 1.5:1:1.5, Lx 0.4 mH, Lm 5 mH, R 10 ohm, 35 kHz); the magnetizing current is drawn larger
D = .4; t = np.linspace(0, 1.9999, 6000); p = t % 1; on = p < D
iLx = np.where(on, .7 + .55 * p / D, 1.25 - .55 * (p - D) / (1 - D)); iLm = np.where(on, p / D, np.clip(1 - (p - D) / D, 0, 1)) * .42
def gap(ax, y0, y1, txt, xa=1 + D, xb=2): 
    [ax.plot([q, 2.12], [y, y], color=GREY, lw=1.1, ls=(0, (4, 4))) for q, y in ((xa, y1), (xb, y0))]; ax.annotate('', (2.08, y1), (2.08, y0), arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=1.2, shrinkA=0, shrinkB=0)); ax.text(2.11, (y0 + y1) / 2, txt, va='center')
@fig('EE464/forward_current')
def forward_current():
    f, (a, b) = waves(2, w=9.4, ratios=[1.25, 1], h=2.7); a.plot(t, iLx, color=RED); shade(a, t, iLx, alpha=.1); axis(a, '$i_{L_x}$', '$t$', x=(0, 2.02), y=(0, 1.25), color=RED); xmarks(a, {D: '$DT$', 1: '$T$'}); gap(a, .7, 1.25, r'$\Delta i_{L_x}$')
    b.plot(t, iLm, color=RED); shade(b, t, iLm, alpha=.1); axis(b, '$i_{L_m}$', '$t$', x=(0, 2.02), y=(-.02, .42), color=RED); b.set_ylim(-.36, .55); xmarks(b, {D: '$DT$', 2 * D: '$t_0$', 1: '$T$'}); gap(b, 0, .42, r'$\Delta i_{L_m}$'); dim(b, D, 2 * D, -.23, r'$\Delta T_x$', above=False)
    for q in (D, 2 * D): b.plot([q, q], [-.27, -.19], color=INK, lw=1.1)
    return f
@fig('EE464/forward_current2')
def forward_current2():
    f, axs = waves(4, w=8.4, h=1.9, ratios=[1.25, 1, .7, 1.1]); i2 = iLx * on; i1 = i2 / 1.5 + np.where(on, iLm, -iLm)
    for ax, y, n in zip(axs, (i1, i2, np.where(on, 0, iLm)), ('$i_1$', '$i_2$', '$i_3$')): ax.plot(t, y, color=RED); shade(ax, t, y, alpha=.1); axis(ax, n, '$t$', x=(0, 2.02), color=RED, y=(min(0, y.min()), max(y.max(), .6)))
    v = axs[3]; v.plot(t, on * 1., color=BLUE); shade(v, t, on * 1., color=BLUE, alpha=.13); axis(v, '$v_x$', '$t$', x=(0, 2.02), y=(0, 1.5), color=BLUE); ymark(v, .75, r'$V_s\left(\dfrac{N_2}{N_1}\right)$'); xmarks(v, {D: '$DT$', 1: '$T$'}); xmarks(axs[2], {D: '$DT$', 2 * D: '$t_0$', 1: '$T$'})
    # the main and the magnetizing part of the primary current
    a = axs[0]; a.annotate('$-i_{L_m}$', (D + .05, -.38), (D + .24, -.36), va='center', ha='left', color=RED, arrowprops=dict(arrowstyle='-', color=RED, lw=1)); return f
@fig('EE464/forward_saturation')
def forward_saturation():
    f, (a, b) = waves(2, w=8.2, h=3); D1 = 1 / 3; t = np.linspace(0, 2.95, 5000); p = t % 1; i = np.where(p < D1, p / D1, np.clip(2 - p / D1, 0, 1)); a.plot(t, i, color=RED); axis(a, '$i_M(t)$', '$t$', x=(0, 3), y=(0, 1.1), color=RED); a.text(.55, 1.12, '$D<0.5$', ha='center')
    D2 = .58; q = t % 1; n = np.floor(t); j = (n * (2 * D2 - 1) + np.where(q < D2, q, 2 * D2 - q)) ; b.plot(t[t < 2.75], j[t < 2.75], color=RED); axis(b, '$i_M(t)$', '$t$', x=(0, 3), y=(0, 1), color=RED); b.text(.55, .98, '$D>0.5$', ha='center')
    a.set_ylim(-.42, a.get_ylim()[1]); b.set_ylim(-.3, b.get_ylim()[1])
    for ax, m, y in ((a, (0, D1, 2 * D1, 1), -.12), (b, (0, D2, 1), -.08)):
        for k, x in enumerate(m): ax.plot([x, x], [2.6 * y, max(0, 0)], color=GREY, lw=1.1, ls=(0, (3, 3)))
        for k in range(len(m) - 1): ax.text((m[k] + m[k + 1]) / 2, 1.5 * y, ('$DT_s$', '$D_2T_s$', '$D_3T_s$')[k], ha='center', va='center')
    for x, s in ((1, '$T_s$'), (2, '$2T_s$')): b.plot([x, x], [-.03, .03], color=INK, lw=1.4)
    b.text(2, -.07, '$2T_s$', ha='center', va='top'); b.text(1.12, -.07, '$T_s$', ha='center', va='top'); return f

@fig('EE464/forward_two_switch')
def forward_two_switch():
    d = circ(.45); h = 7; b = 3.4; W(d, (0, 10), (5, 10)); W(d, (0, .4), (5, .4)); V(d, (.1, 9.5), (.1, .9), '$V_d$'); SW(d, (5, 10), (5, h), side=-1); SW(d, (5, b), (5, .4), side=-1); W(d, (5, h), (6.2, h)); W(d, (5, b), (6.2, b))
    C(d, 'D', (2, 7), (2, 10)); W(d, (2, 7), (2, b), (5, b)); C(d, 'D', (3.4, .4), (3.4, b - .4)); HOP(d, (3.4, b - .5), (3.4, h), [b]); W(d, (3.4, h), (5, h)); N(d, (2, 10), (3.4, .4), (5, h), (5, b)); WIND(d, 6.2, b, h, 1, 5, .4); WIND(d, 7.6, b, h, -1, 5, .4); CORE(d, 6.9, 3.9, 6.5); PD(d, (5.85, 6.35), (7.95, 6.35))
    C(d, 'D', (7.6, h), (9.8, h)); a = 10.3; W(d, (9.8, h), (a, h)); C(d, 'D', (a, b), (a, h)); C(d, 'L', (a, h), (a + 3, h)); W(d, (a + 3, h), (a + 5.4, h)); W(d, (7.6, b), (a + 5.4, b)); C(d, 'C', (a + 3.2, h), (a + 3.2, b)); C(d, 'R', (a + 5.4, h), (a + 5.4, b)); N(d, (a, h), (a, b), (a + 3.2, h), (a + 3.2, b)); V(d, (a + 6.2, h - .3), (a + 6.2, b + .3), '$V_o$'); return d

def tsf(d, x0, on):
    """two-switch forward converter with the current path of one state"""
    X = lambda q: x0 + q; h, b, t, y = 6, 3.6, 9.4, .2; S = dict(color=RED, lw=3, ls='--'); P = lambda *q: [(X(u), v) for u, v in q]; G = '#9a9a9a'; cs = INK if on else G; cd = G if on else INK
    C(d, 'C', (X(-.9), t), (X(-.9), y), '$C_{in}$', off=.55, side=-1); W(d, *P((-.9, t), (4.6, t))); W(d, *P((-.9, y), (4.6, y)))
    MOS(d, (X(4.6), t), (X(4.6), h), side=-1 if 0 else 1, text='$Q_1$', off=1.5, color=cs); MOS(d, (X(4.6), b), (X(4.6), y), side=1, text='$Q_2$', off=1.5, color=cs)
    C(d, 'D', (X(2.3), 7), (X(2.3), t), '$D_2$', off=.45, side=-1, color=cd); W(d, *P((2.3, 7), (2.3, b), (6, b)), color=INK); C(d, 'D', (X(1.1), y), (X(1.1), b - .6), '$D_1$', off=.45, side=-1, color=cd); W(d, *P((1.1, b - .6), (1.1, h))); HOP(d, (X(1.1), h), (X(6), h), [X(2.3)])
    N(d, *P((2.3, t), (1.1, y), (4.6, h), (4.6, b))); WIND(d, X(6), b, h, 1, 4, .3); WIND(d, X(7.3), b, h, -1, 4, .3); CORE(d, X(6.65), 4, 5.6); PD(d, (X(5.65), 5.6), (X(7.65), 5.6)); T(d, (X(6.65), 2.95), '$T_1$')
    a = 9.5; C(d, 'D', (X(7.3), h), (X(a - .3), h), color=cs); W(d, *P((a - .3, h), (a, h))); C(d, 'D', (X(a), b), (X(a), h), color=cd); C(d, 'L', (X(a), h), (X(a + 2.4), h)); W(d, *P((a + 2.4, h), (a + 3.8, h))); W(d, *P((7.3, b), (a + 3.8, b))); C(d, 'C', (X(a + 2.5), h), (X(a + 2.5), b)); C(d, 'R', (X(a + 3.8), h), (X(a + 3.8), b)); N(d, *P((a, h), (a, b), (a + 2.5, h), (a + 2.5, b)))
    if on: A(d, *P((-.4, 1), (-.4, t - .45), (3.3, t - .45), (3.3, h + .42), (5.4, h + .42)), **S); A(d, *P((5.4, b - .42), (3.3, b - .42), (3.3, y + .45), (-.4, y + .45)), **S); T(d, (X(5), 4.8), '$I_{pri}$', RED); A(d, *P((7.9, 6.42), (a + 3.4, 6.42), (a + 3.4, b + .4), (8.1, b + .4)), **S)
    else: A(d, *P((1.55, y + .5), (1.55, h - .42), (5.35, h - .42), (5.35, b + .42), (2.72, b + .42), (2.72, t - .45), (-.4, t - .45), (-.4, 1)), **S); T(d, (X(3.6), 4.8), '$I_{mag}$', RED); A(d, *P((a + .45, b + 1.7), (a + .45, 5.6), (a + 3.4, 5.6), (a + 3.4, b + .4), (a + .3, b + .4)), **S)
    T(d, (X(a + 1.3), 2.2), 'Power flow\nduring ' + ('ON' if on else 'OFF'))
@fig('EE464/forward_two_switch2')
def forward_two_switch2():
    d = circ(.4); tsf(d, 0, True); tsf(d, 17, False); return d

@fig('EE464/interleaved_forward')
def interleaved_forward():
    d = circ(.44); W(d, (0, 7.2), (2.2, 7.2)); I(d, (.9, 7.6), 'r', '$i_d$'); T(d, (.15, 6.7), '+', BLUE); T(d, (.15, 4), '$V_d$', BLUE); T(d, (.15, 1.4), '\u2212', BLUE); O(d, (.15, .8)); W(d, (.15, .68), (.15, .3)); GND(d, (.15, .3)); W(d, (2.2, 9.8), (2.2, 4.2)); N(d, (2.2, 7.2))
    for y in (9.8, 4.2):
        b = y - 2.8; W(d, (2.2, y), (6, y)); WIND(d, 6, b, y, 1, 4, .4); WIND(d, 7.2, b, y, 1, 4, .4); WIND(d, 8.4, b, y, -1, 4, .4); CORE(d, 6.65, b + .4, y - .4); CORE(d, 7.85, b + .4, y - .4); PD(d, (5.65, y - .4), (6.98 - .1, b + .3), (8.75, y - .4))
        W(d, (4.6, y), (4.6, y + 1)); C(d, 'D', (7.2, y + 1), (4.6, y + 1)); W(d, (7.2, y + 1), (7.2, y)); N(d, (4.6, y)); W(d, (7.2, b), (7.2, b - .4)); GND(d, (7.2, b - .4)); W(d, (6, b), (5.3, b)); W(d, (5.3, b), (4.3, b + .5), lw=2.6); N(d, (5.3, b)); O(d, (4.2, b)); W(d, (4.08, b), (3.4, b), (3.4, b - .4)); GND(d, (3.4, b - .4))
        C(d, 'D', (8.4, y), (10.6, y)); C(d, 'D', (11, b), (11, y)); N(d, (11, y), (11, b))
    W(d, (10.6, 9.8), (13.2, 9.8)); W(d, (10.6, 4.2), (13.2, 4.2), (13.2, 6.8)); HOP(d, (13.2, 6.6), (13.2, 9.8), [7]); N(d, (13.2, 9.8), (14.4, 7)); W(d, (8.4, 7), (19, 7)); W(d, (8.4, 1.4), (14.4, 1.4), (14.4, 7)); W(d, (13.2, 9.8), (14, 9.8)); C(d, 'L', (14, 9.8), (17, 9.8)); W(d, (17, 9.8), (19, 9.8)); I(d, (13.9, 10.25), 'r', '$i_L$'); C(d, 'C', (17, 9.8), (17, 7)); C(d, 'R', (19, 9.8), (19, 7)); N(d, (17, 9.8), (17, 7)); V(d, (19.8, 9.6), (19.8, 7.2), '$V_o$'); return d

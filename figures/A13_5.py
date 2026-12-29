from A13_lib import *

def dbr(d, x, h, y0=0, ym=(3.6, 1.6), gap=2.2, xs=0):
    """single-phase diode bridge with the ac source at xs: legs at x and x + gap between the rails h and y0"""
    X = (x, x + gap); C(d, 'AC', (xs, ym[1]), (xs, ym[0]), '$v_s$', off=.75, side=-1, tc=BLUE); W(d, (xs, ym[0]), (x, ym[0])); HOP(d, (xs, ym[1]), (X[1], ym[1]), [x]); N(d, (x, ym[0]), (X[1], ym[1]))
    for q in X: C(d, 'D', (q, ym[0] + .1), (q, h)); C(d, 'D', (q, y0), (q, ym[1] - .1)); W(d, (q, ym[1] - .1), (q, ym[0] + .1))
    W(d, (x, h), (X[1], h)); W(d, (x, y0), (X[1], y0)); N(d, (X[1], h), (X[1], y0)); I(d, ((xs + x) / 2, ym[0] + .4), 'r', '$i_s$')
@fig('EE464/pfc_diode_rectifier')
def pfc_rectifier():
    d = circ(.5); h = 5.4; dbr(d, 2.4, h, ym=(3.7, 1.7)); W(d, (4.6, h), (12, h)); W(d, (4.6, 0), (12, 0)); I(d, (7, h + .4), 'r', '$|i_s|$'); C(d, 'C', (9, h), (9, 0)); C(d, 'R', (12, h), (12, 0)); N(d, (9, h), (9, 0)); V(d, (12.9, h - .5), (12.9, .5), '$v_o$'); return d
@fig('EE464/pfc')
def pfc():
    d = circ(.46); h = 5.4; dbr(d, 2.4, h, ym=(3.7, 1.7)); C(d, 'L', (4.6, h), (8.6, h)); I(d, (5.4, h + .45), 'r', '$i_L$'); SW(d, (8.6, h), (8.6, 0)); C(d, 'D', (8.6, h), (11.4, h)); W(d, (11.4, h), (14.2, h)); W(d, (4.6, 0), (14.2, 0)); C(d, 'C', (11.8, h), (11.8, 0)); C(d, 'R', (14.2, h), (14.2, 0)); N(d, (8.6, h), (8.6, 0), (11.8, h), (11.8, 0)); V(d, (15.1, h - .5), (15.1, .5), '$V_o$'); return d
@fig('EE464/pfc_diode_waveform')
def pfc_rect_wave():
    # bridge rectifier with capacitor (R C = 60 ms at 50 Hz) and a small source resistance: solved step by step
    w = 2 * np.pi; n = 40000; t = np.linspace(0, 6, n); dt = t[1] - t[0]; vs = np.cos(w * (t - .25)); vo = np.zeros(n); i = np.zeros(n); vo[0] = .9
    for k in range(1, n): i[k] = max(0, (abs(vs[k]) - vo[k - 1]) / .045); vo[k] = vo[k - 1] + dt * (i[k] - vo[k - 1] * .32) / .8
    m = (t > 3.9) & (t < 5.95); x = t[m] - 3.9; vs, vo, i = vs[m], vo[m], i[m] / i[m].max(); f, axs = waves(3, w=9.4, h=1.7, ratios=[2.6, 1, 1.6]); a, b, c = axs
    a.plot(x, vs, color=BLUE); a.plot(x, vo, color=PURPLE); a.text(.2 + 1.03, 1.06, '$v_o$', color=PURPLE, ha='center'); a.text(.66, .5, '$v_s$', color=BLUE); axis(a, '', '$t$', x=(0, 2.05), y=(-1, 1.05)); b.plot(x, i, color=RED); shade(b, x, i); axis(b, r'$|i_s|$', '$t$', x=(0, 2.05), y=(0, 1), color=RED); s = i * np.sign(vs); c.plot(x, s, color=RED); shade(c, x, s); axis(c, '$i_s$', '$t$', x=(0, 2.05), y=(-1, 1), color=RED); return f
@fig('EE464/pfc_current')
def pfc_current():
    N_, h = 34, .11; th = np.linspace(0, 2 * np.pi, 8001); ph = (th / (2 * np.pi) * N_ * 2) % 2; saw = np.where(ph < 1, ph * 2 - 1, 3 - ph * 2); rect = np.abs(np.sin(th)); iL = np.clip(rect + h * saw * (.35 + .65 * rect), 0, None); f, (a, b) = waves(2, w=8.2, h=3.1, ratios=[1, 1.75])
    a.plot(th, rect, color=BLUE, lw=1.6); a.plot(th, iL, color=RED, lw=1.8); axis(a, '$i_L$', x=(0, 2 * np.pi), y=(0, 1.1), color=RED); xmarks(a, {np.pi: r'$\pi$', 2 * np.pi: r'$2\pi$'}); b.plot(th, np.sin(th), color=BLUE, lw=1.6); b.plot(th, iL * np.sign(np.sin(th)), color=RED, lw=1.8); axis(b, '', x=(0, 2 * np.pi), y=(-1.1, 1.1)); xmarks(b, {np.pi + .12: r'$\pi$', 2 * np.pi: r'$2\pi$'})
    note(b, '$i_s$', (1.95, 1.0), (2.55, 1.15), RED); note(b, r'$v_s\cdot k$', (.52, .5), (1.25, .28), BLUE); return f
@fig('EE464/pfc_crm')
def pfc_crm():
    # critical conduction mode: constant on time, off time from the volt-second balance with Vo = 1.35 of the peak voltage
    x, y, th, k = [0], [0], .02, 1.35; ton = .062
    while th < np.pi - .05:
        s = np.sin(th + ton / 2); toff = ton * s / (k - s); x += [th + ton, min(th + ton + toff, np.pi)]; y += [np.sin(th + ton), 0]; th += ton + toff
    f, ax = waves(1, w=8.6, h=5); T_ = np.linspace(0, np.pi, 400); X, Y = np.array(x), np.array(y); ax.plot(T_, np.sin(T_), color=BLUE); ax.plot(X, Y, color=RED, lw=1.8); ax.plot(T_, .5 * np.sin(T_), color=RED, lw=1.8, ls=(0, (6, 4))); axis(ax, '', x=(0, np.pi), y=(0, 1)); xmarks(ax, {np.pi: r'$\pi$'})
    note(ax, r'$v_s\cdot k$', (.6, np.sin(.6)), (.25, .82), BLUE); j = np.argmin(abs(X - .95)); j -= j % 2 == 0; note(ax, '$i_L$', (X[j] + .012, .55 * Y[j] + .3), (.62, .98), RED); ax.annotate('average of $i_L$', (np.pi / 2, .5), (0, 0), textcoords='offset points', ha='center', va='center', color=RED, fontsize=15, bbox=dict(fc='white', ec='none', pad=2)); return f

@fig('EE464/bridgeless_PFC')
def bridgeless():
    d = circ(.48); h = 8; a, b = 4.6, 8.4; W(d, (a, h), (13.8, h)); W(d, (a, 0), (13.8, 0)); C(d, 'AC', (0, 3.2), (0, 4.8), '$V_i$', off=.75, side=-1, tc=BLUE); W(d, (0, 4.8), (.6, 4.8)); C(d, 'L', (.6, 4.8), (4.6, 4.8), '$L_1$'); HOP(d, (0, 3.2), (b, 3.2), [a])
    for x, D_, S_, y in ((a, '$D_1$', '$S_1$', 4.8), (b, '$D_2$', '$S_2$', 3.2)): C(d, 'D', (x, 5.2), (x, h), D_, off=.5, side=-1); W(d, (x, 5.2), (x, 2.6)); MOS(d, (x, 2.6), (x, 0), side=-1, text=S_, off=1.35, fill=True); N(d, (x, y))
    C(d, 'C', (11.4, h), (11.4, 0), '$C_o$', side=-1); C(d, 'R', (13.8, h), (13.8, 0), '$R_L$', off=.5); N(d, (b, h), (b, 0), (11.4, h), (11.4, 0)); T(d, (14.4, 6.2), '+', BLUE); T(d, (14.4, 1.8), '\u2212', BLUE); return d

def path(d, pts, color=RED, ls='-', lw=2.8, z=.34): A(d, *pts, color=color, lw=lw, ls=ls, z=z)
def bl_half(d, x0, pos):
    X = lambda *q: [(x0 + u, v) for u, v in q]; c = RED if pos else BLUE; h = 8.4; a, b, k = 5, 9.8, 13.2
    t = np.linspace(0, np.pi, 40); y = 10.4; A(d, *X((1.2, y), (5.9, y)), lw=1.4, z=.2); A(d, *X((1.4, y - .9), (1.4, y + 1)), lw=1.4, z=.2)
    W(d, *[(x0 + 1.4 + q * 2 / np.pi, y + .75 * np.sin(q)) for q in t], color=c if pos else LIGHT, lw=2.6); W(d, *[(x0 + 3.4 + q * 2 / np.pi, y - .75 * np.sin(q)) for q in t], color=LIGHT if pos else c, lw=2.6)
    q = '$Q_1$' if pos else '$Q_2$'; W(d, *X((7.4, 10.8), (8.9, 10.8)), color=c, lw=2.8); T(d, (x0 + 9.1, 10.8), q + ' on', c, 'left'); W(d, *X((7.4, 10.1), (8.9, 10.1)), color=c, lw=2.8, ls='--'); T(d, (x0 + 9.1, 10.1), q + ' off', c, 'left')
    W(d, *X((a, h), (15, h))); W(d, *X((a, 0), (15, 0))); C(d, 'AC', (x0 + .4, 3.2), (x0 + .4, 5.2)); T(d, (x0 - .4, 4.2), 'AC', ha='right'); W(d, *X((.4, 5.2), (1, 5.2))); C(d, 'L', (x0 + 1, 5.2), (x0 + 3.6, 5.2), '$L_1$', off=.72); W(d, *X((3.6, 5.2), (a, 5.2))); W(d, *X((.4, 3.2), (1, 3.2))); C(d, 'L', (x0 + 1, 3.2), (x0 + 3.6, 3.2), '$L_2$', off=.72); HOP(d, (x0 + 3.6, 3.2), (x0 + b, 3.2), [x0 + a])
    for x, D_, Q_, B_, y1, off in ((a, '$D_1$', '$Q_1$', '$D_2$', 5.2, not pos), (b, '$D_3$', '$Q_2$', '$D_4$', 3.2, pos)):
        C(d, 'D', (x0 + x, 5.6), (x0 + x, h), D_, off=.5, side=-1); W(d, *X((x, 5.6), (x, 2.6))); MOS(d, (x0 + x, 2.6), (x0 + x, 0), side=-1, text=Q_, off=1.35); T(d, (x0 + x + 1.65, 1.3), B_, ha='left'); N(d, (x0 + x, y1), (x0 + x, 0)); T(d, (x0 + x - .1, -.65), Q_ + (' off' if off else ' on/off'), c)
    N(d, *X((b, h), (k, h), (k, 0))); C(d, 'C', (x0 + k, h), (x0 + k, 0)); A(d, *X((14.5, 1.6), (14.5, 6.8)), lw=1.8, z=.24); T(d, (x0 + 14.75, 4.2), '$V_{out}$', BLUE, 'left'); e = .28; db = .7
    if pos:
        path(d, X((.9, 5.2 - e), (a - e, 5.2 - e), (a - e, .32), (b + db + e, .32), (b + db + e, 2.4), (b + e, 2.4 + .1), (b + e, 3.2 - e), (1, 3.2 - e)), c); path(d, X((.9, 5.2 + e), (a - e, 5.2 + e), (a - e, h - .35), (k - .35, h - .35), (k - .35, .62), (b + db + .6, .62), (b + db + .6, 2.75), (b + .6, 2.75), (b + .6, 3.2 + e), (1, 3.2 + e)), c, '--')
    else:
        path(d, X((.9, 3.2 - e), (b - e, 3.2 - e), (b - e, .32), (a + db + e, .32), (a + db + e, 2.4), (a + e, 2.4), (a + e, 5.2 - e), (1, 5.2 - e)), c); path(d, X((.9, 3.2 + e), (b + e, 3.2 + e), (b + e, h - .35), (k - .35, h - .35), (k - .35, .62), (a + db + .6, .62), (a + db + .6, 2.75), (a + .6, 2.75), (a + .6, 5.2 + e), (1, 5.2 + e)), c, '--')
    T(d, (x0 + 7, -1.65), '(a) Positive half-cycle' if pos else '(b) Negative half-cycle', fs=19)
@fig('EE464/bridgeless_PFC_operation')
def bridgeless_operation():
    d = circ(.36); bl_half(d, 0, True); bl_half(d, 18.6, False); return d

def totem(d, x0, names, cap, on=None, pol=1, curr=None, cur=False, slow='mos'):
    """totem-pole bridgeless PFC. names: top / bottom of the fast leg, top / bottom of the slow leg; on: conducting devices (others grey)"""
    X = lambda *q: [(x0 + u, v) for u, v in q]; h = 9.6; a, b, k, r = 4.8, 8.6, 10.9, 12.4; G = '#a8a8a8'; col = lambda n: INK if on is None or n in on else G
    W(d, *X((a, h), (r, h))); W(d, *X((a, 0), (r, 0))); C(d, 'AC', (x0, 3.8), (x0, 5.8)); T(d, (x0 - .5, 5.75), '+' if pol > 0 else '\u2212', BLUE); T(d, (x0 - .5, 3.9), '\u2212' if pol > 0 else '+', BLUE); T(d, (x0 + .4, 7.5), 'Power grid\n$V_{AC}$'); C(d, 'L', (x0, 5.8), (x0 + a, 5.8), '$L$', off=.75); HOP(d, (x0, 3.8), (x0 + b, 3.8), [x0 + a])
    if cur: I(d, (x0 + 3.6, 5.4), 'r', '$i_L$', side=-1, ln=.9)
    for x, i in ((a, 0), (b, 2)):
        for (y1, y0), n in (((h, h - 2.6), names[i]), ((2.6, 0), names[i + 1])):
            if i == 2 and slow == 'D': C(d, 'D', (x0 + x, y0), (x0 + x, y1), n, off=.55, side=-1)
            else: MOS(d, (x0 + x, y1), (x0 + x, y0), side=-1, text=n, off=1.35, fill=True, color=col(n))
        W(d, *X((x, h - 2.6), (x, 2.6)))
    N(d, *X((a, 5.8), (b, 3.8), (b, h), (b, 0), (k, h), (k, 0))); C(d, 'C', (x0 + k, h), (x0 + k, 0)); W(d, *X((r, h), (r, 6))); W(d, *X((r, 0), (r, 3.6))); BOX(d, x0 + r - .4, 3.6, x0 + r + .4, 6); T(d, (x0 + r + .6, 4.8), 'Load', ha='left')
    if curr: path(d, X(*curr))
    if cap: T(d, (x0 + 6.6, -.9), cap, fs=18)
@fig('EE464/totem_pole_PFC')
def totem_pole():
    d = circ(.4); totem(d, 0, ('SiC$_1$', 'SiC$_2$', '$D_1$', '$D_2$'), '(a)', cur=True, slow='D'); totem(d, 16.8, ('SiC$_1$', 'SiC$_2$', 'Si$_1$', 'Si$_2$'), '(b)'); return d
NM = ('$S_1$', '$S_2$', '$S_{D1}$', '$S_{D2}$'); e = .35; U, L_, A_, B_, K_, H_ = 5.8 - .35, 3.8 - .35, 4.8, 8.6, 10.9, 9.6
@fig('EE464/totem_pole_PFC_operation')
def totem_pos():
    d = circ(.4); totem(d, 0, NM, '(a) Positive half cycle, $S_2$ on', (NM[1], NM[3]), 1, [(.6, U), (A_ - e, U), (A_ - e, e), (B_ - e, e), (B_ - e, L_), (.7, L_)])
    totem(d, 16.8, NM, '(b) Positive half cycle, $S_2$ off', (NM[0], NM[3]), 1, [(.6, U), (A_ - e, U), (A_ - e, H_ - e), (K_ - e, H_ - e), (K_ - e, e), (B_ - e, e), (B_ - e, L_), (.7, L_)]); return d
@fig('EE464/totem_pole_PFC_operation2')
def totem_neg():
    d = circ(.4); totem(d, 0, NM, '(a) Negative half cycle, $S_1$ on', (NM[0], NM[2]), -1, [(.6, 3.8 + e), (B_ - e, 3.8 + e), (B_ - e, H_ - e), (A_ + e, H_ - e), (A_ + e, U), (.7, U)])
    totem(d, 16.8, NM, '(b) Negative half cycle, $S_1$ off', (NM[1], NM[2]), -1, [(.6, L_), (B_ + e, L_), (B_ + e, H_ - e), (K_ - e, H_ - e), (K_ - e, e), (A_ + e, e), (A_ + e, U), (.7, U)]); return d

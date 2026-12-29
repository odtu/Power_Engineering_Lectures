from A13_lib import *
TEAL = '#0b8494'

@fig('EE464/pfc_welding')
def welding():
    d = circ(.31); P = lambda x, y: (x / 40, (1180 - y) / 40); f = 15
    def w(*q, **k): W(d, *[P(*r) for r in q], **k)
    def hop(a, b, at): HOP(d, P(*a), P(*b), [q / 40 if a[1] == b[1] else (1180 - q) / 40 for q in at], r=.18)
    def n(*q): N(d, *[P(*r) for r in q])
    def c(k, a, b, t='', **kw): C(d, k, P(*a), P(*b), t, fs=f, **kw)
    def tx(x, y, s, color=INK, **k): T(d, P(x, y), s, color, fs=k.pop('fs', f), **k)
    def ar(*q, **k): A(d, *[P(*r) for r in q], **k)
    def bx(x0, y0, x1, y1, t='', **k): BOX(d, *P(x0, y1), *P(x1, y0), t, fs=f, **k)
    # rectifier and boost stage
    c('AC', (56, 445), (56, 378), '$v_s$', off=.75, side=-1, tc=BLUE); w((56, 378), (56, 288), (156, 288), (156, 378), (201, 378)); w((56, 445), (56, 537)); hop((56, 537), (156, 537), [88]); w((156, 537), (156, 445)); hop((156, 445), (251, 445), [201]); ar((66, 262), (116, 262), color=RED); tx(88, 240, '$i_s$', RED)
    bx(176, 281 - 14, 278, 552, ls='--', color=GREY); tx(227, 248, 'DBR')
    for x in (201, 251): c('D', (x, 378), (x, 288)); c('D', (x, 537), (x, 450)); w((x, 450), (x, 378)); n((x, 288), (x, 537))
    n((201, 378), (251, 445)); w((201, 288), (357, 288)); w((201, 537), (677, 537)); c('C', (328, 288), (328, 537), '$C_d$', side=-1, off=.5); c('L', (345, 288), (425, 288), '$L_b$', off=.75); w((425, 288), (470, 288)); ar((355, 338), (410, 338), color=RED); tx(382, 312, r'$i_{Lb}$', RED); c('D', (465, 288), (540, 288), '$D_b$', off=.75); hop((540, 288), (797, 288), [677]); n((328, 288), (328, 537), (446, 288), (446, 537), (574, 288), (574, 537), (638, 288), (677, 537))
    MOS(d, P(446, 288), P(446, 537), side=-1, fill=True); tx(410, 372, '$S_b$'); c('C', (574, 288), (574, 537), '$C_b$', side=-1, off=.5); ar((612, 362), (612, 306), lw=1.8, z=.25); tx(612, 384, '$V_b$', BLUE); ar((612, 406), (612, 698), lw=1.8, z=.25); tx(636, 660, '$V_b$', BLUE)
    # three full bridges in parallel
    w((638, 288), (638, 10), (905, 10)); hop((638, 288), (638, 564), [537]); hop((638, 564), (905, 564), [677]); w((677, 537), (797, 537)); hop((677, 537), (677, 261), [288]) if 0 else w((677, 537), (677, 261), (797, 261)); w((677, 537), (677, 813), (797, 813)); w((797, 288), (905, 288))
    for k, o in enumerate((0, 277, 553)):
        t, b = (10, 288, 564)[k], (261, 537, 813)[k]; m1, m2 = 92 + o, 181 + o; bx(722, t - 9, 948, b + 9, ls='--', color=GREY); w((797, b), (905, b))
        for x, u, v, y in ((797, '$S_1$', '$S_3$', m1), (905, '$S_2$', '$S_4$', m2)): MOS(d, P(x, t), P(x, t + 78), side=-1, fill=True); MOS(d, P(x, b - 78), P(x, b), side=-1, fill=True); w((x, t + 78), (x, b - 78)); tx(x - 38, t + 14, u, ha='right'); tx(x - 38, b - 66, v, ha='right'); n((x, y), (x, t), (x, b)) if x < 900 else n((x, y))
        hop((797, m1), (1042, m1), [905]); w((905, m2), (1042, m2)); x = 1085; y0, y1, y2 = 71 + o, 137 + o, 202 + o; WIND(d, *P(1042, 0)[:1], P(0, m2)[1], P(0, m1)[1], 1, 5, .2); WIND(d, P(x, 0)[0], P(0, y1)[1], P(0, y0)[1], -1, 4, .1); WIND(d, P(x, 0)[0], P(0, y2)[1], P(0, y1)[1], -1, 4, .1); CORE(d, P(1063, 0)[0], P(0, y2)[1], P(0, y0)[1])
        PD(d, P(1030, m1 + 10), P(x + 14, y0 + 10), P(x + 14, y1 + 12)); tx(1022, (m1 + m2) / 2, '$N_1$', ha='right'); tx(x + 12, y0 + 38, '$N_2$', ha='left'); tx(x + 12, y1 + 38, '$N_3$', ha='left')
        c('D', (x, y0), (1163, y0)); c('D', (x, y2), (1163, y2)); tx(1125, y0 - 30, f'$D_{{o{2 * k + 1}}}$'); tx(1125, y2 + 30, f'$D_{{o{2 * k + 2}}}$'); hop((x, y1), (1190, y1), [1163]); n((1163, y0), (1163, y2)) if k + (y0 > 80) else n((1163, y0), (1163, y2))
    w((1163, 71), (1163, 755)); w((1190, 137), (1190, 690)); n((1190, 414), (1190, 690)); c('L', (1163, 71), (1291, 71), '$L_{o1}$', off=.75); w((1291, 71), (1371, 71), (1371, 294)); ar((1311, 50), (1360, 50), color=RED); tx(1335, 28, '$I_o$', RED); c('C', (1291, 71), (1291, 690), '$C_o$', side=-1, off=.5); n((1291, 71), (1291, 690)); c('L', (1190, 690), (1291, 690), '$L_{o2}$', off=.75, side=-1); w((1291, 690), (1371, 690), (1371, 456)); seg(d, SegmentPoly([P(1360, 294), P(1382, 294), P(1382, 456), P(1360, 456)], fill=INK, color=INK)); tx(1350, 335, '$R_o$', ha='right'); tx(1394, 275, '+', BLUE); tx(1394, 472, '\u2212', BLUE)
    # control of the boost converter
    def summ(x, y, a='\u2212', b='+'): seg(d, SegmentCircle(P(x, y), .68, color=INK, lw=2, fill='white')); [w((x - q * 19, y - 19), (x + q * 19, y + 19), lw=1.4) for q in (1, -1)]; tx(x, y - 15, a, fs=13); tx(x, y + 15, b, fs=13)
    bx(78, 584, 655, 856, ls='--', color=GREY); tx(366, 878, 'Control unit for boost converter', fs=16); n((122, 537)); ar((122, 537), (122, 602), color=RED); tx(134, 562, '$|i_s|$', RED, ha='left'); summ(122, 630); ar((149, 630), (197, 630)); tx(172, 606, r'$i_{se}$', RED); bx(197, 592, 334, 666, 'Current\ncontroller'); ar((334, 629), (384, 629)); bx(384, 592, 521, 666, 'PWM\ngenerator'); w((452, 592), (452, 570), (400, 570), ls='--', lw=1.6); A(d, P(400, 570), (P(400, 0)[0], P(0, 430)[1]), lw=1.6, ls='--', z=.24)
    saw = lambda x, y: w(*[(x + 15 * (q // 2) + (15 if q % 2 else 0), y - (24 if q % 2 else 0)) for q in range(8)][:0] or [(x, y), (x + 15, y - 24), (x + 15, y), (x + 30, y - 24), (x + 30, y), (x + 45, y - 24), (x + 45, y)], lw=1.6)
    saw(533, 614); ar((585, 629), (521, 629)); tx(556, 647, r'$m_{a1}$'); summ(612, 725); ar((612, 800), (612, 754)); tx(625, 790, '$V_b^*$', BLUE, ha='left'); ar((585, 725), (521, 725)); tx(553, 704, r'$V_{be}$', BLUE); bx(385, 688, 521, 762, 'Voltage\ncontroller'); ar((385, 713), (325, 713)); bx(190, 700, 325, 746, 'Multiplier'); ar((190, 723), (122, 723), (122, 658)); tx(134, 692, '$i_s^*$', RED, ha='left'); bx(134, 773, 281, 847, 'Sinusoidal\nreference'); ar((281, 810), (370, 810), (370, 734), (325, 734)); w((74, 412), (88, 412), (88, 500)); ar((88, 500), (88, 810), (134, 810)); tx(100, 757, '$|v_s|$', BLUE, ha='left')
    # control of the full bridges
    bx(655, 874, 1475, 1178, ls='--', color=GREY); tx(1000, 852, 'Control unit for full-bridge converter', fs=16); n((1333, 690)); ar((1333, 690), (1333, 914), color=RED); tx(1345, 893, '$I_o$', RED, ha='left'); summ(1333, 942); ar((1333, 1020), (1333, 970)); tx(1345, 1006, r'$I_{SC}^*$', RED, ha='left'); ar((1306, 942), (1246, 942)); tx(1277, 922, r'$I_{oc}$', RED); bx(1097, 906, 1246, 984, 'Current\ncontroller'); ar((1097, 945), (1035, 945), (1035, 1066)); tx(1063, 926, '$C_i$'); w((1394, 375), (1415, 375), (1415, 1000)); ar((1415, 1000), (1415, 1058)); tx(1427, 1030, '$V_o$', BLUE, ha='left'); summ(1415, 1088); ar((1415, 1168), (1415, 1116)); tx(1427, 1150, '$V_o^*$', BLUE, ha='left'); ar((1388, 1088), (1324, 1088)); tx(1356, 1068, r'$V_{oe}$', BLUE); bx(1181, 1050, 1324, 1126, 'Voltage\ncontroller'); ar((1181, 1088), (1114, 1088)); tx(1149, 1068, '$C_v$'); bx(952, 1066, 1114, 1110, 'Comparator'); ar((952, 1088), (881, 1088)); tx(917, 1070, r'$C_{min}$'); bx(738, 1050, 881, 1126, 'PWM\ngenerator'); saw(668, 1074); ar((668, 1088), (738, 1088)); tx(696, 1107, r'$m_{a2}$')
    [ar((q, 1050), (q, 968), lw=1.6, ls='--', z=.24) for q in (772, 797, 821, 845)]; tx(808, 926, 'Gating pulses to\n$S_1, S_2, S_3, S_4$'); return d

@fig('EE464/first_fourth_quadrant')
def quadrant14():
    d = circ(.5); h = 7; m = 3.3; x = 1.6; r = 10.4; C(d, 'B', (0, 0), (0, h), r'$V_{in}$', off=.75, side=-1, tc=BLUE); W(d, (0, h), (r, h)); W(d, (0, 0), (r, 0)); SW(d, (x, h), (x, m), '$S_1$', side=-1, tside=-1); C(d, 'D', (x, 0), (x, m), '$D_1$', off=.5, side=-1); C(d, 'D', (r, m), (r, h), '$D_2$', off=.5, side=-1); SW(d, (r, m), (r, 0), '$S_2$', side=-1, tside=-1)
    C(d, 'L', (x, m), (4.6, m), '$L$', off=.7); C(d, 'R', (4.6, m), (7, m), '$R$', off=.7); C(d, 'B', (r, m), (7, m), '$E$', off=.95); N(d, (x, h), (x, 0)); [d.add(elm.Dot(radius=.2).at(q).color(TEAL)) for q in ((x, m), (r, m))]; T(d, (x - .5, m), '$a$', ha='right'); T(d, (r + .5, m), '$b$', ha='left'); I(d, (4.1, m - .5), 'r', '$i_o$', side=-1); return d

@fig('EE464/four_quadrant')
def four_quadrant():
    d = circ(.5); h = 8.4; m = 4.2; a, b = 4, 8; C(d, 'B', (0, 0), (0, h), r'$V_{dc}$', off=.75, side=-1, tc=BLUE); W(d, (0, h), (b, h)); W(d, (0, 0), (b, 0)); I(d, (1.6, h + .4), 'r', '$i_s$')
    for x, u, l in ((a, 1, 4), (b, 3, 2)):
        SW(d, (x, h - .8), (x, m + .2), f'$S_{u}$', side=1); SW(d, (x, m - .8), (x, .2), f'$S_{l}$', side=1); W(d, (x, h), (x, h - .8)); W(d, (x, m + .2), (x, m - .8)); W(d, (x, .2), (x, 0)); I(d, (x + (.45), h - .8), 'd', f'$i_{{S_{u}}}$'); I(d, (x + (-.45 if x == a else .45), m - .95), 'd', f'$i_{{S_{l}}}$', side=-1 if x == a else 1)
    W(d, (a, m), (b, m)); BOX(d, 5.6, m - .4, 6.4, m + .4, z=2); T(d, (4.9, m + .5), '+', BLUE); T(d, (6, m + .85), '$v_o$', BLUE); T(d, (7.1, m + .5), '\u2212', BLUE); I(d, (4.95, m - .45), 'r', '$i_o$', side=-1); N(d, (a, h), (a, 0), (a, m), (b, m)); return d

@fig('EE464/full_bridge_dc_dc')
def full_bridge_dc():
    d = circ(.4); h = 8.6; A_, B_ = 6.6, 2; a, a2, b, b2 = 2.6, 4.6, 9, 11; W(d, (0, h), (b2, h)); W(d, (0, 0), (b2, 0)); I(d, (1, h + .4), 'r', '$i_d$'); V(d, (.2, h - .6), (.2, .6), '$V_d$')
    for x, x2, n, y in ((a, a2, 'A', A_), (b, b2, 'B', B_)):
        SW(d, (x, h), (x, A_), '', side=-1); SW(d, (x, B_), (x, 0), '', side=-1); W(d, (x, A_), (x, B_)); C(d, 'D', (x2, A_), (x2, h)); C(d, 'D', (x2, 0), (x2, B_)); W(d, (x2, A_), (x2, B_)) if n == 'A' else None
        T(d, (x - .75, 7.5), f'$T_{{{n}+}}$', ha='right'); T(d, (x - .75, 1.1), f'$T_{{{n}-}}$', ha='right'); T(d, (x2 + .45, 7.6), f'$D_{{{n}+}}$', ha='left'); T(d, (x2 + .45, 1.0), f'$D_{{{n}-}}$', ha='left')
    W(d, (b2, A_), (b2, B_)); W(d, (a, A_), (a2, A_)); HOP(d, (a2, A_), (17.6, A_), [b, b2]); W(d, (b, B_), (17.6, B_)); N(d, (a, h), (a2, h), (b, h), (a, 0), (a2, 0), (b, 0), (a, A_), (b, B_), (14, A_), (14, B_)); O(d, (a2, A_), (b2, B_), (7.4, 0)); T(d, (a2 - .4, A_ + .45), 'A'); T(d, (b2 + .35, B_ + .45), 'B'); T(d, (7.4, -.55), 'N')
    A(d, (6.5, 0), (6.5, A_), color=BLUE, lw=1.4, z=.24); T(d, (6.65, 4), '$v_{AN}$', BLUE, 'left'); T(d, (6.9, A_ - .55), '+', BLUE); T(d, (6.9, .5), '\u2212', BLUE); A(d, (12.8, 0), (12.8, B_), color=BLUE, lw=1.4, z=.24); W(d, (12.4, 0), (13.4, 0), lw=1.4); T(d, (13, .95), '$v_{BN}$', BLUE, 'left'); I(d, (14, A_ + .4), 'r', '$i_o$'); T(d, (14, A_ - .55), '+', BLUE); T(d, (14, B_ + .5), '\u2212', BLUE); T(d, (14, 4.3), '$v_o\\,(=v_{AN}-v_{BN})$', BLUE)
    C(d, 'R', (17.6, A_), (17.6, 5), '$R_a$', off=.5); C(d, 'L', (17.6, 5.2), (17.6, 3.2), '$L_a$', off=.5); C(d, 'V', (17.6, B_), (17.6, 3.5), '$e_a$', off=.7, tc=BLUE); BOX(d, 16.6, 1.4, 19.3, 7.2, ls='--', color=GREY, lw=1.6); T(d, (17.9, 7.65), 'DC-motor load')
    cx, cy = 23, 4.3; A(d, (cx - 2.4, cy), (cx + 2.6, cy), lw=1.6); A(d, (cx, cy - 2.4), (cx, cy + 2.6), lw=1.6); T(d, (cx + 2.9, cy - .4), '$v_o$', BLUE); T(d, (cx - .35, cy + 2.7), '$i_o$', RED, 'right'); T(d, (cx - .3, cy - .4), '0'); [T(d, (cx + p * 1.25, cy + q * 1.25), '\u00d7', fs=22) for p in (1, -1) for q in (1, -1)]; return d

# ---------- PWM of the full bridge (one period = 1, triangle rises through zero at t = 0) ----------
tri = lambda t: 1 - 4 * np.abs(((t - .75) % 1) - .5)
def lvl(ax, x, y0, y1, s, right=True, color=INK): ax.annotate('', (x, y1), (x, y0), arrowprops=dict(arrowstyle='<|-|>', color=color, lw=1.1, mutation_scale=11, shrinkA=0, shrinkB=0)); ax.text(x + (.015 if right else -.015), (y0 + y1) / 2, s, ha='left' if right else 'right', va='center', color=color)
def sq(ax, t, v, n, col=BLUE, y=(0, 1), sh=True): ax.plot(t, v, color=col); shade(ax, t, v, color=col, alpha=.12) if sh else None; axis(ax, n, '$t$', x=(t[0], t[-1]), y=y, color=col)
def zero(ax, x): ax.annotate('0', (x, 0), (-8, 0), textcoords='offset points', ha='right', va='center')
def guides(axs, xs, tops=None):
    f = axs[0].figure
    for k, ax in enumerate(axs):
        y0, y1 = ax.get_ylim(); ax.patch.set_visible(False)
        for x in xs: ax.plot([x, x], [y0 if k < len(axs) - 1 else 0, (tops or y1) if k == 0 else y1 * 1.25], color=GREY, lw=1, ls=(0, (4, 4)), zorder=0, clip_on=False)
        ax.set_ylim(y0, y1)
def ax_left(ax, n, x0, x1, y0, y1, color=BLUE):
    """time axis that starts at a negative time: name at the left end"""
    s = dict(arrowstyle='-|>', color=INK, lw=1.4, mutation_scale=15, shrinkA=0, shrinkB=0); ax.set_xlim(x0 - .02, x1 + .09); ax.set_ylim(y0, y1); ax.annotate('', (x1 + .07, 0), (x0, 0), arrowprops=s); ax.annotate('$t$', (x1 + .07, 0), (6, -4), textcoords='offset points', va='top'); zero(ax, x0)
    if n: ax.annotate(n, (x0, 1), (-24, 0), textcoords='offset points', ha='right', va='center', color=color)
VC = .6; X0, X1 = -.18, 1.45; tb = np.linspace(X0, X1, 12000); an = (tri(tb) < VC) * 1.
def dimx(ax, a, b, y, s, **k): dim(ax, a, b, y, s, **k)
def onoff(ax, t, v, col=BLUE): ax.plot(t, v, color=col); shade(ax, t, v, color=col, alpha=.12)
@fig('EE464/bipolar1')
def bipolar1():
    f, (a, b, c) = waves(3, w=9.2, h=2.2, ratios=[2.3, 1, 1]); a.plot(tb, tri(tb), color=INK); a.plot([X0, X1], [VC, VC], color=RED); ax_left(a, '', X0, X1, -1.75, 1.3); a.text(.88, VC + .08, r'$v_{control}$', color=RED, ha='center', va='bottom'); a.text(.285, 1.02, r'$\hat{V}_{tri}$'); a.text(.62, -.62, r'$v_{tri}$', ha='left') if 0 else None; a.text(-.015, .1, '$t=0$', ha='right')
    dimx(a, 0, .15, -.32, '$t_1$', above=False); dimx(a, .35, .5, -.32, '$t_1$', above=False); dimx(a, .5, 1, .16, '$T_s/2$'); dimx(a, 0, 1, -1.35, r'$T_s=1/f_s$'); [a.plot([q, q], [-1.5, 0], color=GREY, lw=1, ls=(0, (4, 4)), zorder=0) for q in (0, 1)]; a.plot([.5, .5], [-.45, .25], color=GREY, lw=1, ls=(0, (4, 4)), zorder=0)
    for ax, v, n in ((b, an, '$v_{AN}$'), (c, 1 - an, '$v_{BN}$')): onoff(ax, tb, v); ax_left(ax, n, X0, X1, -.12, 1.25)
    lvl(b, .6, 0, 1, '$V_d$'); lvl(c, .25, 0, 1, '$V_d$'); guides((a, b, c), (.15, .35, 1.15, 1.35), VC); return f
@fig('EE464/bipolar2')
def bipolar2():
    f, (a, b, c) = waves(3, w=9.2, h=2.1, ratios=[1, 1, 2.6])
    for ax, v, n in ((a, an, '$v_{AN}$'), (b, 1 - an, '$v_{BN}$')): onoff(ax, tb, v); ax_left(ax, n, X0, X1, -.12, 1.25)
    vo = 2 * an - 1; onoff(c, tb, vo); ax_left(c, '', X0, X1, -2.35, 1.2); c.annotate('$v_o$\n$(=v_{AN}-v_{BN})$', (X0, .85), (-24, 0), textcoords='offset points', ha='right', va='center', color=BLUE); c.plot([X0, X1], [VC, VC], color=PURPLE, ls=(0, (6, 4)), lw=1.8); lvl(a, .6, 0, 1, '$V_d$'); lvl(b, .25, 0, 1, '$V_d$'); lvl(c, .55, 0, VC, '$V_o$', color=PURPLE); lvl(c, .8, 0, 1, '$V_d$'); lvl(c, 1.1, -1, 0, '$-V_d$', right=False)
    for x0, x1, s, y in ((.15, .35, '$(T_{A-},\\,T_{B+})$', -1.85), (.35, 1.15, '$(T_{A+},\\,T_{B-})$', -1.42), (1.15, 1.35, '$(T_{A-},\\,T_{B+})$', -1.85)): c.annotate('', (x1, -1.4), (x0, -1.4), arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=1.1, mutation_scale=11, shrinkA=0, shrinkB=0)); c.text((x0 + x1) / 2, y - (.12 if y > -1.5 else 0), s, ha='center', va='center' if y < -1.5 else 'top')
    c.annotate('On-state:', (X0, -1.85), (-24, 0), textcoords='offset points', ha='right', va='center') ; guides((a, b, c), (.15, .35, 1.15, 1.35)); [c.plot([q, q], [-1.55, 0], color=GREY, lw=1, ls=(0, (4, 4)), zorder=0) for q in (.15, .35, 1.15, 1.35)]; return f
VU = .45; U0, U1 = -.25, 1.75; tu = np.linspace(U0, U1, 14000); uA, uB = (tri(tu) < VU) * 1., (tri(tu) < -VU) * 1.; t1 = VU / 4
@fig('EE464/unipolar1')
def unipolar1():
    f, (a, b, c) = waves(3, w=11, h=2.1, ratios=[2.4, 1, 1]); a.plot(tu, tri(tu), color=INK); a.plot([U0, U1], [VU, VU], color=RED); a.plot([U0, U1], [-VU, -VU], color=ORANGE); ax_left(a, '', U0, U1, -1.5, 1.25); a.text(1.0, VU + .07, r'$v_{control}$', color=RED, ha='center', va='bottom'); a.text(1.36, -VU - .08, r'$-v_{control}$', color=ORANGE, ha='center', va='top'); a.text(.23, 1.02, r'$\hat{V}_{tri}$', ha='right'); note(a, r'$v_{tri}$', (.32, .72), (.45, .95)); a.text(.006, -.05, '$t=0$', ha='left', va='top', fontsize=14)
    E_ = [k * .5 + q * t1 for k in range(4) for q in (-1, 1)]
    for k in range(3): dim(a, k * .5 - t1, k * .5, -1.2, '$t_1$'); dim(a, k * .5, k * .5 + t1, -1.2, '$t_1$'); a.plot([k * .5] * 2, [-1.3, 0], color=GREY, lw=1, ls=(0, (4, 4)), zorder=0)
    for ax, v, n in ((b, uA, '$v_{AN}$'), (c, uB, '$v_{BN}$')): onoff(ax, tu, v); ax_left(ax, n, U0, U1, -.12, 1.25)
    lvl(b, .55, 0, 1, '$V_d$'); lvl(c, .75, 0, 1, '$V_d$'); guides((a, b, c), [q for q in E_ if q < 1.2], VU); return f
@fig('EE464/unipolar2')
def unipolar2():
    f, (a, b, c) = waves(3, w=11, h=2.1, ratios=[1, 1, 2.7]); vo = uA - uB
    for ax, v, n in ((a, uA, '$v_{AN}$'), (b, uB, '$v_{BN}$')): onoff(ax, tu, v); ax_left(ax, n, U0, U1, -.12, 1.25)
    onoff(c, tu, vo); ax_left(c, '', U0, U1, -1.75, 1.5); c.annotate('$v_o$\n$(=v_{AN}-v_{BN})$', (U0, .75), (-24, 0), textcoords='offset points', ha='right', va='center', color=BLUE); c.plot([U0, U1], [VU, VU], color=PURPLE, ls=(0, (6, 4)), lw=1.8); lvl(a, .55, 0, 1, '$V_d$'); lvl(b, .75, 0, 1, '$V_d$'); lvl(c, .2, 0, VU, '$V_o$', color=PURPLE); lvl(c, .5, 0, 1, '$V_d$'); [dim(c, k - t1, k + t1, 1.12, '$2t_1$') for k in (0, .5)]
    st = [(-t1, t1, '+', '-'), (t1, .5 - t1, '-', '-'), (.5 - t1, .5 + t1, '+', '-'), (.5 + t1, 1 - t1, '+', '+'), (1 - t1, 1 + t1, '+', '-')]
    for k, (x0, x1, p, q) in enumerate(st): c.annotate('', (x1, -.2), (x0, -.2), arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=1.1, mutation_scale=11, shrinkA=0, shrinkB=0)); c.text((x0 + x1) / 2, -.46 - .34 * (k % 2), f'$(T_{{A{p}}},T_{{B{q}}})$', ha='center', va='center', fontsize=15)
    c.annotate('On-state:', (U0, -.46), (-24, 0), textcoords='offset points', ha='right', va='center'); dim(c, t1, 1 + t1, -1.5, '$T_s$'); E_ = [k * .5 + q * t1 for k in range(4) for q in (-1, 1)]; guides((a, b, c), [q for q in E_ if q < 1.7]); [c.plot([q, q], [-1.6 if q in (t1, 1 + t1) else -.3, 0], color=GREY, lw=1, ls=(0, (4, 4)), zorder=0) for q in E_ if q < 1.7]; return f
@fig('EE464/bipolar_unipolar_ripple')
def ripple():
    f, ax = plot(9, 5.4, r'$V_o\,/\,V_d$', r'$V_{r,rms}\,/\,V_d$'); x = np.linspace(-1, 1, 1001); ax.plot(x, np.sqrt(1 - x**2), color=RED); ax.plot(x, np.sqrt(np.clip(abs(x) - x**2, 0, 1)), color=BLUE, ls=(0, (6, 3))); ax.set_xlim(-1.02, 1.05); ax.set_ylim(0, 1.09); ax.set_xticks([-1, -.5, 0, .5, 1]); ax.set_yticks([.25, .5, .75, 1]); ax.set_yticklabels(['0.25', '0.50', '0.75', '1.0'])
    ax.text(.62, .86, '(a) bipolar', color=RED, ha='left'); ax.text(0, .4, '(b) unipolar', color=BLUE, ha='center'); return f

# ---------- pictures from the web that are gone or poor ----------
def bb(on):
    d = circ(.5); h = 5; C(d, 'V', (0, 0), (0, h), '$V_s$', off=.75, side=-1, tc=BLUE); S = dict(color=RED, lw=3.2)
    if on: W(d, (0, 3.1), (0, h), (3.6, h), (3.6, 3.6), **S); W(d, (3.6, 1.4), (3.6, 0), (0, 0), (0, 1.9), **S); I(d, (1.8, h + .4), 'r', '$I_s$'); T(d, (2.7, 3.6), '+', BLUE); T(d, (2.7, 1.4), '\u2212', BLUE); W(d, (7.4, h), (11, h), **S); W(d, (3.6, 0), (7.4, 0)); W(d, (7.4, 0), (11, 0), **S)
    else: W(d, (0, h), (1.4, h)); O(d, (1.5, h)); W(d, (0, 0), (3.6, 0)); W(d, (3.6, h), (11, h), **S); W(d, (3.6, 0), (11, 0), **S); T(d, (2.7, 3.6), '\u2212', BLUE); T(d, (2.7, 1.4), '+', BLUE)
    C(d, 'L', (3.6, h), (3.6, 0), '', color=RED); T(d, (2.95, 2.5), '$L$', ha='right') if 1 else None; I(d, (4.25, 3.9), 'd', '$I_L$'); C(d, 'C', (7.4, h), (7.4, 0), '$C$', off=.55, color=RED, tc=INK); T(d, (6.6, 3.3), '\u2212', BLUE); T(d, (6.5, 2.5), '$v_C$', BLUE); T(d, (6.6, 1.7), '+', BLUE); I(d, (7.85, .95) if on else (7.85, 4), 'd' if on else 'u', '$I_C$'); W(d, (11, h), (11, 3.6), color=RED, lw=3.2); W(d, (11, 1.4), (11, 0), color=RED, lw=3.2); BOX(d, 10.1, 1.4, 11.9, 3.6, 'Load', z=2); V(d, (12.7, .7), (12.7, 4.3), '$V_o$'); N(d, (3.6, 0), (7.4, 0)) if on else N(d, (3.6, 0), (7.4, 0), (7.4, h)); return d
@fig('EE464/A13_buckboost_on')
def bb_on(): return bb(True)
@fig('EE464/A13_buckboost_off')
def bb_off(): return bb(False)
@fig('EE464/A13_half_wave_thyristor')
def half_wave():
    d = circ(.5); 
    for k, (n, y) in enumerate((('A', 6), ('B', 4), ('C', 2))): O(d, (0, y)); T(d, (-.3, y), f'$v_{{{n}N}}$', PHASE[k], 'right'); W(d, (.12, y), (1.6, y)); C(d, 'SCR', (1.6, y), (4.2, y), f'$S_{k + 1}$', off=.75); W(d, (4.2, y), (4.8, y))
    W(d, (4.8, 6), (4.8, 2)); N(d, (4.8, 4)); W(d, (4.8, 4), (9.6, 4), (9.6, 2.9)); I(d, (7.2, 4.4), 'r', '$i_o$'); BOX(d, 9.1, .9, 10.1, 2.9); T(d, (10.4, 1.9), 'Load', ha='left'); W(d, (9.6, .9), (9.6, -.6), (.12, -.6)); O(d, (0, -.6)); T(d, (-.3, -.6), '$N$', ha='right'); V(d, (7.6, 3.4), (7.6, 0), '$v_o$'); return d
def quad(d, cx, cy, qs):
    s = 1.5; [POLY(d, [(cx, cy), (cx + p * s, cy), (cx + p * s, cy + q * s), (cx, cy + q * s)], '#f7d3d9') for p, q in qs]; A(d, (cx - 1.9, cy), (cx + 2.1, cy), lw=1.6, z=.24); A(d, (cx, cy - 1.7), (cx, cy + 2.1), lw=1.6, z=.24); T(d, (cx + 2.2, cy - .45), '$i_o$', RED); T(d, (cx - .25, cy + 2.1), '$V_o$', BLUE, 'right')
    for p, q, n in ((1, 1, 'I'), (-1, 1, 'II'), (-1, -1, 'III'), (1, -1, 'IV')): T(d, (cx + p * .8, cy + q * .8), n, INK if (p, q) in qs else LIGHT)
def rle(d, x, h): C(d, 'R', (x, h), (x, h - 1.9), '$R$', off=.45); C(d, 'L', (x, h - 1.6), (x, h - 3.8), '$L$', off=.5); C(d, 'B', (x, 0), (x, h - 3.6), '$E$', off=.7)
@fig('EE464/A13_chopper_a')
def chopper_a():
    d = circ(.46); h = 5.6; W(d, (0, h), (1.6, h)); W(d, (1.6, h), (2.7, h + .75), lw=2.6); N(d, (1.6, h)); O(d, (2.9, h)); W(d, (3.02, h), (9.4, h)); BOX(d, 1.1, h - .55, 3.4, h + 1.05, ls='--', color=ORANGE); T(d, (2.25, h + 1.5), 'CH'); W(d, (0, 0), (9.4, 0)); O(d, (0, h), (0, 0)); V(d, (.1, h - .6), (.1, .6), '$V_s$'); C(d, 'D', (5, 0), (5, h), '$D$', off=.5, side=-1); N(d, (5, h), (5, 0)); I(d, (7.6, h + .4), 'r', '$i_o$'); V(d, (7.4, h - .6), (7.4, .6), '$V_o$'); rle(d, 9.4, h); quad(d, 14.2, 2.8, [(1, 1)]); return d
@fig('EE464/A13_chopper_b')
def chopper_b():
    d = circ(.46); h = 5.6; C(d, 'D', (3.6, h), (.2, h), '$D$', off=.65); W(d, (0.1, h), (.2, h)); W(d, (3.6, h), (9.4, h)); W(d, (0.1, 0), (9.4, 0)); O(d, (0, h), (0, 0)); V(d, (.1, h - .6), (.1, .6), '$V_s$'); SW(d, (4.4, h), (4.4, 0), side=1); BOX(d, 3.8, 1.9, 5.4, 3.7, ls='--', color=ORANGE); T(d, (3.6, 2.8), 'CH', ha='right'); N(d, (4.4, h), (4.4, 0)); I(d, (7.6, h + .4), 'r', '$i_o$'); V(d, (7.4, h - .6), (7.4, .6), '$V_o$'); rle(d, 9.4, h); quad(d, 14.2, 2.8, [(-1, 1)]); return d
@fig('EE464/A13_chopper_c')
def chopper_c():
    d = circ(.46); h = 5.6; H = 9.6; W(d, (0, H), (5, H)); W(d, (0, 0), (9.6, 0)); O(d, (0, H), (0, 0)); V(d, (.1, H - .6), (.1, .6), '$V_s$')
    for y0, y1, c, q in ((h, H, 'CH$_1$', '$D_2$'), (0, h, 'CH$_2$', '$D_1$')): m = (y0 + y1) / 2; SW(d, (2.8, y1), (2.8, y0), side=1); BOX(d, 2.2, m - .9, 3.8, m + .9, ls='--', color=ORANGE); T(d, (2, m), c, ha='right'); C(d, 'D', (5, y0), (5, y1), q, off=.5)
    W(d, (2.8, h), (9.6, h)); N(d, (2.8, h), (5, h), (2.8, H), (2.8, 0), (5, 0)); I(d, (7.6, h + .4), 'r', '$i_o$'); V(d, (7.6, h - .6), (7.6, .6), '$V_o$'); rle(d, 9.6, h); quad(d, 14.4, 4.4, [(1, 1), (-1, 1)]); return d
@fig('EE464/A13_pwm_generator')
def pwm_generator():
    d = circ(.5); BOX(d, 1.6, 0, 4.4, 2); p = [(2, .4), (2.4, 1.6), (2.8, .4), (3.2, 1.6), (3.6, .4), (4, 1.6)]; W(d, *p); T(d, (3, -.45), 'Triangular carrier'); W(d, (4.4, 1), (5.8, 1), (5.8, 3), (6.8, 3)); T(d, (0, 7), '$V+$'); C(d, 'R', (0, 6.6), (0, 3.4)); GND(d, (0, 3.4)); A(d, (6.8, 5), (.28, 5)) if 0 else W(d, (.45, 5), (6.8, 5)); head(d, (1.2, 5), (.2, 5), color=INK); T(d, (3.6, 5.45), '$V_{ref}$ (constant)', RED)
    W(d, (6.8, 5.8), (6.8, 2.2), (9.6, 4), (6.8, 5.8)); T(d, (7.3, 5), '+'); T(d, (7.3, 3), '\u2212'); A(d, (9.6, 4), (11.6, 4)); BOX(d, 11.6, 2.8, 15.6, 5.2); W(d, (12, 3.3), (12.5, 3.3), (12.5, 4.7), (13.3, 4.7), (13.3, 3.3), (14.1, 3.3), (14.1, 4.7), (14.9, 4.7), (14.9, 3.3), (15.2, 3.3), color=BLUE); T(d, (13.6, 2.35), 'PWM output'); return d
@fig('EE464/A13_sine_pwm')
def sine_pwm():
    f, ax = waves(1, w=11, h=4.2); t = np.linspace(-.04, 1.04, 30000); r = np.sin(2 * np.pi * t); c = 4 * np.abs((15 * t + .25) % 1 - .5) - 1; m = .97; s = np.where(m * r > c, 1., -1.); ax.plot(t, s, color=BLUE, lw=2); shade(ax, t, s, color=BLUE, alpha=.1); ax.plot(t, m * r, color=RED, lw=3); ax.set_xlim(-.05, 1.12); ax.set_ylim(-1.12, 1.35); ax.annotate('', (1.09, 0), (-.04, 0), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.4, mutation_scale=15)); ax.text(1.1, -.12, '$t$', va='top'); ax.text(.25, 1.08, 'reference', color=RED, ha='center'); ax.text(.75, 1.08, 'PWM output', color=BLUE, ha='center'); ymark(ax, 1, '$+V_d$', -.04); ymark(ax, -1, '$-V_d$', -.04); return f

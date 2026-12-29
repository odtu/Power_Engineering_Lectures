"""EE463/02 introduction and EE463/03 basics."""
from A10_kit import *

@fig('EE463/laptop_charger')
def laptop():
    d = circuit(); P = px(40)
    W(d, P(101, 180), P(101, 121), P(187, 121)); AR(d, P(101, 121), P(150, 121), color=RED); W(d, P(101, 220), P(101, 279), P(187, 279)); ac(d, P(101, 200))
    T(d, P(74, 200), '$v_{ac}(t)$', BLUE, 'right'); T(d, P(140, 145), '$i_{ac}(t)$', RED); T(d, P(12, 318), 'ac line input\n85\u2013265 Vrms', ha='left')
    W(d, P(292, 121), P(404, 121)); W(d, P(292, 279), P(430, 279)); bat(d, P(345, 121), P(345, 279), 2); T(d, P(345, 322), 'Lithium\nbattery')
    hopy(d, P(404, 42), P(404, 292), [P(0, 279)[1]]); hopy(d, P(430, 101), P(430, 351), [P(0, 167)[1], P(0, 292)[1]]); dot(d, P(345, 121), P(345, 279), P(404, 121), P(404, 167), P(430, 226), P(430, 279))
    for y in (42, 167, 292): W(d, P(404, y), P(470, y)); W(d, P(430, y + 59), P(470, y + 59)); W(d, P(561, y), P(607, y)); W(d, P(561, y + 59), P(607, y + 59))
    g = dict(ls=DASH, lw=1.5, color=GREY, z=.22)
    W(d, P(752, 219), P(775, 219), ls=DASH, lw=1.5, color=GREY); AR(d, P(775, 219), P(775, 134), P(515, 134), P(515, 114), **g); AR(d, P(775, 259), P(515, 259), P(515, 239), **g); AR(d, P(775, 219), P(775, 384), P(239, 384), P(239, 305), **g); AR(d, P(515, 384), P(515, 364), **g)
    B(d, P(187, 101), P(292, 305), 'Charger\n\nPWM\nrectifier'); B(d, P(470, 29), P(561, 114), 'Inverter'); B(d, P(470, 154), P(561, 239), 'Buck\nconverter'); B(d, P(470, 279), P(561, 364), 'Boost\nconverter')
    B(d, P(607, 29), P(726, 114), 'Display\nbacklighting'); B(d, P(607, 148), P(752, 192), 'Microprocessor'); B(d, P(607, 192), P(752, 246), 'Power\nmanagement'); B(d, P(607, 279), P(693, 364), 'Disk\ndrive'); return d

@fig('EE463/electric_car')
def car():
    d = circuit(); P = px(34); S = 16
    Yt, Yb = P(0, 192)[1], P(0, 301)[1]
    for y in (210, 246, 283): W(d, P(82, y), P(138, y))
    T(d, P(74, 226), r'3$\phi$ ac line', ha='right', fs=S); T(d, P(74, 262), '50/60 Hz', ha='right', fs=S)
    hopx(d, P(229, 192), P(556, 192), [P(420, 0)[0], P(543, 0)[0]], r=.2); W(d, P(556, 192), P(556, 228), P(574, 228)); hopx(d, P(229, 301), P(556, 301), [P(370, 0)[0], P(497, 0)[0]], r=.2); W(d, P(556, 301), P(556, 265), P(574, 265))
    bat(d, P(293, 192), P(293, 301), 2); T(d, P(293, 174), 'battery', fs=S); T(d, P(262, 207), '+', BLUE); T(d, P(262, 286), '\u2212', BLUE); T(d, P(262, 246), '$v_b$', BLUE)
    for x, up in ((370, 1), (420, 0), (497, 1), (543, 0)): W(d, P(x, 174), P(x, 320)); dot(d, P(x, 192 if up else 301))
    dot(d, P(293, 192), P(293, 301))
    g = dict(ls=DOT, lw=1.6, color=GREY, z=.22)
    AR(d, P(765, 201), P(793, 201), P(793, 151), P(615, 151), P(615, 215), **g); AR(d, P(615, 151), P(566, 151), P(566, 246), P(334, 246), P(334, 337), P(184, 337), P(184, 310), **g)
    for x in (395, 520): AR(d, P(x, 174), P(x, 320), both=True, **g)
    T(d, P(690, 137), 'control bus', fs=S)
    for x in (353, 479):
        for y0, y1, wheel in ((110, 29, -1), (320, 402, 1)):
            for k in (18, 41, 64): W(d, P(x + k, 92 if wheel < 0 else 384), P(x + k, 110 if wheel < 0 else 402))
            B(d, P(x, y0), P(x + 82, y0 + 64), 'Inverter', fs=S); B(d, P(x, y1), P(x + 82, y1 + 64), 'ac machine', fs=S)
            y = 29 if wheel < 0 else 466; seg(d, SegP([P(*q) for q in ((x + 37, y), (x + 37, y + 14 * wheel), (x + 18, y + 14 * wheel), (x + 18, y + 24 * wheel), (x + 64, y + 24 * wheel), (x + 64, y + 14 * wheel), (x + 45, y + 14 * wheel), (x + 45, y))], fill=LIGHT, color=INK, lw=1.8))
    B(d, P(138, 183), P(229, 310), 'Battery\ncharger', fs=S); B(d, P(574, 215), P(656, 278), 'DC-DC\nconverter', fs=S); B(d, P(690, 169), P(772, 233), '\u00b5P system\ncontroller', fs=S); B(d, P(690, 255), P(772, 319), 'Vehicle\nelectronics', fs=S)
    AR(d, P(656, 246), P(672, 246), P(672, 201), P(690, 201), z=.22); AR(d, P(672, 246), P(672, 287), P(690, 287), z=.22); T(d, P(630, 306), 'Low-voltage\ndc bus', fs=S); T(d, P(346, 393), 'Variable-frequency\nvariable-voltage ac', ha='right', fs=S); return d

def rail_in(d, P, top, bot, x, name='$V_g$\n100 V'):
    W(d, P(x, top + 0), P(x, bot)); dc(d, P(x, (top + bot) / 2)); T(d, P(x - 38, (top + bot) / 2), name, BLUE, 'right')

@fig('EE463/spdt')
def spdt():
    d = circuit(); P = px(48)
    rail_in(d, P, 56, 244, 105); W(d, P(105, 56), P(250, 56)); W(d, P(305, 56), P(420, 56)); W(d, P(105, 244), P(693, 244)); W(d, P(285, 107), P(285, 244)); dot(d, P(285, 244)); spd(d, P(305, 56), P(250, 56), P(285, 107), P(254, 94))
    T(d, P(229, 36), '1'); T(d, P(303, 124), '2'); pol(d, P(377, 150), 3.3, '$v_s(t)$')
    B(d, P(199, 9), P(638, 267), color=GREY, lw=1.6, fill=None, ls=DOT)
    W(d, P(638, 56), P(693, 56), P(693, 110)); R(d, P(693, 100), P(693, 200)); W(d, P(693, 190), P(693, 244)); AR(d, P(638, 56), P(680, 56), color=RED); T(d, P(666, 20), '$I$\n10 A', RED); T(d, P(672, 150), '$R$', ha='right'); pol(d, P(737, 150), 3.3, '$v(t)$\n50 V')
    o, y1, T0, w = (232, 424), 331, 318, 159
    AR(d, P(232, 424), P(232, 292), lw=1.8); AR(d, P(232, 424), P(640, 424), lw=1.8); T(d, P(222, 300), '$v_s(t)$', BLUE, 'right'); T(d, P(640, 442), '$t$')
    W(d, P(232, 331), P(391, 331), P(391, 424), P(550, 424), P(550, 331), P(623, 331), color=BLUE, lw=3.2); W(d, P(232, 377.5), P(640, 377.5), color=GREY, ls=DASH, lw=1.5); T(d, P(648, 377.5), '$V_s = DV_g$', BLUE, 'left'); T(d, P(311, 310), '$V_g$', BLUE); T(d, P(470, 402), '0', BLUE)
    for x in (391, 550): W(d, P(x, 424), P(x, 512), color=GREY, ls=DOT, lw=1.5)
    W(d, P(232, 424), P(232, 512), color=GREY, ls=DOT, lw=1.5)
    for a, b, s in ((232, 391, '$DT_s$'), (391, 550, '$(1-D)T_s$')): AR(d, P(a, 446), P(b, 446), lw=1.4, z=.2, both=True); T(d, P((a + b) / 2, 465), s)
    T(d, P(218, 494), 'Switch position', ha='right')
    for x, s in ((311, '1'), (470, '2'), (590, '1')): T(d, P(x, 494), s)
    return d

@fig('EE463/spdt_lc')
def spdt_lc():
    d = circuit(); P = px(46)
    rail_in(d, P, 55, 226, 92); W(d, P(92, 55), P(225, 55)); L(d, P(275, 55), P(501, 55)); W(d, P(501, 55), P(630, 55)); W(d, P(92, 226), P(630, 226)); W(d, P(258, 105), P(258, 226)); C(d, P(501, 55), P(501, 226)); R(d, P(630, 55), P(630, 226)); dot(d, P(258, 226), P(501, 55), P(501, 226)); spd(d, P(275, 55), P(225, 55), P(258, 105), P(229, 90))
    T(d, P(204, 35), '1'); T(d, P(276, 122), '2'); pol(d, P(340, 140), 2.8, '$v_s(t)$'); T(d, P(388, 82), '$L$'); T(d, P(470, 140), '$C$', ha='right'); T(d, P(609, 140), '$R$', ha='right'); pol(d, P(672, 140), 2.8, '$v(t)$')
    AR(d, P(540, 55), P(612, 55), color=RED); T(d, P(606, 30), '$i(t)$', RED); B(d, P(178, 8), P(580, 247), color=GREY, lw=1.6, fill=None, ls=DOT)
    T(d, P(75, 268), r'$P_{in} \approx 500$ W'); T(d, P(379, 268), '$P_{loss}$ small'); T(d, P(660, 268), '$P_{out} = 500$ W'); return d

@fig('EE463/buck_converter')
def buck():
    d = circuit(); P = px(40)
    W(d, P(101, 72), P(101, 228)); dc(d, P(101, 150)); T(d, P(66, 150), '$v_g$', BLUE, 'right'); W(d, P(101, 72), P(230, 72)); g = mosx(d, P(250, 0)[0], P(0, 72)[1], w=1.05); L(d, P(272, 72), P(452, 72)); W(d, P(452, 72), P(655, 72)); W(d, P(101, 228), P(590, 228))
    D(d, P(328, 228), P(328, 72), True); C(d, P(452, 72), P(452, 228)); W(d, P(590, 72), P(590, 110)); R(d, P(590, 100), P(590, 200)); W(d, P(590, 190), P(590, 228)); AR(d, P(590, 72), P(590, 112), color=RED); T(d, P(568, 98), '$i$', RED); pol(d, P(517, 150), 2.8, '$v$')
    dot(d, P(328, 72), P(328, 228), P(452, 72), P(452, 228), P(590, 72)); hopy(d, g, P(250, 262), [P(0, 228)[1]], r=.16); B(d, P(185, 50), P(491, 242), color=GREY, lw=1.6, fill=None, ls=DOT)
    seg(d, SegP([P(250, 260), P(230, 294), P(270, 294)], fill='white', color=INK, lw=2.2)); AR(d, P(284, 332), P(250, 332), P(250, 294)); T(d, P(222, 276), 'Transistor\ngate driver', ha='right'); T(d, P(236, 322), r'$\delta$', ha='right')
    AR(d, P(655, 72), P(655, 182)); AR(d, P(655, 235), P(655, 332), P(596, 332)); AR(d, P(556, 332), P(511, 332)); AR(d, P(433, 332), P(395, 332)); AR(d, P(576, 432), P(576, 352))
    B(d, P(615, 182), P(695, 235), '$H(s)$'); B(d, P(284, 306), P(395, 358), 'Pulse-width\nmodulator'); B(d, P(433, 306), P(511, 358), '$G_c(s)$'); T(d, P(704, 208), 'Sensor\ngain', ha='left'); T(d, P(626, 314), '$Hv$', BLUE); T(d, P(533, 314), '$v_e$', BLUE); T(d, P(415, 314), '$v_c$', BLUE); T(d, P(540, 276), 'Error\nsignal'); T(d, P(472, 376), 'Compensator')
    x, y = P(576, 332); r = 20 / 40; seg(d, SegC((x, y), r, fill='white', color=INK, lw=2.2)); k = r * .707; W(d, (x - k, y - k), (x + k, y + k), lw=1.6); W(d, (x - k, y + k), (x + k, y - k), lw=1.6); T(d, (x + .26, y), '\u2212', fs=13); T(d, (x, y - .27), '+', fs=13)
    T(d, P(562, 412), 'Reference\ninput', ha='right'); T(d, P(584, 426), '$v_{ref}$', BLUE, 'left')
    AR(d, P(138, 422), P(138, 345), lw=1.6, z=.2); AR(d, P(138, 422), P(272, 422), lw=1.6, z=.2); W(d, P(138, 384), P(177, 384), P(177, 422), P(204, 422), P(204, 384), P(243, 384), P(243, 422), lw=2.4); T(d, P(130, 350), r'$\delta(t)$', ha='right', fs=15); T(d, P(172, 440), '$dT_s$', fs=15); T(d, P(210, 440), '$T_s$', fs=15); T(d, P(268, 440), '$t$', fs=15); AR(d, P(234, 346), P(208, 366), lw=1.5, z=.2)
    T(d, P(101, 24), 'Power\ninput'); T(d, P(338, 24), 'Switching converter'); T(d, P(590, 24), 'Load'); return d

@fig('EE463/single_phase_inverter')
def inverter():
    d = circuit(); P = px(44)
    W(d, P(59, 20), P(59, 176)); dc(d, P(59, 98)); T(d, P(30, 98), '$V_g$', BLUE, 'right'); W(d, P(59, 20), P(618, 20), P(618, 73)); W(d, P(59, 176), P(618, 176), P(618, 123)); W(d, P(182, 20), P(182, 73)); W(d, P(182, 176), P(182, 123)); dot(d, P(182, 20), P(182, 176))
    L(d, P(227, 98), P(373, 98)); W(d, P(373, 98), P(373, 72)); C(d, P(373, 72), P(528, 72)); W(d, P(528, 72), P(528, 128)); R(d, P(373, 128), P(528, 128)); W(d, P(373, 98), P(373, 128)); W(d, P(528, 98), P(573, 98)); dot(d, P(373, 98), P(528, 98)); polx(d, P(450, 99), 2.3, '$v(t)$'); T(d, P(450, 156), 'load')
    spd(d, P(227, 98), P(182, 73), P(182, 123), P(180, 84)); spd(d, P(573, 98), P(618, 73), P(618, 123), P(620, 112)); T(d, P(162, 64), '1'); T(d, P(162, 132), '2'); T(d, P(638, 64), '2'); T(d, P(638, 132), '1')
    T(d, P(400, 36), '$v_s(t)$', BLUE); T(d, P(246, 72), '+', BLUE); T(d, P(556, 72), '\u2212', BLUE); AR(d, P(366, 38), P(260, 66), lw=1.4, z=.2, color=BLUE); AR(d, P(434, 38), P(542, 66), lw=1.4, z=.2, color=BLUE)
    m, N = .78, 11; t = np.linspace(0, 1, 6000); ref = -m * np.cos(2 * np.pi * t); tri = 2 * np.abs(2 * ((t * N) % 1) - 1) - 1; v = np.where(ref > tri, 1, -1); X, Y = (lambda k: 66 + 540 * k), (lambda k: 330 - 78 * k)
    AR(d, P(66, 425), P(66, 200), lw=1.8); AR(d, P(66, 330), P(632, 330), lw=1.8); q = [P(X(t[0]), Y(v[0]))]
    for i in np.flatnonzero(np.diff(v)): q += [P(X(t[i]), Y(v[i])), P(X(t[i]), Y(v[i + 1]))]
    W(d, *q, P(X(1), Y(v[-1])), color=BLUE, lw=2.2); W(d, *[P(X(a), Y(b)) for a, b in zip(t[::60], ref[::60])], color=RED, ls=DASH, lw=2.4); T(d, P(56, 208), '$v_s(t)$', BLUE, 'right'); T(d, P(630, 348), '$t$'); T(d, P(56, 330), '0', ha='right'); T(d, P(56, 252), '$V_g$', BLUE, 'right'); T(d, P(56, 408), '$-V_g$', BLUE, 'right'); return d

@fig('EE463/ideal_switch')
def ideal():
    d = circuit(); W(d, (0, 0), (2.5, 0), lw=4.5); W(d, (5.7, 0), (8.2, 0), lw=4.5); W(d, (5.4 - .3 * .796, .3 * .605), (3.1, 1.75), lw=4.5)
    for x in (2.8, 5.4): seg(d, SegC((x, 0), .3, fill='white', color=INK, lw=4))
    return d

@fig('EE463/inductor_volt_seconds')
def volt_sec():
    T0, t0 = .1, 29.0; t = np.linspace(29, 31.5, 25001); off = np.where(t >= 30, .24, 0); v = np.where(((t - t0) % T0) < T0 / 2, 10, -10) + off
    i = np.cumsum(v) * (t[1] - t[0]) * 1e-3 / 1e-7 / 1e3; i -= (i[:9000].max() + i[:9000].min()) / 2; avg = np.where(t < 30, 0, .24 * (t - 30) * 1e-3 / 1e-7 / 1e3)
    f, (a, b) = plt.subplots(2, 1, figsize=(9.6, 6.6), sharex=True, gridspec_kw=dict(hspace=.12, height_ratios=(1, 1.2)))
    for ax in (a, b): ax.grid(color=SOFT, lw=1.2); ax.set_axisbelow(True); ax.spines[['top', 'right']].set_visible(False); ax.axvline(30, color=INK, lw=2.2, ls=(0, (5, 3))); ax.axhline(0, color=GREY, lw=1.1)
    a.plot(t, v, color=BLUE, lw=1.8); a.set_yticks([-10, -5, 0, 5, 10]); a.set_ylim(-12, 12.5); a.set_ylabel('Voltage (V)', color=BLUE); b.set_xlim(29, 31.5)
    b.plot(t, i, color=RED, lw=1.8); b.plot(t, avg, color=GREEN, lw=3.4); b.set_ylabel('Current (kA)', color=RED); b.set_xlabel('Time (ms)'); b.set_yticks([-2, 0, 2, 4, 6]); b.set_ylim(-3.2, 6.9); b.set_xticks([29, 29.5, 30, 30.5, 31, 31.5])
    a.text(29.5, 13.2, 'Volt-seconds balanced', ha='center', va='bottom'); a.text(30.75, 13.2, 'Volt-seconds not balanced', ha='center', va='bottom'); b.annotate('Average value\nof the current', (30.92, 2.2), (31.12, -1.9), color=GREEN, ha='center', va='center', arrowprops=dict(arrowstyle='-|>', color=GREEN, lw=1.6)); return f

def curve(fn, x, y, xt, yt, n=4000, w=9, h=4, lw=2.4):
    f, ax = plt.subplots(figsize=(w, h)); t = np.linspace(*x, n); ax.plot(t, fn(t), color=BLUE, lw=lw); ax.spines[['top', 'right']].set_visible(False); ax.spines['left'].set_position(('data', 0)); ax.spines['bottom'].set_position(('data', 0)); ax.grid(color=SOFT, lw=1.2); ax.set_axisbelow(True)
    ax.set_xlim(*x); ax.set_ylim(*y); ax.set_xticks(xt); ax.set_yticks(yt); ax.annotate('$x$', (1, 0), (12, 0), xycoords=('axes fraction', 'data'), textcoords='offset points', va='center')
    for s in ax.get_xticklabels() + ax.get_yticklabels(): s.set_fontsize(15); s.set_bbox(dict(fc='white', ec='none', pad=.8, alpha=.8))
    return f
@fig('EE463/sin1')
def sin1(): return curve(lambda x: 5 + .5 * np.sin(x), (-3, 102), (0, 6.6), range(10, 101, 10), (2, 4, 6))
@fig('EE463/sin2')
def sin2(): return curve(lambda x: 5 + .25 * np.sin(x) + .25 * np.sin(10 * x), (-3, 102), (0, 6.6), range(10, 101, 10), (2, 4, 6), 9000, lw=1.4)
@fig('EE463/sin4')
def sin4(): return curve(lambda x: np.sin(x) + .3 * np.sin(3 * x), (-.4, 14), (-1.4, 1.4), range(1, 14), (-1, -.5, .5, 1))
@fig('EE463/sin3')
def sin3(): return curve(lambda x: np.sin(x) - .3 * np.sin(3 * x), (-.4, 14), (-1.4, 1.4), range(1, 14), (-1, -.5, .5, 1))

# ---------- in place of pictures from the web ----------
@fig('EE463/A10_efficiency')
def eff():
    p = [6, 12, 24, 36, 42, 48, 61, 73]; f, ax = plot(9, 5.2, 'Output power (W)', 'Efficiency (%)')
    ax.plot(p, [77.6, 79.8, 81.4, 82.5, 83.0, 83.1, 83.3, 83.5], 'o-', color=BLUE, ms=8); ax.plot(p, [74.7, 76.8, 78.1, 78.5, 78.5, 78.5, 78.2, 77.1], 's-', color=RED, ms=8); ax.set_xlim(0, 80); ax.set_ylim(70, 90); ax.set_yticks(range(70, 91, 5))
    ax.text(48, 84.1, 'SiC MOSFET', color=BLUE, ha='center'); ax.text(48, 76.7, 'Si MOSFET', color=RED, ha='center'); ax.annotate('', (73, 83.1), (73, 77.5), arrowprops=dict(arrowstyle='<|-|>', color=GREEN, lw=3, mutation_scale=22)); ax.text(71, 80.6, '6 % higher', color=GREEN, ha='right', va='center', fontsize=20)
    ax.text(2, 88.3, 'AC/DC converter, same control IC,\nonly the MOSFET is replaced (ROHM study)', va='center', fontsize=15); return f

@fig('EE463/A10_interdisciplinary')
def inter():
    from matplotlib.patches import Ellipse
    f, ax = canvas(10.4, 5.6, (-.2, 12.6), (0, 7)); c = (6, 3.55)
    for x, y, s in ((1.7, 5.05, 'Circuit\ntheory'), (4.3, 6.1, 'Systems and\ncontrol theory'), (7.7, 6.1, 'Signal\nprocessing'), (10.6, 5.05, 'Simulation and\ncomputing'), (1.4, 3.3, 'Electric\nmachines'), (10.8, 3.3, 'Electronics'), (2.6, 1.45, 'Power\nsystems'), (6, .75, 'Electromagnetics'), (9.5, 1.45, 'Solid state\nphysics')):
        e = np.array([x, y]); u = e - c; k = 1 / np.hypot(u[0] / 1.75, u[1] / 1.15); vec(ax, e, np.array(c) + 1.06 * k * u, lw=1.8); w = 2.9 if len(s) > 14 else 2.1; ax.add_patch(FancyBboxPatch((x - w / 2, y - .5), w, 1, boxstyle='round,pad=0,rounding_size=.08', fc='white', ec=INK, lw=1.8, zorder=5)); ax.text(x, y, s, ha='center', va='center', zorder=6)
    ax.add_patch(Ellipse(c, 3.4, 2.2, fc='#e3eaf5', ec=BLUE, lw=2.2, zorder=3)); ax.text(*c, 'Power\nelectronics', ha='center', va='center', color=BLUE, fontsize=20, zorder=4); return f

@fig('EE463/A10_dpf')
def dpf():
    p = np.radians(40); t = np.linspace(0, 2.35 * np.pi, 900); f, ax = waves(1, 9, 4); ax.plot(t, np.sin(t), color=BLUE); ax.plot(t[t > p], np.sin(t[t > p] - p), color=RED); axis(ax, x=(0, 2.4 * np.pi), y=(-1.45, 1.05))
    ax.text(1.0, 1.1, '$v$', color=BLUE, ha='center'); ax.text(np.pi / 2 + p + .32, 1.06, '$i_1$', color=RED, ha='center'); ymark(ax, 0, '0'); ax.annotate(r'$\phi$', (p, 0), (0, -8), textcoords='offset points', ha='center', va='top')
    for x in (np.pi, np.pi + p): ax.plot([x, x], [.3, -1.4], color=GREY, lw=1.3, ls=(0, (4, 4)))
    dim(ax, np.pi, np.pi + p, -1.25, r'$\phi$', above=False); return f

@fig('EE463/A10_square')
def square():
    f, ax = waves(1, 9, 3.6); t = np.array([0, 0, 1, 1, 2, 2, 3, 3, 4, 4]) * np.pi; v = [0, 1, 1, -1, -1, 1, 1, -1, -1, 0]; ax.plot(t, v, color=RED, lw=3); x = np.linspace(0, 4 * np.pi, 600); ax.plot(x, 4 / np.pi * np.sin(x), color=GREY, lw=2, ls=(0, (5, 4))); axis(ax, '$i_s$', x=(0, 4 * np.pi), y=(-1.35, 1.35), color=RED)
    ymark(ax, 1, '$I_d$', color=RED); ymark(ax, -1, '$-I_d$', color=RED); ax.text(1.5 * np.pi, .4, '$i_{s1}$', ha='center'); ax.plot([1.42 * np.pi, 1.13 * np.pi], [.32, -.45], color=INK, lw=1.1)
    for k, s in ((1, r'$\pi$'), (2, r'$2\pi$'), (3, r'$3\pi$'), (4, r'$4\pi$')): ax.annotate(s, (k * np.pi, 0), (15 if k < 4 else -15, -5), textcoords='offset points', ha='center', va='top', bbox=dict(fc='white', ec='none', pad=.5))
    return f

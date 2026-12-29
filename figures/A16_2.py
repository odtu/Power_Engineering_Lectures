from kit import *
from A16_h import *
from scipy.optimize import fsolve
from matplotlib.patches import FancyArrowPatch

@fig('EE464/zvs')
def zvs():
    d = circ(18); H = 4.4; vsrc(d, (0, 0), (0, H), '$V_s$'); W(d, (0, H), (2.2, H)); contact(d, (2.2, H), (5.2, H), '$S$', (0, 1.15)); E(d, elm.Inductor2, (5.2, H), (7.8, H), '$L_r$'); W(d, (7.8, H), (9.2, H)); E(d, elm.Inductor2, (9.2, H), (11.8, H), '$L_o$'); W(d, (11.8, H), (15.2, H)); W(d, (0, 0), (15.2, 0))
    d += elm.Diode().endpoints((5.2, H - 1.35), (2.2, H - 1.35)); T(d, (3.05, H - .85), '$D_s$'); E(d, elm.Capacitor, (2.2, H - 2.7), (5.2, H - 2.7)); T(d, (4.0, H - 2.2), '$C_r$', ha='left'); W(d, (2.2, H), (2.2, H - 2.7)); W(d, (5.2, H), (5.2, H - 2.7)); T(d, (2.85, H - 3.2), '+', BLUE); T(d, (3.7, H - 3.5), '$v_C$', BLUE)
    d += elm.Diode().endpoints((8.5, 0), (8.5, H)); T(d, (8.0, H / 2), '$D_1$', ha='right'); E(d, elm.Capacitor, (12.9, H), (12.9, 0)); T(d, (12.4, H / 2), '$C_o$', ha='right'); d += elm.Resistor().endpoints((15.2, H), (15.2, 0)); T(d, (15.6, H / 2), '$R_L$', ha='left')
    dot(d, (2.2, H), (5.2, H), (2.2, H - 1.35), (5.2, H - 1.35), *[(x, y) for x in (8.5, 12.9) for y in (0, H)])
    ihead(d, (6.1, H - .5), (7.1, H - .5), '$i_L$', off=(0, -.5)); ihead(d, (10, H - .5), (11, H - .5), '$I_o$', off=(0, -.5)); ihead(d, (13.6, H - .5), (14.6, H - .5), '$I_o$', off=(0, -.5))
    T(d, (9.2, H - 1.1), '+', BLUE); T(d, (9.3, H / 2), '$v_x$', BLUE); T(d, (9.2, 1.1), MIN, BLUE); T(d, (17.4, H - 1), '+', BLUE); T(d, (17.4, H / 2), '$V_o$', BLUE); T(d, (17.4, 1), MIN, BLUE); return d

def base(d, x1=9): vsrc(d, (0, 0), (0, 4), '$V_s$'); W(d, (0, 0), (x1, 0)); isrc(d, (x1, 4), (x1, 0), '$I_o$')
def gap(d, x, txt):
    W(d, (x, 4), (x, 3.3)); W(d, (x, 0), (x, .7)); dot(d, (x, 3.3), (x, .7), open=True); dot(d, (x, 4), (x, 0)); T(d, (x, 2), txt, BLUE)
@fig('EE464/zvs_mode4')
def zvs4():
    d = circ(); base(d); E(d, elm.Inductor2, (0, 4), (6, 4), '$L_r$'); T(d, (1.9, 3.35), '+', BLUE); T(d, (3, 3.2), r'$v_L=0$', BLUE); W(d, (6, 4), (9, 4)); ihead(d, (4.6, 4.45), (5.7, 4.45), '$i_L=I_o$', off=(0, .55)); gap(d, 6, r'$v_x=V_s$'); return d
@fig('EE464/zvs_mode1')
def zvs1():
    d = circ(); base(d); E(d, elm.Capacitor, (0, 4), (3.2, 4), '$C_r$'); T(d, (.95, 3.4), '+', BLUE); T(d, (1.7, 3.1), '$v_C$', BLUE); E(d, elm.Inductor2, (3.2, 4), (6, 4), '$L_r$'); W(d, (6, 4), (9, 4)); gap(d, 6, '$v_x$'); T(d, (6, 2.75), '+', BLUE); T(d, (6, 1.3), MIN, BLUE); return d
@fig('EE464/zvs_mode2')
def zvs2():
    d = circ(); base(d); E(d, elm.Capacitor, (0, 4), (3.2, 4), '$C_r$'); T(d, (.95, 3.4), '+', BLUE); T(d, (1.7, 3.1), '$v_C$', BLUE); E(d, elm.Inductor2, (3.2, 4), (6, 4), '$L_r$'); W(d, (6, 4), (9, 4)); W(d, (6, 4), (6, 0)); dot(d, (6, 4), (6, 0)); ihead(d, (5.2, 4.5), (6.3, 4.5), '$i_L$', off=(0, .5)); T(d, (6.6, 2.9), '+', BLUE); T(d, (7.1, 2), '$v_x=0$', BLUE); return d
@fig('EE464/zvs_mode3')
def zvs3():
    d = circ(); base(d); E(d, elm.Inductor2, (0, 4), (6, 4), '$L_r$'); T(d, (1.9, 3.35), '+', BLUE); T(d, (3, 3.2), r'$v_L=V_s$', BLUE); W(d, (6, 4), (9, 4)); W(d, (6, 4), (6, 0)); dot(d, (6, 4), (6, 0)); ihead(d, (4.7, 4.5), (5.8, 4.5), '$i_L$', off=(0, .5)); T(d, (7.1, 2), '$v_x=0$', BLUE); return d

def zvs_solution(x):
    """zero-voltage-switching cell, x = I_o Z0 / V_s (at least 1): w0 t1, t2, t3 and v_C/V_s, i_L/I_o, v_x/V_s"""
    a = 1 / x; b = a + np.pi + np.arcsin(1 / x); ib = np.cos(b - a); c = b + x * (1 - ib)
    v = lambda t: np.where(t < a, x * t, np.where(t < b, 1 + x * np.sin(t - a), 0)); i = lambda t: np.where(t < a, 1, np.where(t < b, np.cos(t - a), np.minimum(ib + (t - b) / x, 1))); vx = lambda t: np.where(t < a, 1 - x * t, np.where(t < c, 0, 1)); return a, b, c, v, i, vx
@fig('EE464/zvs_waveform')
def zvs_wave():
    x = 1.22; a, b, c, v, i, vx = zvs_solution(x); P = 9.6; t = np.linspace(-3.6, P + 1.5, 4000); s = np.where(t < 0, c + .01, np.where(t > P, t - P, t)); f, ax = bare(9.6, 9.8, (-4.9, 12.4), (-2.6, 12.2)); x0 = -3.6; ys = (8.2, 5, 1.1, -1.7)
    vc = np.where(t < 0, 0, v(s)); ax.plot(t, ys[0] + 1.35 * vc, color=BLUE); ax.plot(t, ys[1] + 1.35 * np.where(t < 0, 1, i(s)), color=RED); u = np.where(t < 0, 1, vx(s)); ax.plot(t, ys[2] + 1.35 * u, color=BLUE)
    for y, h, l, n, k in ((ys[0], 3.6, 0, '$v_C$', BLUE), (ys[1], 2.2, -1.7, '$i_L$', RED), (ys[2], 2.1, 0, '$v_x$', BLUE)): tax(ax, x0, P + 1.8, y, '$t$'); yaxis(ax, y + l, y + h, n, k, x0)
    g = dict(color=GREY, lw=1.2); ax.plot([x0, P + 1.5], [ys[0] + 1.35] * 2, **g); ax.plot([x0, a + np.pi / 2], [ys[0] + 1.35 * (1 + x)] * 2, color=GREY, lw=1.1, ls=(0, (4, 4)))
    for y, n, k in ((ys[0] + 1.35, '$V_s$', BLUE), (ys[0] + 1.35 * (1 + x), '$V_s+I_oZ_0$', BLUE), (ys[1] + 1.35, '$I_o$', RED), (ys[2] + 1.35, '$V_s$', BLUE)): lab(ax, x0 - .2, y, n, k, ha='right')
    for q, n in ((0, '0'), (a, '$t_1$'), (b, '$t_2$'), (c, '$t_3$'), (P, '$T$')):
        guide(ax, q, ys[3], ys[0] + (1.35 if q == a else 0))
        for y in (ys[0], ys[2], ys[3]): lab(ax, q + (.12 if q == a else -.05 if q == 0 else 0), y - .36, n, bbox=dict(fc='white', ec='none', pad=1))
    ax.plot([x0, P + 1.5], [ys[3]] * 2, color=INK, lw=1.2)
    for q0, q1 in ((x0, 0), (b + .5, P)): ax.add_patch(Rectangle((q0, ys[3]), q1 - q0, .75, fc=SOFT, ec=INK, hatch='///', lw=1.2))
    lab(ax, x0 - .2, ys[3] + .37, 'Switch', ha='right'); w = dict(bbox=dict(fc='white', ec='none', pad=2)); lab(ax, 3, ys[3] + .37, 'Open'); lab(ax, (b + .5 + P) / 2, ys[3] + .37, 'Closed', **w); lab(ax, x0 / 2, ys[3] + .37, 'Closed', **w); return f

@fig('EE464/zvs_output_voltage')
def zvs_out():
    f, ax = plot(6.6, 5.8, r'$f_s/f_0$', r'$V_o/V_s$'); G = lambda x: (1 / (2 * x) + np.pi + np.arcsin(1 / x) + x * (1 + np.sqrt(1 - 1 / x ** 2))) / (2 * np.pi)
    for r, n, o in ((.1, '$r=0.10$', (-2, 14)), (.2, '0.20', (4, 9)), (.5, '0.50', (8, 6)), (.8, '0.80', (8, 0)), (.9, '0.90', (8, 8))):
        m = np.linspace(r, .9999, 600); q = (1 - m) / G(m / r); ax.plot(q, m, color=BLUE); ax.annotate(n, (q[0], m[0]), o, textcoords='offset points', va='center', bbox=dict(fc='white', ec='none', pad=1))
    ax.set_xlim(0, 1.03); ax.set_ylim(0, 1.01); ax.set_xticks(np.arange(0, 1.01, .2)); ax.set_yticks(np.arange(0, 1.01, .2)); ax.set_xticks(np.arange(.1, 1, .1), minor=True); ax.set_yticks(np.arange(.1, 1, .1), minor=True); ax.grid(which='minor', color=SOFT, lw=1); return f

def leg(d, x, y0, y1, name=None, dn=None, w=1.7):
    """ideal switch with its diode between y0 and y1"""
    contact(d, (x, y0 + .5), (x, y1 - .5), name, (-.75, .5)); W(d, (x, y0), (x, y0 + .5)); W(d, (x, y1 - .5), (x, y1)); W(d, (x, y0 + .5), (x + w, y0 + .5)); W(d, (x, y1 - .5), (x + w, y1 - .5)); d += elm.Diode().endpoints((x + w, y0 + .5), (x + w, y1 - .5)); dot(d, (x, y0 + .5), (x, y1 - .5))
    if dn: T(d, (x + w + .45, (y0 + y1) / 2), dn, ha='left')
@fig('EE464/series_resonant_inverter')
def sri():
    d = circ(20); vsrc(d, (0, 0), (0, 8.8), r'$V_\mathrm{dc}$', dx=1.15)
    for x in (3, 7): leg(d, x, 0, 3.6); leg(d, x, 5.2, 8.8); W(d, (x, 3.6), (x, 5.2))
    W(d, (0, 8.8), (7, 8.8)); W(d, (0, 0), (7, 0)); hop(d, 3, 10.4, 4.8, [7]); E(d, elm.Inductor2, (10.4, 4.8), (12.6, 4.8), '$L$'); E(d, elm.Capacitor, (12.6, 4.8), (14.6, 4.8), '$C$'); W(d, (7, 4), (10, 4), (10, 1.4), (14.6, 1.4)); d += elm.Resistor().endpoints((14.6, 4.8), (14.6, 1.4)); dot(d, (3, 0), (3, 8.8), (3, 4.8), (7, 4))
    T(d, (9.7, 5.25), '+', BLUE); T(d, (10.6, 4.3), '$v_i$', BLUE); T(d, (10.45, 3.5), MIN, BLUE); T(d, (15.5, 4.2), '+', BLUE); T(d, (15.5, 3.1), '$v_o$', BLUE); T(d, (15.5, 2), MIN, BLUE); return d

@fig('EE464/series_resonant_equivalent')
def sre():
    d = circ(); vsrc(d, (0, 0), (0, 4), r'$\overline{V}_i$'); E(d, elm.Inductor2, (0, 4), (4, 4), r'$j\omega L$'); E(d, elm.Capacitor, (4, 4), (7.4, 4), r'$\dfrac{1}{j\omega C}$'); d += elm.Resistor().endpoints((7.4, 4), (7.4, 0)); W(d, (7.4, 0), (0, 0)); T(d, (8.4, 3.1), '+', BLUE); T(d, (8.4, 2), r'$\overline{V}_o$', BLUE); T(d, (8.4, .9), MIN, BLUE); T(d, (6.75, 2), '$R$'); return d

@fig('EE464/series_resonant_frequency')
def srf():
    f, ax = plot(10, 5.6, r'$\dfrac{\omega_s}{\omega_0}=\dfrac{f_s}{f_0}$', r'$\dfrac{V_o}{V_i}$'); w = np.linspace(.5, 2, 1201)
    for q in (1, 2, 3, 10): h = 1 / np.sqrt(1 + q * q * (w - 1 / w) ** 2); ax.plot(w, h, color=BLUE); ax.annotate(f'$Q={q}$', (2, h[-1]), (8, 0), textcoords='offset points', va='center')
    ax.set_xlim(.4, 2); ax.set_ylim(0, 1.02); ax.set_xticks(np.arange(.4, 2.01, .2)); ax.set_yticks(np.arange(0, 1.01, .2)); ax.set_yticks(np.arange(.1, 1, .2), minor=True); ax.grid(which='minor', color=SOFT, lw=1); ax.yaxis.label.set(rotation=0, ha='right', va='center'); return f

def sw(d, a, b, name=None, lab=(.35, -.55)):
    """Mohan's switch: an arm with an arrow head, hinged at the top a, open contact at b"""
    (x, y0), (_, y1) = a, b; m = (y0 + y1) / 2; W(d, a, (x, m + .55)); W(d, (x, m - .55), b); arr(d, (x, m + .55), (x - .62, m - .5))
    if name: T(d, (x + lab[0], m + lab[1] + .5), name, ha='left')
@fig('EE464/series_resonant_converter')
def src():
    d = circ(17); T1, T0, A, B = 8, 0, 5, 3
    W(d, (0, T1), (6, T1)); W(d, (0, T0), (6, T0)); E(d, elm.Capacitor, (2, T1), (2, B)); E(d, elm.Capacitor, (2, B), (2, T0)); T(d, (.3, T1 - .5), '+', BLUE); T(d, (0, 4), '$V_d$', BLUE); T(d, (.3, .5), MIN, BLUE)
    for y in (5.5, 1.5): T(d, (1.05, y), r'$\dfrac{V_d}{2}$', BLUE); T(d, (1.3, y + 1.3), '+', BLUE); T(d, (1.3, y - 1.25), MIN, BLUE)
    sw(d, (4.2, T1), (4.2, A), '$T_{+}$', (.2, -.45)); sw(d, (4.2, B - .4), (4.2, T0), '$T_{-}$', (.2, -.45)); W(d, (4.2, A), (4.2, B + .2)); W(d, (6, A), (6, B + .2)); d += elm.Diode().endpoints((6, A), (6, T1)); d += elm.Diode().endpoints((6, T0), (6, B - .2)); T(d, (6.5, 6.5), '$D_{+}$', ha='left'); T(d, (6.5, 1.4), '$D_{-}$', ha='left')
    hop(d, 2, 15, B, [4.2, 6]); W(d, (4.2, B - .2), (4.2, B - .4)); W(d, (4.2, A), (8, A)); E(d, elm.Inductor2, (8, A), (10.2, A)); E(d, elm.Capacitor, (10.2, A), (12, A)); W(d, (12, A), (15, A)); T(d, (9.1, A - .6), '$L_r$'); T(d, (11.1, A - .75), '$C_r$'); ihead(d, (8.5, A + .65), (9.6, A + .65), '$i_L$'); T(d, (10.45, A + .6), '+', BLUE); T(d, (11.1, A + .95), '$v_c$', BLUE); T(d, (11.75, A + .6), MIN, BLUE)
    W(d, (7.6, A + 1.6), (12.4, A + 1.6), (12.4, A - 1.3), (7.6, A - 1.3), (7.6, A + 1.6), ls='--', lw=1.4); T(d, (5.1, A + .4), '$A$'); T(d, (2.4, B + .45), '$B$'); T(d, (13.4, A + .55), "$B'$"); T(d, (13.4, B - .55), '$B$')
    W(d, (15, 1), (15, 7), (21.2, 7)); W(d, (15, 1), (21.2, 1)); W(d, (17, 1), (17, 7))
    # bridge legs
    hop(d, 14.9, 17, B, [15])
    for x in (15, 17): d += elm.Diode().endpoints((x, A), (x, 7)); d += elm.Diode().endpoints((x, 1), (x, B))
    E(d, elm.Capacitor, (18.9, 7), (18.9, 1)); d += elm.Resistor().endpoints((21.2, 7), (21.2, 1)); T(d, (19.15, 4.55), '$C_f$', ha='left'); T(d, (21.65, 4), '$R$', ha='left'); T(d, (17.8, 6.2), '+', BLUE); T(d, (17.7, 4), '$V_o$', BLUE); T(d, (17.8, 1.8), MIN, BLUE); ihead(d, (17.2, 7.5), (18.2, 7.5), r'$|i_L|$'); ihead(d, (19.6, 7.5), (20.6, 7.5), '$I_o$')
    dot(d, (2, T1), (2, T0), (2, B), (4.2, T1), (4.2, T0), (4.2, A), (6, A), (15, A), (17, B), (17, 7), (17, 1), (18.9, 7), (18.9, 1)); dot(d, (13.4, A), (13.4, B), open=True); return d

@fig('EE464/zcs_mohan')
def zcs_mohan():
    d = circ(); H = 4; vsrc(d, (0, 0), (0, H), '$V_d$'); W(d, (0, H), (2, H)); W(d, (2, H), (2.8, H)); arr(d, (2.8, H), (3.9, H + .65)); W(d, (3.95, H), (4.3, H)); E(d, elm.Inductor2, (4.3, H), (6.4, H)); T(d, (5.35, H - .6), '$L_r$'); W(d, (2, H), (2, H + 1.8)); E(d, elm.Capacitor, (2, H + 1.8), (6.4, H + 1.8), '$C_r$'); W(d, (6.4, H + 1.8), (6.4, H)); W(d, (6.4, H), (7.8, H)); E(d, elm.Inductor2, (7.8, H), (10.4, H), '$L_f$'); W(d, (10.4, H), (13, H)); W(d, (0, 0), (13, 0)); d += elm.Diode().endpoints((7.4, 0), (7.4, H)); E(d, elm.Capacitor, (11, H), (11, 0)); T(d, (11.4, 2.6), '$C_f$', ha='left'); d += elm.Resistor().endpoints((13, H), (13, 0)); T(d, (13.45, 2), r'$R_\mathrm{load}$', ha='left')
    dot(d, (2, H), (6.4, H), (7.4, H), (7.4, 0), (11, H), (11, 0)); T(d, (15.7, 3.1), '+', BLUE); T(d, (15.7, 2), '$V_o$', BLUE); T(d, (15.7, .9), MIN, BLUE); return d

@fig('EE464/series_resonant_converter2')
def src2():
    d = circ(); 
    for x, n, s in ((0, r'$\pm\dfrac{V_d}{2}$', -1), (8, r'$\pm V_o$', 1)): d += elm.SourceV().endpoints((x, 0), (x, 4)); T(d, (x + s * .8, 2), n, BLUE, ha='right' if s < 0 else 'left')
    E(d, elm.Inductor2, (0, 4), (4, 4)); E(d, elm.Capacitor, (4, 4), (8, 4)); W(d, (0, 0), (8, 0)); dot(d, (0, 0), (0, 4), (8, 0), (8, 4), open=True); T(d, (2, 3.35), '$L_r$'); T(d, (6, 3.2), '$C_r$'); ihead(d, (1.4, 4.7), (2.6, 4.7), '$i_L$'); T(d, (5.1, 4.6), '+', BLUE); T(d, (6, 4.95), '$v_c$', BLUE); T(d, (6.9, 4.6), MIN, BLUE)
    for p, n in (((0, 4.6), '$A$'), ((8, 4.6), "$B'$"), ((0, -.6), '$B$'), ((8, -.6), '$B$')): T(d, p, n)
    return d

from kit import *
from A16_h import *
from scipy.interpolate import PchipInterpolator as Pch, splprep, splev
from matplotlib.patches import FancyArrow

@fig('EE464/switching_loss')
def switching_loss():
    t = np.linspace(0, 10, 4000)
    ic = Pch([0, .35, .9, 1.25, 1.4, 1.6, 2.2, 6.7, 6.9, 7.2, 7.32, 7.5, 7.65, 8.6, 10], [0, 0, .75, 1.22, 1.12, 1.0, 1.0, 1.0, .95, .27, .19, .18, .2, 0, 0])(t)
    vc = Pch([0, .35, .7, 1.25, 1.6, 1.8, 2.05, 2.6, 6.55, 6.8, 6.95, 7.2, 7.4, 7.6, 7.85, 8.1, 8.4, 10], [1.1, 1.1, .98, .68, .6, .4, .2, .1, .1, .3, .75, 1.44, 1.25, .97, 1.03, .97, .92, .92])(t)
    p = 2.05 * ic * vc; f, ax = bare(12, 5.1, (-.9, 10.9), (-1.05, 2.05))
    ax.plot(t, p, color=ORANGE, lw=1.8); on = t < 2.45; off = t > 6.6; shade(ax, t[on], p[on], color=BLUE, alpha=.16); shade(ax, t[off], p[off], color=BLUE, alpha=.16)
    ax.plot(t, vc, color=BLUE); ax.plot(t, ic, color=RED); tax(ax, 0, 10.3, 0, 'time', zero=False); ax.annotate('', (0, 1.95), (0, 0), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.4, mutation_scale=15, shrinkA=0, shrinkB=0))
    for y, s, c in ((1, '$I_{C,ON}$', RED), (.1, '$V_{CE,ON}$', BLUE)): ax.plot([0, 6.6], [y, y], color=GREY, lw=1.1, ls=(0, (4, 4)), zorder=0); lab(ax, -.08, y, s, c, ha='right')
    lab(ax, .33, 1.24, '$V_{CE}$', BLUE); lab(ax, 4.4, 1.12, '$I_C$', RED); q = t[np.argmax(p * on)]
    note(ax, 'Turn-on energy ($E_{on}$)', (1.2, 1.1), (.55, 1.9), ha='left'); ax.plot([1.2], [1.1], 'o', color=BLUE, ms=6); note(ax, 'Power', (1.72, 1.0 * 1.22), (2.5, 1.62), ORANGE, ha='left')
    note(ax, 'Turn-off energy ($E_{off}$)', (7.0, .5), (8, .55), ha='left'); ax.plot([7.0], [.5], 'o', color=BLUE, ms=6)
    for a, b, r, s in ((.35, 2.45, 'switching losses', 'Turn-on '), (2.5, 6.55, 'Conduction losses', ''), (6.6, 8.6, 'switching losses', 'Turn-off ')):
        m = (a + b) / 2; ax.plot([a, a, m, m, m, b, b], [-.1, -.2, -.2, -.3, -.2, -.2, -.1], color=INK, lw=1.3)
        lab(ax, m, -.46, s + r); lab(ax, m, -.76, r'$= V_{CE}\times I_C$' if s else r'$= I_{C,ON}\times V_{CE,ON}$')
    return f

@fig('EE464/hard_soft_switching')
def hard_soft():
    f, ax = bare(11, 5, (-.6, 15), (-1.9, 5.6))
    for x0, hard in ((0, 1), (9, 0)):
        lab(ax, x0 + 2.6, 5.3, 'Hard switching' if hard else 'Soft switching', fontsize=20); lab(ax, x0 - .3, 3.6, '$V$', BLUE); lab(ax, x0 - .3, 0, '0')
        t = np.linspace(0, 5.2, 900); v = np.interp(t, [1.9, 3.4], [3.6, 0]); i = np.interp(t, [1.9, 3.1, 5.2], [0, 3.0, 3.75]) if hard else np.where(t > 1.9, 1.75 * (np.clip(t - 1.9, 0, 9) / 3.3) ** 2.3, 0)
        ax.plot([x0, x0 + 5.2], [0, 0], color=GREY, lw=1.1, zorder=0); shade(ax, x0 + t, np.minimum(v, i), color=GREEN, alpha=.45); ax.plot(x0 + t, v, color=BLUE, lw=3); ax.plot(x0 + t, i, color=RED, lw=3); lab(ax, x0 + 5.45, 3.75 if hard else 1.75, '$I$', RED)
        q = x0 + (2.62 if hard else 2.95); ax.annotate('', (q, -.03 if not hard else .5), (q, -1.25), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.3, shrinkA=0, shrinkB=0)); lab(ax, q - .1, -1.25, 'Switching\nloss', ha='right')
    ax.add_patch(FancyArrow(6.2, 1.9, 1.5, 0, width=.75, head_width=1.5, head_length=.8, length_includes_head=True, fc=RED, ec='none')); return f

@fig('EE464/hard_soft_switching2')
def trajectory():
    f, ax = bare(9.5, 6.2, (-1.2, 10.3), (-.85, 6.6)); Y, X = 4, 6
    sp = lambda q: np.array(splev(np.linspace(0, 1, 300), splprep(np.array(q, float).T, s=0, k=3)[0]))
    hon = sp([(6, 0), (6.35, 2.2), (6.55, 4), (6.3, 4.95), (5.5, 5.35), (4.3, 5.15), (2.2, 4.6), (0, 4)]); hof = sp([(0, 4), (2.5, 4.2), (4.6, 4.4), (6.2, 4.45), (7.0, 4.05), (7.2, 3.3), (6.9, 2.2), (6, 0)])
    son = sp([(6, 0), (4, .02), (2.2, .05), (1.5, .35), (1.05, 1.1), (.6, 2.3), (0, 4)]); sof = sp([(0, 4), (.15, 2.8), (.8, 1.8), (2, .75), (3.6, .3), (6, 0)])
    for q, c in ((hon, RED), (hof, RED), (son, BLUE), (sof, BLUE)): ax.plot(q[0], np.maximum(q[1], 0), color=c, lw=2.8)
    def head(q, k, c): ax.annotate('', q[:, k + 6], q[:, k], arrowprops=dict(arrowstyle='-|>', color=c, lw=2.4, mutation_scale=24, shrinkA=0, shrinkB=0), zorder=5)
    head(hon, 60, RED); head(hof, 248, RED); head(son, 222, BLUE); head(sof, 150, BLUE)
    ax.plot([0, 5.6, 7.9, 7.9], [4.85, 4.85, 3.4, 0], color=GREEN, ls=(0, (6, 4)), lw=2.6)
    s = dict(arrowstyle='-|>', color=INK, lw=2, mutation_scale=20, shrinkA=0, shrinkB=0); ax.annotate('', (10, 0), (0, 0), arrowprops=s); ax.annotate('', (0, 6.4), (0, 0), arrowprops=s)
    for x, y in ((0, Y), (X, 0)): ax.add_patch(Circle((x, y), .16, fc='white', ec=INK, lw=2.2, zorder=6))
    lab(ax, -.25, 6.2, '$i_{sw}$', ha='right'); lab(ax, 9.7, .38, '$v_{sw}$'); lab(ax, -.35, 4, '$I_{on}$', ha='right'); lab(ax, 6, -.5, '$V_{off}$')
    lab(ax, 1.6, 5.2, 'SOA', GREEN); lab(ax, 4.1, 3.75, 'Hard switching', RED, fontsize=20); lab(ax, 3.4, 1.55, 'Soft switching', BLUE, fontsize=20); lab(ax, 5.8, 1.9, 'On', RED); lab(ax, 7.3, 1.9, 'Off', RED); lab(ax, .4, 1.15, 'On', BLUE); lab(ax, 1.75, 1.35, 'Off', BLUE)
    return f

@fig('EE464/rlc')
def rlc():
    d = circ(); vsrc(d, (0, 0), (0, 3.4), '$V_s$'); E(d, elm.Resistor, (0, 3.4), (3, 3.4), '$R$'); E(d, elm.Inductor2, (3, 3.4), (6, 3.4), '$L$'); E(d, elm.Capacitor, (6, 3.4), (9, 3.4), '$C$'); W(d, (9, 3.4), (9, 0), (0, 0)); return d

@fig('EE464/rlc2')
def rlc2():
    d = circ(); d += elm.Rect(corner1=(-.8, 7), corner2=(5.2, 8.9)).at((0, 0)).color(RED).fill('#fdeaed'); T(d, (2.2, 7.95), 'Minimum impedance\nat resonant frequency')
    d += elm.SourceSin().endpoints((0, 0), (0, 3.2)); T(d, (.95, 1.6), '$V$', BLUE); W(d, (0, 3.2), (0, 5.6)); E(d, elm.Resistor, (0, 5.6), (4.4, 5.6), '$R$'); E(d, elm.Capacitor, (4.4, 5.6), (4.4, 2.9), '$C$', loc='bottom', ofst=.25); E(d, elm.Inductor2, (4.4, 2.9), (4.4, 0), '$L$', loc='bottom', ofst=.25); W(d, (4.4, 0), (0, 0))
    ihead(d, (0, 3.7), (0, 4.6)); ihead(d, (4.4, 5.5), (4.4, 4.85)); T(d, (1.3, 4.1), r'$I=\dfrac{V}{Z}$', RED); T(d, (2.45, .95), r'$\omega_0=\dfrac{1}{\sqrt{LC}}$'); T(d, (2.2, -.7), 'Series resonance'); return d

@fig('EE464/resonant_zcs')
def resonant_zcs():
    d = circ(18); H = 3.8; vsrc(d, (0, 0), (0, H), '$V_s$'); contact(d, (0, H), (2.2, H)); E(d, elm.Inductor2, (2.2, H), (4.4, H), '$L_r$'); W(d, (4.4, H), (7.8, H)); E(d, elm.Inductor2, (7.8, H), (10.4, H), '$L_o$'); W(d, (10.4, H), (13.6, H))
    E(d, elm.Capacitor, (5.2, H), (5.2, 0)); T(d, (4.65, H / 2), '$C_r$', ha='right'); d += elm.Diode().endpoints((7.4, 0), (7.4, H)); E(d, elm.Capacitor, (11.4, H), (11.4, 0)); T(d, (10.9, H / 2), '$C_o$', ha='right'); d += elm.Resistor().endpoints((13.6, H), (13.6, 0)); T(d, (13.95, H / 2), '$R_L$', ha='left'); W(d, (0, 0), (13.6, 0)); dot(d, *[(x, y) for x in (5.2, 7.4, 11.4) for y in (0, H)])
    ihead(d, (3.9, H - .4), (4.9, H - .4), '$i_L$', off=(0, -.5)); ihead(d, (5.5, H - .3), (5.5, H - 1.2), '$i_C$', off=(.15, 0), ha='left'); ihead(d, (8.6, H - .4), (9.7, H - .4), '$I_o$', off=(0, -.5)); ihead(d, (12, H + .3), (13, H + .3), '$I_o$'); ihead(d, (7.8, .3), (7.8, 1.2), '$i_d$', off=(.2, 0), ha='left')
    T(d, (6.8, H - 1), '+', BLUE); T(d, (6.65, H / 2), '$v_C$', BLUE); T(d, (6.75, .85), MIN, BLUE); T(d, (15.6, H - .85), '+', BLUE); T(d, (15.6, H / 2), '$V_o$', BLUE); T(d, (15.6, .85), MIN, BLUE); return d

def mode(d, x=6.2): isrc(d, (x, 3.4), (x, 0), '$I_o$')
@fig('EE464/zcs_mode1')
def zcs1():
    d = circ(); vsrc(d, (0, 0), (0, 3.4), '$V_s$'); W(d, (0, 3.4), (.9, 3.4)); W(d, (0, 0), (6.2, 0)); W(d, (3.2, 0), (3.2, 3.4), (6.2, 3.4)); mode(d); dot(d, (3.2, 0)); ihead(d, (3.6, .4), (3.6, 1.4), '$i_d$', off=(.25, 0), ha='left'); return d
@fig('EE464/zcs_mode2')
def zcs2():
    d = circ(); vsrc(d, (0, 0), (0, 3.4), '$V_s$'); E(d, elm.Inductor2, (0, 3.4), (3.2, 3.4)); T(d, (1.6, 4.3), r'$v_L=V_s$', BLUE); T(d, (.3, 4.3), '+', BLUE); T(d, (2.9, 4.3), MIN, BLUE); ihead(d, (.4, 3), (1.4, 3), '$i_L$', off=(0, -.5)); T(d, (2.2, 2.9), '$L_r$'); W(d, (3.2, 3.4), (6.2, 3.4)); W(d, (3.2, 3.4), (3.2, 0)); W(d, (0, 0), (6.2, 0)); mode(d); dot(d, (3.2, 0), (3.2, 3.4)); ihead(d, (3.6, .4), (3.6, 1.4), '$i_d$', off=(.25, 0), ha='left'); return d
@fig('EE464/zcs_mode3')
def zcs3():
    d = circ(); vsrc(d, (0, 0), (0, 3.4), '$V_s$'); E(d, elm.Inductor2, (0, 3.4), (3.2, 3.4), '$L_r$'); ihead(d, (.4, 3), (1.4, 3), '$i_L$', off=(0, -.5)); W(d, (3.2, 3.4), (6.2, 3.4)); E(d, elm.Capacitor, (3.2, 3.4), (3.2, 0)); T(d, (2.7, 1.7), '$C_r$', ha='right'); W(d, (0, 0), (6.2, 0)); mode(d); dot(d, (3.2, 0), (3.2, 3.4)); ihead(d, (3.55, 3.15), (3.55, 2.35), '$i_C$', off=(.25, 0), ha='left'); pm(d, (3.8, 2.0), (3.8, .5)); T(d, (4.0, 1.25), '$v_C$', BLUE); return d
@fig('EE464/zcs_mode4')
def zcs4():
    d = circ(); vsrc(d, (0, 0), (0, 3.4), '$V_s$'); W(d, (0, 3.4), (.9, 3.4)); W(d, (0, 0), (6.2, 0)); E(d, elm.Capacitor, (3.2, 3.4), (3.2, 0)); W(d, (3.2, 3.4), (6.2, 3.4)); mode(d); dot(d, (3.2, 0)); pm(d, (2.55, 2.4), (2.55, 1)); T(d, (2.4, 1.7), '$v_C$', BLUE); ihead(d, (3.55, 3.05), (3.55, 2.2), '$i_C=-I_o$', off=(.2, 0), ha='left'); return d

def zcs_solution(x):
    """zero-current-switching cell, x = I_o Z0 / V_s; angles w0 t1, w0 t2, w0 t3 and i_L/I_o, v_C/V_s as functions of w0 t in a period"""
    a = x; b = a + np.pi + np.arcsin(x); vb = 1 - np.cos(b - a); c = b + vb / x
    i = lambda t: np.where(t < a, t / x, np.where(t < b, 1 + np.sin(t - a) / x, 0)); v = lambda t: np.where(t < a, 0, np.where(t < b, 1 - np.cos(t - a), np.clip(vb - x * (t - b), 0, 9))); return a, b, c, i, v
@fig('EE464/zcs_waveforms')
def zcs_wave():
    x = .9; a, b, c, i, v = zcs_solution(x); P = 8.6; t = np.linspace(0, 9.9, 3000); f, ax = bare(11, 7, (-1, 10.9), (-2.35, 6.9)); y1, y2, y3 = 3.6, 0, -1.9; s = t % P
    ax.plot(t, y1 + 1.35 * i(s), color=RED); ax.plot(t, y2 + 1.15 * v(s), color=BLUE); tax(ax, 0, 10.2, y1, '$t$'); tax(ax, 0, 10.2, y2, '$t$')
    for y, h, n, c1 in ((y1, 3.1, '$i_L$', RED), (y2, 2.65, '$v_C$', BLUE)): yaxis(ax, y, y + h, n, c1)
    ax.plot([0, 10], [y1 + 1.35] * 2, color=GREY, lw=1.2); lab(ax, -.15, y1 + 1.35, '$I_o$', RED, ha='right'); ax.plot([0, 3.2 + a], [2.3] * 2, color=GREY, lw=1.1, ls=(0, (4, 4))); lab(ax, -.15, 2.3, '$2V_s$', BLUE, ha='right'); lab(ax, -.15, y1 + 1.35 * (1 + 1 / x), r'$I_o+\dfrac{V_s}{Z_0}$', RED, ha='right'); ax.plot([0, a + np.pi / 2], [y1 + 1.35 * (1 + 1 / x)] * 2, color=GREY, lw=1.1, ls=(0, (4, 4)))
    for q, n in ((a, '$t_1$'), (b, '$t_2$'), (c, '$t_3$'), (P, '$T$'), (P + a, None)):
        guide(ax, q, y3 + .4, y1)
        if n:
            for y in (y1, y2): lab(ax, q, y - .3, n, bbox=dict(fc='white', ec='none', pad=1.5))
    for q0, q1 in ((0, b + .5), (P, 9.9)): ax.add_patch(Rectangle((q0, y3), q1 - q0, .42, fc=SOFT, ec=INK, hatch='////', lw=1.2))
    lab(ax, -.15, y3 + .2, 'Switch', ha='right'); lab(ax, 2.7, y3 + .21, 'Closed', bbox=dict(fc='white', ec='none', pad=2)); lab(ax, (b + .5 + P) / 2 + .25, y3 + .21, 'Open', bbox=dict(fc='white', ec='none', pad=2)); return f

@fig('EE464/zcs_fsw')
def zcs_fsw():
    f, ax = plot(6.2, 6.2, r'$f_s/f_0$', r'$V_o/V_s$'); H = lambda x: (x / 2 + np.pi + np.arcsin(x) + (1 + np.sqrt(1 - x * x)) / x) / (2 * np.pi)
    for r, c in ((10, INK), (5, INK), (2, INK), (1, INK), (.5, INK)):
        m = np.linspace(.002, min(r, 1), 500); q = m / H(m / r); ax.plot(q, m, color=BLUE)
        if r > .5: ax.annotate({10: '10', 5: '5.0', 2: '2.0', 1: '1.0'}[r], (q[-1], 1), (0, 5), textcoords='offset points', ha='center')
        else: ax.annotate('$r=0.5$', (q[-1], m[-1]), (8, -4), textcoords='offset points', va='center', bbox=dict(fc='white', ec='none', pad=1))
    ax.set_xlim(0, 1.03); ax.set_ylim(0, 1); ax.set_xticks(np.arange(0, 1.01, .2)); ax.set_yticks(np.arange(0, 1.01, .2)); ax.set_xticks(np.arange(.1, 1, .1), minor=True); ax.set_yticks(np.arange(.1, 1, .1), minor=True); ax.grid(which='minor', color=SOFT, lw=1); return f

"""Package A07, part 3: induction motors (EE362/10 to 13)"""
from kit import *
from matplotlib.patches import Ellipse, FancyBboxPatch

def rvar(d, a, b, label=None, loc='bottom', **kw):
    e = elm.ResistorVar().endpoints(a, b); d += e.label(label, loc=loc, **kw) if label else e; return e
def L_(d, *pts):
    for a, b in zip(pts[:-1], pts[1:]): d += elm.Line().at(a).to(b)
def txt(d, xy, s, color=INK, **kw): d += elm.Label().at(xy).label(s, color=color, halign=kw.pop('ha', 'center'), valign=kw.pop('va', 'center'), **kw)
def terms(d, x, y, label, plus=True):
    """two input terminals with the voltage name between them"""
    open_term(d, (x, y)); open_term(d, (x, 0)); txt(d, (x - .1, y / 2), label, BLUE)
def shunt(d, x, y, both=True, names=('$R_c$', '$X_m$'), top=.9, gap=1.5, bot=.7):
    """core-loss resistance and magnetizing reactance in parallel between a rail at y and ground"""
    yt, yb = y - top, bot; d += elm.Dot().at((x, y)); d += elm.Dot().at((x, 0)); L_(d, (x, y), (x, yt)); L_(d, (x, yb), (x, 0)); L_(d, (x - gap / 2, yt), (x + gap / 2, yt)); L_(d, (x - gap / 2, yb), (x + gap / 2, yb))
    d += (r := elm.Resistor().endpoints((x - gap / 2, yt), (x - gap / 2, yb))); d += (l := elm.Inductor().endpoints((x + gap / 2, yb), (x + gap / 2, yt)))
    txt(d, (x - gap / 2 - .35, (yt + yb) / 2), names[0], ha='right'); txt(d, (x + gap / 2 + .45, (yt + yb) / 2), names[1], ha='left'); d += elm.Dot().at((x, yt)); return yt
def down(d, x, y, label, ha='right'):
    """current arrow on a vertical wire, pointing down"""
    d += elm.Arrow(headwidth=.25, headlength=.28).at((x, y + .3)).to((x, y - .12)).color(RED); txt(d, (x + (-.2 if ha == 'right' else .2), y + .15), label, RED, ha=ha)

def cur(d, x, y, label):
    """current arrow on a horizontal wire, pointing to the right"""
    d += elm.Arrow(headwidth=.25, headlength=.28).at((x - .2, y)).to((x + .16, y)).color(RED); txt(d, (x, y + .42), label, RED)

@fig('EE362/induction_locked')
def locked():
    d = circuit(); y = 4; terms(d, 0, y, '$V_1$'); d += elm.Resistor().endpoints((0, y), (2.6, y)).label('$R_1$', loc='bottom'); d += elm.Inductor().endpoints((2.6, y), (4.8, y)).label('$X_1$', loc='bottom'); L_(d, (4.8, y), (6, y))
    d += elm.Inductor().endpoints((6, 0), (6, y)).label('$X_m$', loc='bottom', ofst=.2); d += elm.Dot().at((6, y)); d += elm.Dot().at((6, 0)); d += elm.Inductor().endpoints((6, y), (8.8, y)).label("$X'_2$", loc='bottom'); d += elm.Resistor().endpoints((8.8, y), (8.8, 0)).label("$R'_2$", loc='top', ofst=.2); L_(d, (8.8, 0), (0, 0))
    d += elm.Line().at((5.4, -.9)).to((5.4, y + .9)).linestyle('--').color(GREY); arrow(d, (5.4, y + .9), (6.3, y + .9), color=GREY); arrow(d, (5.4, -.9), (6.3, -.9), color=GREY); open_term(d, (0, y)); open_term(d, (0, 0)); return d

@fig('EE362/induction_stator_circuit')
def stator_circuit():
    d = circuit(); y = 4.8; L_(d, (0, y), (1.4, y)); L_(d, (0, y), (1.4, y)); cur(d, (0 + 1.4) / 2, y, '$I_1$'); d += elm.Resistor().endpoints((1.4, y), (3.8, y)).label('$R_1$', loc='bottom'); d += elm.Inductor().endpoints((3.8, y), (6.6, y)).label(r'$X_1 = 2\pi f_1L_1$', loc='top'); L_(d, (6.6, y), (14.4, y)); L_(d, (0, 0), (14.4, 0))
    x, gap, yt, yb = 9, 2.4, 2.9, .6; d += elm.Dot().at((x, y)); d += elm.Dot().at((x, yt)); L_(d, (x, y), (x, yt)); L_(d, (x - gap / 2, yt), (x + gap / 2, yt)); L_(d, (x - gap / 2, yb), (x - gap / 2, 0)); L_(d, (x + gap / 2, yb), (x + gap / 2, 0)); d += elm.Resistor().endpoints((x - gap / 2, yt), (x - gap / 2, yb)); d += elm.Inductor().endpoints((x + gap / 2, yb), (x + gap / 2, yt)); d += elm.Dot().at((x - gap / 2, 0)); d += elm.Dot().at((x + gap / 2, 0))
    down(d, x, 4.0, r'$I_\phi$', 'left'); arrow(d, (x - .1, yt), (x - .85, yt), color=RED); arrow(d, (x + .1, yt), (x + .85, yt), color=RED); txt(d, (x - 1.0, yt + .42), '$I_c$', RED); txt(d, (x + 1.0, yt + .42), '$I_m$', RED); txt(d, (x - gap / 2 - .35, 1.7), '$R_c$', ha='right'); txt(d, (x + gap / 2 + .4, 1.7), r'$X_m = 2\pi f_1L_m$', ha='left')
    for p in ((0, y), (0, 0), (14.4, y), (14.4, 0)): open_term(d, p)
    txt(d, (0, y / 2), '$V_1$', BLUE); txt(d, (14.4, y / 2), '$E_1$', BLUE); return d

@fig('EE362/induction_rotor_circuit')
def rotor_circuit():
    d = circuit(); y = 4.2
    for x, v, l, r in ((0, '$sE_2$', '$sX_2$\n$= s\\,2\\pi f_1L_2$', None), (7.6, '$E_2$', '$X_2$', 1)):
        L_(d, (x, y), (x + 1.3, y)); cur(d, (x + x + 1.3) / 2, y, '$I_2$'); d += elm.Inductor().endpoints((x + 1.3, y), (x + 4.4, y)); txt(d, (x + 2.85, y + .65), l.split('\n')[0]); L_(d, (x, 0), (x + 4.4, 0))
        if not r: txt(d, (x + 2.55, y - .6), l.split('\n')[1]); d += elm.Resistor().endpoints((x + 4.4, y), (x + 4.4, 0)); txt(d, (x + 4.0, y / 2 - .1), '$R_2$', ha='right')
        else: rvar(d, (x + 4.4, y), (x + 4.4, 0)); txt(d, (x + 3.8, y / 2), r'$\dfrac{R_2}{s}$', ha='right')
        open_term(d, (x, y)); open_term(d, (x, 0)); txt(d, (x, y / 2), v, BLUE)
    return d

@fig('EE362/induction_equivalent')
def equivalent():
    d = circuit(); y = 4.4; L_(d, (0, y), (2.7, y)); cur(d, (0 + 2.7) / 2, y, '$I_1$'); shunt(d, 2.7, y, top=1.2); down(d, 2.7, y - .6, r'$I_\phi$'); d += elm.Resistor().endpoints((2.7, y), (5.2, y)).label('$R_1$', loc='bottom'); d += elm.Inductor().endpoints((5.2, y), (7.2, y)).label('$X_1$'); L_(d, (7.2, y), (8.6, y)); d += elm.Inductor().endpoints((8.6, y), (10.8, y)).label("$X'_2$"); rvar(d, (10.8, y), (10.8, 0)); txt(d, (10.2, y / 2), r"$\dfrac{R'_2}{s}$", ha='right'); L_(d, (10.8, 0), (0, 0))
    d += elm.Line().at((7.9, -1.0)).to((7.9, y + .9)).linestyle('--').color(GREY); arrow(d, (7.5, y - .55), (8.6, y - .55), color=RED); txt(d, (7.4, y - .55), "$I'_2$", RED, ha='right'); arrow(d, (7.5, -.6), (8.7, -.6), color=GREEN); txt(d, (7.4, -.6), '$P_{ag}$', GREEN, ha='right')
    open_term(d, (0, y)); open_term(d, (0, 0)); txt(d, (0, y / 2), '$V_1$', BLUE); return d

@fig('EE362/locked_rotor_equivalent')
def locked2():
    d = circuit(); y = 3.8; L_(d, (0, y), (1.4, y)); cur(d, (0 + 1.4) / 2, y, '$I_1$'); d += elm.Resistor().endpoints((1.4, y), (4, y)).label('$R_1$', loc='bottom'); d += elm.Inductor().endpoints((4, y), (6.4, y)).label('$X_1$', loc='bottom'); d += elm.Inductor().endpoints((6.4, y), (9, y)).label("$X'_2$", loc='bottom'); d += elm.Resistor().endpoints((9, y), (9, 0)); txt(d, (8.55, y / 2), "$R'_2$", ha='right'); L_(d, (9, 0), (0, 0))
    for p in ((0, y), (0, 0), (6.4, y), (6.4, 0)): open_term(d, p)
    txt(d, (0, y / 2), '$V_1$', BLUE); return d

@fig('EE362/rotor_side_equivalent')
def rotor_side():
    d = circuit(); y = 5.2; block(d, (11.4, 3.95), 4.6, 1.1, 'Rotor copper loss', color=RED); block(d, (11.4, 1.35), 4.6, 1.5, 'Mechanical\noutput power', color=GREEN); L_(d, (0, y), (1.3, y)); cur(d, (0 + 1.3) / 2, y, '$I_r$'); d += elm.Inductor().endpoints((1.3, y), (4, y)).label('$X_{lr}$'); L_(d, (4, y), (5.4, y)); d += elm.Resistor().endpoints((5.4, y), (5.4, 2.7)); d += elm.Resistor().endpoints((5.4, 2.7), (5.4, 0)); L_(d, (5.4, 0), (0, 0)); open_term(d, (0, y)); open_term(d, (0, 0)); txt(d, (0, y / 2), '$E_r$', BLUE)
    d += elm.Arrow(headwidth=.6, headlength=.6).at((.8, y / 2)).to((2.8, y / 2)).color(GREEN).linewidth(3.5); txt(d, (1.8, y / 2 - .75), 'Air-gap power', GREEN)
    b = [(4.75, 4.75), (4.55, 4.6), (4.55, 2.85), (4.3, 2.6), (4.55, 2.35), (4.55, .6), (4.75, .45)]; L_(d, *b); txt(d, (4.1, 2.6), r'$\dfrac{R_r}{s}$', ha='right')
    txt(d, (5.85, 3.95), '$R_r$', ha='left'); txt(d, (5.85, 1.35), r'$\dfrac{R_r}{s}(1-s)$', ha='left'); arrow(d, (9.1, 3.95), (6.8, 3.95), color=RED); arrow(d, (9.1, 1.35), (8.4, 1.35), color=GREEN); return d

@fig('EE362/A07_full_circuit')
def full_circuit():
    d = circuit(); y = 4.6; L_(d, (0, y), (1.5, y)); cur(d, (0 + 1.5) / 2, y, '$I_s$'); d += elm.Resistor().endpoints((1.5, y), (4, y)).label('$R_1$'); d += elm.Inductor().endpoints((4, y), (6, y)).label('$jX_1$'); L_(d, (6, y), (6.8, y)); shunt(d, 6.8, y, names=('$R_c$', '$jX_m$'), top=1.3); down(d, 6.8, y - .65, '$I_0$')
    L_(d, (6.8, y), (10.9, y)); cur(d, 8.6, y, "$I'_2$"); p = windings(d, (11.5, y / 2), h=2.4, names=(None, None), dots=(None, None), gap=1.2); L_(d, (10.9, y), p['p1']); L_(d, p['p2'], (10.9, 0), (0, 0)); L_(d, p['s1'], (12.1, y)); d += elm.Inductor().endpoints((12.1, y), (15.2, y)).label('$jX_2$'); rvar(d, (15.2, y - .8), (15.2, 0)); L_(d, (15.2, y), (15.2, y - .8)); down(d, 15.2, y - .5, '$I_2$', 'left'); txt(d, (15.8, y / 2 - .4), r'$\dfrac{R_2}{s}$', ha='left'); L_(d, (15.2, 0), (12.1, 0), p['s2'])
    for x, n, h in ((0, '$V_1$', 'right'), (10.2, '$E_1$', 'right'), (12.9, '$E_2$', 'left')): arrow(d, (x, .35), (x, y - .35), color=BLUE); txt(d, (x + (.2 if h == 'left' else -.2), y / 2), n, BLUE, ha=h)
    open_term(d, (0, y)); open_term(d, (0, 0)); return d
@fig('EE362/A07_referred_circuit')
def referred():
    d = circuit(); y = 4.6; L_(d, (0, y), (1.5, y)); cur(d, (0 + 1.5) / 2, y, '$I_s$'); d += elm.Resistor().endpoints((1.5, y), (4, y)).label('$R_1$'); d += elm.Inductor().endpoints((4, y), (6, y)).label('$jX_1$'); L_(d, (6, y), (7, y)); shunt(d, 7, y, names=('$R_c$', '$jX_m$'), top=1.3); down(d, 7, y - .65, '$I_0$'); d += elm.Inductor().endpoints((7, y), (10.6, y)).label("$jX'_2$"); L_(d, (10.6, y), (10.6, y - .8)); rvar(d, (10.6, y - .8), (10.6, 0)); down(d, 10.6, y - .5, "$I'_2$", 'left'); txt(d, (11.2, y / 2 - .4), r"$\dfrac{R'_2}{s}$", ha='left'); L_(d, (10.6, 0), (0, 0)); arrow(d, (0, .35), (0, y - .35), color=BLUE); txt(d, (-.2, y / 2), '$V_1$', BLUE, ha='right'); open_term(d, (0, y)); open_term(d, (0, 0)); return d
@fig('EE362/A07_power_circuit')
def power_circuit():
    d = circuit(); y = 4.8; L_(d, (0, y), (1.4, y)); cur(d, (0 + 1.4) / 2, y, '$I_1$'); d += elm.Resistor().endpoints((1.4, y), (3.8, y)).label('$R_1$').label('(SCL)', loc='bottom', color=RED); d += elm.Inductor().endpoints((3.8, y), (6, y)).label('$jX_1$'); L_(d, (6, y), (6.8, y)); shunt(d, 6.8, y, names=('', '$jX_M$'), top=1.3); txt(d, (5.7, 2.45), '$R_C$', ha='right'); txt(d, (5.7, 1.8), '(Core loss)', RED, ha='right'); down(d, 6.8, y - .65, '$I_M$')
    L_(d, (6.8, y), (10, y)); cur(d, 7.9, y, '$I_2$'); d += elm.Inductor().endpoints((10, y), (11.8, y)).label('$jX_2$'); d += elm.Resistor().endpoints((11.8, y), (13.8, y)).label('$R_2$').label('(RCL)', loc='bottom', color=RED); d += elm.Resistor().endpoints((13.8, y), (13.8, 0)); txt(d, (14.25, y / 2 + .3), r'$R_2\left(\dfrac{1-s}{s}\right)$', ha='left'); txt(d, (14.25, y / 2 - .75), '$(P_{conv})$', GREEN, ha='left'); L_(d, (13.8, 0), (0, 0))
    for x, n, h in ((0, r'$V_\phi$', 'right'), (9.5, '$E_1$', 'left')): arrow(d, (x, .55), (x, y - .55), color=BLUE); txt(d, (x + (.2 if h == 'left' else -.2), y / 2), n, BLUE, ha=h); txt(d, (x - .35, y - .4), '+', BLUE); txt(d, (x - .35, .4), '\u2212', BLUE)
    for x, n in ((0, '$P_{in}$'), (8.2, '$P_{AG}$'), (13.8, '$P_{conv}$'), (17.2, '$P_{out}$')): txt(d, (x, -1.1), n, GREEN, fontsize=20)
    for a, b in ((.7, 7.4), (9, 12.9), (14.7, 16.5)): arrow(d, (a, -1.1), (b, -1.1), color=GREEN)
    open_term(d, (0, y)); open_term(d, (0, 0)); return d
@fig('EE362/A07_thevenin')
def thevenin():
    d = circuit(); y = 4; d += (v := elm.SourceSin().endpoints((0, 0), (0, y))); txt(d, (-.8, y / 2), '$V_{th}$', BLUE, ha='right'); d += elm.Resistor().endpoints((0, y), (2.8, y)).label('$R_{th}$'); d += elm.Inductor().endpoints((2.8, y), (5.2, y)).label('$jX_{th}$'); L_(d, (5.2, y), (6.4, y)); d += elm.Inductor().endpoints((6.4, y), (8.8, y)).label("$jX'_2$"); L_(d, (8.8, y), (10.2, y)); cur(d, (8.8 + 10.2) / 2, y, "$I'_2$"); rvar(d, (10.2, y), (10.2, 0)); txt(d, (10.8, y / 2), r"$\dfrac{r'_2}{s}$", ha='left'); L_(d, (10.2, 0), (0, 0))
    d += elm.Line().at((5.8, -.9)).to((5.8, y + 1)).linestyle('--').color(GREY); txt(d, (5.55, -.6), 'Stator and parallel branch', ha='right'); txt(d, (6.05, -.6), 'Rotor', ha='left'); open_term(d, (5.8, y)); open_term(d, (5.8, 0)); return d

# ---------- torque-speed curves, computed from the Thevenin circuit ----------
def T(s, r2=.21, Rth=.12, X=1.0): return r2 / s / ((Rth + r2 / s) ** 2 + X ** 2)
N = np.linspace(0, .9999, 800)
@fig('EE362/induction_torque_plot')
def torque():
    f, ax = plt.subplots(figsize=(10.4, 6)); ax.axis('off'); t = T(1 - N); m = t.max(); t = t / m; ax.plot(np.r_[N, 1], np.r_[t, 0], color=BLUE, lw=3.4); arr = lambda a, b: ax.annotate('', b, a, arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.6, mutation_scale=17, shrinkA=0, shrinkB=0)); arr((0, 0), (1.3, 0)); arr((0, 0), (0, 1.16)); ax.text(-.02, 1.13, 'Torque', ha='right', va='center'); ax.text(1.32, 0, 'Speed', va='center'); ax.text(-.02, -.04, '0', ha='right', va='top')
    k = np.argmax(t); fl = k + np.argmin(abs(t[k:] - .5)); nl = k + np.argmin(abs(t[k:] - .13)); b = dict(boxstyle='round,pad=.3', fc='white', ec=GREY, lw=1.2)
    for p, s, q in (((0, t[0]), 'Starting\ntorque', (-.2, .42)), ((N[k], 1), 'Breakdown\ntorque', (1.02, 1.1)), ((N[fl], t[fl]), 'Full-load torque', (1.24, .56)), ((N[nl], t[nl]), 'No-load torque', (1.27, .2)), ((N[fl], 0), 'Full-load speed', (.66, .16)), ((N[nl], 0), 'No-load speed', (.74, -.15)), ((1, 0), '$n_s$  Synchronous speed', (1.2, -.15))):
        ax.annotate(s, p, q, ha='center', va='center', bbox=b if 'torque' in s else None, arrowprops=dict(arrowstyle='-|>', color=RED, lw=1.2, mutation_scale=12, shrinkB=5)); ax.plot(*p, 'o', color=INK, ms=8, zorder=5) if s[:2] not in ('St', 'Br', 'Fu') or 'Full-load t' in s else None
    ax.plot([N[fl]] * 2, [0, t[fl]], color=GREY, lw=1.2, ls=(0, (4, 4))); ax.plot([N[nl]] * 2, [0, t[nl]], color=GREY, lw=1.2, ls=(0, (4, 4))); ax.plot(N[fl:nl], t[fl:nl], color=GREEN, lw=6, alpha=.45, solid_capstyle='butt'); q = (fl + nl) // 2; ax.annotate('Normal operation region', (N[q] + .008, t[q]), (1.27, .38), color=GREEN, ha='center', va='center', arrowprops=dict(arrowstyle='-', color=GREEN, lw=1.2)); ax.text(N[k] - .02, 1.06, '$T_{max}$', ha='right', va='center'); ax.set_xlim(-.32, 1.5); ax.set_ylim(-.24, 1.22); return f
@fig('EE362/A07_torque_speed')
def torque2():
    f, ax = plot(9.4, 5.6, 'Motor speed in rpm', 'Torque in N\u00b7m', grid=False); t = T(1 - N, .3); m = t.max(); k = np.argmax(t); ax.plot(np.r_[N, 1], np.r_[t, 0] / m, color=BLUE, lw=3.4); ax.set_xlim(0, 1.3); ax.set_ylim(0, 1.2); ax.set_xticks([]); ax.set_yticks([])
    for p, s, q in (((0, t[0] / m), 'Stall torque or\nstarting torque', (.2, .95)), ((N[k], 1), 'Breakover torque or\npull-out torque', (1.08, 1.1)), ((1, 0), 'Synchronous\nspeed', (1.18, .25))): ax.annotate(s, p, q, ha='center', va='center', arrowprops=dict(arrowstyle='-|>', color=RED, lw=1.5, mutation_scale=14, shrinkB=4))
    return f

@fig('EE362/bmw_i3_torque')
def bmw():                                          # read off the old chart; output [kW] has its own scale on the right (180 kW = 300 Nm)
    n = np.array([0, 4775, 5000, 5500, 6000, 6500, 7000, 7500, 8000, 8500, 9000, 9500, 10000, 10500, 11000, 11400]); tq = np.array([250, 250, 239, 209, 186.5, 168, 152, 138, 125, 114, 105, 96, 88, 81, 75, 70]); from scipy.interpolate import PchipInterpolator as I
    x = np.linspace(4775, 11400, 300); q = I(n[1:], tq[1:])(x); f, ax = plt.subplots(figsize=(7.6, 7.8)); ax.spines['top'].set_visible(False); ax.grid(color='#dedede', lw=1.1); ax.set_axisbelow(True); ax.plot([0, 4775, *x], [250, 250, *q], color=RED, lw=3); ax.set_xlim(0, 12000); ax.set_ylim(0, 300); ax.set_yticks(range(0, 301, 25)); ax.set_xticks(range(0, 12001, 2000)); ax.set_xticks(range(0, 12001, 1000), minor=True); ax.grid(which='minor', color='#dedede', lw=1.1); ax.set_xlabel('Engine speed [rpm]'); ax.set_ylabel('Torque [Nm]', color=RED)
    b = ax.twinx(); b.spines['top'].set_visible(False); kw = np.array([125, 124, 120, 117, 114, 111, 108, 105, 102, 99, 96, 93, 90, 87, 84]); b.plot([0, 4775, *x], [0, 125, *I(n[1:], kw)(x)], color=BLUE, lw=3); b.set_ylim(0, 180); b.set_yticks(range(0, 181, 15)); b.set_ylabel('Output [kW]', color=BLUE)
    ax.text(2700, 257, '250 Nm @ 0\u20134775 rpm', color=RED, ha='center', fontsize=15, bbox=dict(fc='white', ec='none', pad=2)); b.text(2500, 129, '125 kW @ 4775 rpm', color=BLUE, ha='center', fontsize=15, bbox=dict(fc='white', ec='none', pad=2)); return f
@fig('EE362/bmw_i3_specs')
def specs():
    rows = [('Electric motor', None, None), ('Motor technology', '', 'BMW eDrive technology:\nhybrid synchronous electric motor with integrated\npower electronics, charging unit and generator\nfunction for recuperation'), ('Max output', 'kW (hp)', '125 (170)'), ('Rated output / at', 'kW (hp) / rpm', '75 (102) / 4800'), ('Torque / at', 'Nm / rpm', '250 / 0'), ('Recuperation output', 'kW', 'up to 50'), None, ('High-voltage battery', None, None), ('Voltage', 'V', '353'), ('Battery capacity', 'Ah', '94'), ('Power output (gross / net)', 'kWh', '33.2 / 27.2'), ('Storage technology', '', 'Lithium-ion')]
    f, ax = plt.subplots(figsize=(13.6, 6.6)); ax.axis('off'); ax.set_xlim(0, 100); y = 0; ax.plot([0, 100], [0, 0], color=GREY, lw=1.4)
    for r in rows:
        if r is None: y -= .7; ax.plot([0, 100], [y, y], color=GREY, lw=1.4); continue
        h = 1 + .8 * r[2].count('\n') if r[2] else 1
        if r[1] is None: ax.add_patch(Rectangle((0, y - h), 100, h, fc='#f0f2f6', ec='none', zorder=0)); ax.text(.6, y - h / 2, r[0], va='center', weight='bold', fontsize=19)
        else: ax.text(.6, y - .5, r[0], va='center', fontsize=19); ax.text(39, y - .5, r[1], va='center', ha='right', fontsize=19); ax.text(70, y - h / 2, r[2], va='center', ha='center', fontsize=19, linespacing=1.15)
        y -= h; ax.plot([0, 100], [y, y], color=LIGHT if r[1] is not None else GREY, lw=1.2)
    ax.set_ylim(y - .1, .1); return f

@fig('EE362/A07_squirrel_cage')
def cage():
    f, ax = canvas(11.4, 5.4, (-3.4, 17.6), (-4.6, 4.7)); q = .34
    def drum(cx, R, W, n, bar, skew, end, lw):
        """two rings joined by n bars; bars on the far side are drawn first and paler"""
        x0, x1 = cx - W / 2, cx + W / 2; P = lambda x, a: (x + R * q * np.cos(a), R * np.sin(a)); A = np.arange(n) * 2 * np.pi / n + .1
        hidden = [a for a in A if np.cos(a) < 0]; near = [a for a in A if np.cos(a) >= 0]                     # the right end face is turned to the viewer: near side has cos > 0
        def ring(x, z, part=None): ax.add_patch(Ellipse((x, 0), 2 * R * q, 2 * R, fc='none', ec=INK, lw=end + 3, zorder=z)); ax.add_patch(Ellipse((x, 0), 2 * R * q, 2 * R, fc='none', ec=bar, lw=end, zorder=z + .1))
        ring(x0, 2)
        for a in hidden: ax.plot(*zip(P(x0, a), P(x1, a + skew)), color=INK, lw=lw + 1.6, zorder=3, alpha=.45); ax.plot(*zip(P(x0, a), P(x1, a + skew)), color='#efdcc0', lw=lw, zorder=3.1)
        for a in near: ax.plot(*zip(P(x0, a), P(x1, a + skew)), color=INK, lw=lw + 2.2, zorder=4, solid_capstyle='butt'); ax.plot(*zip(P(x0, a), P(x1, a + skew)), color=bar, lw=lw, zorder=4.1, solid_capstyle='butt')
        ring(x1, 5); return P, x0, x1
    P, x0, x1 = drum(1.2, 3, 3.4, 30, '#b9bec7', 0, 4, 1.8); ax.plot([x0 - .3, x1 + 1.5], [0, 0], color=INK, lw=6, zorder=6); ax.plot([x1 + 1.3, x1 + 1.3], [0, -3.6], color=INK, lw=5, zorder=6); ax.plot([x1 + .2, x1 + 2.3], [-3.6, -3.6], color=INK, lw=5, zorder=6, solid_capstyle='round')
    for a in (0, 2 * np.pi / 3, 4 * np.pi / 3): ax.plot(*zip((x1, 0), P(x1, a + .5)), color=INK, lw=3, zorder=5.5)
    ax.text(1.2, -4.25, 'Exercise wheel of a squirrel', ha='center', va='center'); C = '#d98a4a'; P, x0, x1 = drum(11.4, 3, 6, 22, C, .28, 11, 6); ax.text(11.4, -4.25, 'Squirrel cage of an induction motor', ha='center', va='center')
    note(ax, 'End ring', P(x1, .9), (16.6, 3.6), ha='center', zorder=9); note(ax, 'Bars', (11.6, 1.0), (16.7, .3), zorder=9); return f

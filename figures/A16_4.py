from kit import *
from A16_h import *

def thy(d, a, b, gate='$i_G$', side=-1):
    """horizontal thyristor with its gate current arrow from below (side -1) or above"""
    e = elm.SCR().endpoints(a, b); d += e; g = e.absanchors['gate']; g = (float(g[0]), float(g[1]))
    if (g[1] - a[1]) * side < 0: return e
    if gate: arr(d, (g[0], g[1] + side * 1.5), (g[0], g[1] + side * .1), RED); T(d, (g[0] - .3, g[1] + side * 1.1), gate, RED, ha='right')
    return e

@fig('EE463/thyristor_rectifier')
def thyristor_rectifier():
    d = circ(22); rect(d, 0, 0, 3.6, 3.6); scr(d, (1.8, .4), (1.8, 3.2)); W(d, (-3.8, 1.8), (0, 1.8)); W(d, (1.8, 3.6), (1.8, 5), (5.8, 5)); W(d, (1.8, 0), (1.8, -1.4), (5.8, -1.4)); T(d, (-2.1, .5), '1- or\n3-phase\n(50/60 Hz)'); arr(d, (3.6, 5.45), (5.4, 5.45), RED); T(d, (4.5, 5.95), '$I_d$', RED); T(d, (5.4, 4.4), '+', BLUE); T(d, (5.4, 1.8), '$V_d$', BLUE); T(d, (5.4, -.8), MIN, BLUE); return d

@fig('EE463/thyristor_rectifier_VI')
def thyristor_rectifier_vi():
    f, ax = bare(8.6, 7, (-1.4, 7.2), (-4.4, 3.3)); s = dict(arrowstyle='-|>', color=INK, lw=1.8, mutation_scale=18, shrinkA=0, shrinkB=0); ax.annotate('', (4.4, 0), (-1, 0), arrowprops=s); ax.annotate('', (0, 2.9), (0, -2.4), arrowprops=s); lab(ax, 4.55, 0, '$I_d$', RED, ha='left', fontsize=20); lab(ax, -.15, 2.9, '$V_d$', BLUE, ha='right', fontsize=20); lab(ax, -.2, -.3, '0')
    x, y = 1.4, 1.5; ax.fill_between([0, x], [-y, -y], [y, y], color=BLUE, alpha=.07, lw=0)
    def cross(x0, x1, y0): ax.plot([x0, x1], [y0, y0], color=BLUE, lw=2.6); ax.plot(np.linspace(x0, x1, 4), [y0] * 4, 'x', color=BLUE, ms=9, mew=2.4)
    def hatch(p, q, n): 
        p, q = np.array(p, float), np.array(q, float); ax.plot(*zip(p, q), color=RED, lw=2.6)
        for t in np.linspace(.08, .92, n): c = p + t * (q - p); ax.plot([c[0] - .1, c[0] + .1], [c[1] - .13, c[1] + .13], color=RED, lw=2)
    cross(0, x, y); cross(0, x, -y); hatch((x, -y), (x, y), 7); lab(ax, 1.9, y, 'Rectification', ha='left', fontsize=20); lab(ax, 1.9, -y, 'Inversion', ha='left', fontsize=20)
    cross(.1, 1, -2.9); lab(ax, 1.3, -2.9, 'Limited by circuit configuration\nand the input voltage', ha='left'); hatch((.1, -3.9), (1, -3.9), 4); lab(ax, 1.3, -3.9, "Limited by the components'\ncurrent rating", ha='left'); return f

@fig('EE463/thyristor_R')
def thyristor_r():
    d = circ(24); vsrc(d, (0, 0), (0, 4), '$v_s$', sine=True); W(d, (0, 4), (.6, 4)); thy(d, (.6, 4), (2.6, 4)); W(d, (2.6, 4), (6, 4)); d += elm.Resistor().endpoints((6, 4), (6, 0)); W(d, (6, 0), (0, 0)); T(d, (6.65, 2), '$R$', ha='left'); ihead(d, (3.8, 4.45), (5, 4.45), '$i$'); T(d, (3.7, 3.3), '+', BLUE); T(d, (3.7, 2), '$v_d$', BLUE); T(d, (3.7, .7), MIN, BLUE); return d
@fig('EE463/thyristor_RL')
def thyristor_rl():
    d = circ(24); vsrc(d, (0, 0), (0, 4), '$v_s$', sine=True); W(d, (0, 4), (.4, 4)); thy(d, (.4, 4), (2.4, 4)); E(d, elm.Inductor2, (2.4, 4), (5.4, 4)); W(d, (5.4, 4), (7.2, 4)); d += elm.Resistor().endpoints((7.2, 4), (7.2, 0)); W(d, (7.2, 0), (0, 0)); T(d, (7.8, 2), '$R$', ha='left'); T(d, (3.9, 3.4), '$L$'); T(d, (2.7, 4.7), '+', BLUE); T(d, (3.9, 4.95), '$v_L$', BLUE); T(d, (5.1, 4.7), MIN, BLUE); ihead(d, (5.9, 4.45), (7, 4.45), '$i$')
    T(d, (2.9, 3.2), '+', BLUE); T(d, (2.9, 1.9), '$v_d$', BLUE); T(d, (2.9, .6), MIN, BLUE); T(d, (6.3, 3.3), '+', BLUE); T(d, (6.6, 2), r'$v_R=Ri$', BLUE, ha='right'); T(d, (6.3, .7), MIN, BLUE); return d
@fig('EE463/thyristor_DC')
def thyristor_dc():
    d = circ(24); vsrc(d, (0, 0), (0, 4), '$v_s$', sine=True); W(d, (0, 4), (.4, 4)); thy(d, (.4, 4), (2.4, 4)); T(d, (.35, 4.7), '+', BLUE); T(d, (1.4, 4.95), r'$v_\mathrm{thy}$', BLUE); T(d, (2.45, 4.7), MIN, BLUE); E(d, elm.Inductor2, (2.4, 4), (5.6, 4)); W(d, (5.6, 4), (7.2, 4)); T(d, (4, 3.4), '$L$'); T(d, (3.0, 4.7), '+', BLUE); T(d, (4, 4.95), '$v_L$', BLUE); T(d, (5.1, 4.7), MIN, BLUE); ihead(d, (5.9, 4.45), (7, 4.45), '$i$')
    d += elm.BatteryCell().endpoints((7.2, 4), (7.2, 0)); W(d, (7.2, 0), (0, 0)); T(d, (2.9, 3.2), '+', BLUE); T(d, (2.9, 1.9), '$v_d$', BLUE); T(d, (2.9, .6), MIN, BLUE); T(d, (6.4, 3), '+', BLUE); T(d, (6.5, 2), '$E_d$', BLUE, ha='right'); T(d, (6.4, 1), MIN, BLUE); return d

@fig('EE463/thyristor_RL_freewheeling')
def thyristor_fw():
    d = circ(22); H = 5.6; vsrc(d, (0, 0), (0, H), None, sine=True, side=1); T(d, (.75, H / 2), '$V_s(t)$', BLUE, ha='left'); W(d, (0, H), (1, H)); e = elm.SCR().endpoints((1, H), (3.4, H)).flip(); d += e; g = [float(c) for c in e.absanchors['gate']][:2]; W(d, (3.4, H), (9, H)); W(d, (0, 0), (9, 0)); up = 1 if g[1] > H else -1
    arr(d, (g[0], g[1] + up * 1.4), (g[0], g[1] + up * .1), RED); T(d, (g[0] + .3, g[1] + up * 1.1), '$i_g$', RED, ha='left'); T(d, (.95, H - .8), '+', BLUE); T(d, (2.2, H - .85), r'$V_\mathrm{thy}(t)$', BLUE); T(d, (3.55, H - .8), MIN, BLUE)
    d += elm.Diode().endpoints((5, 0), (5, H)); T(d, (4.4, H / 2), '$D$', ha='right'); ihead(d, (6.2, H + .4), (7.4, H + .4), '$i(t)$'); E(d, elm.Inductor2, (9, H), (9, H / 2)); d += elm.Resistor().endpoints((9, H / 2), (9, 0)); T(d, (8.4, 4.2), '$L$', ha='right'); T(d, (8.4, 1.4), '$R$', ha='right')
    T(d, (6.4, H - 1.1), '+', BLUE); T(d, (6.4, H / 2), '$V_o(t)$', BLUE); T(d, (6.4, 1.1), MIN, BLUE)
    for y, n in ((4.2, '$V_L(t)$'), (1.4, '$V_R(t)$')): T(d, (9.8, y + .9), '+', BLUE); T(d, (9.6, y), n, BLUE, ha='left'); T(d, (9.8, y - .9), MIN, BLUE)
    dot(d, (5, 0), (5, H)); return d

def ac_side(d, y1, y0, xl=-3.4, Ls=False, name='$v_s$', cur='$i_s$', vL=False):
    """supply left of the bridge: upper wire y1, lower wire y0 (goes round the source)"""
    H = 3.2; yb = y1 - H; vsrc(d, (xl, yb), (xl, y1), name, sine=True); W(d, (xl, yb), (-1.55, yb), (-1.55, y0)) if abs(yb - y0) > .05 else None
    if Ls: E(d, elm.Inductor2, (xl, y1), (0, y1)); T(d, (xl / 2, y1 + (-.6 if vL else .6)), '$L_s$')
    else: W(d, (xl, y1), (0, y1))
def bridge(d, names=('$T_1$', '$T_3$', '$T_4$', '$T_2$'), h=3.1, w=2.8, dev=None, lab=-.6, g=.65, xl=-3.4, **k):
    dev = dev or [elm.SCR] * 4; y1, y0 = h + g, h - g
    for x, ym, n0, n1, k0, k1 in ((0, y1, names[2], names[0], dev[2], dev[0]), (w, y0, names[3], names[1], dev[3], dev[1])):
        W(d, (x, h - 1.0), (x, h + 1.0))
        for a, b, n, D in ((0, h - 1.0, n0, k0), (h + 1.0, 2 * h, n1, k1)):
            d += D().endpoints((x, a), (x, b))
            if n: T(d, (x + lab, (a + b) / 2), n, ha='right' if lab < 0 else 'left')
    ac_side(d, y1, y0, xl, **k); hop(d, -1.55, w, y0, [0]); dot(d, (0, y1), (w, y0), (w, 0), (w, 2 * h)); W(d, (0, 0), (w, 0)); W(d, (0, 2 * h), (w, 2 * h)); return 2 * h
def vdl(d, x, H, n='$v_d$'): T(d, (x, H - .6), '+', BLUE); T(d, (x, H / 2), n, BLUE); T(d, (x, .6), MIN, BLUE)

@fig('EE463/single_phase_thyristor')
def spt2():
    d = circ(22); H = bridge(d, (None,) * 4, Ls=True); E(d, elm.Inductor2, (2.8, H), (6.4, H)); T(d, (4.6, H - .65), '$L_d$'); ihead(d, (4, H + .55), (5.2, H + .55), '$i_d$'); W(d, (6.4, H), (6.4, H / 2 + .6)); bx(d, (6.4, H / 2), 2, 1.2, 'Load'); W(d, (6.4, H / 2 - .6), (6.4, 0), (2.8, 0)); vdl(d, 4.1, H - .8); return d
@fig('EE463/single_phase_thyristor_ideal')
def spti():
    d = circ(22); H = bridge(d); ihead(d, (-2.4, 4.2), (-1.2, 4.2), '$i_s$'); W(d, (2.8, H), (6.4, H)); W(d, (2.8, 0), (6.4, 0)); isrc(d, (6.4, H), (6.4, 0), '$I_d$'); vdl(d, 4.6, H); return d
@fig('EE463/thyristor_Ls')
def tls():
    d = circ(22); H = bridge(d, (None,) * 4, Ls=True, vL=True); y = 3.75; T(d, (-2.75, y + .6), '+', BLUE); T(d, (-1.7, y + .85), '$v_{L_s}$', BLUE); T(d, (-.65, y + .6), MIN, BLUE); ihead(d, (-1.0, y - .35), (-.25, y - .35), '$i_s$', off=(-.1, -.5)); W(d, (2.8, H), (6.4, H)); W(d, (2.8, 0), (6.4, 0)); isrc(d, (6.4, H), (6.4, 0), '$I_d$'); vdl(d, 4.6, H); return d
@fig('EE463/practical_thyristor')
def prac():
    d = circ(22); H = bridge(d, (None,) * 4, Ls=True); ihead(d, (-1.1, 3.35), (-.3, 3.35), '$i_s$', off=(-.1, -.5)); E(d, elm.Inductor2, (2.8, H), (6.4, H), '$L_d$'); d += elm.Resistor().endpoints((6.4, H), (6.4, H - 2.8)); T(d, (6.95, H - 1.4), r'$r_d\approx 0$', ha='left'); d += elm.SourceV().endpoints((6.4, 0), (6.4, H - 2.8)); T(d, (7.25, 1.7), '$E_d$', BLUE, ha='left'); W(d, (2.8, 0), (6.4, 0)); T(d, (3.5, H - .6), '+', BLUE); T(d, (4.3, H / 2), '$v_d$', BLUE); T(d, (3.5, .6), MIN, BLUE); return d

def hart(d, names, load):
    H = bridge(d, names, lab=.55, name=None); T(d, (-4.4, 2.15), '$v_s=$\n' + r'$V_m\,\sin\omega t$', BLUE, ha='right'); W(d, (2.8, H), (6.4, H)); W(d, (2.8, 0), (6.4, 0)); load(d, H); return H
@fig('EE463/1ph_thyristor_resistive')
def hart_r():
    d = circ(22); H = hart(d, ('$S_1$', '$S_3$', '$S_4$', '$S_2$'), lambda d, H: [d.add(elm.Resistor().endpoints((6.4, H), (6.4, 0)))]); vdl(d, 7.4, H, '$v_o$'); return d
@fig('EE463/1ph_thyristor_rl')
def hart_rl():
    d = circ(22)
    def load(d, H): d.add(elm.Resistor().endpoints((6.4, H), (6.4, H / 2))); d.add(elm.Inductor2().endpoints((6.4, H / 2), (6.4, 0))); T(d, (5.8, .75 * H), '$R$', ha='right'); T(d, (5.8, .25 * H), '$L$', ha='right'); ihead(d, (6.8, H - .1), (6.8, H - 1.1), '$i_o$', off=(.25, 0), ha='left')
    H = hart(d, (None,) * 4, load); T(d, (7.4, H - 1.8), '+', BLUE); T(d, (7.4, H / 2), '$v_o$', BLUE); T(d, (7.4, .6), MIN, BLUE); return d

def rl_load(d, H, x): d.add(elm.Resistor().endpoints((x, H), (x, H / 2))); d.add(elm.Inductor2().endpoints((x, H / 2), (x, 0))); T(d, (x - .55, .75 * H), '$R$', ha='right'); T(d, (x - .55, .25 * H), '$L$', ha='right')
@fig('EE463/A16_full_bridge_freewheeling')
def fb_fw():
    d = circ(22); H = bridge(d, ('$Q_1$', '$Q_2$', '$Q_3$', '$Q_4$'), lab=.55, name='$E_s$'); W(d, (2.8, H), (8.6, H)); W(d, (2.8, 0), (8.6, 0)); d += elm.Diode().endpoints((5.6, 0), (5.6, H)); T(d, (6.15, H / 2), '$D_1$', ha='left'); dot(d, (5.6, 0), (5.6, H)); rl_load(d, H, 8.6); ihead(d, (3.8, H + .45), (5, H + .45), '$I_o$'); vdl(d, 9.7, H, '$E_o$'); return d
@fig('EE463/A16_half_controlled')
def hc1():
    d = circ(22); H = bridge(d, ('$Q_1$', '$D_1$', '$Q_2$', '$D_2$'), lab=.55, name='$E_s$', dev=[elm.SCR, elm.Diode, elm.SCR, elm.Diode]); W(d, (2.8, H), (6.8, H)); W(d, (2.8, 0), (6.8, 0)); rl_load(d, H, 6.8); vdl(d, 7.9, H, '$V_d$'); return d
@fig('EE463/A16_half_controlled_fwd')
def hc2():
    d = circ(22); H = bridge(d, ('$Q_1$', '$Q_2$', '$D_1$', '$D_2$'), lab=.55, name='$E_s$', dev=[elm.SCR, elm.SCR, elm.Diode, elm.Diode]); W(d, (2.8, H), (8.6, H)); W(d, (2.8, 0), (8.6, 0)); d += elm.Diode().endpoints((5.6, 0), (5.6, H)); T(d, (6.15, H / 2), '$D_3$', ha='left'); dot(d, (5.6, 0), (5.6, H)); rl_load(d, H, 8.6); vdl(d, 9.7, H, '$V_d$'); return d

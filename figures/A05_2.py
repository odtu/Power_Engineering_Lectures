"""EE361/21 and 22: buck and boost converters"""
from kit import *

def mix(d, x, y, draw):
    """circuit d with matplotlib drawing on top, in the same coordinates; x, y = visible range"""
    r = d.draw(show=False); f, ax = r.fig, r.fig.axes[0]; draw(ax)
    f.set_size_inches((x[1] - x[0]) * .5, (y[1] - y[0]) * .5); ax.set_position([0, 0, 1, 1]); ax.set_xlim(*x); ax.set_ylim(*y); ax.set_aspect('equal'); ax.axis('off'); return f
def ln(d, *p, color=INK, ls='-'):
    for a, b in zip(p[:-1], p[1:]): d.add(elm.Line().at(a).to(b).color(color).linestyle(ls))
def dot(d, *p, color=INK):
    for q in p: d.add(elm.Dot().at(q).color(color))
def text(d, xy, s, color=INK, ha='center', size=None): d.add(elm.Label().at(xy).label(s, color=color, halign=ha, valign='center', **({'fontsize': size} if size else {})))
def iarrow(d, a, b, label, loc='top', ofst=.1): d.add(elm.Arrow().at(a).to(b).color(RED).label(label, loc=loc, color=RED, ofst=ofst))
def lever(d, a, b, on=False, color=INK, side=1):
    """switch between two points: a = pivot, b = contact; the lever opens to the left of a->b (side=1)"""
    a, b = np.array(a, float), np.array(b, float); u = (b - a) / np.hypot(*(b - a)); n = np.array([-u[1], u[0]]) * side; m = (a + b) / 2; p, q = m - .6 * u, m + .6 * u
    ln(d, tuple(a), tuple(p), color=color); ln(d, tuple(q), tuple(b), color=color); ln(d, tuple(p), tuple(q + (.0 if on else .6) * n - (0 if on else .1) * u), color=color)
    if on: [d.add(elm.Dot(radius=.09).at(tuple(z)).color(color)) for z in (p, q)]

def dc_frame(d, h=4.6, x1=12):
    """source and load of the 100 V to 50 V example"""
    d += elm.SourceV().endpoints((0, 0), (0, h)).label('$V_g$\n100 V', color=BLUE, ofst=.2)
    d += (R := elm.Resistor().endpoints((x1, h), (x1, 0)).label('$R$\n5 \u03a9', loc='top', ofst=.25))
    pm(d, (x1 + 1.2, h - .7), (x1 + 1.2, .7), '$V$ = 50 V'); iarrow(d, (x1 - 1.5, h + .45), (x1 - .1, h + .45), '$I$ = 10 A')
def pin_pout(d, x1, a, eq='='): text(d, (.0, -1.0), '$P_{in}$ %s 1000 W' % eq); text(d, (x1, -1.0), '$P_{out}$ = 500 W')
def dashed_box(ax, x0, x1, y0, y1): ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, fill=False, ec=GREY, lw=1.6, ls=(0, (4, 3))))

@fig('EE361/simple_dc_dc', 'EE463/simple_dc_dc')
def simple_dc_dc():
    d = circuit(fontsize=19); dc_frame(d); block(d, (6, 2.3), 6, 5.6, 'Dc-dc\nconverter', fontsize=24)
    for y in (4.6, 0): ln(d, (0, y), (3, y)); ln(d, (9, y), (12, y))
    return d
@fig('EE361/resistive_voltage_divider', 'EE463/resistive_voltage_divider')
def divider():
    d = circuit(fontsize=19); dc_frame(d); ln(d, (0, 4.6), (3.6, 4.6)); d += elm.ResistorVar().endpoints((3.6, 4.6), (7.4, 4.6)); ln(d, (7.4, 4.6), (12, 4.6)); ln(d, (0, 0), (12, 0))
    text(d, (4.1, 3.7), '+', BLUE); text(d, (5.5, 3.7), '50 V', BLUE); text(d, (6.9, 3.7), '\u2212', BLUE); text(d, (5.5, 2.4), '$P_{loss}$ = 500 W', RED); pin_pout(d, 12, 0)
    return mix(d, (-2.6, 15.4), (-1.5, 6.2), lambda ax: dashed_box(ax, 2.2, 9.2, -.5, 5.5))
@fig('EE361/linear_regulator', 'EE463/linear_regulator')
def linear_regulator():
    d = circuit(fontsize=19); h = 5; dc_frame(d, h); ln(d, (0, 0), (12, 0)); c, e = (3.6, h), (5.4, h)
    ln(d, (0, h), c); ln(d, e, (12, h)); ln(d, (3.75, h - .75), (5.25, h - .75)); ln(d, c, (4.2, h - .75)); d += elm.Arrow().at((4.8, h - .75)).to(e); ln(d, (4.5, h - .75), (4.5, 3.35))
    text(d, (4.5, 2.5), 'linear amplifier\nand base driver', size=17)
    text(d, (3.2, 5.75), '+', BLUE); text(d, (4.5, 5.75), '50 V', BLUE); text(d, (5.8, 5.75), '\u2212', BLUE); dot(d, (8, h)); d += elm.Arrow().at((8, h)).to((8, 3.0)); d += elm.Arrow().at((7.5, 2.5)).to((6.25, 2.5)); d += elm.Arrow().at((9.9, 2.5)).to((8.5, 2.5)); text(d, (9.35, 3.0), '$V_{ref}$', BLUE)
    text(d, (7.0, .75), r'$P_{loss}$ $\approx$ 500 W', RED); pin_pout(d, 12, 0, r'$\approx$')
    def more(ax):
        ax.add_patch(Rectangle((2.75, 1.65), 3.5, 1.7, fill=False, ec=INK, lw=2.2)); ax.add_patch(Circle((8, 2.5), .5, fc='white', ec=INK, lw=2.2, zorder=5)); k = .5 * np.sqrt(.5)
        for s in (1, -1): ax.plot([8 - k, 8 + k], [2.5 - s * k, 2.5 + s * k], color=INK, lw=1.6, zorder=6)
        ax.text(8, 2.82, '\u2212', ha='center', va='center', zorder=7, fontsize=15); ax.text(8.32, 2.5, '+', ha='center', va='center', zorder=7, fontsize=15); dashed_box(ax, 2.3, 10.2, -.5, 6.3)
    return mix(d, (-2.6, 15.4), (-1.5, 6.8), more)

@fig('EE361/lossy_elements', 'EE463/lossy_elements')
def lossy_elements():
    d = circuit(fontsize=20); y = 4.2                                    # height of the symbols' centres
    d += elm.Resistor().endpoints((1.6, 6.4), (1.6, 2.0)); d += elm.Capacitor().endpoints((5.2, 6.4), (5.2, 2.0)).scale(1.4)
    d += elm.Inductor(loops=4).endpoints((7.2, 6.3), (10.4, 6.3)).scale(1.5); windings(d, (8.8, 3.6), h=2.6, names=(None, None))
    b = 13.0; ln(d, (b - 1.2, y), (b, y)); ln(d, (b, y - 1), (b, y + 1)); ln(d, (b, y + .35), (b + .9, y + 1), (b + .9, 6.4)); d += elm.Arrow().at((b, y - .35)).to((b + .9, y - 1)); ln(d, (b + .9, y - 1), (b + .9, 2.2))
    m = 18.2; ty = 6.2                                                     # switched MOSFET with its gate drive
    ln(d, (m - 1.9, ty), (m - .7, ty), (m - .7, ty - .5)); ln(d, (m + .7, ty - .5), (m + .7, ty), (m + 2.4, ty), (m + 2.4, 3.7), (m + 1.8, 3.7)); d += elm.Arrow().at((m, ty)).to((m, ty - .5)); ln(d, (m, ty), (m + .7, ty)); 
    for q in (-.7, 0, .7): ln(d, (m + q - .25, ty - .5), (m + q + .25, ty - .5))
    ln(d, (m - .85, ty - .75), (m + .85, ty - .75)); ln(d, (m, ty - .75), (m, 3.7), (m + .8, 3.7)); d += elm.SourceV().endpoints((m + 1.8, 3.7), (m + .8, 3.7)); ln(d, (m + 2.4, ty), (m + 3, ty))
    def more(ax):
        for x in (1.6, 13.1):
            for s in (1, -1): ax.plot([x - 1.35, x + 1.35], [y - s * 2.1, y + s * 2.1], color=RED, lw=6, alpha=.75, zorder=10, solid_capstyle='butt')
        ax.add_patch(Rectangle((-.2, -.4), 22.6, 7.6, fill=False, ec=INK, lw=2))
        for x in (3.5, 6.8, 11.0): ax.plot([x, x], [-.4, 7.2], color=INK, lw=1.4)
        ax.plot([15.4, 15.4], [.85, 7.2], color=INK, lw=1.4)
        for x, s in ((1.65, 'Resistors'), (5.15, 'Capacitors'), (8.9, 'Magnetics'), (16.7, 'Semiconductor devices')): ax.text(x, .25, s, ha='center', va='center', fontsize=20)
        ax.text(13.1, 1.15, 'Linear mode', ha='center', va='center', fontsize=18); ax.text(18.9, 1.15, 'Switched mode', ha='center', va='center', fontsize=18)
        g = (17.2, 2.0); ax.plot([17.2, 17.2, 18.3, 18.3, 20.1, 20.1, 20.7], [2.05, 2.8, 2.8, 2.05, 2.05, 2.8, 2.8], color=BLUE, lw=2.2); ax.annotate('', (21.4, 2.05), (17.2, 2.05), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.3, shrinkA=0, shrinkB=0)); ax.annotate('', (17.2, 3.35), (17.2, 2.05), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.3, shrinkA=0, shrinkB=0))
        ax.text(18.3, 1.72, '$DT_s$', ha='center', va='center', fontsize=16); ax.text(20.1, 1.72, '$T_s$', ha='center', va='center', fontsize=16)
    return mix(d, (-.3, 22.5), (-.5, 7.3), more)

@fig('EE361/switch_mode_dc_dc', 'EE463/switch_mode_dc_dc')
def simplest_switch():
    d = circuit(fontsize=22); ln(d, (0, 7), (3.4, 7)); lever(d, (3.4, 7), (3.4, 3.6), side=-1); d += elm.Resistor().endpoints((3.4, 3.6), (3.4, 0)).label('$R$', loc='bottom', ofst=.2); ln(d, (3.4, 3.6), (7, 3.6)); ln(d, (0, 0), (7, 0)); dot(d, (3.4, 3.6), (3.4, 0))
    for q in ((0, 7), (0, 0), (7, 3.6), (7, 0)): d += elm.Dot(open=True).at(q)
    pm(d, (.5, 6.2), (.5, .7), '$V_d$'); pm(d, (6.5, 3), (6.5, .6), '$V_o$'); return d

@fig('EE361/switch_mode_dc_dc2', 'EE463/switch_mode_dc_dc2')
def chopped():
    f, ax = waves(1, w=10, h=5); D = 2 / 3; t = [0, D, D, 1, 1, 1.35]; ax.plot(t, [1, 1, 0, 0, 1, 1], color=BLUE, lw=3); shade(ax, [0, D], [1, 1], color=BLUE, alpha=.1); axis(ax, '$v_o$', '$t$', x=(0, 1.4), y=(-.75, 1.05), color=BLUE)
    ax.plot([0, 1.4], [D, D], color=GREEN, lw=2, ls=(0, (7, 4))); ymark(ax, 0, '0')
    for x, h, n, c in ((.33, 1, '$V_d$', BLUE), (1.27, D, '$V_o$', GREEN)): ax.annotate('', (x, h), (x, 0), arrowprops=dict(arrowstyle='<|-|>', color=c, lw=1.5, mutation_scale=14, shrinkA=0, shrinkB=0)); ax.text(x, h * .42, n, color=c, ha='center', va='center', fontsize=22, bbox=dict(fc='white' if c == GREEN else '#e9edf5', ec='none', pad=2))
    for x, y in ((0, -.72), (D, -.4), (1, -.72)): ax.plot([x, x], [y, -.03], color=GREY, lw=1.2)
    dim(ax, 0, D, -.3, '$t_{on}$'); dim(ax, D, 1, -.3, '$t_{off}$'); dim(ax, 0, 1, -.62, '$T_s$'); return f

@fig('EE361/step_down_low_pass', 'EE463/step_down_low_pass', 'EE464/step_down_low_pass')
def buck_lpf():
    d = circuit(fontsize=20); h = 3.4; ln(d, (0, 6.6), (3, 6.6)); lever(d, (3, 6.6), (3, h), side=-1); ln(d, (0, 0), (15.4, 0)); d += elm.Diode().endpoints((3, 0), (3, h)).scale(1.4)
    ln(d, (3, h), (5.4, h)); d += elm.Inductor(loops=4).endpoints((5.4, h), (8.2, h)).scale(1.5).label('$L$', loc='bottom', ofst=.15); ln(d, (8.2, h), (15.4, h)); d += elm.Capacitor().endpoints((9.4, h), (9.4, 0)).label('$C$', loc='bottom', ofst=.2)
    d += elm.Resistor().endpoints((15.4, h), (15.4, 0)).label('$R$\n(load)', loc='bottom', ofst=.3); dot(d, (3, h), (3, 0), (9.4, h), (9.4, 0)); [d.add(elm.Dot(open=True).at(q)) for q in ((0, 6.6), (0, 0), (12.6, h), (12.6, 0))]
    iarrow(d, (.8, 7.05), (2.3, 7.05), '$i_d$'); iarrow(d, (6, h + .75), (7.6, h + .75), '$i_L$'); iarrow(d, (12.4, h + .45), (14, h + .45), '$i_o$')
    pm(d, (.5, 5.8), (.5, .6), '$V_d$'); pm(d, (2, 2.9), (2, .5), '$v_{oi}$'); text(d, (5.6, 1.9), '+', BLUE); text(d, (6.8, 1.9), '$v_L$', BLUE); text(d, (8.0, 1.9), '\u2212', BLUE); pm(d, (12.6, 2.85), (12.6, .55), '$v_o=V_o$')
    def more(ax): dashed_box(ax, 4.7, 10.7, -.7, 5.5); ax.text(7.7, 5.7, 'Low-pass filter', ha='center', va='bottom', fontsize=20)
    return mix(d, (-.4, 18), (-.9, 7.9), more)

def stage(d, kind, on, h=4.6, col=None):
    """buck or boost with the conducting path in red (col); labels as on the slides"""
    A, O = RED, INK; s, D = (A, O) if on else (O, A)
    if kind == 'buck':
        d += elm.SourceV().endpoints((0, 0), (0, h)).color(s).label('$V_d$', ofst=.2, color=BLUE); ln(d, (0, h), (1.4, h), color=s); lever(d, (1.4, h), (4, h), on, s); ln(d, (0, 0), (5, 0), color=s); ln(d, (4, h), (5, h), color=s)
        d += elm.Diode().endpoints((5, 0), (5, h)).color(D).scale(1.5); ln(d, (5, h), (6.4, h), color=A); d += elm.Inductor(loops=4).endpoints((6.4, h), (9.2, h)).scale(1.5).color(A).label('$L$', loc='top', ofst=.15, color=INK)
        ln(d, (9.2, h), (14.4, h), color=A); ln(d, (5, 0), (14.4, 0), color=A); d += elm.Capacitor().endpoints((11.6, h), (11.6, 0)).color(A).label('$C$', loc='top', ofst=.2, color=INK); d += elm.Resistor().endpoints((14.4, h), (14.4, 0)).color(A).label('$R$', loc='top', ofst=.2, color=INK)
        dot(d, (5, h), (5, 0), color=A); dot(d, (11.6, h), (11.6, 0), color=A); pm(d, (15.3, h - .7), (15.3, .7), '$V_o$')
        for q, n, z in ((6.4, '+', 0), (7.8, '$v_L$', 0), (9.2, '\u2212', 0)): text(d, (q, h - .75), n, BLUE)
        iarrow(d, (9.5, h + .4), (10.9, h + .4), '$i_L$')
        if on: iarrow(d, (.1, h + .4), (1.5, h + .4), '$i_d = i_L$')
        else: iarrow(d, (4.3, .5), (4.3, 1.8), '$i_L$', loc='top')
    else:
        d += elm.SourceV().endpoints((0, 0), (0, h)).color(A).label('$V_d$', ofst=.2, color=BLUE); ln(d, (0, h), (1.4, h), color=A); d += elm.Inductor(loops=4).endpoints((1.4, h), (4.2, h)).scale(1.5).color(A).label('$L$', loc='top', ofst=.15, color=INK)
        ln(d, (4.2, h), (5.8, h), color=A); ln(d, (0, 0), (5.8, 0), color=A); lever(d, (5.8, 0), (5.8, h), on, s, side=-1); ln(d, (5.8, h), (6.6, h), color=D); d += elm.Diode().endpoints((6.6, h), (9.2, h)).color(D).scale(1.5); ln(d, (9.2, h), (10.6, h), color=D)
        ln(d, (5.8, 0), (10.6, 0), color=D); L = ORANGE if on else A                            # the load loop: fed by the capacitor while the switch is on
        ln(d, (10.6, h), (13.6, h), color=L); ln(d, (10.6, 0), (13.6, 0), color=L); d += elm.Capacitor().endpoints((10.6, h), (10.6, 0)).color(L).label('$C$', loc='top', ofst=.2, color=INK); d += elm.Resistor().endpoints((13.6, h), (13.6, 0)).color(L).label('$R$', loc='top', ofst=.2, color=INK)
        dot(d, (5.8, h), (5.8, 0), color=A); dot(d, (10.6, h), (10.6, 0), color=L); pm(d, (14.5, h - .7), (14.5, .7), '$V_o$')
        for q, n in ((1.4, '+'), (2.8, '$v_L$'), (4.2, '\u2212')): text(d, (q, h - .75), n, BLUE)
        iarrow(d, (.0, h + .4), (1.3, h + .4), '$i_L$')
        if on: iarrow(d, (6.3, 3.9), (6.3, 2.6), '$i_L$', loc='bottom'); d += elm.Arrow().at((11.3, h + .4)).to((12.7, h + .4)).color(ORANGE).label('$i_o$', color=ORANGE)
        else: iarrow(d, (9.0, h + .4), (10.4, h + .4), '$i_L$'); 
    return d
@fig('EE361/buck_on')
def buck_on(): return stage(circuit(fontsize=20), 'buck', True)
@fig('EE361/buck_off')
def buck_off(): return stage(circuit(fontsize=20), 'buck', False)
@fig('EE361/boost_on')
def boost_on(): return stage(circuit(fontsize=20), 'boost', True)
@fig('EE361/boost_off')
def boost_off(): return stage(circuit(fontsize=20), 'boost', False)

@fig('EE361/buck_modes')
def buck_modes():
    d = circuit(fontsize=20); h = 5.2; d += elm.SourceV().endpoints((0, 0), (0, h)).label('$V_{IN}$', color=BLUE, ofst=.2); ln(d, (0, h), (1.2, h)); lever(d, (1.2, h), (4, h)); text(d, (2.6, h + 1.0), '$S_1$'); ln(d, (4, h), (5.4, h)); d += elm.Diode().endpoints((4.2, 0), (4.2, h)).scale(1.5).label('$D_1$', loc='top', ofst=.25)
    d += elm.Inductor(loops=4).endpoints((5.4, h), (8.2, h)).scale(1.5).label('$L_1$', ofst=.2); ln(d, (8.2, h), (13.4, h)); ln(d, (0, 0), (13.4, 0)); d += elm.Capacitor().endpoints((9.8, h), (9.8, 0)).label('$C_1$', loc='top', ofst=.2); d += elm.Resistor().endpoints((13.4, h), (13.4, 0)).label('$R_L$', loc='bottom', ofst=.2); dot(d, (4.2, h), (4.2, 0), (9.8, h), (9.8, 0)); text(d, (15.4, h / 2), '$V_{OUT}$', BLUE)
    def more(ax):
        P = dict(solid_joinstyle='round', lw=3)
        for pts, c, ls in (([(.75, .55), (.75, 4.35), (12.3, 4.35), (12.3, .55), (.9, .55)], RED, '-'), ([(5.0, 1.0), (5.0, 3.7), (11.6, 3.7), (11.6, 1.0), (5.15, 1.0)], GREEN, (0, (5, 3)))):
            q = np.array(pts); ax.plot(q[:-1, 0], q[:-1, 1], color=c, ls=ls, zorder=1, **P); ax.annotate('', q[-1], q[-2] - np.array([(q[-2, 0] - q[-1, 0]) * .9, 0]), arrowprops=dict(arrowstyle='-|>', color=c, lw=3, mutation_scale=20, shrinkA=0, shrinkB=0)); ax.plot([q[-2, 0], q[-1, 0] + .3], [q[-1, 1]] * 2, color=c, ls=ls, zorder=1, **P)
        for y, c, ls, s in ((-1.1, RED, '-', 'Current flow, $S_1$ closed'), (-2.1, GREEN, (0, (5, 3)), 'Current flow, $S_1$ open')): ax.plot([2, 4], [y, y], color=c, lw=3, ls=ls); ax.text(4.5, y, s, va='center', fontsize=20)
    return mix(d, (-1.9, 16.4), (-2.6, 6.8), more)

def two_circuits(d, kind, h=3.0):
    """the equivalent circuits for t_on (left) and t_off (right), below the waveforms"""
    for x, on in ((0, True), (11.2, False)):
        ln(d, (x, h), (x + 1, h)) if kind == 'boost' or on else ln(d, (x, h), (x + 1.2, h)); z = x + (3.3 if kind == 'buck' and not on else 1)
        if kind == 'buck' and not on: ln(d, (x + 2.7, 0), (x + 2.7, h), (z, h)); dot(d, (x + 2.7, 0)) 
        d += elm.Inductor(loops=4).endpoints((z, h), (z + 2, h)).scale(1.5).label('$L$', loc='bottom', ofst=.1); iarrow(d, (z + .4, h + .5), (z + 1.6, h + .5), '$i_L$'); [text(d, (z + q, h - 1.15), n, BLUE) for q, n in ((.1, '+'), (1, '$v_L$'), (1.9, '\u2212'))]
        c = x + (5.95 if kind == 'buck' else 5.2); r = c + 2.1; cut = kind == 'boost' and on
        if cut: ln(d, (z + 2, h), (z + 2.6, h), (z + 2.6, 0)); dot(d, (z + 2.6, 0), (c, 0)); ln(d, (c, h), (r, h))
        else: ln(d, (z + 2, h), (r, h)); dot(d, (c, h), (c, 0))
        ln(d, (x, 0), (r, 0)); d += elm.Capacitor().endpoints((c, h), (c, 0)).label('$C$', loc='bottom' , ofst=.1); d += elm.Resistor().endpoints((r, h), (r, 0)).label('$R$', loc='top', ofst=.1); pm(d, (r + .8, h - .3), (r + .8, .3), '$V_o$'); pm(d, (x + .2, h - .6), (x + .2, .5), '$V_d$')
        for q in ((x, h), (x, 0)): d += elm.Dot(open=True).at(q)
def two_waves(ax, kind, Y1, Y2, X0=3.6, T=8.4, D=.6, H=1.45):
    """v_L around the height Y1, i_L above Y2; time axis from X0"""
    up, dn = (1 - D, -D) if kind == 'buck' else (1 - D, -D); k = H / max(up, -dn) * 1.0; on = X0 + D * T; e = X0 + T; w = 1.35 * T; a = dict(arrowstyle='-|>', color=INK, lw=1.4, mutation_scale=15, shrinkA=0, shrinkB=0)
    ax.annotate('', (X0 + w + .9, Y1), (X0, Y1), arrowprops=a); ax.annotate('', (X0, Y1 + H + .75), (X0, Y1 - H - .2), arrowprops=a); ax.annotate('', (X0 + w + .9, Y2), (X0, Y2), arrowprops=a); ax.annotate('', (X0, Y2 + 2.6), (X0, Y2 - .1), arrowprops=a)
    ax.plot([X0, on, on, e, e, X0 + w], [Y1 + k * up, Y1 + k * up, Y1 + k * dn, Y1 + k * dn, Y1 + k * up, Y1 + k * up], color=BLUE, lw=3)
    ax.fill_between([X0, on], Y1, Y1 + k * up, color=BLUE, alpha=.18, lw=0); ax.fill_between([on, e], Y1 + k * dn, Y1, color=RED, alpha=.18, lw=0); ax.text((X0 + on) / 2, Y1 + k * up / 2, 'A', ha='center', va='center', fontsize=19); ax.text((on + e) / 2, Y1 + k * dn / 2, 'B', ha='center', va='center', fontsize=19)
    n = ('$V_d-V_o$', '$-V_o$') if kind == 'buck' else ('$V_d$', '$V_d-V_o$'); ax.text(on + .15, Y1 + k * up, n[0], color=BLUE, va='center', fontsize=19); ax.text(e + .15, Y1 + k * dn, n[1], color=BLUE, va='center', fontsize=19)
    m, r = 1.45, .4 if kind == 'buck' else .6; ax.plot([X0, on, e, X0 + w], [Y2 + m - r, Y2 + m + r, Y2 + m - r, Y2 + m - r + 2 * r * .35 / D], color=RED, lw=3); ax.plot([X0, X0 + w + .5], [Y2 + m] * 2, color=GREY, lw=1.4, ls=(0, (6, 4)))
    q = X0 + w + .1; ax.annotate('', (q, Y2 + m), (q, Y2), arrowprops=dict(arrowstyle='<|-|>', color=RED, lw=1.3, mutation_scale=12, shrinkA=0, shrinkB=0)); ax.text(q + .15, Y2 + .72, '$I_L=I_o$' if kind == 'buck' else '$I_L$', color=RED, va='center', fontsize=19)
    for s, x, y in (('$v_L$', X0 - .2, Y1 + H + .6), ('$i_L$', X0 - .2, Y2 + 2.45)): ax.text(x, y, s, color=BLUE if s == '$v_L$' else RED, ha='right', va='center', fontsize=21)
    for y in (Y1, Y2): ax.text(X0 - .2, y, '0', ha='right', va='center', fontsize=18); ax.text(X0 + w + 1.1, y, '$t$', va='center', fontsize=20)
    for x, y in ((on, Y1 + k * dn), (e, Y1 + k * dn)): ax.plot([x, x], [Y2 - 1.75, y], color=GREY, lw=1.1, ls=(0, (4, 4)), zorder=0)
    ax.plot([X0, X0], [Y2 - 1.75, Y2], color=GREY, lw=1.1, ls=(0, (4, 4)), zorder=0)
    def dm(x0, x1, y, s): ax.annotate('', (x1, y), (x0, y), arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=1.2, mutation_scale=12, shrinkA=0, shrinkB=0)); ax.text((x0 + x1) / 2, y, s, ha='center', va='center', fontsize=19, bbox=dict(fc='white', ec='none', pad=1.5))
    dm(X0, on, Y2 - .55, '$t_{on}$'); dm(on, e, Y2 - .55, '$t_{off}$'); dm(X0, e, Y2 - 1.3, '$T_s$'); return (X0 + on) / 2, (on + e) / 2
def conv_figure(kind):
    d = circuit(fontsize=19); two_circuits(d, kind)
    def more(ax):
        a, b = two_waves(ax, kind, 12.5, 7.6)
        ax.plot([a, 4.4], [5.75, 4.6], color=GREY, lw=1.6); ax.plot([b, 14.4], [5.75, 4.6], color=GREY, lw=1.6)
        ax.text(3.6, -.75, 'Switch on' , ha='center', va='center', fontsize=19); ax.text(15.6, -.75, 'Switch off', ha='center', va='center', fontsize=19)
    return mix(d, (-.4, 20.8), (-1.2, 15), more)
@fig('EE361/buck_converter_voltages', 'EE463/buck_converter_voltages', 'EE464/buck_converter_voltages')
def buck_wave(): return conv_figure('buck')
@fig('EE361/boost_on_off_voltage', 'EE463/boost_on_off_voltage', 'EE464/boost_on_off_voltage')
def boost_wave(): return conv_figure('boost')

@fig('EE361/boost_converter', 'EE463/boost_converter', 'EE464/boost_converter')
def boost_converter():
    d = circuit(fontsize=22); h, g = 4.4, 6.4; ln(d, (0, h), (.8, h)); d += elm.Inductor(loops=4).endpoints((.8, h), (4, h)).scale(1.5).label('$L$', ofst=.1); ln(d, (4, h), (4.6, h)); ln(d, (4.6, h), (4.6, g), (5.2, g)); d += elm.Diode().endpoints((5.2, g), (8.4, g)).scale(1.5); ln(d, (8.4, g), (13, g)); lever(d, (4.6, h), (4.6, 0), side=-1); ln(d, (0, 0), (13, 0))
    d += elm.Capacitor().endpoints((9, g), (9, 0)).label('$C$', loc='top', ofst=.2); d += elm.Resistor().endpoints((13, g), (13, 0)).label('$R$', loc='top', ofst=.2); dot(d, (4.6, h), (4.6, 0), (9, g), (9, 0)); [d.add(elm.Dot(open=True).at(q)) for q in ((0, h), (0, 0))]
    iarrow(d, (1.4, h + 1.15), (3.2, h + 1.15), '$i_L$'); iarrow(d, (10.2, g + .5), (12, g + .5), '$i_o$'); pm(d, (.1, h - .8), (.1, .7), '$V_d$'); [text(d, (x, h - .8), s, BLUE) for x, s in ((1.2, '+'), (2.4, '$v_L$'), (3.6, '\u2212'))]; pm(d, (14.1, g - 1.6), (14.1, 1.6), '$V_o$'); return d

@fig('EE361/boost_ideal', 'EE463/boost_ideal')
def boost_ideal():
    f, ax = plt.subplots(figsize=(7.4, 7)); ax.spines[:].set_visible(False); ax.set_yticks([]); ax.set_xticks([]); D = np.linspace(0, .82, 300); x = np.linspace(0, 1, 1500); r = .012   # r = winding resistance / load resistance
    real = (1 - x) / ((1 - x) ** 2 + r); ax.plot(D[D <= .8], 1 / (1 - D[D <= .8]), color=BLUE, lw=2.6, ls=(0, (7, 4))); ax.plot(x, real, color=RED, lw=3); axis(ax, r'$\dfrac{V_o}{V_d}$', '$D$', x=(0, 1.05), y=(0, 5))
    ymark(ax, 1, '1'); ymark(ax, 0, '0'); ax.annotate('1.0', (1, 0), (0, -5), textcoords='offset points', ha='center', va='top'); ax.plot([1, 1], [0, 5], color=GREY, lw=1.1, ls=(0, (4, 4)), zorder=0)
    ax.text(.7, 4.5, r'Ideal $\dfrac{1}{1-D}$', color=BLUE, ha='right', va='center', fontsize=19); note(ax, 'Real: limited by\nparasitic elements', (.955, .955 ** 0 * (1 - .955) / ((1 - .955) ** 2 + r)), (.62, .8), color=RED, fontsize=18); return f


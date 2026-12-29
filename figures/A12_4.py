from A12_lib import *
PATH = '#f08a9c'        # current path under a circuit

def supply(d, x, y, n, dx=0): head(d, (x, y - .6), (x, y), .36); T(d, x + dx, y + .4, n)
def pulse(d, x, y, s=.3, color=INK): poly(d, (x, y), (x + s, y), (x + s, y + .5), (x + 2 * s, y + .5), (x + 2 * s, y), (x + 3 * s, y), (x + 3 * s, y + .5), (x + 4 * s, y + .5), (x + 4 * s, y), color=color, lw=1.7)
def inp(d, x, y, xr, R='$R_1$'): dot(d, (x, y), open=True); T(d, x - .3, y, '$v_i$', 'right'); pulse(d, x - .75, y - 1.05); two(d, 'R', (x + .1, y), (xr, y), R, (0, .55))
def power(d, x, y, load=True):
    """MOSFET with its load; y = height of the gate. Returns the gate point"""
    s = switch(d, (x, y + .36), 'mosfet', h=2, diode=False); two(d, 'Z', (x, 6.4), s['t'], 'Load' if load else '', (.45, 0)); poly(d, (x, 7), (x, 6.4)); supply(d, x, 7, '$V_s$'); poly(d, s['b'], (x, 0)); gnd(d, x, 0); return s['g']
@fig('EE463/drive1')
def drive1():
    d = circuit(); g = power(d, 5.6, 2.6); inp(d, 0, 2.6, 3); poly(d, (3, 2.6), g); return S(d)
def follower(d, x, y, yt):
    """emitter follower pair, bases joined at (x, y), output on the line x + 1.3 at the height y"""
    q1, q2 = bjt(d, (x + .7, y + 1.35), 'npn', 2, '$Q_1$'), bjt(d, (x + .7, y - 1.35), 'pnp', 2, '$Q_2$'); X = q1['t'][0]
    poly(d, q1['b'], (x, y + 1.35), (x, y - 1.35), q2['b']); poly(d, q1['t'], (X, yt)); poly(d, q1['e'], q2['t']); poly(d, q2['e'], (X, 0)); gnd(d, X, 0); dot(d, (x, y), (X, y)); return X
@fig('EE463/drive2')
def drive2():
    d = circuit(); g = power(d, 7, 3); X = follower(d, 3.4, 3, 7); supply(d, X, 7, '$V_G$'); inp(d, 0, 3, 2.9); poly(d, (2.9, 3), (3.4, 3)); poly(d, (X, 3), g); return S(d)
@fig('EE463/drive3')
def drive3():
    d = circuit(); g = power(d, 12, 3); X = follower(d, 8.2, 3, 7); supply(d, X, 7, '$V_G$'); poly(d, (X, 3), g); dot(d, (X, 6), (7.1, 3)); poly(d, (X, 6), (7.1, 6)); two(d, 'R', (7.1, 6), (7.1, 3), '$R_2$', (-.45, 0))
    q = bjt(d, (3.6, 1.6), 'npn', 1.8); poly(d, q['t'], (4.2, 3), (8.2, 3)); poly(d, q['e'], (4.2, .35)); gnd(d, 4.2, .35); inp(d, 0, 1.6, 3); poly(d, (3, 1.6), (3.6, 1.6)); dashed(d, -1.4, -.4, 5.7, 4.6); T(d, 2, 4.1, 'Control circuit'); return S(d)

def srcI(d, a, b, n):
    d.add(elm.SourceI().endpoints(a, b)); T(d, a[0] + .75, (a[1] + b[1]) / 2, n, 'left')
@fig('EE463/high_low_side')
def hls():
    d = circuit(); X = 9; t = 7.6
    d.add(elm.Battery().endpoints((0, 0), (0, t))); T(d, -.75, t / 2, 'Input\nsupply', 'right'); T(d, .55, t / 2 + .55, '+', color=BLUE); T(d, .55, t / 2 - .6, '\u2212', color=BLUE)
    poly(d, (0, t), (X, t)); poly(d, (0, 0), (15.6, 0)); two(d, 'C', (2.4, t), (2.4, 0), '$C_I$', (.4, 1)); dot(d, (2.4, t), (2.4, 0), (X, 0), (X, 3.8))
    h, l = switch(d, (X, 5.7), 'mosfet', h=3.8), switch(d, (X, 1.9), 'mosfet', h=3.8); T(d, X + 1.2, 5.7, 'HS\nFET', 'left'); T(d, X + 1.2, 1.9, 'LS\nFET', 'left')
    yh, yl = h['g'][1], l['g'][1]; a = tri(d, 5, yh); b = tri(d, 5, yl, inv=True); poly(d, a, h['g']); poly(d, b, l['g']); poly(d, (3.6, yh), (5, yh)); poly(d, (4.3, yh), (4.3, yl), (5, yl)); dot(d, (4.3, yh)); T(d, 3.85, yh + .5, 'PWM'); T(d, 5.9, yh + 1.15, 'Driver'); T(d, 5.9, yl + 1.15, 'Driver'); T(d, X - .3, 3.8, 'Switch node', 'right')
    two(d, 'L', (X, 3.8), (13.4, 3.8), '$L_O$', (.3, .6)); arrow(d, (11.2, 3.2), (12.2, 3.2), color=RED); T(d, 11.8, 2.75, '$I_L$', color=RED); poly(d, (13.4, 3.8), (15.6, 3.8)); two(d, 'C', (13.6, 3.8), (13.6, 0), '$C_O$', (.42, .75)); dot(d, (13.6, 3.8), (13.6, 0)); srcI(d, (15.6, 3.8), (15.6, 0), 'Load'); poly(d, (X, 0), (X, -.4)); gnd(d, X, -.4)
    dashed(d, 1.4, -1.3, 12.9, 8.4, color=RED); return S(d)

def boot(state):
    """charge pump gate drive: state 'full' (circuit), 'off' (main switch off) or 'on'"""
    d = circuit(); xm, xc, xr, t, yb, yg, yl = 8.4, 1.4, 4.8, 9.6, 3.2, 5.8, 0; a = 7.7; full = state == 'full'; on = state == 'on'
    dot(d, (xm, t + .7), open=True); T(d, xm + .4, t + .7, '$V_s$', 'left', color=BLUE); poly(d, (xm, t + .6), (xm, t)); poly(d, (xm, t), (xc, t)); dot(d, (xm, t), (xc, a), (xr, yg), (xc, yb), (xm, yb), (xr, 0), (xm, 0))
    s = switch(d, (xm, yg + .36), 'mosfet', h=2, diode=False); poly(d, (xm, t), s['t']); poly(d, s['b'], (xm, yb)); poly(d, (xr, yg), s['g']); poly(d, (xc, a), (xr, a)); two(d, 'R', (xr, a), (xr, yg)); two(d, 'C', (xc, a), (xc, yb)); poly(d, (xc, yb), (xm, yb))
    blk(d, (xm, 1.6), 2, 1, 'Load'); poly(d, (xm, yb), (xm, 2.1)); poly(d, (xm, 1.1), (xm, -.3)); gnd(d, xm, -.3); poly(d, (xc, 0), (xm, 0))
    if full:
        two(d, 'D', (xc, t), (xc, a), '$S_3$', (-.5, 0)); T(d, xm + .45, 6.1, 'High-side\nswitch', 'left')
        s2, s1 = switch(d, (xc, 1.5), 'mosfet', h=2.2, diode=False), switch(d, (xr, 1.5), 'mosfet', h=2.2, diode=False); poly(d, (xc, yb), s2['t']); poly(d, s2['b'], (xc, 0)); poly(d, (xr, yg), (xr, yb + .25)); d.add(elm.Arc2(arrow=None, k=-.9).at((xr, yb + .25)).to((xr, yb - .25))); poly(d, (xr, yb - .25), s1['t']); poly(d, s1['b'], (xr, 0))
        T(d, xc + .4, 1.5, '$S_2$', 'left'); T(d, xr + .4, 1.5, '$S_1$', 'left'); yk = s2['g'][1]; xk = xc - 1.6; poly(d, (xk - .5, yk), s2['g']); dot(d, (xk, yk)); poly(d, (xk, yk), (xk, 2.75), (xc - .22, 2.75)); d.add(elm.Arc2(arrow=None, k=-.9).at((xc - .22, 2.75)).to((xc + .22, 2.75))); poly(d, (xc + .22, 2.75), (3.4, 2.75), (3.4, yk), s1['g']); T(d, xk - .7, yk, 'Switch\ncontrol', 'right')
        return S(d)
    def sw(x, y0, y1):
        m = (y0 + y1) / 2
        if on: poly(d, (x, y0), (x, m - .5), (x + .5, m + .42)); poly(d, (x, m + .5), (x, y1))
        else: poly(d, (x, y0), (x, y1))
    sw(xc, a, t); sw(xc, 0, yb); poly(d, (xr, yg), (xr, yb + .25)); d.add(elm.Arc2(arrow=None, k=-.9).at((xr, yb + .25)).to((xr, yb - .25))); sw(xr, 0, yb - .25)
    T(d, xc - .5, (a + t) / 2, '$S_3$', 'right'); T(d, xc - .5, 1.6, '$S_2$', 'right'); T(d, xr + .75, 1.6, '$S_1$', 'left'); T(d, xc - .55, (a + yb) / 2, '$C$', 'right'); pm(d, (xc + .6, 6.6), (xc + .6, 4.3), '$V_s$')
    if on: T(d, 3.1, a + .45, '$2V_s$', color=BLUE); T(d, xm + .5, 6.2, 'On', 'left', color=GREEN); T(d, xm + .4, yb, '$V_s$', 'left', color=BLUE); T(d, 6.6, 5.35, '+', color=BLUE); T(d, 7, 4.65, '$V_g$', color=BLUE); T(d, 8, 4.35, '\u2212', color=BLUE); flow(d, (xc, yb), (xc, a), (xr, a), (xr, yg), (7.05, yg), color=PATH, lw=9)
    else:
        T(d, 6.2, yg + .45, '0 V', color=BLUE); T(d, xm + .5, 6.2, 'Off', 'left', color=RED); T(d, xm + .4, yb, '0 V', 'left', color=BLUE); flow(d, (xm, t), (xc, t), (xc, .0), (4.2, 0), color=PATH, lw=9)
    return S(d)
@fig('EE463/bootstrap1')
def b1(): return boot('full')
@fig('EE463/bootstrap2')
def b2(): return boot('off')
@fig('EE463/bootstrap3')
def b3(): return boot('on')

def ti(charge):
    d = circuit(); xi, xo, xh, xb = 8.6, 12.6, 20.6, 14.4; py = dict(VDD=7.2, HI=5.7, LI=4.2, HB=7.2, HO=5.7, HS=4.2, LO=2.2, COM=.4)
    area(d, [(0, -.5), (3.4, -.5), (3.4, 7), (0, 7)], 'white', INK, 2.4); area(d, [(xi, -.4), (xo, -.4), (xo, 8.5), (xi, 8.5)], '#f3f6fb', INK, 2.4)
    def pin(x, y, n, name, side): blk(d, (x, y), .75, .75, n, fontsize=15); T(d, x + side * .6, y, name, 'left' if side > 0 else 'right', size=15)
    for y, n in ((5.7, 'PWM1'), (4.2, 'PWM2'), (2.6, 'GND')): pin(3.4, y, '', n, -1)
    for n, k in (('VDD', 1), ('HI', 2), ('LI', 3)): pin(xi, py[n], str(k), n, 1)
    for n, k in (('HB', 8), ('HO', 7), ('HS', 6), ('LO', 5), ('COM', 4)): pin(xo, py[n], str(k), n, -1)
    # inputs
    poly(d, (3.78, 5.7), (4.2, 5.7)); two(d, 'R', (4.2, 5.7), (6.9, 5.7), '$R_{HI}$', (0, .5), size=15); poly(d, (6.9, 5.7), (xi - .38, 5.7)); poly(d, (3.78, 4.2), (3.9, 4.2)); two(d, 'R', (3.9, 4.2), (6, 4.2), '$R_{LI}$', (-.1, .5), size=15, scale=1.1); poly(d, (6, 4.2), (6.65, 4.2)); d.add(elm.Arc2(arrow=None, k=-.9).at((6.65, 4.2)).to((7.15, 4.2))); poly(d, (7.15, 4.2), (xi - .38, 4.2))
    two(d, 'C', (6.9, 5.7), (6.9, 4.3 + .2), '$C_{HI}$', (.42, 0), size=15); poly(d, (6.9, 4.5), (6.9, 2.6)); two(d, 'C', (6, 4.2), (6, 2.6), '$C_{LI}$', (-.42, 0), size=15); poly(d, (3.78, 2.6), (6.9, 2.6), (6.9, -1), (16.6, -1), (16.6, .4)); dot(d, (6.9, 5.7), (6, 4.2), (6, 2.6), (6.9, 2.6), (5, 2.6), (16.6, .4)); poly(d, (5, 2.6), (5, 1.5)); gnd(d, 5, 1.5, 'sig')
    # supply and bootstrap branch
    T(d, 6.2, 13.3, 'Bias', size=15); poly(d, (5.8, 12.9), (6.6, 12.9)); two(d, 'R', (6.2, 12.9), (6.2, 11), '$R_{BIAS}$', (.42, 0), size=15); poly(d, (5.4, 11), (7.6, 11)); two(d, 'C', (5.4, 11), (5.4, 9.2), '$C_{VDD}$', (-.42, 0), size=15); gnd(d, 5.4, 9.2, 'sig'); dot(d, (6.2, 11), (7.6, 11)); poly(d, (7.6, 11), (7.6, 7.2), (xi - .38, 7.2))
    two(d, 'R', (7.6, 11), (10.6, 11), '$R_{BOOT}$', (0, .55), size=15); two(d, 'D', (10.6, 11), (13.4, 11), '$D_{BOOT}$', (0, .6), size=15); poly(d, (13.4, 11), (xb, 11), (xb, 7.2)); poly(d, (xo + .38, 7.2), (xb, 7.2)); poly(d, (xb, 7.2), (xb, 5.4)); two(d, 'C', (xb, 5.4), (xb, 4.2), '$C_{BOOT}$', (.45, .1), size=15); dot(d, (xb, 7.2), (xb, 4.2)); d.add(elm.Label().at((0, 0)))
    poly(d, (xo + .38, 5.7), (xb - .25, 5.7)); d.add(elm.Arc2(arrow=None, k=-.9).at((xb - .25, 5.7)).to((xb + .25, 5.7))); poly(d, (xb + .25, 5.7), (16.3, 5.7)); two(d, 'R', (16.3, 5.7), (18.4, 5.7), scale=1); poly(d, (xo + .38, 4.2), (xh, 4.2)); poly(d, (xo + .38, 2.2), (16.3, 2.2)); two(d, 'R', (16.3, 2.2), (18.4, 2.2), scale=1); poly(d, (xo + .38, .4), (xh, .4)); dot(d, (xh, 4.2), (xh, .4))
    # half bridge
    T(d, xh, 11.4, 'HV', size=15, color=BLUE); poly(d, (xh - .5, 11), (xh + .5, 11)); poly(d, (xh, .4), (xh, -.6)); gnd(d, xh, -.6, 'sig'); poly(d, (xh, 4.2), (22.4, 4.2)); dot(d, (22.4, 4.2), open=True); T(d, 22.4, 4.75, 'SW', size=15); G = GREY
    if charge:
        poly(d, (xh, 11), (xh, 7.4)); poly(d, (xh, 5.2), (xh, 4.2)); dot(d, (xh, 7.4), (xh, 5.2), (18.4, 5.7), (18.4, 2.2)); poly(d, (xh, 4.2), (xh, .4)); T(d, xh + .5, 6.4, 'Q1 off', 'left', size=19, color=RED); T(d, xh + .5, 3.2, 'HS = GND', 'left', size=17); T(d, xh + .5, 1.8, 'Q2 on', 'left', size=19, color=GREEN)
        flow(d, (6, 11), (xb, 11), (xb, 4.2), (xh, 4.2), (xh, -.5), color=PATH, lw=9)
    else:
        s = switch(d, (xh, 6.06), 'mosfet', h=2.6); poly(d, (xh, 11), s['t']); poly(d, s['b'], (xh, 3.1)); poly(d, (18.4, 5.7), s['g']); dot(d, (18.4, 5.7), (xh, 3.1), (xh, 1.7), (18.4, 2.2)); poly(d, (xh, 1.7), (xh, .4)); T(d, xh + 1.15, 6.1, 'Q1 on', 'left', size=19, color=GREEN); T(d, xh + .5, 2.1, 'Q2 off', 'left', size=19, color=RED)
        flow(d, (xb, 4.9), (xb, 7.2), (11, 7.2), (11, 5.7), (19.3, 5.7), color=PATH, lw=9); flow(d, (xh, 5.4), (xh, 4.2), (xb + .2, 4.2), color=PATH, lw=9)
    return S(d, .44)
@fig('EE463/bootstrap_charging')
def bc(): return ti(True)
@fig('EE463/bootstrap_discharging')
def bd(): return ti(False)

@fig('EE463/optocoupler')
def opto():
    d = circuit(); y = 4; X = follower_opto(d, 8, y); return S(d)
def follower_opto(d, x, y):
    dot(d, (0, y), (0, .4), open=True); T(d, -.4, y / 2 + .2, 'Control\nsignal', 'right'); poly(d, (0, y), (2.2, y)); poly(d, (0, .4), (2.2, .4)); two(d, 'D', (2.2, y), (2.2, .4)); poly(d, (2.9, 2.5), (3.6, 2.5), (3.35, 2.1), (3.7, 2.1), lw=1.8, color=ORANGE); head(d, (3.6, 2.1), (4.2, 2.1), .3, ORANGE)
    q = bjt(d, (4.6, 2.2), 'npn', 2); poly(d, q['t'], (5.2, y), (x, y)); poly(d, q['e'], (5.2, 0), (12.6, 0)); dashed(d, 1.4, -.35, 6, 4.4)
    q1, q2 = bjt(d, (x + .7, y + 1.4), 'npn', 2), bjt(d, (x + .7, y - 1.4), 'pnp', 2); X = q1['t'][0]; poly(d, q1['b'], (x, y + 1.4), (x, y - 1.4), q2['b']); poly(d, q1['e'], q2['t']); poly(d, q2['e'], (X, 0)); poly(d, q1['t'], (X, 8)); head(d, (X, 7.6), (X, 8.2), .36)
    poly(d, (X, 7.2), (7, 7.2)); two(d, 'R', (7, 7.2), (7, y)); dot(d, (X, 7.2), (7, y), (x, y), (X, y), (X, 0), (12.6, 0)); s = switch(d, (12.6, y + .36), 'mosfet', h=2.4, diode=False); poly(d, (X, y), s['g']); poly(d, s['t'], (12.6, 6.4)); poly(d, (12.6, 6.4), (12.6, 8), ls='--'); poly(d, s['b'], (12.6, -.5)); poly(d, (12.6, -.5), (12.6, -1.6), ls='--'); return X

def boost(d, gate):
    """PFC boost schematic of the two layout figures"""
    t = 4.6; two(d, 'V', (0, 0), (0, t)); T(d, -.75, t / 2 + .9, '$V_{IN}$', 'right', color=BLUE); poly(d, (0, t), (1.7, t)); poly(d, (0, 0), (1.7, 0)); area(d, [(1.7, -.3), (2.7, -.3), (2.7, t + .3), (1.7, t + .3)], 'white', INK, 2.2, 1); d.add(elm.Label().at((2.2, t / 2)).label('EMC filter', halign='center', valign='center', rotate=90))
    poly(d, (2.7, t), (4.2, t)); poly(d, (2.7, 0), (16, 0)); two(d, 'C', (4.2, t), (4.2, 0)); two(d, 'L', (4.2, t), (9, t), scale=1.7); two(d, 'D', (9, t), (12.6, t)); poly(d, (12.6, t), (16, t)); two(d, 'CP', (12.6, t), (12.6, 0)); two(d, 'R', (16, t), (16, 0), '$R_{LOAD}$', (.5, 0)); T(d, 14.3, t + .5, '$V_{OUT}$', color=BLUE)
    s = switch(d, (9, 2.2), 'mosfet', h=2.4, diode=False); poly(d, (9, t), s['t']); poly(d, s['b'], (9, 0)); dot(d, (4.2, t), (4.2, 0), (9, t), (9, 0), (12.6, t), (12.6, 0), (14, 0)); poly(d, (14, 0), (14, -.5)); gnd(d, 14, -.5, 'sig'); return s['g']
def mini(d, x, y, w, pts, name, color):
    poly(d, (x, y + 1.3), (x, y), (x + w, y), color=GREY, lw=1.3); poly(d, *[(x + w * a, y + 1.1 * b) for a, b in pts], color=color, lw=2.4); T(d, x + w / 2, y - .5, name, color=color)
@fig('EE463/didt_path')
def didt():
    d = circuit(); boost(d, 0); t = 4.6; area(d, [(4.2, 0), (9, 0), (9, t), (4.2, t)], '#e3f1e4', z=-2); area(d, [(9, 0), (12.6, 0), (12.6, t), (9, t)], '#fbdde2', z=-2); T(d, 6.1, 1.2, 'Input\nloop'); T(d, 10.8, 1.2, 'Output\nloop')
    flow(d, (9, 0), (4.2, 0), (4.2, t), (8.7, t), color=GREEN, lw=7, z=-1); flow(d, (9, t), (9, .15), color=BLUE, lw=7, z=-1); flow(d, (9, t), (12.6, t), (12.6, 0), (9.3, 0), color=RED, lw=7, z=-1)
    mini(d, 3.4, 7.3, 4, ((0, .55), (.2, .9), (.4, .55), (.6, .9), (.8, .55), (1, .9)), 'Inductor current', GREEN); mini(d, 8.4, 7.3, 3.6, ((0, .55), (.2, .9), (.2, 0), (.4, 0), (.4, .55), (.6, .9), (.6, 0), (.8, 0), (.8, .55), (1, .9), (1, 0)), 'MOSFET current', BLUE); mini(d, 13, 7.3, 3.6, ((0, 0), (.2, 0), (.2, .9), (.4, .55), (.4, 0), (.6, 0), (.6, .9), (.8, .55), (.8, 0), (1, 0)), 'Diode current', RED)
    head(d, (4.2, 3.2), (4.2, 4), .42, GREEN, -1); head(d, (12.6, 1), (12.6, .15), .42, RED, -1); head(d, (12, t), (12.5, t), .42, RED, -1); T(d, 5.4, 9.2, 'Low di/dt', size=20); T(d, 12.5, 9.2, 'High di/dt', size=20); poly(d, (5.6, 6.4), (6.4, 5.3), color=GREEN, lw=1.5); poly(d, (10, 6.4), (9.15, 3.9), color=BLUE, lw=1.5); poly(d, (14, 6.4), (11.5, 4.9), color=RED, lw=1.5); T(d, 8, -1.2, 'Simplified PFC boost schematic', color=GREY); return S(d)
@fig('EE463/gate_loop')
def gloop():
    d = circuit(); g = boost(d, 1); y = g[1]; area(d, [(5.6, 0), (9, 0), (9, y), (5.6, y)], '#f8d3da', z=-2); poly(d, (5.6, 0), (5.6, y), g); area(d, [(7.55, y - .2), (8.35, y - .2), (8.35, y + .2), (7.55, y + .2)], '#a9c4ea', z=-1); dot(d, (5.6, 0))
    from schemdraw.segments import SegmentCircle; e = elm.Element(); e.segments.append(SegmentCircle((6.65, y), .72, color=INK, fill='white', lw=2.2, zorder=3)); d.add(e.at((0, 0)).theta(0)); poly(d, *[(6.65 + a, y + b) for a, b in ((-.45, -.22), (-.27, -.22), (-.27, .24), (-.05, .24), (-.05, -.22), (.17, -.22), (.17, .24), (.4, .24), (.4, -.22))], lw=1.8, z=5)
    k = [(0, .5)]
    for a, s in ((.15, .5), (.35, -.45), (.55, .5), (.75, -.45), (.92, .5)): k += [(a, .5), (a, .5 + s), (a + .03, .5 + .15 * s), (a + .05, .5)]
    mini(d, 4.2, 7, 3.8, k + [(1, .5)], '$I_{GATE}$', RED); mini(d, 9.4, 7, 3.8, ((0, 0), (.15, 0), (.15, .9), (.35, .9), (.35, 0), (.55, 0), (.55, .9), (.75, .9), (.75, 0), (.92, 0), (.92, .9), (1, .9)), '$V_{GATE}$', BLUE)
    arrow(d, (5.4, 6.1), (5.95, .7), color=RED); arrow(d, (11, 6.1), (8.05, y + .3), color=BLUE); T(d, 8, -1.2, 'Simplified PFC boost schematic', color=GREY); return S(d)

@fig('EE463/stray_inductance')
def stray():
    d = circuit(); X = 14; poly(d, (-.6, 7), (3, 7), (3, -1), (-.6, -1)); T(d, 1.1, 6.4, 'Gate driver'); y = 4.2
    two(d, 'L', (3, y), (6, y), '$L_{GS}$', (0, .65), scale=1.6); two(d, 'Z', (6, y), (8, y), '$R_G$', (0, .55)); poly(d, (8, y), (13, y)); two(d, 'L', (3, 1), (6, 1), '$L_{GS}$', (0, .65), scale=1.6); poly(d, (6, 1), (X, 1))
    s = switch(d, (X, y), 'igbt', h=4.4); poly(d, (X, 1), s['b']); poly(d, s['t'], (X, 7)); dot(d, (X, 7), open=True)
    two(d, 'C', (8.5, y), (8.5, 1), '$C_{GE}$', (-.45, 0)); two(d, 'Z', (11, y), (11, 1), '$R_{GE}$\n10 k', (-.5, 0), size=15); d.add(elm.Zener().endpoints((12.5, 2.6), (12.5, 1.0)).color(INK)); d.add(elm.Zener().endpoints((12.5, 2.6), (12.5, y)).color(INK)); dot(d, *[(q, w) for q in (8.5, 11, 12.5) for w in (y, 1)], (X, 1))
    T(d, X + .4, 1, 'Auxiliary emitter', 'left'); two(d, 'L', (X, 1), (X, -2.2), '$L_{ES}$', (.5, 0), RED, scale=1.6); dot(d, (X, -2.3), open=True); T(d, X + .4, -2.3, 'Power emitter', 'left'); return S(d)

@fig('EE463/stray_inductance2')
def stray2():
    d = circuit(); O = GREEN
    two(d, 'V', (0, 8), (0, 10.6)); poly(d, (0, 10.6), (1.4, 10.6)); poly(d, (0, 8), (1.4, 8)); dot(d, (0, 8)); poly(d, (0, 8), (0, 7.4)); gnd(d, 0, 7.4); blk(d, (2.8, 9.3), 2.8, 3.4, 'CM\nchoke')
    area(d, [(5.2, 7), (9.8, 7), (9.8, 12.2), (5.2, 12.2)], 'white', INK, 2.2, -1); w = windings(d, (7.5, 9.3), 2.6, (None, None), (None, None)); poly(d, (4.2, 10.6), w['p1']); poly(d, (4.2, 8), w['p2']); poly(d, w['s1'], (11.4, 10.6), (11.4, 4.9)); poly(d, w['s2'], (13.2, 8), (13.2, 1.8)); T(d, 7.5, 6.5, 'Power supply')
    poly(d, (6.2, 10.6), (6.2, 11.5), (7.1, 11.5), color=RED); two(d, 'C', (7.1, 11.5), (7.9, 11.5), color=RED); poly(d, (7.9, 11.5), (8.8, 11.5), (8.8, 10.6), color=RED); T(d, 7.5, 12.85, '$C_{ps}$', color=RED)
    d.add(elm.SourceSquare().endpoints((2.2, 1.6), (2.2, 4.4))); poly(d, (2.2, 4.4), (4.2, 4.4)); poly(d, (2.2, 1.6), (4.2, 1.6)); dot(d, (2.2, 1.6)); poly(d, (2.2, 1.6), (2.2, 1)); gnd(d, 2.2, 1); T(d, 1.35, 3, 'Gate\npulse', 'right'); T(d, 1.6, -.1, 'Control ground')
    area(d, [(4.2, .8), (8.6, .8), (8.6, 5.7), (4.2, 5.7)], 'white', INK, 2.2, -1); poly(d, (4.2, 4.4), (5, 4.4)); two(d, 'D', (5, 4.4), (5, 1.6)); poly(d, (5, 1.6), (4.2, 1.6))
    for q in (3.25, 2.75): arrow(d, (5.55, q), (6.35, q - .1), color=ORANGE)
    q = bjt(d, (6.9, 3), 'npn', 2.8);poly(d, q['t'], (8.6, 4.4)); poly(d, q['e'], (8.6, 1.6)); T(d, 6.4, .3, 'Optocoupler'); poly(d, (5, 4.4), (5, 5.1), (5.9, 5.1), color=RED); T(d, 6.25, 4.35, '$C_{op}$', color=RED); two(d, 'C', (5.9, 5.1), (6.7, 5.1), color=RED); poly(d, (6.7, 5.1), (7.5, 5.1), (7.5, 4.4), color=RED)
    poly(d, (8.6, 3), (10.3, 3)); blk(d, (11.6, 3.1), 2.6, 3.6, 'Drive\ncircuit'); yg, ys = 4.2, 1.8; poly(d, (12.9, yg), (14, yg)); two(d, 'L', (14, yg), (16.4, yg), '$L_\\sigma$', (0, .65)); poly(d, (12.9, ys), (22.6, ys)); dot(d, (13.2, ys)); poly(d, (13.2, ys), (13.2, .2)); gnd(d, 13.2, .2, 'sig'); T(d, 13.2, -.7, 'Isolated ground')
    X = 20.6; s = switch(d, (X, yg + .36), 'mosfet', h=2.8); poly(d, (16.4, yg), s['g']); poly(d, s['t'], (X, 8.4)); poly(d, (X - .7, 8.4), (X + .7, 8.4)); T(d, X, 8.85, '$+V_{dc}$', color=BLUE); poly(d, s['b'], (X, .6)); xg = 17.9
    two(d, 'C', (xg, 7), (xg, yg), '$C_{gd}$', (.45, .35)); two(d, 'C', (xg, yg), (xg, ys), '$C_{gs}$', (.45, 0)); poly(d, (xg, 7), (22.6, 7)); two(d, 'C', (22.6, 7), (22.6, ys), '$C_{ds}$', (.45, 0)); dot(d, (xg, yg), (xg, ys), (X, 7), (X, ys)); area(d, [(16.9, 1.2), (24.5, 1.2), (24.5, 7.6), (16.9, 7.6)], '#f6f8fc', INK, 2.2, -1)
    s = switch(d, (X, -.8), 'mosfet', h=2.8); poly(d, s['g'], (18.4, s['g'][1])); poly(d, s['b'], (X, -2.4)); gnd(d, X, -2.4)
    poly(d, (16.4, 6), (-.5, 6), (-.5, 2), color=O, lw=3.2, ls='--', z=2); head(d, (-.5, 2.2), (-.5, 1.5), .42, O); T(d, 1.6, 6.4, '$I_{cm-op}$', color=O); flow(d, (16.4, 6.5), (14.4, 6.5), (14.4, 13.5), (-1.3, 13.5), (-1.3, 8.4), color=O, lw=3.2, z=2); T(d, -.2, 14, '$I_{cm-ps}$', color=O)
    return S(d, .4)

# ---------- pictures that are no longer online ----------
@fig('EE463/A12_drive_block')
def drv_block():
    d = circuit(); X = 18
    blk(d, (0, 0), 3.4, 2.6, 'Controller\n(3.3 V logic)'); blk(d, (6.6, 0), 3.4, 2.6, 'Signal\nisolation'); blk(d, (12, 0), 3.4, 2.6, 'Gate driver\n(amplifier)'); blk(d, (6.6, -3.2), 3.4, 1.5, 'Isolated DC/DC')
    for a, b in ((2.6, 1.3), (-1.3, -2.45), (-3.95, -5.2)): poly(d, (6.6, a), (6.6, b), color=RED, ls='--', lw=2.8)
    h = switch(d, (X, .36), 'igbt', h=3); arrow(d, (1.7, .5), (4.9, .5)); arrow(d, (8.3, .5), (10.3, .5)); T(d, 3.3, .95, 'PWM', color=BLUE); arrow(d, (10.3, -.6), (8.3, -.6), color=GREY); arrow(d, (4.9, -.6), (1.7, -.6), color=GREY); T(d, 3.3, -1.05, 'Fault', color=GREY)
    poly(d, (13.7, .36), h['g']); T(d, 15.4, .85, '$v_{GE}$', color=BLUE); poly(d, h['t'], (X, 3)); poly(d, h['b'], (X, -3)); T(d, X, 3.4, 'Power circuit'); poly(d, (X, -1.8), (12.6, -1.8), (12.6, -1.3)); dot(d, (X, -1.8))
    arrow(d, (1.6, -3.2), (4.9, -3.2)); T(d, 1.4, -3.2, '+5 V', 'right', color=BLUE); arrow(d, (8.3, -3.2), (11.2, -3.2), (11.2, -1.3)); T(d, 11.5, -2.9, '+15 V, \u22128 V', 'left', color=BLUE)
    T(d, 2.6, -4.8, 'Low voltage side', color=GREEN); T(d, 11.6, -4.8, 'High voltage side', color=RED); T(d, 6.6, 3, 'Isolation barrier', color=RED); return S(d, .48)
@fig('EE463/A12_isolated_flyback')
def iso_fly():
    d = circuit(); y = 5; M = 6.6; P, Q = M - 1, M + 1; dot(d, (0, y), (0, 0), open=True); T(d, -.4, 2.5, 'Input\n(HV side)', 'right'); poly(d, (0, y), (P, y)); two(d, 'C', (1.6, y), (1.6, 0)); dot(d, (1.6, y), (1.6, 0)); w = windings(d, (M, 3.7), 2.6, (None, None), ('t', 'b'), gap=2)
    s = switch(d, (P, 1.2), 'mosfet', h=2.4, diode=False); poly(d, w['p2'], s['t']); poly(d, (0, 0), (P, 0)); blk(d, (2.95, -2.6), 2.2, 1.6, 'PWM\ncontrol'); poly(d, s['g'], (2.95, s['g'][1]), (2.95, -1.8))
    two(d, 'D', w['s1'], (10, y)); poly(d, (10, y), (13.4, y)); poly(d, w['s2'], (Q, 0), (13.4, 0)); two(d, 'CP', (10.2, y), (10.2, 0)); dot(d, (10.2, y), (10.2, 0), (11.8, y)); dot(d, (13.4, y), (13.4, 0), open=True); T(d, 13.8, 2.5, 'Output\n(LV side)', 'left')
    blk(d, (11.8, -2.6), 2.6, 1.6, 'Error\namplifier'); poly(d, (11.8, y), (11.8, .22)); d.add(elm.Arc2(arrow=None, k=-.9).at((11.8, .22)).to((11.8, -.22))); poly(d, (11.8, -.22), (11.8, -1.8)); dashed(d, 4.9, -3.8, 8.3, -1.4); two(d, 'D', (7.6, -1.7), (7.6, -3.5), scale=1); [arrow(d, (7.05, q), (6.3, q), color=ORANGE) for q in (-2.45, -2.8)]
    poly(d, (5.95, -3.1), (5.95, -2.1), lw=4); poly(d, (5.95, -2.4), (5.4, -2), (5.4, -1.7), (4.4, -1.7), (4.4, -2.3), (4.05, -2.3)); poly(d, (5.95, -2.8), (5.4, -3.2), (5.4, -3.5), (4.4, -3.5), (4.4, -2.9), (4.05, -2.9)); head(d, (5.95, -2.8), (5.43, -3.18), .26)
    poly(d, (7.6, -1.7), (9.6, -1.7), (9.6, -2.3), (10.5, -2.3)); poly(d, (7.6, -3.5), (9.6, -3.5), (9.6, -2.9), (10.5, -2.9)); T(d, M, -4.25, 'Optocoupler')
    for a, b in ((6.8, 5.1), (2.3, -1.35)): poly(d, (M, a), (M, b), color=RED, lw=3, ls='--')
    T(d, M, 7.2, 'Isolation barrier', color=RED); return S(d)
@fig('EE463/A12_max256')
def max256():
    d = circuit(); area(d, [(4, 0), (9, 0), (9, 6), (4, 6)], '#f3f6fb', INK, 2.4); T(d, 6.5, 2.9, 'MAX256', size=20); X = 6.5
    poly(d, (X, 6), (X, 7.3)); poly(d, (X - .4, 7.3), (X + .4, 7.3)); T(d, X, 7.75, '+5 V', color=BLUE); T(d, X, 5.5, '$V_{CC}$'); poly(d, (X, 6.7), (-.2, 6.7)); dot(d, (X, 6.7), (3.2, 6.7), (2.3, 6.7)); poly(d, (3.2, 6.7), (3.2, 4.5), (4, 4.5)); T(d, 4.2, 4.5, 'MODE', 'left')
    two(d, 'C', (2.3, 6.7), (2.3, 5.3), '4.7 µF', (-.5, .1)); gnd(d, 2.3, 5.3); two(d, 'C', (-.2, 6.7), (-.2, 5.3), '0.47 µF', (-.5, .1)); gnd(d, -.2, 5.3)
    T(d, 4.2, 1.4, 'CK_RS', 'left'); poly(d, (4, 1.4), (3.2, 1.4)); two(d, 'R', (3.2, 1.4), (3.2, -.9), '47 k\u03a9', (-.45, 0)); gnd(d, 3.2, -.9); T(d, X, .4, 'GND'); poly(d, (X, 0), (X, -.6)); gnd(d, X, -.6); T(d, 8.8, 4.5, 'ST1', 'right'); T(d, 8.8, 1.4, 'ST2', 'right')
    for y in (4.5, 1.4): two(d, 'C', (9, y), (11.4, y), '0.45 µF', (0, .75 if y > 3 else -.75), RED)
    t, m = 6.4, -.4                                             # full bridge between the rails t (+) and m (-)
    for x, y in ((12, 4.5), (14, 1.4)): poly(d, (11.4, y), (x, y)); poly(d, (x, 3.8), (x, y)); two(d, 'D', (x, 4.6), (x, t)); poly(d, (x, 1.3), (x, 4.6)); two(d, 'D', (x, m), (x, 1.3)); dot(d, (x, y), (x, t), (x, m))
    poly(d, (12, t), (17.6, t)); poly(d, (12, m), (17.6, m)); two(d, 'C', (16, t), (16, m), '0.22 µF', (.45, 0)); dot(d, (16, t), (16, m)); T(d, 17.9, t, '+', 'left', color=BLUE); T(d, 17.9, m, '\u2212', 'left', color=BLUE); T(d, 14.3, -1.1, 'All diodes MBRS140')
    poly(d, (10.2, 7.4), (10.2, 5.7), color=RED, ls='--'); poly(d, (10.2, 3.9), (10.2, 2), color=RED, ls='--'); poly(d, (10.2, .2), (10.2, -1.6), color=RED, ls='--'); T(d, 10.2, 7.75, 'Isolation barrier', color=RED); return S(d)
def slab(ax, u, v, z, du, dv, dz, o, c, zo): cuboid(ax, u, v, z, du, dv, dz, o, fc=c[0], top=c[1], side=c[2], zo=zo)
@fig('EE463/A12_laminated_busbar')
def busbar():
    f, ax = canvas(12.5, 5.2, (-1.2, 20.4), (-3.4, 5.4)); P, N, D = ('#e59a5f', '#f3c39c', '#d07f42'), ('#e59a5f', '#f3c39c', '#d07f42'), ('#cfe0f5', '#e6effa', '#b3cbe8'); L = 6
    o = (0, 0); slab(ax, 0, 0, 0, L, .9, .3, o, P, 2); slab(ax, 0, 3.4, 0, L, .9, .3, o, N, 3)
    def cur(v, z, o, sgn, zo=8): a, b = iso(1.2, v, z, o), iso(4.8, v, z, o); a, b = (a, b) if sgn > 0 else (b, a); ax.annotate('', b, a, arrowprops=dict(arrowstyle='-|>', color=RED, lw=3, mutation_scale=20), zorder=zo)
    cur(.45, .3, o, 1); cur(3.85, .3, o, -1); a, b = iso(3, .95, .02, o), iso(3, 3.35, .02, o); ax.annotate('', b, a, arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=1.4, mutation_scale=13, shrinkA=0, shrinkB=0)); ax.text((a[0] + b[0]) / 2 + .15, (a[1] + b[1]) / 2 + .25, '$d$', ha='left', va='center')
    ax.text(*iso(-.45, .3, .1, o), '+', ha='center', va='center', color=BLUE, fontsize=22); ax.text(*iso(-.45, 3.7, .1, o), '\u2212', ha='center', va='center', color=BLUE, fontsize=22)
    o = (10.6, 0); slab(ax, 0, .4, 0, L, 3.4, .22, o, N, 2); slab(ax, 0, .3, .22, L, 3.6, .12, o, D, 3); slab(ax, 0, .4, .34, L, 3.4, .22, o, P, 4); cur(2.1, .56, o, 1); a, b = iso(-.1, 1.4, .0, o), iso(-2.2, 1.4, .0, o)
    ax.annotate('', iso(-1.3, 2.1, .02, o), iso(-.05, 2.1, .11, o), arrowprops=dict(arrowstyle='-|>', color=RED, lw=3, mutation_scale=20), zorder=8); ax.text(*iso(-.45, .4, .75, o), '+', ha='center', va='center', color=BLUE, fontsize=22); ax.text(*iso(-.45, .4, -.1, o), '\u2212', ha='center', va='center', color=BLUE, fontsize=22)
    ax.annotate('Insulation, thickness $d$', iso(4.5, 3.9, .28, o), iso(4.4, 5.2, -.2, o), ha='center', va='center', arrowprops=dict(arrowstyle='-', color=INK, lw=1.1), zorder=9)
    ax.text(4.6, -2.7, 'Two separate bars: large loop, large $L$', ha='center', va='center', color=RED); ax.text(15.2, -2.7, 'Laminated bus bar: thin loop, small $L$', ha='center', va='center', color=GREEN); return f

@fig('EE463/A12_isolation_types')
def iso_types():
    f, ax = canvas(14, 4.9, (0, 28.6), (0, 10)); H = ('', 'What crosses', 'Barrier', 'Steady (DC)\nsignal', 'Power for\nthe gate', 'Weak point'); X = (.2, 5.9, 10.1, 15.6, 19.4, 22.9)
    R = (('Pulse transformer', 'Magnetic flux', 'Winding insulation', 'No', 'Yes', 'Size, duty limits'), ('On-chip transformer', 'Magnetic flux', 'Polyimide layer', 'Yes, coded', 'A little', 'High-frequency noise'), ('Capacitor', 'Electric field', 'Oxide or ceramic', 'Yes, coded', 'A little', 'dv/dt couples through'), ('Optocoupler', 'Light', 'Clear plastic gap', 'Yes', 'No', 'LED ages, slower'))
    for x, h in zip(X, H): ax.text(x, 9, h, ha='left', va='center', fontweight='bold')
    ax.plot([0, 28.6], [8.05] * 2, color=INK, lw=2)
    for k, row in enumerate(R):
        y = 7.05 - 2 * k; ax.plot([0, 28.6], [y - 1] * 2, color=LIGHT, lw=1.2)
        for m, (x, t) in enumerate(zip(X, row)): ax.text(x, y, t, ha='left', va='center', fontweight='bold' if m == 0 else 'normal', color=GREEN if m in (3, 4) and t.startswith('Yes') else RED if m in (3, 4) and t == 'No' else INK)
    return f

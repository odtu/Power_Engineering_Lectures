"""EE464/04 circuits: voltage-fed and current-fed input, forbidden states, states of the four-quadrant bridge, PFC controller"""
from A13_lib import *
import kit
OFF, GRN = '#b9b9b9', GREEN

@fig('EE464/B13_source_types')
def source_types():
    d = circ(.5)
    for x0, n in ((0, 'V'), (11.5, 'I')):
        C(d, 'V', (x0, 1), (x0, 4), '$V_s$', off=.75, side=-1, tc=BLUE); W(d, (x0, 1), (x0, 0), (x0 + 5.6, 0)); W(d, (x0, 4), (x0, 5)); BOX(d, x0 + 5.6, -.5, x0 + 8, 5.5, 'switches'); y = 5
        if n == 'V': W(d, (x0, 5), (x0 + 5.6, 5)); C(d, 'C', (x0 + 2.6, 5), (x0 + 2.6, 0), 'large $C$', off=.45, color=BLUE); N(d, (x0 + 2.6, 5), (x0 + 2.6, 0)); T(d, (x0 + 4, -1.5), '$v$ constant, $i$ takes any value', BLUE); T(d, (x0 + 4, 6.7), 'Voltage source', fs=20)
        else: C(d, 'L', (x0, 5), (x0 + 4, 5), 'large $L$', off=.65, color=RED); W(d, (x0 + 4, 5), (x0 + 5.6, 5)); I(d, (x0 + 4.5, 4.55), 'r', '$i$', side=-1); T(d, (x0 + 4, -1.5), '$i$ constant, $v$ takes any value', RED); T(d, (x0 + 4, 6.7), 'Current source', fs=20)
    return d

@fig('EE464/B13_both_on')
def both_on():
    d = circ(.5); h = 6; W(d, (0, 0), (0, 2.6), color=RED, lw=3); C(d, 'C', (0, h), (0, 0), '$V_d$', off=.7, side=-1, color=RED, tc=BLUE); L_ = 2.2; C(d, 'L', (0, h), (4, h), '$L_{stray}$', off=.65, color=PURPLE); W(d, (4, h), (6, h), color=RED, lw=3); SW(d, (6, h), (6, 3), 'on', closed=True, color=RED); SW(d, (6, 3), (6, 0), 'on', closed=True, color=RED); W(d, (0, 0), (6, 0), color=RED, lw=3); A(d, (6, 3), (7.7, 3)); N(d, (6, 3)); I(d, (3, .4), 'l', '$i$')
    T(d, (11.6, 4.1), r'$\dfrac{di}{dt}=\dfrac{V_d}{L_{stray}}$', RED, fs=21); T(d, (11.6, 1.6), '400 V, 40 nH: 10 A per ns', INK); return d
@fig('EE464/B13_both_off')
def both_off():
    d = circ(.5); h = 6; C(d, 'V', (0, 1.4), (0, 4.6), '$V_s$', off=.75, side=-1, tc=BLUE); W(d, (0, 4.6), (0, h)); W(d, (0, 1.4), (0, 0), (6, 0)); C(d, 'L', (0, h), (3.6, h), '$L_x$', off=.65, color=RED); W(d, (3.6, h), (6, h), color=RED, lw=3); I(d, (3.9, h + .42), 'r', '$i_{L_x}$'); W(d, (4.3, h), (4.3, 4.6)); W(d, (6, h), (6, 4.6)); SW(d, (4.3, 4.6), (4.3, 1.2), 'off', tside=-1); SW(d, (6, 4.6), (6, 1.2), 'off', tside=-1); W(d, (4.3, 1.2), (4.3, 0)); W(d, (6, 1.2), (6, 0)); W(d, (6, h), (7.6, h), color=PURPLE); C(d, 'C', (7.6, h), (7.6, 0), '', color=PURPLE); T(d, (8.05, 2.3), '$C_{oss}$', PURPLE, 'left'); W(d, (6, 0), (7.6, 0), color=PURPLE); N(d, (4.3, h), (6, h), (4.3, 0), (6, 0))
    T(d, (12.4, 4.5), r'$\dfrac{dv}{dt}=\dfrac{i_{L_x}}{C_{oss}}$', BLUE, fs=21); T(d, (12.4, 1.2), '20 A, 500 pF: 40 V per ns', INK); return d

def bridge(d, x0, on, title, vo, h=6.4, w=4.6):
    """H-bridge with the conducting switches of positive load current in red; on = set of 'A+', 'A-', 'B+', 'B-'"""
    m = h / 2; a, b = x0 + 2.9, x0 + 2.9 + w; R = lambda q: dict(color=RED, lw=3, z=1.2) if q else dict(color=OFF, z=.6); src = on in ({'A+', 'B-'}, {'A-', 'B+'}); up = on == {'A+', 'B+'}; dn = on == {'A-', 'B-'}
    C(d, 'V', (x0, 1.4), (x0, h - 1.4), '$V_d$', off=.7, side=-1, color=RED if src else OFF, tc=BLUE); W(d, (x0, h - 1.4), (x0, h), (a, h), **R(src)); W(d, (x0, 1.4), (x0, 0), (a, 0), **R(src)); W(d, (a, h), (b, h), **R(up or on == {'A-', 'B+'})); W(d, (a, 0), (b, 0), **R(dn or on == {'A+', 'B-'}))
    for x, n, s in ((a, 'A', -1), (b, 'B', 1)):
        for sg, y1, y0 in (('+', h, m), ('-', m, 0)): q = n + sg in on; SW(d, (x, y1), (x, y0), '', side=s, closed=q, color=RED if q else OFF); T(d, (x + s * .35 if q else x + s * .75, (y1 + y0) / 2), f'$T_{{{n}{"+" if sg == "+" else "-"}}}$', RED if q else GREY, 'left' if s > 0 else 'right')
    W(d, (a, m), (a + 1.3, m), color=RED, lw=3); BOX(d, a + 1.3, m - .42, b - 1.3, m + .42, 'load', color=RED, fs=15); W(d, (b - 1.3, m), (b, m), color=RED, lw=3); I(d, (a + .72, m + .42), 'r', '$i_o$', ln=.8); T(d, ((a + b) / 2, m - 1.05), vo, BLUE, fs=19); T(d, ((a + b) / 2, h + .75), title, fs=18)
def two(f1, *rest):
    d = circ(.42); [bridge(d, *q) for q in (f1, *rest)]; return d
@fig('EE464/B13_bipolar_states')
def bipolar_states(): return two((0, {'A+', 'B-'}, 'State 1', '$v_o=+V_d$'), (12.4, {'A-', 'B+'}, 'State 2', '$v_o=-V_d$'))
@fig('EE464/B13_unipolar_active')
def uni_active(): return two((0, {'A+', 'B-'}, '', '$v_o=+V_d$'), (12.4, {'A-', 'B+'}, '', '$v_o=-V_d$'))
@fig('EE464/B13_unipolar_zero')
def uni_zero(): return two((0, {'A+', 'B+'}, '', '$v_o=0$'), (12.4, {'A-', 'B-'}, '', '$v_o=0$'))

@fig('EE464/B13_pfc_control')
def pfc_control():
    """two loops of a CCM PFC controller"""
    d = circ(.47); t, b = 10.6, 6.4; C(d, 'V', (0, b + .5), (0, t - .5), '$|v_s|$', off=.75, side=-1, tc=BLUE); W(d, (0, t - .5), (0, t)); W(d, (0, b + .5), (0, b), (15, b)); C(d, 'L', (0, t), (5.4, t), '$L$', off=.65); I(d, (4.7, t + .42), 'r', '$i_L$'); SW(d, (6.4, t), (6.4, b)); W(d, (5.4, t), (6.4, t)); C(d, 'D', (6.4, t), (9.6, t)); W(d, (9.6, t), (15, t)); C(d, 'C', (10.8, t), (10.8, b), '$C$', off=.6); C(d, 'R', (15, t), (15, b)); V(d, (13.6, t - .5), (13.6, b + .5), '$V_o$'); N(d, (6.4, t), (6.4, b), (10.8, t), (10.8, b), (0, t), (12.6, t))
    K = dict(fill='white'); y = 2.6; BOX(d, 1, y - .9, 3, y + .9, '$\\times$', fs=26); BOX(d, 5, y - .9, 8, y + .9, 'current\ncontroller', color=RED); BOX(d, 9.2, y - .9, 11, y + .9, 'PWM')
    A(d, (0, t), (-1.9, t), (-1.9, y + .4), (1, y + .4), color=BLUE); T(d, (-.4, y + .85), 'shape', BLUE, fs=15); A(d, (3, y), (5, y), color=RED); T(d, (4, y + .5), '$i_L^*$', RED); O(d, (4.3, t), r=.2); HOP(d, (4.3, t - .2), (4.3, 5), [b], color=RED); A(d, (4.3, 5.02), (4.3, 4.7), (6.5, 4.7), (6.5, y + .9), color=RED); T(d, (4.05, 5.2), 'measured $i_L$', RED, 'right', fs=15); A(d, (8, y), (9.2, y)); A(d, (11, y), (12, y), (12, 5.2), (7.6, 5.2), z=.01); HOP(d, (7.6, 5.2), (7.6, 8.5), [b]); A(d, (7.6, 8.5), (7.05, 8.5)); T(d, (9.8, 5.65), 'gate signal', fs=15)
    BOX(d, 5, -1.4, 8, .4, 'voltage\ncontroller', color=BLUE); A(d, (5, -.5), (2, -.5), (2, y - .9), color=BLUE); T(d, (3.2, -.95), 'size $k$', BLUE, fs=15); W(d, (12.6, t), (12.6, 7), color=BLUE); HOP(d, (12.6, 7), (12.6, -.2), [b], color=BLUE); A(d, (12.6, -.2), (8, -.2), color=BLUE); T(d, (10.4, .2), 'measured $V_o$', BLUE, fs=15); A(d, (10.2, -1), (8, -1), color=BLUE); T(d, (10.4, -1), '$V_o^*$', BLUE, 'left')
    T(d, (13.2, y), 'fast loop:\n5 to 10 kHz', RED, 'left', fs=16); T(d, (13.2, -.6), 'slow loop:\nbelow 20 Hz', BLUE, 'left', fs=16); return d

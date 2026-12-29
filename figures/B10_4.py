"""EE463/02 Introduction, second pass."""
from B10_lib import *
from matplotlib.patches import FancyArrowPatch
g = np.linspace(0, 40e-3, 8001); w50 = 100 * PI
def small(w=8, h=2.9, ylab='$v$', y=(-1, 1), x=(0, 40), xl='$t$'):
    f, a = plt.subplots(figsize=(w, h)); bare(a); axis(a, ylab, xl, x=x, y=y); return f, a

@fig('EE463/B10_src_dc')
def src_dc():
    f, a = small(y=(0, 60)); a.plot([0, 40], [48, 48], color=BLUE, lw=3); a.plot([0, 40], [12, 12], color=BLUE, lw=3); a.text(40.6, 48, '48 V', color=BLUE, va='center'); a.text(40.6, 12, '12 V', color=BLUE, va='center'); a.set_xlim(-.5, 46); return f
@fig('EE463/B10_src_1ph')
def src_1ph():
    f, a = small(y=(-330, 330)); a.plot(g * 1e3, 230 * 2 ** .5 * np.sin(w50 * g), color=BLUE); a.plot(g * 1e3, 110 * 2 ** .5 * np.sin(120 * PI * g), color=GREEN); a.text(40.6, 150, '230 V, 50 Hz', color=BLUE, va='center'); a.text(40.6, -150, '110 V, 60 Hz', color=GREEN, va='center'); a.set_xlim(-.5, 51); return f
@fig('EE463/B10_src_3ph')
def src_3ph():
    f, a = small(y=(-330, 330)); [a.plot(g * 1e3, 230 * 2 ** .5 * np.sin(w50 * g - 2 * PI * k / 3), color=PHASE[k]) for k in range(3)]; a.text(40.6, 150, '3 × 230 V', va='center'); a.text(40.6, -150, '(400 V line)', va='center'); a.set_xlim(-.5, 51); return f

def out(y, c=BLUE, lo=-1, extra=None):
    f, a = plt.subplots(figsize=(5.4, 3.3)); bare(a); t = np.linspace(0, 1, 6001); a.plot(t, y(t), color=c, lw=2.6)
    if extra: extra(a, t)
    axis(a, '$v_o$', '$t$', x=(0, 1), y=(lo, 1)); return f
@fig('EE463/B10_out_dc')
def out_dc():
    def e(a, t): a.plot(t, np.where((t > .35) & (t < .7), .42, .15), color=RED, lw=2); a.text(.52, .47, 'load current', color=RED, ha='center', va='bottom', fontsize=16)
    return out(lambda t: .85 + 0 * t, lo=0, extra=e)
@fig('EE463/B10_out_adj')
def out_adj(): return out(lambda t: np.interp(t, [0, .2, .3, .55, .65, 1], [.3, .3, .9, .9, .55, .55]), lo=0)
@fig('EE463/B10_out_ac_v')
def out_ac_v(): return out(lambda t: np.interp(t, [0, .75, 1], [.2, 1, 1]) * np.sin(2 * PI * 7 * t))
@fig('EE463/B10_out_ac_vf')
def out_ac_vf(): return out(lambda t: (.22 + .78 * t) * np.sin(2 * PI * 9 * (.22 * t + .39 * t * t)))

def turn(t, v, i, title, tm, loss=None):
    f, a = plt.subplots(figsize=(8, 2.7)); bare(a); a.plot(t, v, color=BLUE); a.plot(t, i, color=RED); axis(a, '', '$t$', x=(0, 1), y=(min(v.min(), 0) if v.min() < -.1 else 0, 1.05)); a.text(1.1, .8, title, fontsize=18, va='center', fontweight='bold'); a.text(1.1, .42, tm, fontsize=17, va='center', color=GREY)
    if loss is not None: p = v * i; shade(a, t, 1.1 * p, color=ORANGE, alpha=.55)
    a.set_xlim(-.01, 1.62); return f, a
@fig('EE463/B10_class_line')
def class_line():
    t = np.linspace(0, 1, 4001); s = np.sin(2.6 * PI * t); f, a = turn(t, np.minimum(s, 0), np.maximum(s, 0), 'current ends by itself', 'every 20 ms'); a.text(.19, .3, '$i$', color=RED, ha='center'); a.text(.58, -.45, '$v_{diode}$', color=BLUE, ha='center'); return f
@fig('EE463/B10_class_hard')
def class_hard():
    t = np.linspace(0, 1, 4001); v = np.interp(t, [0, .2, .27, .62, .69, 1], [1, 1, .03, .03, 1, 1]); i = np.interp(t, [0, .13, .2, .69, .76, 1], [0, 0, 1, 1, 0, 0]); f, a = turn(t, .92 * v, .85 * i, 'gate turns it off', 'every 10 µs', 1); a.text(.44, .55, '$i$', color=RED, ha='center'); a.text(.06, .68, '$v$', color=BLUE, ha='center'); a.annotate('loss', (.71, .55), (.87, .45), color=ORANGE, va='center', arrowprops=dict(arrowstyle='-', color=ORANGE, lw=1.2)); return f
@fig('EE463/B10_class_resonant')
def class_res():
    """zero current switching: the switch conducts one half sine and is opened at zero current"""
    t = np.linspace(0, 1, 4001); on = (t > .2) & (t < .69); i = np.where(on, np.sin(PI * (t - .2) / .49), 0); f, a = turn(t, np.where(on, .03, .92), i, 'switched at zero current', 'every 2 µs'); a.text(.44, .55, '$i$', color=RED, ha='center'); a.text(.06, .68, '$v$', color=BLUE, ha='center'); return f

def conv(yi, yo, li, lo, name, extra=None):
    """input waveform -> converter -> output waveform"""
    f = plt.figure(figsize=(7.4, 3)); a, b, m = f.add_axes([.0, .16, .3, .66]), f.add_axes([.7, .16, .3, .66]), f.add_axes([.3, .16, .4, .66]); t = np.linspace(0, 1, 6001); bare(a, b, m); m.set_xlim(0, 4); m.set_ylim(-1.2, 1.2)
    for q, y, c, l in ((a, yi, BLUE, li), (b, yo, RED, lo)): q.plot(t, y(t), color=c, lw=2.6); q.plot([0, 1], [0, 0], color=GREY, lw=1.2, zorder=0); q.set_ylim(-1.2, 1.2); q.set_xlim(-.03, 1.03); q.set_title(l, fontsize=18, color=c, pad=6)
    if extra: extra(b, t)
    m.add_patch(Rectangle((.9, -.95), 2.2, 1.9, fc='white', ec=INK, lw=2.2)); m.plot([.9, 3.1], [-.95, .95], color=INK, lw=1.6); s = np.linspace(0, 1, 60)
    for x, y, k in ((1.45, .45, li[:2]), (2.55, -.45, lo[:2])): [m.plot([x - .3, x + .3], [y + q, y + q], color=INK, lw=2.2) for q in (.09, -.09)] if k == 'DC' else m.plot(x - .32 + .64 * s, y + .22 * np.sin(2 * PI * s), color=INK, lw=2.2)
    [m.annotate('', p, q, arrowprops=dict(arrowstyle='-|>', color=INK, lw=2, mutation_scale=16, shrinkA=0, shrinkB=0)) for p, q in (((.88, 0), (.15, 0)), ((3.9, 0), (3.12, 0)))]; m.set_title(name, fontsize=18, fontweight='bold', pad=6); return f
sn = lambda t: np.sin(4 * PI * t)
@fig('EE463/B10_conv_acdc')
def acdc(): return conv(sn, lambda t: np.abs(sn(t)), 'AC', 'DC', 'Rectifier')
@fig('EE463/B10_conv_dcac')
def dcac():
    ref = lambda t: .85 * np.sin(4 * PI * t); tri = lambda t: 2 * np.abs(2 * ((t * 18 + .25) % 1) - 1) - 1
    return conv(lambda t: .75 + 0 * t, lambda t: np.where(ref(t) > tri(t), 1., -1.), 'DC', 'AC', 'Inverter', lambda b, t: b.plot(t, ref(t), color=INK, lw=2.4))
@fig('EE463/B10_conv_dcdc')
def dcdc(): return conv(lambda t: .9 + 0 * t, lambda t: .3 + 0 * t, 'DC  48 V', 'DC  12 V', 'DC/DC')
@fig('EE463/B10_conv_acac')
def acac():
    """three-phase half-wave cycloconverter: at each instant the phase nearest to the slow reference is connected, chosen every 1/150 s"""
    def y(t):
        P = np.array([np.sin(2 * PI * 5 * t - 2 * PI * k / 3) for k in range(3)]); r = .8 * np.sin(2 * PI * t); n = 15; j = np.minimum((t * n * 2).astype(int), 2 * n - 1); o = np.zeros_like(t)
        for q in range(2 * n): m = j == q; k = np.argmin([np.abs(p[m].mean() - r[m].mean()) for p in P]); o[m] = P[k][m]
        print('10 Hz part', 2 * np.mean(o[:-1] * np.sin(2 * PI * t[:-1]))); return o
    return conv(lambda t: np.sin(2 * PI * 5 * t), y, 'AC  50 Hz', 'AC  10 Hz', 'AC/AC', lambda b, t: b.plot(t, .91 * np.sin(2 * PI * t), color=INK, lw=2.4))

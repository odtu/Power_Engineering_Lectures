"""EE463/06 Power semiconductor devices: diodes"""
from A11_lib import *

@fig('EE463/A11_ideal_diode_vi')
def ideal_vi():
    f, ax = canvas(8, 5, (-5, 5), (-3, 3.2))
    for a, b in (((-4.6, 0), (4.6, 0)), ((0, -2.8), (0, 3))): ax.annotate('', b, a, arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=1.5, mutation_scale=16, shrinkA=0, shrinkB=0))
    ln(ax, (-3.6, 0), (0, 0), color=RED, lw=5, z=5); ln(ax, (0, 0), (0, 2.45), color=GREEN, lw=5, z=5)
    tx(ax, .2, 2.85, 'Forward current, $I_F$', ha='left'); tx(ax, .2, -2.65, 'Reverse current, $I_R$', ha='left'); tx(ax, 4.6, -.35, 'Forward voltage, $V_F$', ha='right'); tx(ax, -4.6, -.35, 'Reverse voltage, $V_R$', ha='left')
    tx(ax, .25, 1.4, 'on: $v=0$', GREEN, ha='left'); tx(ax, -1.9, .35, 'off: $i=0$', RED); return f

@fig('EE463/diode_vi')
def diode_vi():
    f, ax = canvas(9.6, 7, (-6.4, 5.4), (-4.4, 4.6)); q = dict(arrowstyle='<|-|>', color=INK, lw=1.8, mutation_scale=18, shrinkA=0, shrinkB=0)
    ax.annotate('', (4.9, 0), (-5.6, 0), arrowprops=q); ax.annotate('', (0, 4.4), (0, -4.2), arrowprops=q)
    v = np.linspace(0, 1, 400); g = lambda v: .22 * (1 - np.exp(-6 * v)) * (v < 9)                                     # forward: small current up to the knee, then steep
    x = np.linspace(0, 3.35, 500); y = .1 * (1 - np.exp(-3 * x)) + 1.55 * np.logaddexp(0, (x - 1.62) / .16) * .16 * 1.22; ax.plot(x, y, color=BLUE, lw=4, zorder=5); shade(ax, x, y, color=BLUE, alpha=.12)
    xr = np.concatenate([np.linspace(0, -3.6, 200)]); yr = -.26 * (1 - np.exp(2.2 * xr)); xb = np.linspace(0, np.pi / 2, 40); px = np.concatenate([xr, -3.6 - .35 * np.sin(xb), [-3.95]]); py = np.concatenate([yr, -.26 - .35 * (1 - np.cos(xb)), [-3.9]]); ax.plot(px, py, color=BLUE, lw=4, zorder=5); shade(ax, xr, yr, color=BLUE, alpha=.12)
    ln(ax, (1.55, 1.25), (1.55, -1.1), color=GREY, lw=1.2, ls=(0, (5, 4))); tx(ax, 1.4, 1.5, '\u201cknee\u201d'); tx(ax, 1.72, -1.1, '0.3 V germanium\n0.7 V silicon', ha='left', fs=16)
    tx(ax, .2, 4.05, 'Forward\ncurrent', ha='left', fs=16); tx(ax, -.2, 4.1, '$+I$ (mA)', BLUE, ha='right'); tx(ax, .2, -3.8, 'Reverse\ncurrent', ha='left', fs=16); tx(ax, -.2, -3.95, '$-I$ (µA)', BLUE, ha='right')
    tx(ax, 4.9, .35, '$+V$', BLUE); tx(ax, 4.95, -.35, 'Forward voltage', ha='right', fs=16); tx(ax, -5.5, .35, '$-V$', BLUE); tx(ax, -5.75, -.6, 'Reverse\nvoltage', ha='left', fs=16); tx(ax, 3.1, 2.2, 'Forward\nbias', ha='left')
    ax.annotate('', (-3.62, .06), (-3.62, .5), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.5, mutation_scale=15)); tx(ax, -3.62, .85, 'Reverse breakdown voltage', fs=16); ax.annotate('', (-1.2, -.3), (-1.2, -1.15), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.5, mutation_scale=15)); tx(ax, -1.75, -1.6, '\u221250 µA germanium\n\u221220 µA silicon', fs=16); tx(ax, -1.9, -2.7, 'Reverse bias'); tx(ax, -4.15, -2.9, '\u201cZener\u201d\nbreakdown\nor avalanche\nregion', ha='right', fs=16)
    y0 = 4.05                                                                                                            # symbol: cathode on the left
    ax.add_patch(Rectangle((-4.9, y0 - .3), .75, .6, fc='#bfe0ea', ec=INK, lw=1.8)); ax.add_patch(Rectangle((-4.15, y0 - .3), .75, .6, fc='#f6cfa6', ec=INK, lw=1.8)); tx(ax, -4.52, y0, 'N'); tx(ax, -3.78, y0, 'P')
    for y in (y0, 2.7):
        for x in (-5.75, -2.55): ax.plot(x, y, 'o', mfc='white', mec=INK, ms=8, zorder=5)
    ln(ax, (-5.65, y0), (-4.9, y0)); ln(ax, (-3.4, y0), (-2.65, y0)); valve(ax, (-2.65, 2.7), (-5.65, 2.7), z=.36, gate=False); tx(ax, -5.95, 3.38, 'Cathode (K)', BLUE, ha='left', fs=16); tx(ax, -2.35, 3.38, 'Anode (A)', RED, ha='right', fs=16); tx(ax, -6.1, 2.7, '\u2212', BLUE, fs=22); tx(ax, -2.2, 2.7, '+', RED, fs=22)
    vec(ax, (-3, 2.02), (-5.3, 2.02), color=BLUE); tx(ax, -4.15, 1.6 + .02, 'Conventional current flow', fs=16); 
    return f

def pn(ax, src, depl, i=None):
    """pn-n diode between two metal contacts with a voltage source above; src = polarity on the left side"""
    ax.add_patch(Rectangle((1, 0), 9, 3, fc='white', ec=INK, lw=2)); ax.add_patch(Rectangle((depl[0], .02), depl[1] - depl[0], 2.96, fc='#e3e6ea', ec='none', zorder=1))
    for x in (3, 7.8): ln(ax, (x, 0), (x, 3), lw=1.8)
    for x in (.72, 10): ax.add_patch(Rectangle((x, .15), .28, 2.7, fc='white', ec=INK, lw=1.6, hatch='////'))
    ln(ax, (.72, 1.5), (0, 1.5), (0, 4.5), (5, 4.5)); ln(ax, (5.9, 4.5), (11, 4.5), (11, 1.5), (10.28, 1.5)); ax.add_patch(Circle((5.45, 4.5), .45, fc='white', ec=INK, lw=2, zorder=3))
    tx(ax, 5.23, 4.5, src, fs=18); tx(ax, 5.67, 4.5, {'+': '\u2212', '\u2212': '+'}[src], fs=18); tx(ax, 5.45, 5.22, '$v$', BLUE)
    for x, s in ((2, '$p$'), (5.4, '$n^{-}$'), (8.9, '$n$')): tx(ax, x, 2.7, s)
    if i: ax.annotate('', (.9, 4.5), (1.5, 4.5), arrowprops=dict(arrowstyle='-|>', color=RED, lw=2, mutation_scale=20), zorder=5); tx(ax, 1.2, 4.95, i, RED)
def carriers(ax, pts, s):
    c = RED if s == '+' else BLUE
    for x, y in pts: ax.add_patch(Circle((x, y), .19, fc='white', ec=c, lw=1.8, zorder=4)); tx(ax, x, y - .01, '+' if s == '+' else '\u2212', c, fs=14)
def brace(ax, x0, x1, y, text, up=True, fs=FS):
    s = 1 if up else -1; m = (x0 + x1) / 2; t = np.linspace(0, 1, 30); e = .3; h = .16; q = lambda x: h * np.sin(x * np.pi / 2)
    X = np.concatenate([x0 + e * t, m - e + e * t, m + e * t, x1 - e + e * t]); Y = np.concatenate([q(t), 2 * h - h * np.cos(t * np.pi / 2), 2 * h - h * np.sin(np.pi / 2 * t + 0) , h * np.cos(t * np.pi / 2)])
    ax.plot(X, y + s * Y, color=INK, lw=1.6); tx(ax, m, y + s * .62, text, fs=fs)

@fig('EE463/diode_reverse_biased')
def rev():
    f, ax = canvas(10, 5.6, (-.4, 11.4), (-1.2, 5.6)); pn(ax, '\u2212', (2.65, 7)); carriers(ax, [(1.55, 2.1), (1.95, 1.6), (1.6, .8)], '+'); carriers(ax, [(8.7, 2), (9.2, 1.4), (8.75, .6)], '-')
    vec(ax, (6.8, 1.05), (2.95, 1.05), lw=2); tx(ax, 4.9, 1.4, '$E$'); tx(ax, 4.9, .6, '$v$', BLUE); tx(ax, 2.82, .6, '\u2212', BLUE); tx(ax, 6.8, .6, '+', BLUE)
    brace(ax, 3, 7.8, 3.1, 'low doping concentration'); brace(ax, 2.65, 7, -.12, 'depletion region, reverse-biased', False); return f

@fig('EE463/diode_forward_biased')
def fwd():
    f, ax = canvas(10, 5.6, (-.4, 11.4), (-1.2, 5.6)); pn(ax, '+', (2.85, 3.25), '$i$'); carriers(ax, [(1.5, 2.1), (1.95, 1.5), (1.6, .7), (4.7, 1.95), (5.4, 1.45), (4.7, .7)], '+'); carriers(ax, [(8.9, 2), (9.35, 1.35), (8.95, .5)], '-')
    for y in (1.95, 1.45, .7): ax.annotate('', (4.2, y), (2.55, y), arrowprops=dict(arrowstyle='-|>', color=RED, lw=1.7, mutation_scale=15), zorder=4); ax.annotate('', (7.15, y), (8.4, y), arrowprops=dict(arrowstyle='-|>', color=BLUE, lw=1.7, mutation_scale=15), zorder=4)
    brace(ax, 3.3, 7.8, 3.1, 'conductivity modulation'); ax.annotate('', (3.9, -.35), (2.3, -.35), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.7, mutation_scale=16)); tx(ax, 3.1, -.8, 'minority carrier injection'); return f

@fig('EE463/diode_minority_charge')
def minority():
    f, ax = canvas(10, 5.6, (-.4, 11.4), (-1.2, 5.6)); pn(ax, '+', (2.85, 3.35), '$i\\ (<0)$'); carriers(ax, [(4, 1.35), (4.8, 1.85), (4.8, .7), (5.4, 1.35), (6.1, .6), (6.3, 1.5), (6.7, .95), (7.2, 1.95)], '+')
    for y in (2.2, .7): ax.annotate('', (2.4, y), (3.6, y), arrowprops=dict(arrowstyle='-|>', color=RED, lw=1.9, mutation_scale=18), zorder=4)
    brace(ax, 3, 7.4, -.12, 'Removal of stored minority charge $q$', False); return f

def sig(x): return 1 / (1 + np.exp(-x))
def von(t, t0):
    """diode voltage at turn-on: from blocking through the forward-recovery overshoot to the small on-state drop"""
    s = np.clip((t - t0) / .95, 0, None); r = np.clip(s, 0, 1); up = r * r * (3 - 2 * r); return -1 + up * (1 + .1) + .72 * np.where(s > .45, np.sin(np.pi * np.clip((s - .45) / 1.55, 0, 1)) ** 2 * np.exp(-.9 * (s - .45)) * 1.25, 0)

@fig('EE463/diode_turn_on')
def turn_on():
    f, (a, b) = waves(2, w=10.5, ratios=[2, 1], h=3.4); t = np.linspace(0, 3.6, 900); t0 = .8; a.plot(t, von(t, t0), color=BLUE); a.set_ylim(-1.3, 1); axis(a, '$v(t)$', '$t$', x=(0, 9.6), y=(-2.1, .9), color=BLUE)
    i = np.clip((t - t0) / .3, 0, 1); i = i * i * (3 - 2 * i); b.plot(t, i, color=RED); axis(b, '$i(t)$', '$t$', x=(0, 9.6), y=(-.5, 1.3), color=RED)
    for x in (t0, 3.3): a.plot([x, x], [-2.2, von(np.array([x]), t0)[0]], color=GREY, lw=1.2, ls=':'); b.plot([x, x], [-.75, 1.6], color=GREY, lw=1.2, ls=':')
    b.text(t0 / 2, -.42, '(1)', ha='center', va='center'); b.text(2.05, -.42, '(2)', ha='center', va='center'); b.text(3.75, 1, 'On-state current determined by the converter circuit', va='center')
    q = lambda s, xy, xt: a.annotate(s, xy, xt, ha='left', va='center', arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.1, mutation_scale=12, relpos=(0, .5)))
    g = lambda x: (x, von(np.array([x]), t0)[0]); q('Diode conducts with low on-resistance', g(3.35), (3.95, -.45)); q('Diode is forward-biased. Supply minority\ncharge to $n^-$ region to reduce on-resistance', (1.85, .55), (2.6, -1.12)); q('Charge depletion region', g(1.25), (1.7, -1.9)); return f

def cross(f, a, p, b, q):
    from matplotlib.patches import ConnectionPatch
    f.add_artist(ConnectionPatch(p, q, 'data', 'data', axesA=a, axesB=b, arrowstyle='-|>', color=INK, lw=1.1, mutation_scale=12, shrinkA=0, shrinkB=0))
@fig('EE463/diode_turn_off')
def turn_off():
    f, (a, b) = waves(2, w=11, ratios=[1, 1.45], h=3.3); t = np.linspace(0, 11, 2600); t0, t4, tp, t6 = .65, 5.7, 7.2, 8.6
    v = von(t, t0); k = np.clip((t - tp) / (t6 - tp), 0, 1); v = np.where(t > tp, .1 - 1.1 * k * k * (3 - 2 * k), v); a.plot(t, v, color=BLUE)
    i = np.clip((t - t0) / .3, 0, 1); i = i * i * (3 - 2 * i); x = np.clip((t - t4) / (tp - t4), 0, 1); y = np.clip((t - tp) / (t6 - tp), 0, 1); i = np.where(t > t4, 1 - 4.4 * (1 - np.cos(np.pi * x ** 1.12)) / 2, i); i = np.where(t > tp, -3.4 * (1 + np.cos(np.pi * y)) / 2, i); b.plot(t, i, color=RED); b.fill_between(t, np.clip(i, None, 0), 0, where=t > t4, color=RED, alpha=.16, lw=0)
    axis(a, '$v(t)$', '$t$', x=(0, 11.2), y=(-1.2, .75), color=BLUE); axis(b, '$i(t)$', '$t$', x=(0, 11.2), y=(-3.9, 1.5), color=RED)
    for q in (t0, 2.35, t4, tp, t6): a.plot([q, q], [-1.5, .1 if q in (t4, tp) else 0], color=GREY, lw=1.2, ls=':'); b.plot([q, q], [-4.1, 1.9], color=GREY, lw=1.2, ls=':')
    for x0, y0 in ((4, .1), (4, 0)): pass
    brk(a, 4, .05, .16, .06); brk(b, 4, 1, .2, .06); brk(b, 4, 0, .2, .06)
    for q, s in ((.32, 1), (1.5, 2), (3.9, 3), (6.3, 4), (7.9, 5), (9.7, 6)): b.text(q, -3.95, f'({s})', ha='center', va='center')
    z = t[np.argmax((t > t4) & (i <= 0))]; dim(b, z, t6, .38, '$t_r$'); b.text(10.9, .12, '0', ha='center')
    ar = dict(arrowstyle='-|>', color=INK, lw=1.1, mutation_scale=12); a.text(1.45, -.78, '(4) Diode remains forward-biased.\nRemove stored charge in $n^-$ region', va='center', fontsize=16); a.annotate('', (6.2, .06), (5.3, -.5), arrowprops=ar); cross(f, a, (5.35, -1.02), b, (6.6, -.9))
    b.text(8.85, 1.5, '(5) Diode is reverse-biased.\nCharge depletion region\ncapacitance', va='center', fontsize=16); cross(f, b, (8.78, 1.75), a, (7.95, -.5)); b.annotate('', (7.7, -1), (8.78, 1.1), arrowprops=ar)
    x1 = 6.12; b.plot([x1, x1, x1 + .2], [-.05, -.95, -.95], color=INK, lw=1.2); b.text(6, -.75, r'$\frac{di}{dt}$', ha='right', va='center', fontsize=22); note(b, 'Area\n$-Q_r$', (7.2, -1.9), (8.95, -2.6)); return f

@fig('EE463/reverse_recovery')
def rr():
    f, axs = kit_two(); 
    for ax, soft in zip(axs, (1, 0)):
        t0, t1, t2, IR = 1.4, 2, 2.65, -1.0; t = np.linspace(0, 6.4, 1500); sl = (1 - IR) / (t2 - 1.2); i = np.where(t < 1.2, 1, 1 - sl * (t - 1.2)); tz = 1.2 + 1 / sl
        if soft: i = np.where(t > t2, IR * np.clip(1 - (t - t2) / 2.2, 0, 1) ** 1.6, i); tb = t2 + 2.2 * (1 - .25 ** (1 / 1.6)); te = t2 + 2.2 * 1
        else: s = t - t2; i = np.where(t > t2, np.where(s < .42, IR + (1.12) * s / .42, .12 * np.exp(-(s - .42) / .9) * np.cos(2 * np.pi * (s - .42) / .95)), i); te = t2 + .42 * 1 / 1.12
        te = tb if soft else te; ax.plot(t, i, color=RED); ax.set_ylim(-1.6, 1.9); axis(ax, '', '$t$', x=(0, 6.2), y=(-1.25, 1.35)); lab = dict(ha='right', va='center')
        ax.text(-.15, 1, '$I_F$', **lab); ax.text(-.15, 0, '0', **lab); ax.text(-.15, IR, '$I_{RR}$', **lab); ax.text(-.15, -.27, r'$0.25\,I_{RR}$', fontsize=16, **lab)
        for y, x in ((IR, t2), (.25 * IR, 6.2)): ax.plot([0, x], [y, y], color=GREY, lw=1.1, ls=(0, (4, 4)), zorder=0)
        for x, y0, y1 in ((tz, 0, 1.55), (t2, IR, .85), (te, -1.35, 1.55)): ax.plot([x, x], [y0, y1], color=GREY, lw=1.1, ls=(0, (4, 4)), zorder=0)
        ax.plot([t2, t2], [IR, -1.35], color=GREY, lw=1.1, ls=(0, (4, 4)), zorder=0)
        if soft: dim(ax, tz, te, 1.35, '$t_{rr}$'); dim(ax, tz, t2, .62, '$t_a$'); dim(ax, t2, te, -1.28, '$t_b$', above=False)
        else:
            for x0, x1, y, s, up in ((tz, te, 1.35, '$t_{rr}$', 1), (tz, t2, .62, '$t_a$', 1), (t2, te, -1.28, '$t_b$', 0)):
                for p, q in ((x0 - .5, x0), (x1 + .5, x1)): ax.annotate('', (q, y), (p, y), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.2, mutation_scale=12, shrinkA=0, shrinkB=0))
                ax.text(x1 + .6, y, s, ha='left', va='center')
        ax.text(3.1, -1.95, '(a) Soft recovery' if soft else '(b) Abrupt recovery', ha='center', va='center')
    return f
def kit_two():
    f, axs = plt.subplots(1, 2, figsize=(11, 4.9), gridspec_kw=dict(wspace=.3))
    for a in axs: a.spines[:].set_visible(False); a.set_xticks([]); a.set_yticks([])
    return f, axs

@fig('EE463/A11_reverse_recovery_current')
def rr_one():
    f, ax = waves(1, w=9.5, h=4.6); t = np.linspace(0, 7, 1500); t1, t2, te, IR = 1.8, 3.4, 5.2, -1.1; sl = (1 - IR) / (t2 - t1); i = np.where(t < t1, 1, 1 - sl * (t - t1)); y = np.clip((t - t2) / (te - t2), 0, 1); i = np.where(t > t2, IR * (1 - y) ** 1.7, i); tz = t1 + 1 / sl
    ax.plot(t, i, color=RED); ax.fill_between(t, i, 0, where=(t >= tz), color=RED, alpha=.16, lw=0); ax.set_ylim(-1.7, 1.5); axis(ax, '$i$', '$t$', x=(0, 6.8), y=(-1.5, 1.4), color=RED); ymark(ax, 1, '$I_F$'); ymark(ax, IR, '$I_{rr}$', x1=t2)
    for x in (tz, te): ax.plot([x, x], [0, .75], color=GREY, lw=1.1, ls=(0, (4, 4)))
    dim(ax, tz, te, .6, '$t_{rr}$'); ax.text(3.65, -.38, '$Q_{rr}$', color=RED, ha='center', va='center'); note(ax, r'slope $di/dt$', (2.25, 1 - sl * .45), (3.45, 1.35), ha='left'); return f

@fig('EE463/diode_types')
def diode_types():
    return table(['Part number', 'Rated max voltage', 'Rated avg current', '$V_F$ (typical)', '$t_r$ (max)'], [
        ('Fast recovery rectifiers', [['1N3913', '400 V', '30 A', '1.1 V', '400 ns'], ['SD453N25S20PC', '2500 V', '400 A', '2.2 V', '2 µs']]),
        ('Ultra-fast recovery rectifiers', [['MUR815', '150 V', '8 A', '0.975 V', '35 ns'], ['MUR1560', '600 V', '15 A', '1.2 V', '60 ns'], ['RHRU100120', '1200 V', '100 A', '2.6 V', '60 ns']]),
        ('Schottky rectifiers', [['MBR6030L', '30 V', '60 A', '0.48 V', ''], ['444CNQ045', '45 V', '440 A', '0.69 V', ''], ['30CPQ150', '150 V', '30 A', '1.19 V', '']])], [3, 2.9, 2.9, 2.1, 1.9])
@fig('EE463/mosfet_comparison')
def mos_table():
    return table(['Part number', 'Rated max voltage', 'Rated avg current', '$R_{on}$', '$Q_g$ (typical)'], [(None, [r.split('|') for r in '''IRFZ48|60 V|50 A|0.018 Ω|110 nC
IRF510|100 V|5.6 A|0.54 Ω|8.3 nC
IRF540|100 V|28 A|0.077 Ω|72 nC
APT10M25BNR|100 V|75 A|0.025 Ω|171 nC
IRF740|400 V|10 A|0.55 Ω|63 nC
MTM15N40E|400 V|15 A|0.3 Ω|110 nC
APT5025BN|500 V|23 A|0.25 Ω|83 nC
APT1001RBNR|1000 V|11 A|1.0 Ω|150 nC'''.split('\n')])], [3, 2.9, 2.9, 2.1, 2.1])
@fig('EE463/igbt_comparison')
def igbt_table():
    return table(['Part number', 'Rated max voltage', 'Rated avg current', '$V_F$ (typical)', '$t_f$ (typical)'], [
        ('Single-chip devices', [['HGTG32N60E2', '600 V', '32 A', '2.4 V', '0.62 µs'], ['HGTG30N120D2', '1200 V', '30 A', '3.2 V', '0.58 µs']]),
        ('Multiple-chip power modules', [['CM400HA-12E', '600 V', '400 A', '2.7 V', '0.3 µs'], ['CM300HA-24E', '1200 V', '300 A', '2.7 V', '0.3 µs']])], [3, 2.9, 2.9, 2.1, 2.1])

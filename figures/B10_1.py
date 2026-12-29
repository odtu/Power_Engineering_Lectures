"""EE463/03 Power Electronics Basics, second pass."""
from B10_lib import *

@fig('EE463/B10_ideal_switch_iv')
def ideal_iv():
    """the two states of the ideal switch are the two axes of the v-i plane"""
    f, a = plt.subplots(figsize=(8, 6.6)); a.axis('off'); a.set_xlim(-1.25, 1.35); a.set_ylim(-1.2, 1.3); s = dict(arrowstyle='<|-|>', mutation_scale=26, shrinkA=0, shrinkB=0)
    a.annotate('', (1.1, 0), (-1.1, 0), arrowprops=dict(color=BLUE, lw=6, **s)); a.annotate('', (0, 1.08), (0, -1.08), arrowprops=dict(color=RED, lw=6, **s))
    a.text(1.14, -.03, '$v$', fontsize=24, color=BLUE, va='center'); a.text(0, 1.13, '$i$', fontsize=24, color=RED, ha='center', va='bottom')
    a.text(-.08, .82, 'on: $v = 0$', color=RED, ha='right', fontsize=20); a.text(-.08, .68, 'at any current', color=RED, ha='right'); a.text(-1.02, -.17, 'off: $i = 0$', color=BLUE, fontsize=20); a.text(-1.02, -.31, 'at any voltage', color=BLUE)
    a.plot([0, .72], [.6, 0], 'o', color=INK, ms=12, zorder=5); a.annotate('', (.05, .61), (.72, .06), arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=2, mutation_scale=18, connectionstyle='arc3,rad=.32', shrinkA=2, shrinkB=2)); a.text(.6, .55, 'changes in zero time', fontsize=18, ha='left')
    a.text(.38, -.55, '$p = v\\,i = 0$\neverywhere on the lines', color=ORANGE, fontsize=20, ha='left', va='center', linespacing=1.4); return f

@fig('EE463/B10_turnoff_circuit')
def turnoff_circuit():
    d = circuit(); h = 6.4; cellv(d, (0, h), (0, 0), .55); T(d, (-.85, h / 2), '$V_d$\n50 V', BLUE, 'right'); W(d, (0, h), (.9, h)); sw(d, (.8, h), (3.6, h), on=False); T(d, (2.2, h + 1.05), 'opens at $t = 0$')
    W(d, (3.5, h), (7.6, h)); R(d, (7.6, h), (7.6, h / 2)); coilv(d, (7.6, h / 2 + .1), (7.6, 0)); W(d, (7.6, 0), (0, 0)); T(d, (8.15, .75 * h + .1), '$R$  5 Ω', ha='left'); T(d, (8.25, .25 * h), '$L$  1 mH', ha='left')
    AR(d, (5.6, h + .35), (6.9, h + .35), color=RED); T(d, (6.25, h + .85), '$i_L$', RED); W(d, (4.9, 0), (4.9, 2), color=GREEN); seg(d, SegP([(4.4, 2.2), (5.4, 2.2), (4.9, 3.1)], fill='white', color=GREEN, lw=2.4)); W(d, (4.4, 3.1), (5.4, 3.1), color=GREEN, lw=2.6); W(d, (4.9, 3.1), (4.9, h), color=GREEN); W(d, (4.9, 2), (4.9, 2.2), color=GREEN); dot(d, (4.9, h), (4.9, 0), color=GREEN)
    T(d, (4.2, 2.65), '$D$', GREEN, 'right'); T(d, (2.2, h - .75), '$+\\;\\; v_{sw}\\;\\; -$', BLUE); return d

@fig('EE463/B10_turnoff_wave')
def turnoff_wave():
    """switch that breaks down at 650 V against a freewheeling diode; both solved from L di/dt = v"""
    Vd, Rr, Ll, Vb, I0 = 50, 5, 1e-3, 650, 10; t = np.linspace(-30e-6, 120e-6, 6001); q = np.maximum(t, 0)
    i1 = np.maximum((I0 + (Vb - Vd) / Rr) * np.exp(-q * Rr / Ll) - (Vb - Vd) / Rr, 0); v1 = np.where(t < 0, 0, np.where(i1 > 0, Vb, Vd)); i2 = I0 * np.exp(-q * Rr / Ll); v2 = np.where(t < 0, 0, Vd); tf = Ll / Rr * np.log(1 + I0 * Rr / (Vb - Vd))
    print('fall time us', tf * 1e6, 'energy in switch mJ', np.trapezoid(v1 * i1 * (t >= 0), t) * 1e3, 'stored mJ', .5 * Ll * I0 ** 2 * 1e3, 'i2 at 120us', i2[-1])
    f, ax = plt.subplots(2, 2, figsize=(9.6, 6.2), sharex=True, sharey='row', gridspec_kw=dict(hspace=.18, wspace=.14)); n = t * 1e6; open_axes(*ax.flat)
    for k, (i, v, s, c) in enumerate(((i1, v1, 'without diode', RED), (i2, v2, 'with freewheeling diode', GREEN))):
        ax[0, k].plot(n, i, color=RED); ax[1, k].plot(n, v, color=BLUE); ax[0, k].set_title(s, fontsize=19, fontweight='bold', color=c, pad=12); ax[1, k].set_xlabel('Time (µs)'); ax[1, k].set_xticks([0, 50, 100])
    ax[0, 0].set_ylabel('$i_L$ (A)', color=RED); ax[1, 0].set_ylabel('$v_{sw}$ (V)', color=BLUE); ax[0, 0].set_ylim(-.5, 11.5); ax[1, 0].set_ylim(-35, 760)
    ax[1, 0].text(24, 640, 'switch breaks down', color=BLUE, va='center'); ax[1, 1].text(24, 95, '$V_d$', color=BLUE); ax[0, 1].text(50, 8.6, r'$\tau = L/R = 200$ µs', color=RED); return f

@fig('EE463/B10_inrush_circuit')
def inrush_circuit():
    d = circuit(); h = 5.6; cellv(d, (0, h), (0, 0), .55); T(d, (-.85, h / 2), '325 V', BLUE, 'right'); W(d, (0, h), (.7, h)); sw(d, (.6, h), (3.2, h), on=False); T(d, (1.9, h + 1.05), 'closes at $t = 0$')
    d.add(elm.Resistor().endpoints((3.2, h), (6, h)).color(PURPLE)); T(d, (4.6, h + .8), '$R_s$  0.5 Ω', PURPLE); T(d, (4.6, h - .75), 'wires and ESR', PURPLE, fs=15); W(d, (5.9, h), (8, h)); C(d, (8, h), (8, 0)); W(d, (8, 0), (0, 0)); T(d, (8.75, h / 2), '$C$  470 µF\n$v_C(0) = 0$', ha='left'); AR(d, (6.5, h + .35), (7.8, h + .35), color=RED); T(d, (7.15, h + .85), '$i$', RED); return d

@fig('EE463/B10_inrush_wave')
def inrush_wave():
    V, Cc = 325, 470e-6; f, ax = plt.subplots(2, 2, figsize=(9.6, 6.2), sharex='col', gridspec_kw=dict(hspace=.18, wspace=.3)); open_axes(*ax.flat)
    for k, (Rr, s, c) in enumerate(((.5, 'directly', RED), (100, 'through 100 Ω', GREEN))):
        tau = Rr * Cc; t = np.linspace(0, 5 * tau, 2000); t = np.r_[-.6 * tau, 0, t]; e = np.exp(-np.maximum(t, 0) / tau); i = V / Rr * e; i[:2] = 0; n = t * 1e3
        ax[0, k].plot(n, i, color=RED); ax[1, k].plot(n, V * (1 - e), color=BLUE); ax[0, k].set_title(s, fontsize=19, fontweight='bold', color=c, pad=12); ax[1, k].set_xlabel('Time (ms)'); print(s, 'peak', V / Rr, 'tau ms', tau * 1e3, 'E R', np.trapezoid(i ** 2 * Rr, t), .5 * Cc * V ** 2)
        ax[0, k].text(.32, .72, (r'peak $V/R_s = 650$ A' if k == 0 else 'peak 3.25 A'), transform=ax[0, k].transAxes, color=RED); ax[1, k].text(.4, .4, r'$\tau = 0.24$ ms' if k == 0 else r'$\tau = 47$ ms', transform=ax[1, k].transAxes, color=BLUE)
    ax[0, 0].set_ylabel('$i$ (A)', color=RED); ax[1, 0].set_ylabel('$v_C$ (V)', color=BLUE); return f

def pair(d, x0=0): return circuit() if d is None else d
@fig('EE463/B10_rule_v')
def rule_v():
    d = circuit(); h = 4; cellv(d, (0, h), (0, 0), .6); T(d, (-.85, h / 2), '$V$', BLUE, 'right'); W(d, (0, h), (4, h)); sw(d, (4, h), (4, 0), True); W(d, (4, 0), (0, 0)); AR(d, (1.2, h + .4), (2.8, h + .4), color=RED, lw=3.4, z=.36); T(d, (2, h + 1), r'$i \rightarrow \infty$', RED, fs=22); cross(d, (5.3, h / 2)); T(d, (0, -.55), ' '); return d
@fig('EE463/B10_rule_i')
def rule_i():
    d = circuit(); h = 4; W(d, (0, 0), (0, h)); seg(d, SegC((0, h / 2), .62, fill='white', color=INK, lw=2.2, zorder=4)); AR(d, (0, h / 2 - .42), (0, h / 2 + .45), color=RED, lw=2.6); [setattr(q, 'zorder', 6) for e in d.elements[-2:] for q in e.segments]; T(d, (-.95, h / 2), '$I$', RED, 'right')
    W(d, (0, h), (4, h)); sw(d, (4, h), (4, 0), False, up=-1); W(d, (4, 0), (0, 0)); T(d, (5.35, h / 2), r'$v \rightarrow \infty$', BLUE, 'left', fs=22); T(d, (4.95, h / 2 + 1.35), '+', BLUE); T(d, (4.95, h / 2 - 1.35), '\u2212', BLUE); cross(d, (2, h / 2)); T(d, (0, h + 1), ' '); T(d, (0, -.55), ' '); return d
def same(d, x, y): T(d, (x, y), r'$\approx$', fs=30); T(d, (x, 4.6), ' '); T(d, (x, -.6), ' ')
@fig('EE463/B10_rule_L')
def rule_L():
    d = circuit(); h = 4; coilv(d, (0, h), (0, 0)); T(d, (-.4, h / 2), '$L$', ha='right'); AR(d, (.0, h + .1), (0, h - .65), color=RED); T(d, (.35, h - .3), '$i_L$', RED, 'left'); same(d, 1.75, h / 2)
    W(d, (3.6, h), (3.6, 0)); isrc(d, (3.6, h / 2), .62); T(d, (4.5, h / 2), '$I_L$', RED, 'left'); return d
@fig('EE463/B10_rule_C')
def rule_C():
    d = circuit(); h = 4; C(d, (0, h), (0, 0)); T(d, (-.75, h / 2), '$C$', ha='right'); T(d, (.35, h / 2 + .85), '+', BLUE); T(d, (.35, h / 2 - .85), '\u2212', BLUE); T(d, (.8, h / 2 + .0), '$v_C$', BLUE, 'left'); same(d, 2.2, h / 2)
    cellv(d, (3.7, h), (3.7, 0), .6); T(d, (4.55, h / 2), '$V_C$', BLUE, 'left'); return d

def cell(s1, s2):
    """voltage source, two switches, current source; the conducting loop in red"""
    d = circuit(); h = 6.4; m = h / 2; ok = s1 != s2; W(d, (0, h), (3, h)); W(d, (0, 0), (6, 0)); cellv(d, (0, h), (0, 0), .55); sw(d, (3, h), (3, m), s1); sw(d, (3, m), (3, 0), s2); W(d, (3, m), (6, m)); W(d, (6, m), (6, 0)); isrc(d, (6, m / 2), .55); dot(d, (3, m), (3, 0)); T(d, (-.8, m), '$V$', BLUE, 'right'); T(d, (6.75, m / 2), '$I$', RED, 'left'); T(d, (2.6, .75 * h), '$S_1$', ha='right'); T(d, (2.6, .25 * h), '$S_2$', ha='right')
    p = {(1, 0): [(0, m + .4), (0, h), (3, h), (3, m), (6, m), (6, m / 2 + .55)], (0, 1): [(6, m / 2 - .55), (6, 0), (3, 0), (3, m), (6, m), (6, m / 2 + .55)], (1, 1): [(0, m + .4), (0, h), (3, h), (3, 0), (0, 0), (0, m - .4)]}.get((s1, s2))
    if p: seg(d, Seg(p, color=RED if ok else RED, lw=8, zorder=-3)); d.elements[-1].segments[0].color = '#f3b6bf'
    if (s1, s2) == (1, 0): seg(d, Seg([(6, m / 2 - .55), (6, 0), (0, 0), (0, m - .4)], color='#f3b6bf', lw=8, zorder=-3))
    (tick if ok else cross)(d, (5.2, h - .3), .5); T(d, (3, -1), {(1, 0): '$v = V$', (0, 1): '$v = 0$', (1, 1): r'$i \rightarrow \infty$', (0, 0): r'$v \rightarrow -\infty$'}[(s1, s2)], BLUE if (s1, s2) != (1, 1) else RED, fs=22)
    if (s1, s2) != (1, 1): T(d, (4.6, m - .55), '+', BLUE); T(d, (4.6, .55), '\u2212', BLUE); T(d, (4.6, m / 2), '$v$', BLUE)
    return d
@fig('EE463/B10_cell_10')
def c10(): return cell(1, 0)
@fig('EE463/B10_cell_01')
def c01(): return cell(0, 1)
@fig('EE463/B10_cell_11')
def c11(): return cell(1, 1)
@fig('EE463/B10_cell_00')
def c00(): return cell(0, 0)

@fig('EE463/B10_volt_seconds')
def volt_seconds():
    """v_L and i_L of a step-down converter, 100 V to 40 V, D = 0.4"""
    Dd, Vg, V = .4, 100, 40; f, (a, b) = plt.subplots(2, 1, figsize=(8, 6.8), sharex=True, gridspec_kw=dict(hspace=.16)); bare(a, b); t = np.linspace(0, 2.15, 8601); u = t % 1; v = np.where(u < Dd, Vg - V, -V); i = np.where(u < Dd, 3 * u * .4, .48 - (u - Dd) * 2 * .4) + .55
    a.plot(t, v, color=BLUE); axis(a, '$v_L$', '$t$', y=(-48, 76)); [shade(a, t, np.where((t < 1) & k, v, 0), color=c, alpha=.25) for k, c in ((v > 0, GREEN), (v < 0, RED))]; a.text(.2, 30, '$A$', ha='center', va='center', color=GREEN, fontsize=22); a.text(.7, -20, '$B$', ha='center', va='center', color=RED, fontsize=22); ymark(a, 60, '$V_g - V$', x1=.4, color=BLUE); ymark(a, -40, '$-V$', x1=.4, color=BLUE)
    b.plot(t, i, color=RED); axis(b, '$i_L$', '$t$', y=(0, 1.1)); b.set_ylim(-.24, 1.3); dash(b, [0, 2.15], [.55, .55]); [b.plot([x, x], [0, y], color=GREY, lw=1.1, ls=(0, (4, 4)), zorder=0) for x, y in ((.4, 1.03), (1, .55))]; below(b, 1, '$T_s$'); below(b, .4, '$DT_s$'); b.text(1.06, .36, 'same value again', color=RED, fontsize=17); return f

@fig('EE463/B10_amp_seconds')
def amp_seconds():
    """capacitor fed with current pulses: 25 A during 0.4 T, constant load of 10 A, 100 uF, 100 kHz"""
    f, ax = plt.subplots(3, 1, figsize=(8, 8), sharex=True, gridspec_kw=dict(hspace=.2)); bare(*ax); a, b, c = ax; t = np.linspace(0, 2.15, 8601); u = t % 1; i = np.where(u < .4, 25, 0.); ic = i - 10; v = np.where(u < .4, 15 * u, 6 - 10 * (u - .4)) / 10
    a.plot(t, i, color=RED); axis(a, '$i$', '$t$', y=(0, 27)); dash(a, [0, 2.15], [10, 10], RED, 1.8, 3); a.text(.7, 11.5, 'load $I$', color=RED, ha='center', va='bottom')
    b.plot(t, ic, color=RED); axis(b, '$i_C$', '$t$', y=(-12, 17)); [shade(b, t, np.where((t < 1) & k, ic, 0), color=q, alpha=.25) for k, q in ((ic > 0, GREEN), (ic < 0, ORANGE))]; b.text(.2, 7, '$+Q$', ha='center', va='center', color=GREEN); b.text(.7, -5.2, '$-Q$', ha='center', va='center', color=ORANGE)
    c.plot(t, v + .5, color=BLUE); axis(c, '$v_C$', '$t$', y=(0, 1.15)); dash(c, [.4, 1], [1.1, 1.1]); c.annotate('', (1, 1.1), (1, .5), arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=1.2, mutation_scale=12, shrinkA=0, shrinkB=0)); dash(c, [0, 1], [.5, .5]); c.text(.965, .92, r'$\Delta V$', ha='right', va='center'); c.set_xlim(-.2, 2.35); below(c, .4, '$t_1$'); below(c, 1, '$T_s$'); [x.plot([q, q], [x.get_ylim()[0], x.get_ylim()[1]], color=GREY, lw=1, ls=(0, (4, 4)), zorder=0) for x in ax for q in (.4, 1)]; return f

@fig('EE463/B10_rms_heat')
def rms_heat():
    f, ax = plt.subplots(2, 2, figsize=(8.6, 6.4), sharex=True, sharey='row', gridspec_kw=dict(hspace=.3, wspace=.16)); bare(*ax.flat); t = np.linspace(0, 3, 6001)
    for k, (i, n) in enumerate(((0 * t + 10, '10 A constant'), (np.where(t % 1 < .5, 20, 0), '20 A, half of the time'))):
        a, b = ax[:, k]; a.plot(t, i, color=RED); axis(a, '$i$', '$t$', x=(0, 3), y=(0, 22)); dash(a, [0, 3], [10, 10], z=4); b.plot(t, i ** 2, color=ORANGE); shade(b, t, i ** 2, color=ORANGE, alpha=.22); axis(b, '$i^2R$', '$t$', x=(0, 3), y=(0, 440)); m = np.mean(i[:-1] ** 2); dash(b, [0, 3], [m, m], z=4); a.set_title(n, fontsize=18, fontweight='bold', pad=8); print(n, np.mean(i[:-1]), m, m ** .5)
        b.text(1.5, m + 22, f'average {round(m)} W', ha='center', va='bottom', color=INK, fontweight='bold', bbox=dict(fc='white', ec='none', pad=2), zorder=6)
    for a in ax[0]: a.text(2.95, 10.7, 'average 10 A' if a is ax[0, 0] else '', ha='right', va='bottom', color=GREY)
    return f

@fig('EE463/B10_rms_shapes')
def rms_shapes():
    """six current shapes with their RMS value; every formula is checked against the plotted samples"""
    f, ax = plt.subplots(2, 3, figsize=(14.4, 7), gridspec_kw=dict(hspace=.62, wspace=.16)); n = 20000; u = (np.arange(n) + .5) / n; DD = .35; I, r = .72, .5
    S = [('Grid current', np.sin(2 * PI * u), r'$\hat I/\sqrt{2}$', .5 ** .5), ('Single-phase rectifier', np.sign(np.sin(2 * PI * u)), r'$\hat I$', 1), ('Three-phase rectifier', np.where((u > 1 / 12) & (u < 5 / 12), 1., 0) - np.where((u > 7 / 12) & (u < 11 / 12), 1., 0), r'$\hat I\,\sqrt{2/3}$', (2 / 3) ** .5),
         ('Switch, duty cycle $D$', np.where(u < DD, 1., 0), r'$\hat I\,\sqrt{D}$', DD ** .5), ('Triangle', 2 * np.abs(2 * ((u + .25) % 1) - 1) - 1, r'$\hat I/\sqrt{3}$', 3 ** -.5), ('Inductor, ripple $\\Delta i$', I + r * np.where(u < DD, u / DD - .5, .5 - (u - DD) / (1 - DD)), r'$\sqrt{I^2 + \Delta i^2/12}$', (I ** 2 + r ** 2 / 12) ** .5)]
    for a, (s, i, e, v) in zip(ax.flat, S):
        bare(a); w = np.mean(i ** 2) ** .5; assert abs(w - v) < 2e-3, (s, w, v); t = np.r_[u, 1 + u, 2 + u][:int(2.0 * n)]; q = np.tile(i, 3)[:len(t)]; lo = -1 if i.min() < -.5 else 0; a.plot(t, q, color=RED); axis(a, '', '', x=(0, 2), y=(lo, 1)); a.set_ylim(-1.15, 1.3) if lo else a.set_ylim(-.15, 1.3); a.plot([0, 2], [w, w], color=INK, lw=1.8, ls=(0, (5, 4))); a.set_title(s, fontsize=19, pad=8); a.text(.52, -.13, '$I_{RMS} = $' + e, transform=a.transAxes, ha='center', va='top', fontsize=23)
    return f

@fig('EE463/B10_orthogonal')
def orthogonal():
    f, ax = plt.subplots(3, 1, figsize=(8.2, 8.2), sharex=True, gridspec_kw=dict(hspace=.24)); bare(*ax); a, b, c = ax; t = np.linspace(0, 2 * PI, 4001); i1, i3 = 10 * 2 ** .5 * np.sin(t), 3 * 2 ** .5 * np.sin(3 * t); m = lambda y: np.mean(y[:-1]); print('means', m(i1 ** 2), m(i3 ** 2), m(2 * i1 * i3), m((i1 + i3) ** 2) ** .5)
    a.plot(t, i1, color=BLUE); a.plot(t, i3, color=RED); axis(a, '$i$', y=(-15, 15)); a.text(2.35, 12.5, '$i_1$  (10 A)', color=BLUE); a.text(4.35, 5.6, '$i_3$  (3 A)', color=RED)
    p = i1 * i3; b.plot(t, p, color=PURPLE); axis(b, '$i_1 i_3$', y=(-62, 50)); shade(b, t, np.maximum(p, 0), color=GREEN, alpha=.3); shade(b, t, np.minimum(p, 0), color=RED, alpha=.25); b.text(PI, -36, 'average = 0', ha='center', va='center', fontweight='bold', color=PURPLE, bbox=dict(fc='white', ec='none', pad=2))
    q = (i1 + i3) ** 2; c.plot(t, q, color=ORANGE); shade(c, t, q, color=ORANGE, alpha=.2); axis(c, '$i^2$', y=(0, 235)); dash(c, [0, 2 * PI], [109, 109], INK, 1.8, 4); c.text(PI, 200, 'average $= 100 + 9 = 109$ A$^2$', ha='center', va='bottom', fontweight='bold', bbox=dict(fc='white', ec='none', pad=2), zorder=6); return f

@fig('EE463/B10_pf_power')
def pf_power():
    """230 V; fundamental 10 A lagging 30 degrees, third harmonic 6 A"""
    f, ax = plt.subplots(3, 1, figsize=(8.2, 8.4), sharex=True, gridspec_kw=dict(hspace=.24)); bare(*ax); a, b, c = ax; t = np.linspace(0, 2 * PI, 4001); r = 2 ** .5; v = 230 * r * np.sin(t); i1 = 10 * r * np.sin(t - PI / 6); i3 = 6 * r * np.sin(3 * t); m = lambda y: np.mean(y[:-1]); P1, P3 = m(v * i1), m(v * i3); Is = m((i1 + i3) ** 2) ** .5; print('P', P1, P3, 'Is', Is, 'PF', P1 / 230 / Is, 'DF', 10 / Is, 'THD', .6)
    a.plot(t, v / 23, color=BLUE); a.plot(t, i1, color=RED); a.plot(t, i3, color=PURPLE, lw=2); axis(a, '', y=(-15, 15)); a.text(1.05, 14.8, '$v$', color=BLUE); a.text(2.85, 11.4, '$i_1$', color=RED); a.text(5.35, 9.3, '$i_3$', color=PURPLE)
    for x, p, s, mm, col in ((b, v * i1, '$v\\,i_1$', P1, RED), (c, v * i3, '$v\\,i_3$', 0, PURPLE)):
        x.plot(t, p, color=ORANGE); axis(x, s, y=(-2300, 4400), color=ORANGE); shade(x, t, np.maximum(p, 0), color=GREEN, alpha=.25); shade(x, t, np.minimum(p, 0), color=RED, alpha=.25)
    dash(b, [0, 2 * PI], [P1, P1], INK, 1.8, 4); b.text(PI, -1650, r'average $= V I_1\cos\phi = P$', ha='center', va='center', fontweight='bold', bbox=dict(fc='white', ec='none', pad=1.5)); c.text(PI, 3400, 'average = 0', ha='center', fontweight='bold'); return f

@fig('EE463/B10_power_box')
def power_box():
    """apparent power as the space diagonal of P, Q and D, for DPF = cos 30 deg and I3 = 0.6 I1"""
    DF = 1 / 1.36 ** .5; P, Q, Dd = DF * np.cos(PI / 6), DF * .5, (1 - DF ** 2) ** .5; print('P Q D', P, Q, Dd, P ** 2 + Q ** 2 + Dd ** 2); f, a = canvas(8.4, 6.8, (-.12, 1.3), (-.12, .93)); e = np.array([.42, .68]); pr = lambda x, y, z: np.array([1.18 * x, 1.18 * y]) + e * z
    O, A, Bq, F = pr(0, 0, 0), pr(P, 0, 0), pr(P, Q, 0), pr(P, Q, Dd)
    for q, c in (([(0, 0, Dd), (P, 0, Dd), (P, Q, Dd), (0, Q, Dd)], '#f4f5f7'), ([(0, 0, 0), (P, 0, 0), (P, 0, Dd), (0, 0, Dd)], '#e6e9ee'), ([(P, 0, 0), (P, Q, 0), (P, Q, Dd), (P, 0, Dd)], '#eef0f3')): a.add_patch(Polygon([pr(*k) for k in q], fc=c, ec=LIGHT, lw=1.4, joinstyle='round'))
    for p, q in (((0, 0, 0), (0, Q, 0)), ((0, Q, 0), (P, Q, 0)), ((0, Q, 0), (0, Q, Dd))): a.plot(*zip(pr(*p), pr(*q)), color=LIGHT, lw=1.4)
    a.add_patch(Polygon([O, A, Bq], fc=BLUE, alpha=.1, lw=0)); a.add_patch(Polygon([O, Bq, F], fc=PURPLE, alpha=.1, lw=0)); vec(a, O, A, color=GREEN, lw=3.4); vec(a, A, Bq, color=BLUE, lw=3.4); vec(a, Bq, F, color=PURPLE, lw=3.4); vec(a, O, Bq, color=GREY, lw=2.4, ls='-'); vec(a, O, F, color=RED, lw=4)
    a.text(*(.5 * (O + A) + (0, -.035)), '$P$  active', color=GREEN, ha='center', va='top', fontsize=20); a.text(*(.5 * (A + Bq) + (.03, -.03)), '$Q$  reactive', color=BLUE, va='center', fontsize=20); a.text(*(.5 * (Bq + F) + (.05, -.03)), '$D$  distortion', color=PURPLE, va='center', fontsize=20); a.text(*(.6 * F + (-.06, .05)), '$S$', color=RED, ha='right', fontsize=26); a.text(*(.62 * Bq + (.03, -.06)), '$V I_1$', color=GREY, ha='center', fontsize=17)
    angle(a, O, .2, 0, np.degrees(np.arctan2(Bq[1], Bq[0])), r'$\phi$', rl=.25); return f

@fig('EE463/B10_thd_spectrum')
def thd_spectrum():
    """spectrum of a current that flows in short pulses (half sine, 60 degrees wide)"""
    n = 7200; th = (np.arange(n) + .5) / n * 2 * PI; w = PI / 6; i = np.zeros(n)
    for c, s in ((PI / 2, 1), (1.5 * PI, -1)): k = np.abs(th - c) < w; i[k] = s * np.cos((th[k] - c) / w * PI / 2)
    A = {h: abs(2 * np.mean(i * np.exp(-1j * h * th))) / 2 ** .5 for h in range(1, 60)}; rms = np.mean(i ** 2) ** .5; thd = (rms ** 2 - A[1] ** 2) ** .5 / A[1]; print('THD', thd, 'DF', A[1] / rms, {h: round(A[h] / A[1], 3) for h in (3, 5, 7, 9, 11, 13)})
    f, (a, b) = plt.subplots(2, 1, figsize=(8.2, 7.6), gridspec_kw=dict(hspace=.36, height_ratios=(1, 1.45))); bare(a, b); a.plot(th, i, color=RED); a.plot(th, A[1] * 2 ** .5 * np.sin(th), color=BLUE, lw=2, ls=(0, (5, 3))); axis(a, '$i_s$', y=(-1, 1)); a.text(2.5, .5, '$i_1$', color=BLUE); a.text(1.95, .85, '$i_s$', color=RED)
    H_ = range(1, 14, 2); b.bar(H_, [A[h] / A[1] for h in H_], width=.7, color=[BLUE] + [RED] * 6); axis(b, '$I_h$', '$h$', x=(-.2, 14), y=(0, 1.02)); [below(b, h, str(h)) for h in H_]; b.text(1.6, .9, '$I_1$: wanted', color=BLUE, fontsize=20)
    b.annotate('', (13.5, .84), (2.5, .84), arrowprops=dict(arrowstyle='-', color=RED, lw=1.6)); [b.plot([x, x], [.8, .84], color=RED, lw=1.6) for x in (2.5, 13.5)]; b.text(8, .87, r'$\sqrt{I_3^2+I_5^2+I_7^2+\dots}$: not wanted', color=RED, ha='center', va='bottom', fontsize=20) if 0 else b.text(8.6, .7, r'$\sqrt{I_3^2+I_5^2+I_7^2+\dots}$', color=RED, ha='center', va='center', fontsize=20); b.text(8.6, .56, 'not wanted', color=RED, ha='center', va='center', fontsize=18); return f

@fig('EE463/B10_thd_triangle')
def thd_triangle():
    """I_s, I_1 and the harmonics as a right triangle, drawn for the square wave"""
    c = 2 * 2 ** .5 / PI; s = (1 - c * c) ** .5; print('square', c, s, s / c); f, a = canvas(8.2, 5.6, (-.06, 1.2), (-.14, .66)); O, A, Bq = (0, 0), (c, 0), (c, s); a.add_patch(Polygon([O, A, Bq], fc=SOFT, lw=0)); vec(a, O, A, color=BLUE, lw=4); vec(a, A, Bq, color=RED, lw=4); vec(a, O, Bq, color=INK, lw=4); a.plot([c - .045, c - .045, c], [0, .045, .045], color=INK, lw=1.4)
    a.text(c / 2, -.03, '$I_1$', color=BLUE, ha='center', va='top', fontsize=26); a.text(c + .025, s / 2, r'$\sqrt{\sum I_h^2}$', color=RED, va='center', fontsize=24); a.text(c / 2 - .03, s / 2 + .04, '$I_s$', ha='right', fontsize=26); angle(a, O, .2, 0, np.degrees(np.arctan2(s, c)), r'$\delta$', rl=.25)
    a.text(0, .58, r'$\cos\delta = DF$', fontsize=24); a.text(0, .48, r'$\tan\delta = THD$', fontsize=24); return f

def mini(y, lo, hi):
    f, a = plt.subplots(figsize=(3.6, .95)); bare(a); x = np.linspace(0, 4 * PI, 6000); a.plot(x, y(x), color=BLUE, lw=2.2); a.set_ylim(lo, hi); a.plot([0, 4 * PI], [lo + .08 * (hi - lo) if lo >= 0 else 0] * 2, color=GREY, lw=1.1, zorder=0); w = y(np.linspace(0, 2 * PI, 200001)[:-1]); m = w.mean(); print('mean', m, 'pp', np.ptp(w), 'ripple rms', (w - m).std(), 'rms', np.mean(w ** 2) ** .5, 'max', w.max()); return f
@fig('EE463/B10_mini1')
def m1(): return mini(lambda x: 5 + .5 * np.sin(x), 0, 6)
@fig('EE463/B10_mini2')
def m2(): return mini(lambda x: 5 + .25 * np.sin(x) + .25 * np.sin(10 * x), 0, 6)
@fig('EE463/B10_mini3')
def m3(): return mini(lambda x: np.sin(x) + .3 * np.sin(3 * x), -1.4, 1.4)
@fig('EE463/B10_mini4')
def m4(): return mini(lambda x: np.sin(x) - .3 * np.sin(3 * x), -1.4, 1.4)

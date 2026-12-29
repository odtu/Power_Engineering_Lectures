"""Package B07, part 7: power flow (EE362/12) and torque (EE362/13) of the induction motor. Motor: the 30 kW exercise of EE362/11, 4 poles, 50 Hz"""
from kit import *
from matplotlib.patches import Wedge
def P(r, deg): return np.array([r * np.cos(np.radians(deg)), r * np.sin(np.radians(deg))])
V, R1, R2, X1, RC, XM, PROT, WS = 415, .483, .596, 1.359, 1033, 31.54, 1150, 2 * np.pi * 25
_zp = 1 / (1 / RC + 1 / (1j * XM)); _zs = R1 + 1j * X1; VTH = abs(V * _zp / (_zp + _zs)); ZTH = _zp * _zs / (_zp + _zs); XX = ZTH.imag + X1
def T(s, r2=R2, v=1.): return 3 * (v * VTH) ** 2 * (r2 / s) / ((ZTH.real + r2 / s) ** 2 + XX ** 2) / WS       # exact, Thevenin
def TA(s, r2=R2): return 3 * V ** 2 * (r2 / s) / ((R1 + r2 / s) ** 2 + (2 * X1) ** 2) / WS                     # parallel branch at the terminals
def op(s):
    I2 = V / (R1 + R2 / s + 2j * X1); I1 = I2 + V / RC + V / (1j * XM); g = 3 * abs(I2) ** 2 * R2 / s; return dict(Pin=3 * V * I1.real, cu1=3 * abs(I2) ** 2 * R1, c=3 * V * V / RC, ag=g, cu2=s * g, m=(1 - s) * g, out=(1 - s) * g - PROT)
SN = np.linspace(1, 1e-4, 1500)

def sankey(start, losses, end, k=3):
    """power from left to right, height to scale, losses k times enlarged; values in kW"""
    P0 = start[1]; h = 5 / P0; n = len(losses); f, ax = canvas(10, 5.4, (0, 20), (0, 10.8)); top = 9.4; y = top - 5; x = .2; L = 17.6 if n == 2 else 15; xs = [5.2, 10.4] if n == 2 else [8]; blue = '#dbe6f5'; bot = [(x, y)]
    for (name, v), xk in zip(losses, xs):
        w = v * h * k; R, r = w + .4, .4; cy = y - .4; t = np.linspace(0, np.pi / 2, 30); o = np.c_[xk + R * np.sin(t), cy + R * np.cos(t)]; i = np.c_[xk + r * np.sin(t), cy + r * np.cos(t)]; yb = cy - .5; m = xk + (R + r) / 2; hw = w / 2 + .28; tip = [(xk + R, yb), (m + hw, yb), (m, yb - .75), (m - hw, yb), (xk + r, yb)]
        ax.add_patch(Polygon([(xk, y), (xk, y + w), *o, *tip, *i[::-1]], fc='#f7cdd4', ec='none', zorder=2)); ax.plot(*zip(*i, *tip[::-1], *o[::-1]), color=RED, lw=1.8, zorder=3); ax.text(m, yb - 1.05, '%s\n%.2f kW' % (name, v), color=RED, ha='center', va='top', linespacing=1.25); bot += [(xk, y)]; y += w; bot += [(xk + .01, y)]
    m = (top + y) / 2; hh = (top - y) / 2; bot += [(L, y)]; ax.add_patch(Polygon([*bot, (L, y - .6), (L + 1.5, m), (L, top + .6), (L, top), (.2, top)], fc=blue, ec=BLUE, lw=1.8, zorder=1))
    ax.text(.7, top - 2.5, '%s\n%.1f kW' % start, va='center', color=BLUE, fontsize=20); ax.text(L - .3, m, end[0] if end[1] is None else '%s\n%.1f kW' % end, va='center', ha='right', color=BLUE, fontsize=20); ax.text(19.7, .1, 'loss arrows 3 times enlarged', ha='right', va='bottom', color=GREY, fontsize=14); ax.set_ylim(0, 10.4); return f
O = {k: v / 1e3 for k, v in op(.03).items()}; print({k: round(v, 3) for k, v in O.items()})
@fig('EE362/B07_flow_stator')
def flow1(): return sankey(('$P_{in}$', O['Pin']), [('$P_{cu1}$', O['cu1']), ('$P_c$', O['c'])], ('to the\nrotor', None))
@fig('EE362/B07_flow_gap')
def flow2(): return sankey(('$P_{in}$', O['Pin']), [('$P_{cu1}$', O['cu1']), ('$P_c$', O['c'])], ('$P_{ag}$', O['ag']))
@fig('EE362/B07_flow_rotor')
def flow3(): return sankey(('$P_{ag}$', O['ag']), [('$P_{cu2}$', O['cu2']), ('$P_{rot}$', PROT / 1e3)], ('$P_{net}$', O['out']))

def split(mech):
    f, ax = plot(8.2, 5.8, 'Rotor speed (% of $n_s$)', 'Share of $P_{ag}$ (%)'); x = np.array([0, 100]); ax.fill_between(x, x, 100, color=RED, alpha=.3, lw=0); ax.fill_between(x, 0, x, color=GREEN, alpha=.25 if mech else .07, lw=0); ax.plot(x, x, color=INK, lw=2); ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.text(28, 72, '$P_{cu2}=s\\,P_{ag}$\nheat in the rotor', color=RED, ha='center', va='center', fontsize=20)
    if mech: ax.text(69, 27, '$P_{mech}=(1-s)\\,P_{ag}$', color=GREEN, ha='center', va='center', fontsize=20)
    for n in (50, 97): ax.plot([n, n], [0 if mech else n, 100], color=INK, lw=1.2, ls=(0, (4, 4)))
    ax.text(51.5, 94, '$s=0.5$: 50 % heat', va='center', fontsize=15); ax.annotate('$s=0.03$: 3 % heat', (97, 98.5), (79, 107), ha='center', va='center', fontsize=15, arrowprops=dict(arrowstyle='-', color=INK, lw=1), annotation_clip=False); return f
@fig('EE362/B07_share_heat')
def sp1(): return split(False)
@fig('EE362/B07_share_mech')
def sp2(): return split(True)

@fig('EE362/B07_efficiency')
def efficiency():
    s = np.linspace(.0016, .056, 600); q = [op(k) for k in s]; g = lambda n: np.array([k[n] for k in q]) / 1e3; po = g('out'); m = po > 0; f, (a, b) = plt.subplots(2, 1, figsize=(8.4, 7), sharex=True, gridspec_kw=dict(hspace=.14, height_ratios=[1, 1])); et = 100 * po / g('Pin'); a.plot(po[m], et[m], color=GREEN); k = et.argmax(); print('max eff', po[k], et[k]); a.plot([po[k]], [et[k]], 'o', color=GREEN, ms=9); a.text(po[k], et[k] - 5, '%.1f %% at %.0f kW' % (et[k], po[k]), color=GREEN, ha='center', va='top'); a.set_ylabel(r'$\eta$ (%)'); a.set_ylim(40, 95)
    z = 0 * po; 
    for v, n, c, yy in ((z + PROT / 1e3, 'friction, windage', '#c9c9c9', .55), (g('c'), 'core', '#f2c37f', 1.4), (g('cu1'), 'stator copper', '#9db4da', None), (g('cu2'), 'rotor copper', '#eb9aa6', None)): b.fill_between(po[m], z[m], (z + v)[m], color=c, lw=0); z0 = z; z = z + v; j = np.argmin(abs(po - 34)) if yy is None else 0; b.text(1 if yy else 38.6, yy or (z0 + z)[np.argmin(abs(po - 38))] / 2, n, va='center', fontsize=15, ha='left' if yy else 'right')
    b.set_ylabel('Losses (kW)'); b.set_xlabel('Output power (kW)'); b.set_ylim(0, 6); b.set_xlim(0, 39)
    for x in (a, b): x.spines[['top', 'right']].set_visible(False); x.grid(color=SOFT); x.set_axisbelow(True); x.axvline(30, color=GREY, lw=1.2, ls=(0, (5, 4)))
    a.text(30.4, 43, 'rated', color=GREY); return f

# ---------- torque ----------
@fig('EE362/B07_drum')
def drum():
    f, ax = canvas(9, 6.2, (0, 18), (0, 12.4)); c = np.array([5.6, 7.6]); r = 3; ax.add_patch(Circle(c, r, fc=STEEL, ec=INK, lw=2)); ax.add_patch(Circle(c, .45, fc=INK, ec=INK)); vec(ax, c, c + P(r, 145), color=INK, lw=1.8); ax.text(*(c + P(1.75, 122)), '$r$', ha='center', va='center', fontsize=21); x = c[0] + r; ax.plot([x, x], [c[1], 3.4], color=INK, lw=2.4); box(ax, x - 1.3, 1.6, 2.6, 1.8, 'Load'); vec(ax, (x + 2.1, 3.0), (x + 2.1, .4), color=ORANGE, lw=3.2); ax.text(x + 2.6, 1.6, '$F$', color=ORANGE, va='center', fontsize=22); vec(ax, (x + 2.1, 4.2), (x + 2.1, 6.6), color=BLUE, lw=3.2); ax.text(x + 2.6, 5.4, r'$v=\omega r$', color=BLUE, va='center', fontsize=22)
    t = np.radians(np.linspace(35, 100, 40)); q = 3.7; ax.plot(c[0] + q * np.cos(t), c[1] + q * np.sin(t), color=BLUE, lw=2.6); ax.annotate('', c + P(q, 104), c + P(q, 97), arrowprops=dict(arrowstyle='-|>', color=BLUE, lw=2.6, mutation_scale=20)); ax.text(*(c + P(4.5, 68)), r'$\omega$', color=BLUE, ha='center', va='center', fontsize=22); ax.text(5.6, 5.9, '$T=Fr$', color=ORANGE, ha='center', va='center', fontsize=22); return f

@fig('EE362/B07_clutch')
def clutch():
    f, ax = canvas(11, 5.2, (0, 22), (0, 10.4)); cylinder(ax, 5.2, 8.6, 5.6, 2.3, squash=.3, fc='#dcebdc', end='#eaf4ea'); cylinder(ax, 1.4, 5.0, 5.6, .45, squash=.3); cylinder(ax, 10.6, 14.0, 5.6, 2.3, squash=.3, fc='#cfdcf0', end='#e3ebf7'); cylinder(ax, 14.1, 19.4, 5.6, .45, squash=.3, z=4); ax.text(6.8, 5.6, 'Stator\nfield', ha='center', va='center', zorder=6); ax.text(12.2, 5.6, 'Rotor', ha='center', va='center', zorder=6)
    ax.text(6.8, 8.9, r'speed $\omega_s$', color=GREEN, ha='center', va='center', fontsize=20); ax.text(12.4, 8.9, r'speed $(1-s)\,\omega_s$', color=BLUE, ha='center', va='center', fontsize=20); ax.annotate('', (10.9, 2.2), (8.4, 2.2), arrowprops=dict(arrowstyle='<|-|>', color=ORANGE, lw=2.2, mutation_scale=18)); ax.text(9.65, 1.45, 'same torque $T$ on both', color=ORANGE, ha='center', va='center', fontsize=20); ax.text(3.0, 3.9, r'$P_{ag}=T\omega_s$', color=GREEN, ha='center', va='center', fontsize=20); ax.text(17.6, 3.9, r'$P_{mech}=T\omega_r$', color=BLUE, ha='center', va='center', fontsize=20); ax.text(9.65, .35, r'difference $s\,T\omega_s$: heat in the rotor', color=RED, ha='center', va='center', fontsize=18); ax.set_ylim(-.2, 9.6); return f

def L_(d, *pts, c=INK):
    for a, b in zip(pts[:-1], pts[1:]): d += elm.Line().at(a).to(b).color(c)
@fig('EE362/B07_thevenin_steps')
def thevenin_steps():
    d = circuit(fontsize=18); y = 4
    for x, src in ((0, 1), (14.2, 0)):
        if src: d += elm.SourceSin().endpoints((x, 0), (x, y)); d += elm.Label().at((x - .75, y / 2)).label('$V_1$', halign='right', valign='center', color=BLUE)
        else: L_(d, (x, 0), (x, y), c=RED); d += elm.Label().at((x - .2, y / 2)).label('source\nshorted', halign='right', valign='center', color=RED, fontsize=16)
        d += elm.Resistor().endpoints((x, y), (x + 2.4, y)).label('$R_1$'); d += elm.Inductor().endpoints((x + 2.4, y), (x + 4.6, y)).label('$jX_1$'); L_(d, (x + 4.6, y), (x + 9, y)); L_(d, (x, 0), (x + 9, 0)); k = x + 5.4; L_(d, (k, y), (k, 3.2)); L_(d, (k - .65, 3.2), (k + .65, 3.2)); L_(d, (k - .65, .8), (k + .65, .8)); L_(d, (k, .8), (k, 0)); d += elm.Resistor().endpoints((k - .65, 3.2), (k - .65, .8)); d += elm.Inductor().endpoints((k + .65, .8), (k + .65, 3.2)); d += elm.Label().at((k - 1.0, 2)).label('$R_c$', halign='right', valign='center'); d += elm.Label().at((k + 1.0, 2)).label('$jX_m$', halign='left', valign='center'); open_term(d, (x + 9, y)); open_term(d, (x + 9, 0))
        if src: arrow(d, (x + 9, .4), (x + 9, y - .4), color=BLUE); d += elm.Label().at((x + 9.2, y / 2)).label('$V_{th}$', halign='left', valign='center', color=BLUE)
        else: arrow(d, (x + 10.6, y / 2), (x + 9.2, y / 2), color=PURPLE); d += elm.Label().at((x + 10.7, y / 2)).label('$Z_{th}$', halign='left', valign='center', color=PURPLE)
    return d

def curve(w=8.6, h=5.8, tmax=560): f, ax = plot(w, h, 'Rotor speed (rpm)', 'Torque (Nm)'); ax.set_xlim(0, 1500); ax.set_ylim(0, tmax); ax.set_xticks(range(0, 1501, 250)); return f, ax
N = 1500 * (1 - SN)
@fig('EE362/B07_torque_compare')
def torque_compare():
    f, ax = curve(); ax.plot(N, T(SN), color=BLUE); ax.plot(N, TA(SN), color=GREY, ls=(0, (6, 3))); k = T(SN).argmax(); print('Tmax', T(SN).max(), 'approx', TA(SN).max(), 'at', N[k], 'start', T(1.), TA(1.), 'rated .0431', T(.0431), 'Vth', VTH, ZTH); ax.text(740, 425, 'branch at the terminals', color=GREY, ha='right', va='center'); ax.text(800, 275, 'Thevenin', color=BLUE, ha='left', va='center'); return f

@fig('EE362/B07_asymptotes')
def asymptotes():
    f, ax = curve(tmax=700); ax.plot(N, T(SN), color=BLUE, lw=3.2); c = 3 * VTH ** 2 / WS; q = np.linspace(.0001, .23, 100); ax.plot(1500 * (1 - q), c * q / R2, color=GREEN, ls=(0, (6, 3))); q = np.linspace(.3, 1, 200); ax.plot(1500 * (1 - q), c * R2 / (q * XX ** 2), color=ORANGE, ls=(0, (6, 3))); ax.text(1120, 625, r'$\dfrac{3V_{th}^2}{\omega_s r^\prime_2}\,s$', color=GREEN, ha='right', va='center', fontsize=20); ax.text(230, 500, r'$\dfrac{3V_{th}^2\,r^\prime_2}{\omega_s X^2}\,\dfrac{1}{s}$', color=ORANGE, ha='center', va='center', fontsize=20); print('start asym', c * R2 / XX ** 2, 'T1', T(1.)); return f

@fig('EE362/B07_voltage')
def voltage():
    f, ax = curve()
    for v, c, y in ((1, BLUE, 0), (.9, ORANGE, 0), (.7, RED, 0)): ax.plot(N, T(SN, v=v), color=c); ax.plot([0], [T(1., v=v)], 'o', color=c, ms=9, clip_on=False, zorder=5); ax.text(N[T(SN).argmax()], T(SN, v=v).max() + 7, '%d %% voltage' % round(100 * v), color=c, ha='center', va='bottom', fontsize=16); print(v, T(1., v=v), T(SN, v=v).max())
    ax.plot([0, 1500], [150, 150], color=INK, lw=1.5, ls=(0, (5, 4))); ax.text(700, 142, 'load 150 Nm', va='top', ha='center', fontsize=16); return f

@fig('EE362/B07_max_power')
def max_power():
    f, ax = plot(8.4, 5.6, r"$R=r'_2/s$ ($\Omega$)", 'Air-gap power (kW)'); r = np.linspace(.01, 20, 900); p = 3 * VTH ** 2 * r / ((ZTH.real + r) ** 2 + XX ** 2) / 1e3; Q = np.hypot(ZTH.real, XX); pm = 3 * VTH ** 2 * Q / ((ZTH.real + Q) ** 2 + XX ** 2) / 1e3; print('Ropt', Q, 'P', pm, 'T', pm * 1e3 / WS); ax.plot(r, p, color=ORANGE); ax.plot([Q, Q], [0, pm], color=GREY, lw=1.2, ls=(0, (4, 4))); ax.plot([Q], [pm], 'o', color=ORANGE, ms=9, zorder=5); ax.text(Q + .35, pm + .5, '75 kW at 2.7 $\\Omega$, $s=0.22$', va='bottom')
    for s, t, q in ((1, 'start, $s=1$', (4.6, 22)), (.043, 'rated, $s=0.043$', (15.0, 46))): x = R2 / s; y = 3 * VTH ** 2 * x / ((ZTH.real + x) ** 2 + XX ** 2) / 1e3; ax.plot([x], [y], 'o', color=BLUE, ms=9, zorder=5); note(ax, t, (x, y), q, color=BLUE); print(s, x, y)
    ax.set_xlim(0, 20); ax.set_ylim(0, 88); return f

@fig('EE362/B07_r2_peak')
def r2_peak():
    f, ax = curve(); Q = np.hypot(ZTH.real, XX); m = T(R2 / Q)
    for k, c, n in ((1, BLUE, "$r'_2$"), (2, ORANGE, "$2r'_2$"), (Q / R2, RED, "$4.5r'_2$")): s = k * R2 / Q; ax.plot(N, T(SN, r2=k * R2), color=c); ax.plot([1500 * (1 - s)], [m], 'o', color=c, ms=9, zorder=5, clip_on=False); ax.text(max(20, 1500 * (1 - s)) + (0 if k < 4 else 20), m + 14, n, color=c, ha='center' if k < 4 else 'left', va='bottom', fontsize=20); print(k, s, T(1., r2=k * R2))
    ax.plot([0, 1300], [m, m], color=GREY, lw=1.2, ls=(0, (5, 4)), zorder=0); return f

@fig('EE362/B07_warm_rotor')
def warm_rotor():
    f, ax = curve(tmax=540); hot = (1 + .004 * 100); from scipy.optimize import brentq
    for r, c, n in ((R2, BLUE, 'cold, 20 °C'), (R2 * hot, RED, 'warm, 120 °C')): s = brentq(lambda q: T(q, r2=r) - 200, .005, .15); print(n, s, 1500 * (1 - s), 'heat', s * 200 * WS, 'Tst', T(1., r2=r)); ax.plot(N, T(SN, r2=r), color=c); ax.plot([1500 * (1 - s)], [200], 'o', color=c, ms=8, zorder=5)
    ax.plot([700, 1500], [200, 200], color=INK, lw=1.4, ls=(0, (5, 4))); ax.text(720, 192, 'load 200 Nm', va='top'); ax.text(1130, 495, 'cold, 20 °C', color=BLUE, ha='left'); ax.text(860, 495, 'warm, 120 °C', color=RED, ha='right'); return f

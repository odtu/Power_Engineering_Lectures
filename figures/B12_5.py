"""EE463/11 Isolation and gate drivers: gate charge, gate resistor, bootstrap, creepage, Miller turn-on, ground."""
from kit import *
import A12_lib as A
two, poly, dot, T = A.two, A.poly, A.dot, A.T
def clean(*axs):
    for q in axs: q.spines[['top', 'right']].set_visible(False); q.grid(color=SOFT); q.set_axisbelow(True)
QGS, QGD, QG, VP, VG = 12, 15, 50, 5., 12.                                  # nC, V: a 100 V class MOSFET

@fig('EE463/B12_drive_levels')
def drive_levels():
    """gate voltage and current for a unipolar and a bipolar drive: 10 Ohm into 4.2 nF"""
    f, axs = plt.subplots(2, 2, figsize=(8, 6.2), sharex=True, sharey='row', gridspec_kw=dict(hspace=.16, wspace=.12, height_ratios=[1.35, 1])); t = np.linspace(-.1, 1.3, 4000); tau = 10 * 4.2e-3
    for c, (lo, hi, n) in enumerate(((0, 12, 'MOSFET, unipolar'), (-8, 15, 'IGBT, bipolar'))):
        v = np.where(t < 0, lo, np.where(t < .6, hi - (hi - lo) * np.exp(-np.maximum(t, 0) / tau), lo + (hi - lo) * np.exp(-np.maximum(t - .6, 0) / tau))); drv = np.where((t >= 0) & (t < .6), hi, lo); i = (drv - v) / 10; a, b = axs[:, c]; clean(a, b); a.plot(t, v, color=BLUE); b.plot(t, i, color=RED); a.set_title(n, fontweight='bold', fontsize=18)
        a.text(.33, hi + .8, f'+{hi} V', color=BLUE, ha='center', va='bottom'); a.text(1.0, lo + .8, f'{lo} V'.replace('-', '\u2212'), color=BLUE, ha='center', va='bottom'); a.axhline(0, color=INK, lw=1.1); b.axhline(0, color=INK, lw=1.1); b.text(.05, (hi - lo) / 10 * .8, f'{(hi - lo) / 10:.1f} A', color=RED); a.set_ylim(-10, 20); b.set_ylim(-2.7, 2.7); b.set_xlabel('Time (µs)')
    axs[0, 0].set_ylabel('gate voltage (V)', color=BLUE); axs[1, 0].set_ylabel('gate current (A)', color=RED); return f

@fig('EE463/B12_gate_charge')
def gate_charge():
    f, ax = plot(7.2, 6.5, 'Charge delivered to the gate (nC)', '$V_{GS}$ (V)'); ax.add_patch(Rectangle((0, 0), QG, VG, fc=ORANGE, alpha=.13, ec='none')); ax.fill_between([QGS, QGS + QGD], [VP, VP], color=PURPLE, alpha=.3, lw=0); ax.plot([0, QGS, QGS + QGD, QG], [0, VP, VP, VG], color=BLUE, lw=3.2); ax.plot([QG, QG, 0], [0, VG, VG], color=ORANGE, lw=1.6, ls=(0, (5, 4)))
    ax.set_xlim(0, 58); ax.set_ylim(0, 14); ax.text(QGS + QGD / 2, 2.4, '$Q_{gd}$\n15 nC', color=PURPLE, ha='center', va='center', fontsize=20); ax.text(QGS + QGD / 2, VP + .3, 'plateau: $v_{DS}$ moves', color=BLUE, ha='center', va='bottom', fontsize=15); ax.text(QG, -.0 + .3, ' $Q_g$', color=ORANGE, va='bottom', fontsize=20); ax.text(1, VG + .25, 'driver supply 12 V', color=ORANGE, va='bottom'); ax.text(17, 9.4, 'area $Q_gV_g$ = 0.6 µJ\nper period', color=ORANGE, ha='center', va='center'); return f

@fig('EE463/B12_gate_resistor')
def gate_resistor():
    f, (a, b) = plt.subplots(2, 1, figsize=(7.2, 7), gridspec_kw=dict(height_ratios=[1, 1.5], hspace=.12)); clean(b); d = circuit(fontsize=16)
    blk_y = 1.6; A.blk(d, (.6, blk_y), 2.2, 1.5, 'Driver\n12 V'); poly(d, (1.7, blk_y), (2.6, blk_y)); two(d, 'R', (2.6, blk_y), (6.6, blk_y), '$R_{on}$', (0, .6)); dot(d, (2.6, blk_y), (6.6, blk_y)); poly(d, (2.6, blk_y), (2.6, 0)); poly(d, (6.6, blk_y), (6.6, 0)); two(d, 'D', (5.0, 0), (2.6, 0)); two(d, 'R', (6.6, 0), (4.6, 0), '$R_{off}$', (.3, -.65)); s = switch(d, (8.9, blk_y + .36), 'mosfet', h=3, diode=False); poly(d, (6.6, blk_y), s['g']); A.panel(a, d, (-.8, 9.6), (-1.1, 3.6))
    R = np.linspace(3, 40, 300); b.plot(R, QGD * R / (VG - VP), color=RED); b.plot(R, QGD * R / VP, color=BLUE); b.set_xlim(0, 40); b.set_ylim(0, 100); b.set_xlabel('Total gate resistance (Ω)'); b.set_ylabel('$t$ of the $v_{DS}$ edge (ns)'); b.plot([14, 14, 0], [0, 30, 30], color=GREY, lw=1.2, ls=(0, (4, 4))); b.plot(14, 30, 'o', color=RED, ms=9); b.plot(14, 42, 'o', color=BLUE, ms=9); b.text(33, 62, 'turn-on', color=RED, ha='left'); b.text(24, 82, 'turn-off', color=BLUE, ha='right'); b.text(14.8, 24, '14 Ω: 30 ns', color=RED); b.text(13.4, 46, '42 ns', color=BLUE, ha='right'); return f

@fig('EE463/B12_high_side_levels')
def high_side_levels():
    f, axs = plt.subplots(2, 1, figsize=(8, 6.2), sharex=True, gridspec_kw=dict(hspace=.18, height_ratios=[2, 1])); a, b = axs; clean(a, b); t = np.array([-1, 0, .12, 4.88, 5, 10, 10.12, 12]); s = np.array([0, 0, 48, 48, 0, 0, 48, 48]); g = np.array([0, 0, 60, 60, 0, 0, 60, 60])
    a.fill_between(t, s, g, color=ORANGE, alpha=.25, lw=0); a.plot(t, g, color=RED); a.plot(t, s, color=BLUE); a.axhline(48, color=GREY, lw=1.4, ls=(0, (5, 4))); a.text(7.5, 49.5, '$V_s$ = 48 V, highest supply', color=GREY, ha='center', va='bottom'); a.text(2.5, 61.5, 'gate to ground: 60 V', color=RED, ha='center', va='bottom'); a.text(2.5, 45, 'source to ground: 48 V', color=BLUE, ha='center', va='top'); a.set_ylim(-3, 74); a.set_yticks([0, 48, 60]); a.set_ylabel('Voltage (V)')
    b.plot(t, g - s, color=ORANGE); b.set_ylim(-1, 17); b.set_yticks([0, 12]); b.set_ylabel('$V_{GS}$ (V)', color=ORANGE); b.set_xlabel('Time (µs)'); b.set_xlim(-1, 12); return f

def vboot(C, D=.5, n=6, T=10e-6, Q=50e-9, R=10., Vdd=12., Vf=.6, Ileak=1e-4):
    """capacitor voltage: the high side takes Q at its turn-on, the low side refills through R"""
    h = 5e-9; N = int(T / h); v = Vdd - Vf; out = []
    for k in range(n * N):
        p = k % N
        if p == 0: v -= Q / C
        if p >= D * N: v += h * max(0, Vdd - Vf - v) / (R * C)
        else: v -= h * Ileak / C
        out.append(v)
    return np.arange(n * N) * h * 1e6, np.array(out)
@fig('EE463/B12_bootstrap_ripple')
def bootstrap_ripple():
    f, ax = plot(7.2, 6.4, 'Time (µs)', 'Voltage of $C_{BOOT}$ (V)')
    for k in (0, 1, 2): ax.axvspan(10 * k, 10 * k + 5, color=GREY, alpha=.13, lw=0)
    for C, c, n in ((100e-9, BLUE, '100 nF'), (20e-9, RED, '20 nF'), (10e-9, GREY, '10 nF')): t, v = vboot(C, n=3); ax.plot(np.r_[-1, 0, t], np.r_[11.4, 11.4, v], color=c); print(n, v.min()); ax.text(4.8, {100: 10.98, 20: 9.0, 10: 6.5}[round(C * 1e9)], n, color=c, ha='right', va='bottom')
    ax.axhline(8, color=INK, lw=1.6, ls=(0, (5, 3))); ax.text(7.8, 8.04, 'UVLO 8 V', ha='center', va='bottom', fontsize=15); ax.set_xlim(-1, 30); ax.set_ylim(5.8, 12.6); ax.text(2.5, 12.1, 'Q1 on', ha='center', color=INK); ax.text(7.5, 12.1, 'Q2 on', ha='center', color=INK); return f

@fig('EE463/B12_creepage')
def creepage():
    """isolation barrier on a board, with and without a slot"""
    f, ax = canvas(14, 5.2, (-1.2, 20.6), (-3.9, 3.9)); cop = dict(fc='#e8a25a', top='#f0b878', side='#c98440', lw=1.2)
    for o, slot in (((0, 0), False), ((10.6, 0), True)):
        P = lambda u, v, z=.06: A.iso(u, v, z, o); A.cuboid(ax, 0, 0, -.35, 4.6, 6.2, .35, o, **A.BOARD, zo=1)
        A.cuboid(ax, .5, .4, 0, 3.6, 1.6, .06, o, **cop, zo=2); A.cuboid(ax, .5, 4.2, 0, 3.6, 1.6, .06, o, **cop, zo=2)
        for v, n, c in ((1.2, 'primary\n325 V', RED), (5.0, 'secondary\n12 V', BLUE)): ax.text(*P(2.3, v), n, color=c, ha='center', va='center', zorder=9, fontsize=15)
        if slot:
            ax.add_patch(Polygon([P(.9, 2.85, 0), P(3.7, 2.85, 0), P(3.7, 3.35, 0), P(.9, 3.35, 0)], fc='white', ec=INK, lw=1.4, zorder=3)); ax.add_patch(Polygon([P(.9, 2.85, 0), P(3.7, 2.85, 0), P(3.7, 2.85, -.35), P(.9 + .35, 2.85 + .0, -.35)], fc='#8fb596', ec=INK, lw=1, zorder=3.1)); ax.text(*P(3.35, 3.1, 0), '', zorder=9)
            q = np.array([P(2.0, 2.0), P(.75, 2.8), P(.75, 3.4), P(2.0, 4.2)]); ax.plot(q[:, 0], q[:, 1], color=ORANGE, lw=4, zorder=8, solid_joinstyle='round'); ax.annotate('', q[-1], q[-2], arrowprops=dict(arrowstyle='-|>', color=ORANGE, lw=4, mutation_scale=22, shrinkA=0, shrinkB=0), zorder=8)
        else: ax.annotate('', P(1.6, 4.2), P(1.6, 2.0), arrowprops=dict(arrowstyle='<|-|>', color=ORANGE, lw=4, mutation_scale=20, shrinkA=0, shrinkB=0), zorder=8)
        s = np.linspace(0, 1, 50); u0 = 3.4; x = np.array([P(u0, 2.0 + 2.2 * q, .06 + 1.5 * q * (1 - q)) for q in s]); x = np.array([P(u0, 2.0 + 2.2 * q, .06 + 2.6 * q * (1 - q)) for q in s]); ax.plot(x[:, 0], x[:, 1], color=PURPLE, lw=3.4, ls=(0, (3, 2)), zorder=8.5); ax.annotate('', x[-1], x[-4], arrowprops=dict(arrowstyle='-|>', color=PURPLE, lw=3, mutation_scale=20, shrinkA=0, shrinkB=0), zorder=8.5)
        note(ax, 'clearance: through the air', tuple(x[22]), (x[22][0] + 2.2, 3.4), PURPLE, zorder=12); e = P(1.6, 3.1) if not slot else P(.75, 3.1); note(ax, 'creepage: along the surface', e, (o[0] + 1.9, -3.5), ORANGE, zorder=12); ax.texts[-1].arrow_patch.set_zorder(12)
        if slot: note(ax, 'slot', P(3.3, 3.2, 0), (18.9, 1.9 + .4), INK, zorder=12)
    return f

# ---------- Miller turn-on ----------
CGS, CGD, VDC, SR = 3e-9, 50e-12, 400., 50e9
@fig('EE463/B12_miller_circuit')
def miller_circuit():
    d = circuit(fontsize=18); X = 7; P = PURPLE; h = switch(d, (X, 7.0), 'mosfet', h=3.4, diode=False); l = switch(d, (X, 2.3), 'mosfet', h=3.4, diode=False); poly(d, h['t'], (X, 9.2)); T(d, X, 9.6, '400 V', color=BLUE); poly(d, h['b'], l['t']); poly(d, l['b'], (X, 0)); poly(d, (X, 4.7), (9.2, 4.7)); dot(d, (X, 4.7)); T(d, X + .4, 7.0, 'turns on', 'left', color=GREEN); T(d, X + .4, 2.3, 'should stay off', 'left', color=RED)
    gx, gy = l['g']; poly(d, (gx, gy), (4.9, gy)); dot(d, (4.9, gy)); two(d, 'R', (4.9, gy), (1.7, gy), '$R_g$', (0, .6)); poly(d, (1.7, gy), (1.0, gy), (1.0, 0), (X, 0)); T(d, .75, 1.0, 'driver\nat 0 V', 'right'); two(d, 'C', (4.9, gy), (4.9, 0), '$C_{gs}$', (-.5, 0), P); dot(d, (4.9, 0), (X, 0))
    poly(d, (4.9, gy), (4.9, 2.6), color=P); two(d, 'C', (4.9, 2.6), (4.9, 4.2), '$C_{gd}$', (-.5, .0), P); poly(d, (4.9, 4.2), (4.9, 4.7), (X, 4.7), color=P); A.arrow(d, (5.45, 4.35), (5.45, 2.5), color=RED); T(d, 5.6, 3.9, '$i$', 'left', color=RED); A.arrow(d, (4.3, gy - .5), (2.4, gy - .5), color=RED); T(d, 9.3, 5.2, '$\\dfrac{dv}{dt}$', 'left', color=BLUE); A.arrow(d, (9.0, 4.95), (9.0, 6.0), color=BLUE); return A.S(d)
def vmiller(t, R, bias=0.): tr = VDC / SR; tau = R * (CGS + CGD); v = R * CGD * SR * (1 - np.exp(-np.clip(t, 0, tr) / tau)); return bias + np.where(t < 0, 0, v * np.exp(-np.maximum(t - tr, 0) / tau))
@fig('EE463/B12_miller_wave')
def miller_wave():
    t = np.linspace(-8, 60, 3000) * 1e-9; f, (a, b) = plt.subplots(2, 1, figsize=(7.6, 5.3), sharex=True, gridspec_kw=dict(hspace=.2, height_ratios=[1, 2.6])); clean(a, b); a.plot(t * 1e9, np.clip(t * SR, 0, VDC), color=BLUE); a.set_ylabel('$v_{DS}$ (V)', color=BLUE); a.set_yticks([0, 400]); a.set_ylim(-20, 470); a.text(7.5, 170, '50 V/ns', color=BLUE)
    for R, c, bias in ((10, RED, 0), (2, ORANGE, 0), (1, GREEN, 0), (10, GREY, -5)): v = vmiller(t, R, bias); b.plot(t * 1e9, v, color=c); print(R, bias, v.max())
    b.axhline(3, color=INK, lw=1.5, ls=(0, (5, 3))); b.text(59.5, 2.85, '$V_{th}$ = 3 V', ha='right', va='top'); [b.text(x, 5.6, n, color=c, ha='center', va='center') for x, n, c in ((20, '10 Ω: 5.8 V', RED), (36, '2 Ω: 3.7 V', ORANGE), (52, '1 Ω: 2.3 V', GREEN))]; b.text(22, -1.35, '10 Ω, off at \u22125 V', color=GREY); b.set_ylim(-5.6, 6.6); b.set_xlim(-8, 60); b.set_ylabel('$v_{GS}$ (V)'); b.set_xlabel('Time (ns)'); return f

@fig('EE463/B12_ground_error')
def ground_error():
    f, (a, b) = plt.subplots(2, 1, figsize=(8, 6.4), gridspec_kw=dict(height_ratios=[1, 1.1], hspace=.08)); clean(b); d = circuit(fontsize=16); A.blk(d, (1.2, 2.6), 2.4, 1.2, 'Sensor'); A.blk(d, (6.0, 2.6), 2.4, 1.2, 'Controller'); A.blk(d, (10.6, 2.6), 2.4, 1.2, 'Power\nstage', RED); arrow(d, (2.4, 2.6), (4.8, 2.6)); T(d, 3.6, 3.05, 'signal')
    poly(d, (1.2, 2.0), (1.2, 0)); poly(d, (6.0, 2), (6, 0)); poly(d, (10.6, 2), (10.6, 0), (6, 0)); poly(d, (1.2, 0), (0, 0)); A.gnd(d, 0, 0); two(d, 'R', (1.2, 0), (3.6, 0), '2 mΩ', (0, -.7), PURPLE); two(d, 'L', (3.6, 0), (6, 0), '1 nH', (0, -.7), PURPLE); A.arrow(d, (9.4, .45), (7.3, .45), color=RED); T(d, 8.3, .95, '5 A pulses', color=RED); dot(d, (1.2, 0), (6, 0)); A.panel(a, d, (-.8, 12.2), (-1.2, 3.8))
    t = np.linspace(0, 1000, 20001); i = 5 * np.interp(t, [0, 200, 210, 600, 610, 1000], [0, 0, 1, 1, 0, 0]); v = 2 * i + 1 * np.gradient(i, t) * 1000; b.plot(t, v, color=RED); b.set_ylim(-640, 640); b.set_xlim(0, 1000); b.set_yticks([-500, 0, 500]); b.set_ylabel('Ground error (mV)'); b.set_xlabel('Time (ns)'); b.text(235, 480, '$L\\,di/dt$ = 500 mV', color=RED, va='center'); note(b, '$R\\,i$ = 10 mV', (400, 12), (400, 210), INK); return f

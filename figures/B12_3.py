"""EE463/09 Snubbers: the switching cell of the lecture (48 V, 6 A, 20 nH, 500 pF) solved in time."""
from kit import *
import A12_lib as A
VD, I0, LS, CP, TF, RL = 48., 6., 20e-9, 500e-12, 10e-9, .25
Z0 = np.sqrt(LS / CP); T0 = 2 * np.pi * np.sqrt(LS * CP)

def cell(tf=TF, Rs=1e9, Cs=1e-15, tend=130e-9, h=4e-12, L=LS, C=CP, R=RL):
    """turn-off of Q1 at t = 0: its channel current falls linearly in tf. v = voltage across Q1 (C and the snubber in parallel).
    Below VD the loop current is the load current; then the diode of Q2 conducts and L rings with C. All arguments may be arrays."""
    tf, Rs, Cs, C = np.broadcast_arrays(*(np.asarray(q, float) for q in (tf, Rs, Cs, C))); n = int(tend / h); v, vs, i = np.zeros(tf.shape), np.zeros(tf.shape), np.full(tf.shape, I0); on = np.zeros(tf.shape, bool); V, IL = np.zeros((n, *tf.shape)), np.zeros((n, *tf.shape)); t = np.arange(n) * h
    for k in range(n):
        V[k], IL[k] = v, i; ch = I0 * np.clip(1 - t[k] / tf, 0, 1); a = 1 / C; g = 1 / Rs                       # snubber branch implicit
        den = 1 + h * a * g + h * g / Cs; v1 = v + h * a * (i - ch); q = g * (v1 - vs) / den; v = v1 - h * a * q; vs = vs + h * q / Cs
        on = on | (v >= VD); i = np.where(on, i + h * (VD - v - R * i) / L, I0)
    return t, V, IL

def twin(w=7.2, h=6.7, r=(1, 1.5)):
    f, ax = plt.subplots(2, 1, figsize=(w, h), sharex=True, gridspec_kw=dict(height_ratios=r, hspace=.16))
    for q in ax: q.spines[['top', 'right']].set_visible(False); q.grid(color=SOFT); q.set_axisbelow(True)
    return f, ax

# ---------- where the inductance is ----------
@fig('EE463/B12_parasitic_sources')
def parasitic_sources():
    f, ax = canvas(8, 6, (-.6, 11.8), (-4.1, 5.4)); o = (0, 0); A.cuboid(ax, 0, 0, -.18, 6.4, 6.0, .18, o, **A.BOARD, zo=1)
    Z = lambda *p: A.iso(*p, o); cop = dict(fc='#e8a25a', top='#f0b878', side='#c98440', lw=1.1)
    A.cuboid(ax, 2.2, 1.0, 0, .7, 2.9, .05, o, **cop, zo=2); A.can(ax, 1.4, 1.2, .35, .75, 1.7, o, hole=0, zo=5); A.cuboid(ax, 1.75, .95, 0, .1, .1, .5, o, lw=1, zo=4)
    for v in (3.75, 4.35, 4.95): A.cuboid(ax, 2.5, v, 0, .13, .13, 1.0, o, lw=1, zo=6 + v / 10)
    A.cuboid(ax, 2.42, 3.45, 1.0, .3, 1.95, 1.75, o, fc='#4a4f59', top='#6a707c', side='#363a42', zo=8); A.cuboid(ax, 2.6, 3.45, 2.75, .1, 1.95, .7, o, zo=7.9)
    x, y = Z(2.57, 4.42, 3.12); from matplotlib.patches import Ellipse
    ax.add_patch(Ellipse((x - .0, y), .34, .4, fc='white', ec=INK, lw=1.2, zorder=9))
    def coil(p, q, n=4):                                                   # small purple coil on a conductor
        p, q = np.array(Z(*p)), np.array(Z(*q)); s = np.linspace(0, 1, 160); u = q - p; m = np.array([-u[1], u[0]]) / np.hypot(*u); c = p + np.outer(s, u) + np.outer(.17 * np.sin(2 * np.pi * n * s), m); ax.plot(c[:, 0], c[:, 1], color=PURPLE, lw=2.6, zorder=12)
    coil((2.55, 1.9, .08), (2.55, 3.35, .08)); coil((2.6, 4.42, .1), (2.6, 4.42, 1.0), 3); coil((2.6, 5.02, .1), (2.6, 5.02, 1.0), 3)
    for t, p, q, ha in (('capacitor: 5–20 nH', Z(1.4, 1.2, 2.0), (-.4, 4.4), 'left'), ('TO-247 legs:\nabout 10 nH', Z(2.6, 5.05, .5), (9.4, 3.2), 'left'), ('track: about 10 nH per cm', Z(2.5, 2.6, .05), (.1, -3.4), 'left')): note(ax, t, p, q, PURPLE, ha=ha, zorder=13); ax.texts[-1].arrow_patch.set_zorder(13)
    return f

def rect_loop(W, H, a):
    d = np.hypot(W, H); return 4e-7 * (-2 * (W + H) + 2 * d - H * np.log((H + d) / W) - W * np.log((W + d) / H) + H * np.log(2 * H / a) + W * np.log(2 * W / a))
@fig('EE463/B12_loop_area')
def loop_area():
    l, s, w, d = 30e-3, 20e-3, 5e-3, .2e-3; La, Lb = rect_loop(l, s, w / 4), 4e-7 * np.pi * d * l / w; print('loop', La * 1e9, 'plane', Lb * 1e9)
    f, ax = canvas(8, 6.4, (-.4, 13.4), (-6.0, 4.6)); cop = dict(fc='#e8a25a', top='#f0b878', side='#c98440', lw=1.1)
    def arrow(p, q, o, c=RED): ax.annotate('', A.iso(*q, o), A.iso(*p, o), arrowprops=dict(arrowstyle='-|>', color=c, lw=3, mutation_scale=20, shrinkA=0, shrinkB=0), zorder=9)
    o = (0, 0); A.cuboid(ax, 0, 0, -.25, 3.9, 3.3, .25, o, **A.BOARD, zo=1)
    ax.add_patch(Polygon([A.iso(*p, .06, o) for p in ((.3, .9), (3.4, .9), (3.4, 2.5), (.3, 2.5))], fc=RED, alpha=.2, ec='none', zorder=2.5))
    for v in (.4, 2.4): A.cuboid(ax, .3, v, 0, 3.3, .5, .06, o, **cop, zo=2 if v < 1 else 3)
    A.cuboid(ax, 3.1, .9, 0, .5, 1.5, .06, o, **cop, zo=2.8); arrow((.5, .65, .1), (2.9, .65, .1), o); arrow((2.9, 2.65, .1), (.5, 2.65, .1), o); ax.text(*A.iso(1.7, 1.65, .06, o), 'loop area', color=RED, ha='center', va='center', zorder=10, fontsize=15)
    o = (6.9, 0); A.cuboid(ax, 0, 0, -.8, 3.9, 3.3, .1, o, **cop, zo=1); A.cuboid(ax, 0, 0, -.7, 3.9, 3.3, .7, o, **A.BOARD, zo=1.5); A.cuboid(ax, .3, 1.4, 0, 3.3, .5, .06, o, **cop, zo=3); arrow((.5, 1.65, .1), (3.3, 1.65, .1), o)
    p, q = A.iso(3.9, 3.3, -.75, o), A.iso(1.0, 3.3, -.75, o); ax.annotate('', (q[0], q[1] - .35), (p[0], p[1] - .35), arrowprops=dict(arrowstyle='-|>', color=BLUE, lw=3, mutation_scale=20), zorder=9); ax.text(p[0] - .55, p[1] - 2.1, 'returns in\nthe plane', color=BLUE, ha='left', va='center', fontsize=15)
    for x, n, L in ((2.7, 'Side by side, 20 mm', La), (10.0, 'Plane 0.2 mm below', Lb)): ax.text(x, -4.3, n, ha='center', va='center', fontweight='bold'); ax.text(x, -5.35, f'{L * 1e9:.0f} nH' if L > 5e-9 else f'{L * 1e9:.1f} nH', color=RED if L > 5e-9 else GREEN, ha='center', va='center', fontsize=24, fontweight='bold')
    return f

# ---------- the spike ----------
@fig('EE463/B12_spike_estimate')
def spike_estimate():
    t, v, i = cell(tend=75e-9); n = t * 1e9; f, (a, b) = twin(); print('Z0', Z0, 'f0', 1 / T0 / 1e6, 'peak', v.max(), 'at', n[np.argmax(v)], 'reach VD', n[np.argmax(v >= VD)], 'rest', I0 * (1 - n[np.argmax(v >= VD)] / 10))
    ch = I0 * np.clip(1 - t / TF, 0, 1); pre = np.linspace(-15, 0, 5); a.plot(np.r_[pre, n], np.r_[pre * 0 + I0, ch], color=RED); a.set_ylabel('$i$ in Q1 (A)', color=RED); a.set_ylim(-.4, 7.4); a.annotate('$-\\,6$ A in 10 ns', (5, 3), (17, 4.6), color=RED, va='center', arrowprops=dict(arrowstyle='-', color=RED, lw=1.1))
    b.plot([-15, 0, 0, 10, 10, 75], [0, 0, 60, 60, 48, 48], color=GREY, ls=(0, (5, 3)), lw=2.2); b.plot(np.r_[pre, n], np.r_[pre * 0, v], color=BLUE); b.set_ylabel('$v$ across Q1 (V)', color=BLUE); b.set_xlabel('Time (ns)'); b.set_xlim(-15, 75); b.set_ylim(-4, 98); b.set_yticks([0, 24, 48, 60, 84])
    b.annotate('estimate: 48 + 12 V', (2, 60), (-14.6, 73), color=GREY, va='center', fontsize=15, arrowprops=dict(arrowstyle='-', color=GREY, lw=1.1)); m = np.argmax(v); b.annotate(f'real: {v.max():.0f} V', (n[m], v[m]), (n[m] + 8, 91), color=BLUE, va='center', arrowprops=dict(arrowstyle='-', color=BLUE, lw=1.1)); return f

@fig('EE463/B12_energy_swap')
def energy_swap():
    """free oscillation without loss from i = 6 A, dv = 0"""
    w = 1 / np.sqrt(LS * CP); t = np.linspace(0, 25e-9, 800); n = t * 1e9; i, v = I0 * np.cos(w * t), I0 * Z0 * np.sin(w * t); f, (a, b) = twin(r=(1.25, 1)); a2 = a.twinx(); a2.spines[['top']].set_visible(False)
    a.plot(n, i, color=RED); a2.plot(n, v, color=BLUE); a.set_ylim(-7.4, 7.4); a2.set_ylim(-7.4 * Z0, 7.4 * Z0); a.set_ylabel('$i$ in $L_s$ (A)', color=RED); a2.set_ylabel('$\\Delta V$ on $C_p$ (V)', color=BLUE); a2.set_yticks([-38, 0, 38]); a.set_yticks([-6, 0, 6])
    EL, EC = .5 * LS * i ** 2 * 1e6, .5 * CP * v ** 2 * 1e6; b.fill_between(n, 0, EL, color=RED, alpha=.35, lw=0); b.fill_between(n, EL, EL + EC, color=BLUE, alpha=.35, lw=0); b.plot(n, EL + EC, color=INK, lw=1.8); print('E', max(EL), max(EC), 'dV', I0 * Z0)
    b.set_ylim(0, .46); b.set_ylabel('Energy (µJ)'); b.set_xlabel('Time (ns)'); b.set_xlim(0, 25); b.text(.35, .06, 'in $L_s$', color=RED); b.text(5, .2, 'in $C_p$', color=BLUE, ha='center'); b.text(25, .375, '0.36 µJ, constant', ha='right', va='bottom')
    for q in (a, b): q.axvline(5, color=GREY, lw=1.2, ls=(0, (4, 4)))
    a.text(4.7, -4.6, '$T_0/4$ = 5 ns', color=GREY, ha='right'); return f

@fig('EE463/B12_overshoot_tf')
def overshoot_tf():
    tf = np.linspace(1, 120, 160) * 1e-9; _, v, _ = cell(tf=tf, tend=160e-9, h=5e-12); dv = v.max(0) - VD; f, ax = plot(7.2, 6.5, 'Fall time $t_f$ (ns)', 'Overshoot $\\Delta V$ (V)'); n = tf * 1e9
    ax.plot(n, LS * I0 / tf, color=ORANGE, ls=(0, (6, 4)), lw=2.2); ax.axhline(I0 * Z0, color=PURPLE, ls=(0, (6, 4)), lw=2.2); ax.plot(n, dv, color=BLUE, lw=3); ax.set_xlim(0, 120); ax.set_ylim(0, 48)
    for q in (5, 10, 20, 40, 60, 100): print('tf', q, 'dv', np.interp(q, n, dv), 'est', 120 / q)
    ax.plot(10, np.interp(10, n, dv), 'o', color=BLUE, ms=10); ax.annotate(f'project: {np.interp(10, n, dv):.0f} V', (10, np.interp(10, n, dv)), (14, 2), textcoords='offset points', color=BLUE, va='bottom') if 0 else note(ax, f'project: {np.interp(10, n, dv):.0f} V', (10, np.interp(10, n, dv)), (30, 31), BLUE)
    ax.text(119, I0 * Z0 + .8, '$I\\,Z_0$ = 38 V', color=PURPLE, ha='right', va='bottom'); note(ax, '$L_s I/t_f$', (7, 120 / 7), (4.5, 5), ORANGE) if 0 else ax.text(3.2, 43, '$L_s I/t_f$', color=ORANGE, ha='left') ; note(ax, 'solved circuit', (50, np.interp(50, n, dv)), (66, 17), BLUE); return f

# ---------- the snubber ----------
@fig('EE463/B12_measure_f')
def measure_f():
    f, ax = twin(r=(1, 1)); ph = np.linspace(0, 1, 5)
    for a, C, c, n in zip(ax, (CP, CP + 1.5e-9), (BLUE, PURPLE), ('board alone', 'with $C_{test}$ = 1.5 nF')):
        t, v, _ = cell(C=C, tend=130e-9); k = [q for q in range(1, len(v) - 1) if v[q] >= v[q - 1] and v[q] > v[q + 1] and v[q] > VD + 1]; T = (t[k[2]] - t[k[0]]) / 2 * 1e9; print(n, 'T', T, 'f', 1e3 / T)
        a.plot(t * 1e9, v, color=c); a.set_ylim(-4, 100); a.set_yticks([0, 48, 96]); a.set_ylabel('$v$ (V)'); x0, x1 = t[k[0]] * 1e9, t[k[1]] * 1e9; [a.plot([x, x], [v[q], 95], color=GREY, lw=1.1, ls=(0, (3, 3))) for x, q in ((x0, k[0]), (x1, k[1]))]; a.annotate('', (x1, 93), (x0, 93), arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=1.2, mutation_scale=12, shrinkA=0, shrinkB=0)); a.text(x1 + 3, 92, f'{T:.0f} ns: $f_{1 if C == CP else 2}$ = {1e3 / T:.0f} MHz', va='center'); a.text(129, 8, n, color=c, ha='right', fontweight='bold')
    ax[1].set_xlim(0, 130); ax[1].set_xlabel('Time (ns)'); return f

@fig('EE463/B12_peak_rs')
def peak_rs():
    r = np.logspace(-1.3, 1.5, 90); f, ax = plot(7.2, 6.5, '$R_s\\,/\\,Z_0$', 'Peak voltage across Q1 (V)'); ax.set_xscale('log'); ax.set_xticks([.1, .3, 1, 3, 10, 30], ['0.1', '0.3', '1', '3', '10', '30'])
    for m, c in ((1, GREY), (2, ORANGE), (4, BLUE), (10, GREEN)):
        _, v, _ = cell(Rs=r * Z0, Cs=np.full_like(r, m * CP), tend=90e-9, h=5e-12); p = v.max(0); ax.plot(r, p, color=c); k = np.argmin(p); print('Cs/Cp', m, 'best', r[k], p[k], 'at 1:', np.interp(1, r, p)); ax.text(.055, p[0] + .5, f'$C_s$ = {m} $C_p$', color=c, va='bottom')
    ax.axvline(1, color=INK, lw=1.2, ls=(0, (4, 4)), zorder=1); ax.axhline(48, color=GREY, lw=1.2, ls=(0, (4, 4)), zorder=1); ax.text(.055, 48.6, '$V_{dc}$', color=GREY); ax.set_xlim(.05, 31); ax.set_ylim(46, 86); return f

@fig('EE463/B12_damping_rs')
def damping_rs():
    f, axs = plt.subplots(3, 1, figsize=(7.2, 6.9), sharex=True, gridspec_kw=dict(hspace=.22))
    for a, k, c, n in zip(axs, (.15, 1, 8), (GREY, BLUE, GREY), ('$R_s = 0.15\\,Z_0$: $C_s$ only adds to $C_p$', '$R_s = Z_0$: damped', '$R_s = 8\\,Z_0$: almost not connected')):
        t, v, _ = cell(Rs=k * Z0, Cs=2e-9); a.plot(t * 1e9, v, color=c, lw=3 if k == 1 else 2.4); a.spines[['top', 'right']].set_visible(False); a.grid(color=SOFT); a.set_axisbelow(True); a.set_ylim(0, 100); a.set_yticks([0, 48, 96]); a.text(129, 8, n, ha='right', color=c if k == 1 else INK); print(k, 'peak', v.max())
    axs[1].set_ylabel('$v$ across Q1 (V)'); axs[2].set_xlabel('Time (ns)'); axs[2].set_xlim(0, 130); return f

@fig('EE463/B12_snubber_loss')
def snubber_loss():
    C, V = 2e-9, 48; t = np.linspace(0, 60, 1500); f, ax = plot(7.2, 6.2, 'Time (ns)', 'Power in $R_s$ (W)')
    for R, c in ((3.3, RED), (6.8, BLUE), (15, GREEN)): p = V * V / R * np.exp(-2 * t * 1e-9 / (R * C)); ax.plot(t, p, color=c); ax.fill_between(t, p, color=c, alpha=.13, lw=0); print(R, 'E', np.trapezoid(p, t) * 1e-3 if hasattr(np, 'trapezoid') else np.trapz(p, t) * 1e-3, 'uJ')
    ax.text(3.2, 520, '3.3 Ω', color=RED); ax.text(7, 165, '6.8 Ω', color=BLUE) if 0 else note(ax, '6.8 Ω', (4, V * V / 6.8 * np.exp(-8 / 13.6)), (10, 300), BLUE); note(ax, '15 Ω', (22, V * V / 15 * np.exp(-44 / 30)), (27, 120), GREEN); ax.text(59, 430, 'equal areas:\n$\\frac{1}{2}\\,C_sV^2$ = 2.3 µJ', ha='right', va='center', fontsize=20); ax.set_xlim(0, 60); ax.set_ylim(0, 720); return f

# ---------- RCD ----------
@fig('EE463/B12_rcd_design')
def rcd_design():
    """400 V, 20 A, tf = 0.2 us, C = I tf/(2V) = 5 nF"""
    V, I, tf = 400., 20., .2e-6; C = I * tf / 2 / V; t = np.linspace(-.05, .3, 3000) * 1e-6; i = I * np.clip(1 - t / tf, 0, 1); i[t < 0] = I; vh = np.where(t > 0, V, 0.); vs = V * np.clip(t / tf, 0, 1) ** 2; n = t * 1e6; f, axs = plt.subplots(3, 1, figsize=(7.2, 7.1), sharex=True, gridspec_kw=dict(hspace=.2)); tr = lambda y: np.sum((y[1:] + y[:-1]) / 2 * np.diff(t)) * 1e6
    print('C', C, 'E hard', tr(vh * i), 'E snub', tr(vs * i), 'R', .5 * C * V * V * 1e6)
    for q in axs: q.spines[['top', 'right']].set_visible(False); q.grid(color=SOFT); q.set_axisbelow(True)
    a, b, c = axs; a.plot(n, i, color=RED); a.plot(n, np.where((t > 0) & (t < tf), I - i, 0), color=GREEN); a.set_ylabel('Current (A)'); a.set_ylim(0, 25); a.text(.03, 20.5, '$i_Q$', color=RED); a.text(.205, 14, 'into $C$', color=GREEN)
    b.plot(n, vh, color=GREY, ls=(0, (5, 3))); b.plot(n, vs, color=BLUE); b.set_ylabel('$v_Q$ (V)'); b.set_ylim(0, 480); b.text(.012, 300, 'without', color=GREY); b.text(.15, 130, 'with snubber', color=BLUE)
    c.fill_between(n, vh * i / 1e3, color=GREY, alpha=.35, lw=0); c.plot(n, vh * i / 1e3, color=GREY); c.fill_between(n, vs * i / 1e3, color=ORANGE, alpha=.6, lw=0); c.plot(n, vs * i / 1e3, color=ORANGE); c.set_ylabel('$p$ in Q (kW)'); c.set_ylim(0, 9.4); c.text(.085, 6.2, '800 µJ', color=INK); c.annotate('133 µJ', (.15, .8), (.215, 3.6), color=ORANGE, arrowprops=dict(arrowstyle='-', color=ORANGE, lw=1.1)); c.set_xlabel('Time (µs)'); c.set_xlim(-.05, .3); f.align_ylabels(); return f

@fig('EE463/B12_clamp')
def clamp():
    Vin, Vro, Vsn, L, I = 48, 40, 100, 1e-6, 5; ts = L * I / (Vsn - Vro) * 1e9; print('ts', ts, 'P', .5 * L * I * I * 1e5 * Vsn / (Vsn - Vro)); f, (a, b) = twin(r=(1.5, 1)); a.plot([-60, 0, 0, ts, ts, 260], [0, 0, Vin + Vsn, Vin + Vsn, Vin + Vro, Vin + Vro], color=BLUE); a.set_ylim(0, 172); a.set_ylabel('$v_{DS}$ (V)', color=BLUE); a.set_yticks([0, 48, 88, 148])
    b.plot([-60, 0], [I - .35, I], color=RED); b.plot([0, ts, 260], [I, 0, 0], color=RED); b.fill_between([0, ts], [I, 0], color=RED, alpha=.2, lw=0); b.set_ylim(0, 6.6); b.set_ylabel('$i$ in $L_{lk}$ (A)', color=RED); b.set_xlabel('Time (ns)'); b.set_xlim(-60, 260)
    for y in (48, 88): a.plot([-60, 260], [y, y], color=GREY, lw=1.1, ls=(0, (4, 4)), zorder=0)
    a.text(ts + 8, 146, '$V_{in}+V_{sn}$', color=BLUE, va='center'); a.text(255, 92, '$V_{in}+V_{ro}$', color=BLUE, ha='right', va='bottom'); a.text(255, 43, '$V_{in}$', color=GREY, ha='right', va='top'); b.text(ts + 8, 2.2, 'into the clamp: 83 ns', color=RED, va='center'); [q.axvline(ts, color=GREY, lw=1.1, ls=(0, (3, 4)), zorder=0) for q in (a, b)]
    a.annotate('', (200, 148), (200, 88), arrowprops=dict(arrowstyle='<|-|>', color=PURPLE, lw=1.4, mutation_scale=13, shrinkA=0, shrinkB=0)); a.text(206, 120, 'on $L_{lk}$: 60 V', color=PURPLE, va='center', ha='left', fontsize=13) if 0 else a.text(194, 118, '$V_{sn}-V_{ro}$', color=PURPLE, va='center', ha='right'); return f

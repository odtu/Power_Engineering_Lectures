"""EE462/03: dc motors, torque, speed equation, dynamics, data sheet"""
from B08_h import *
from matplotlib.patches import Ellipse
VT, RA, LA, K = 220., .1, 5e-3, 2.        # drive of slide "Field Current Control": 220 V, 0.1 ohm, 5 mH, K_a Phi = 2 V s

def rotor(ax, x0, x1, y, r, sq=.3, wires=5):
    cylinder(ax, x0, x1, y, r, sq)
    for q in np.linspace(-.72, .72, wires): ax.plot([x0 + r * sq * np.sqrt(1 - q * q), x1], [y + q * r] * 2, color=ORANGE, lw=4, zorder=2.25)
    ax.add_patch(Ellipse((x1, y), 2 * r * sq, 2 * r, fc=STEEL_TOP, ec=INK, lw=1.6, zorder=2.6)); cylinder(ax, x1, x1 + .9, y, .16, .3, z=3)
@fig('EE462/B08_torque_ways')
def torque_ways():
    f, ax = canvas(8.6, 6.6, (-.6, 10), (-.2, 7.9)); y, r = 3.6, 1.9; rotor(ax, 1.6, 7, y, r)
    for x in (2.8, 4.4, 6.0): ax.annotate('', (x, y + r + .05), (x, y + r + 1.25), arrowprops=dict(arrowstyle='-|>', color=BLUE, lw=2.6, mutation_scale=18, shrinkA=0, shrinkB=0), zorder=4)
    tx(ax, 6.75, y + r + .85, '$B$', BLUE, fontsize=22); vec(ax, (2.6, y), (4.6, y), '$I$', '#a85a00', off=(-14, 13)); ax.texts[-1].set_zorder(6)
    ax.annotate('', (5.6, y + 1.5), (5.6, y + .05), arrowprops=dict(arrowstyle='-|>', color=RED, lw=3, mutation_scale=22, shrinkA=0, shrinkB=0), zorder=6); tx(ax, 5.95, y + 1.2, '$F$', RED, fontsize=22, zorder=6); ax.annotate('', (7, y + r), (7, y), arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=1.8, mutation_scale=14, shrinkA=0, shrinkB=0), zorder=5); tx(ax, 6.75, y + 1.0, '$r$', zorder=6, fontsize=22)
    dim(ax, 1.6, 7, .95, ''); tx(ax, 4.3, .5, '$l$', fontsize=22); return f

@fig('EE462/B08_same_torque')
def same_torque():
    f, ax = canvas(8.6, 6.2, (0, 11), (-.3, 7.6)); rotor(ax, .9, 7.3, 5.6, 1.0, wires=3); rotor(ax, .9, 3.4, 1.9, 1.6, wires=5)
    tx(ax, 9.95, 5.9, 'long, thin', fontweight='bold'); tx(ax, 9.95, 5.2, '$r=50$ mm\n$l=160$ mm', va='top'); tx(ax, 7.2, 2.6, 'short, thick', fontweight='bold'); tx(ax, 7.2, 1.95, '$r=80$ mm\n$l=62.5$ mm', va='top'); tx(ax, 9.95, 1.8, '25 N·m', RED, fontsize=20) if False else None; tx(ax, 4.0, 7.15, 'same volume, same torque: 25 N·m', RED); return f

@fig('EE462/B08_ea_curves')
def ea_curves():
    f, (a, b) = plt.subplots(2, 1, figsize=(7.2, 7.2), gridspec_kw=dict(hspace=.42)); w = np.linspace(0, 120, 10); a.plot(w, 2 * w, color=BLUE); a.plot(w, 1.4 * w, color=RED); style(a, 'Speed $\\omega_m$ (rad/s)', '$E_a$ (V)'); a.set_xlim(0, 125); a.set_ylim(0, 260); tx(a, 78, 196, 'rated flux', BLUE, ha='right'); tx(a, 93, 98, '70 % flux', RED, ha='left')
    from scipy.interpolate import PchipInterpolator as P; i = np.linspace(0, 16, 300); g = P([0, 2, 4, 6, 8, 11, 14, 16], [8, 52, 97, 137, 171, 208, 229, 238]); b.plot(i, g(i), color=INK); b.plot([0, 9.3], [8, 8 + 22.3 * 9.3], color=GREY, lw=1.5, ls=DASH); b.plot(11, 208, 'o', color=BLUE, ms=10, zorder=5); style(b, 'Field current $I_f$ (A)', '$E_a$ (V)'); b.set_xlim(0, 16); b.set_ylim(0, 270); tx(b, 11.2, 183, 'rated point', BLUE, ha='left'); tx(b, 12.2, 252, 'saturation'); note(b, 'residual flux', (0, 8), (2.9, 16)); tx(b, 6, 40 + 30, 'at 104 rad/s', ha='left', fontsize=15); return f

@fig('EE462/B08_ka')
def ka():
    f, (a, b) = plt.subplots(2, 1, figsize=(7.4, 6.8), gridspec_kw=dict(hspace=.12, height_ratios=[1.1, 1]), sharex=True); a.set_xlim(-.1, 2.12); a.set_ylim(-.6, 2.9); a.axis('off')
    for k, (n, c) in enumerate((('N', '#f4c6cd'), ('S', '#c6d6f0'))): a.add_patch(Polygon([(k + .15, 1.45), (k + .85, 1.45), (k + .85, 1.75), (k + .7, 1.75), (k + .7, 2.5), (k + .3, 2.5), (k + .3, 1.75), (k + .15, 1.75)], fc=c, ec=INK, lw=1.6)); tx(a, k + .5, 2.1, n, fontweight='bold')
    a.add_patch(Rectangle((-.02, 2.5), 2.04, .3, fc=STEEL, ec=INK, lw=1.4)); a.add_patch(Rectangle((-.02, .1), 2.04, 1.0, fc=STEEL, ec=INK, lw=1.4)); X = np.arange(.05, 2, .1)
    for x in X: a.add_patch(Ellipse((x, .96), .06, .2, fc=ORANGE, ec=INK, lw=1)); tx(a, x, .95, '•' if x < 1 else '×', 'white', fontsize=11)
    a.annotate('', (1.32, .52), (.82, .52), arrowprops=dict(arrowstyle='-|>', color=GREEN, lw=2.6, mutation_scale=18)); tx(a, 1.07, .28, '$v=\\omega_m r$', GREEN); tx(a, 2.0, .45, 'armature', ha='right', fontsize=14); a.annotate('', (1, -.3), (0, -.3), arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=1.3, mutation_scale=13, shrinkA=0, shrinkB=0)); tx(a, .5, -.52, 'pole pitch $2\\pi r/p$', fontsize=16)
    x = np.linspace(0, 2, 2000); q = x % 1; B = np.clip(np.minimum((q - .06) / .12, (.94 - q) / .12), 0, 1) * np.where(x < 1, 1, -1) * .85; b.plot(x, B, color=BLUE); b.fill_between(x, 0, np.where(x < 1, B, 0), color=BLUE, alpha=.18, lw=0); av = np.mean(B[x < 1]); print('mean', av); b.plot([0, 1], [av, av], color=RED, ls=DASH, lw=2); b.plot([-.02, 2.05], [0, 0], color=INK, lw=1.2); b.spines[:].set_visible(False); b.set_yticks([]); b.set_xticks([]); tx(b, 1.05, .82, '$B(x)$', BLUE, ha='left'); tx(b, 1.05, av - .12, '$B_{av}$', RED, ha='left'); tx(b, .5, .3, 'area $\\times\\, l=\\Phi_{pp}$', BLUE); b.set_ylim(-1.05, 1.1); return f

@fig('EE462/B08_motor_generator')
def motor_generator():
    f, axs = plt.subplots(2, 1, figsize=(7.4, 7.2), gridspec_kw=dict(hspace=.1))
    for a, (t, v, e, i, s, c) in zip(axs, (('Motor', '220 V', '210 V', '+100 A', '$V_t>E_a$', RED), ('Generator', '220 V', '230 V', '\u2212100 A', '$V_t<E_a$', BLUE))):
        a.set_xlim(-2.6, 10.4); a.set_ylim(-.3, 5.6); a.set_aspect('equal'); a.axis('off'); m = t == 'Motor'; a.plot([0, 0], [.4, 3.8], 'o', mfc='white', mec=INK, ms=9, mew=2, zorder=5); wire(a, (.1, 3.8), (1.6, 3.8)); res(a, (1.6, 3.8), (4, 3.8)); wire(a, (4, 3.8), (6, 3.8), (6, 3)); wire(a, (6, 1.2), (6, .4), (.1, .4)); src(a, 6, 2.1, .9, 'M' if m else 'G'); tx(a, 2.8, 4.45, '0.1 Ω', fontsize=15)
        tx(a, -.25, 2.1, '$V_t$\n' + v, BLUE); tx(a, 7.2, 2.1, '$E_a$ = ' + e, BLUE, ha='left'); q = (.35, 1.45) if m else (1.45, .35); a.annotate('', (q[1], 4.3), (q[0], 4.3), arrowprops=dict(arrowstyle='-|>', color=RED, lw=2.4, mutation_scale=18)); tx(a, .8, 4.9, '$I_a$ = ' + i, RED); tx(a, 3, 2.3, t, c, fontweight='bold', fontsize=21); tx(a, 3, 1.4, s, c, fontsize=19)
    return f

@fig('EE462/B08_torque_current')
def torque_current():
    i = np.linspace(0, 3, 300); f, ax = plot(7.4, 6, 'Armature current / rated', 'Torque / rated'); ax.plot(i, i, color=GREY, lw=1.8, ls=DASH); real = np.interp(i, [0, 1], [0, 1]); from scipy.interpolate import PchipInterpolator as P; real = np.where(i < 1, i, P([.9, 1, 1.4, 1.85, 2.2, 3], [.9, 1, 1.32, 1.6, 1.8, 2.12])(np.clip(i, .9, 3))); ph = np.tanh(1.05 * i) / np.tanh(1.05); ax.lines[0].set_label('constant flux'); ax.plot(i, i * ph, color=RED, label='series motor'); ax.plot(i, real, color=BLUE, label='with armature reaction'); ax.plot(1, 1, 'o', color=INK, ms=10, zorder=5); ax.set_xlim(0, 3); ax.set_ylim(0, 3.9); ax.legend(frameon=False, loc='upper left'); return f

def sim(v, J, TL, i0=0., w0=0., ph=lambda t: 1., T=1., h=1e-4, lim=None):
    n = int(T / h); o = np.zeros((n, 3)); i, w = i0, w0
    for k in range(n):
        t = k * h; o[k] = t, i, w; Kp = K * ph(t); u = v(t) if lim is None else np.clip(Kp * w + RA * lim + 20 * (lim - i) * RA, 0, VT); i += h * (u - RA * i - Kp * w) / LA; te = Kp * i; w += h * (te - (TL if w > 0 or te > TL else te)) / J
    return o
@fig('EE462/B08_dc_start')
def dc_start():
    a, b = sim(lambda t: VT, 5, 100, T=2), sim(None, 5, 100, T=2, lim=200); f, (p, q) = plt.subplots(2, 1, figsize=(7.4, 7), sharex=True, gridspec_kw=dict(hspace=.18)); print('peak', a[:, 1].max(), a[np.argmax(a[:, 1]), 0], 'final', a[-1], b[-1], 't90', b[np.argmax(b[:, 2] > 100), 0], a[np.argmax(a[:, 2] > 100), 0])
    p.plot(a[:, 0], a[:, 1], color=RED); p.plot(b[:, 0], b[:, 1], color=BLUE); q.plot(a[:, 0], a[:, 2], color=RED); q.plot(b[:, 0], b[:, 2], color=BLUE); style(p, '', '$I_a$ (A)'); style(q, 'Time (s)', '$\\omega_m$ (rad/s)'); p.axhline(100, color=INK, lw=1.4, ls=DASH); tx(p, 1.98, 150 + 25, 'rated 100 A' if False else '', ha='right'); tx(p, .33, 1050, 'full voltage at once', RED, ha='left'); tx(p, 1.0, 330, 'current limited to 200 A', BLUE); p.set_xlim(0, 2); p.set_ylim(-250, 1500); q.set_ylim(0, 135); return f

@fig('EE462/B08_speed_line')
def speed_line():
    T = np.linspace(0, 420, 10); f, ax = plot(7.4, 6, 'Torque (N·m)', 'Speed $\\omega_m$ (rad/s)'); ax.plot(T, VT / K - RA * T / K ** 2, color=BLUE); ax.axhline(110, color=GREY, lw=1.3, ls=DASH); ax.plot(200, 105, 'o', color=INK, ms=10, zorder=5); ax.set_xlim(0, 420); ax.set_ylim(80, 116); tx(ax, 12, 112.3, '$V_t/(K_a\\Phi_{pp})$ = 110 rad/s', BLUE, ha='left'); ax.annotate('', (200, 105.2), (200, 110), arrowprops=dict(arrowstyle='<|-|>', color=RED, lw=2, mutation_scale=14, shrinkA=0, shrinkB=0)); tx(ax, 212, 107.6, '$\\dfrac{R_a}{(K_a\\Phi_{pp})^2}\\,T$ = 5 rad/s', RED, ha='left', fontsize=15); note(ax, 'rated: 200 N·m, 100 A', (200, 105), (150, 94)); return f

@fig('EE462/B08_speed_voltage')
def speed_voltage():
    v = np.linspace(0, 220, 200); f, ax = plot(7.4, 6, 'Armature voltage $V_t$ (V)', 'Speed $\\omega_m$ (rad/s)'); ax.plot(v, v / 2, color=BLUE); ax.plot(v[v >= 10], (v[v >= 10] - 10) / 2, color=RED); ax.plot([0, 10], [0, 0], color=RED); ax.set_xlim(0, 225); ax.set_ylim(-2, 118); tx(ax, 118, 78, 'no load', BLUE, ha='right'); tx(ax, 140, 52, 'rated load', RED, ha='left'); note(ax, '$R_aI_a$ = 10 V: standstill', (10, 0), (100, 12), RED); return f

@fig('EE462/B08_field_step')
def field_step():
    g = lambda t: 1 if t < .5 else .8 + .2 * np.exp(-(t - .5)); o = sim(lambda t: VT, 5, 150, 75, (VT - 7.5) / K, g, T=6); f, axs = plt.subplots(3, 1, figsize=(7.4, 7.4), sharex=True, gridspec_kw=dict(hspace=.22)); print('I', o[0], o[-1], o[:, 1].max()); t = o[:, 0]
    for a, y, c, s, l in zip(axs, (100 * np.array([g(x) for x in t]), o[:, 1], o[:, 2]), (PURPLE, RED, GREEN), ('Flux (%)', '$I_a$ (A)', '$\\omega_m$ (rad/s)'), ((70, 105), (60, 145), (100, 135))): a.plot(t, y, color=c); style(a, '', s, c); a.set_ylim(*l)
    axs[2].set_xlabel('Time (s)'); axs[2].set_xlim(0, 6); note(axs[1], 'first the current rises', (.95, o[np.searchsorted(t, .95), 1]), (2.9, 134)); note(axs[2], 'then the speed', (2.0, o[np.searchsorted(t, 2.0), 2]), (3.2, 111)); return f

@fig('EE462/B08_regions')
def regions():
    w = np.linspace(0, 2, 400); f, axs = plt.subplots(3, 1, figsize=(7.2, 7.2), sharex=True, gridspec_kw=dict(hspace=.3))
    for a, y, c, s in zip(axs, (np.minimum(w, 1), np.minimum(1, 1 / np.maximum(w, 1e-3)), np.ones_like(w)), (BLUE, PURPLE, RED), ('$E_a=K_a\\Phi_{pp}\\,\\omega_m$', '$\\Phi_{pp}$', '$I_a$')): a.axvspan(0, 1, color=GREY, alpha=.07, lw=0); a.plot(w, y, color=c, lw=3.2); style(a, '', '', grid=False); a.set_yticks([]); a.set_ylim(0, 1.25); a.set_xlim(0, 2.05); tx(a, 2.0, .22, s, c, ha='right', fontsize=20); a.axvline(1, color=GREY, lw=1.3, ls=DASH)
    tx(axs[0], .5, 1.13, 'voltage control'); tx(axs[0], 1.5, 1.13, 'field control'); axs[2].set_xticks([0, 1]); axs[2].set_xticklabels(['0', '$\\omega_{base}$'], fontsize=20); axs[2].set_xlabel('Speed'); return f

@fig('EE462/B08_dc_blocks')
def dc_blocks():
    f, ax = canvas(12.4, 4.4, (0, 15.4), (0, 5.4)); y = 3.4
    for x in (1.7, 8.6): ax.add_patch(Circle((x, y), .3, fc='white', ec=INK, lw=2, zorder=4))
    wire(ax, (.2, y), (1.4, y), head=True); wire(ax, (2, y), (2.9, y), head=True); box(ax, 2.9, y - .75, 2.1, 1.5, '$\\dfrac{1}{L_as+R_a}$', fontsize=20); wire(ax, (5, y), (6.1, y), head=True); box(ax, 6.1, y - .5, 1.1, 1.0, '$K$', fontsize=20); wire(ax, (7.2, y), (8.3, y), head=True); wire(ax, (8.9, y), (9.9, y), head=True); box(ax, 9.9, y - .75, 1.6, 1.5, '$\\dfrac{1}{Js}$', fontsize=20); wire(ax, (11.5, y), (14.6, y), head=True); ax.plot(12.8, y, 'o', color=INK, ms=7); wire(ax, (8.6, 5.1), (8.6, y + .3), head=True); wire(ax, (12.8, y), (12.8, .8), (7.2, .8), head=True); box(ax, 6.1, .3, 1.1, 1.0, '$K$', fontsize=20); wire(ax, (6.1, .8), (1.7, .8), (1.7, y - .3), head=True)
    for x, yy, s, c in ((.6, y + .4, '$V_t$', BLUE), (5.55, y + .4, '$I_a$', RED), (7.7, y + .4, '$T$', INK), (14.1, y + .4, '$\\omega_m$', GREEN), (9.15, 4.85, '$T_L$', INK), (2.2, 1.7, '$E_a$', BLUE), (1.3, y + .5, '+', INK), (1.35, y - .55, '\u2212', INK), (8.2, y - .4, '+', INK), (8.95, y + .5, '\u2212', INK)): tx(ax, x, yy, s, c, fontsize=20)
    tx(ax, 3.95, 1.25, 'back emf: feedback inside the motor', GREY, fontsize=14) if False else None; tx(ax, 3.95, 4.55, 'electrical', GREY, fontsize=15); tx(ax, 10.7, 4.55, 'mechanical', GREY, fontsize=15); return f

@fig('EE462/B08_dc_step')
def dc_step():
    f, (a, b) = plt.subplots(2, 1, figsize=(7.4, 7), sharex=True, gridspec_kw=dict(hspace=.18))
    for J, c in ((1, RED), (5, BLUE), (20, GREEN)):
        o = sim(lambda t: 20, J, 0, T=1.2); tm = J * RA / K ** 2; print(J, 'tm', tm, 'zeta', .5 * np.sqrt(tm / .05), 'wn', 1 / np.sqrt(tm * .05), 'overshoot', o[:, 2].max() / 10, 'imax', o[:, 1].max()); a.plot(o[:, 0], o[:, 2], color=c, label=f'$J$ = {J} kg·m²'); b.plot(o[:, 0], o[:, 1], color=c)
    a.axhline(10, color=GREY, lw=1.3, ls=DASH); style(a, '', '$\\Delta\\omega_m$ (rad/s)'); style(b, 'Time (s)', '$\\Delta I_a$ (A)'); a.legend(frameon=False, loc='lower right', fontsize=15); a.set_xlim(0, 1.2); a.set_ylim(0, 14); return f

@fig('EE462/B08_datasheet')
def datasheet():
    V, R, k, I0 = 24, .6, .03, .3; T = np.linspace(0, 1.25, 1500); f, ax = plt.subplots(figsize=(7.8, 6.4))
    def cur(R, k): I = T / k + I0; w = (V - R * I) / k; return I, w
    I, w = cur(R, k); m = w > 0; P = T * w; e = P / (V * I); print('n0', w[0] * 30 / np.pi, 'stall', T[m][-1], 'Ist', I[m][-1], 'Pmax', P.max(), T[P.argmax()], 'eta', e.max(), T[e.argmax()], I[e.argmax()], P[e.argmax()], (1 - np.sqrt(I0 / 40)) ** 2); ax.plot(T[m], w[m] * 30 / np.pi / 1e4 * 100, color=BLUE); ax.plot(T[m], P[m] / 240 * 60, color=ORANGE); ax.plot(T[m], 100 * e[m], color=GREEN); Ih, wh = cur(.79, .027); h = wh > 0; print('hot', wh[0] * 30 / np.pi, T[h][-1]); ax.plot(T[h], wh[h] * 30 / np.pi / 100, color=BLUE, lw=1.8, ls=DASH)
    style(ax, 'Torque (N·m)', 'Speed (100 rpm), efficiency (%), power (4 W)'); ax.yaxis.label.set_fontsize(15); ax.axvspan(0, .12, color=GREEN, alpha=.12, lw=0); ax.set_xlim(0, 1.25); ax.set_ylim(0, 100); tx(ax, .29, 80, 'efficiency', GREEN, ha='left'); tx(ax, .13, 94, 'continuous operation', GREEN, ha='left', fontsize=14); tx(ax, .63, 63.5, 'output power', '#a85a00', ha='left'); tx(ax, .75, 34, 'speed, cold', BLUE, ha='left') if False else note(ax, 'speed, cold', (1.0, 13), (1.1, 41), BLUE); note(ax, 'hot', (.62, 21), (.5, 9), BLUE); return f

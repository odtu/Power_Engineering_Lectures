"""EE464/06 controller design, second half: parts of the transfer function, right-half-plane zero, compensator, state-space averaging"""
from B14_lib import *

@fig('EE464/B14_tp_parts')
def tp_parts():
    w = np.logspace(3, 6, 1200); s = 1j * w; xi = .425; P2 = 1 / (1 + 2 * xi * s / W0 + (s / W0) ** 2); Z = 1 + s / WZ
    f, ax = plot(8.6, 6.6, r'$\omega$ (rad/s)', 'Gain (dB)'); ax.set_xscale('log'); ax.plot(w, db(np.full_like(w, VD)), color=GREY, lw=2, ls=(0, (6, 4))); ax.plot(w, db(P2), color=RED, lw=2, ls=(0, (6, 4))); ax.plot(w, db(Z), color=PURPLE, lw=2, ls=(0, (6, 4))); ax.plot(w, db(VD * P2 * Z), color=INK, lw=3.6)
    ax.set_xlim(1e3, 1e6); ax.set_ylim(-60, 40); ax.set_xticks([1e3, 1e4, 1e5, 1e6], ['$10^3$', '$10^4$', '$10^5$', '$10^6$']); ax.axhline(0, color=GREY, lw=1)
    ax.text(3e5, 21.5, '$V_d$', color=GREY, fontsize=20); ax.text(2.6e4, -26, 'double pole $\\omega_0$', color=RED, ha='right'); ax.text(1.6e5, 5, 'zero $\\omega_z$', color=PURPLE, ha='left', va='center'); ax.text(3.6e5, -17, '$T_p$ (sum)', ha='center')
    for q, n in ((W0, '$\\omega_0$'), (WZ, '$\\omega_z$')): ax.axvline(q, color=GREY, lw=1.1, ls=(0, (3, 4))); ax.text(q * 1.06, 34, n, fontsize=20)
    return f

@fig('EE464/B14_pole_zero')
def pole_zero():
    xi, w0, wz = .425, 10, 50; p = -xi * w0 + 1j * w0 * np.sqrt(1 - xi ** 2); print('poles', p, 'ring Hz', p.imag * 1e3 / 2 / np.pi, 'decay us', 1e3 / (xi * w0), 'overshoot', 100 * np.exp(-np.pi * xi / np.sqrt(1 - xi ** 2)))
    f, ax = plt.subplots(figsize=(9, 5.6)); ax.set_aspect('equal'); ax.spines[:].set_visible(False); ax.set_xlim(-58, 12); ax.set_ylim(-19, 19); ar(ax, (-57, 0), (11, 0), lw=1.5); ar(ax, (0, -17), (0, 18), lw=1.5); ax.set_xticks([]); ax.set_yticks([])
    ax.add_patch(Rectangle((-57, -17), 57, 34, fc=GREEN, alpha=.06, lw=0)); ax.add_patch(Arc((0, 0), 2 * w0, 2 * w0, theta1=90, theta2=270, color=GREY, lw=1.3, ls=(0, (4, 4))))
    for q in (p, np.conj(p)): ax.plot(q.real, q.imag, 'x', color=RED, ms=15, mew=3.4); ax.plot([0, q.real], [0, q.imag], color=RED, lw=1.2)
    ax.plot(-wz, 0, 'o', color='white', mec=PURPLE, mew=3, ms=14); T(ax, -wz, 3.6, '$-\\omega_z$', PURPLE, fs=20); T(ax, -wz, -3.6, 'ESR zero', PURPLE); T(ax, -10.5, 13.2, '$-4.25 + j\\,9.05$', RED, ha='right', fs=18); T(ax, -10.5, -13.2, '$-4.25 - j\\,9.05$', RED, ha='right', fs=18); L(ax, (-10.2, 12.8), (-5, 9.7), color=RED, lw=1.1); L(ax, (-10.2, -12.8), (-5, -9.7), color=RED, lw=1.1)
    T(ax, 1.4, 17, 'Im', ha='left'); T(ax, 9.5, -2.4, 'Re'); T(ax, -26, 3.6, '$|p| = \\omega_0$', GREY, fs=18); L(ax, (-20.5, 3.4), (-9.8, 2.4), color=GREY, lw=1.1); T(ax, -43, -15, 'stable half, unit $10^3$ rad/s', GREEN, fs=16); return f

@fig('EE464/B14_dcm_bode')
def dcm_bode():
    Vo, R = 5., 20.; M = Vo / VD; K = 2 * L_ / R / TS; D = np.sqrt(4 * K / ((2 / M - 1) ** 2 - 1)); G0 = 2 * Vo / D * (1 - M) / (2 - M); wp = (2 - M) / ((1 - M) * R * C_); m = lambda d: 2 / (1 + np.sqrt(1 + 4 * K / d ** 2))
    G = lambda f: G0 * (1 + 2j * np.pi * f / WZ) / (1 + 2j * np.pi * f / wp); print('DCM D', D, 'G0', G0, 'slope check', VD * (m(D + 1e-5) - m(D - 1e-5)) / 2e-5, 'fp', wp / 2 / np.pi, 'R boundary', 2 * L_ / TS / (1 - M), 'loop CCM', pm(T3), 'DCM', pm(lambda f: Gc(f) * G(f) / VP, 1.5))
    f, a, b = bode2([(Tp, BLUE, '-'), (G, RED, '-')], xl=(1, 1e6), gy=(-60, 30)); a.text(130, 23, 'full load, continuous', color=BLUE); a.text(28, 1, 'light load,\ndiscontinuous', color=RED, ha='right', va='center'); return f

VF, LF, CF, RF, DF = 8., 100e-6, 100e-6, 5., .4
@fig('EE464/B14_rhp_step')
def rhp_step():
    """buck-boost (flyback referred to one side), duty step 0.40 to 0.45: averaged equations, no ESR"""
    h = 1e-8; n = int(90e-6 / h); i = VF * DF / (1 - DF) ** 2 / RF; v = VF * DF / (1 - DF); v0 = v; I, V = [], []; print('IL', i, 'Vo', v, 'wz2', (1 - DF) ** 2 * RF / DF / LF)
    for k in range(n): d = .45; I.append(i); V.append(v); i, v = i + h * (d * VF - (1 - d) * v) / LF, v + h * ((1 - d) * i - v / RF) / CF
    t = np.arange(n) * h * 1e6; I, V = np.array(I), np.array(V); io = .55 * I; I0 = I[0]; pre = np.linspace(-20, 0, 50); f, (a, b, c) = plt.subplots(3, 1, figsize=(8.4, 7.8), sharex=True, gridspec_kw=dict(hspace=.3)); [clean(x) for x in (a, b, c)]
    print('diode', .6 * I0, io[0], 'back at us', t[np.where(io > .6 * I0)[0][0]], 'dip mV', 1e3 * (V.min() - v0), 'v back at', t[np.where((V > v0) & (t > 5))[0][0]])
    a.plot(np.r_[pre, t], np.r_[0 * pre + I0, I], color=RED); a.set_ylabel('$i_L$ (A)')
    b.plot(np.r_[pre, t], np.r_[0 * pre + .6 * I0, io], color=RED, lw=3); b.axhline(.6 * I0, color=GREY, lw=1.2, ls=(0, (5, 4))); b.set_ylabel('$i_D$ (A)'); b.set_ylim(.85, 1.4)
    c.plot(np.r_[pre, t], np.r_[0 * pre, 1e3 * (V - v0)], color=BLUE, lw=3); c.axhline(0, color=GREY, lw=1.2, ls=(0, (5, 4))); c.set_ylabel('$\\Delta v_o$ (mV)'); c.set_xlabel('Time after the duty step (µs)'); c.set_ylim(-22, 70); c.set_xlim(-20, 90)
    b.annotate('falls first', (4, .99), (-8, 1.27), arrowprops=dict(arrowstyle='-', color=RED, lw=1.2), color=RED, va='center'); c.annotate('wrong direction', (18, -8), (32, 32), arrowprops=dict(arrowstyle='-', color=BLUE, lw=1.2), color=BLUE, va='center', ha='center')
    for x in (a, b, c): x.axvline(0, color=INK, lw=1, ls=(0, (2, 3)))
    f.align_ylabels(); return f

@fig('EE464/B14_rhp_circuit')
def rhp_circuit():
    f, ax = cv(-1.3, 9.6, -.7, 5.2, .82); t = 4; src(ax, (0, 0), (0, t), 1.1, '+-'); T(ax, -.85, 2, '$V_d$', BLUE, fs=21); L(ax, (0, t), (1, t)); sw(ax, (1, t), (3, t), 1.3); T(ax, 2, 4.95, '$d$', fs=21); L(ax, (3, t), (3.6, t)); ind(ax, (3.6, 0), (3.6, t), 1.4, flip=-1); T(ax, 2.95, 2, '$L$', fs=21); ar(ax, (4.25, 2.7), (4.25, 1.3), RED); T(ax, 4.65, 2, '$i_L$', RED, fs=21)
    dio(ax, (6.0, t), (3.6, t), 1.3); ar(ax, (5.75, t + .55), (4.6, t + .55), RED); T(ax, 5.2, t + .95, '$i_D$', RED, fs=21); L(ax, (6, t), (8.7, t)); L(ax, (0, 0), (8.7, 0)); cap(ax, (6.6, 0), (6.6, t), 1.3); T(ax, 6.05, 1.5, '$C$', fs=21); res(ax, (8.7, 0), (8.7, t), 1.2); T(ax, 9.3, 2, '$R$', fs=21); T(ax, 7.75, 3.2, '\u2212', BLUE, fs=20); T(ax, 7.75, 2, '$v_o$', BLUE, fs=21); T(ax, 7.75, .8, '+', BLUE, fs=20); dots(ax, (3.6, t), (3.6, 0), (6.6, t), (6.6, 0)); return f

@fig('EE464/B14_rhp_zero_map')
def rhp_map():
    f, ax = plot(8.2, 6.2, 'Duty cycle $D$', 'Right-half-plane zero (kHz)'); d = np.linspace(.15, .8, 300)
    for R, c, n in ((20, GREEN, "$R' = 20\\ \\Omega$"), (10, ORANGE, '10 Ω'), (5, RED, '5 Ω,\nfull load')): z = (1 - d) ** 2 * R / d / LF / 2 / np.pi / 1e3; ax.plot(d, z, color=c); y = 40 if R != 5 else 21; k = np.argmin(np.abs(z - y)); ax.text(*((d[k] + .015, y) if R != 5 else (.165, 5)), n, color=c, va='bottom')
    print('fz2 at D .4, 5 ohm', .36 * 5 / .4 / LF / 2 / np.pi, 'at .6', .16 * 5 / .6 / LF / 2 / np.pi); ax.plot([.4], [.36 * 5 / .4 / LF / 2e3 / np.pi], 'o', color=INK, ms=10); ax.text(.39, 3.2, '7.2 kHz', ha='right'); ax.set_xlim(.15, .8); ax.set_ylim(0, 60); return f

@fig('EE464/B14_amp_types')
def amp_types():
    q = np.logspace(-2, 2, 800); s = 1j * q; f, axs = plt.subplots(2, 3, figsize=(10.4, 5.6), sharex=True, sharey='row', gridspec_kw=dict(hspace=.12, wspace=.12, height_ratios=[1.2, 1])); k = 6
    G = [1 / s, (1 + s * k) / (1 + s / k) / s / k, (1 + s * k / 1.6) ** 2 / (1 + s * 1.6 / k) ** 2 / s / (k / 1.6) ** 2]
    for j, (g, c, n) in enumerate(zip(G, (GREY, BLUE, RED), ('Type 1', 'Type 2', 'Type 3'))):
        a, b = axs[:, j]; a.plot(q, db(g), color=c, lw=3); p = ph(g); b.plot(q, p, color=c, lw=3); b.fill_between(q, -90, p, color=c, alpha=.18, lw=0); a.set_title(n, fontsize=20, fontweight='bold', color=c if j else INK); print(n, 'boost', p.max() + 90)
        for x in (a, b): x.set_xscale('log'); x.spines[['top', 'right']].set_visible(False); x.grid(color=SOFT); x.set_xticks([1], ['$f_c$']); x.minorticks_off(); x.axvline(1, color=GREY, lw=1.1, ls=(0, (4, 4)))
        b.set_ylim(-100, 60); b.set_yticks([-90, -45, 0, 45]); a.set_ylim(-45, 45); a.set_yticks([-40, 0, 40]); b.text(1.2, -80, ('no boost', 'boost', 'boost')[j], color=c if j else INK, va='center', fontsize=16)
    axs[0, 0].set_ylabel('Gain (dB)'); axs[1, 0].set_ylabel('Phase (deg)'); return f

@fig('EE464/B14_comp_place')
def comp_place():
    f, a, b = bode2([(Tp, BLUE, (0, (5, 2))), (Gc, GREEN, (0, (6, 2, 1.5, 2))), (T3, RED, '-')], size=(8.8, 7.6), xl=(100, 1e6), gy=(-60, 60), py=(-200, 60)); f0, fz = W0 / 2 / np.pi, WZ / 2 / np.pi; q = lambda F: db(Gc(F))
    a.axhline(0, color=GREY, lw=1.2); b.axhline(-180, color=GREY, lw=1.4, ls=(0, (5, 4))); a.plot([f0 * .94, f0 * 1.06], [q(f0)] * 2, 'o', color='white', mec=GREEN, mew=2.4, ms=11, ls='none', zorder=6); a.plot([fz, FSW / 2], [q(fz), q(FSW / 2)], 'x', color=GREEN, mew=3, ms=11, ls='none', zorder=6)
    a.annotate('2 zeros at $f_0$', (f0, q(f0) - 2), (700, -38), arrowprops=dict(arrowstyle='-', color=GREEN, lw=1.2), color=GREEN, ha='center'); a.annotate('pole at $f_z$', (fz, q(fz) + 3), (1.4e4, 43), arrowprops=dict(arrowstyle='-', color=GREEN, lw=1.2), color=GREEN, ha='center'); a.annotate('pole at $f_s/2$', (FSW / 2, q(FSW / 2) + 3), (2.2e5, 40), arrowprops=dict(arrowstyle='-', color=GREEN, lw=1.2), color=GREEN, ha='center')
    c, m = pm(T3); a.plot([c], [0], 'o', color=RED, ms=9, zorder=7); b.annotate('', (c, m - 180), (c, -180), arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=1.8, shrinkA=0, shrinkB=0)); b.text(c * 1.1, -150, f'{m:.0f}°', fontsize=19, va='center'); a.text(115, 22, '$T_p$', color=BLUE, fontsize=20); a.text(200, 50, 'loop', color=RED, va='center'); return f

def load_step(Gx, t, P=.04, I=5., N=120000):
    """output voltage after a load step of I: Fourier series of a slow square wave through Zo/(1 + T)"""
    k = np.arange(1, 2 * N, 2); fq = k / P; s = 2j * np.pi * fq; zs = RL + s * L_; zc = RC + 1 / (s * C_); Z = 1 / (1 / zs + 1 / zc + 1 / R_); H = Z / (1 + Gx(fq) * Tp(fq) / VP); H0 = 0; out = np.zeros_like(t); c = -I / 2 * 4 / (np.pi * k) * H
    for i in range(0, N, 4000): out += np.imag(np.exp(2j * np.pi * np.outer(t, fq[i:i + 4000])) @ c[i:i + 4000])
    return out                                                                                      # integrators: no dc term
@fig('EE464/B14_load_step')
def fig_load_step():
    K = VP / abs(Tp(300)) * 2 * np.pi * 300; G1 = lambda f: K / (2j * np.pi * f); Gd = lambda f: Gc(f) * np.exp(-2j * np.pi * f * 1.5 * TS); print('type 1', pm(lambda f: G1(f) * Tp(f) / VP), 'delay', pm(lambda f: Gd(f) * Tp(f) / VP))
    t = np.r_[np.linspace(1e-6, 2e-4, 400), np.linspace(2.02e-4, 2e-3, 900)]; f, (a, b) = plt.subplots(2, 1, figsize=(8.4, 7.6), gridspec_kw=dict(hspace=.42)); [clean(x) for x in (a, b)]; y1, y3, yd = [1e3 * load_step(g, t) for g in (G1, Gc, Gd)]
    for y, n in ((y1, 'type 1'), (y3, 'type 3'), (yd, 'type 3 with delay')): print(n, 'min mV', y.min(), 'at us', 1e6 * t[y.argmin()], 'max', y.max(), 'last beyond 5 mV us', 1e6 * t[np.where(np.abs(y) > 5)[0][-1]])
    u = np.r_[-1e-4, 0, t] * 1e6; z = lambda y: np.r_[0, 0, y]; a.plot(u, z(y1), color=GREY); a.plot(u, z(y3), color=RED); b.plot(u, z(yd), color=PURPLE); b.plot(u, z(y3), color=RED)
    a.set_xlim(-100, 2000); b.set_xlim(-10, 200); a.set_ylim(-215, 60); b.set_ylim(-75, 60); [x.set_ylabel('$\\Delta v_o$ (mV)') for x in (a, b)]; a.set_xlabel('Time (µs)'); b.set_xlabel('Time (µs), enlarged'); a.text(330, -130, 'type 1, 300 Hz', color=GREY); a.text(1250, 14, 'type 3, 20 kHz', color=RED); b.text(75, 40, 'the same, with $1.5\\,T_s$ delay', color=PURPLE); return f

def _buck(ax, y, on):
    t = y + 2.6; L(ax, (0, y), (8, y)); batt(ax, (0, y), (0, t), 1.0, cells=1); T(ax, -.75, y + 1.3, '$v_d$', BLUE, fs=20); L(ax, (0, t), (.8, t)); sw(ax, (.8, t), (2.4, t), 1.2, on=on, color=INK if on else LIGHT); L(ax, (2.4, t), (2.9, t)); dio(ax, (2.9, y), (2.9, t), 1.2, color=LIGHT if on else INK); L(ax, (2.9, t), (3.3, t)); ind(ax, (3.3, t), (5.4, t), 1.2); L(ax, (5.4, t), (8, t)); cap(ax, (6, y), (6, t), 1.1); res(ax, (8, y), (8, t), 1.0); T(ax, 8.5, y + 1.3, '$R$', fs=19); T(ax, 4.35, t - .5, '$L$', fs=19); T(ax, 5.4, y + .8, '$C$', fs=19); ar(ax, (3.9, t + .5), (4.8, t + .5), RED); T(ax, 4.35, t + .85, '$x_1$', RED, fs=20); T(ax, 6.65, y + 1.95, '+', BLUE); T(ax, 6.75, y + 1.35, '$x_2$', BLUE, fs=20); T(ax, 6.65, y + .75, '\u2212', BLUE); dots(ax, (6, y), (6, t))
@fig('EE464/B14_ss_states')
def ss_states():
    f, ax = cv(-1.3, 9.0, -5.9, 3.9, .74); _buck(ax, 0, True); _buck(ax, -5.4, False); T(ax, -1.2, 3.6, 'Switch on, $dT_s$', GREEN, ha='left', fs=19, fontweight='bold'); T(ax, -1.2, -1.75, 'Switch off, $(1-d)T_s$', RED, ha='left', fs=19, fontweight='bold'); return f

@fig('EE464/B14_ss_flow')
def ss_flow():
    f, ax = cv(-.2, 11.2, -.6, 9.3, .74)
    for x, c, n in ((2.6, GREEN, 'on'), (8.4, RED, 'off')): bx(ax, x, 8.3, 4.6, 1.5, f'Switch {n}\n$A_{1 if n == "on" else 2},\\; B_{1 if n == "on" else 2},\\; C_{1 if n == "on" else 2}$', c, r=.12, fs=19)
    for y, s, h in ((5.3, 'Average, weights $d$ and $1-d$\n$A = d A_1 + (1-d) A_2$', 1.7), (2.8, 'Linearise: $x = X + \\tilde{x},\\;\\; d = D + \\tilde{d}$', 1.2), (.4, '$X$ : operating point $\\qquad$ $T_p(s)$ : dynamics', 1.2)): bx(ax, 5.5, y, 9.6, h, s, r=.12, fs=19)
    ar(ax, (2.6, 7.55), (4.4, 6.18), GREEN, lw=2.2); ar(ax, (8.4, 7.55), (6.6, 6.18), RED, lw=2.2); T(ax, 2.9, 6.75, '$d$', GREEN, fs=21); T(ax, 8.45, 6.75, '$1-d$', RED, fs=21); ar(ax, (5.5, 4.45), (5.5, 3.42)); ar(ax, (5.5, 2.2), (5.5, 1.02)); return f

@fig('EE464/B14_ss_slopes')
def ss_slopes():
    """inductor current of the buck from standstill of the average: on slope (Vd - v)/L, off slope -v/L, here with v below its steady value"""
    d, sn, sf = .6, 1.0, -.7; f, ax = waves(1, 8, 5.2); t, y = [0], [.35]
    for k in range(4): t += [k + d, k + 1]; y += [y[-1] + sn * d, y[-1] + sn * d + sf * (1 - d)]
    m = d * sn + (1 - d) * sf; ax.plot(t, y, color=RED); u = np.array([0, 4]); ax.plot(u, .35 + m * u, color=INK, lw=3, ls=(0, (6, 4))); axis(ax, '$x_1 = i_L$', '$t$', x=(0, 4), y=(0, 2.1), color=RED); xmarks(ax, {d: '$dT_s$', 1: '$T_s$', 2: '$2T_s$', 3: '$3T_s$'})
    for k in (0, 1): ax.axvspan(k, k + d, ymax=.86, color=GREEN, alpha=.1, lw=0); ax.axvspan(k + d, k + 1, ymax=.86, color=RED, alpha=.08, lw=0)
    ax.text(.46, 1.55, '$A_1x + B_1v_d$', color=GREEN, ha='center', fontsize=17); note(ax, '$A_2x + B_2v_d$', (.85, 1.3), (1.62, 1.95), RED, fontsize=17); ax.text(3.5, .9, 'average slope\n$Ax + Bv_d$', ha='center', va='center', fontsize=19); return f

@fig('EE464/B14_ss_output')
def ss_output():
    f, ax = cv(-1.3, 7.6, -.5, 5.2, .9); t = 4; ar(ax, (-.9, t + .5), (.5, t + .5), RED); T(ax, -.2, t + .9, '$x_1$', RED, fs=22); L(ax, (-1.2, t), (6, t)); res(ax, (2, 2.2), (2, t), 1.1, PURPLE); cap(ax, (2, 0), (2, 2.2), 1.2); L(ax, (-1.2, 0), (6, 0)); res(ax, (6, 0), (6, t), 1.2); T(ax, 2.6, 3.1, '$r_C$', PURPLE, fs=21); T(ax, 1.3, 1.75, '+', BLUE); T(ax, 1.15, 1.1, '$x_2$', BLUE, fs=22); T(ax, 1.3, .4, '\u2212', BLUE); T(ax, 6.6, 2, '$R$', fs=21); T(ax, 4.7, 3.2, '+', BLUE, fs=20); T(ax, 4.7, 2, '$v_o$', BLUE, fs=22); T(ax, 4.7, .8, '\u2212', BLUE, fs=20); dots(ax, (2, t), (2, 0)); return f

@fig('EE464/B14_regulation')
def regulation():
    f, ax = plot(8, 6.2, 'Load current (A)', '$V_o$ (V)'); i = np.linspace(0, 30, 10); ax.plot(i, 5 + 0 * i, color=GREY, ls=(0, (5, 4))); ax.plot(i, .625 * VD - RL * i, color=BLUE); ax.plot(i, .6875 * VD - RL * i, color=GREEN); ax.plot([25], [.625 * VD * R_ / (R_ + RL)], 'o', color=GREY, ms=0)
    ax.axvline(25, color=GREY, lw=1.2, ls=(0, (3, 4))); print('exact V at 25 A? load R gives', .625 * VD / 1.1, 'I', .625 * VD / .22, 'D for 5 V', 5 * 1.1 / 8); ax.plot([25], [5.0], 'o', color=GREEN, ms=11); ax.plot([25], [4.5], 'o', color=BLUE, ms=11); ax.text(24.4, 4.42, '4.5 V', color=BLUE, ha='right'); ax.text(3, 4.7, '$D = 0.625$', color=BLUE); ax.text(3, 5.5, '$D = 0.6875$', color=GREEN); ax.text(.4, 5.03, 'ideal: $V_o = DV_d$', color=GREY, fontsize=16); ax.set_xlim(0, 30); ax.set_ylim(4.2, 5.8); return f

@fig('EE464/B14_damping')
def damping():
    f, ax = plot(8.2, 6.2, 'Load resistance $R$ (Ω)', 'Damping $\\xi$'); R = np.logspace(np.log10(.05), 1, 400); a = np.sqrt(L_ / C_) / 2 / R; b = (RC + RL) / 2 * np.sqrt(C_ / L_); ax.set_xscale('log'); ax.fill_between(R, 0, b, color=PURPLE, alpha=.22, lw=0); ax.fill_between(R, b, a + b, color=BLUE, alpha=.18, lw=0); ax.plot(R, a + b, color=INK, lw=3); ax.plot([.2], [.425], 'o', color=INK, ms=11); print('xi parts', b, np.sqrt(L_ / C_) / .4, 'R 5', np.sqrt(L_ / C_) / 10)
    ax.set_xlim(.05, 10); ax.set_ylim(0, .9); ax.set_xticks([.05, .2, 1, 10], ['0.05', '0.2', '1', '10']); ax.minorticks_off(); ax.text(.9, .15, '$(r_C + r_L)/L$', color=PURPLE, ha='center', va='center', fontsize=20); ax.text(.074, .38, '$1/RC$', color=BLUE, ha='center', fontsize=20); ax.text(.215, .46, '0.425 at full load'); ax.text(2.2, .36, 'light load', ha='left'); return f

@fig('EE464/B14_duty_step')
def duty_step():
    x0 = [5 / .2, 5.0]; D0, D1 = .6875, .7275; t, i, v, d = switched_buck(lambda u: D0 if u < 25e-4 else D1, 35e-4, x0, 40); tt = (t - 25e-4) * 1e6
    h = 2e-8; T2 = np.arange(-2e-4, 1e-3, h); a = R_ * RC / (R_ + RC); b = R_ / (R_ + RC); xi, xv = 25., 5.; V = []
    for u in T2: vo = a * xi + b * xv; V.append(vo); xi, xv = xi + h * (VD * (D0 if u < 0 else D1) - vo - RL * xi) / L_, xv + h * (xi - vo / R_) / C_
    V = np.array(V); e = VD * D1 / 1.1; print('final', V[-1], e, 'peak', V.max(), 'overshoot %', 100 * (V.max() - e) / (e - 5), 'at us', 1e6 * T2[V.argmax()]); f, ax = plot(8.4, 6, 'Time (µs)', '$v_o$ (V)'); ax.plot(tt, v, color=BLUE, lw=.9, alpha=.55); ax.plot(T2 * 1e6, V, color=INK, lw=3); ax.axhline(e, color=GREY, lw=1.2, ls=(0, (5, 4))); ax.set_xlim(-100, 1000); ax.set_ylim(4.95, 5.42); m = V.argmax()
    ax.annotate(f'overshoot {100 * (V.max() - e) / (e - 5):.0f} %', (T2[m] * 1e6, V[m]), (420, 5.385), arrowprops=dict(arrowstyle='-', color=INK, lw=1.2), va='center'); ax.text(1000, e - .012, f'{e:.2f} V', ha='right', va='top', color=GREY); ax.text(330, 5.12, 'averaged model'); ax.text(330, 5.08, 'switched converter', color=BLUE); ax.text(30, 5.0, '$D$ + 0.04', ha='left', va='center'); return f

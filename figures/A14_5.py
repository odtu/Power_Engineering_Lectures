from A14_lib import *

@fig('EE464/A14_digital_power')
def digital_power():
    f, ax = cv(-.3, 21.2, -.3, 9.3, .68); C = '#dbe7f7'
    for x0, x1, y0, y1, n in ((0, 7.6, 0, 9, 'Control unit (microcontroller)'), (8.9, 16.3, 5.1, 9, 'Power stage'), (11.9, 16.3, 1.3, 3.8, 'Housekeeping and communication'), (17.4, 21, .6, 9, 'Applications')): ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, fc='white', ec=INK, lw=1.8, zorder=1)); T(ax, (x0 + x1) / 2, y1 - .4 if n[0] != 'H' else y1 - .55, n.replace(' and ', '\nand ') if n[0] == 'H' else n, fs=17)
    T(ax, 1.05, 7.0, 'Set point', fs=16); ar(ax, (.35, 6.3), (.95, 6.3)); summer(ax, 1.2, 6.3, .25); T(ax, 1.08, 6.32, '+', fs=12); T(ax, 1.22, 6.15, '\u2212', fs=12); ar(ax, (1.45, 6.3), (2.0, 6.3)); bx(ax, 2.95, 5.6, 1.9, 3.2, 'Core:\ncontrol\nlaw in\nsoftware', fill=C, fs=16); ar(ax, (3.9, 6.3), (4.6, 6.3)); bx(ax, 5.75, 6.3, 2.3, .9, 'PWM timers', fill=C, fs=16)
    ar(ax, (6.9, 6.3), (8.9, 6.3), RED, lw=2.6); T(ax, 8.28, 6.7, 'PWM', RED, fs=16)
    ax.add_patch(Polygon([(6.4, 4.95), (6.4, 3.95), (5.4, 4.45)], fc='white', ec=INK, lw=1.8, zorder=4)); T(ax, 6.1, 4.45, '+\n\u2212', fs=12); L(ax, (5.4, 4.45), (4.95, 4.45)); ar(ax, (4.95, 4.45), (4.95, 5.85)); bx(ax, 6.55, 3.3, 1.1, .6, 'DAC', fs=15); L(ax, (7.1, 3.3), (7.35, 3.3), (7.35, 4.2)); ar(ax, (7.35, 4.2), (6.4, 4.2)); T(ax, 4.3, 3.85, 'Comparator', fs=15)
    ax.add_patch(Polygon([(1.2, 2.0), (3.2, 2.0), (3.9, 1.35), (3.2, .7), (1.2, .7)], fc=C, ec=INK, lw=2, zorder=4)); T(ax, 2.35, 1.35, 'ADC'); L(ax, (1.2, 1.35), (.6, 1.35), (.6, 5.0), (1.2, 5.0)); ar(ax, (1.2, 5.0), (1.2, 6.05)); ax.add_patch(Polygon([(4.7, .6), (5.1, 1.0), (5.1, 2.2), (4.7, 2.6)], fc=C, ec=INK, lw=2, zorder=4)); ar(ax, (4.7, 1.35), (3.9, 1.35)); T(ax, 4.9, 2.9, 'MUX', fs=14)
    ax.add_patch(Polygon([(6.9, 1.35), (6.9, .45), (5.95, .9)], fc='white', ec=INK, lw=1.8, zorder=4)); T(ax, 6.62, .9, 'PGA', fs=11); L(ax, (5.95, .9), (5.6, .9), (5.6, 1.25)); ar(ax, (5.6, 1.25), (5.1, 1.25))
    ar(ax, (10.8, .9), (6.9, .9), BLUE); L(ax, (10.8, 5.1), (10.8, .9), color=BLUE); ar(ax, (10.8, 2.0), (5.1, 2.0), BLUE); L(ax, (10.0, 5.1), (10.0, 4.68), color=BLUE); ar(ax, (10.0, 4.68), (6.4, 4.68), BLUE); T(ax, 9.4, 2.35, 'Analog feedback', BLUE, fs=16)
    for i, n in enumerate(('MOSFET and\nIGBT gate drivers', 'Power\nMOSFETs, IGBTs', 'Diodes,\nthyristors', 'Protection,\nsignal conditioning')): bx(ax, 10.75 + 3.65 * (i % 2), 7.6 - 1.45 * (i // 2), 3.4, 1.25, n, fill=C, fs=16)
    bx(ax, 13.05, 1.95, 1.7, .8, 'MCU', fill=C, fs=16); bx(ax, 15.1, 1.95, 1.9, .8, 'Connectivity', fill=C, fs=13); ar(ax, (14.1, 3.8), (14.1, 5.1), style='<|-|>'); ar(ax, (16.3, 6.8), (17.4, 6.8)); ar(ax, (12.2, .55), (16, .55), style='<|-|>', lw=1.6); T(ax, 14.1, .15, 'PMBus, wired or wireless', fs=15)
    T(ax, 19.2, 4.4, 'Telecom\n\nSolar\n\nLighting\n\nHome\nappliances\n\nWelding\n\nEV charging\n\nIndustry', fs=16); return f

@fig('EE464/A14_phase_margin')
def phase_margin():
    q = np.logspace(1, 6, 5000); s = 1j * q; H = 500 / (1 + s / 1e2) / (1 + s / 7e4) / (1 + s / 7e5); f, a, b = two(); c = q[np.where(np.abs(H) >= 1)[0][-1]]; P = ph(H); g = q[np.where(P >= -180)[0][-1]]; m = np.interp(c, q, P); G = np.interp(g, q, db(H))
    a.plot(q, db(H), color=BLUE); b.plot(q, P, color=RED); a.set_ylim(-60, 70); b.set_ylim(-270, 10); a.set_yticks([-40, -20, 0, 20, 40, 60]); b.set_yticks([0, -45, -90, -135, -180, -225, -270]); a.axhline(0, color=INK, lw=1.4); b.axhline(-180, color=INK, lw=1.4); a.set_ylabel('Gain (dB)'); b.set_ylabel('Phase (deg)'); b.set_xlabel('Frequency (Hz)'); b.set_xlim(10, 1e6); b.set_xticks(list(hz), list(hz.values()))
    for v, y in ((c, 0), (g, G)): a.plot([v, v], [y, -60], color=GREY, lw=1.4, ls=(0, (5, 4))); b.plot([v, v], [10, -270], color=GREY, lw=1.4, ls=(0, (5, 4)))
    k = dict(arrowstyle='<|-|>', color=GREEN, lw=2.4, mutation_scale=15, shrinkA=0, shrinkB=0); b.annotate('', (c, m), (c, -180), arrowprops=k); a.annotate('', (g, G), (g, 0), arrowprops=k); b.text(c / 1.15, (m - 180) / 2, 'Phase margin', color=GREEN, ha='right', va='center'); a.text(g * 1.12, G / 2 + 2, 'Gain\nmargin', color=GREEN, va='center'); a.annotate('Crossover: gain is 0 dB', (c, 0), (c * 1.3, 38), ha='left', arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.3)); a.plot(c, 0, 'o', color=BLUE, ms=8); b.plot(c, m, 'o', color=RED, ms=8); b.plot(g, -180, 'o', color=RED, ms=8); b.text(12, -174, '−180°', va='bottom', fontsize=15); return f
@fig('EE464/A14_bjt_hybrid_pi')
def hybrid_pi():
    f, ax = cv(-1.2, 8.4, -.9, 5.2, .9); t = 4; term(ax, (0, t), (7.4, t), (3.9, -.3)); L(ax, (.1, t), (1.9, t)); res(ax, (1.9, 1.3), (1.9, t), 1.4); dep(ax, (5.8, t), (5.8, 1.3), 1.25, 'i', ); L(ax, (7.3, t), (5.8, t)); L(ax, (1.9, 1.3), (5.8, 1.3)); L(ax, (3.9, 1.3), (3.9, -.2)); dots(ax, (3.9, 1.3))
    for p, s in (((-.45, t), 'B'), ((7.85, t), 'C'), ((3.9, -.7), 'E')): T(ax, *p, s, fs=21, fontweight='bold')
    T(ax, 2.4, 2.65, r'$R_\pi$', ha='left', fs=22); T(ax, 6.6, 2.65, r'$\beta I_B$', RED, ha='left', fs=22); ar(ax, (.5, t + .35), (1.5, t + .35), RED); T(ax, 1, t + .8, '$I_B$', RED, fs=20); ar(ax, (7, t + .35), (6, t + .35), RED); T(ax, 6.5, t + .8, '$I_C$', RED, fs=20); ar(ax, (4.25, .9), (4.25, 0), RED); T(ax, 4.5, .45, '$I_E$', RED, ha='left', fs=20); return f
@fig('EE464/A14_rc_filter')
def rc_filter():
    f, ax = cv(-4.6, 11, -2.2, 5.0, .78); ax.add_patch(Rectangle((0, 0), 6.4, 4.4, fc='#f7f8fa', ec=INK, lw=2.4, zorder=1)); y = 3.3; L(ax, (.9, y), (1.2, y)); res(ax, (1.2, y), (3.6, y), 1.2); L(ax, (3.6, y), (5.4, y)); cap(ax, (3.6, .9), (3.6, y), 1.2); L(ax, (.9, .9), (5.0, .9)); L(ax, (5.0, .9), (5.0, .65)); gnd(ax, 5, .65); T(ax, 5.35, .62, 'GND', ha='left', fs=14); term(ax, (.9, y), (.9, .9), (5.4, y)); dots(ax, (3.6, y), (3.6, .9)); T(ax, .75, y + .45, '$V_{in}$', BLUE, fs=19); T(ax, 5.5, y + .45, '$V_{out}$', BLUE, fs=19); T(ax, 2.4, y + .5, '$R$', fs=20); T(ax, 4.2, 2.1, '$C$', fs=20)
    ar(ax, (-4, 2.6), (0, 2.6)); ar(ax, (6.4, 2.6), (10.7, 2.6)); T(ax, -2.2, 3.05, 'In', fs=20); T(ax, 8.4, 3.05, 'Out', fs=20)
    u = np.linspace(0, 1, 3000); r = 26; F = 3 * r ** u; p = 2 * np.pi * 3 * (r ** u - 1) / np.log(r); h = 1 / np.sqrt(1 + (F / 12) ** 2); ax.plot(-4 + 3.8 * u, 1.75 + .5 * np.sin(p), color=BLUE, lw=1.3); ax.plot(6.6 + 3.8 * u, 1.75 + .5 * h * np.sin(p - np.arctan(F / 12)), color=BLUE, lw=1.3)
    T(ax, 3.2, -1.2, r'Transfer function:   $T(j\omega) = \dfrac{\mathrm{Out}}{\mathrm{In}} = \dfrac{1}{1 + j\omega RC}$', fs=20); return f
@fig('EE464/A14_rc_bode')
def rc_bode():
    f, a, b = two(size=(10.4, 7)); w = np.logspace(-3, 3, 900); H = 1 / (1 + 1j * w); a.plot(w, db(H), color=BLUE); b.plot(w, ph(H), color=RED); a.plot([1e-3, 1, 1e3], [0, 0, -60], color=GREY, lw=1.5, ls=(0, (5, 4))); b.plot([1e-3, .1, 10, 1e3], [0, 0, -90, -90], color=GREY, lw=1.5, ls=(0, (5, 4))); a.set_ylim(-60, 10); a.set_yticks(range(-60, 11, 10)); b.set_ylim(-105, 15); b.set_yticks([0, -30, -60, -90]); a.set_ylabel('Gain (dB)'); b.set_ylabel('Phase (degrees)'); b.set_xlabel(r'Angular frequency (rad/s) for $RC = 1$ s'); b.set_xlim(1e-3, 1e3); b.set_xticks([1e-3, 1e-2, .1, 1, 10, 100, 1000], ['0.001', '0.01', '0.1', '1', '10', '100', '1000'])
    for x in (a, b): x.axvline(1, color=INK, lw=1.2, ls=(0, (2, 3)))
    k = dict(arrowstyle='-|>', color=INK, lw=1.3); a.annotate('Cutoff frequency', (1, 0), (2, 5), va='center', arrowprops=k); a.annotate('−3.01 dB', (1, -3.01), (.22, -11), ha='center', va='center', arrowprops=k); a.plot([10, 100, 100], [-20, -20, -40], color=GREY, lw=1.4); a.text(14, -16, 'Slope: −20 dB/decade')
    for x, y in ((a, -52), (b, -45)): x.text(.01, y, 'Passband', ha='center', va='center'); x.text(60 if x is b else 6, y, 'Stopband', ha='center', va='center')
    b.plot(1, -45, 'o', color=RED, ms=8); a.plot(1, -3.01, 'o', color=BLUE, ms=8); b.annotate('−45° at the cutoff', (1, -45), (3, -25), va='center', arrowprops=k); return f

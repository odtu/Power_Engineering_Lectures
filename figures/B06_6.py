"""EE362/09 and 15: solved exercises"""
from kit import *
from matplotlib.path import Path
from matplotlib.patches import PathPatch
P = lambda m, d: m * np.exp(1j * np.radians(d)); xy = lambda z: (z.real, z.imag)

@fig('EE362/B06_motor_phasors')
def motor_phasors():
    """6.9 kV motor, X_s = 95 ohm: V = E + j X_s I, voltages to scale"""
    V, X = 6.9e3 / np.sqrt(3), 95; Ea = 700e3 * X / (3 * V * np.sin(np.radians(54.4))); Ec = 1e6 * X / (3 * V); f, axs = plt.subplots(1, 3, figsize=(13, 6.2), gridspec_kw=dict(wspace=.02))
    for ax, (E, d, t) in zip(axs, ((Ea, -54.4, 'a) and d)  700 kW'), (Ea, -90, 'b)  maximum: 861 kW'), (Ec, -90, 'c)  1 MW'))):
        e = P(E, d); I = (V - e) / (1j * X); p = 3 * (V * np.conj(I)).real; print(t, 'E', E, 'I', abs(I), np.degrees(np.angle(I)), 'pf', np.cos(np.angle(I)), 'P', p)
        ax.set_aspect('equal'); ax.axis('off'); ax.set_xlim(-1.3, 6.6); ax.set_ylim(-9.6, 2.2); k = 1e-3; vec(ax, (0, 0), xy(V * k), '', BLUE, lw=3.2); vec(ax, (0, 0), xy(e * k), '', GREEN, lw=3.2); vec(ax, xy(e * k), xy(V * k), '', PURPLE, lw=2.6); i = I * .06; vec(ax, (0, 0), xy(i), '', RED, lw=3.2) if abs(np.angle(I)) > .02 else vec(ax, (0, 0), (2.6, 0), '', RED, lw=5)
        ax.text(V * k + .3, .1, '$V$', color=BLUE, ha='left', va='center', fontsize=21); ax.text(2.0, 1.45, t, ha='center', va='center', fontsize=20, fontweight='bold'); m = e * k * .55; ax.text(m.real - .55 if d == -90 else m.real - .75, m.imag, '$E$', color=GREEN, ha='center', va='center', fontsize=21); m = (e * k + V * k) / 2; ax.text(m.real + .3, m.imag - .25, '$jX_sI$', color=PURPLE, ha='left', va='center', fontsize=20)
        angle(ax, (0, 0), 1.0, d, 0, '', INK); q = np.radians(d / 2 if d != -90 else -68); ax.text(1.55 * np.cos(q), 1.55 * np.sin(q), r'$\delta$', ha='center', va='center', fontsize=19); 
        if abs(np.angle(I)) > .02: ax.text(i.real + .35, i.imag - .3, '$I$', color=RED, ha='center', va='center', fontsize=21)
        else: ax.text(2.0, .5, '$I$', color=RED, ha='center', va='center', fontsize=21)
        pf = np.cos(np.angle(I)); ax.text(2.0, -8.7, f'$E$ = {E:.0f} V\n$I$ = {abs(I):.1f} A,  pf {pf:.2f}' + (' lagging' if pf < .995 else ''), ha='center', va='center', fontsize=18)
    return f

@fig('EE362/B06_salient_solution')
def salient_solution():
    """690 V, 1.2 MVA, unity power factor, X_d = 0.1, X_q = 0.07 ohm; to scale, the end of the diagram enlarged"""
    V, I, Xd, Xq = 690 / np.sqrt(3), 1.2e6 / np.sqrt(3) / 690, .1, .07; d = np.degrees(np.arctan(Xq * I / V)); Id, Iq = P(I * np.sin(np.radians(d)), d - 90), P(I * np.cos(np.radians(d)), d); E = V + 1j * Xd * Id + 1j * Xq * Iq; T = 1.2e6 / (2 * np.pi * 50 / 60); print('delta', d, 'Id', abs(Id), 'Iq', abs(Iq), 'E', abs(E), np.degrees(np.angle(E)), 'line', abs(E) * np.sqrt(3), 'T', T, 'P', 3 * (V * abs(E) / Xd * np.sin(np.radians(d)) + V * V / 2 * (1 / Xq - 1 / Xd) * np.sin(np.radians(2 * d))))
    f, (a, b) = plt.subplots(2, 1, figsize=(8.4, 8), gridspec_kw=dict(height_ratios=[1, 1.35], hspace=.05)); [(x.set_aspect('equal'), x.axis('off')) for x in (a, b)]
    q1 = V + 1j * Xq * Iq
    for ax, w in ((a, 1), (b, 0)):
        for z0, z1, c in ((0, V, BLUE), (0, E, GREEN), (V, q1, PURPLE), (q1, E, ORANGE)): vec(ax, xy(complex(z0)), xy(complex(z1)), '', c, lw=2.8 if w else 3.4)
    s = .27
    for z, c, n, o in ((Id, ORANGE, '$I_d$', (0, -22)), (Iq, PURPLE, '$I_q$', (0, 18)), (I, RED, '$I_a$', (150, -16))): vec(a, (0, 0), xy(complex(z) * s), '', c, lw=3) if n != '$I_a$' else vec(a, (0, 0), (I * s, 0), '', RED, lw=4.4)
    a.text(Id.real * s + 16, Id.imag * s - 8, '$I_d$', color=ORANGE, ha='center', va='center', fontsize=20); a.text(Iq.real * s - 60, Iq.imag * s + 14, '$I_q$', color=PURPLE, ha='center', va='center', fontsize=20); a.text(170, -18, '$I_a$', color=RED, ha='center', va='center', fontsize=20); a.text(V + 34, 0, '$V$', color=BLUE, ha='center', va='center', fontsize=20); a.text(E.real + 32, E.imag + 6, '$E_f$', color=GREEN, ha='center', va='center', fontsize=20)
    a.add_patch(Rectangle((360, -8), 58, 92, fc='none', ec=GREY, lw=1.4, ls=(0, (4, 3)))); a.set_xlim(-12, 450); a.set_ylim(-72, 100); b.set_xlim(320, 470); b.set_ylim(-12, 86); b.set_clip_on(True)
    for p in b.patches + b.texts: p.set_clip_on(True)
    for t in b.texts: t.set_annotation_clip(False)
    b.clear(); b.axis('off'); b.set_aspect('equal'); b.set_xlim(330, 470); b.set_ylim(-12, 88)
    b.plot([335, V], [0, 0], color=BLUE, lw=3.4); b.plot([335, E.real], [335 * np.tan(np.radians(d)), E.imag], color=GREEN, lw=3.4)
    vec(b, (385, 0), (V, 0), '', BLUE, lw=3.4); u = E / abs(E); vec(b, xy(E - 14 * u), xy(E), '', GREEN, lw=3.4); vec(b, (V, 0), xy(q1), '', PURPLE, lw=3.4); vec(b, xy(q1), xy(E), '', ORANGE, lw=3.4)
    b.text(V + 5, -4, '$V$ = 398 V', color=BLUE, ha='left', va='center', fontsize=20); b.text(E.real + 5, E.imag + 3, f'$E_f$ = {abs(E):.0f} V', color=GREEN, ha='left', va='center', fontsize=20); b.text(400, 36, f'$jX_qI_q$: {abs(Xq * Iq):.0f} V', color=PURPLE, ha='left', va='center', fontsize=20); b.text(q1.real - 2, q1.imag + 8, f'$jX_dI_d$: {abs(Xd * Id):.0f} V', color=ORANGE, ha='right', va='center', fontsize=20)
    b.add_patch(Rectangle((332, -11), 134, 96, fc='none', ec=GREY, lw=1.4, ls=(0, (4, 3)))); return f

@fig('EE362/B06_torque_solution')
def torque_solution():
    """R2' from the starting torque, X = 5 R2'"""
    V2, ws = 380 ** 2, 2 * np.pi * 750 / 60; R = V2 / (ws * 26 * 236); X = 5 * R; T = lambda s: V2 / ws * (R / s) / ((R / s) ** 2 + X * X); n = np.linspace(0, 749.9, 900); s = 1 - n / 750; print('R', R, 'X', X, 'Tm', T(.2), 'T rated', T(.05), 'start', T(1), 'no load', T(5 / 750), 'Pag', T(.05) * ws)
    f, ax = plot(8.2, 5.8, 'Speed (rpm)', 'Torque (Nm)'); ax.plot(n, T(s), color=RED, lw=3.2); ax.set_xlim(0, 800); ax.set_ylim(0, 720); ax.plot([600, 600], [0, T(.2)], color=GREY, lw=1.3, ls=(0, (4, 3))); ax.plot([750, 750], [0, 660], color=BLUE, lw=1.6, ls=(0, (6, 4))); ax.text(744, 690, '$n_s$ = 750', color=BLUE, ha='center', va='center')
    for x, y, t, o, h in ((0, 236, '236 Nm at start', (14, -20), 'left'), (600, T(.2), f'{T(.2):.0f} Nm, $s_m$ = 0.2', (0, 14), 'right'), (712.5, T(.05), f'712.5 rpm:\n{T(.05):.0f} Nm', (-14, -30), 'right')): ax.plot(x, y, 'o', color=INK, ms=9, zorder=5, clip_on=False); ax.annotate(t, (x, y), o, textcoords='offset points', ha=h, va='center', bbox=dict(fc='white', ec='none', pad=1))
    ax.annotate('', (395, 110), (590, 110), arrowprops=dict(arrowstyle='-|>', color=GREY, lw=2, mutation_scale=16)); ax.text(480, 60, 'stalls', color=GREY, ha='center', va='center'); return f

@fig('EE362/B06_power_solution')
def power_solution():
    """power flow of exercise 3, band widths to scale except that the losses are drawn three times wider"""
    Pin = np.sqrt(3) * 480 * 60 * .85 / 1e3; f, ax = canvas(13, 4.7, (-1.7, 14.6), (-1.55, 4.4)); h = lambda p: p / Pin * 2.4; x = 0; top = 3.4; w = Pin; L = [(2.0, 'stator\ncopper\n2.0', 2.2), (1.8, 'core\n1.8', 3.9), (.7, 'rotor\ncopper\n0.7', 7.2), (.6, 'friction,\nwindage\n0.6', 10.2)]
    ax.add_patch(Rectangle((0, top - h(Pin)), 12.0, h(Pin - 5.1), fc=ORANGE, alpha=.0, lw=0)); bot = top - h(Pin); prev = 0; y = bot
    for p, n, xl in L: ax.add_patch(Rectangle((prev, y), xl - prev + .001, top - y, fc=ORANGE, alpha=.45, lw=0)); wd = h(p) * 3; ax.add_patch(Polygon([(xl - wd, y + .001), (xl, y + .001), (xl, -.05), (xl + .14, -.05), (xl - wd / 2, -.38), (xl - wd - .14, -.05), (xl - wd, -.05)], fc=GREY, alpha=.75, lw=0)); ax.text(xl - wd / 2, -.95, n, ha='center', va='center', fontsize=16, color=INK); y += h(p); prev = xl; print(n.split('\n')[0], Pin - (y - bot) / 2.4 * Pin)
    ax.add_patch(Rectangle((prev, y), 12.2 - prev, top - y, fc=ORANGE, alpha=.45, lw=0)); m = (top + y) / 2; ax.add_patch(Polygon([(12.2, y - .3), (13.1, m), (12.2, top + .3)], fc=ORANGE, alpha=.45, lw=0)); ax.text(-.15, (top + bot) / 2, f'$P_{{in}}$\n{Pin:.1f} kW', ha='right', va='center', fontsize=19); ax.text(13.2, m, '$P_{out}$\n37.3 kW\n50 hp', ha='left', va='center', fontsize=19)
    for xx, t in ((5.75, '$P_{ag}$ = 38.6 kW'), (8.75, '$P_{conv}$ = 37.9 kW')): ax.text(xx, 2.3, t, ha='center', va='center', fontsize=19)
    ax.plot([4.25, 4.25], [bot - .1, top + .45], color=INK, lw=1.4, ls=(0, (5, 4))); ax.text(4.15, top + .65, 'stator', ha='right', va='center', color=GREY); ax.text(4.35, top + .65, 'rotor', ha='left', va='center', color=GREY); return f

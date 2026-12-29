"""EE362/04: armature reaction as waves, torque, load angle, synchronous reactance"""
from kit import *
from A06_lib import rot, cond, midarrow, arcarrow, COPPER
C, S = lambda d: np.cos(np.radians(d)), lambda d: np.sin(np.radians(d)); MU0 = 4e-7 * np.pi
BF, BAR, LAG = 1.0, .5, 50.0                      # rotor field, armature field, current lags E_f by 50 degrees (as in A06: B_ar 90 degrees behind the line of I_a)
Bf = np.array([BF, 0.]); Bar = BAR * np.array([C(-90 - LAG), S(-90 - LAG)]); BR = Bf + Bar

@fig('EE362/B06_ar_waves')
def ar_waves():
    x = np.linspace(-180, 180, 800); f, ax = plt.subplots(figsize=(8.4, 5.4)); ax.axis('off'); m, d = np.hypot(*BR), -np.degrees(np.arctan2(BR[1], BR[0])); print('BR', m, 'delta', d)
    w = lambda v: v[0] * C(x) + v[1] * S(x); ax.plot(x, w(Bf), color=BLUE, lw=3); ax.plot(x, w(Bar), color=RED, lw=2.4); ax.plot(x, w(BR), color=PURPLE, lw=3.4); axis(ax, '', r'$\theta$', x=(-180, 180), y=(-1.05, 1.1)); ax.text(8, 1.36, '$B$', ha='left', va='center')
    for q in (-180, -90, 90, 180): ax.plot([q, q], [-.03, .03], color=INK, lw=1.4); ax.text(q + (6 if abs(q) == 90 else 0), .07 if q == 90 else -.07, f'{q}°'.replace('-', '\u2212'), ha='left' if abs(q) == 90 else 'center', va='bottom' if q == 90 else 'top', fontsize=16)
    ax.plot([0, 0], [1, 1.22], color=BLUE, lw=1.3, ls=(0, (4, 3))); ax.plot([-d, -d], [m, 1.22], color=PURPLE, lw=1.3, ls=(0, (4, 3))); ax.text(-d / 2, 1.24, r'$\delta$', ha='center', va='bottom', fontsize=22); ax.annotate('', (-d, 1.18), (0, 1.18), arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=1.2, mutation_scale=11, shrinkA=0, shrinkB=0))
    ax.text(36, .95, '$B_f$ (rotor)', color=BLUE, ha='left', va='center', fontsize=20); ax.text(-140, .64, '$B_{ar}$', color=RED, ha='right', va='center', fontsize=20) ; ax.text(-62, .8, '$B_R$', color=PURPLE, ha='right', va='center', fontsize=20); vec(ax, (105, .62), (160, .62), '', GREEN, lw=2.6); ax.text(132, .74, 'all move together', color=GREEN, ha='center', va='center', fontsize=16); ax.set_ylim(-1.15, 1.42); return f

@fig('EE362/B06_torque_area')
def torque_area():
    k = 5.2; T = lambda v: rot(v, 90)[0] * k; F, A, R = T(Bf), T(Bar), T(BR); f, ax = canvas(7, 6.6, (-1.9, 4.6), (-.9, 5.7)); o = (0, 0)       # the rotor flux points up, rotation anticlockwise
    ax.add_patch(Polygon([o, F, R], fc='#b9dcbc', ec='none', zorder=0)); vec(ax, o, F, '', BLUE, lw=3.4); vec(ax, F, R, '', RED, lw=3); vec(ax, o, R, '', PURPLE, lw=3.4); vec(ax, o, A, '', RED, lw=1.6, ls=(0, (5, 3))) if False else None
    ax.text(-.4, 3.0, r'$\Phi_f$', color=BLUE, ha='center', va='center', fontsize=24); ax.text(*((F + R) / 2 + [.45, .3]), r'$\Phi_{ar}$', color=RED, ha='center', va='center', fontsize=24); ax.text(*(R * .8 + [.5, -.1]), r'$\Phi_R$', color=PURPLE, ha='center', va='center', fontsize=24); angle(ax, o, 1.15, np.degrees(np.arctan2(R[1], R[0])), 90, r'$\delta$', INK, rl=1.5)
    note(ax, 'area ' + r'$=\frac{1}{2}\Phi_f\Phi_R\sin\delta$', (.62, 2.3), (2.6, .75), color=GREEN, fontsize=20); arcarrow(ax, o, 5.35, 92, 108, GREY, 2); ax.text(-1.05, 5.55, r'$\omega$', color=GREY, ha='center', va='center', fontsize=20); ax.set_ylim(-.3, 5.8); return f

@fig('EE362/B06_delta_cases')
def delta_cases():
    """rotor position relative to the resultant field; the field direction is up, everything turns anticlockwise"""
    f, axs = plt.subplots(2, 2, figsize=(8.4, 8.4), gridspec_kw=dict(hspace=.02, wspace=.02))
    for ax, (d, n, c, t) in zip(axs.flat, ((30, 'Generator', GREEN, r'$\delta>0$'), (-30, 'Motor', RED, r'$\delta<0$'), (90, 'Maximum torque', ORANGE, r'$\delta=\pi/2$'), (0, 'No torque', GREY, r'$\delta=0$'))):
        ax.set_xlim(-3.3, 3.3); ax.set_ylim(-3.1, 3.9); ax.set_aspect('equal'); ax.axis('off'); ax.add_patch(Circle((0, 0), 2.6, fc=STEEL, ec=INK, lw=1.6)); ax.add_patch(Circle((0, 0), 1.95, fc='white', ec=INK, lw=1.6)); q = np.linspace(np.pi / 2 + .6, np.pi / 2 - .6, 30); cap = [(1.75 * np.cos(z), 1.75 * np.sin(z)) for z in q]; T = [(-.5, 1.1), (cap[0][0], 1.2), *cap, (cap[-1][0], 1.2), (.5, 1.1)]
        ax.add_patch(Polygon(rot(T + [(-x, -y) for x, y in T], d), fc=STEEL_SIDE, ec=INK, lw=1.6, joinstyle='round')); [ax.text(*(rot((0, y), d)[0] + (.3 if d == 0 else 0) * np.array([-1, 0])), z, ha='center', va='center', fontsize=17, zorder=6) for y, z in ((1.42, 'N'), (-1.42, 'S'))]
        vec(ax, (0, -1.0), (0, 2.45), '', PURPLE, lw=3.2); ax.text(.62 if d >= 0 else -.66, 2.27, r'$\Phi_R$', color=PURPLE, ha='center', va='center', fontsize=17, zorder=7)
        if d: e = rot((0, 1.0), d)[0]; ax.plot([0, e[0]], [0, e[1]], color=BLUE, lw=2, ls=(0, (4, 3)), zorder=5); arcarrow(ax, (0, 0), .8, 90, 90 + d, INK, 1.7); 
        if d: s = np.sign(d); a0 = 200 if s > 0 else 235; arcarrow(ax, (0, 0), 2.28, a0 + 30 if s > 0 else a0 - 30, a0 if s > 0 else a0 + 5, c, 3); ax.text(*(1.0 * np.array([2.28 * C(a0 + 41 if s > 0 else a0 + 18), 2.28 * S(a0 + 41 if s > 0 else a0 + 18)])), '$T_e$', color=c, ha='center', va='center', fontsize=17)
        arcarrow(ax, (0, 0), 2.85, 128, 152, GREY, 1.8); ax.text(-2.85, 2.05, r'$\omega$', color=GREY, ha='center', va='center', fontsize=17)
        ax.text(0, 3.45, n, ha='center', va='center', fontsize=19, fontweight='bold', color=c); ax.text(0, 2.93, t, ha='center', va='center', fontsize=18)
    return f

@fig('EE362/B06_phasor_ar')
def phasor_ar():
    """fluxes and the voltages they induce, 90 degrees behind; E_f is the reference, I_a lags by 50 degrees; same ratio as the waves"""
    k = 4.0; f, ax = canvas(8.2, 7.4, (-2.7, 5.6), (-2.75, 4.7)); o = (0, 0); I = 2.0 * np.array([C(-LAG), S(-LAG)]); ff = k * np.array([0, 1.]); far = k * BAR * np.array([C(-LAG), S(-LAG)]); fr = ff + far; ef = k * np.array([1., 0]); ear = k * BAR * np.array([C(-90 - LAG), S(-90 - LAG)]); er = ef + ear; print('E_R', np.hypot(*er) / k, np.degrees(np.arctan2(er[1], er[0])))
    vec(ax, o, ff, r'$\Phi_f$', GREEN, off=(-18, -8), lw=3); vec(ax, ff, fr, '', GREEN, lw=3); vec(ax, o, fr, r'$\Phi_R$', GREEN, at=.72, off=(20, -8), lw=3); ax.text(*((ff + fr) / 2 + [.25, .35]), r'$\Phi_{ar}$', color=GREEN, ha='center', va='center', fontsize=20)
    vec(ax, o, ef, r'$E_f$', BLUE, off=(18, 0), lw=3.4); vec(ax, ef, er, '', BLUE, lw=3.4); vec(ax, o, er, '', BLUE, lw=3.4); ax.text(*(er * .74 + [.12, .32]), '$E_R$', color=BLUE, ha='center', va='center', fontsize=20); ax.text(*((ef + er) / 2 + [1.4, -.2]), r'$E_{ar}=-jX_QI_a$', color=BLUE, ha='center', va='center', fontsize=20)
    vec(ax, o, 1.15 * I * .95, '', RED, lw=3); ax.text(*(1.15 * I * .95 + [.3, -.1]), '$I_a$', color=RED, ha='center', va='center', fontsize=20); ax.add_patch(Polygon([(.3, 0), (.3, .3), (0, .3)], fc='none', ec=GREY, lw=1.4, closed=False)); angle(ax, o, 1.25, -30, 0, r'30°', GREY, rl=1.62) if False else None
    ax.text(-2.5, 1.2, 'fluxes', color=GREEN, ha='left', va='center', fontsize=19); ax.text(-2.5, .55, 'voltages: each\n90° behind\nits flux', color=BLUE, ha='left', va='top', fontsize=19); ax.set_ylim(-2.5, 4.5); return f

D, L, P, NK, FR, ZB = 1.2, 6.0, 2, 8.0, 50, 22e3 ** 2 / 500e6
xq = lambda g: 24 * FR * MU0 * D * L * NK ** 2 / (P ** 2 * g) / ZB
@fig('EE362/B06_xq_gap')
def xq_gap():
    g = np.linspace(.04, .2, 300); f, ax = plot(8, 5.8, 'Air gap $g$ (mm)', '$X_Q$ (per unit)'); ax.plot(g * 1e3, xq(g), color=PURPLE, lw=3.2); ax.set_xlim(40, 200); ax.set_ylim(0, 4.6); ax.plot(100, xq(.1), 'o', color=INK, ms=9, zorder=5); print('XQ ohm', xq(.1) * ZB, 'pu', xq(.1), 'Zb', ZB, 'Phi', 2 * D * L / P, 'E', np.sqrt(2) * np.pi * FR * NK * 2 * D * L / P)
    ax.annotate(f'100 mm: {xq(.1):.1f}', (100, xq(.1)), (10, 10), textcoords='offset points'); ax.text(52, .75, 'little field current,\nweak against\nload changes', ha='left', va='center', fontsize=16, color=GREY); ax.text(196, 2.75, 'stiff machine,\nbut much more\nfield current', ha='right', va='center', fontsize=16, color=GREY); return f

@fig('EE362/B06_leakage')
def leakage():
    """main flux across the gap, slot leakage and end-winding leakage"""
    f = plt.figure(figsize=(12.6, 5)); a = f.add_axes([0, 0, .5, 1]); b = f.add_axes([.5, 0, .5, 1]); [(x.set_xlim(-.2, 8.2), x.set_ylim(-1.1, 5.6), x.set_aspect('equal'), x.axis('off')) for x in (a, b)]
    from scipy.interpolate import splprep, splev
    xs = [2.0, 4.0, 6.0]; top = [(0, 4.6), (0, 1.5)]
    for x in xs: top += [(x - .22, 1.5), (x - .22, 1.75), (x - .48, 1.95), (x - .48, 3.3), (x + .48, 3.3), (x + .48, 1.95), (x + .22, 1.75), (x + .22, 1.5)]
    a.add_patch(Polygon(top + [(8, 1.5), (8, 4.6)], fc=STEEL, ec=INK, lw=1.7)); a.add_patch(Rectangle((0, 0), 8, 1.0, fc=STEEL_SIDE, ec=INK, lw=1.7)); a.text(4, .66, 'rotor', ha='center', va='center'); a.text(.25, 4.28, 'stator', ha='left', va='center')
    for x in xs: [cond(a, x + u, y, .2, 1, RED, 3) for u in (-.23, .23) for y in (2.2, 2.62, 3.04)]
    def loop(ax, X, Y, c, lw=2.2, per=1): q = splev(np.linspace(0, 1, 300), splprep([X, Y], s=0, per=per)[0]); ax.plot(q[0], q[1], color=c, lw=lw, zorder=4); return q
    X = [1.0, 1.0, 1.0, 1.4, 4, 6.6, 7.0, 7.0, 7.0, 6.6, 4, 1.4, 1.0]; Y = [2.6, 1.6, .8, .38, .28, .38, .8, 1.6, 2.6, 3.75, 4.0, 3.75, 2.6]; q = loop(a, X, Y, BLUE, 2.6); midarrow(a, (1.0, 1.6), (1.0, .9), .5, BLUE); midarrow(a, (7.0, .9), (7.0, 1.6), .5, BLUE)
    for x in xs:                                                   # out of the page: anticlockwise, so the flux crosses the slot below the conductors from left to right
        for dy, dx in ((0, 0), (.18, .1)): loop(a, [x - .7 - dx, x, x + .7 + dx, x + .75 + dx, x, x - .75 - dx, x - .7 - dx], [2.0 - dy, 1.86 - dy * 1.1, 2.0 - dy, 3.2 + dy, 3.5 + dy, 3.2 + dy, 2.0 - dy], PURPLE, 1.7)
        midarrow(a, (x - .3, 1.86), (x + .3, 1.86), .5, PURPLE, size=11)
    a.text(4, 5.1, 'slots', ha='center', va='center', fontsize=20, fontweight='bold'); a.text(4, -.45, 'main flux: crosses the gap', color=BLUE, ha='center', va='center', fontsize=18); a.text(4, -.92, 'leakage: closes around the slot', color=PURPLE, ha='center', va='center', fontsize=18)
    b.add_patch(Rectangle((2, 2.3), 4, 1.9, fc=STEEL, ec=INK, lw=1.7)); [b.plot([x, x], [2.3, 4.2], color=GREY, lw=.8) for x in np.arange(2.3, 6, .3)]; b.add_patch(Rectangle((1.9, .55), 4.2, 1.35, fc=STEEL_SIDE, ec=INK, lw=1.7)); b.add_patch(Rectangle((.2, .55), 7.6, .5, fc=STEEL_SIDE, ec=INK, lw=1.7)); b.add_patch(Rectangle((1.91, .57), 4.18, .5, fc=STEEL_SIDE, ec='none'))
    for s in (1, -1):
        m = lambda x: 4 + s * x; b.add_patch(Polygon([(m(2), 2.38), (m(2.5), 2.38), (m(3.15), 3.15), (m(3.0), 3.45), (m(2.75), 3.4), (m(2.35), 2.85), (m(2), 2.85)], fc=ORANGE, ec=INK, lw=1.5, joinstyle='round', zorder=3))
        for r in (.62, .88): t = np.linspace(0, 2 * np.pi, 100); b.plot(m(2.72) + r * .85 * np.cos(t), 2.92 + r * np.sin(t), color=PURPLE, lw=1.8, zorder=4)
        midarrow(b, (m(2.6), 2.92 + .88), (m(2.6) + .3 * s, 2.92 + .88), .5, PURPLE, size=11)
    b.text(4, 3.35, 'stator', ha='center', va='center', bbox=dict(fc=STEEL, ec='none', pad=2)); b.text(4, 1.2, 'rotor', ha='center', va='center'); b.text(4, 5.1, 'end windings', ha='center', va='center', fontsize=20, fontweight='bold'); b.text(4, -.45, 'leakage: closes in the air', color=PURPLE, ha='center', va='center', fontsize=18); return f

@fig('EE362/B06_occ_scc')
def occ_scc():
    """open- and short-circuit characteristic of the example machine, field current in per unit of the air-gap line at rated voltage"""
    G, st = .1, lambda B: 100 * B + 20 * B ** 9; e = np.linspace(0, 1.3, 600); If = (e * G / MU0 + st(1.7 * e) * 1.5) / (G / MU0); Xs = xq(.1) + .15; k = np.interp(1, e, If); isc = k / Xs; print('Xs unsat', Xs, 'If0', k, 'Isc', isc, 'Xs sat', 1 / isc, 'If for rated Isc', Xs)
    f, ax = plot(8.4, 6, 'Field current $I_f$ (per unit)', 'Voltage, current (per unit)'); ax.plot([0, 1.3], [0, 1.3], color=GREY, lw=2, ls=(0, (6, 4))); ax.plot(If, e, color=BLUE, lw=3.2); x = np.array([0, 2.2]); ax.plot(x, x / Xs, color=RED, lw=3.2); ax.set_xlim(0, 2.2); ax.set_ylim(0, 1.45)
    ax.plot([k, k], [0, 1], color=INK, lw=1.3, ls=(0, (4, 3))); ax.plot(k, 1, 'o', color=BLUE, ms=9, zorder=5); ax.plot(k, isc, 'o', color=RED, ms=9, zorder=5); ax.annotate('1.00', (k, 1), (12, -12), textcoords='offset points', color=BLUE); ax.annotate(f'{isc:.2f}', (k, isc), (12, -14), textcoords='offset points', color=RED)
    ax.text(1.62, 1.1, 'open circuit: $E_f$', color=BLUE, ha='left', va='center') if False else ax.text(1.9, 1.22, 'open circuit: $E_f$', color=BLUE, ha='center', va='center'); ax.text(1.72, .62, 'short circuit: $I_{sc}$', color=RED, ha='center', va='center'); ax.text(1.08, 1.37, 'air-gap line', color=GREY, ha='right', va='center'); return f

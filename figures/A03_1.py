from A03_h import *

BT, BO, BS = (-1.6, 13.6, -.3, 4.4), (-1.2, 6.6, -.3, 4.2), (-1.3, 9.8, -.3, 3.7)
def test_circuit(ax, short):
    """instruments and transformer of the open- and short-circuit test"""
    for y in (0, 3): wire(ax, (-.4, y), (8.4, y))
    ax.add_patch(Circle((2.7, 2.72), .92, fc='white', ec=INK, lw=2.2, zorder=2)); T(ax, 2.7, 3.98, 'Wattmeter')
    ax.plot([1.78, 3.62], [3, 3], color='white', lw=4, zorder=2.5); ind(ax, (1.7, 3), (3.7, 3), L=.9, n=4); wire(ax, (2.0, 3), (2.0, 2.35)); res(ax, (2.0, 2.35), (3.55, 2.35), L=.9, h=.14)
    wire(ax, (3.55, 2.35), (3.75, 2.35), (3.75, 0)); dot(ax, (2.0, 3), (3.75, 0), (.55, 3), (.55, 0), ms=7)
    wire(ax, (.55, 0), (.55, 3)); meter(ax, .55, 1.5, 'V', .5); meter(ax, 5.3, 3, 'A', .5)
    ind(ax, (8.4, 3), (8.4, 0), L=2.4, n=6, side=1); ind(ax, (9.6, 3), (9.6, 0), L=2.4, n=6, side=-1)
    for x in (8.93, 9.07): wire(ax, (x, .25), (x, 2.75))
    T(ax, 9, 3.6, '$T_1$', fontsize=20); term(ax, (-.4, 0), (-.4, 3)); T(ax, -.95, 1.5, '$V_1$', BLUE); ar(ax, (-.15, 3), (.3, 3), RED); 
    if short:
        T(ax, .05, 3.45, '$I_{sc}$', RED); wire(ax, (9.6, 3), (12.2, 3), (12.2, 0), (9.6, 0)); T(ax, 12.4, 1.5, 'Short circuit', ha='left'); T(ax, 7.3, 1.5, 'High\nvoltage\nside'); T(ax, 10.75, 1.5, 'Low\nvoltage\nside')
    else:
        T(ax, .05, 3.45, '$I_0$', RED); term(ax, (12.2, 3), (12.2, 0)); wire(ax, (9.6, 3), (12.1, 3)); wire(ax, (9.6, 0), (12.1, 0)); T(ax, 12.6, 1.5, '$E_2 = V_2$', BLUE, ha='center'); T(ax, 7.3, 1.5, 'Low\nvoltage\nside'); T(ax, 10.75, 1.5, 'High\nvoltage\nside')
@fig('EE361/Short_Circuit_test')
def short_test(): f, ax = cv(*BT, .6); test_circuit(ax, True); return f
@fig('EE361/A03_open_circuit_test')
def open_test(): f, ax = cv(*BT, .6); test_circuit(ax, False); return f

@fig('EE361/A03_thevenin')
def thevenin():
    f, ax = cv(-.3, 12.8, -1.5, 3, .65)
    for x in (0, 7.2):
        box(ax, x, 0, 2.4, 2.4, 'Linear\ncircuit', fill=SOFT, lw=2.2)
        for y in (.4, 2): wire(ax, (x + 2.4, y), (x + 4, y))
    term(ax, (4, 2), (4, .4)); T(ax, 4, 1.62, '+', BLUE); T(ax, 4, 1.2, '$v_{oc}$', BLUE, fontsize=20); T(ax, 4, .78, M, BLUE)
    wire(ax, (11.2, 2), (12, 2), (12, .4), (11.2, .4)); term(ax, (11.2, 2), (11.2, .4)); tip(ax, (12, 1.5), (12, .9), RED, ms=24); T(ax, 12.5, 1.2, '$i_{sc}$', RED, fontsize=20)
    T(ax, 2, -.8, 'Open circuit:  $v_{Th} = v_{oc}$', fontsize=19); T(ax, 9.6, -.8, 'Short circuit:  $R_{Th} = v_{oc}\\,/\\,i_{sc}$', fontsize=19); return f

@fig('EE361/A03_oc_equivalent')
def oc_eq():
    f, (a, ax) = cvs([BT, BO], s=.5); test_circuit(a, False)
    term(ax, (0, 0), (0, 3.4), (6, 0), (6, 3.4)); wire(ax, (.1, 3.4), (5.9, 3.4)); wire(ax, (.1, 0), (5.9, 0)); wire(ax, (3.4, 3.4), (3.4, 2.9)); wire(ax, (3.4, .5), (3.4, 0)); wire(ax, (2.2, 2.9), (4.6, 2.9)); wire(ax, (2.2, .5), (4.6, .5))
    ind(ax, (2.2, 2.9), (2.2, .5), L=1.3, side=1); res(ax, (4.6, 2.9), (4.6, .5)); dot(ax, (3.4, 3.4), (3.4, 0)); T(ax, 1.55, 1.7, '$X_m$'); T(ax, 5.15, 1.7, '$R_c$')
    tip(ax, (.9, 3.4), (1.5, 3.4), RED); T(ax, 1.2, 3.8, '$I_0$', RED); tip(ax, (2.2, 2.9), (2.2, 2.3), RED); T(ax, 1.75, 2.55, '$I_m$', RED); tip(ax, (4.6, 2.9), (4.6, 2.3), RED); T(ax, 5.05, 2.55, '$I_c$', RED)
    ar(ax, (0, .3), (0, 3.1), BLUE, 1.8); T(ax, -.55, 1.7, '$V_1$', BLUE); return f

@fig('EE361/A03_sc_equivalent')
def sc_eq():
    f, (a, ax) = cvs([BT, BS], False, .4, .6); test_circuit(a, True)
    term(ax, (0, 0), (0, 2.8)); wire(ax, (.1, 2.8), (1.3, 2.8)); res(ax, (1.3, 2.8), (3.1, 2.8)); ind(ax, (3.1, 2.8), (5, 2.8)); ind(ax, (5, 2.8), (6.9, 2.8)); res(ax, (6.9, 2.8), (8.7, 2.8)); wire(ax, (8.7, 2.8), (9.3, 2.8), (9.3, 0), (.1, 0))
    for x, s in ((2.2, '$R_1$'), (4.05, "$X_{L1}$"), (5.95, "$X'_{L2}$"), (7.8, "$R'_2$")): T(ax, x, 3.35, s)
    tip(ax, (.35, 2.8), (1, 2.8), RED); T(ax, .65, 3.25, '$I_{sc}$', RED); ar(ax, (0, .3), (0, 2.5), BLUE, 1.8); T(ax, -.6, 1.4, '$V_{sc}$', BLUE)
    T(ax, 4.9, 1.4, "$R_{eq} = R_1 + R'_2$,   $X_{eq} = X_{L1} + X'_{L2}$", GREY); return f

@fig('EE361/voltage_regulation')
def vreg():
    R, X = 1.056, 4.029                                                       # per cent, the 1000 VA transformer of the example
    f, ax = plot(8.4, 5.6, grid=False); q = np.linspace(-np.pi / 2, np.pi / 2, 800); pos = np.sign(q) * (1 - np.cos(q)); v = R * np.cos(q) + X * np.sin(q)
    ax.axis('off'); ax.set_xlim(-1.35, 1.35); ax.set_ylim(-5.1, 5.4); ax.plot(pos, v, color=RED, lw=3)
    ar(ax, (-1.2, 0), (1.3, 0), lw=1.6); ar(ax, (0, -4.9), (0, 5.3), lw=1.6)
    for x, s in ((-1, '0'), (-.5, '0.5'), (.5, '0.5'), (1, '0')): ax.plot([x, x], [-.1, .1], color=INK, lw=1.4); ax.text(x + (.05 if x == -1 else 0), .22 if x < 0 else -.25, s, ha='left' if x == -1 else 'center', va='bottom' if x < 0 else 'top', fontsize=15)
    for y in (-4, -3, -2, -1, 1, 2, 3, 4): ax.plot([-.018, .018], [y, y], color=INK, lw=1.4)
    for y in (-4, -2, 2, 4): ax.text(.04 if y < 0 else -.04, y, f'{y}'.replace('-', M), ha='left' if y < 0 else 'right', va='center', fontsize=15)
    ax.plot([-1, -1], [0, v[0]], color=GREY, ls=(0, (4, 4)), lw=1.4); ax.text(-.1, 5.1, '% Regulation', ha='right', va='center', color=RED); ax.text(.06, -.28, '1', ha='left', va='top', fontsize=15)
    ax.text(.62, -1.1, 'power factor', ha='center', va='center'); ax.text(1.1, -1.1, 'lagging', ha='center', va='center', color=BLUE); ax.text(-1.1, .95, 'leading', ha='center', va='center', color=BLUE); return f

@fig('EE361/A03_regulation_phasors')
def phasors():
    f, axs = plt.subplots(1, 3, figsize=(12.6, 4.1), gridspec_kw=dict(wspace=.05)); R, X, L = .13, .42, 5.
    for ax, q, s in zip(axs, (-np.arccos(.7), 0, np.arccos(.7)), ('pf = 0.7 lagging', 'pf = 1', 'pf = 0.7 leading')):
        ax.set_aspect('equal'); ax.axis('off'); ax.set_xlim(-.4, 7.4); ax.set_ylim(-3.5, 2.9); i = np.exp(1j * q); a = L; b = a + L * R * i; c = b + 1j * L * X * i; P = lambda z: (z.real, z.imag)
        vec(ax, (0, 0), P(2.7 * i), '$I_R$', RED, off={1: (-2, 15), 0: (-14, -17), -1: (-24, 0)}[int(np.sign(q))]); vec(ax, (0, 0), (L, 0), '$V_R$', BLUE, at=.8, off=(0, -17)); vec(ax, (L, 0), P(b), '', ORANGE); vec(ax, P(b), P(c), '', GREEN); vec(ax, (0, 0), P(c), '$V_S$', BLUE, at=.62 if q <= 0 else .8, off=(-8, 17))
        m, n = (a + b) / 2, (b + c) / 2; o = {-1: ((0, -24), (30, -8)), 0: ((2, -17), (32, 0)), 1: ((28, -8), (24, 14))}[int(np.sign(q))]
        for z, t, w, col in ((m, '$I_R R$', o[0], ORANGE), (n, '$I_R X_L$', o[1], GREEN)): ax.annotate(t, P(z), w, textcoords='offset points', color=col, ha='center', va='center')
        if q: angle(ax, (0, 0), 1.3, 0, np.degrees(q), r'$\varphi$', rl=1.65)
        T(ax, 3.4, -3.1, s)
    return f

@fig('EE361/transformer_efficiency')
def eff1():
    f, ax = plot(9, 4.9, 'Load current', 'Efficiency', False); x = np.linspace(0, 2.3, 400); ax.set_xticks([]); ax.set_yticks([]); pc, r = .28, .28
    for p, c, s in ((1, RED, 'Unity power factor'), (.8, ORANGE, '0.8 lagging power factor'), (.6, BLUE, '0.6 lagging power factor')): y = x * p / (x * p + pc + r * x * x); ax.plot(x, y, color=c); ax.text(2.36, y[-1], s, color=c, va='center')
    ax.set_xlim(0, 2.6); ax.set_ylim(0, .75); ax.plot([1, 1], [0, .72], color=GREY, ls=(0, (5, 4)), lw=1.6)
    for a in (dict(xy=(1.02, 0), xytext=(.98, 0)), dict(xy=(0, 1.04), xytext=(0, .98))): ax.annotate('', **a, xycoords='axes fraction', arrowprops=dict(arrowstyle='-|>', color=INK, mutation_scale=17, shrinkA=0, shrinkB=0))
    return f

@fig('EE361/transformer_efficiency2')
def eff2():
    f, ax = plot(6.6, 5.8, '% Load', '', False); x = np.linspace(0, 2.1, 400); ax.set_xticks([]); ax.set_yticks([]); pc, r = .28, .28; e = x / (x + pc + r * x * x); m = 1 / (1 + pc + r); S = .24
    ax.plot(x, e / m, color=BLUE); ax.plot(x, S * x * x, color=RED); ax.plot(x, 0 * x + S, color=ORANGE); ax.set_xlim(0, 2.3); ax.set_ylim(0, 1.15)
    ax.plot([0, 1], [1, 1], color=GREY, ls=(0, (5, 4)), lw=1.5); ax.plot([1, 1], [0, 1], color=GREY, ls=(0, (5, 4)), lw=1.5); ax.plot(1, 1, 'o', color=BLUE, ms=8); ax.plot(1, S, 'o', color=INK, ms=8, zorder=5)
    ax.text(.05, 1.04, 'Maximum efficiency', color=BLUE, va='bottom'); ax.text(1.35, .885, 'Efficiency', color=BLUE, va='center'); ax.text(1.5, .66, 'Copper\nloss', color=RED, va='center', ha='right'); ax.text(.12, S + .02, 'Core loss', color=ORANGE, va='bottom')
    ax.annotate('Load at\nmax $\\eta$', (1, 0), (1.25, .1), va='center', arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.3)); ax.text(-.055, .3, 'Power loss', color=RED, rotation=90, ha='right', va='center'); ax.text(-.055, .78, 'Efficiency', color=BLUE, rotation=90, ha='right', va='center')
    for a in (dict(xy=(1.03, 0), xytext=(.98, 0)), dict(xy=(0, 1.04), xytext=(0, .98))): ax.annotate('', **a, xycoords='axes fraction', arrowprops=dict(arrowstyle='-|>', color=INK, mutation_scale=17, shrinkA=0, shrinkB=0))
    return f

@fig('EE361/A03_ei_transformer')
def ei():
    f, ax = cv(-3.4, 12, -.3, 6.6, .6); D = (1.05, .78); w = 1.1
    solid(ax, [(0, 0), (7.4, 0), (7.4, 5.4), (0, 5.4)], [[(w, w), (2.6, w), (2.6, 5.4 - w), (w, 5.4 - w)], [(4.8, w), (6.3, w), (6.3, 5.4 - w), (4.8, 5.4 - w)]], D)
    for k in range(1, 12):
        q = k / 12; a, b = q * D[0], q * D[1]; ax.plot([a, 7.4 + a], [5.4 + b] * 2, color=GREY, lw=.7, zorder=2.05); ax.plot([7.4 + a] * 2, [b, 5.4 + b], color=GREY, lw=.7, zorder=2.05)
    _, h2 = coil3d(ax, 2.6, 2.2, 2.75, 4.1, 5, D, ORANGE, 5, lead=4.1); _, h1 = coil3d(ax, 2.6, 2.2, 1.15, 2.5, 5, D, BLUE, 5, lead=4.1)
    T(ax, -1.7, 3.65, 'Secondary', ORANGE, ha='right'); T(ax, -1.7, 2.05, 'Primary', BLUE, ha='right')
    note(ax, 'Laminated\nE-I core', (8.1, 3.6), (9.3, 4.6), ha='left', zorder=9); note(ax, 'Bare surface\ncools the losses:\nno oil, no fins', (8.3, 1.6), (9.3, 1.7), ha='left', zorder=9); return f

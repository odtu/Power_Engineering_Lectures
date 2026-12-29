from A14_lib import *

@fig('EE464/wind_turbine_control_1')
def wind1():
    f, ax = cv(-.5, 18.6, -1, 10.4, .69); from matplotlib.patches import Ellipse; G = '#e3e6ea'
    slash = lambda x, y: [L(ax, (x + d - .08, y - .16), (x + d + .08, y + .16), lw=1.5) for d in (-.12, 0, .12)]
    ax.add_patch(Polygon([(-.2, 7.86), (.35, 7.86), (.35, 7.7), (.75, 8.0), (.35, 8.3), (.35, 8.14), (-.2, 8.14)], fc='white', ec=INK, lw=1.6)); T(ax, .15, 8.75, 'wind')
    for y in (8.95, 7.05): ax.add_patch(Ellipse((1.38, y), .3, 1.75, fc=STEEL_TOP, ec=INK, lw=1.8, zorder=4))
    L(ax, (1.38, 8), (2.42, 8)); ax.add_patch(Circle((1.38, 8), .15, fc=INK, zorder=6)); ax.add_patch(Circle((2.42, 8.0), .2, fc='white', ec=INK, lw=2, zorder=4)); ax.add_patch(Circle((2.42, 8.52), .32, fc='white', ec=INK, lw=2, zorder=4)); T(ax, 2.5, 9.45, 'drive\ntrain')
    L(ax, (2.74, 8.52), (3.2, 8.52), lw=3); ax.add_patch(Circle((4.05, 8.5), .86, fc='white', ec=INK, lw=2.4, zorder=4)); ax.add_patch(Circle((4.05, 8.5), .66, fc='white', ec=INK, lw=2, zorder=4)); T(ax, 4.05, 8.68, 'G', fs=20); q = np.linspace(-1, 1, 40); ax.plot(4.05 + .25 * q, 8.22 + .1 * np.sin(np.pi * q), color=INK, lw=1.8, zorder=8); T(ax, 4.05, 9.75, 'DFIG')
    L(ax, (4.91, 8.5), (13.4, 8.5), lw=2.6); slash(9, 8.5); dots(ax, (13.05, 8.5)); T(ax, 13.5, 9.55, 'Transformer')
    for x in (13.94, 14.52): ax.add_patch(Circle((x, 8.5), .55, fc='none', ec=INK, lw=2.4, zorder=4))
    L(ax, (15.07, 8.5), (17.05, 8.5), lw=2.6); slash(15.45, 8.5); L(ax, (17.05, 7.3), (17.05, 9.7), lw=4); T(ax, 17.6, 8.5, 'grid'); ax.add_patch(Ellipse((16.1, 8.5), .28, .75, fc='none', ec=INK, lw=1.6, ls='--', zorder=5)); T(ax, 16.1, 9.75, 'Grid\nConnection\nPoint', fs=16)
    L(ax, (4.05, 7.64), (4.05, 6.5), (5.1, 6.5), lw=2.6); slash(4.55, 6.5)
    for x, a, b, n in ((6.1, 'AC', 'DC', 'Rotor Side\nConverter'), (10.1, 'DC', 'AC', 'Network Side\nConverter')):
        bx(ax, x, 6.45, 2.0, 1.55, z=2); L(ax, (x + 1, 7.225), (x + .35, 6.72), lw=1.2, color=GREY, z=4.5); L(ax, (x - .35, 6.18), (x - 1, 5.675), lw=1.2, color=GREY, z=4.5); T(ax, x - .66, 6.95, a, fs=16); T(ax, x + .66, 5.95, b, fs=16); T(ax, x, 7.75, n, fs=16)
        igbt(ax, x + .02, 6.98, 5.92, 'l', .72, node=False, dgap=.5)
    for y in (6.95, 5.95): L(ax, (7.1, y), (9.1, y))
    cap(ax, (8.1, 5.95), (8.1, 6.95)); L(ax, (11.1, 6.5), (11.4, 6.5)); ind(ax, (11.4, 6.5), (12.6, 6.5), .95); L(ax, (12.6, 6.5), (13.05, 6.5), (13.05, 8.5), lw=2.4); T(ax, 12, 7.1, 'Filter')
    ax.add_patch(FancyBboxPatch((3.95, 2.42), 8.4, 2.95, boxstyle='round,pad=0,rounding_size=.15', fc='none', ec=GREY, lw=1.6, ls=(0, (5, 4)), zorder=1)); T(ax, 8.1, 4.85, 'Generator\nControl Level')
    for x, n in ((6.1, 'Rotor Side\nConverter\nControl'), (10.1, 'Network Side\nConverter\nControl')):
        bx(ax, x, 3.65, 2.9, 1.6, n, GREY, G, 16, r=.3); ax.add_patch(Polygon([(x - .13, 4.47), (x - .13, 5.3), (x - .27, 5.3), (x, 5.64), (x + .27, 5.3), (x + .13, 5.3), (x + .13, 4.47)], fc='white', ec=INK, lw=1.5, zorder=5))
    for x, n, l in ((5.3, r'$PF_{gen}^{ref}$', '-'), (6.85, r'$T_{gen}^{ref}$', '-'), (9.55, r'$Q_{grid}^{ref}$', '--'), (11.0, r'$V_{DC}^{ref}$', '--')):
        ar(ax, (x, 1.28), (x, 2.83), ls=l, lw=1.8); T(ax, x + .12, 1.87, n, ha='left', fs=17)
    ax.add_patch(FancyBboxPatch((.5, -.7), 7.6, 1.98, boxstyle='round,pad=0,rounding_size=.3', fc=G, ec=GREY, lw=1.6, ls=(0, (5, 4)), zorder=1)); bx(ax, 2.4, .48, 2.9, .85, 'Power Control'); bx(ax, 6.3, .48, 2.9, .85, 'Speed Control'); ar(ax, (3.87, .48), (4.83, .48), style='<|-|>', ls='--', lw=1.6); T(ax, 4.3, -.33, 'Wind Turbine Control Level')
    ar(ax, (1.38, 1.28), (1.38, 6.1)); T(ax, 1.05, 4.4, r'$\theta$', fs=20); L(ax, (2.95, 8.5), (2.95, 1.7), ls='--', lw=1.8); ar(ax, (2.95, 1.8), (2.95, 1.28), lw=1.8); T(ax, 2.85, 4.4, r'$\Omega_{gen}^{meas}$', ha='right', fs=18)
    L(ax, (16.1, 8.1), (16.1, .8), (8.4, .8), ls='--', lw=1.8); ar(ax, (8.5, .8), (8.12, .8), lw=1.8); T(ax, 12.6, 1.2, r'$P_{grid}^{meas}$', fs=18); L(ax, (13.4, -.3), (8.4, -.3), ls='--', lw=1.8); ar(ax, (8.5, -.3), (8.12, -.3), lw=1.8); T(ax, 12.6, .1, r'$P_{grid}^{ref}$', fs=18); return f

def _feedback(ax, y0=0):
    """buck converter with voltage feedback"""
    Y = lambda v: v + y0; t, b = Y(6.7), Y(3.5)
    src(ax, (6.6, b), (6.6, t)); T(ax, 6.0, Y(5.1), '$V_s$', BLUE, ha='right', fs=19); T(ax, 6.25, Y(5.85), '+', BLUE); T(ax, 6.25, Y(4.35), '\u2212', BLUE)
    sw(ax, (6.6, t), (10.3, t), 1.25, arrow=True); L(ax, (6.6, b), (14.85, b)); dio(ax, (10.3, b), (10.3, t)); L(ax, (10.3, t), (11.2, t)); ind(ax, (11.2, t), (13.0, t), 1.1); L(ax, (13, t), (16.2, t)); cap(ax, (13.5, Y(5.2)), (13.5, t)); res(ax, (13.5, b), (13.5, Y(5.2)), 1.0); res(ax, (14.85, b), (14.85, t), 1.0); dots(ax, (10.3, t), (10.3, b), (13.5, t), (13.5, b), (14.85, t))
    dash(ax, 7.35, 10.75, Y(2.8), Y(7.65)); dash(ax, 11.0, 15.5, Y(2.8), Y(7.65)); T(ax, 9.05, Y(8), 'Switch'); T(ax, 13.25, Y(8), 'Filter and Load'); T(ax, 16.0, Y(7.1), '$V_o$', BLUE, fs=19)
    bx(ax, 8.6, Y(5.5), 1.7, .75, 'Driver'); L(ax, (8.45, Y(5.88)), (8.45, Y(6.55)), ls=(0, (2, 2))); bx(ax, 7.0, Y(2.1), 1.7, .8, 'PWM'); L(ax, (7.85, Y(2.1)), (8.6, Y(2.1)), (8.6, Y(3.38))); th = np.linspace(-np.pi / 2, np.pi / 2, 20); L(ax, *zip(8.6 + .12 * np.cos(th), b + .12 * np.sin(th))); L(ax, (8.6, b + .12), (8.6, Y(5.12)))
    p, m = opamp(ax, 5.45, Y(2.1), 1.25, '+'); dash(ax, 3.2, 5.7, Y(.75), Y(3.5)); L(ax, (5.45, Y(2.1)), (6.15, Y(2.1))); L(ax, p, (1.85, p[1])); batt(ax, (1.85, Y(1.0)), (1.85, p[1]), 1.0); gnd(ax, 1.85, Y(1.0)); T(ax, 1.35, Y(1.85), r'$V_{ref}$', BLUE, ha='right', fs=19); T(ax, 1.5, Y(2.45), '+', BLUE); T(ax, 1.5, Y(1.25), '\u2212', BLUE)
    L(ax, m, (2.9, m[1]), (2.9, Y(.35)), (16.2, Y(.35)), (16.2, t))
def _blocks(ax, y=0):
    T(ax, .1, y, r'$V_{ref}$', BLUE, fs=19); ar(ax, (.6, y), (1.35, y)); summer(ax, 1.65, y, .3); T(ax, 1.5, y + .01, '+', fs=14); T(ax, 1.68, y - .15, '\u2212', fs=14)
    X = [(3.6, 2.45, 'Compensated\nError\nAmplifier'), (6.8, 2.0, 'PWM'), (9.9, 2.0, 'Switch'), (13.1, 2.0, 'Filter and\nLoad')]
    for x, w, s in X: bx(ax, x, y, w, 1.45, s, fs=15)
    for a, b, s, c in ((1.95, 2.37, '', INK), (4.83, 5.8, '$v_c$', INK), (7.8, 8.9, '$d$', INK), (10.9, 12.1, '$V_s d$', BLUE), (14.1, 15.7, '', INK)): ar(ax, (a, y), (b, y)); T(ax, (a + b) / 2 - .06, y + .38, s, c, fs=18)
    T(ax, 15.6, y + .38, '$v_o$', BLUE, fs=19); ar(ax, (9.9, y + 1.6), (9.9, y + .73)); T(ax, 9.9, y + 1.95, '$V_s$', BLUE, fs=19); dots(ax, (14.8, y)); L(ax, (14.8, y), (14.8, y - 1.5), (1.65, y - 1.5)); ar(ax, (1.65, y - 1.5), (1.65, y - .3))
@fig('EE464/buck_controller')
def buck_controller(): f, ax = cv(.2, 16.7, .1, 8.4, .76); _feedback(ax); return f
@fig('EE464/buck_control_blocks')
def buck_control_blocks(): f, ax = cv(-.5, 16.1, -1.8, 2.4, .76); _blocks(ax); return f
@fig('EE464/buck_feedback')
def buck_feedback(): f, ax = cv(-.5, 16.7, -6.1, 8.4, .63); _feedback(ax); T(ax, 9.5, -.3, '(a)', fs=16); _blocks(ax, -3.4); T(ax, 8.5, -5.6, '(b)', fs=16); return f

def _dc(ax, x0, x1, xm, t=3.6, b=0):
    """ideal transformer that also carries dc, between the rails t and b"""
    p, q, r, s = trafo(ax, xm, (t + b) / 2, 2.1, 1.0, 5, core=False); L(ax, (x0, t), (p[0], t), p); L(ax, (x0, b), (q[0], b), q); L(ax, (x1, t), (r[0], t), r); L(ax, (x1, b), (s[0], b), s)
@fig('EE464/buck_average')
def buck_average():
    f, ax = cv(-.7, 13.2, -.5, 5.3, .84); t = 3.6
    sw(ax, (0, t), (3.4, t), 1.4, arrow=True); L(ax, (3.4, t), (4.6, t)); L(ax, (0, 0), (4.6, 0)); dio(ax, (3.4, 0), (3.4, t), 1.3); dots(ax, (3.4, t), (3.4, 0))
    _dc(ax, 6.4, 12.2, 9.2); T(ax, 9.2, 4.1, '$1:d$', fs=20)
    for x, s in ((0, '$V_s$'), (4.6, '$v_x$'), (6.4, '$V_s$'), (12.2, '$V_s d$')): T(ax, x, 3.1, '+', BLUE); T(ax, x, .5, '\u2212', BLUE); T(ax, x, 1.8, s, BLUE, fs=20)
    ar(ax, (6.9, 4.0), (7.8, 4.0), RED); T(ax, 7.35, 4.45, '$i_L d$', RED, fs=20); ar(ax, (10.5, 4.0), (11.4, 4.0), RED); T(ax, 10.95, 4.45, '$i_L$', RED, fs=20); return f
def _bucktail(ax, x, t, b):
    ind(ax, (x, t), (x + 1.9, t), 1.1); L(ax, (x + 1.9, t), (x + 4, t), (x + 4, t - .1)); L(ax, (x, b), (x + 4, b)); cap(ax, (x + 2.6, b), (x + 2.6, t)); res(ax, (x + 4, b), (x + 4, t)); dots(ax, (x + 2.6, t), (x + 2.6, b))
@fig('EE464/buck_average2')
def buck_average2():
    f, ax = cv(-1.2, 9.3, -.9, 9.5, .8)
    for o, k in ((5.3, 'a'), (0, 'b')):
        b, t = o, o + 3.2; src(ax, (0, b), (0, t)); T(ax, -.65, b + 1.6, '$V_s$', BLUE, fs=19); T(ax, -.35, b + 2.4, '+', BLUE); T(ax, -.35, b + .8, '\u2212', BLUE); dash(ax, 1.1, 4.4, b - .3, t + .85); _bucktail(ax, 4.6, t, b)
        if k == 'a': sw(ax, (0, t), (3.8, t), 1.2, arrow=True); L(ax, (3.8, t), (4.6, t)); L(ax, (0, b), (4.6, b)); dio(ax, (3.8, b), (3.8, t), 1.1); dots(ax, (3.8, t), (3.8, b))
        else: _dc(ax, 0, 4.6, 2.8, t, b); dots(ax, (2.3, b), (3.3, b)); T(ax, 2.8, t + .32, '$1:D$', fs=18)
        T(ax, 4.3, b - .62, f'({k})', fs=16)
    return f
@fig('EE464/buck_average3')
def buck_average3():
    f, ax = cv(-1.4, 11.3, -.6, 4.9, .92); t = 3.6
    src(ax, (0, 0), (0, t), .95); T(ax, -.75, 1.8, '$V_s$', BLUE, fs=21); T(ax, -.4, 2.65, '+', BLUE); T(ax, -.4, .95, '\u2212', BLUE); L(ax, (0, t), (1.2, t)); L(ax, (0, 0), (9.4, 0)); dep(ax, (1.2, t), (3.2, t), .95, 'i'); dep(ax, (3.2, 0), (3.2, t), 1.0, 'v'); src(ax, (5.9, t), (3.2, t), .95, '+-'); L(ax, (5.9, t), (6.1, t)); ind(ax, (6.1, t), (7.7, t), 1.1); L(ax, (7.7, t), (9.4, t)); cap(ax, (8.0, 0), (8.0, t), 1.1); res(ax, (9.4, 0), (9.4, t), 1.1)
    term(ax, (1.2, t), (1.2, 0)); dots(ax, (3.2, t), (3.2, 0), (8, t), (8, 0)); T(ax, 1.2, t - .4, '$a$', fs=20); T(ax, 3.45, .35, '$p$', fs=20); T(ax, 2.2, 4.35, '$D i_C$', RED, fs=20); ar(ax, (3.2, 4.05), (3.95, 4.05), RED); T(ax, 3.55, 4.4, '$i_C$', RED, fs=20); T(ax, 4.55, 2.85, '0 V')
    T(ax, 1.2, 2.55, '+', BLUE); T(ax, 1.2, .55, '\u2212', BLUE); T(ax, 1.2, 1.6, '$V_{ap}$', BLUE, fs=20); T(ax, 3.85, 1.8, '$D V_{ap}$', BLUE, ha='left', fs=20); dash(ax, .7, 5.6, -.4, 4.75); return f

@fig('EE464/buck_average_results')
def buck_average_results():
    # values recovered from the original curves: D = 0.2, Vs = 10 V, Ts = 0.2 ms, L = 400 uH, C = 400 uF, R = 2 ohm
    Vs, D, Ts, Lo, C, R = 10, .2, .2e-3, 400e-6, 400e-6, 2; N = 70000; dt = 7e-3 / N; t = np.arange(N) * dt
    def run(v):
        i = u = 0; I, U = np.zeros(N), np.zeros(N)
        for k in range(N): I[k], U[k] = i, u; i = max(0, i + dt * (v[k] - u) / Lo); u += dt * (i - u / R) / C
        return I, U
    S = run(np.where(t % Ts < D * Ts, Vs, 0)); A = run(np.full(N, D * Vs)); f, axs = plt.subplots(2, 1, figsize=(10.5, 7.2), sharex=True, gridspec_kw=dict(hspace=.14))
    for ax, (i, u), n in zip(axs, (S, A), ('SWITCHED MODEL', 'AVERAGED MODEL')):
        ax.plot(t * 1e3, i, color=RED, lw=1.8); ax.plot(t * 1e3, u, color=BLUE); ax.set_ylim(0, 4); ax.set_xlim(0, 8); ax.set_yticks([0, 2, 4], ['0', '2.0', '4.0']); ax.set_xticks([0, 2, 4, 6, 8], ['0 s', '2.0 ms', '4.0 ms', '6.0 ms', '8.0 ms']); ax.grid(color=SOFT, lw=1.2); ax.spines[['top', 'right']].set_visible(False); ax.text(4, 3.45, n, ha='center'); ax.text(7, 2.25, 'OUTPUT VOLTAGE', color=BLUE, ha='right'); ax.text(7, .17 if n[0] == 'S' else .45, 'INDUCTOR CURRENT', color=RED, ha='right')
    return f

@fig('EE464/average_models')
def average_models():
    f, ax = cv(-1, 13.2, -10.9, 4.6, .6)
    y = 3.4; term(ax, (2.6, y), (9.8, y), (6.1, -.6)); dep(ax, (2.7, y), (6.1, y), .9, 'i'); L(ax, (6.1, y), (6.6, y)); src(ax, (9.7, y), (6.6, y), 1, '+-'); dep(ax, (6.1, -.5), (6.1, y), .95, 'v'); dots(ax, (6.1, y)); T(ax, 2.6, y + .4, '$a$', fs=19); T(ax, 9.8, y + .4, '$c$', fs=19); T(ax, 6.45, -.6, '$p$', fs=19); T(ax, 4.4, y + .8, '$D i_C$', RED, fs=18); ar(ax, (7.7, y + .6), (8.6, y + .6), RED); T(ax, 8.15, y + .95, '$i_C$', RED, fs=18); T(ax, 8.15, y - .75, '0 V'); T(ax, 6.75, 1.45, '$D v_{ap}$', BLUE, ha='left', fs=18); T(ax, 6.1, -1.15, '(a)', fs=16)
    def cell(o, b, k):
        t = b + 2.9; src(ax, (o, b), (o, t), .85); T(ax, o - .35, b + 2.15, '+', BLUE, fs=15); T(ax, o - .35, b + .75, '\u2212', BLUE, fs=15); L(ax, (o, b), (o + 5.6, b)); cap(ax, (o + 4.7, b), (o + 4.7, t), .85); res(ax, (o + 5.6, b), (o + 5.6, t), .85); L(ax, (o + 4.7, t), (o + 5.6, t)); dots(ax, (o + 4.7, t), (o + 4.7, b)); T(ax, o + 2.8, b - .5, f'({k})', fs=16); Q = lambda x, yy, s: T(ax, o + x, yy, f'${s}$', fs=18)
        if k in 'bd': bx(ax, o + 1.9, t - .75, 1.7, 2.1); L(ax, (o, t), (o + 1.05, t)); Q(1.3, t, 'a')
        if k == 'b': Q(2.5, t, 'c'); Q(1.9, t - 1.5, 'p'); L(ax, (o + 1.9, t - 1.8), (o + 1.9, b)); dots(ax, (o + 1.9, b)); ind(ax, (o + 2.75, t), (o + 4.7, t), .95)
        if k == 'd': Q(2.5, t, 'p'); Q(1.9, t - 1.5, 'c'); ind(ax, (o + 1.9, t - 1.8), (o + 1.9, b), .75); dots(ax, (o + 1.9, b)); L(ax, (o + 2.75, t), (o + 4.7, t))
        if k == 'c': ind(ax, (o, t), (o + 2.05, t), .95); bx(ax, o + 2.9, t - .75, 1.7, 2.1); Q(2.3, t, 'c'); Q(3.5, t, 'p'); Q(2.9, t - 1.5, 'a'); L(ax, (o + 2.9, t - 1.8), (o + 2.9, b)); L(ax, (o + 3.75, t), (o + 4.7, t)); dots(ax, (o + 2.9, b))
        if k == 'e':
            ind(ax, (o, t), (o + 1.7, t), .9); cap(ax, (o + 1.7, t), (o + 3.1, t), .85); ind(ax, (o + 3.1, t), (o + 4.7, t), .9); bx(ax, o + 2.4, t - 1.45, 2.0, 1.5); Q(1.7, t - 1.0, 'a'); Q(3.1, t - 1.0, 'p'); Q(2.4, t - 1.9, 'c'); L(ax, (o + 1.7, t), (o + 1.7, t - .7)); L(ax, (o + 3.1, t), (o + 3.1, t - .7)); L(ax, (o + 2.4, t - 2.2), (o + 2.4, b)); dots(ax, (o + 1.7, t), (o + 3.1, t), (o + 2.4, b))
    cell(0, -5, 'b'); cell(7.2, -5, 'c'); cell(0, -10, 'd'); cell(7.2, -10, 'e'); return f

@fig('EE464/buck_small_signal')
def buck_small_signal():
    f, ax = cv(-1.4, 8, -.4, 5.5, .95); t = 3.6; L(ax, (-.2, t), (1, t)); L(ax, (-.2, 0), (1, 0)); dep(ax, (1, t), (1, 0), 1.1, 'i'); dep(ax, (1, t), (4.2, t), 1.05, 'v'); L(ax, (4.2, t), (4.4, t)); L(ax, (1, 0), (4.4, 0)); _dc(ax, 4.4, 7.7, 5.4); dots(ax, (1, t), (1, 0))
    T(ax, 1.4, 3.1, '+', BLUE); T(ax, 1.4, .45, '\u2212', BLUE); T(ax, .25, 1.8, r'$I_L \tilde{d}$', RED, ha='right', fs=22); T(ax, 2.6, 4.7, r'$\dfrac{V_s}{D}\,\tilde{d}$', BLUE, fs=22); T(ax, 5.4, 4.05, '$1:D$', fs=20); return f
@fig('EE464/buck_filter_s_domain')
def buck_filter_s():
    f, ax = cv(-.9, 5.8, -.4, 4.9, 1.0); t = 3.9; term(ax, (0, t), (0, 0)); ind(ax, (.1, t), (2.5, t), 1.2); L(ax, (2.5, t), (3.8, t)); L(ax, (.1, 0), (3.8, 0)); cap(ax, (2.5, 0), (2.5, t), 1.1); res(ax, (3.8, 0), (3.8, t), 1.1); dots(ax, (2.5, t), (2.5, 0)); T(ax, 1.3, 4.5, '$sL$', fs=22); T(ax, 1.75, 1.95, r'$\dfrac{1}{sC}$', fs=22); T(ax, 3.35, 1.95, '$R$', fs=22)
    for x, s in ((0, '$v_x(s)$'), (4.75, '$v_o(s)$')): T(ax, x, 3.35, '+', BLUE); T(ax, x, .5, '\u2212', BLUE); T(ax, x, 1.95, s, BLUE, fs=22)
    return f
@fig('EE464/nonideal_RLC')
def nonideal_rlc():
    f, ax = cv(-.9, 7.2, -.4, 4.9, .95); t = 3.9; term(ax, (0, t), (0, 0), (6.2, t), (6.2, 0)); ind(ax, (.1, t), (2.6, t), 1.2); L(ax, (2.6, t), (6.1, t)); L(ax, (.1, 0), (6.1, 0)); cap(ax, (2.6, 1.9), (2.6, t), 1.1); res(ax, (2.6, 0), (2.6, 1.9), 1.1); res(ax, (4.2, 0), (4.2, t), 1.1); dots(ax, (2.6, t), (2.6, 0), (4.2, t), (4.2, 0)); T(ax, 1.3, 4.5, '$sL$', fs=22); T(ax, 1.85, 2.95, r'$\dfrac{1}{sC}$', fs=22); T(ax, 2.1, .95, '$r_C$', fs=22); T(ax, 4.65, 1.95, '$R$', fs=22)
    for x, s in ((0, '$v_x(s)$'), (6.2, '$v_o(s)$')): T(ax, x, 3.35, '+', BLUE); T(ax, x, .5, '\u2212', BLUE); T(ax, x, 1.95, s, BLUE, fs=22)
    return f
@fig('EE464/pwm_variation')
def pwm_variation():
    t = np.linspace(0, 4.35, 8001); c = t % 1; q = np.clip((t - 1.62) / .4, 0, 1); v = .35 + .37 * q * q * (3 - 2 * q); f, (a, b) = waves(2, 11, 2.6, ratios=[1.6, 1]); k = np.where(np.diff(c) < 0)[0]; cc = c.copy(); a.plot(t, cc, color=INK, lw=2); a.plot(t, v, color=BLUE); a.set_ylim(0, 1); axis(a, '', '$t$', x=(0, 4.6)); ymark(a, 1, '$v_p$', x1=4); a.text(4.42, .72, '$v_c$', color=BLUE, va='center')
    b.plot(t, (v > c) * 1., color=RED); b.set_ylim(0, 1); axis(b, '', '$t$', x=(0, 4.6))
    for s in t[1:][np.diff((v > c) * 1.) < 0]: y = np.interp(s, t, v); a.plot([s, s], [0, y], color=GREY, lw=1.1, ls=(0, (4, 4))); a.plot(s, y, 'o', color=RED, ms=6)
    return f

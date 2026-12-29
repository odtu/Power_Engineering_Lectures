from A12_lib import *

@fig('EE463/harmonic_line_traps')
def traps():
    d = circuit(); t = 7; poly(d, (-1, t), (17.6, t)); T(d, 16.8, t + .5, 'Line')
    for x, n in ((0, 5), (3.4, 7), (6.8, 11), (10.2, 13)):
        dot(d, (x, t)); two(d, 'C', (x, t), (x, 5), f'$C_{{{n}}}$', (-.45, 0)); two(d, 'L', (x, 5), (x, 2.6), f'$L_{{{n}}}$', (-.45, 0)); two(d, 'Z', (x, 2.6), (x, .3), f'$R_{{{n}}}$', (-.45, 0)); gnd(d, x, .3)
    x = 14; dot(d, (x, t), (x, 4.9), (x, 1.2)); two(d, 'C', (x, t), (x, 4.9), '$C_1$', (.45, 0)); two(d, 'L', (x, 4.9), (x, 1.2), '$L$', (-.45, 0)); poly(d, (x, 4.9), (x + 2, 4.9)); two(d, 'C', (x + 2, 4.9), (x + 2, 3.2), '$C_2$', (.45, 0)); two(d, 'Z', (x + 2, 3.2), (x + 2, 1.2), '$R$', (.45, 0)); poly(d, (x + 2, 1.2), (x, 1.2), (x, .3)); gnd(d, x, .3); T(d, x + 2.2, .2, 'High-pass filter'); return S(d)

def block120(w, a=np.radians(60)): w = w % (2 * np.pi); return np.where((w > a) & (w < np.pi), 1., np.where(w > a + np.pi, -1., 0.))
IS = 2 * np.sqrt(3) / np.pi * np.cos(np.radians(30))          # fundamental of the rectifier current in phase with the voltage

@fig('EE463/active_filter')
def active():
    f = plt.figure(figsize=(12.6, 5.6)); a0 = f.add_axes([0, .02, .52, .96]); d = circuit(); ys = (7, 5.6, 4.2); xn = (3.6, 2.8, 2)
    for y, x, q in zip(ys, xn, (2.5, 1.75, 1)): poly(d, (.2, y), (5, y)); poly(d, (x, y), (x, q), (5.6, q)); dot(d, (x, y))
    T(d, -.1, 5.6, 'AC\nsupply', 'right'); blk(d, (6.9, 5.6), 3.8, 4, 'Controlled\nrectifier'); blk(d, (11.2, 5.6), 2, 2, 'Load'); blk(d, (7.2, 1.75), 3.2, 2.6, 'Active\nfilter')
    poly(d, (8.8, 7.2), (11.2, 7.2), (11.2, 6.6)); poly(d, (8.8, 4), (11.2, 4), (11.2, 4.6))
    for a, b, n, p in (((1.5, 7), (2.4, 7), '$i_S$', (1.9, 7.5)), ((4, 7), (4.8, 7), '$i_R$', (4.4, 7.5)), ((3.6, 4), (3.6, 3.1), '$i_F$', (4.1, 3.5))): head(d, a, b, .36, RED); T(d, *p, n, color=RED)
    panel(a0, d, (-1.6, 12.4), (-.2, 8.4)); w = np.linspace(0, 2 * np.pi, 3000); e = 2 * np.pi; iR = block120(w); iS = IS * np.sin(w)
    a, b = f.add_axes([.56, .47, .43, .5]), f.add_axes([.56, .04, .43, .34])
    for ax in (a, b): ax.spines[:].set_visible(False); ax.set_xticks([]); ax.set_yticks([])
    a.plot(w, 1.5 * np.sin(w), color=BLUE, lw=1.8); a.plot(w, iR, color=INK); a.plot(w, iS, color=RED); axis(a, '', x=(0, e), y=(-1.5, 1.5)); b.plot(w, iS - iR, color=GREEN); shade(b, w, iS - iR, color=GREEN); axis(b, '$i_F$', x=(0, e), y=(-1, 1), color=GREEN)
    note(a, 'AC voltage', (1.95, 1.39), (3.3, 1.62), BLUE, ha='left'); note(a, '$i_R$', (3.1, .9), (3.75, 1.05), INK); note(a, '$i_S$', (3.75, IS * np.sin(3.75)), (4.8, .5), RED); b.text(2.1, .6, '$i_F = i_S - i_R$', color=GREEN, ha='center', va='center')
    for ax in (a, b):
        for x in (np.pi / 3, np.pi, 4 * np.pi / 3, e): ax.axvline(x, color=GREY, lw=1.1, ls=(0, (4, 4)), zorder=0)
    return f

@fig('EE463/3phase_current_sourced_active_filter')
def csaf():
    d = circuit(); xs, ys, T0, B = (9, 12.4, 15.8), (5.6, 4.6, 3.6), 10.4, -1.2; xc = (3.8, 5, 6.2)
    for y, x, c in zip(ys, xs, xc):
        poly(d, (0, y), (.6, y)); two(d, 'L', (.6, y), (3, y)); poly(d, (3, y), (x, y)); dot(d, (c, y), (x, y)); two(d, 'C', (c, y), (c, 1)); 
        for y0 in (5.6, -1.2):                                       # upper and lower switch, both conduct upwards
            up = y0 > 0; z = 7.1 if up else .3; igbt_up(d, (x, z), 1.8); two(d, 'D', (x, z + .9), (x, z + 2.4)); poly(d, (x, z - .9), (x, y if up else B)); poly(d, (x, z + 2.4), (x, T0 if up else y))
        dot(d, (x, T0), (x, B))
    poly(d, (3.8, 1), (6.2, 1)); dot(d, (5, 1)); poly(d, (xs[0], T0), (18.8, T0)); poly(d, (xs[0], B), (18.8, B)); two(d, 'L', (18.8, T0), (18.8, B)); head(d, (18.8, 8.5), (18.8, 7.6), .4, RED); T(d, 19.2, 8.05, '$I$', 'left', color=RED)
    head(d, (0, 5.6), (.6, 5.6), .36, RED); T(d, .3, 6.15, '$i_F$', color=RED); head(d, (6.6, 5.6), (7.6, 5.6), .36, RED); T(d, 7.2, 6.15, '$i_A$', color=RED); return S(d)

@fig('EE463/3phase_current_sourced_active_filter2')
def csaf2():
    f, ax = waves(1, 11, 5.4); I = 1.02; N = 18; w = np.linspace(0, 2 * np.pi, 36001); g = lambda x: IS * np.sin(x) - block120(x); T0 = 2 * np.pi / N; iA = np.zeros_like(w)
    for k in range(N):
        c = (k + .5) * T0; m = (w >= k * T0) & (w < (k + 1) * T0); duty = np.mean(g(w[m])) / I; iA[m & (np.abs(w - c) <= abs(duty) * T0 / 2)] = np.sign(duty) * I
    ax.plot(w, iA, color=INK, lw=1.5); ax.plot(w, g(w), color=RED, lw=3.2); axis(ax, '', x=(0, 2 * np.pi), y=(-1.1, 1.1)); ymark(ax, I, '$I$', 0, 2 * np.pi); ymark(ax, -I, '$-I$', 0, 2 * np.pi)
    note(ax, '$i_A$', (.96, .93), (1.5, .85)); note(ax, '$i_F$', (.93, g(.93)), (1.5, .5), RED); print('average of i_A - i_F:', np.abs([np.mean((iA - g(w))[(w >= k * T0) & (w < (k + 1) * T0)]) for k in range(N)]).max().round(4)); return f

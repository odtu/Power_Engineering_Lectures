from A14_lib import *
PI = np.pi

@fig('EE464/one_leg')
def one_leg():
    f, ax = cv(-1.1, 6.6, -.5, 5.9, .95); t = 5.2; m = 2.6; L(ax, (0, t), (6.2, t)); L(ax, (0, 0), (6.2, 0)); cap(ax, (1.2, 0), (1.2, t), 1.2); lever(ax, (3.1, t), (3.1, m), 1.5, -1); lever(ax, (3.1, m), (3.1, 0), 1.5, -1); L(ax, (3.1, m), (6.3, m)); term(ax, (4.0, m), (4.0, 0)); dio(ax, (4.9, m), (4.9, t), 1.15); dio(ax, (4.9, 0), (4.9, m), 1.15)
    dots(ax, *[(x, y) for x, y in ((1.2, t), (1.2, 0), (3.1, t), (3.1, m), (3.1, 0), (4.9, t), (4.9, m), (4.9, 0))]); T(ax, 0, t - .4, '+', BLUE); T(ax, 0, .4, '\u2212', BLUE); T(ax, 0, m, '$V_d$', BLUE, fs=22); T(ax, 3.25, 3.75, '$T_{A+}$', ha='left', fs=20); T(ax, 3.25, 1.15, '$T_{A-}$', ha='left', fs=20); T(ax, 5.25, 3.9, '$D_{A+}$', ha='left', fs=20); T(ax, 5.25, 1.3, '$D_{A-}$', ha='left', fs=20); T(ax, 4.0, m + .4, '$A$', fs=20); T(ax, 4.0, .4, '$N$', fs=20); ar(ax, (5.3, m + .3), (6.2, m + .3), RED); T(ax, 5.75, m + .65, '$i_A$', RED, fs=20); return f

T0, T1, T2, T3, TD, X1 = 1.0, 2.0, 3.5, 7.0, .27, 8.3                                   # start, TA+ off, TA+ on, TA+ off again, blanking time, end of the axes
def _pulse(ax, y, edges, start, name='', c=INK, x1=X1 - .6, h=.75, zero=True, namex=None):
    """two-level signal; edges = switching instants, start = level at T0"""
    p, v = [(T0, y + h * start)], start
    for e in edges: p += [(e, y + h * v), (e, y + h * (1 - v))]; v = 1 - v
    p.append((x1, y + h * v)); ar(ax, (.7, y), (X1, y), lw=1.4); T(ax, X1 + .2, y, '$t$'); T(ax, .5, y, '0'); L(ax, *p, color=c, lw=2.8, z=4)
    if name: T(ax, *namex, name, fs=17, bbox=dict(fc='white', ec='none', pad=1))
def _dd(ax, x, y, s=r'$t_\Delta$'):
    for q in (x, x + TD): L(ax, (q, y - .18), (q, y + .18), lw=1.4, color=GREEN)
    ar(ax, (x - .4, y), (x, y), GREEN, lw=1.4, ms=10); ar(ax, (x + TD + .4, y), (x + TD, y), GREEN, lw=1.4, ms=10); T(ax, x + TD + .62, y, s, GREEN)
def _real(ax, y1, y2):
    _pulse(ax, y1, (T1, T2 + TD, T3), 1, r'${v_{cont}}^{T_{A+}}$', RED, namex=(5.1, y1 + 1.08)); _pulse(ax, y2, (T1 + TD, T2, T3 + TD), 0, r'${v_{cont}}^{T_{A-}}$', BLUE, namex=(2.9, y2 + 1.08)); _dd(ax, T2, y1 - .32); _dd(ax, T1, y2 - .32)
@fig('EE464/dead_time')
def dead_time():
    f, ax = canvas(12.5, 9.6, (-1.2, 8.7), (-.5, 11.1)); ax.set_aspect('auto'); P = T3 - T1; pk, tr = (T1 + T2) / 2, (T2 + T3) / 2; y0 = 9.0; tri = lambda t: 1.75 * np.interp((t - pk) % P, [0, P / 2, P], [1, -1, 1]); vc = tri(T1); t = np.linspace(.9, 7.95, 2000)
    ar(ax, (.7, y0), (X1, y0), lw=1.4); T(ax, X1 + .2, y0, '$t$'); T(ax, .5, y0, '0'); ax.plot(t, y0 + tri(t), color=INK, lw=2.6); L(ax, (.9, y0 + vc), (8.0, y0 + vc), color=BLUE, lw=2.4); T(ax, 3.75, y0 + 1.75, '$v_{tri}$', fs=19); T(ax, 5.3, y0 + vc + .35, '$v_{control}$', BLUE, fs=19)
    _pulse(ax, 5.75, (T1, T2, T3), 1, r'${v_{cont}}^{T_{A+}}$ (ideal)', RED, namex=(5.1, 6.83)); _pulse(ax, 4.05, (T1, T2, T3), 0, r'${v_{cont}}^{T_{A-}}$ (ideal)', BLUE, namex=(2.9, 5.13)); _real(ax, 2.1, .25)
    for x, b in ((T1, .05), (T2, 1.75), (T3, 2.1)): L(ax, (x, y0 + vc), (x, b), color=GREY, lw=1.2, ls=(0, (4, 4)), z=1)
    for a, b, s in ((3.95, 10.8, 'ideal'), (.1, 3.2, 'with\nblanking\ntime')): L(ax, (.15, a), (0, a), (0, b), (.15, b), lw=1.8); T(ax, -.12, (a + b) / 2, s, ha='right')
    return f
@fig('EE464/dead_time2')
def dead_time2():
    f, ax = canvas(12.5, 7.4, (-1.1, 8.7), (-.2, 8.3)); ax.set_aspect('auto'); _real(ax, 6.7, 4.85); H = .8
    for y, s, on, a, c, w in ((2.6, '$(i_A > 0)$', (T1, T2 + TD, T3), T2, RED, 'Loss'), (.1, '$(i_A < 0)$', (T1 + TD, T2, T3 + TD), T1, GREEN, 'Gain')):
        _pulse(ax, y, on, 1, h=H); ax.add_patch(Rectangle((a, y), TD, H, fc=c, alpha=.35, ec=c, hatch='////', lw=1.5, zorder=3)); L(ax, (a, y), (a, y + H), (a + TD, y + H), color=GREY, lw=1.8, ls='--', z=3.5) if w == 'Loss' else L(ax, (a, y), (a, y + H), color=GREY, lw=1.8, ls='--', z=5); T(ax, .1, y + .62, '$v_{AN}$', ha='right', fs=20); T(ax, .1, y + .1, s, ha='right')
        T(ax, a + TD / 2, y + H + .38, w, c); T(ax, a - .5, y + H / 2, 'Ideal', ha='right', fs=16); ar(ax, (a - .45, y + H / 2), (a, y + H / 2), lw=1.4, ms=12); T(ax, a + TD + .55, y + H / 2, 'Actual', ha='left', fs=16); ar(ax, (a + TD + .5, y + H / 2), (a + TD, y + H / 2), lw=1.4, ms=12)
    P = T3 - T1; ar(ax, (1.5, 2.15), (1.5 + P, 2.15), style='<|-|>', lw=1.6); T(ax, 1.5 + P / 2, 1.78, '$T_s$', fs=19); [L(ax, (x, 2.0), (x, 2.3), lw=1.5) for x in (1.5, 1.5 + P)]
    for x, b in ((T1, -.05), (T2, -.05)): L(ax, (x, 7.45), (x, b), color=GREY, lw=1.1, ls=(0, (4, 4)), z=1)
    return f
@fig('EE464/dead_time3')
def dead_time3():
    f, ax = cv(-1.0, 19.4, -.8, 6.6, .66); t, m = 5.2, 2.6; L(ax, (0, t), (9.6, t)); L(ax, (0, 0), (9.6, 0)); cap(ax, (1.0, 0), (1.0, t), 1.1); T(ax, 0, t - .4, '+', BLUE); T(ax, 0, .4, '\u2212', BLUE); T(ax, 0, m, '$V_d$', BLUE, fs=20); T(ax, 1.0, -.4, '$N$')
    for x, n, dx in ((2.6, 'A', 1.1), (8.3, 'B', 1.1)):
        lever(ax, (x, t), (x, m), 1.4, -1); lever(ax, (x, m), (x, 0), 1.4, -1); d = x + 1.3; dio(ax, (d, m), (d, t), 1); dio(ax, (d, 0), (d, m), 1); L(ax, (x, m), (d, m)); term(ax, (x + .5, m)); T(ax, x + .5, m + .38, f'${n}$'); T(ax, x - .4, 4.4, f'$T_{{{n}+}}$', ha='right'); T(ax, x - .4, 1.8, f'$T_{{{n}-}}$', ha='right'); T(ax, d + .3, 4.2, f'$D_{{{n}+}}$', ha='left'); T(ax, d + .3, 1.0, f'$D_{{{n}-}}$', ha='left'); dots(ax, (x, t), (x, 0), (x, m), (d, m), (d, t), (d, 0))
    L(ax, (3.9, m), (5.6, m), (5.6, 1.5)); L(ax, (8.3, m), (6.7, m), (6.7, 1.5)); term(ax, (5.6, 1.4), (6.7, 1.4)); ar(ax, (4.2, m + .3), (5.2, m + .3), RED); T(ax, 4.8, m + .65, '$i_A$', RED); ar(ax, (7.9, m + .3), (6.9, m + .3), RED); T(ax, 7.4, m + .65, '$i_B$', RED); ar(ax, (5.35, 2.35), (5.35, 1.6), RED, ms=13); T(ax, 5.05, 1.95, '$i_o$', RED); T(ax, 5.6, 1.0, '+', BLUE); T(ax, 6.7, 1.0, '\u2212', BLUE); T(ax, 6.15, .95, '$v_o$', BLUE, fs=19)
    ox, oy = 14.6, 2.5; ar(ax, (11.6, oy), (18.2, oy)); ar(ax, (ox, -.6), (ox, 6.1)); T(ax, 18.45, oy - .4, '$v_{control}$', fs=18); T(ax, ox - .4, 5.9, '$V_o$', BLUE, fs=19); T(ax, ox + .25, oy - .3, '0', fs=15); u = np.array([-2.6, 2.6]); s = 1.0; ax.plot(ox + u, oy + s * u, color=INK, lw=2.6)
    for k, c in ((.75, GREEN), (-.75, RED)): ax.plot(ox + u, oy + s * u + k, color=c, lw=2.2, ls=(0, (5, 3)))
    x = 1.3; ar(ax, (ox + x, oy + x), (ox + x, oy + x + .75), lw=1.4, ms=10, style='<|-|>'); ar(ax, (ox + x, oy + x), (ox + x, oy + x - .75), lw=1.4, ms=10, style='<|-|>'); T(ax, ox + x - .55, oy + x + .85, r'$\Delta V_o$', fs=15, ha='right'); T(ax, ox + x + .2, oy + x - .95, r'$\Delta V_o$', fs=15, ha='left'); T(ax, ox + 1.55, oy + 3.35, '$i_o < 0$', GREEN); T(ax, ox + 2.95, oy + 1.35, '$i_o > 0$', RED, ha='left'); note(ax, 'No blanking time\n(independent of $i_o$)', (ox + 2.45, oy + 2.45), (ox + 3.4, oy + 3.4), ha='left', fontsize=15); return f
@fig('EE464/dead_time4')
def dead_time4():
    t = np.linspace(-.65, 2 * PI + .55, 1500); i = np.sin(t - .75); e = .09 * np.clip(i / .1, -1, 1); f, (a, b) = waves(2, 10.5, 3.2, ratios=[2.2, 1]); a.plot(t, np.sin(t), color=BLUE, lw=3); a.plot(t, np.sin(t) - e, color=RED, lw=2.4, ls=(0, (5, 2.5))); axis(a, '$V_o(t)$', '$t$', color=BLUE); k = dict(arrowstyle='-|>', color=INK, lw=1.4); a.annotate('Ideal', (2.25, np.sin(2.25)), (2.8, .98), arrowprops=k, va='center'); a.annotate('Actual', (1.0, np.sin(1.0) - .09), (1.45, .45), arrowprops=k, va='center'); b.plot(t, .5 * i, color=GREEN); axis(b, '$i_o$', '$t$', color=GREEN)
    for x in (.75, .75 + PI):
        for q in (a, b): q.axvline(x, color=GREY, lw=1.2, ls=(0, (4, 4)))
    return f

@fig('EE464/two_level_inverter')
def two_level():
    t = np.linspace(0, .02, 20001); r = .46 * np.sin(100 * PI * t); c = .5 * (4 * np.abs(t * 750 % 1 - .5) - 1); f, ax = plot(9, 5.2, 'Time (s)', 'Voltage (multiples of $V_{dc}$)'); ax.plot(t, np.where(r > c, .5, -.5), color=BLUE, lw=1.8); ax.plot(t, r, color=RED, ls=(0, (5, 3))); ax.set_xlim(0, .02); ax.set_ylim(-.56, .56); ax.set_yticks(np.arange(-5, 6) / 10); ax.set_xticks(np.arange(0, 21, 4) / 1000); ax.legend(['Output voltage', 'Fundamental'], loc='upper center', bbox_to_anchor=(.5, 1.13), ncol=2, frameon=False); return f

ANG = lambda n: np.arcsin((np.arange(1, n + 1) - .5) / n)                               # switching angles of the nearest-level staircase with n steps
def stair(t, angles): t = np.mod(t, 2 * PI); q = np.where(t < PI, t, t - PI); return np.where(t < PI, 1, -1) * sum(((q > a) & (q < PI - a)) * 1. for a in angles)
@fig('EE464/multi_level_inverter')
def multi_level():
    f, axs = plt.subplots(1, 3, figsize=(15, 4.4), gridspec_kw=dict(wspace=.32)); t = np.linspace(0, 2 * PI, 6000)
    for ax, n, N in zip(axs, (1, 2, 3), ('Three-level', 'Five-level', 'Seven-level')):
        ax.axis('off'); ax.plot(t, np.sin(t), color=RED, lw=2); ax.plot(t, stair(t, ANG(n)) / n, color=BLUE, lw=2.6); axis(ax, '', '$t$', y=(-1, 1)); ax.text(PI, 1.32, N, ha='center', fontsize=18)
        for k in range(-n, n + 1): ymark(ax, k / n, '0' if k == 0 else ('' if k > 0 else '\u2212') + ({1: '$V_{dc}/2$'} if n == 1 else {1: '$V_{dc}/4$', 2: '$V_{dc}/2$'} if n == 2 else {1: '$V_{dc}/6$', 2: r'$2V_{dc}/6$', 3: '$V_{dc}/2$'})[abs(k)], x1=2 * PI if k else None)
    return f

@fig('EE464/h_bridge')
def h_bridge():
    f, ax = cv(-1.3, 10.6, -.6, 7.2, .84); t, u, l = 6.8, 4.1, 2.3; L(ax, (0, 0), (0, 2.8)); batt(ax, (0, 2.7), (0, 4.1), 1.3, cells=1); L(ax, (0, 4.1), (0, t), (6.6, t)); L(ax, (0, 0), (6.6, 0)); T(ax, -.55, 3.4, '$V_{DC}$', BLUE, ha='right', fs=19); T(ax, -.3, 4.0, '+', BLUE)
    for x, m, a, b in ((3.2, u, '1', '4'), (6.6, l, '3', '2')):
        for y0, y1, n in ((t, m, a), (m, 0, b)):
            c = {('1'): 5.5, '3': 5.5, '4': 1.3, '2': 1.3}[n]; L(ax, (x, y0), (x, c + .6)); L(ax, (x, c - .6), (x, y1)); g = igbt(ax, x, c + .6, c - .6, 'l', 1.05); T(ax, g[0] - .12, g[1], f'$S_{n}$', ha='right', fs=19); T(ax, x + .95, c, f'$D_{n}$', ha='left', fs=19)
    th = np.linspace(PI, 0, 20); L(ax, (3.2, u), (6.45, u)); L(ax, *zip(6.6 + .15 * np.cos(th), u + .15 * np.sin(th))); L(ax, (6.75, u), (9.4, u), (9.4, 3.9)); bx(ax, 9.4, 3.2, .85, 1.4, 'LOAD', fs=15); L(ax, (9.4, 2.5), (9.4, l), (6.6, l)); L(ax, (9.4, l), (9.4, 1.9)); gnd(ax, 9.4, 1.9, 1.2); dots(ax, (3.2, u), (6.6, l), (9.4, l), (3.2, t), (3.2, 0)); ar(ax, (8.5, l + .08), (8.5, u - .08), BLUE, style='<|-|>', lw=1.6); T(ax, 8.35, 3.2, '$u_3 V_{DC}$', BLUE, ha='right', fs=17); return f
@fig('EE464/h_bridge_3level2')
def h_bridge_3level():
    t = np.linspace(0, 3 * PI, 30001); mf = 8; r = .85 * np.sin(t); c = np.abs(2 * ((t * mf / 2 / PI) % 1) - 1); v = np.where(np.abs(r) > c, np.sign(r), 0); f, ax = waves(1, 10.5, 4.2); ax.plot(t, r, color=GREY, lw=1.6, ls=(0, (5, 4))); ax.plot(t, v, color=BLUE); axis(ax, '$v_3(t)$', '$t$', color=BLUE); ymark(ax, 1, '$V_{DC}$'); ymark(ax, -1, '$-V_{DC}$'); return f

def hbridge(ax, y, name, xb=0, x1=2.4, x2=5.4, g=2):
    """H bridge with its battery, 5.4 high, bottom rail at y; returns the left and the right output node"""
    t = y + 5.4; L(ax, (xb, y), (x2, y)); L(ax, (xb, t), (x2, t)); batt(ax, (xb, y), (xb, t), 1); T(ax, xb - .45, y + 2.7, '$V_{dc}$', BLUE, ha='right', fs=19); T(ax, xb - .4, y + 3.45, '+', BLUE); T(ax, xb - .4, y + 1.95, '\u2212', BLUE)
    for x, s in ((x1, 'l'), (x2, 'r')):
        for c in (y + 4.35, y + 1.05): igbt(ax, x, c + .6, c - .6, s, 1.0)
        L(ax, (x, t), (x, y + 4.95)); L(ax, (x, y + 3.75), (x, y + 1.65)); L(ax, (x, y + .45), (x, y))
    dots(ax, (x1, t), (x1, y)); return (x1, y + 3.1), (x2, y + 2.3)
@fig('EE464/cascaded_h_bridge')
def cascaded():
    f, ax = cv(-1.5, 9.9, -.4, 12.4, .74); a2, b2 = hbridge(ax, 6.4, 'v_2'); a1, b1 = hbridge(ax, 0, 'v_1'); th = np.linspace(PI, 0, 20)
    for a, x in ((a2, 9.2), (a1, 7.6)): L(ax, a, (5.25, a[1])); L(ax, *zip(5.4 + .15 * np.cos(th), a[1] + .15 * np.sin(th))); L(ax, (5.55, a[1]), (x, a[1]))
    L(ax, b2, (7.6, b2[1]), (7.6, a1[1])); L(ax, b1, (9.2, b1[1])); term(ax, (9.2, a2[1]), (9.2, b1[1])); dots(ax, a1, a2, b1, b2)
    for a, b, n in ((a2, b2, '$v_2$'), (a1, b1, '$v_1$')): m = (a[1] + b[1]) / 2; T(ax, 6.55, m, n, BLUE, fs=19); T(ax, 7.05, a[1] - .2, '+', BLUE, fs=15); T(ax, 7.05, b[1] + .2, '\u2212', BLUE, fs=15)
    T(ax, 9.2, a2[1] - .5, '+', BLUE); T(ax, 9.2, b1[1] + .5, '\u2212', BLUE); T(ax, 9.2, 5.9, '$v_o$', BLUE, fs=21); return f
@fig('EE464/cascaded_h_bridge2')
def cascaded_wave():
    A = np.radians([22.5, 58.5]); t = np.linspace(0, 2.15 * PI, 9000); f, axs = waves(3, 10, 2.4, ratios=[2, 1, 1]); V = [stair(t, A), stair(t, A[1:]), stair(t, A[:1])]            # alpha2 = alpha1 + 36 deg removes the 5th harmonic
    for ax, v, n, c in zip(axs, V, ('$v_o$', '$v_2$', '$v_1$'), (BLUE, GREEN, ORANGE)): ax.plot(t, v, color=c, lw=2.8); axis(ax, n, r'$\omega t$', x=(0, t[-1]), color=c)
    xmarks(axs[0], {A[0]: r'$\alpha_1$', A[1]: r'$\alpha_2$'}, line=1); xmarks(axs[1], {A[1]: r'$\alpha_2$', PI - A[1]: r'$\pi-\alpha_2$', PI: r'$\pi$'}); xmarks(axs[2], {A[0]: r'$\alpha_1$', PI - A[0]: r'$\pi-\alpha_1$', PI + .05: r'$\;\;\;\pi$'})
    for v, s in ((2, '$2V_{dc}$'), (1, '$V_{dc}$'), (-1, '$-V_{dc}$'), (-2, '$-2V_{dc}$'), (0, '0')): ymark(axs[0], v, s)
    for ax in axs[1:]: ymark(ax, 0, '0')
    return f
@fig('EE464/five_source_multilevel')
def five_source():
    f, ax = cv(-1.7, 8.2, -.4, 13.6, .72); n = 5; Y = [2.75 * k for k in range(n)]
    for k, y in enumerate(Y):
        bx(ax, 2.9, y + 1, 1.9, 2.1, 'H bridge', fs=16); L(ax, (1.95, y + .25), (.4, y + .25), (.4, y + .4)); L(ax, (1.95, y + 1.75), (.4, y + 1.75), (.4, y + 1.6)); batt(ax, (.4, y + .4), (.4, y + 1.6), .9); T(ax, -.1, y + 1, '$V_{dc}$', BLUE, ha='right', fs=18); T(ax, -.05, y + 1.7, '+', BLUE, fs=15); T(ax, -.05, y + .3, '\u2212', BLUE, fs=15); T(ax, 4.6, y + 1, f'$v_{k + 1}$', BLUE, fs=19); T(ax, 4.3, y + 1.45, '+', BLUE, fs=15); T(ax, 4.3, y + .5, '\u2212', BLUE, fs=15)
        if k < n - 1: L(ax, (3.85, y + 1.75), (5.2, y + 1.75), (5.2, y + 3.0), (3.85, y + 3.0))
    L(ax, (3.85, Y[-1] + 1.75), (6.4, Y[-1] + 1.75), (6.4, 7.8), (7.4, 7.8)); L(ax, (3.85, .25), (6.4, .25), (6.4, 5.2), (7.4, 5.2)); term(ax, (7.4, 7.8), (7.4, 5.2)); T(ax, 7.4, 7.3, '+', BLUE); T(ax, 7.4, 6.5, '$v_o$', BLUE, fs=21); T(ax, 7.4, 5.7, '\u2212', BLUE); return f
@fig('EE464/11_level_h_bridge')
def eleven():
    a = ANG(5); t = np.linspace(0, 2 * PI, 9000); f, axs = waves(6, 9, 1.6, ratios=[7, 1, 1, 1, 1, 1]); axs[0].plot(t, stair(t, a), color=BLUE, lw=2.8); axis(axs[0], '$v_o$', r'$\omega t$', x=(0, 2 * PI), color=BLUE)
    for k in range(6): ymark(axs[0], k, '0' if k == 0 else '$V_{dc}$' if k == 1 else f'${k}V_{{dc}}$')
    for ax, k in zip(axs[1:], (5, 4, 3, 2, 1)): ax.plot(t, stair(t, a[k - 1:k]), color=ORANGE, lw=2.6); ax.axhline(0, color=GREY, lw=1.2, ls=(0, (5, 4)), zorder=0); ax.set_ylim(-1.15, 1.15); ax.set_xlim(axs[0].get_xlim()); ax.text(-.12, 0, f'$v_{k}$', ha='right', va='center', color=ORANGE, fontsize=19); ax.text(a[k - 1], -.2, rf'$\alpha_{k}$', ha='center', va='top')
    return f
@fig('EE464/11_level_cascaded')
def eleven_c():
    a = ANG(5); t = np.linspace(0, 2 * PI, 9000); f, ax = plt.subplots(figsize=(9, 9.6)); ax.axis('off'); S = 1.0; y0 = 0; ax.plot(t, stair(t, a), color=BLUE, lw=2.6); ax.plot(t, 5 * np.sin(t), color=RED, lw=2.2, ls=(0, (6, 3))); ax.set_xlim(-.75, 6.75); ax.set_ylim(-21.6, 5.9); ar(ax, (0, -5.6), (0, 5.9)); ar(ax, (0, 0), (6.65, 0))
    for y, s in ((5, '$5V_{dc}$'), (0, '0'), (-5, '$-5V_{dc}$')): T(ax, -.12, y, s, ha='right')
    for y in range(-5, 6): L(ax, (-.04, y), (.04, y), lw=1.3)
    for x, s, d in ((PI / 2, r'$\pi/2$', -.55), (PI, r'$\pi$', .55), (1.5 * PI, r'$3\pi/2$', .55), (2 * PI, r'$2\pi$', .55)): L(ax, (x, -.15), (x, .15), lw=1.3); T(ax, x + (.1 if x == PI else 0), d, s)
    k = dict(arrowstyle='-|>', color=INK, lw=1.3); ax.annotate('$v_{a-n}$', (2.52, 3), (2.95, 4.6), arrowprops=k, color=BLUE, fontsize=20, va='center'); ax.annotate('$v^*_{a-n}$', (2.72, 5 * np.sin(2.72)), (3.35, 3), arrowprops=k, color=RED, fontsize=20, va='center')
    for j, n in enumerate((5, 4, 3, 2, 1)):
        y = -7.6 - 3.1 * j; q = a[n - 1]; L(ax, (0, y), (2 * PI, y), lw=1.1, color=GREY); ax.plot(t, y + stair(t, [q]), color=ORANGE, lw=2.6); T(ax, PI / 2, y + .5, f'P{n}', fs=16); T(ax, 1.5 * PI, y - .5, f'P{n}', fs=16); T(ax, PI / 2 + (.0), y + 1.5, f'$v_{{a{n}}}$', ORANGE, fs=19); T(ax, q, y - .6, rf'$\theta_{n}$', ha='center'); T(ax, PI - q - .05, y - .6, rf'$\pi-\theta_{n}$', ha='center' if n > 1 else 'right')
        for x, lv in ((q, n), (PI - q, n), (PI + q, -n), (2 * PI - q, -n)): L(ax, (x, max(lv - 1, -1) if lv > 0 else lv), (x, y + (1 if lv > 0 else 0)), color='#e9a0ab', lw=1, z=1)
    for d, s in ((1, '$V_{dc}$'), (0, '0'), (-1, '$-V_{dc}$')): T(ax, -.12, -7.6 + d, s, ha='right', fs=15)
    return f

from A14_lib import *

@fig('EE464/rlc_series_parallel')
def rlc_sp():
    f, ax = cv(-.3, 8.3, -5.2, 4.2, .85); L(ax, (0, 3.2), (1.4, 3.2)); bx(ax, 2.6, 3.2, 2.4, 1.15, '$C_s$ (or $L_s$)', fs=19); L(ax, (3.8, 3.2), (4.6, 3.2)); res(ax, (4.6, 3.2), (6.6, 3.2), 1.7); L(ax, (6.6, 3.2), (8, 3.2)); T(ax, 5.6, 2.65, '$R_s$', fs=19); T(ax, 4, 1.7, 'Series equivalent circuit', fs=19)
    L(ax, (0, -1.6), (1.3, -1.6)); L(ax, (6.7, -1.6), (8, -1.6)); L(ax, (2.8, -.6), (1.3, -.6), (1.3, -2.6), (2.9, -2.6)); L(ax, (5.2, -.6), (6.7, -.6), (6.7, -2.6), (5.1, -2.6)); bx(ax, 4, -.6, 2.4, 1.15, '$C_p$ (or $L_p$)', fs=19); res(ax, (2.9, -2.6), (5.1, -2.6), 1.7); dots(ax, (1.3, -1.6), (6.7, -1.6)); T(ax, 4, -3.2, '$R_p$', fs=19); T(ax, 4, -4.5, 'Parallel equivalent circuit', fs=19); return f

@fig('EE464/rlc_series_parallel2')
def rlc_sp2():
    P, G, B = '#f3a6c4', '#3f9a6c', '#7cc7ef'; f, ax = cv(-.3, 12.4, -9.1, 6.3, .54)
    R = [('100 mH', '6.3Ω b,630Ω g,63kΩ p,3.1MΩ p,'), ('10 mH', '630mΩ b,63Ω b,6.3kΩ g,310kΩ p,'), ('1 mH', '63mΩ b,6.3Ω b,630Ω g,31kΩ p,'), ('100 µH', '6.3mΩ b,630mΩ b,63Ω b,3.1kΩ g,'), ('10 µH', ',63mΩ b,6.3Ω b,310Ω g,'), ('1 µH', ',6.3mΩ b,630mΩ b,31Ω b,1.9kΩ g'), ('100 nH', ',,63mΩ b,3.1Ω b,190Ω g'), ('10 nH', ',,6.3mΩ b,310mΩ b,19Ω b'), ('1 nH', ',,,,1.9Ω b')]
    C = dict(p=P, g=G, b=B); w, h = 2.05, .72
    for j, s in enumerate([''] + ['10 Hz', '1 kHz', '100 kHz', '5 MHz', '300 MHz']): bx(ax, w * (j + .5), 5.8, w, h, s, fs=15.5, lw=1.2, fill=SOFT)
    for i, (n, q) in enumerate(R):
        y = 5.8 - h * (i + 1); bx(ax, w / 2, y, w, h, n, fs=17, lw=1.2, fill=SOFT)
        for j, c in enumerate(q.split(',')): v, k = c.split() if c else ('', ''); bx(ax, w * (j + 1.5), y, w, h, '', lw=1.2, fill=C.get(k, 'white')); T(ax, w * (j + 1.5), y, v.replace('Ω', ' Ω').replace('k Ω', ' kΩ').replace('m Ω', ' mΩ').replace('M Ω', ' MΩ'), 'white' if k == 'g' else INK, fs=16)
    for k, (c, s) in enumerate(((P, 'Choose $L_p$'), (G, 'Depends on the case'), (B, 'Choose $L_s$'))): ax.add_patch(Rectangle((.1 + [0, 3.2, 9.0][k], -2.15), .55, .55, fc=c, ec=INK, lw=1)); T(ax, .85 + [0, 3.2, 9.0][k], -1.9, s, ha='left', fs=15.5)
    ax.add_patch(Rectangle((.1, -8.9), 12.1, 6, fc='none', ec=GREY, lw=1.5)); y = -6.6; L(ax, (.7, y), (2.6, y)); L(ax, (2.6, y), (2.6, y + 2.1)); L(ax, (6.8, y), (6.8, y + 2.1)); res(ax, (2.6, y + 2.1), (6.8, y + 2.1), 2.2); ind(ax, (2.6, y), (6.8, y), 2.2); res(ax, (6.8, y), (11.6, y), 2.2); dots(ax, (2.6, y), (6.8, y), r=.13); T(ax, 4.7, y + 2.85, '$R_p$', fs=20); T(ax, 4.7, y - .6, '$X_L$', fs=20); T(ax, 9.2, y - .75, '$R_s$', fs=20); return f

def meter(ax, x, ys, r=.3):
    """the four terminals of an LCR meter with H and L pairs joined; returns the two joining points"""
    L(ax, (x, ys[0]), (x, ys[3]), lw=1.4, z=2)
    for y, n in zip(ys, ('Hc', 'Hp', 'Lp', 'Lc')): ax.add_patch(Circle((x, y), r, fc='white', ec=INK, lw=1.8, zorder=4)); T(ax, x - .5, y, n, ha='right', fs=18)
    c = x + 1.0
    for a, b in ((0, 1), (2, 3)): L(ax, (x + r, ys[a]), (c, ys[a]), (c, ys[b]), (x + r, ys[b]))
    return (c, (ys[0] + ys[1]) / 2), (c, (ys[2] + ys[3]) / 2)
@fig('EE464/primary_secondary_L')
def primary_sec():
    f, ax = cv(-1.2, 9.3, -1, 5.9, .85); h, l = meter(ax, 0, (4.9, 3.6, 2.0, .7)); c, d = h[1], l[1]
    L(ax, h, (3.6, c)); res(ax, (3.6, c), (5.2, c), 1.1); L(ax, (5.2, c), (6.1, c), (6.1, 4.0)); L(ax, (6.1, 1.6), (6.1, d), l); T(ax, 4.4, c + .5, '$R$', fs=20)
    trafo(ax, 6.6, 2.8, 2.4, 1.0, 4, dc=False, dotsat=('t', 't')); L(ax, (7.1, 4), (7.1, c), (8.3, c)); L(ax, (7.1, 1.6), (7.1, d), (8.3, d)); term(ax, (8.3, c), (8.3, d)); T(ax, 8.5, 2.8, 'open', fs=20); T(ax, 5.55, 2.8, '$L$', fs=20)
    L(ax, (2.7, c), (2.7, 3.1), color=GREY, ls='--'); L(ax, (2.7, 2.5), (2.7, d), color=GREY, ls='--'); L(ax, (2.35, 2.92), (3.05, 2.92), color=GREY, lw=2.6); L(ax, (2.35, 2.7), (3.05, 2.7), color=GREY, lw=2.6); L(ax, (2.7, 3.1), (2.7, 2.92), color=GREY); L(ax, (2.7, 2.7), (2.7, 2.5), color=GREY); T(ax, 2.1, 2.8, '$C$', fs=20)
    T(ax, 4.2, -.4, 'Measuring circuit for primary and secondary inductance', BLUE, fs=19); return f
@fig('EE464/leakage_inductance')
def leak_ind():
    f, ax = cv(-1.2, 19.6, -1.3, 7.3, .66); h, l = meter(ax, 0, (5.3, 4.0, 2.4, 1.1)); c, d = h[1], l[1]
    trafo(ax, 5.8, 3.2, 2.4, 1.0, 4, dc=False); L(ax, h, (5.3, c), (5.3, 4.4)); L(ax, l, (5.3, d), (5.3, 2)); L(ax, (6.3, 4.4), (6.3, c), (7.8, c), (7.8, d), (6.3, d), (6.3, 2)); T(ax, 8.05, 3.2, 'short', ha='left', fs=19); T(ax, 3.6, -.8, 'Measuring circuit for leakage inductance', BLUE, fs=19)
    x0, y0, W, H, t = 11.2, .4, 6.2, 5.6, 1.15                                                                     # core with both windings carrying current into their upper leads
    ax.add_patch(FancyBboxPatch((x0, y0), W, H, boxstyle='round,pad=0,rounding_size=.2', fc=STEEL, ec=INK, lw=1.8, zorder=1)); ax.add_patch(FancyBboxPatch((x0 + t, y0 + t), W - 2 * t, H - 2 * t, boxstyle='round,pad=0,rounding_size=.12', fc='white', ec=INK, lw=1.8, zorder=1.1))
    for k in range(4):
        m = .16 + .17 * k; ax.add_patch(FancyBboxPatch((x0 + m, y0 + m), W - 2 * m, H - 2 * m, boxstyle='round,pad=0,rounding_size=.15', fc='none', ec=BLUE, lw=1.5, zorder=1.5)); xm = x0 + W / 2 + .7
        ar(ax, (xm - .1, y0 + H - m), (xm + .25, y0 + H - m), BLUE, lw=1.2, ms=11); ar(ax, (xm + .1, y0 + m), (xm - .25, y0 + m), BLUE, lw=1.2, ms=11)
    for x, xi in ((x0 + .95, x0 + 2.15), (x0 + W - .95, x0 + W - 2.15)): ax.add_patch(FancyBboxPatch((min(x, xi), y0 + .92), abs(x - xi), H - 1.84, boxstyle='round,pad=0,rounding_size=.15', fc='none', ec=PURPLE, lw=1.7, ls=(0, (4, 3)), zorder=1.6)); ar(ax, (x, 3.95), (x, 4.25), PURPLE, lw=1.4, ms=13, z=7); ar(ax, (xi, 3.4), (xi, 3.05), PURPLE, lw=1.4, ms=13)
    ys = np.linspace(4.35, 1.95, 7); C = ORANGE; q = .16
    for x, s in ((x0, 1), (x0 + W - t, -1)):                                                                        # every turn crosses the front from left to right
        for y in ys: ax.plot([x - .14, x, x + t, x + t + .14], [y + .02, y + .1, y - .1, y - .02 - .1], color=C, lw=3.4, zorder=5, solid_capstyle='round', solid_joinstyle='round')
    ax.plot([x0 - 1.3, x0], [ys[0] + .1] * 2, color=C, lw=3.4, zorder=5, solid_capstyle='round'); ax.plot([x0 - 1.3, x0], [ys[-1] - .35] * 2, color=C, lw=3.4, zorder=.9); ar(ax, (x0 - 1.3, ys[0] + .45), (x0 - .45, ys[0] + .45), RED); xr = x0 + W
    ax.plot([xr, xr + 1.3], [ys[0] + .3] * 2, color=C, lw=3.4, zorder=.9); ax.plot([xr, xr + 1.3], [ys[-1] - .1] * 2, color=C, lw=3.4, zorder=5, solid_capstyle='round'); ar(ax, (xr + 1.3, ys[0] + .65), (xr + .45, ys[0] + .65), RED)
    T(ax, x0 + 1.9, y0 + H + .32, r'$\Phi_{12}$', BLUE); T(ax, x0 + W / 2 + .7, y0 + H + .32, 'Main flux', BLUE, fs=16); T(ax, x0 + W - 1.6, y0 - .4, r'$\Phi_{21}$', BLUE); T(ax, x0 + 2.55, 3.95, r'$\Phi_{\sigma 1}$', PURPLE, fs=16); T(ax, x0 + W - 2.55, 3.95, r'$\Phi_{\sigma 2}$', PURPLE, fs=16); T(ax, x0 + W / 2, 2.45, 'Leakage\nflux', PURPLE, fs=15)
    T(ax, x0 - .95, 5.9, 'Primary\nwinding', fs=16); T(ax, xr + 1.15, 5.95, 'Secondary\nwinding', fs=16); T(ax, x0 + W / 2, -.8, 'Leakage flux', BLUE, fs=19); return f
def _mut(ax, y, right, name):
    h, l = meter(ax, 0, (y + 3.9, y + 2.7, y + 1.3, y + .1)); a, b = y + 3.3, y + .7
    L(ax, h, (2.6, a)); ind(ax, (2.6, a), (5.0, a), 1.6, flip=-1); L(ax, (5, a), (6.4, a), (6.4, b), (5, b)); ind(ax, (2.6, b), (5, b), 1.6); L(ax, (2.6, b), l)
    for d in (-.07, .07): L(ax, (2.6, y + 2 + d), (5, y + 2 + d))
    dots(ax, (2.6, a - .4), ((5.0 if right else 2.6), b + .4), r=.12); T(ax, 3.2, y - .75, name, BLUE, fs=19)
@fig('EE464/mutual_inductance')
def mutual_ind():
    f, ax = cv(-1.2, 15.6, -1.2, 5, .72); _mut(ax, .2, True, '$L_a$ measurement (fields add)')
    import types
    class S:                                                                                                        # second circuit shifted to the right
        def __init__(s, a, dx): s.a, s.dx = a, dx
        def plot(s, x, y, **k): return s.a.plot(np.array(x) + s.dx, y, **k)
        def text(s, x, y, t, **k): return s.a.text(x + s.dx, y, t, **k)
        def add_patch(s, p): p.set_center((p.center[0] + s.dx, p.center[1])); return s.a.add_patch(p)
    _mut(S(ax, 9), .2, False, '$L_o$ measurement (fields oppose)'); return f
@fig('EE464/A14_mutual_series')
def mutual_series():
    f, ax = cv(-3.4, 14.6, -.7, 5.7, .7)
    for o, k in ((0, 1), (9.4, 2)):
        a, b = o + 2.2, o + 4.8; T(ax, o + 2, 5.3, f'Measurement {k}', RED, fs=19)
        for x, n in ((a, 'L_1'), (b, 'L_2')): ind(ax, (x, 3.7), (x, .9), 1.6, flip=1); T(ax, x - .3, 2.3, f'${n}$', ha='right', fs=19); dots(ax, (x + .28 - .56, 3.35), r=.1)
        if k == 1: L(ax, (o - .3, 4.5), (b, 4.5), (b, 3.7)); L(ax, (o - .3, 3.2), (o + 1, 3.2), (o + 1, 4), (a, 4), (a, 3.7)); L(ax, (a, .9), (a, .3), (b, .3), (b, .9)); term(ax, (o - .3, 4.5), (o - .3, 3.2)); T(ax, o - .5, 3.85, 'To LCR\nmeter', ha='right', fs=16); T(ax, o - .1, 1.6, '$L = L_1 + L_2 - 2M$', ha='center', fs=18)
        else: L(ax, (o - .3, 3.2), (o + 1, 3.2), (o + 1, 4.2), (a, 4.2), (a, 3.7)); L(ax, (a, .9), (a, .5), (o + 3.5, .5), (o + 3.5, 4.2), (b, 4.2), (b, 3.7)); L(ax, (b, .9), (b, -.2), (o - .3, -.2)); term(ax, (o - .3, 3.2), (o - .3, -.2)); T(ax, o - .5, 2.6, 'To LCR\nmeter', ha='right', fs=16); T(ax, o - .1, 1.2, '$L = L_1 + L_2 + 2M$', ha='center', fs=18)
    return f

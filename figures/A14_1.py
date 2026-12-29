from A14_lib import *
from matplotlib.ticker import FixedLocator, FixedFormatter, NullFormatter

@fig('EE464/typical_core')
def typical_core():
    f, ax = canvas(9, 12.3, (-.6, 13.4), (-.5, 18.6))
    D = (1.05, .9); E = [(0, 0), (6, 0), (6, 2.3), (5, 2.3), (5, 1), (3.9, 1), (3.9, 2.3), (2.1, 2.3), (2.1, 1), (1, 1), (1, 2.3), (0, 2.3)]
    solid(ax, [(x, 11.4 + y) for x, y in E], depth=D, z=2); solid(ax, [(x, 17.4 - y) for x, y in E], depth=D, z=3)                    # the two E halves
    T(ax, 8.3, 14.6, 'Core\n(double E)', ha='left', fs=27)
    PL, PT, PS = '#e9eef6', '#f7f9fc', '#bfcbdd'; y = 6.4; B = (2.1, 1.5)                                                              # bobbin: flange, tube, flange
    solid(ax, [(.4, y), (5, y), (5, y + .16), (.4, y + .16)], depth=B, fc=PL, top=PT, side=PS, z=2)
    solid(ax, [(2.35, y + .75), (4.05, y + .75), (4.05, y + 3), (2.35, y + 3)], depth=(.95, .68), fc=PL, top=PT, side=PS, z=2.3)
    solid(ax, [(.4, y + 2.75), (5, y + 2.75), (5, y + 2.91), (.4, y + 2.91)], depth=B, fc=PL, top=PT, side=PS, z=2.6)
    h = np.array([(2.35, y + 3.32), (4.05, y + 3.32), (5.0, y + 4.0), (3.3, y + 4.0)]); ax.add_patch(Polygon(h, fc='white', ec=INK, lw=1.6, zorder=2.8)); ax.add_patch(Polygon([h[0], h[3], (3.3, y + 3.32)], fc=PS, ec=INK, lw=1.3, zorder=2.85)); ax.add_patch(Polygon([(3.3, y + 3.32), h[1], h[2], h[3]], fc=PL, ec=INK, lw=1.3, zorder=2.85))
    T(ax, 8.3, 8.3, 'Winding\nbobbin', ha='left', fs=27)
    solid(ax, [(0, 0), (6, 0), (6, 4.8), (0, 4.8)], depth=D, z=2); ax.plot([0, 6, 6 + D[0]], [2.4, 2.4, 2.4 + D[1]], color=INK, lw=1.6, zorder=2.2)
    G = (.6, .5); x0, x1, a, b = .9, 4.6, .72, 3.4
    solid(ax, [(x0 - .1, a - .16), (x1 + .1, a - .16), (x1 + .1, a), (x0 - .1, a)], depth=G, fc=PL, top=PT, side=PS, z=2.4)
    solid(ax, [(x0, a), (x1, a), (x1, b), (x0, b)], depth=G, fc=ORANGE, top=ORANGE, side='#b86203', z=2.5)
    for q in np.linspace(a, b, 17)[1:-1]: ax.plot([x0, x1, x1 + G[0]], [q, q, q + G[1]], color='#7a4102', lw=1.3, zorder=2.7)
    solid(ax, [(x0 - .1, b), (x1 + .1, b), (x1 + .1, b + .16), (x0 - .1, b + .16)], depth=G, fc=PL, top=PT, side=PS, z=2.8)
    T(ax, 8.3, 2.9, 'Assembled\ncore and\nwinding', ha='left', fs=27); return f

@fig('EE464/core_loss')
def core_loss():
    f, ax = plot(7.2, 8, r'$\Delta B$, Tesla', 'Power loss density, Watts/cm³', grid=False); ax.set_xscale('log'); ax.set_yscale('log'); ax.set_xlim(.01, .3); ax.set_ylim(.01, 1)
    ax.xaxis.set_major_locator(FixedLocator([.01, .02, .05, .1, .2, .3])); ax.xaxis.set_major_formatter(FixedFormatter(['0.01', '0.02', '0.05', '0.1', '0.2', '0.3'])); ax.xaxis.set_minor_locator(FixedLocator([.03, .04, .06, .07, .08, .09])); ax.xaxis.set_minor_formatter(NullFormatter()); ax.set_yticks([.01, .1, 1], ['0.01', '0.1', '1'])
    ax.grid(which='major', color='#b5b5b5', lw=1.2); ax.grid(which='minor', color='#dddddd', lw=1); ax.set_axisbelow(True)
    cm = plt.get_cmap('OrRd_r')
    for k, (n, p, q, t) in enumerate((('1 MHz', (.01, .0301), (.0496, 1), .72), ('500 kHz', (.01486, .01025), (.1, 1), .82), ('200 kHz', (.0403, .0104), (.1837, 1), .8), ('100 kHz', (.0569, .01025), (.2284, .675), .72), ('50 kHz', (.0812, .0104), (.2284, .263), .62), ('20 kHz', (.1035, .01), (.2195, .0813), .47))):   # end points read from the original chart
        c = cm(.02 + .075 * k); ax.plot(*zip(p, q), color=c); x, y = [np.exp((1 - t) * np.log(p[i]) + t * np.log(q[i])) for i in (0, 1)]
        f.canvas.draw(); a, b = ax.transData.transform([p, q]); r = np.degrees(np.arctan2(*(b - a)[::-1])); ax.text(x / 1.075, y * 1.06, n, rotation=r, rotation_mode='anchor', ha='center', va='bottom', color=c, bbox=dict(fc='white', ec='none', pad=.6, alpha=.85))
    return f

@fig('EE464/skin_depth')
def skin_depth():
    f, ax = plot(10, 5.6, 'Frequency', '', grid=False); q = np.logspace(4, 6, 50); ax.set_xscale('log'); ax.set_yscale('log'); ax.set_xlim(1e4, 1e6); ax.set_ylim(.001, .1)
    ax.plot(q, 7.5 / np.sqrt(q), color=RED); ax.plot(q, 7.5 / np.sqrt(q) * np.sqrt(1.72 / 2.3), color=BLUE)      # copper: 1.72e-6 ohm cm at 25 C, 2.3e-6 at 100 C
    ax.set_xticks([1e4, 1e5, 1e6], ['10 kHz', '100 kHz', '1 MHz']); ax.set_yticks([.001, .01, .1], ['0.001', '0.01', '0.1']); ax.grid(which='major', color='#b5b5b5', lw=1.2); ax.grid(which='minor', color='#dddddd', lw=1); ax.set_axisbelow(True); ax.tick_params(pad=8)
    ax.text(1.35e5, .0232, '100 °C', color=RED, va='bottom'); ax.text(1.0e5, .0165, '25 °C', color=BLUE, va='top', ha='center'); ax.set_ylabel('Penetration depth $\\delta$, cm')
    r = ax.twinx(); r.set_yscale('log'); r.set_ylim(.001, .1); r.spines[['top', 'left']].set_visible(False); d = lambda n: .0127 * 92 ** ((36 - n) / 39)
    r.yaxis.set_major_locator(FixedLocator([d(20), d(30), d(40)])); r.yaxis.set_major_formatter(FixedFormatter(['#20 AWG', '#30 AWG', '#40 AWG'])); r.yaxis.set_minor_locator(FixedLocator([d(n) for n in range(19, 45)])); r.yaxis.set_minor_formatter(NullFormatter()); r.tick_params(which='major', length=9, width=1.4); r.tick_params(which='minor', length=5, width=1)
    r.text(1.02, 1.03, 'Wire diameter', transform=r.transAxes, ha='center', va='bottom'); return f

J = lambda u, a, b, s, h=1, d=.13: a * np.exp((u - 1) * h / d) * 1 + b * np.exp(-u * h / d) * 1        # current density across a layer: a at its right side, b at its left side
@fig('EE464/proximity1')
def proximity1():
    f, ax = cv(-2.7, 5.6, -5.4, 5.4, .72); x1, x2, h = 0, 2.6, 1.7
    for x, n in ((x1, 'Conductor 1'), (x2, 'Conductor 2')):
        ax.add_patch(Rectangle((x, .2), h, 2.9, fc='#f6e3cf', ec='none', zorder=1)); L(ax, (x, 3.1), (x, .2), (x + h, .2), (x + h, 3.1), lw=2.6); T(ax, x + h / 2, 3.35, n, rotation=90, va='bottom')
        for q in (x, x + h): L(ax, (q, .1), (q, -2.4), color=GREY, lw=1.3, ls=(0, (2, 3)))
    ar(ax, (x1, 2.55), (x1 + h, 2.55), style='<|-|>', lw=1.5); T(ax, x1 + h / 2, 2.85, '$h$')
    ar(ax, (2.15, .3), (2.15, 2.6), BLUE, lw=2.4, ms=18); T(ax, 2.15, 2.95, r'$\Phi$', BLUE)
    cross(ax, 1.3, 1.35, .26, True, RED); T(ax, 1.3, .7, '$i$', RED); cross(ax, 3.0, 1.35, .26, False, RED); T(ax, 3.0, .7, '$-i$', RED); cross(ax, 3.9, 1.35, .26, True, RED); T(ax, 3.9, .7, '$i$', RED)
    y0 = -2.4; ar(ax, (0, y0 - 1.9), (0, y0 + 2.1)); ar(ax, (0, y0), (5.3, y0)); T(ax, -.2, y0 + 1.5, 'Current\ndensity $J$', ha='right')
    u = np.linspace(0, 1, 200)
    for x, a, b in ((x1, 1.35, 0), (x2, 1.35, -1.35)): j = J(u, a, b, 1); X = x + u * h; ax.fill_between(X, y0, y0 + j, color=RED, alpha=.22, lw=0, zorder=2); ax.plot(X, y0 + j, color=RED, zorder=4)
    for x in (x1 + h, x2 + h): L(ax, (x, y0), (x, y0 + 1.35), color=RED, lw=2.6)
    L(ax, (x2, y0), (x2, y0 - 1.35), color=RED, lw=2.6)
    for s, p, q in (('Area $i$', (1.58, y0 + .25), (.9, y0 - 1.0)), ('Area $-i$', (2.72, y0 - .3), (3.7, y0 - 1.6)), ('Area $i$', (4.2, y0 + .3), (5.0, y0 + 1.7))): note(ax, s, p, q, zorder=7)
    return f

@fig('EE464/proximity2')
def proximity2():
    f, ax = cv(-2.4, 14.6, -9.6, 7.6, .6); w = 1.5; g = .75; X = [k * (w + g) for k in range(6)]; n = ['Layer 1', 'Layer 2', 'Layer 3', 'Layer 3', 'Layer 2', 'Layer 1']; W = X[-1] + w; TINT = '#f6e3cf'
    ax.add_patch(Rectangle((-1.6, 1.2), W + 3.2, 6.2, fc=STEEL, ec=INK, lw=2)); ax.add_patch(Rectangle((-.35, 2.4), W + .7, 3.9, fc='white', ec=INK, lw=2)); T(ax, -1.3, 6.85, 'Core', ha='left')
    for k, x in enumerate(X):
        ax.add_patch(Rectangle((x, 2.65), w, 3.4, fc=TINT, ec=INK, lw=1.8, zorder=3)); cross(ax, x + w / 2, 4.9, .23, k < 3, RED); T(ax, x + w / 2, 5.55, '$i$' if k < 3 else '$-i$', RED); T(ax, x + w / 2, 3.6, n[k], rotation=90, fs=16)
    def brace(x0, x1, y, s):
        m = (x0 + x1) / 2; ax.plot([x0, x0 + .15, m - .15, m, m + .15, x1 - .15, x1], [y, y - .2, y - .2, y - .42, y - .2, y - .2, y], color=INK, lw=1.8); T(ax, m, y - .8, s)
    brace(X[0], X[2] + w, .95, 'Primary winding'); brace(X[3], X[5] + w, .95, 'Secondary winding')
    yb = -3.6; y0 = -6; F = [0, 1, 2, 3, 2, 1, 0]; u = np.linspace(0, 1, 120); ar(ax, (0, y0 - 1.9), (0, y0 + 2.0)); ar(ax, (0, y0), (W + .6, y0)); T(ax, -.25, y0 + 1.1, 'Current\ndensity\n$J$', ha='right')
    for k, x in enumerate(X):
        ax.add_patch(Rectangle((x, yb), w, 2.4, fc=TINT, ec='none', zorder=1)); L(ax, (x, yb + 2.4), (x, yb), (x + w, yb), (x + w, yb + 2.4)); l, r = -F[k], F[k + 1]                   # surface currents: -H on the left side, +H on the right side
        for q in (x, x + w): L(ax, (q, yb - .1), (q, y0 - 1.8), color=GREY, lw=1.2, ls=(0, (2, 3)))
        for m, xc in ((l, x + .38), (r, x + w - .38)):
            if m == 0: continue
            for i in range(abs(m)): cross(ax, xc, yb + .78 + .46 * i, .2, m > 0, RED, 1.5)
            T(ax, xc, yb + .3, {1: '$i$', -1: '$-i$'}.get(m, f'${m}i$'), RED, fs=15)
        j = J(u, .55 * r, .55 * l, 1, d=.11); ax.plot(x + u * w, y0 + j, color=RED, zorder=4, lw=2.2); ax.fill_between(x + u * w, y0, y0 + j, color=RED, alpha=.2, lw=0); L(ax, (x, y0), (x, y0 + .55 * l), color=RED); L(ax, (x + w, y0), (x + w, y0 + .55 * r), color=RED); T(ax, x + w / 2, y0 - 2.2, n[k], fs=15)
    ar(ax, (X[0], yb + 2.1), (X[0] + w, yb + 2.1), style='<|-|>', lw=1.3, ms=11); T(ax, X[0] + w / 2, yb + 2.42, '$h$')
    for k in range(5):
        m = F[k + 1]; c = X[k] + w + g / 2
        for i in range(m): ar(ax, (c + (i - (m - 1) / 2) * .2, yb + .1), (c + (i - (m - 1) / 2) * .2, yb + 1.9), BLUE, lw=1.6, ms=11)
        T(ax, c, yb + 2.45, r'$\Phi$' if m == 1 else rf'${m}\Phi$', BLUE)
    T(ax, X[1] + w / 2, y0 - 3.0, 'Primary winding'); T(ax, X[4] + w / 2, y0 - 3.0, 'Secondary winding'); return f

def _winpat(ax, x0, y0, dx=1.0, dy=1.0, r=.23):
    for i in range(4):
        for j in range(4): cross(ax, x0 + i * dx, y0 + j * dy, r, i < 2, ORANGE if i < 2 else GREEN)
@fig('EE464/leakage_flux')
def leakage_flux():
    f, ax = cv(-.1, 17.9, -.1, 7.4, .72)
    ax.add_patch(Rectangle((0, 0), 7, 7.2, fc=STEEL, ec=INK, lw=2.2)); ax.add_patch(Rectangle((1.6, 1.6), 4, 4, fc='white', ec=INK, lw=2.2)); _winpat(ax, 2.1, 2.1)
    for x, s, c in ((2.6, 'Primary\nwinding', ORANGE), (4.6, 'Secondary\nwinding', GREEN)): ax.plot([x - .75, x - .65, x - .1, x, x + .1, x + .65, x + .75], [5.75, 5.9, 5.9, 6.08, 5.9, 5.9, 5.75], color=INK, lw=1.8); T(ax, x, 6.55, s, c, fs=16)
    ar(ax, (1.0, 1.6), (1.0, 2.5)); T(ax, .75, 2.3, '$y$'); ar(ax, (1.6, 1.05), (2.5, 1.05)); T(ax, 2.2, .72, '$x$'); L(ax, (.8, 1.6), (1.55, 1.6), lw=1.3); L(ax, (1.6, .85), (1.6, 1.55), lw=1.3)
    T(ax, 5.5, .8, 'Core\n$\\mu \\gg \\mu_0$', fs=16)
    o = 9.2; ax.add_patch(Rectangle((o, 0), 7, 7.2, fc=STEEL, ec=INK, lw=2.2)); ax.add_patch(Rectangle((o + 1.6, 1.6), 4, 4, fc='white', ec=INK, lw=2.2)); _winpat(ax, o + 2.1, 2.1)
    ax.add_patch(FancyBboxPatch((o + .3, .3), 6.4, 6.6, boxstyle='round,pad=0,rounding_size=.25', fc='none', ec=BLUE, lw=5, zorder=3)); ar(ax, (o + 6.7, 3.4), (o + 6.7, 4.2), BLUE, lw=4, ms=30); T(ax, o + 7.2, 3.8, 'Mutual\nflux\n$\\Phi_M$', BLUE, ha='left')
    for k, (xr, m) in enumerate(((2.6, 1.42), (3.45, 1.27), (3.6, 1.12), (4.6, .95))):                                                        # up between the layers, back through the core
        ax.add_patch(FancyBboxPatch((o + m, m), xr - m, 7.2 - 2 * m, boxstyle='round,pad=0,rounding_size=.15', fc='none', ec=BLUE, lw=1.6, zorder=3)); ar(ax, (o + 2.1 + .22 * k, 7.2 - m), (o + 1.75 + .22 * k, 7.2 - m), BLUE, lw=1.4, ms=14)
    T(ax, o + 2.9, 6.55, 'Leakage flux', BLUE, fs=16); return f

@fig('EE464/mmf_distribution')
def mmf_distribution():
    f, ax = cv(-1.6, 8.6, -.9, 10.2, .72); X = [.6, 2.4, 4.3, 6.1]; r = .27; n = ['Layer 1', 'Layer 2', 'Layer 2', 'Layer 1']; H = [0, 1.25, 2.5, 1.25, 0]
    for k, x in enumerate(X):
        for j in range(4): cross(ax, x, 4.35 + .62 * j, r, k < 2, ORANGE if k < 2 else GREEN)
        T(ax, x, 7.4, n[k], rotation=90)
        for q in (x - r, x + r): L(ax, (q, 0), (q, 3.95), color=GREY, lw=1.3, ls=(0, (2, 3)))
    for m, s, c in ((1.5, 'Primary\nwinding', ORANGE), (5.2, 'Secondary\nwinding', GREEN)): ax.plot([m - 1.2, m - 1.05, m - .12, m, m + .12, m + 1.05, m + 1.2], [8.35, 8.55, 8.55, 8.75, 8.55, 8.55, 8.35], color=INK, lw=1.8); T(ax, m, 9.4, s, c)
    ar(ax, (0, 0), (0, 3.5)); ar(ax, (0, 0), (8.2, 0)); T(ax, -.2, 3.5, r'$\mathcal{F}(x)$', ha='right'); T(ax, 8.1, -.4, '$x$')
    p = [(0, 0)]
    for k, x in enumerate(X): p += [(x - r, H[k]), (x + r, H[k + 1])]
    p.append((7.6, 0)); ax.fill_between(*zip(*p), color=BLUE, alpha=.1, lw=0); L(ax, *p, color=BLUE, lw=3, z=5)
    for y, s in ((0, '0'), (1.25, '$4i$'), (2.5, '$8i$')): L(ax, (-.12, y), (.12, y)); T(ax, -.28, y, s, ha='right')
    L(ax, (0, 1.25), (X[0], 1.25), color=LIGHT, lw=1.2, ls='--', z=1); L(ax, (0, 2.5), (X[1], 2.5), color=LIGHT, lw=1.2, ls='--', z=1); return f

@fig('EE464/interleaved_winding')
def interleaved_winding():
    f, ax = cv(-1.9, 13.3, -.9, 7.3, .72); w, g = 1.35, .75; u = np.linspace(0, 1, 100); d = .22; e = np.exp(-(1 - u) / d); e = (e - e[0]) / (1 - e[0]); x = .3; P = [(0, 0)]
    for k in range(6):
        pri = k % 2 == 0; ax.add_patch(Rectangle((x, 4.0), w, 2.2, fc='#f6e3cf' if pri else '#dcebdd', ec='none', zorder=1)); L(ax, (x, 6.2), (x, 4), (x + w, 4), (x + w, 6.2), lw=2.4); T(ax, x + w / 2, 6.6, 'pri' if pri else 'sec', ORANGE if pri else GREEN)
        cross(ax, x + (w - .38 if pri else .38), 5.35, .24, pri, RED); T(ax, x + (w - .38 if pri else .45), 4.65, '$i$' if pri else '$-i$', RED)
        for q in (x, x + w): L(ax, (q, 0), (q, 3.9), color=GREY, lw=1.3, ls=(0, (2, 3)))
        P += list(zip(x + w * u, (e if pri else e[::-1]) * .75)); x += w + g
    P.append((x, 0)); ax.fill_between(*zip(*P), color=BLUE, alpha=.12, lw=0); L(ax, *P, color=BLUE, lw=3, z=5); ar(ax, (0, 0), (0, 3.3)); ar(ax, (0, 0), (13, 0)); T(ax, -.2, 3.2, 'MMF\n' + r'$\mathcal{F}(x)$', ha='right'); T(ax, 12.9, -.4, '$x$')
    for y, s in ((0, '0'), (.75, '$i$'), (1.5, '$2i$'), (2.25, '$3i$')): L(ax, (-.12, y), (.12, y)); T(ax, -.28, y, s, ha='right')
    return f

@fig('EE464/interleaved')
def interleaved():
    f, ax = cv(-3.6, 14, -.9, 11, .62); r = .45; X = [.85, 2.35, 3.85, 5.45, 7.05, 8.6]; W = 9.45; H = [0, 1, 2, 3, 2, 1, 0]
    t = np.linspace(0, 1, 80); xe = -2.9 + .35 * np.sin(2 * np.pi * t * 1.5) - .25 * np.cos(2 * np.pi * t); ax.add_patch(Polygon([(-1.9, 10.7), (11, 10.7), (11, 4.4), (-1.9, 4.4)] + list(zip(xe, 4.6 + 5.9 * t)), fc=STEEL, ec=INK, lw=2, zorder=1))
    ax.add_patch(Rectangle((0, 5.6), W, 3.9, fc='white', ec=INK, lw=2, zorder=2))
    for k, x in enumerate(X):
        for j in range(4): cross(ax, x, 6.15 + .93 * j, r, k >= 3, ORANGE if k < 3 else GREEN)
        for q in (x - r, x + r): L(ax, (q, -.3), (q, 5.75), color=GREY, lw=1.2, ls=(0, (4, 3)))
    cross(ax, 11.9, 8.6, .42, False, ORANGE); T(ax, 12.5, 8.6, 'Primary', ORANGE, ha='left'); cross(ax, 11.9, 7.1, .42, True, GREEN); T(ax, 12.5, 7.1, 'Secondary', GREEN, ha='left')
    ar(ax, (0, -.5), (0, 4.1)); ar(ax, (W, -.5), (W, 4.1)); ar(ax, (-1.5, 0), (11.6, 0)); T(ax, -.35, 3.8, 'MMF', ha='right'); T(ax, -.35, -.45, '0'); T(ax, W + .45, -.45, '$b_w$'); T(ax, 11.9, 0, '$x$')
    p = [(0, 0)]
    for k, x in enumerate(X): p += [(x - r, .95 * H[k]), (x + r, .95 * H[k + 1])]
    p.append((W, 0)); ax.fill_between(*zip(*p), color=BLUE, alpha=.12, lw=0); L(ax, *p, color=BLUE, lw=3, z=5); L(ax, (X[3], 2.85), (10, 2.85), color=GREY, lw=1.3, ls=(0, (4, 3))); T(ax, 10.1, 2.85, r'$N_{pri} I_{pri} = N_{sec} I_{sec}$', ha='left'); return f

def _sandwich(parts, o):
    """winding portions in the window: parts = (name, x0, x1, change of the MMF)"""
    f, ax = cv(-9.2, 9.2, -3.1, 8.3, .58); ax.add_patch(Rectangle((-7, 4.3), 14, 3.8, fc=STEEL, ec=INK, lw=2, zorder=1)); y, p, a = 0, [(-7, 0)], 1.55
    for n, x0, x1, dm in parts:
        c = ORANGE if n[0] == 'P' else GREEN; ax.add_patch(Rectangle((x0, 4.6), x1 - x0, 3.2, fc='#f6e3cf' if n[0] == 'P' else '#dcebdd', ec=INK, lw=1.8, zorder=2)); T(ax, (x0 + x1) / 2, 6.2, n if len(n) == 1 else rf'$\dfrac{{{n[0]}}}{{{n[2]}}}$', c, fs=19); p.append((x0, a * y)); y += dm; p.append((x1, a * y))
        for q in (x0, x1): L(ax, (q, -1.8), (q, 4.5), color=GREY, lw=1.2, ls=(0, (4, 3)))
    p.append((7, 0)); ax.fill_between(*zip(*p), color=BLUE, alpha=.12, lw=0); L(ax, *p, color=BLUE, lw=3, z=5); ar(ax, (-8, 0), (8.3, 0)); ar(ax, (0, -2.7), (0, 3.7)); T(ax, .3, 3.4, 'MMF', ha='left'); T(ax, 8.6, -.05, '$x$'); T(ax, .3 * o, -.42, 'O')
    for q in (-7, 7): L(ax, (q, -.2), (q, 4.2), color=GREY, lw=1.2, ls=(0, (4, 3)))
    return f, ax, a
@fig('EE464/interleaved2')
def interleaved2():
    f, ax, a = _sandwich([('P/2', -6.4, -3.7, 1), ('S', -2.6, 2.6, -2), ('P/2', 3.7, 6.4, 1)], -1); q = r'\dfrac{N_{pri} I_{pri}}{2}'
    L(ax, (-7.2, a), (0, a), color=BLUE, lw=1.2, ls='--'); L(ax, (0, -a), (7.2, -a), color=BLUE, lw=1.2, ls='--'); T(ax, -7.35, a, f'${q}$', BLUE, ha='right', fs=16); T(ax, 7.35, -a, f'$-{q}$', BLUE, ha='left', fs=16); return f
@fig('EE464/interleaved3')
def interleaved3():
    f, ax, a = _sandwich([('P/4', -6.6, -5.3, 1), ('S/2', -4.6, -1.9, -2), ('P/2', -1.25, 1.25, 2), ('S/2', 1.9, 4.6, -2), ('P/4', 5.3, 6.6, 1)], 1); q = r'\dfrac{N_{pri} I_{pri}}{4}'
    L(ax, (-7.2, a), (1.25, a), color=BLUE, lw=1.2, ls='--'); L(ax, (-1.25, -a), (7.2, -a), color=BLUE, lw=1.2, ls='--'); T(ax, -7.35, a, f'${q}$', BLUE, ha='right', fs=16); T(ax, 7.35, -a, f'$-{q}$', BLUE, ha='left', fs=16); return f

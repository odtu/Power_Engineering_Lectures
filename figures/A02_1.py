"""Package A02, part 1: EE361/05 to 09, fields, B-H curves, eddy currents."""
from kit import *
import kit
from scipy.special import ellipk, ellipe
from scipy.interpolate import PchipInterpolator, CubicSpline
from contourpy import contour_generator

# ---------- helpers ----------
def tube(ax, x, y, z, color=ORANGE, lw=4): ax.plot(x, y, color=kit._dark(color), lw=lw + 1.7, zorder=z, solid_capstyle='round'); ax.plot(x, y, color=color, lw=lw, zorder=z + .004, solid_capstyle='round')
def tip(ax, p, d, color=INK, size=17, z=5):
    """arrow head at p in the direction d"""
    d = np.array(d, float); d /= np.hypot(*d); p = np.array(p, float)
    ax.annotate('', p + .012 * d, p - .012 * d, arrowprops=dict(arrowstyle='-|>', color=color, lw=.1, mutation_scale=size, shrinkA=0, shrinkB=0), zorder=z)
def oval(ax, c, a, b, t0=0, t1=360, color=INK, lw=2, arrows=(), rev=False, z=3, ls='-'):
    """ellipse arc; arrows = angles with a head, anticlockwise unless rev"""
    t = np.radians(np.linspace(t0, t1, 200)); ax.plot(c[0] + a * np.cos(t), c[1] + b * np.sin(t), color=color, lw=lw, zorder=z, ls=ls); s = -1 if rev else 1
    for q in np.radians(arrows): tip(ax, (c[0] + a * np.cos(q), c[1] + b * np.sin(q)), (-s * a * np.sin(q), s * b * np.cos(q)), color, z=z + .1)
def helix(ax, x0, y0, R, b, p, n, lead=1.6, z=(2, 6), lw=4, color=ORANGE):
    """coil on a vertical axis seen from slightly above, leads to the left. A current into the lower lead gives a field upwards. Returns lead ends (lower, upper)."""
    for k in range(2 * n):
        t = np.linspace(np.pi * (k + 1), np.pi * (k + 2), 60); tube(ax, x0 + R * np.cos(t), y0 + p * (t - np.pi) / (2 * np.pi) + b * np.sin(t), z[k % 2 == 0] + .01 * k, color, lw)
    q = []
    for y in (y0, y0 + p * n): tube(ax, [x0 - R - lead, x0 - R], [y, y], z[0] + .3, color, lw); q.append((x0 - R - lead, y))
    return q
def psi(r, z, loops):
    """flux function r*A of current loops [(radius, height)]: its contours are field lines"""
    s = 0; r = np.maximum(r, 1e-6)
    for a, h in loops:
        k2 = np.minimum(4 * a * r / ((a + r) ** 2 + (z - h) ** 2), 1 - 1e-9); s = s + np.sqrt(a * r) / np.sqrt(k2) * ((1 - k2 / 2) * ellipk(k2) - ellipe(k2))
    return s
def field(loops, starts, R=6, H=6, n=500):
    """field lines (both halves) that cross the plane z = 0 at the radii `starts`; each runs in the direction of the field for a field up on the axis"""
    r, z = np.linspace(0, R, n), np.linspace(-H, H, n); g = contour_generator(r, z, psi(r[None, :], z[:, None], loops)); out = []
    for s in starts:
        for L in g.lines(float(psi(np.array(s), np.array(0.), loops))):
            i = np.argmin(np.abs(L[:, 1]) + 50 * (L[:, 0] > s * 1.05))                      # crossing inside the coil: must run upwards
            j = min(max(i, 1), len(L) - 2); L = L if L[j + 1, 1] > L[j - 1, 1] else L[::-1]
            out.append(L)
    return out
def heads(ax, L, ks, m=1, c=(0, 0), swap=False, color=BLUE, z=4.2):
    for k in ks:
        i = int(k * (len(L) - 3)) + 1; p, d = L[i], L[i + 1] - L[i - 1]; p, d = np.array([m * p[0], p[1]]), np.array([m * d[0], d[1]])
        if swap: p, d = p[::-1], d[::-1]
        tip(ax, p + c, d, color, 16, z)

# ---------- lecture 05 ----------
@fig('EE361/A02_ampere')
def ampere():
    f, ax = canvas(8.6, 5.8, (-4.9, 5.3), (-3.3, 3.6))
    ax.plot([0, 0], [-3.2, -.1], color=RED, lw=5, zorder=2); ax.plot([0, 0], [-.1, 3], color=RED, lw=5, zorder=4); tip(ax, (0, 3.35), (0, 1), RED, 30); ax.text(.3, 3.1, '$I$', color=RED, fontsize=22, va='center')
    for a in (1.1, 2.4, 3.8):
        b = .3 * a; oval(ax, (0, 0), a, b, 0, 180, BLUE, 2.4, (70,), z=1); oval(ax, (0, 0), a, b, 180, 360, BLUE, 2.4, (290,), z=5)
    note(ax, 'Current carrying\nwire', (-.08, 1.9), (-2.9, 2.6)); note(ax, 'Magnetic field line', (2.6, .84), (3.3, 2.1)); ax.text(3.95, -.75, r'$\vec{H}$', color=BLUE, ha='center', fontsize=20)
    return f

@fig('EE361/A02_bh_air')
def bh_air():
    f, ax = plot(9, 5, '$H$ (A/m)', '$B$ (T)'); H = np.array([0, 2000]); ax.plot(H, 4e-7 * np.pi * H, color=BLUE, lw=3)
    ax.set_xlim(0, 2100); ax.set_ylim(0, .003); ax.set_xticks(range(0, 2001, 200)); ax.set_yticks(np.arange(0, .0031, .0005)); ax.yaxis.set_major_formatter(lambda v, _: f'{v:.4f}'.rstrip('0').rstrip('.') if v else '0')
    m = 4e-7 * np.pi; ax.plot([800, 1600, 1600], [800 * m, 800 * m, 1600 * m], color=GREY, lw=1.4, ls=(0, (4, 4))); ax.text(1200, 800 * m - .00016, r'$\Delta H$', ha='center', va='center'); ax.text(1625, 1200 * m, r'$\Delta B$', va='center')
    ax.text(300, .0023, r'slope $=\mu_0=4\pi\times10^{-7}$ H/m', color=BLUE); return f

@fig('EE361/A02_bh_permeability')
def bh_perm():
    f, ax = plot(9, 6.2, grid=False); x = np.linspace(0, 10, 500); g = lambda x: 4.6 * np.tanh(x / 1.9) + .1 * x; h = 4.2
    ax.plot(x, g(x), color=BLUE, lw=3.4); ax.plot(x, .1 * x, color=GREEN, lw=3.4); ax.plot([0, h], [0, g(h)], color=RED, lw=2.2); s = .1 + 4.6 / 1.9 / np.cosh(h / 1.9) ** 2
    ax.plot([h, h + 2.2, h + 2.2, h], [g(h), g(h) + 2.2 * s, g(h), g(h)], color=RED, lw=1.8); ax.plot([h, h], [0, g(h)], color=GREY, lw=1.4, ls=(0, (4, 4))); ax.plot(h, g(h), 'o', mfc='white', mec=INK, ms=10, mew=1.8, zorder=5)
    ax.text(h + 1.1, g(h) - .28, '$dH$', ha='center', va='center'); ax.text(h + 2.35, g(h) + .06, '$dB$', va='center'); ax.text(h + .15, 3.3, '$B$'); ax.text(3.1, .42, '$H$', va='bottom', ha='center')
    ax.text(5.2, 5.95, 'Incremental permeability\n' + r'$\mu=dB/dH$', color=RED, ha='center', va='center'); ax.text(h + .2, 2.0, 'Apparent permeability\n' + r'$\mu=B/H$', color=RED, va='center')
    ax.text(.35, 5.0, 'B-H curve of\nsoft magnetics', color=BLUE, va='center'); ax.text(8.2, 1.35, 'B-H curve of\nlinear material', color=GREEN, ha='center', va='center')
    ax.set_xlim(0, 10.3); ax.set_ylim(0, 6.5); ax.set_xticks([0], ['0']); ax.set_yticks([]); ax.set_xlabel('Magnetic field strength $H$ (A/m)', loc='right'); ax.set_ylabel('Magnetic flux density $B$ (T)'); return f

@fig('EE361/A02_short_coil')
def short_coil():
    f, ax = canvas(8.4, 7, (-5.4, 5.4), (-4.5, 4.5)); R, w, n = 1.75, .42, 4; p = 1.05; x0 = -n * p / 2
    # axis horizontal: the near side of each turn is shifted to the left; current goes up in front, field inside points left
    for k in range(2 * n):
        t = np.linspace(np.pi * (k - .5), np.pi * (k + .5), 60); tube(ax, x0 + p * (t + np.pi / 2) / (2 * np.pi) - w * np.cos(t), R * np.sin(t), (6 if k % 2 == 0 else 2) + .01 * k)
    tube(ax, [x0, x0], [-R, -3.2], 2.5); xe = x0 + n * p; tube(ax, [xe, xe], [-R, -3.2], 2.5)
    q = x0 + p * .25 - w; ax.annotate('', (q - .42, .75), (q - .42, -.55), arrowprops=dict(arrowstyle='-|>', color=RED, lw=2.8, mutation_scale=22), zorder=9); ax.text(q - .75, .1, '$i$', color=RED, fontsize=22, ha='center', va='center', zorder=9)
    loops = [(R, x0 + p * (k + .5)) for k in range(n)]
    for L in field(loops, (.35, .85, 1.2, 1.42), 9, 9):
        X, Y = -L[:, 1], L[:, 0]; closed = np.hypot(X[0] - X[-1], Y[0] - Y[-1]) < .1; i = np.argmax(Y)
        for m in (1, -1):
            ax.plot(X, m * Y, color=GREEN, lw=2, zorder=4)
            if closed: tip(ax, (X[i], m * Y[i]), (1, 0), GREEN, 18, 4.2)
            else:
                for q in (3.2, -3.4): j = np.argmin(abs(X - q) + 9 * (Y > 3)); tip(ax, (X[j], m * Y[j]), (X[j + 2] - X[j - 2], m * (Y[j + 2] - Y[j - 2])), GREEN, 18, 4.2)
    ax.text(.05, 4.05, r'$\Phi$', color=GREEN, fontsize=22, ha='center'); return f

@fig('EE361/A02_kirchhoff')
def kirchhoff():
    f, ax = canvas(12, 5.2, (0, 15), (-.6, 5.9)); c = np.array([3.3, 3.1])
    for n, a, inn in (('a', 232, 1), ('b', 308, 1), ('c', 195, 1), ('d', 345, 1), ('e', 128, 0), ('f', 52, 0)):
        u = np.array([np.cos(np.radians(a)), np.sin(np.radians(a))]); q, s = c + 1.7 * u, 1 if u[0] > 0 else -1; ax.plot(*zip(c, q, q + [s * .25, 0]), color=INK, lw=2); box(ax, q[0] + (.25 if s > 0 else -1.05), q[1] - .17, .8, .34, fill='#dfe6f2'); ax.plot([q[0] + s * 1.05, q[0] + s * 1.35], [q[1]] * 2, color=INK, lw=2)
        m = c + 1.0 * u; tip(ax, m, -u if inn else u, RED, 22); k = np.array([-u[1], u[0]]) * (.33 if s < 0 else -.33); ax.text(*(m - k), f'${n}$', color=RED, ha='center', va='center', fontsize=20)
    ax.plot(*c, 'o', color=INK, ms=10); ax.text(c[0], .15, 'First law\n$a+b+c+d=e+f$', ha='center', va='center', linespacing=1.5)
    x0, x1, y0, y1 = 9, 14, 1.5, 4.9; ax.plot([x0, x1, x1, x0, x0], [y0, y0, y1, y1, y0], color=INK, lw=2)
    for n, x, y, v, sg in (('d', 10.6, y1, 0, '+-'), ('e', 12.6, y1, 0, '+-'), ('c', x0, 3.2, 1, '-+'), ('f', x1, 3.2, 1, '+-'), ('b', 10.6, y0, 0, '-+')):
        w, h = (.34, .8) if v else (.8, .34); box(ax, x - w / 2, y - h / 2, w, h, fill='#dfe6f2'); o = -.45 if x == x0 else .45
        for g, e in zip(sg, (-1, 1)): ax.text(x + (o if v else .72 * e), y + (-.72 * e if v else .3), g.replace('-', '\u2212'), color=BLUE, ha='center', va='center')
        ax.text(x + (o if v else 0), y + (0 if v else .42), f'${n}$', color=BLUE, ha='center', va='center', fontsize=20)
    ax.add_patch(Circle((12.6, y0), .42, fc='white', ec=INK, lw=2, zorder=3)); ax.text(12.6, y0, '$a$', color=BLUE, ha='center', va='center', fontsize=20, zorder=4); ax.text(12.6, 2.45, 'Voltage\nsource', ha='center', va='center', fontsize=15, linespacing=1.05); ax.text(11.9, 1.8, '\u2212', color=BLUE, ha='center', va='center'); ax.text(13.3, 1.8, '+', color=BLUE, ha='center', va='center')
    ax.text(11.5, .15, 'Second law\n$a+b+c+d+e+f=0$', ha='center', va='center', linespacing=1.5); return f

# ---------- lecture 06 ----------
def loop(H, Hm=1., Hc=.16, w=.33, Bs=1., m=.12):
    """(rising, falling) branch of a closed hysteresis loop"""
    g = lambda h: Bs * np.tanh(h / w) + m * h; d = (g(Hm + Hc) - g(Hm - Hc)) / 2
    return g(H - Hc) + d, g(H + Hc) - d

@fig('EE361/A02_hysteresis_loop')
def hyst_loop():
    f, ax = canvas(10.4, 6.8, (-1.75, 1.75), (-1.45, 1.5)); ax.set_aspect('auto'); H = np.linspace(-1, 1, 900); up, dn = loop(H, Hc=.24, w=.42)
    s = dict(arrowstyle='-|>', color=INK, lw=1.4, mutation_scale=15, shrinkA=0, shrinkB=0); ax.annotate('', (1.5, 0), (-1.5, 0), arrowprops=s); ax.annotate('', (0, 1.35), (0, -1.3), arrowprops=s)
    a, d = (1, up[-1]), (-1, up[0]); z = lambda b: np.interp(0, b, H); b, c, e, F = (0, np.interp(0, H, dn)), (z(dn), 0), (0, np.interp(0, H, up)), (z(up), 0)
    for q, col, k in ((dn, BLUE, H > c[0]), (dn, ORANGE, H <= c[0]), (up, PURPLE, H < F[0]), (up, GREEN, H >= F[0])): ax.plot(H[k], q[k], color=col, lw=3.2)
    x = np.linspace(0, 1, 200); r1, r2 = loop(x, Hc=.24, w=.42); i = r1 + (r2 - r1) * (.5 * np.exp(-(x / .4) ** 2) + .12 * x) ; ax.plot(x, i, color=RED, lw=2.4, ls=(0, (5, 4)))
    for q, br, col, sg in ((.5, dn, BLUE, -1), (-.55, dn, ORANGE, -1), (-.5, up, PURPLE, 1), (.6, up, GREEN, 1)): j = np.argmin(abs(H - q)); ax.annotate('', (H[j + 9 * sg], br[j + 9 * sg]), (H[j], br[j]), arrowprops=dict(arrowstyle='-|>', color=col, mutation_scale=24))
    for p, n in zip((a, b, c, d, e, F), 'abcdef'): ax.plot(*p, 'o', ms=20, mfc='#dfe6f2', mec=INK, mew=1.2, zorder=5); ax.text(*p, n, ha='center', va='center', zorder=6, fontsize=15)
    ax.text(1.09, a[1], 'Saturation', va='center'); ax.text(-1.09, d[1], 'Saturation\nin opposite\ndirection', va='center', ha='right'); note(ax, 'Retentivity', (-.06, b[1]), (-.62, b[1] + .27)); note(ax, 'Coercivity', (c[0] - .05, .05), (-.85, .38))
    ax.text(.05, 1.3, '$B$', fontsize=20); ax.text(.16, 1.3, 'Flux density'); ax.text(.05, -1.33, '$-B$', fontsize=20); ax.text(.25, -1.33, 'Flux density in opposite direction'); ax.text(1.56, 0, '$H$', fontsize=20, va='center'); ax.text(1.5, -.1, 'Magnetizing\nforce', ha='right', va='top'); ax.text(-1.55, 0, '$-H$', fontsize=20, ha='right', va='center'); ax.text(-1.5, -.1, 'Magnetizing force\nin opposite direction', va='top')
    ax.set_xlim(-1.78, 1.68); return f

@fig('EE361/A02_hysteresis_energy')
def hyst_energy():
    f, axs = plt.subplots(1, 2, figsize=(13, 5.4)); H = np.linspace(-1, 1, 1200); up, dn = loop(H, Hc=.17, w=.36); Bm = up[-1]
    for k, ax in enumerate(axs):
        ax.axis('off'); s = dict(arrowstyle='-|>', color=INK, lw=1.4, mutation_scale=15, shrinkA=0, shrinkB=0); ax.annotate('', (1.25, 0), (-1.15, 0), arrowprops=s); ax.annotate('', (0, 1.35), (0, -1.25), arrowprops=s)
        br, col = ((up, RED), (dn, GREEN))[k]; m = H >= 0; ax.fill_between(H[m], br[m], Bm, color=col, alpha=.2, lw=0); ax.plot([0, 1], [Bm, Bm], color=GREY, lw=1.2, ls=(0, (4, 4)))
        ax.plot(H, up, color=INK, lw=2.4); ax.plot(H, dn, color=INK, lw=2.4); ax.plot(H[m], br[m], color=col, lw=3.6)
        for q, b, g in ((.5, dn, -1), (-.3, dn, -1), (-.5, up, 1), (.32, up, 1)): j = np.argmin(abs(H - q)); ax.annotate('', (H[j + 9 * g], b[j + 9 * g]), (H[j], b[j]), arrowprops=dict(arrowstyle='-|>', color=col if (b is br and q > 0) else INK, mutation_scale=22))
        ax.plot(1, Bm, 'o', color=INK, ms=7); ax.text(1.05, Bm, '$P_2$', va='center'); r = np.interp(0, H, br); ax.plot(0, r, 'o', color=INK, ms=7); ax.text(.06 if k == 0 else -.05, r - .06 if k == 0 else r + .06, ('$P_1$', '$P_3$')[k], ha='left' if k == 0 else 'right', va='center')
        ax.text(-.05, 1.3, 'flux density $B$', ha='right', va='center'); ax.text(1.25, -.12, 'field strength $H$', ha='right', va='center'); ax.text(.05, -1.5, ('Energy used to establish the field', 'Energy released by collapse of the field')[k], color=col, ha='center', va='center'); ax.set_xlim(-1.2, 1.3); ax.set_ylim(-1.6, 1.4)
    f.subplots_adjust(wspace=.08); return f

@fig('EE361/B-H_loop')
def bh_loops():
    f, ax = plot(9.6, 5.8); ax.spines[['top', 'right']].set_visible(True); ax.set_xlim(-150, 150); ax.set_ylim(-1.8, 1.8); ax.set_yticks(np.arange(-1.8, 1.9, .6)); ax.set_xticks(range(-150, 151, 50)); fm = lambda v, _: f'{v:g}'.replace('-', '\u2212'); ax.xaxis.set_major_formatter(fm); ax.yaxis.set_major_formatter(lambda v, _: f'{round(v, 1) + 0.:g}'.replace('-', '\u2212'))
    big = {1.7: (RED, [(138, 1.7), (75, 1.675), (40, 1.645), (0, 1.59), (-12, 1.45), (-18, 1.2), (-21, .7), (-22, 0), (-24, -.4), (-29, -.9), (-37, -1.25), (-50, -1.45), (-75, -1.57), (-105, -1.65), (-138, -1.7)]),
           1.5: (ORANGE, [(46, 1.49), (41, 1.5), (25, 1.49), (10, 1.45), (-3, 1.34), (-11, 1.08), (-16, .6), (-19.6, 0), (-22, -.5), (-26, -.95), (-33, -1.25), (-41, -1.41), (-46, -1.49)]),
           1.2: (GREEN, [(27.5, 1.17), (25, 1.2), (12, 1.16), (0, 1.06), (-8, .84), (-14, .4), (-17.8, 0), (-20, -.45), (-23, -.82), (-26.5, -1.07), (-27.5, -1.17)])}
    for Bm, (c, q) in big.items():
        q = np.array(q, float); L = np.r_[q, -q[1:]]; s = np.r_[0, np.cumsum(np.hypot(np.diff(L[:, 0] / 50), np.diff(L[:, 1])))]; u = np.linspace(0, s[-1], 900)
        ax.plot(PchipInterpolator(s, L[:, 0])(u), PchipInterpolator(s, L[:, 1])(u), color=c, lw=2.2, label=f'{Bm} T')
    t = np.linspace(0, 2 * np.pi, 400)
    for Bm, Ht, Hc, c in ((1.0, 14, 14.8, '#0e8a9c'), (.8, 10.5, 12, BLUE), (.5, 8, 8.8, PURPLE), (.3, 5.5, 5.8, INK)): ax.plot(Ht * np.sin(t) - Hc * np.sign(np.cos(t)) * abs(np.cos(t)) ** .9 * -1, Bm * np.sin(t), color=c, lw=2.2, label=f'{Bm} T')
    ax.legend(loc='center right', framealpha=1, edgecolor=LIGHT, fancybox=False, fontsize=16, handlelength=1.4, bbox_to_anchor=(.95, .5)); ax.text(-146, 1.5, '$B$ (T)'); ax.text(146, -1.62, '$H$ (A/m)', ha='right')
    for p, n, q in (((0, 1.59), '$B_R$', (-44, 1.62)), ((-22, 0), '$H_C$', (-52, .38))): ax.plot(*p, 'o', color=INK, ms=7, zorder=6); ax.annotate(n, p, q, arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.4, shrinkB=5, mutation_scale=15), ha='center', va='center', fontsize=20)
    return f

@fig('EE361/eddy_current')
def eddy_current():
    f, ax = canvas(9.6, 6.2, (-.4, 11.6), (-.4, 7.6)); P = [(0, 1.05), (3.6, 3.9), (11.2, 3.9), (7.6, 1.05)]
    ax.add_patch(Polygon([(0, 1.05), (7.6, 1.05), (7.6, .1), (0, .1)], fc=STEEL, ec=INK, lw=1.8)); ax.add_patch(Polygon([(7.6, 1.05), (11.2, 3.9), (11.2, 2.95), (7.6, .1)], fc=STEEL_SIDE, ec=INK, lw=1.8)); ax.add_patch(Polygon(P, fc=STEEL_TOP, ec=INK, lw=1.8, joinstyle='round')); ax.text(.35, .56, 'DUT', va='center')
    c = np.array([5.3, 2.45])
    for a in (.75, 1.35, 2.0): oval(ax, c, a, .37 * a, color=RED, lw=2.6, arrows=(275, 95), rev=True, z=1.5)
    n, p, R = 4, .55, 1.05; y0 = 3.7; helix(ax, 5.3, y0, R, .3, p, n, lead=0); xa, xb, yt = 3.0, 3.6, 6.75
    tube(ax, [5.3 - R, xa, xa], [y0, y0, yt], 2.3); tube(ax, [5.3 - R, xb, xb], [y0 + n * p, y0 + n * p, yt], 2.3)
    for x in (xa, xb): ax.plot(x, yt, 'o', mfc='white', mec=ORANGE, ms=9, mew=2, zorder=9)
    ax.text((xa + xb) / 2, yt + .28, r'$\sim$', ha='center', va='center', fontsize=26); ax.text(xa - .25, yt + .2, 'AC', ha='right', va='center'); ax.text(xa - .3, 6.15, 'COIL', ha='right', va='center', color=ORANGE)
    q = np.array([5.3, y0 + p * n / 2])
    for l in field([(R, p * (k - (n - 1) / 2)) for k in range(n)], (.72, .84), 6, 6):
        for m in (1, -1): ax.plot(q[0] + m * l[:, 0], q[1] + l[:, 1], color=BLUE, lw=2.2, zorder=4); i = np.argmax(l[:, 0]); tip(ax, (q[0] + m * l[i, 0], q[1] + l[i, 1]), (0, -1), BLUE, 18, 4.2)
    ax.text(8.6, 6.6, 'electromagnetic\nfield', color=BLUE, ha='center', va='center'); ax.text(9.1, 3.2, 'eddy\ncurrents', color=RED, ha='center', va='center')
    return f

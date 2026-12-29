"""Package A02, part 4: EE361/24 core materials."""
from kit import *
import importlib.util, os, kit
_s = importlib.util.spec_from_file_location('A02_1_h', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'A02_1.py')); _k = dict(kit.FIGS); kit.FIGS.clear(); _m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m); kit.FIGS.clear(); kit.FIGS.update(_k)
tip = _m.tip; FE, FET, FES = '#8b909a', '#a9aeb8', '#666b75'       # ferrite grey: front, top, side
def lines(ax, pts, depth, n, lw=.7, z=2.05):
    """lamination lines on the side walls: the polyline pts repeated at n - 1 depths"""
    p, D = np.array(pts, float), np.array(depth)
    for k in range(1, n): q = p + D * k / n; ax.plot(q[:, 0], q[:, 1], color=INK, lw=lw, zorder=z)

@fig('EE361/A02_ei_laminations')
def ei_lam():
    f, ax = canvas(10, 6.4, (-3.4, 9.4), (-.7, 7.4)); D = (.95, .65); E = [(0, 0), (4.8, 0), (4.8, 6), (0, 6), (0, 5), (3.8, 5), (3.8, 4), (0, 4), (0, 2), (3.8, 2), (3.8, 1), (0, 1)]
    solid(ax, E, depth=D); lines(ax, [(4.8, 0), (4.8, 6), (0, 6)], D, 12); lines(ax, [(0, 4), (3.8, 4)], D, 12, z=2.02); lines(ax, [(0, 1), (3.8, 1)], D, 12, z=2.02)
    solid(ax, [(-2.6, 0), (-1.6, 0), (-1.6, 6), (-2.6, 6)], depth=(.9, .6), z=3); lines(ax, [(-1.6, 0), (-1.6, 6), (-2.6, 6)], (.9, .6), 8, z=3.05)
    ax.text(4.3, 3, 'E', fontsize=30, ha='center', va='center', zorder=6); ax.text(-2.1, 3, 'I', fontsize=30, ha='center', va='center', zorder=6)
    ax.text(1.8, 3, 'centre leg', ha='center', va='center', zorder=6, fontsize=16); ax.text(1.4, 5.5, 'outer leg', ha='center', va='center', zorder=6, fontsize=16); ax.text(1.4, .5, 'outer leg', ha='center', va='center', zorder=6, fontsize=16)
    note(ax, 'Thin insulated\nsteel sheets', (5.7, 4.4), (8.2, 5.7), zorder=7); return f

def toroid(ax, c, R, r, h, sq=.42, gap=None, col=(FE, FET, FES), z=2):
    """ring lying on a table; gap = (angle, half width) in degrees, an air gap towards the viewer"""
    x, y = c; P = lambda q, t, v: (x + q * np.cos(t), y + v + sq * q * np.sin(t)); g0, g1 = (np.radians(gap[0] - gap[1]), np.radians(gap[0] + gap[1])) if gap else (-np.pi / 2, -np.pi / 2); pl = lambda q, fc, zz, lw=1.6, **k: ax.add_patch(Polygon(q, fc=fc, ec=INK, lw=lw, joinstyle='round', zorder=zz, **k)); T = lambda a, b: np.linspace(a, b, 120)
    hole = pl([P(r, t, h) for t in T(0, 2 * np.pi)], col[2], z); b = ax.add_patch(Polygon([P(r, t, 0) for t in T(0, 2 * np.pi)], fc='white', ec=INK, lw=1.2, zorder=z + .02)); b.set_clip_path(hole)
    if gap:
        q = [P(r, g0, 0), P(R, g0, 0), P(R, g0, h), P(r, g0, h)]; ax.add_patch(Polygon([P(r, g0, h), P(R, g0, h), P(R, g0, 0), P(R, g1, 0), P(R, g1, h), P(r, g1, h)], fc='white', ec='none', zorder=z + .05)); pl([P(r, g1, 0), P(R, g1, 0), P(R, g1, h), P(r, g1, h)], col[2], z + .1, 1.4)
    for a, e in (((-np.pi, g0), (g1, 0)) if gap else ((-np.pi, 0),)): t = T(a, e); pl([P(R, u, 0) for u in t] + [P(R, u, h) for u in t[::-1]], col[0], z + .2)
    if gap: t = T(g1, g0 + 2 * np.pi); pl([P(R, u, h) for u in t] + [P(r, u, h) for u in t[::-1]], col[1], z + .3)
    else:
        from matplotlib.path import Path; from matplotlib.patches import PathPatch; t = T(0, 2 * np.pi); a, b = [P(R, u, h) for u in t], [P(r, u, h) for u in t[::-1]]; ax.add_patch(PathPatch(Path(a + b, ([Path.MOVETO] + [Path.LINETO] * (len(t) - 1)) * 2), fc=col[1], ec=INK, lw=1.6, zorder=z + .3))
    return P

@fig('EE361/A02_ferrite_shapes')
def ferrite_shapes():
    f, ax = canvas(14, 6.2, (-.4, 17.4), (-1.0, 6.9)); L = lambda x, y, n: ax.text(x, y, n, ha='center', va='center'); k = dict(fc=FE, top=FET, side=FES); D = (.46, .32)
    toroid(ax, (1.8, 4.8), 1.6, .85, .8); L(1.8, 3.4, 'Toroid')
    for x, s in ((8.0, 1), (5.0, -1))[::1]:
        c = lambda v: x + v if s > 0 else x + 1.7 - v; solid(ax, [(c(a), 4.0 + b) for a, b in ((1.7, 0), (1.7, 2.2), (0, 2.2), (0, 1.8), (1.2, 1.8), (1.2, 1.5), (0, 1.5), (0, .7), (1.2, .7), (1.2, .4), (0, .4), (0, 0))], depth=D, **k)
    L(7.5, 3.4, 'E cores (a pair)')
    for x, s in ((14.7, 1), (12.1, -1)): c = lambda v: x + v if s > 0 else x + 1.6 - v; solid(ax, [(c(a), 4.0 + b) for a, b in ((1.6, 0), (1.6, 2.2), (0, 2.2), (0, 1.65), (1.05, 1.65), (1.05, .55), (0, .55), (0, 0))], depth=D, **k)
    L(14.4, 3.4, 'U cores (a pair)')
    cylinder(ax, .3, 3.3, .75, .42, fc=FE, end=FET); L(1.8, -.55, 'Rod')
    P = toroid(ax, (5.6, .1), .85, .4, 1.7); L(5.6, -.55, 'Bead for a cable')
    # pot core: ring wall, winding space, centre post
    x, y, h = 9.8, .25, 1.1; e = lambda R, v, fc, z, lw=1.6: ax.add_patch(matplotlib.patches.Ellipse((x, y + v), 2 * R, .84 * R, fc=fc, ec=INK, lw=lw, zorder=z)); t = np.linspace(-np.pi, 0, 100); ax.add_patch(Polygon([(x + 1.5 * np.cos(u), y + .63 * np.sin(u)) for u in t] + [(x + 1.5 * np.cos(u), y + h + .63 * np.sin(u)) for u in t[::-1]], fc=FE, ec=INK, lw=1.6, zorder=2)); e(1.5, h, FET, 2.2); w = e(1.18, h, FES, 2.3); g = e(1.18, h - .55, '#4d525b', 2.31, 1.1); g.set_clip_path(w)
    ax.add_patch(Polygon([(x + .55 * np.cos(u), y + h - .5 + .23 * np.sin(u)) for u in t] + [(x + .55 * np.cos(u), y + h + .23 * np.sin(u)) for u in t[::-1]], fc=FE, ec=INK, lw=1.2, zorder=2.4)); e(.55, h, FET, 2.5); L(9.8, -.78, 'Pot core')
    solid(ax, [(12.9, 0), (15.6, 0), (15.6, .55), (12.9, .55)], depth=(1.3, .9), **k); L(14.6, -.55, 'Plate, for planar cores'); return f

@fig('EE361/A02_e_core_gap')
def e_core_gap():
    f, ax = canvas(9.8, 6.4, (-2.9, 11.4), (-.6, 8.4)); k = dict(fc=FE, top=FET, side=FES); W, H, o, c, y, g = 6.6, 6.8, 1.0, 2.0, 1.0, .34; a, b = o, (W - c) / 2; m, q = (W + c) / 2, W - o; h = H / 2
    solid(ax, [(0, 0), (W, 0), (W, H), (0, H)], [[(a, y), (b, y), (b, h - g / 2), (m, h - g / 2), (m, y), (q, y), (q, H - y), (m, H - y), (m, h + g / 2), (b, h + g / 2), (b, H - y), (a, H - y)]], depth=(.92, .64), **k)
    for x0, x1 in ((0, a), (q, W)): ax.plot([x0, x1], [h, h], color=INK, lw=1.6, zorder=2.3)
    ax.plot([W, W + .92], [h, h + .64], color=INK, lw=1.6, zorder=2.3)
    for s in (-1, 1):
        x0, x1 = W / 2 + s * .5, W / 2 + s * (W / 2 - o / 2); ax.plot([x0, x1, x1, x0, x0], [y / 2, y / 2, H - y / 2, H - y / 2, y / 2], color=BLUE, lw=2, ls=(0, (5, 4)), zorder=2.4)
        for p, d in (((x0, 5.0), (0, 1)), ((x0, 1.9), (0, 1)), ((x1, 5.2), (0, -1)), ((x1, 1.6), (0, -1))): tip(ax, p, d, BLUE, 19, 5)
    ax.text(W / 2, 4.6, r'$\Phi$', color=BLUE, fontsize=22, ha='center', va='center', zorder=5); ax.text(W / 2, 2.55, 'centre\nleg', ha='center', va='center', zorder=5, fontsize=16, bbox=dict(fc=FE, ec='none', pad=1))
    note(ax, 'Air gap $g$, only in\nthe centre leg', (W / 2 + .75, h), (9.7, 1.6), zorder=7); note(ax, 'Winding\nwindow', (1.6, 5.0), (-1.7, 6.2), zorder=7); note(ax, 'Outer legs\ntouch', (.3, h), (-1.7, 2.6), zorder=7); return f

@fig('EE361/A02_gapped_toroid')
def gapped_toroid():
    f, ax = canvas(10.4, 5.4, (-5.6, 6.6), (-2.6, 3.8)); P = toroid(ax, (0, 0), 3.8, 2.0, 1.5, gap=(-62, 3.2)); t = np.radians(np.linspace(-55, 291, 300)); ax.plot(*zip(*[P(2.9, u, 1.5) for u in t]), color=BLUE, lw=2.2, ls=(0, (5, 4)), zorder=4)
    for a in (20, 90, 160, 230): u = np.radians(a); p, q = np.array(P(2.9, u, 1.5)), np.array(P(2.9, u + .02, 1.5)); tip(ax, p, q - p, BLUE, 20, 5)
    ax.text(*P(3.35, np.radians(72), 1.5), r'$\Phi$', color=BLUE, fontsize=22, ha='center', va='center', zorder=5); note(ax, 'Air gap $g$', (P(3.8, np.radians(-62), .8)), (4.7, -1.9), zorder=7); note(ax, 'Core, $\\mu_r\\gg1$', P(3.7, np.radians(15), .9), (5.4, 2.9), zorder=7); return f

@fig('EE361/A02_distributed_gap')
def distributed_gap():
    from scipy.spatial import Voronoi
    f, ax = canvas(13, 6, (-.3, 15.3), (-.9, 6.3)); toroid(ax, (3.2, 2.1), 2.9, 1.5, 1.3); c, R = np.array((10.4, 2.9)), 2.85
    rng = np.random.default_rng(4); p = rng.uniform(-R - .8, R + .8, (95, 2))
    for _ in range(6): v = Voronoi(np.r_[p, p * [-1, 1] + [2 * (R + .8), 0], p * [-1, 1] - [2 * (R + .8), 0], p * [1, -1] + [0, 2 * (R + .8)], p * [1, -1] - [0, 2 * (R + .8)]]); cells = [v.vertices[v.regions[v.point_region[k]]] for k in range(len(p))]; p = np.array([q.mean(0) for q in cells])
    C = Circle(c, R, fc='#f3dfb8', ec=INK, lw=2.2, zorder=3); ax.add_patch(C)
    for q in cells: q = p[0] * 0 + q; m = q.mean(0); w = Polygon(c + m + (q - m) * .83, fc=STEEL_SIDE, ec='#555b66', lw=1.1, joinstyle='round', zorder=3.1); ax.add_patch(w); w.set_clip_path(C)
    ax.add_patch(Circle(c, R, fc='none', ec=INK, lw=2.2, zorder=4)); x = np.linspace(-1, 1, 100)
    for y in (-1.5, 0, 1.5): L = np.sqrt(R ** 2 - y ** 2) * .93; ax.plot(c[0] + L * x, c[1] + y + .07 * np.sin(9 * x + y), color=BLUE, lw=2, zorder=3.5); tip(ax, (c[0] + L, c[1] + y), (1, 0), BLUE, 20, 3.6)
    s = (5.2, 2.75); ax.add_patch(Circle(s, .22, fc='none', ec=INK, lw=2, zorder=6)); ax.plot([s[0] + .05, c[0] - 1.0], [s[1] + .21, c[1] + 2.66], color=INK, lw=1.2, zorder=5); ax.plot([s[0] + .05, c[0] - 1.0], [s[1] - .21, c[1] - 2.66], color=INK, lw=1.2, zorder=5)
    k = np.argmin(np.hypot(*(p - [2.0, 1.0]).T)); note(ax, 'Iron alloy\nparticle', c + p[k], (14.3, 5.4), zorder=7); q = cells[np.argmin(np.hypot(*(p - [2.0, -.9]).T))]; note(ax, 'Insulating\nbinder: many\ntiny gaps', c + q[np.argmax(q[:, 0])], (14.4, 1.0), zorder=7); ax.text(3.2, -.55, 'Pressed powder core', ha='center', va='center'); ax.text(13.45, 2.9, r'$\Phi$', color=BLUE, fontsize=20, va='center'); return f

@fig('EE361/A02_koolmu_loss')
def koolmu_loss():
    f, axs = plt.subplots(1, 2, figsize=(12.5, 5.6), sharey=True)
    for ax, n, L in zip(axs, ('10 kHz', '50 kHz'), (((50, 10, 200, 152), (50, 13.2, 196, 200), (50, 18.3, 187, 200)), ((50, 13.4, 196, 200), (50, 16.4, 186, 200), (50, 27.9, 150, 200)))):
        for (x0, y0, x1, y1), c, s, t in zip(L, (RED, INK, GREY), ('-', (0, (5, 3)), '-'), ('26µ Kool Mµ', 'Laminated steel A', 'Laminated steel B')): ax.loglog([x0, x1], [y0, y1], color=c, ls=s, lw=3, label=t)
        ax.grid(which='both', color=LIGHT, lw=.8); ax.set_axisbelow(True); ax.set_xlim(50, 200); ax.set_ylim(10, 200); ax.minorticks_on(); ax.set_xticks([50, 100, 200], ['50', '100', '200']); ax.set_xticks([60, 70, 80, 90], [''] * 4, minor=True); ax.set_yticks([10, 100, 200], ['10', '100', '200']); ax.set_yticks([20, 30, 40, 50, 60, 70, 80, 90], [''] * 8, minor=True); ax.set_xlabel('Flux density (mT)'); ax.text(.04, .93, 'at ' + n, transform=ax.transAxes, va='center', fontsize=20, bbox=dict(fc='white', ec='none', pad=2)); ax.tick_params(labelleft=True)
    axs[0].set_ylabel('Core loss (mW/cm³)'); axs[1].set_ylabel('Core loss (mW/cm³)'); f.legend(*axs[0].get_legend_handles_labels(), loc='upper center', ncol=3, frameon=False, bbox_to_anchor=(.5, 1.0), fontsize=18); f.subplots_adjust(wspace=.22, top=.87); return f

@fig('EE361/A02_powder_matrix')
def powder_matrix():
    f, ax = canvas(8.6, 6.8, (-1.3, 8.1), (-.1, 7.6))
    for x, y, n in ((.4, 2.6, 'MPP'), (4.2, 2.6, 'Kool Mµ'), (.4, 0, 'High Flux'), (4.2, 0, 'XFlux')): box(ax, x, y, 3.6, 2.4, n, fill=SOFT, fontsize=26)
    for y, a, b, n, h in ((7.2, 2.7, 7.8, 'Lower cost', 'left'), (6.4, 4.3, .4, 'Lower core losses', 'right'), (5.6, 2.9, .4, 'Wider permeability selection', 'right')): ax.annotate('', (b, y), (a, y), arrowprops=dict(arrowstyle='-|>', color=RED, lw=4, mutation_scale=26, shrinkA=0, shrinkB=0)); ax.text(.4 if h == 'left' else 7.8, y, n, ha=h, va='center', fontsize=19)
    ax.annotate('', (-.15, 0), (-.15, 5), arrowprops=dict(arrowstyle='-|>', color=RED, lw=4, mutation_scale=26, shrinkA=0, shrinkB=0)); ax.text(-.75, 2.5, 'Better DC bias performance', rotation=90, ha='center', va='center', fontsize=19); return f

@fig('EE361/A02_gap_fringing')
def gap_fringing():
    f, ax = canvas(13, 6.6, (-.2, 16.6), (-1.0, 7.5)); w = dict(ec=INK, lw=1.8); g = dict(color=BLUE, lw=1.7, zorder=4)
    ax.add_patch(Rectangle((0, .8), 5, 5.6, fc=STEEL, **w)); [ax.add_patch(Rectangle((x, 1.4), 1.3, 4.4, fc='white', **w)) for x in (.6, 3.1)]; ax.plot([0, .6], [3.6, 3.6], [1.9, 3.1], [3.6, 3.6], [4.4, 5], [3.6, 3.6], color=INK, lw=1.4)
    for s in (-1, 1):
        for k in range(3): d = .14 + .16 * k; xo, xi = 2.5 + s * (2.5 - d), 2.5 + s * (.08 + .18 * k); yt = 6.4 - d; ax.plot([xo, xo, xi, xi, xo], [1.0 + d - .2, yt, yt, .8 + d, .8 + d], **g); [tip(ax, (xo, y), (0, 1), BLUE, 13, 5) for y in (2.5, 4.9)]; [tip(ax, (xi, y), (0, -1), BLUE, 13, 5) for y in (2.5, 4.9)]
    ax.text(2.5, .1, 'Kool Mµ (distributed gap)', ha='center', va='center', fontsize=19)
    x, W, H, a, b, G = 7.8, 8.0, 7.0, 1.4, 2.8, 1.7; m = x + W / 2; ax.add_patch(Rectangle((x, .3), W, H, fc=STEEL, **w)); cy = .3 + H / 2; q = [(x + a, 1.45), (x + b, 1.45), (x + b, cy - G / 2), (x + W - b, cy - G / 2), (x + W - b, 1.45), (x + W - a, 1.45), (x + W - a, H - .85), (x + W - b, H - .85), (x + W - b, cy + G / 2), (x + b, cy + G / 2), (x + b, H - .85), (x + a, H - .85)]; ax.add_patch(Polygon(q, fc='white', joinstyle='round', **w)); ax.plot([x, x + a], [cy] * 2, color=INK, lw=1.8); ax.plot([x + W - a, x + W], [cy] * 2, color=INK, lw=1.8)
    from matplotlib.path import Path; from matplotlib.patches import PathPatch
    for s in (-1, 1):
        for k, (e, bulge) in enumerate(((.2, .04), (.62, .28), (1.08, .95))):
            d = .3 + .35 * k; xo, xi = m + s * (W / 2 - d), m + s * e; t, u = .3 + H - d, .3 + d; r = .35; X = lambda v: v; o = -s
            ax.add_patch(PathPatch(Path([(xo, cy), (xo, t - r), (xo, t), (xo + o * r, t), (xi - o * r, t), (xi, t), (xi, t - r), (xi, cy + G / 2), (xi + s * bulge * 1.33, cy + G / 4), (xi + s * bulge * 1.33, cy - G / 4), (xi, cy - G / 2), (xi, u + r), (xi, u), (xi - o * r, u), (xo + o * r, u), (xo, u), (xo, u + r), (xo, cy)], [1, 2, 3, 3, 2, 3, 3, 2, 4, 4, 4, 2, 3, 3, 2, 3, 3, 2]), fc='none', ec=BLUE, lw=1.7, zorder=4))
            for y in (2.2, 5.4): tip(ax, (xo, y), (0, 1), BLUE, 15, 5)
            for y in (2.2, 5.6): tip(ax, (xi, y), (0, -1), BLUE, 15, 5)
            tip(ax, (xi + s * bulge, cy), (0, -1), BLUE, 15, 5)
    ax.text(m, -.35, 'Gapped ferrite', ha='center', va='center', fontsize=19); ax.text(x + a + .62, 5.3, 'fringing\nflux', color=BLUE, ha='center', va='center', fontsize=14, linespacing=1.0); return f

@fig('EE361/A02_material_roadmap')
def roadmap():
    from matplotlib.patches import Ellipse
    f, ax = plot(11, 7.2, 'Saturation flux density $B_s$ (T)', 'Permeability $\\mu_i$'); ax.spines[:].set_visible(True); ax.set_xlim(0, 2.5); ax.set_ylim(2, 6); ax.set_yticks(range(2, 7), [f'$10^{k}$' for k in range(2, 7)]); ax.set_xticks(np.arange(0, 2.6, .5))
    for x, y, w, h, a, c in ((1.05, 3.92, .2, 2.25, 24, '#f3dfb8'), (.607, 4.76, .2, .48, 15, '#c9b2dc'), (.43, 3.56, .17, 1.15, 5, '#d8b196'), (1.09, 3.81, .17, .36, 0, '#a5cf8f'), (1.47, 3.26, .19, .78, 10, '#c9b2dc'), (1.86, 2.76, .2, .48, 12, '#f5bfa5'), (2.17, 2.24, .22, .44, 0, LIGHT), (1.61, 3.8, .31, .38, 0, '#f3b8c6'), (1.855, 4.35, .31, .48, 0, '#b3cde8')): ax.add_patch(Ellipse((x, y), w, h, angle=a if a < 20 else 0, fc=c, ec='none', zorder=2 if c != '#f3dfb8' else 1.5)) if a < 20 else ax.fill(*band(), color=c, lw=0, zorder=1.5)
    ax.plot([.04, 2.5], [5.9, 2.0], color=GREEN, lw=3); ax.text(.78, 4.82, 'Limit of conventional materials', color=GREEN, rotation=-38, rotation_mode='anchor', ha='center', va='bottom', fontsize=17)
    for n, p, t, ha in (('Co-based\namorphous alloys', (.6, 4.72), (.3, 4.22), 'center'), ('Ferrite', (.4, 3.45), (.2, 2.72), 'center'), ('Sendust', (1.06, 3.8), (.72, 3.55), 'center'), ('Permalloy', (1.2, 3.55), (.82, 3.1), 'center'), ('Fe-based\namorphous alloys', (1.47, 3.05), (1.13, 2.45), 'center')): note(ax, n, p, t, ha=ha, fontsize=16)
    ax.text(1.86, 2.68, 'Si steels', ha='center', va='center', fontsize=16); ax.text(2.17, 2.24, 'Iron', ha='center', va='center', fontsize=16); ax.text(1.61, 3.8, 'Hetero', color=RED, ha='center', va='center', fontsize=16); ax.text(1.855, 4.35, 'nano', color=BLUE, ha='center', va='center', fontsize=17)
    ax.plot([1.5, 1.86], [3.31, 2.94], 'o', color=BLUE, ms=11, zorder=5); A = dict(arrowstyle='-|>', color=BLUE, lw=2.4, ls=(0, (2, 1.5)), mutation_scale=18, shrinkB=0); ax.annotate('', (1.74, 4.18), (1.5, 3.31), arrowprops=A, zorder=4); ax.annotate('', (1.86, 4.1), (1.86, 2.94), arrowprops=A, zorder=4); ax.text(1.36, 4.05, 'High $B_s$', fontsize=16, ha='center', va='center', bbox=dict(fc='white', ec='none', pad=1), zorder=3); ax.text(1.9, 3.35, 'High efficiency', fontsize=16, va='center')
    ax.annotate('Low core loss, high $B_s$\nhetero-amorphous\nsoft magnetic material', (1.6, 4.0), (1.2, 5.5), ha='center', va='center', fontsize=15, color=RED, bbox=dict(boxstyle='round,pad=.35', fc='#fbe6eb', ec=RED), arrowprops=dict(arrowstyle='-', color=RED, lw=1.4), zorder=6); ax.annotate('Ultra-low core loss, high $B_s$\nnanocrystalline material\n(NANOMET)', (1.87, 4.6), (2.02, 5.5), ha='center', va='center', fontsize=15, color=BLUE, bbox=dict(boxstyle='round,pad=.35', fc='#e6eef8', ec=BLUE), arrowprops=dict(arrowstyle='-', color=BLUE, lw=1.4), zorder=6)
    f.text(.02, .93, 'Saving energy \u2191', color=GREEN, fontsize=18, ha='left', weight='bold'); f.text(.9, -.01, 'Miniaturization \u2192', color=GREEN, fontsize=18, ha='right', weight='bold'); return f
def band():
    """slanted band of the permalloys"""
    t = np.linspace(0, 2 * np.pi, 200); u, v = 1.02 * np.cos(t), .3 * np.sin(t); return 1.05 + .4 * u + .3 * v, 3.92 - .98 * u + .55 * v

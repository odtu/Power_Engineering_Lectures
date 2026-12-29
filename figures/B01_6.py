"""EE361/04 magnetic circuits: materials, analogies, flux density, reluctance"""
from kit import *
def _t(ax, x, y, s, color=INK, **kw): return ax.text(x, y, s, color=color, ha=kw.pop('ha', 'center'), va=kw.pop('va', 'center'), **kw)
COPPER = '#e3a062'

@fig('EE361/B01_conductors')
def conductors():
    """wires of the same length and the same resistance: cross-sections to scale, and their weights"""
    f, ax = canvas(9, 5.4, (-1.6, 11.6), (-3.1, 4.6)); M = (('Copper', 1.68, 8.96, COPPER), ('Aluminium', 2.82, 2.70, '#d5d9de'), ('Silver', 1.59, 10.49, '#eceef1'), ('Gold', 2.44, 19.30, '#ecc75a'))
    for k, (n, rho, d, c) in enumerate(M):
        a = rho / 1.68; w = a * d / 8.96; x = 3.4 * k; print(n, 'area', a, 'weight', w); ax.add_patch(Circle((x, 1.6), 1.05 * np.sqrt(a), fc=c, ec=INK, lw=2)); _t(ax, x, 3.75, n, fontweight='bold'); _t(ax, x, 1.6, f'{a:.2f}'); _t(ax, x, -.95, f'{100 * w:.0f} %', RED if w > 1.5 else INK, fontweight='bold', fontsize=21)
    _t(ax, 5.1, -2.0, 'weight for the same resistance', GREY); return f

def _cylinder_field(ax, mur, R=1.):
    """field lines of a long cylinder in a uniform field to the right (exact solution, vector potential)"""
    q = np.linspace(-3, 3, 500); X, Y = np.meshgrid(q, np.linspace(-1.75, 1.75, 300)); r2 = X ** 2 + Y ** 2; k = (mur - 1) / (mur + 1); A = np.where(r2 > R * R, Y * (1 + k * R * R / np.maximum(r2, 1e-9)), Y * 2 * mur / (mur + 1))
    ax.add_patch(Circle((0, 0), R, fc=STEEL, ec=INK, lw=1.8, zorder=1)); ax.contour(X, Y, A, levels=np.arange(-2.4, 2.41, .3) + .0, colors=BLUE, linewidths=1.7, linestyles='solid', zorder=3); ax.set_aspect('equal'); ax.axis('off'); ax.set_xlim(-3, 3); ax.set_ylim(-1.8, 1.8)
    for x in (-2.55, 2.3):
        for y0 in (-1.2, 0, 1.2): ax.annotate('', (x + .2, y0 * (1 - .0)), (x, y0), arrowprops=dict(arrowstyle='-|>', color=BLUE, lw=0, mutation_scale=16), zorder=4) if abs(y0) < .1 else None

@fig('EE361/B01_para_dia')
def para_dia():
    f, axs = plt.subplots(2, 1, figsize=(6.4, 7.6), gridspec_kw=dict(hspace=.22))
    for a, m, n in zip(axs, (2.5, .4), (r'$\mu_r > 1$: pulls the lines in', r'$\mu_r < 1$: pushes them out')): _cylinder_field(a, m); a.set_title(n, fontsize=19, pad=6)
    axs[1].text(0, -2.15, 'effect drawn about 70 000 times too large', ha='center', color=GREY, fontsize=15); return f

@fig('EE361/B01_hydraulic')
def hydraulic():
    """pump, pipe and constriction beside source, wire and resistor"""
    f, ax = canvas(9, 8.6, (-1.2, 11.8), (-1.2, 11.2)); WATER = '#bcd8f0'; o, w = (1, 6.4, 9.6, 3.9), .55                       # outer pipe loop
    x, y, L, H = o; ax.add_patch(FancyBboxPatch((x, y), L, H, boxstyle='round,pad=0,rounding_size=.7', fc=WATER, ec=INK, lw=2)); ax.add_patch(FancyBboxPatch((x + w * 1.5, y + w * 1.5), L - 3 * w, H - 3 * w, boxstyle='round,pad=0,rounding_size=.35', fc='white', ec=INK, lw=2)); xr = x + L - 1.5 * w
    ax.add_patch(Rectangle((xr - .05, y + 1.2), .3, 1.5, fc='white', ec='none', zorder=3)); ax.add_patch(Rectangle((x + L - .25, y + 1.2), .3, 1.5, fc='white', ec='none', zorder=3))
    for a, b in ((xr, xr + .27), (x + L, x + L - .27)): ax.plot([a, b, b, a], [y + 1.1, y + 1.4, y + 2.5, y + 2.8], color=INK, lw=2, zorder=4); ax.fill([a, b, b, a], [y + 1.1, y + 1.4, y + 2.5, y + 2.8], color='white', zorder=3.5)
    ax.add_patch(Circle((x + .41, y + H / 2), .95, fc='white', ec=INK, lw=2.2, zorder=5)); ax.add_patch(Polygon([(x - .15, y + 1.55), (x + .97, y + 1.55), (x + .41, y + 2.75)], fc=INK, zorder=6)); _t(ax, x + 1.75, y + 1.95, 'pump:\npressure', BLUE, ha='left'); _t(ax, xr - .35, y + 1.95, 'narrow\npipe', ha='right')
    vec(ax, (4.6, y + H - .41), (6.8, y + H - .41), color=RED); _t(ax, 5.7, y + H + .45, 'water flow', RED)
    x0, x1, y0, y1 = 1.4, 10.2, .4, 4.0; wire(ax, (x0, y0), (x0, y1), (x1, y1), (x1, y0), (x0, y0)); ax.add_patch(Rectangle((x0 - .5, 1.97), 1, .46, fc='white', ec='none', zorder=3)); ax.plot([x0 - .7, x0 + .7], [2.43, 2.43], color=INK, lw=2.4, zorder=4); ax.plot([x0 - .35, x0 + .35], [1.97, 1.97], color=INK, lw=4, zorder=4); _t(ax, x0 - .45, 2.85, '+', BLUE)
    _t(ax, x0 + 1.35, 2.2, 'voltage', BLUE, ha='left'); ax.add_patch(Rectangle((x1 - .3, 1.4), .6, 1.6, fc='white', ec=INK, lw=2.2, zorder=4)); _t(ax, x1 - .75, 2.2, 'resistance', ha='right'); vec(ax, (4.8, y1), (6.8, y1), color=RED); _t(ax, 5.7, y1 + .55, 'current', RED); return f

@fig('EE361/B01_decades')
def decades():
    """conductivity and permeability of the materials on scales with the same length per decade"""
    f, ax = canvas(11, 5.6, (-1.5, 26.5), (-6.2, 7.2))
    for y, t, pts, c in ((3.6, 'Conductivity', ((0, 'air'), (np.log10(5 / 1e-15), 'sea water'), (np.log10(6e7 / 1e-15), 'copper')), RED), (-3.4, 'Permeability', ((0, 'air, copper'), (np.log10(3000), 'iron')), BLUE)):
        print(t, pts); ax.plot([0, 24], [y, y], color=INK, lw=2); [ax.plot([k, k], [y, y + (.45 if k % 5 == 0 else .25)], color=INK, lw=1.3) for k in range(25)]; _t(ax, 0, y + 3.0, t, ha='left', fontweight='bold', fontsize=20, color=c); ax.plot([0, pts[-1][0]], [y, y], color=c, lw=8, alpha=.45, solid_capstyle='butt')
        for p, n in pts: ax.plot(p, y, 'o', color=c, ms=13, zorder=5); _t(ax, p if p else -.5, y + 1.25, n, ha='center' if p > 5 else 'left', fontsize=18)
        for k in range(0, 25, 5): _t(ax, k, y - 1.05, f'$10^{{{k}}}$' if k else '1', fontsize=15)
    return f

@fig('EE361/B01_flux_density')
def flux_density():
    """one flux, two cross-sections"""
    f, ax = canvas(8.8, 6.4, (-3, 11.4), (-.9, 7.6)); solid(ax, [(0, 0), (5.95, 0), (5.95, 1.5), (5.2, 1.5), (5.2, 4.5), (5.95, 4.5), (5.95, 6), (0, 6)], [[(1.5, 1.5), (4.45, 1.5), (4.45, 4.5), (1.5, 4.5)]])
    ax.plot([.75, 4.82, 4.82, .75, .75], [.75, .75, 5.25, 5.25, .75], color=GREEN, ls=(0, (5, 4)), lw=2, zorder=2.15); ax.annotate('', (3.4, 5.25), (3.0, 5.25), arrowprops=dict(arrowstyle='-|>', color=GREEN, mutation_scale=18), zorder=4); _t(ax, 2.9, 5.62, r'$\Phi = 1.25$ mWb', GREEN, fontsize=15, zorder=4)
    lo, hi = coil3d(ax, 0, 1.5, 1.8, 4.3, 6); _t(ax, -1.9, 5.2, r'$\mathcal{F} = NI$', ORANGE, fontsize=19)
    note(ax, 'wide limb\n$A = 2500$ mm²\n$B = 0.5$ T', (.4, 1.2), (-1.9, .35), zorder=6, fontsize=15); note(ax, 'narrow limb\n$A = 1250$ mm²\n$B = 1.0$ T', (5.0, 3), (9.2, 3), zorder=6); return f

@fig('EE361/B01_magnet_cut')
def magnet_cut():
    f, ax = canvas(8.4, 3.6, (-.6, 13), (-.4, 5.2)); D = (.5, .34); N, S = '#e8a0ad', '#a9bfe0'
    def mag(x, y, l):
        h = 1.2; solid(ax, [(x, y), (x + l / 2, y), (x + l / 2, y + h), (x, y + h)], depth=D, fc=S, top='#d2def0', side=S); solid(ax, [(x + l / 2, y), (x + l, y), (x + l, y + h), (x + l / 2, y + h)], depth=D, fc=N, top='#f3cbd2', side='#cf7c8c'); _t(ax, x + .25 * l, y + h / 2, 'S', fontweight='bold', zorder=6); _t(ax, x + .75 * l, y + h / 2, 'N', fontweight='bold', zorder=6)
    mag(3.4, 3.1, 5.6); mag(7.4, .1, 2.8); mag(2.2, .1, 2.8); vec(ax, (6.2, 2.75), (6.2, 1.75), 'cut', off=(24, 0), at=.5); return f

@fig('EE361/B01_flux_node')
def flux_node():
    """flux at the node of a three-limb core"""
    f, ax = canvas(8.4, 5, (-2.4, 11.2), (-.4, 7.2)); solid(ax, [(0, 0), (8, 0), (8, 6), (0, 6)], [[(1.3, 1.3), (3.35, 1.3), (3.35, 4.7), (1.3, 4.7)], [(4.65, 1.3), (6.7, 1.3), (6.7, 4.7), (4.65, 4.7)]])
    for p, n, o in ((((.65, 5.35), (2.9, 5.35)), r'$\Phi_1$', (1.7, 5.0)), (((4.9, 5.35), (7.2, 5.35)), r'$\Phi_3$', (6.0, 5.0)), (((4, 4.6), (4, 2.6)), r'$\Phi_2$', (4, 2.2))): vec(ax, *p, color=GREEN, lw=3); ax.texts[-1].set_zorder(4); _t(ax, *o, n, GREEN, fontsize=19, zorder=5)
    ax.add_patch(Circle((4, 5.35), 1.02, fc=RED, alpha=.1, ec='none', zorder=4)); ax.add_patch(Circle((4, 5.35), 1.02, fc='none', ec=RED, lw=1.8, ls=(0, (4, 3)), zorder=5)); coil3d(ax, 0, 1.3, 1.6, 4.3, 6, lead=1.3); note(ax, 'closed\nsurface', (4.75, 6.05), (9.9, 6.2), RED, zorder=7); return f

@fig('EE361/B01_bars')
def bars():
    """the same bar as a resistor and as a reluctance"""
    f, ax = canvas(8.8, 7.2, (-1.4, 12), (-.2, 10.6))
    for y, fc, end, c, flow, drive, mat, eq in ((7.6, COPPER, '#f3cfa8', RED, '$I$', '$V$', r'copper, $\sigma$', r'$R = \dfrac{l}{\sigma A}$'), (2.6, STEEL, STEEL_TOP, GREEN, r'$\Phi$', r'$\mathcal{F}$', r'iron, $\mu$', r'$\mathcal{R} = \dfrac{l}{\mu A}$')):
        cylinder(ax, 1, 7, y, .95, fc=fc, end=end); vec(ax, (-1.1, y), (.55, y), flow, c, at=.4, off=(0, 17), lw=3.2); vec(ax, (7.35, y), (8.8, y), '', c, lw=3.2); ax.texts[-1].set_zorder(8); _t(ax, 3.9, y, mat, zorder=8); _t(ax, 7, y, '$A$', zorder=8)
        dim(ax, 1, 7, y - 1.45, '$l$', above=False); ax.annotate('', (7, y + 1.4), (1, y + 1.4), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.6, mutation_scale=15)); _t(ax, 4, y + 1.95, drive, fontsize=21); _t(ax, 10.5, y, eq, fontsize=23)
    return f

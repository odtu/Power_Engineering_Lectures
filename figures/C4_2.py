"""EE361/23, 24, 26, 27: magnet as a source, inductance, energy example, core materials, DC machine connections"""
from C4_lib import *
import B04_lib as M
from matplotlib.patches import Ellipse
MU0 = 4e-7 * np.pi

def core(ax, x, y, w, h, q, gap=.0, magnet=False, coil=True, turns=6, depth=(.75, .52), flux=True):
    """C-core with the air gap in the right limb; a magnet or a coil on the left limb"""
    g0, g1 = y + h / 2 + gap / 2, y + h / 2 - gap / 2
    if gap: solid(ax, [(x, y), (x + w, y), (x + w, g1), (x + w - q, g1), (x + w - q, y + q), (x + q, y + q), (x + q, y + h - q), (x + w - q, y + h - q), (x + w - q, g0), (x + w, g0), (x + w, y + h), (x, y + h)], depth=depth)
    else: solid(ax, [(x, y), (x + w, y), (x + w, y + h), (x, y + h)], [[(x + q, y + q), (x + w - q, y + q), (x + w - q, y + h - q), (x + q, y + h - q)]], depth=depth)
    if flux:
        p = [(x + q / 2, y + q / 2), (x + q / 2, y + h - q / 2), (x + w - q / 2, y + h - q / 2), (x + w - q / 2, y + q / 2), (x + q / 2, y + q / 2)]; L(ax, *p, c=GREEN, w=2.6, z=2.15, ls=(0, (5, 3))); ar(ax, (x + w / 2 - .2, y + h - q / 2), (x + w / 2 + .25, y + h - q / 2), GREEN, 2.6, z=2.16); ar(ax, (x + w - q / 2, y + 1.05 * q + .3), (x + w - q / 2, y + q * .9), GREEN, 2.6, z=2.16)
    if magnet:
        m, hm, D = y + h / 2, .62, np.array(depth)
        for a, b, c, d in ((m - hm, m, '#4a74c4', '#35558f'), (m, m + hm, '#d9455b', '#a3303f')): P(ax, [(x + q, a), (x + q + D[0], a + D[1]), (x + q + D[0], b + D[1]), (x + q, b)], d, w=1.6, z=2.2); P(ax, [(x, a), (x + q, a), (x + q, b), (x, b)], c, w=1.6, z=2.25)
        T(ax, x + q / 2, m + hm / 2, 'N', 'white', 22, fontweight='bold', zorder=3); T(ax, x + q / 2, m - hm / 2, 'S', 'white', 22, fontweight='bold', zorder=3)
    elif coil: return coil3d(ax, x, q, y + q + .15, y + h - q - .1, turns=turns, depth=depth, lw=4.2, lead=1.0, z=2)

@fig('EE361/C4_magnet_circuit')
def magnet_circuit():
    """the magnet in its core, and the same thing as a circuit: F_m and R_m in series with the gap"""
    f, ax = canvas(12, 5.4, (0, 14.4), (0, 6.5)); core(ax, .5, .7, 4.6, 4.7, 1.1, gap=.4, magnet=True); T(ax, 6.35, 3.4, '$g$', ORANGE, 26); T(ax, 3.0, 5.0, '$\\Phi$', GREEN, 24, zorder=5, bbox=dict(fc=STEEL, ec='none', pad=1)); T(ax, 7.1, 3.2, '=', size=40)
    a, r, t, b = 9.4, 12.9, 5.6, .8; L(ax, (a, 4.9), (a, t), (r, t), (r, 4.0)); L(ax, (a, .8), (a, 1.5)); L(ax, (a, b), (r, b), (r, 2.4)); res(ax, (r, 4.3), (r, 2.2), ORANGE, 3.4, .75, .22); res(ax, (a, 5.0), (a, 3.1), BLUE, 3.4, .7, .22); dc(ax, (a, 1.0), (a, 3.1), RED, .58)
    ax.add_patch(Rectangle((7.75, 1.05), 2.35, 4.15, fc='#fbeef0', ec=RED, lw=1.6, ls=(0, (4, 3)), zorder=1)); T(ax, 8.25, 2.05, '$\\mathcal{F}_m$', RED, 25); T(ax, 8.35, 4.05, '$\\mathcal{R}_m$', BLUE, 25); T(ax, r + .7, 3.25, '$\\mathcal{R}_g$', ORANGE, 25); T(ax, 8.6, .55, 'magnet', RED, 21); ar(ax, (10.7, t), (11.6, t), GREEN, 3.2, 22); T(ax, 11.2, t + .45, '$\\Phi$', GREEN, 25); return f

@fig('EE361/C4_magnet_coil')
def magnet_coil():
    f, ax = canvas(12.4, 5.6, (-14, 152), (-13, 62)); D = np.array((16, 10)); q = [np.array(z, float) for z in ((4, 12), (54, 12), (54, 22), (4, 22))]
    P(ax, [q[1], q[1] + D, q[2] + D, q[2]], '#a3303f', w=1.6); P(ax, [q[3], q[2], q[2] + D, q[3] + D], '#ee8d9b', w=1.6); P(ax, q, '#d9455b', w=1.6); ar(ax, (0, 12), (0, 22), w=1.6, m=11, style='<|-|>'); T(ax, -1.5, 17, '10 mm', size=20, ha='right'); T(ax, 37, 46, 'Magnet', RED, 25, fontweight='bold'); T(ax, 37, 2, 'no current, no loss', size=21); T(ax, 78, 24, '=', size=46)
    P(ax, [(86, -4), (146, -4), (146, 56), (86, 56)], '#fdf3e7', w=2)
    for i in range(12):
        for j in range(12): ax.add_patch(Circle((88.5 + 5 * i, -1.5 + 5 * j), 2.35, fc=ORANGE, ec='#8a4b10', lw=1, zorder=5))
    T(ax, 116, 26, '60 mm × 60 mm of winding\nfor 9100 A', size=21, bbox=dict(fc='white', ec='none', pad=4), zorder=8); T(ax, 116, -9.5, 'coil side, same scale', ORANGE, 21); return f

@fig('EE361/C4_inductance')
def inductance():
    """core of the lecture with a 1 mm gap: 200 turns, R = 358 000 A/Wb, L = 0.112 H"""
    f = plt.figure(figsize=(12.6, 7.4)); ax = f.add_axes([0, .08, .47, .88]); ax.set_xlim(-1.5, 6.4); ax.set_ylim(-.3, 7.6); ax.set_aspect('equal'); ax.axis('off'); core(ax, .4, .8, 4.7, 5.4, 1.15, gap=.3, turns=7); T(ax, -.55, 5.6, '$I$', RED, 27); ar(ax, (-.9, 5.2), (-.15, 5.2), RED, 3); T(ax, 2.95, 4.5, '$\\Phi$', GREEN, 27); T(ax, -.5, 3.4, '$N$', ORANGE, 27, 'right'); T(ax, 2.8, 0, '$\\lambda = N\\,\\Phi$: flux linked with all turns', GREEN, 22)
    a = f.add_axes([.58, .15, .4, .74]); a.spines[['top', 'right']].set_visible(False); a.grid(color=SOFT, lw=1.2); a.set_axisbelow(True); R = (.001 + .5 / 4000) / (MU0 * 25e-4); Lh = 200 ** 2 / R; print('R', R, 'L', Lh); i = np.array([0, 6]); a.plot(i, Lh * i, color=GREEN, lw=4); a.set_xlim(0, 6); a.set_ylim(0, .72); a.set_xlabel('Current $I$ (A)', color=RED, fontsize=21); a.set_ylabel('Flux linkage $\\lambda$ (Wb)', color=GREEN, fontsize=21); a.set_xticks(range(0, 7, 2)); a.tick_params(labelsize=19)
    a.plot([2, 5, 5], [2 * Lh, 2 * Lh, 5 * Lh], color=PURPLE, lw=2.4); a.text(3.5, 2 * Lh - .035, '$dI$', color=PURPLE, ha='center', va='center', fontsize=23); a.text(5.12, 3.4 * Lh, '$d\\lambda$', color=PURPLE, va='center', fontsize=23); a.text(.3, .6, 'slope = $L$ = 0.11 H', color=PURPLE, fontsize=24, va='center'); return f

@fig('EE361/C4_energy_example')
def energy_example():
    """l = 0.5 m, A = 25 cm², mu_r = 4000, 5 turns, 10 A, gap 3 mm"""
    f = plt.figure(figsize=(12.4, 7)); ax = f.add_axes([0, .1, .5, .86]); ax.set_xlim(-1.5, 7.2); ax.set_ylim(-.2, 7.5); ax.set_aspect('equal'); ax.axis('off'); core(ax, .4, .8, 4.7, 5.2, 1.15, gap=.42, turns=5); T(ax, -.55, 5.4, '10 A', RED, 22); ar(ax, (-.95, 4.95), (-.15, 4.95), RED, 3); T(ax, -.2, 3.4, '5 turns', ORANGE, 21, 'right'); T(ax, 6.2, 3.55, '3 mm', PURPLE, 22, 'left', fontweight='bold')
    B = 50 / (.003 / MU0 + .5 / 4000 / MU0); wg, wc = B * B / 2 / MU0 * 25e-4 * 3e-3 * 1e3, B * B / 2 / MU0 / 4000 * 25e-4 * .5 * 1e3; vg, vc = 7.5, 1250; print('B', B, 'gap mJ', wg, 'core mJ', wc)
    a = f.add_axes([.56, .16, .42, .72]); a.spines[:].set_visible(False); a.set_xticks([]); a.set_yticks([]); a.set_xlim(-.6, 1.6); a.set_ylim(0, 112)
    for x, g, c, s, u in ((0, vg, vc, 'Volume', ' cm³'), (1, wg, wc, 'Energy', ' mJ')):
        p = 100 * g / (g + c); a.bar(x, 100 - p, .56, color='#a9b1bd', ec=INK, lw=1.6); a.bar(x, p, .56, bottom=100 - p, color=PURPLE, ec=INK, lw=1.6); a.text(x, 109, s, ha='center', va='center', fontsize=24, fontweight='bold')
    a.text(0, 48, 'core\n1250 cm³', ha='center', va='center', fontsize=21); a.annotate('gap\n7.5 cm³', (0, 99.6), (.5, 84), color=PURPLE, fontsize=18, ha='center', va='center', arrowprops=dict(arrowstyle='-', color=PURPLE, lw=1.3)); a.text(1, 50, f'gap\n{wg:.2f} mJ\n{100 * wg / (wg + wc):.0f} %', ha='center', va='center', fontsize=23, color='white', fontweight='bold'); a.annotate(f'core\n{wc:.2f} mJ', (1, 1.5), (.5, 16), fontsize=18, ha='center', va='center', arrowprops=dict(arrowstyle='-', color=INK, lw=1.3)); return f

@fig('EE361/C4_materials_bh')
def materials_bh():
    """typical magnetization curves: B = Bs x / (1 + x^n)^(1/n), x = mu0 mu H / Bs"""
    f, a = plot(13.2, 6.6, 'Magnetic field $H$ (A/m)', 'Flux density $B$ (T)'); H = np.logspace(0, 5, 800)
    for n, Bs, mu, k, c, x, y in (('Silicon steel', 2.0, 7000, .8, INK, 1.4e4, 1.74), ('Amorphous iron', 1.56, 30000, 1.0, BLUE, 1.3e2, 1.66), ('Nanocrystalline', 1.23, 80000, 1.6, PURPLE, 14, 1.29), ('Powder core, µ = 60', 1.0, 60, 1.6, ORANGE, 1.15e4, .5), ('Ferrite (MnZn)', .42, 2300, 1.8, RED, 3.6e2, .32)):
        q = MU0 * mu * H / Bs; a.plot(H, Bs * q / (1 + q ** k) ** (1 / k), color=c, lw=4); a.text(x, y, n, color=c if c != ORANGE else '#a85a00', fontsize=21, ha='left', va='center', bbox=dict(fc='white', ec='none', pad=1.5))
    a.set_xscale('log'); a.set_xlim(1, 1e5); a.set_ylim(0, 2.1); a.xaxis.label.set_size(21); a.yaxis.label.set_size(21); a.tick_params(labelsize=19); return f

@fig('EE361/C4_powder_compare')
def powder_compare():
    """60 mu toroids, Magnetics Powder Core Catalog 2024: % mu = 1/(a + b H^c), H in Oe (p. 63); loss at 50 kHz, 0.1 T, saturation and relative cost from the material table"""
    f = plt.figure(figsize=(15.6, 7)); a = f.add_axes([.065, .14, .42, .74]); a.spines[['top', 'right']].set_visible(False); a.grid(color=SOFT, lw=1.2); a.set_axisbelow(True); h = np.linspace(.5, 200, 500)
    M_ = (('MPP', 1.165e-7, 2.436, 165, '7 to 9 ×', 8, BLUE), ('Kool Mµ', 2.142e-6, 1.855, 215, '1 ×', 1, GREEN), ('High Flux', 6.413e-8, 2.291, 250, '4 to 6 ×', 5, PURPLE), ('XFlux', 1.489e-8, 2.613, 575, '1.2 ×', 1.2, RED))
    for (n, b, c, *_, col), (x, y) in zip(M_, ((3.6, 88), (5.7, 38), (10.2, 66), (4.6, 97))): a.plot(h * .079577, 1 / (.01 + b * h ** c), color=col, lw=4); print(n, '80 % at', (.0025 / b) ** (1 / c), 'Oe')
    for n, x, y, c, ha in (('Kool Mµ', 4.7, 50, GREEN, 'right'), ('MPP', 6.6, 72, BLUE, 'left'), ('High Flux', 12.0, 68, PURPLE, 'left'), ('XFlux', 9.6, 80, RED, 'left')): a.text(x, y, n, color=c, fontsize=22, fontweight='bold', ha=ha, va='center')
    a.set_xlim(0, 16); a.set_ylim(0, 104); a.set_xlabel('DC field $H$ (kA/m)', fontsize=21); a.tick_params(labelsize=19); a.set_title('Inductance left with DC current (%)', fontsize=23, fontweight='bold', pad=14)
    for x0, w, t, k, lab in ((.63, .16, 'Core loss', 3, lambda m: f'{m[3]}'), (.845, .13, 'Price', 5, lambda m: m[4])):
        b = f.add_axes([x0, .14, w, .74]); b.spines[['top', 'right', 'bottom']].set_visible(False); b.set_xticks([]); b.tick_params(axis='y', length=0); b.set_yticks(range(4), [m[0] for m in M_] if k == 3 else [''] * 4, fontsize=22); b.invert_yaxis(); mx = max(m[k] for m in M_)
        if k == 3: [q.set_color(m[-1]) or q.set_fontweight('bold') for q, m in zip(b.get_yticklabels(), M_)]
        for i, m in enumerate(M_): b.barh(i, m[k], .56, color=m[-1]); b.text(m[k] + mx * .04, i, lab(m), va='center', fontsize=21)
        b.set_xlim(0, mx * 1.38); b.set_title(t, fontsize=23, fontweight='bold', pad=14); b.text(.5, -.07, 'mW/cm³ at 50 kHz, 0.1 T' if k == 3 else 'relative', transform=b.transAxes, ha='center', va='center', fontsize=18, color=GREY)
    return f

def dc_type(ax, kind, x, y):
    """terminals on the left, armature red, field winding orange; x, y = lower left corner, 5 × 3.4"""
    b, t, A, F = y, y + 3.4, x + 2.6, x + 4.2; m = (b + t) / 2; ser, par = kind in ('Series', 'Compound'), kind in ('Shunt', 'Compound')
    s0 = x + (1.05 if kind == 'Compound' else .3); L(ax, (x, b), (A, b), (A, t), c=RED); L(ax, (x, t), (s0 + (.0 if ser else 2.3), t), c=RED)
    if ser: n = 3 if kind == 'Compound' else 4; ind(ax, (s0, t), (A, t), r=.17 if kind == 'Compound' else .2, n=n, w=4.4)
    if par:
        u, top = (x + .75, t + .62) if kind == 'Compound' else (A, t); L(ax, (u, t), (u, top), (F, top), (F, m + .8), c=ORANGE); L(ax, (F, m - .8), (F, b), (A, b), c=ORANGE); ind(ax, (F, m - .9), (F, m + .9), r=.2, w=4, side=-1); nodes(ax, (u, t), (A, b))
    if kind == 'Separately': L(ax, (F + .75, m + 1.25), (F, m + 1.25), (F, m + .8), c=ORANGE); L(ax, (F, m - .8), (F, m - 1.25), (F + .75, m - 1.25), c=ORANGE); ind(ax, (F, m - .9), (F, m + .9), r=.2, w=4, side=-1); terms(ax, (F + .75, m + 1.25), (F + .75, m - 1.25)); T(ax, F + .78, m, '$V_f$', ORANGE, 22)
    ax.add_patch(Circle((A, m), .62, fc='white', ec=INK, lw=2.8, zorder=5)); [ax.add_patch(Rectangle((A - .14, m + s * .62 - .11), .28, .22, fc=INK, ec='none', zorder=6)) for s in (-1, 1)]; T(ax, A, m, '$E_a$', BLUE, 23, zorder=7); terms(ax, (x, t), (x, b)); T(ax, x, m, '$V_t$', BLUE, 23); T(ax, x, t - .5, '+', BLUE); T(ax, x, b + .5, '\u2212', BLUE)
    y1 = m + .98; ar(ax, (A, y1 + .22), (A, y1 - .18), RED, 2.6, 20); T(ax, A - .42, y1 + .06, '$I_a$', RED, 21)
    T(ax, x + 2.2, b - .75, {'Series': 'Series', 'Shunt': 'Shunt', 'Compound': 'Compound', 'Separately': 'Separately excited'}[kind], size=25, fontweight='bold'); T(ax, x + 2.2, b - 1.5, {'Series': '$I_f = I_a$', 'Shunt': '$I_f = V_t / R_f$', 'Compound': 'both windings', 'Separately': '$I_f = V_f / R_f$'}[kind], ORANGE, 23)
ORD = ('Series', 'Shunt', 'Compound', 'Separately')
@fig('EE361/C4_dc_types')
def dc_types():
    f, ax = canvas(18, 5.2, (-.7, 24.9), (-2.0, 4.4)); [dc_type(ax, k, 6.4 * i, 0) for i, k in enumerate(ORD)]; return f
@fig('EE361/C4_dc_types2')
def dc_types2():
    f, ax = canvas(9.6, 9.8, (-.7, 12.1), (-2.1, 11.0)); [dc_type(ax, k, 6.6 * (i % 2), 6.5 * (1 - i // 2)) for i, k in enumerate(('Separately', 'Shunt', 'Series', 'Compound'))]; return f

@fig('EE361/C4_ea_review')
def ea_review():
    """what the four letters of the formula are in the machine"""
    f, ax = canvas(10.6, 8.6, (-5.3, 5.9), (-4.5, 4.6)); M.dc_section(ax, s=1, names=True)      # generator turning anticlockwise: voltage out of the page on the left
    for y in (-.95, -.32, .32, .95): ar(ax, (-1.28 if abs(y) > .5 else -1.3, y), (1.28 if abs(y) > .5 else 1.3, y), GREEN, 2.6, 18, z=3.1)
    ax.add_patch(Circle((0, 0), .35, fc=STEEL_SIDE, ec=INK, lw=1.4, zorder=3.3)); M.turn(ax, (0, 0), .68, -60, 200, INK, 3.4); T(ax, .06, -.98 + .33, '', INK)
    note(ax, '$\\Phi_{pp}$: flux of one pole', (.95, .95), (3.2, 4.2), GREEN, fontsize=22); note(ax, '$\\omega_m$: speed', (-.55, .42), (-3.7, 4.2), INK, fontsize=22); note(ax, '$E_a$: all conductors between\nthe brushes in series', (-1.42, -.55), (-2.6, -4.15), RED, fontsize=21); return f

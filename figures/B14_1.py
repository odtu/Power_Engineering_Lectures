"""EE464/03 magnetic design: core shapes and materials, saturation, energy in the gap, area product, fill factor, core loss and its optimum"""
from A14_lib import *
from matplotlib.patches import Ellipse, FancyBboxPatch, PathPatch
from matplotlib.path import Path
MU0, RHO = 4e-7 * np.pi, 2.3e-8                                      # copper at 100 degrees C
# the inductor of the live page: E32/16/9, 100 uH, 5 A dc, 1.5 A ripple, 24 turns
AE, LE, AW, MLT, MUR, L0, N0 = 83e-6, 74e-3, 6.6e-3 * 23e-3, 2 * (9.5e-3 + 9.5e-3) + np.pi * 6.6e-3, 2000, 100e-6, 24
CU = '#e8a050'

@fig('EE464/B14_design_loop')
def design_loop():
    f, ax = cv(-.4, 11.6, -.7, 10.6, .72); s = [('Magnetic', r'$N \geq \dfrac{L\,\hat{I}}{B_{max}A_c}$'), ('Electrical', r'$A_{wire} = \dfrac{k_{cu}A_w}{N} \geq \dfrac{I_{rms}}{J}$'), ('Parameters', r'$g,\;\; R,\;\; L_{leak}$'), ('Thermal', r'$P_{cu} + P_{fe} \;\Rightarrow\; \Delta T$')]
    for k, (n, q) in enumerate(s):
        y = 9.4 - 2.75 * k; bx(ax, 5.2, y, 7.4, 1.75, lw=1.8, r=.12); ax.add_patch(FancyBboxPatch((1.5, y - .875), 2.6, 1.75, boxstyle='round,pad=0,rounding_size=.12', fc=SOFT, ec=INK, lw=1.8, zorder=4.1)); T(ax, 2.8, y, n, fs=19, fontweight='bold'); T(ax, 6.5, y, q, fs=19 if k != 1 else 18)
        if k < 3: ar(ax, (5.2, y - .875), (5.2, y - 1.875), lw=2.2, ms=18)
    L(ax, (8.9, 1.15), (10.4, 1.15), (10.4, 9.4), color=RED, lw=2.4); ar(ax, (10.4, 9.4), (8.9, 9.4), RED, lw=2.4, ms=18); T(ax, 10.85, 5.3, 'too hot: larger core, again', RED, rotation=90, fs=19)
    ar(ax, (1.5, 1.15), (.1, 1.15), GREEN, lw=2.4, ms=18); T(ax, .55, .6, 'done', GREEN, fs=19); return f

def _ring(ax, x, y, R, r, sq, h, z=2, fc=STEEL, top=STEEL_TOP, side=STEEL_SIDE):
    """flat ring (toroid) lying on its side face, seen from above"""
    t = np.linspace(np.pi, 2 * np.pi, 80); ax.add_patch(Polygon(np.r_[np.c_[x + R * np.cos(t), y - h + R * sq * np.sin(t)], np.c_[x + R * np.cos(t[::-1]), y + R * sq * np.sin(t[::-1])]], fc=side, ec=INK, lw=1.6, zorder=z))
    ax.add_patch(Ellipse((x, y), 2 * R, 2 * R * sq, fc=top, ec=INK, lw=1.6, zorder=z + .1)); hole = Ellipse((x, y), 2 * r, 2 * r * sq, fc='white', ec=INK, lw=1.6, zorder=z + .2); ax.add_patch(hole)
    w = Path(np.array([(x + r * np.cos(a), y - h + r * sq * np.sin(a)) for a in np.linspace(0, 2 * np.pi, 80)])); inner = Ellipse((x, y), 2 * r, 2 * r * sq, fc=side, ec='none', zorder=z + .3); ax.add_patch(inner)
    e = PathPatch(w, fc='white', ec=INK, lw=1.2, zorder=z + .4); ax.add_patch(e); e.set_clip_path(hole)
def _side(ax, x, y0, y1, D, z=2.95):
    """outer right face once more: it hides what the depth of a window would draw over it"""
    ax.add_patch(Polygon([(x, y0), (x, y1), (x + D[0], y1 + D[1]), (x + D[0], y0 + D[1])], fc=STEEL_SIDE, ec=INK, lw=1.6, joinstyle='round', zorder=z))
@fig('EE464/B14_core_types')
def core_types():
    f, ax = cv(-.5, 15.4, -1.9, 12.6, .62); D = (1.0, .72); F = dict(color=BLUE, lw=2.2, ls=(0, (5, 3)), zorder=5)
    y = 7.6; J = lambda x0, x1, h: ax.plot([x0, x1, x1 + D[0]], [h, h, h + D[1]], color=INK, lw=1.8, zorder=3.2); solid(ax, [(0, y), (4.4, y), (4.4, y + 4.1), (0, y + 4.1)], [[(1.1, y + 1.1), (3.3, y + 1.1), (3.3, y + 3.05), (1.1, y + 3.05)]], depth=D); _side(ax, 4.4, y, y + 4.1, D); ax.plot([0, 4.4, 4.4 + D[0]], [y + 3.05, y + 3.05, y + 3.05 + D[1]], color=INK, lw=1.8, zorder=2.15); J(3.3, 4.4, y + 3.05)
    ax.plot([.55, 3.85, 3.85, .55, .55], [y + .55, y + .55, y + 3.6, y + 3.6, y + .55], **F)
    x = 8.6; E = [[(x + q, y + .85), (x + q + 1, y + .85), (x + q + 1, y + 3.23), (x + q, y + 3.23)] for q in (.8, 3.4)]
    solid(ax, [(x, y), (x + 5.2, y), (x + 5.2, y + 4.08), (x, y + 4.08)], E, depth=D); _side(ax, x + 5.2, y, y + 4.08, D); J(x + 4.4, x + 5.2, y + 2.04)
    for a, b in ((0, .8), (1.8, 3.4)): L(ax, (x + a, y + 2.04), (x + b, y + 2.04), lw=1.8, z=3.2)
    for s in (-1, 1): c = x + 2.6; ax.plot([c + s * .4, c + s * 2.2, c + s * 2.2, c + s * .4, c + s * .4], [y + .42, y + .42, y + 3.66, y + 3.66, y + .42], **F)
    xt, yt = 2.7, 2.3; _ring(ax, xt, yt, 2.6, 1.45, .5, 1.25); t = np.linspace(0, 2 * np.pi, 200); ax.plot(xt + 2.02 * np.cos(t), yt + 2.02 * .5 * np.sin(t), **F)
    xp, yp, sq = 11.7, 2.2, .5; _ring(ax, xp, yp, 2.6, 2.0, sq, 1.6)                                            # pot core half: outer wall, floor, centre post
    clip = Ellipse((xp, yp), 4.0, 4.0 * sq, transform=ax.transData); fl = Ellipse((xp, yp - 1.0), 4.0, 4.0 * sq, fc=STEEL, ec=INK, lw=1.2, zorder=2.5); ax.add_patch(fl); fl.set_clip_path(clip)
    r = .95; ax.add_patch(Polygon([(xp - r, yp), (xp - r, yp - .75), *[(xp + r * np.cos(a), yp - .8 + r * sq * np.sin(a)) for a in np.linspace(np.pi, 2 * np.pi, 40)], (xp + r, yp)], fc=STEEL_SIDE, ec=INK, lw=1.4, zorder=2.6)); ax.add_patch(Ellipse((xp, yp), 2 * r, 2 * r * sq, fc=STEEL_TOP, ec=INK, lw=1.6, zorder=2.7)); ax.add_patch(Ellipse((xp, yp), .8, .8 * sq, fc='#8d949e', ec=INK, lw=1.4, zorder=2.8))
    p = [(xp + q * np.cos(np.radians(a)), yp + q * sq * np.sin(np.radians(a))) for q, a in ((2.0, 262), (2.6, 262), (2.6, 278), (2.0, 278))]; q = [(a, b - .85) for a, b in p]
    ax.add_patch(Polygon([p[0], p[1], q[1], q[2], p[2], p[3]], fc='#8d949e', ec='none', zorder=2.9)); L(ax, p[0], p[1], q[1], q[2], p[2], p[3], lw=1.5, z=3)
    for x, y, n, s in ((2.7, 6.85, 'U, I core', 'high power, large window'), (11.7, 6.85, 'E core', 'easy to wind and to gap'), (2.7, -1.0, 'Toroid', 'little stray field, hard to wind'), (11.7, -1.0, 'Pot core', 'winding shielded, poor cooling')): T(ax, x, y, n, fs=21, fontweight='bold'); T(ax, x, y - .62, s, fs=18, color=GREY)
    T(ax, 7.0, 10.0, 'flux', BLUE, fs=18); note(ax, '', (4.0, 9.5), (6.6, 9.9), BLUE); note(ax, '', (9.0, 9.5), (7.4, 9.9), BLUE); return f

@fig('EE464/B14_core_materials')
def core_materials():
    f, ax = plot(10, 6.6, 'Usual frequency range', 'Saturation flux density (T)'); ax.set_xscale('log'); ax.set_xlim(30, 1e7); ax.set_ylim(0, 2.3)
    for n, a, b, y0, y1, c in (('Laminated steel', 50, 2e3, 1.75, 2.05, BLUE), ('Metglas', 400, 5e4, 1.48, 1.64, PURPLE), ('Powdered iron', 2e3, 1e5, 1.17, 1.38, GREY), ('Kool Mµ', 1e4, 5e5, .96, 1.1, ORANGE), ('Ferrite', 2e4, 3e6, .3, .48, RED)):
        ax.add_patch(Rectangle((a, y0), b - a, y1 - y0, fc=c, ec=c, alpha=.25, lw=0)); ax.add_patch(Rectangle((a, y0), b - a, y1 - y0, fc='none', ec=c, lw=2)); ax.text(np.sqrt(a * b), (y0 + y1) / 2 - .012, n, color=c, ha='center', va='center', fontsize=18, fontweight='bold')
    ax.set_xticks([1e2, 1e3, 1e4, 1e5, 1e6, 1e7], ['100 Hz', '1 kHz', '10 kHz', '100 kHz', '1 MHz', '10 MHz']); return f

def sat_ferrite():
    """gapped ferrite inductor of the live page: flux linkage against current. Core: B = mu0 H + a soft limiter to 0.39 T (100 degrees C)"""
    g = MU0 * N0 ** 2 * AE / L0 - LE / MUR; H = np.r_[0, np.logspace(-1, 5, 6000)]; u = MU0 * (MUR - 1) * H; B = MU0 * H + u / (1 + (u / .39) ** 6) ** (1 / 6); return (H * LE + B * g / MU0) / N0, N0 * AE * B, g
def sat_powder():
    """60 mu powder core with 100 uH at zero current, 80 % left at 5 A. mu falls as 1/(1 + (H/H50)^1.87), so 50 % is left at 10.5 A"""
    i = np.linspace(0, 60, 60001); L = L0 / (1 + .25 * (i / 5) ** 1.87); return i, np.r_[0, np.cumsum((L[1:] + L[:-1]) / 2 * np.diff(i))]
@fig('EE464/B14_saturation')
def saturation():
    fe = sat_ferrite(); po = sat_powder(); f, (a, b) = plt.subplots(1, 2, figsize=(13, 5.4), gridspec_kw=dict(wspace=.26))
    for x in (a, b): x.spines[['top', 'right']].set_visible(False); x.grid(color=SOFT, lw=1.2); x.set_axisbelow(True)
    q = np.linspace(.01, 14, 600)
    for (i, lam), c, n in ((fe[:2], RED, 'ferrite with gap'), (po, ORANGE, 'powder core')):
        dL = np.interp(q, (i[1:] + i[:-1]) / 2, np.diff(lam) / np.diff(i)); a.plot(q, dL * 1e6, color=c); print(n, 'L at 5, 7.5, 8, 10 A:', np.round(np.interp([5, 7.5, 8, 10], q, dL * 1e6), 1))
        th = np.linspace(0, 2, 2001); tri = np.abs((th % 1) - .5) * 2; W = 150e-6                              # 150 uVs per half period of a 50 % duty cycle: 1.5 A in 100 uH
        lo, hi = 0, 1e-3
        for _ in range(60):
            m = (lo + hi) / 2; cur = np.interp(m + W * (1 - tri), lam, i); lo, hi = (m, hi) if cur.mean() < 7.3 else (lo, m)
        b.plot(th * 10, cur, color=c); print(n, 'ripple', cur.min(), cur.max(), 'mean', cur.mean())
    a.set_xlim(0, 14); a.set_ylim(0, 115); a.set_xlabel('Current (A)'); a.set_ylabel('Inductance $dλ/di$ (µH)'); a.text(6.9, 104, 'ferrite with gap', color=RED); a.text(9.6, 62, 'powder core', color=ORANGE); a.axvline(5, color=GREY, lw=1.2, ls=(0, (5, 4))); a.text(4.8, 8, 'rated', color=GREY, ha='right')
    b.set_xlim(0, 20); b.set_xlabel('Time (µs)'); b.set_ylabel('Current (A)'); b.set_title('Overload, 7.3 A average', fontsize=18); b.set_ylim(5, 15.5); return f

@fig('EE464/B14_gap_energy')
def gap_energy():
    f, ax = cv(-1.8, 9.9, -.6, 7.1, .78); D = (1.25, .85); z = 2
    solid(ax, [(0, 0), (6, 0), (6, 2.6), (4.6, 2.6), (4.6, 1.3), (1.4, 1.3), (1.4, 4.4), (4.6, 4.4), (4.6, 3.1), (6, 3.1), (6, 5.7), (0, 5.7)], depth=D, z=z)
    coil3d(ax, 0, 1.4, 1.6, 4.1, turns=6, depth=D, z=z, lead=1.3, lw=4.6)
    ax.plot([.7, 5.3, 5.3], [5.05, 5.05, 3.12], color=BLUE, lw=2, ls=(0, (5, 3)), zorder=z + .15); ax.plot([.7, .7, 5.3, 5.3], [5.05, .65, .65, 2.58], color=BLUE, lw=2, ls=(0, (5, 3)), zorder=z + .15)
    for x in np.linspace(4.75, 5.85, 5): ar(ax, (x, 3.08), (x, 2.62), PURPLE, lw=1.5, ms=9, z=6)
    ar(ax, (3.2, 5.05), (3.5, 5.05), BLUE, lw=2, z=6); T(ax, 3.0, 5.35, '$\\Phi$', BLUE, fs=20); ar(ax, (-1.5, 4.55), (-.6, 4.55), RED); T(ax, -1.2, 4.9, '$I$', RED, fs=20); T(ax, 3.15, 3.2, '$N$', ORANGE, fs=20)
    ax.annotate('', (4.35, 3.1), (4.35, 3.6), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.3)); ax.annotate('', (4.35, 2.6), (4.35, 2.1), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.3)); T(ax, 4.05, 2.85, '$g$', fs=20)
    x0, h = 8.4, 5.7; g = sat_ferrite()[2]; r = MUR * g / LE; q = r / (1 + r); print('gap mm', g * 1e3, 'gap/core energy', r, 'share', q, 'W mJ', .5 * L0 * 5.75 ** 2 * 1e3, 'L change for mur 3000:', (g + LE / 2000) / (g + LE / 3000))
    ax.add_patch(Rectangle((x0, 0), .9, h * (1 - q), fc=STEEL, ec=INK, lw=1.4)); ax.add_patch(Rectangle((x0, h * (1 - q)), .9, h * q, fc=PURPLE, alpha=.35, lw=0)); ax.add_patch(Rectangle((x0, 0), .9, h, fc='none', ec=INK, lw=1.4)); T(ax, x0 + .45, h * .55, f'gap {100 * q:.0f} %', PURPLE, rotation=90, fs=19); T(ax, x0 + .45, -.32, f'core {100 * (1 - q):.0f} %', fs=17); T(ax, x0 + .45, h + .35, 'Energy', fs=19); return f

@fig('EE464/B14_fill_factor')
def fill_factor():
    f, ax = cv(-.2, 15.4, -1.5, 6.0, .66); W, H, t = 4.4, 5.5, .2; ar_ = {}
    for k, (n, kc) in enumerate((('Litz wire', '0.3'), ('Round wire', '0.6'), ('Rectangular wire', '0.7–0.8'))):
        x = 5.2 * k; ax.add_patch(Rectangle((x, 0), W, H, fc='white', ec=INK, lw=2)); ax.add_patch(Polygon([(x, 0), (x + W, 0), (x + W, t), (x + t, t), (x + t, H - t), (x + W, H - t), (x + W, H), (x, H)], fc='#bfcbdd', ec=INK, lw=1.1)); w, h, cu = W - t, H - 2 * t, 0
        if k == 2:
            nx, ny = 4, 7; a, b = w / nx, h / ny
            for i in range(nx):
                for j in range(ny): ax.add_patch(Rectangle((x + t + a * i + .03, t + b * j + .03), a - .06, b - .06, fc=CU, ec='#8a4b06', lw=1)); cu += (a - .06) * (b - .06)
        else:
            nx = 5 if k else 3; p = w / nx; ny = int(h / p); r = p / 2 * (.95 if k else .97)
            for i in range(nx):
                for j in range(ny):
                    c = (x + t + p * (i + .5), t + p * (j + .5))
                    if k: ax.add_patch(Circle(c, r, fc=CU, ec='#8a4b06', lw=1.2)); cu += np.pi * r ** 2
                    else:
                        ax.add_patch(Circle(c, r, fc='#f7efe4', ec='#8a4b06', lw=1.2)); s = r / 5.2 * .92
                        for u in range(-3, 4):
                            for v in range(-3, 4):
                                q = (2.02 * s * 1.12 * (u + v / 2), 1.75 * s * 1.12 * v)
                                if np.hypot(*q) < r - s * 1.05: ax.add_patch(Circle((c[0] + q[0], c[1] + q[1]), s, fc=CU, ec='#8a4b06', lw=.5)); cu += np.pi * s ** 2
        print(n, 'fill as drawn', cu / W / H); T(ax, x + W / 2, -.45, n, fs=20, fontweight='bold'); T(ax, x + W / 2, -1.1, f'$k_{{cu}} \\approx$ {kc}', fs=20)
    return f

@fig('EE464/B14_area_product')
def area_product():
    f, ax = cv(-.3, 10.2, -.9, 7.4, .8); D = (1.9, 1.3); _side(ax, 8, 0, 5.2, D); solid(ax, [(0, 0), (8, 0), (8, 5.2), (6.7, 5.2), (6.7, 1.3), (5.3, 1.3), (5.3, 5.2), (2.7, 5.2), (2.7, 1.3), (1.3, 1.3), (1.3, 5.2), (0, 5.2)], depth=D)
    p = [(2.7, 5.2), (5.3, 5.2), (5.3 + D[0], 5.2 + D[1]), (2.7 + D[0], 5.2 + D[1])]; ax.add_patch(Polygon(p, fc=BLUE, alpha=.3, ec=BLUE, lw=2.2, zorder=4)); T(ax, 4.95, 5.85, '$A_c$', BLUE, fs=24); note(ax, '', (4.95, 6.3), (4.95, 7.0), BLUE); T(ax, 4.95, 7.15, 'carries the flux $B_{max}A_c$', BLUE, fs=18)
    for x0, o in ((1.3, True), (5.3, False)):
        ax.add_patch(Rectangle((x0, 1.3), 1.4, 3.9, fc='#fdf3e6', ec=ORANGE, lw=2, zorder=4))
        for i in range(3):
            for j in range(8): cross(ax, x0 + .26 + .44 * i, 1.58 + .47 * j, .19, o, ORANGE, lw=1.3, z=5)
    T(ax, 2.0, -.5, '$A_w$', ORANGE, fs=24); note(ax, '', (2.0, 1.4), (2.0, -.2), ORANGE, zorder=9); T(ax, 2.6, -.52, 'carries the current $N I = J\\,k_{cu}A_w$', ORANGE, ha='left', fs=18); return f

@fig('EE464/B14_loss_loops')
def loss_loops():
    """Rayleigh loops: B = (mu + nu Hm) H +- nu/2 (Hm^2 - H^2). The area is 4/3 nu Hm^3"""
    f, (a, b) = plt.subplots(1, 2, figsize=(9.8, 6.4), gridspec_kw=dict(wspace=.28, width_ratios=[1, 1.1]))
    mu, nu = 1.5, 1.0; h = np.linspace(-1, 1, 300)
    for Hm, c, al in ((1.0, RED, .2), (.5980, BLUE, .35)):
        up = (mu + nu * Hm) * h * Hm - nu / 2 * Hm ** 2 * (1 - h ** 2); dn = (mu + nu * Hm) * h * Hm + nu / 2 * Hm ** 2 * (1 - h ** 2); a.plot(h * Hm, up, color=c); a.plot(h * Hm, dn, color=c); a.fill_between(h * Hm, up, dn, color=c, alpha=al, lw=0); print('peak B', up[-1], 'area', np.trapezoid(dn - up, h * Hm))
        x = np.linspace(0, 2.2, 1000); tri = 1 - 4 * np.abs(((x + .5) % 1) - .5); b.plot(x, up[-1] * tri, color=c)
    for x in (a, b): x.spines[:].set_visible(False); x.set_xticks([]); x.set_yticks([])
    P = mu + nu; q = (mu + nu * .5980) * .5980; axis(a, '$B$', '$H$', x=(-1.15, 1.15), y=(-P, P)); axis(b, '$B$', '$t$', x=(0, 2.2), y=(-P, P)); a.text(1.02, P * .93, '', color=RED)
    b.annotate('', (1.5, -P), (1.5, P), arrowprops=dict(arrowstyle='<|-|>', color=RED, lw=1.4, shrinkA=0, shrinkB=0)); b.text(1.55, P * .5, '$\\Delta B$', color=RED, fontsize=20, va='center', bbox=dict(fc='white', ec='none', pad=1)); b.annotate('', (1.0, -q), (1.0, q), arrowprops=dict(arrowstyle='<|-|>', color=BLUE, lw=1.4, shrinkA=0, shrinkB=0)); 
    a.text(-1.1, P * .8, 'area = energy\nper cycle\nand volume', fontsize=17, va='center'); print('ratio of swings', P / q); return f

@fig('EE464/B14_loss_optimum')
def loss_optimum():
    """E32, 100 uH, 4 A dc with 8 A ripple, 100 kHz, kcu = 0.5: preset 'high ripple' of the live page; dc resistance only"""
    I2 = 16 + 64 / 12; N = np.arange(24, 81); cu = lambda n: I2 * RHO * n ** 2 * MLT / (.5 * AW); fe = lambda n: 2.1 * 1e5 ** 1.4 * (L0 * 8 / (n * AE) / 2) ** 2.5 * AE * LE
    f, ax = plot(8, 6.2, 'Number of turns $N$', 'Loss (W)'); q = np.linspace(20, 80, 400); t = cu(q) + fe(q); ax.plot(q, cu(q), color=ORANGE); ax.plot(q, fe(q), color=BLUE); ax.plot(q, t, color=INK, lw=3.4); n = N[np.argmin(cu(N) + fe(N))]; m = q[np.argmin(t)]
    print('optimum', n, m, 'Pcu', cu(n), 'Pfe', fe(n), 'ratio', cu(m) / fe(m), 'sat N', L0 * 8 / (.3 * AE), 'at 33 and 60:', cu(33) + fe(33), cu(60) + fe(60), 'dB', L0 * 8 / (n * AE))
    ax.plot([m, m], [0, t.min()], color=GREY, lw=1.2, ls=(0, (5, 4))); ax.plot([m], [t.min()], 'o', color=INK, ms=10); ax.set_xlim(20, 80); ax.set_ylim(0, 4.0); ax.text(77, cu(77) - .3, '$P_{cu}$', color=ORANGE, ha='right', va='top', fontsize=20); ax.text(23.5, fe(23.5) * .62, '$P_{fe}$', color=BLUE, ha='left', va='top', fontsize=20); ax.text(66, cu(66) + fe(66) + .15, 'total', ha='right'); ax.text(m + .8, .1, f'$N = {n}$', color=INK); return f

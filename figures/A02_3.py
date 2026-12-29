"""Package A02, part 3: EE361/23 permanent magnets."""
from kit import *
import importlib.util, os, kit
_s = importlib.util.spec_from_file_location('A02_1_h', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'A02_1.py')); _k = dict(kit.FIGS); kit.FIGS.clear(); _m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m); kit.FIGS.clear(); kit.FIGS.update(_k)
tube, tip, oval, loop, PchipInterpolator = _m.tube, _m.tip, _m.oval, _m.loop, _m.PchipInterpolator
NP, SP, NT, ST = '#d9465c', '#4f78bd', '#eb8b99', '#8fabd9'          # north and south pole colours, with their lighter tops
minus = lambda v, _=None: f'{v:g}'.replace('-', '\u2212')
def axes0(ax, x, y, xl, yl):
    s = dict(arrowstyle='-|>', color=INK, lw=1.4, mutation_scale=15, shrinkA=0, shrinkB=0); ax.annotate('', (x[1], 0), (x[0], 0), arrowprops=s); ax.annotate('', (0, y[1]), (0, y[0]), arrowprops=s); ax.annotate(xl, (x[1], 0), (0, -6), textcoords='offset points', va='top', ha='right', fontsize=20); ax.annotate(yl, (0, y[1]), (8, 0), textcoords='offset points', va='top', fontsize=20)

@fig('EE361/A02_soft_hard')
def soft_hard():
    f, axs = plt.subplots(1, 2, figsize=(12, 5.4)); H = np.linspace(-1, 1, 1500)
    for ax, (Hc, w, n, c, Bs) in zip(axs, ((.05, .16, 'Soft magnetic material\n(electrical steel, ferrite core)', BLUE, 1.0), (.62, .13, 'Hard magnetic material\n(permanent magnet)', RED, .92))):
        ax.axis('off'); up, dn = loop(H, Hc=Hc, w=w, Bs=Bs, m=.08); ax.fill(np.r_[H, H[::-1]], np.r_[up, dn[::-1]], color=c, alpha=.12, lw=0); ax.plot(H, up, color=c, lw=3); ax.plot(H, dn, color=c, lw=3); axes0(ax, (-1.2, 1.25), (-1.25, 1.35), '$H$', '$B$')
        for b, d, q in ((dn, -1, .45 if Hc < .1 else .3), (up, 1, -.45 if Hc < .1 else -.3)): j = np.argmin(abs(H - q)); ax.annotate('', (H[j + 9 * d], b[j + 9 * d]), (H[j], b[j]), arrowprops=dict(arrowstyle='-|>', color=c, mutation_scale=24))
        r = np.interp(0, H, dn); k = np.interp(0, dn, H); ax.plot([0, k], [r, 0], 'o', color=INK, ms=7, zorder=5); note(ax, '$B_r$', (-.01, r), (-.25, 1.2) if Hc > .1 else (-.3, r + .15), fontsize=21); note(ax, '$-H_c$', (k, .0), (k - .22, .22), fontsize=21); ax.text(0, -1.5, n, ha='center', va='center'); ax.set_xlim(-1.25, 1.3); ax.set_ylim(-1.7, 1.4)
    f.subplots_adjust(wspace=.05); return f

@fig('EE361/A02_magnet_strength')
def magnet_strength():
    f, ax = plot(9.2, 6.2, '$H$ (kilo-oersted)', '$B$ (kilogauss)'); ax.yaxis.tick_right(); ax.yaxis.set_label_position('right'); ax.spines['left'].set_visible(False); ax.spines['right'].set_visible(True); C = '#0e8a9c'
    for q, c, n, p, t in (([(-11, 0), (-10.98, 1.5), (-10.4, 3.4), (-9, 4.95), (0, 14.8)], BLUE, 'Neo N52', (-8.2, 5.8), (-10.2, 8.3)), ([(-12.1, 0), (0, 13.2)], '#5b8ad0', 'Neo N42', (-6.3, 6.3), (-6.9, 4.1)), ([(-8.85, 0), (0, 10.4)], PURPLE, 'SmCo 26', (-6.9, 2.3), (-6, .9)),
                          ([(-.64, 0), (-.6, 3), (-.5, 7.5), (-.38, 11), (-.2, 12.3), (0, 12.8)], GREEN, 'Alnico 5', (-.36, 11.2), (-2.6, 13.6)), ([(-1.64, 0), (-1.45, 2), (-1.15, 5), (-.85, 6.9), (-.45, 7.8), (0, 8.2)], C, 'Alnico 8', (-1.2, 4.7), (-3.0, 5.0)), ([(-2.97, 0), (-2.95, .6), (-2.7, 1.25), (-2.2, 1.7), (0, 3.9)], ORANGE, 'Ceramic', (-2.4, 1.55), (-3.6, 2.6))):
        q = np.array(q, float); y = np.linspace(0, q[-1, 1], 500); ax.plot(PchipInterpolator(q[:, 1], q[:, 0])(y), y, color=c, lw=3.2); note(ax, n, p, t, c, fontsize=18)
    ax.set_xlim(-14, 0); ax.set_ylim(0, 15.5); ax.set_xticks(range(-14, 1, 2)); ax.set_yticks(range(0, 15, 2)); ax.xaxis.set_major_formatter(minus); return f

@fig('EE361/A02_bh_intrinsic')
def intrinsic():
    f, ax = canvas(10, 9.4, (-1.95, 1.95), (-1.95, 2.1)); ax.set_aspect('auto'); H = np.linspace(-1.9, 1.9, 4000); hi = 1.12
    J = lambda h: np.clip((1 + .03 * h) * np.tanh(((h + hi) / .1)) * (1 - .10 * np.exp(-abs(h + hi) / .16)), -1.06, 1.06); dn = J(H); up = -J(-H)
    axes0(ax, (-1.6, 1.85), (-1.85, 1.95), '$H$', '$B$'); m = H < 1.62
    for q, c in ((dn, PURPLE), (up, PURPLE)): ax.plot(H, q, color=c, lw=2.6)
    k = (H > -1.75) & (H < 1.0); ax.plot(H[abs(H) < .96], (dn + H)[abs(H) < .96], alpha=0)
    lim = abs(H) < .92 + .0; ax.plot(H[H > -1.75 + .85][:], (dn + H * 1.0)[H > -1.75 + .85], alpha=0)
    s = (H > -1.9) & (dn + H > -1.93) & (dn + H < 1.95); ax.plot(H[s], (dn + H)[s], color=RED, lw=2.6); s = (up + H > -1.93) & (up + H < 1.95); ax.plot(H[s], (up + H)[s], color=RED, lw=2.6)
    hc = H[np.argmin(abs(dn + H) + 9 * (H > 0))]; hci = H[np.argmin(abs(dn) + 9 * (H > 0))]; hr = hc - .1; br = np.interp(hr, H, dn + H)
    ax.plot([0, hc, hci], [1, 0, 0], 'o', mfc='white', mec=INK, ms=9, mew=1.8, zorder=6); ax.plot(hr, br, 'o', color=INK, ms=9, zorder=6); ax.text(.06, .86, '$B_r$', fontsize=20); ax.text(hc + .2, -.17, '$H_c$', fontsize=20); ax.text(hci - .04, .1, '$H_{ci}$', fontsize=20, ha='right')
    ax.plot([hr, hr + .85], [br, br + .85 * 1.05], color=INK, lw=2, ls=(0, (6, 4))); a, b = hr + .42, hr + .72; g = lambda x: br + 1.05 * (x - hr); ax.plot([a, b, b], [g(a), g(a), g(b)], color=INK, lw=1.4); ax.text(b + .06, .2, r'$\mu_{rec}=\dfrac{\Delta B}{\Delta H}$', va='center'); ax.text(hr + .42, br + .62, 'Recoil line', rotation=43, ha='center', va='center', fontsize=16); note(ax, 'Recoil\npoint', (hr, br), (hr - .32, br - .3), fontsize=16)
    ax.text(-.72, 1.1, 'Intrinsic ($B_i,H_i$)', color=PURPLE, ha='center', va='center'); note(ax, 'Normal ($B,H$)\n(total, measurable)', (.33, 1.33), (-.5, 1.42), RED)
    x = .74; A = lambda x, a, b, c: ax.annotate('', (x, b), (x, a), arrowprops=dict(arrowstyle='<|-|>', color=c, lw=1.5, mutation_scale=14, shrinkA=0, shrinkB=0), zorder=6); j = np.interp(x, H, dn); A(x, 0, j, PURPLE); A(x, j, j + x, GREEN); ax.text(x - .06, .5, 'Intrinsic\nflux $B_i$', color=PURPLE, ha='right', va='center', fontsize=16); ax.text(x + .1, j + .42 * x, 'Air flux\n$\\mu_0H$', color=GREEN, ha='left', va='center', fontsize=16, bbox=dict(fc='white', ec='none', pad=1), zorder=7)
    ax.plot([x, 1.75], [j + x] * 2, color=GREY, lw=1.2); A(1.62, 0, j + x, RED); ax.text(1.58, .5, 'Normal flux\n$B=B_i+\\mu_0H$', color=RED, ha='center', va='center', fontsize=16, bbox=dict(fc='white', ec='none', pad=1), zorder=7)
    for p, n in (((-1.25, 1.75), 'Quadrant II\ndemagnetizing,\nnormal operation'), ((1.6, 1.97), 'Quadrant I\nmagnetizing'), ((-1.62, -1.5), 'Quadrant III\nmagnetizing'), ((1.0, -1.65), 'Quadrant IV\ndemagnetizing,\nnormal operation')): ax.text(*p, n, ha='center', va='center', fontsize=16, color=GREY)
    return f

@fig('EE361/A02_demag_explained')
def demag_explained():
    f, ax = plot(11.4, 7, '$H$ (kOe)', '$B$ (kG)'); ax.yaxis.tick_right(); ax.yaxis.set_label_position('right'); ax.spines[:].set_visible(True); h = np.linspace(0, 16, 4000); C = '#6d7380'
    P = ((20, 13.1, 14.7), (40, 12.9, 12.0), (60, 12.6, 9.6), (80, 12.3, 7.65), (100, 11.9, 5.95), (140, 11.4, 3.65))
    for T, Br, hc in P[::-1]:
        J = (Br - .055 * h) * (1 - (np.minimum(h / hc, 1)) ** (70 if T == 20 else 34)); B = J - h; a, b = h < hc, B > 0; first = T == 20
        ax.plot(-h[a], J[a], color=PURPLE if first else C, lw=3.2 if first else 1.8); ax.plot(-h[b], B[b], color=RED if first else C, lw=3.2 if first else 1.8, zorder=2.5 if first else 2)
        if first: ax.plot([-hc] * 2, [0, 1], color=PURPLE, lw=3.2)
        ax.text(-hc + .12, {20: 2.4, 40: 4.7, 60: 6.7, 80: 8.9, 100: 10.6, 140: 4.6}[T], f'{T} °C', fontsize=15, color=PURPLE if first else INK, va='center', bbox=dict(fc='white', ec='none', pad=.6, alpha=.85), zorder=4)
        if not first and T != 40 or T == 40: k = np.argmin(abs(h - hc * .955)); (T in (60, 80, 100, 140)) and ax.annotate('', (-h[k], B[k]), (-5.4, -1.75) if False else (-h[k], B[k]), arrowprops=dict(arrowstyle='-'))
    ax.plot([0, -10], [0, 15], color=GREEN, lw=3); s = np.array([7.65 / 1.5, 7.65]); hh = np.interp(0, (13.1 - .055 * h) - h - 1.5 * h, h) if False else 13.1 / 2.555; ax.plot(-hh, 1.5 * hh, 'o', color=INK, ms=11, zorder=6)
    ax.annotate('Operating point', (-hh, 1.5 * hh), (-1.9, 6.0), ha='center', va='center', color=INK, arrowprops=dict(arrowstyle='-|>', lw=1.4, shrinkB=6, mutation_scale=15), bbox=dict(fc='white', ec='none', pad=1), zorder=6); ax.text(-1.5, 1.25, 'Load line', color=GREEN, ha='center', bbox=dict(fc='white', ec='none', pad=1), zorder=5); ax.text(-4.6, 13.5, 'Intrinsic curve', color=PURPLE, ha='center'); ax.text(-13.0, 1.3, 'Normal\ncurve', color=RED, ha='center', va='center')
    kn = []
    for T, Br, hc in P[2:]: k = np.argmin(abs(h - hc * .94)); kn.append((-h[k], (Br - .055 * h[k]) * (1 - (h[k] / hc) ** 34) - h[k]))
    for p in kn: ax.plot([-5.3, p[0]], [.55, p[1]], color=ORANGE, lw=1.3, zorder=5); ax.plot(*p, 'o', color=ORANGE, ms=7, zorder=5)
    ax.text(-5.0, .42, 'Knees', color=ORANGE, ha='center', va='center', bbox=dict(fc='white', ec='none', pad=1), zorder=6)
    for pc in (.1, .2, .3, .4, .5, .6, .7, .8, .9): y = 16 * pc; ax.plot([-16, -15.7], [y, y * 15.7 / 16], color=INK, lw=1.4); ax.text(-15.62, y - .12, f'{pc:g}', fontsize=13, va='center')
    for pc in (1.0, 1.2, 1.5, 2, 3, 5, 10): x = 15 / pc; ax.plot([-x, -x * 14.7 / 15], [15, 14.7], color=INK, lw=1.4); ax.text(-x + .06, 14.45, f'{pc:g}', fontsize=13, va='center', ha='center' if pc < 5 else 'left')
    ax.set_title('Permeance coefficient $B/H$ (scale along the edge)', fontsize=15, loc='left', pad=6); ax.set_xlim(-16, 0); ax.set_ylim(0, 15); ax.set_xticks(range(-16, 1, 2)); ax.set_yticks(range(0, 15, 2)); ax.xaxis.set_major_formatter(minus); return f

@fig('EE361/A02_recoil')
def recoil():
    f, ax = canvas(10.4, 6, (-3.4, 7.4), (-.95, 5.3)); ax.set_aspect('auto'); s = dict(arrowstyle='-|>', color=INK, lw=1.4, mutation_scale=16, shrinkA=0, shrinkB=0); ax.annotate('', (7.1, 0), (-3.2, 0), arrowprops=s); ax.annotate('', (0, 5.1), (0, 0), arrowprops=s)
    d = PchipInterpolator([-3.2, -2.3, -1, 0, 1.5, 3, 5], [1.35, 2.45, 3.15, 3.55, 4.02, 4.3, 4.55]); v = PchipInterpolator([0, 1, 2, 3, 4, 5], [0, .85, 2.15, 3.35, 4.15, 4.55]); c = (-2.3, 2.45); e = (0, 3.0)
    x = np.linspace(0, 5, 300); ax.plot(x, v(x), color=GREY, lw=2.6); x = np.linspace(-2.3, 5, 400); ax.plot(x, d(x), color=BLUE, lw=3.2); x = np.linspace(-3.15, -2.3, 60); ax.plot(x, d(x), color=BLUE, lw=2.4, ls=(0, (5, 4)))
    t = np.linspace(0, 1, 100); X = c[0] * (1 - t); Y = c[1] + (e[1] - c[1]) * t; ax.plot(X, Y, color=INK, lw=1.6, ls=(0, (5, 3)))
    for g in (1, -1): Z = Y + g * .15 * np.sin(np.pi * t) ** .9; ax.plot(X, Z, color=RED, lw=2.4); k = 50; tip(ax, (X[k], Z[k]), (-g * (X[k + 1] - X[k]), -g * (Z[k + 1] - Z[k])), RED, 18)
    for q, fn, g, col in ((3, d, -1, BLUE), (-1.2, d, -1, BLUE), (2.3, v, 1, GREY)): tip(ax, (q, fn(q)), (g * .1, fn(q + g * .1) - fn(q)), col, 20)
    D = dict(color=GREY, lw=1.2, ls=(0, (5, 4)), zorder=0); ax.plot([0, 5, 5], [4.55, 4.55, 0], **D); ax.plot([0, -2.3, -2.3], [2.45, 2.45, 0], **D)
    for p, n, o in (((5, 4.55), '$a$', (.22, .1)), ((0, 3.55), '$b$', (.2, -.2)), (c, '$c$', (-.22, .15)), ((-3.15, 1.35), '$d$', (-.12, -.2))): n == '$d$' or ax.plot(*p, 'o', color=INK, ms=7, zorder=6); ax.text(p[0] + o[0], p[1] + o[1], n, fontsize=20, ha='center', va='center')
    ax.text(-.12, 4.6, '$B_{max}$', ha='right', va='center', fontsize=19); note(ax, '$B_r$', (-.06, 3.6), (-.8, 3.95), fontsize=20); ax.text(.12, 2.42, '$B_1$', va='center', fontsize=20); note(ax, 'Recoil line', (-.12, 2.97), (1.35, 3.0), ha='center'); note(ax, 'Minor loop', (-1.1, 2.58), (-1.1, 1.75)); ax.text(-.15, 5.05, '$B$ (T)', ha='right', va='center')
    ax.text(0, -.12, '0', ha='center', va='top'); ax.text(-2.3, -.12, '$-H_1$\n$-i_1$', ha='center', va='top'); ax.text(5, -.12, '$H_{max}$\n$i_{max}$', ha='center', va='top'); ax.text(7.1, -.12, '$H$ (kA/m)\n$i$ (A)', ha='right', va='top'); ax.text(2.5, -.15, r'$i=\dfrac{H\,l_m}{N}$', ha='center', va='top'); return f

# ---------- magnet shapes ----------
def ring3(ax, c, R, r, h, col, sq=.4, axial=None, sectors=None, split=False, radial=False, z=2):
    """upright disc or ring. axial=(low, high) colours; sectors = number of poles on the rim; split = diametral; radial = inner pole blue, outer red"""
    x, y = c; P = lambda q, t, v: (x + q * np.cos(t), y + v + sq * q * np.sin(t)); poly = lambda pts, fc, zz, lw=0, ec='none': ax.add_patch(Polygon(pts, fc=fc, ec=ec, lw=lw, zorder=zz)); T = lambda a, b: np.linspace(a, b, 60)
    def wall(a, b, lo, hi, fc): t = T(a, b); poly([P(R, u, lo) for u in t] + [P(R, u, hi) for u in t[::-1]], fc, z)
    def top(a, b, r0, r1, fc): t = T(a, b); poly([P(r1, u, h) for u in t] + [P(r0, u, h) for u in t[::-1]], fc, z + .1)
    pi = np.pi
    if axial: wall(-pi, 0, 0, h / 2, SP); wall(-pi, 0, h / 2, h, NP); top(0, 2 * pi, r, R, NT)
    elif split: wall(-pi, -pi / 2, 0, h, SP); wall(-pi / 2, 0, 0, h, NP); top(pi / 2, 1.5 * pi, r, R, ST); top(-pi / 2, pi / 2, r, R, NT)
    elif sectors:
        for k in range(sectors):
            a, b = -pi + 2 * pi * k / sectors, -pi + 2 * pi * (k + 1) / sectors
            if b <= 1e-6: wall(a, b, 0, h, (SP, NP)[k % 2])
            top(a, b, r, R, (ST, NT)[k % 2]); ax.plot(*zip(P(r, a, h), P(R, a, h)), color=INK, lw=1, zorder=z + .3)
            if a < 0: ax.plot(*zip(P(R, a, h), P(R, a, 0)), color=INK, lw=1, zorder=z + .3)
    elif radial: wall(-pi, 0, 0, h, NP); top(0, 2 * pi, (r + R) / 2, R, NT); top(0, 2 * pi, r, (r + R) / 2, ST)
    else: wall(-pi, 0, 0, h, col[0]); top(0, 2 * pi, r, R, col[1])
    t = T(-pi, 0); ax.plot(*zip(P(R, -pi, h), *[P(R, u, 0) for u in t], P(R, 0, h)), color=INK, lw=1.6, zorder=z + .4); t = np.linspace(0, 2 * pi, 200); ax.plot(*zip(*[P(R, u, h) for u in t]), color=INK, lw=1.6, zorder=z + .4)
    if r > 0:
        H = [P(r, u, h) for u in t]; hole = Polygon(H, fc='#8d95a3' if not (radial or axial or split) else ('#3f64a3' if radial else '#a9aeb8'), ec=INK, lw=1.6, zorder=z + .35); ax.add_patch(hole); bot = Polygon([P(r, u, 0) for u in t], fc='white', ec=INK, lw=1.2, zorder=z + .36); ax.add_patch(bot); bot.set_clip_path(hole)
    return P
@fig('EE361/A02_magnetization_directions')
def mag_directions():
    f, ax = canvas(14, 7, (-.3, 17.2), (-1.0, 7.5)); A = lambda a, b, c='white', z=8: (ax.annotate('', b, a, arrowprops=dict(arrowstyle='-|>', color=INK, lw=4.6, mutation_scale=27, shrinkA=0, shrinkB=0), zorder=z), ax.annotate('', b, a, arrowprops=dict(arrowstyle='-|>', color='white', lw=2.4, mutation_scale=17, shrinkA=1.5, shrinkB=3), zorder=z + .1)); D = np.array((.9, .6))
    def blk(x, y, w, h, parts, tops, sides):
        for (x0, y0, x1, y1), c in parts: ax.add_patch(Polygon([(x + x0, y + y0), (x + x1, y + y0), (x + x1, y + y1), (x + x0, y + y1)], fc=c, ec='none', zorder=2))
        for q, c in tops + sides: ax.add_patch(Polygon([(x + a, y + b) for a, b in q], fc=c, ec='none', zorder=2))
        ax.add_patch(Polygon([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], fc='none', ec=INK, lw=1.6, zorder=3)); ax.plot([x, x + D[0], x + w + D[0], x + w + D[0], x + w], [y + h, y + h + D[1], y + h + D[1], y + D[1], y], color=INK, lw=1.6, zorder=3); ax.plot([x + w, x + w + D[0]], [y + h, y + h + D[1]], color=INK, lw=1.6, zorder=3)
    L = lambda x, y, n: ax.text(x, y, n, ha='center', va='center', fontsize=16)
    w, h = 2.3, 1.2; y = 4.7; dx, dy = D
    blk(.1, y, w, h, [((0, 0, w, h / 2), SP), ((0, h / 2, w, h), NP)], [([(0, h), (w, h), (w + dx, h + dy), (dx, h + dy)], NT)], [([(w, 0), (w + dx, dy), (w + dx, dy + h / 2), (w, h / 2)], '#3f64a3'), ([(w, h / 2), (w + dx, dy + h / 2), (w + dx, dy + h), (w, h)], '#b83249')]); A((1.25, y + .15), (1.25, y + h - .1)); L(1.7, y - .55, 'Block, through\nthe thickness')
    blk(4.4, y, w, h, [((0, 0, w / 2, h), SP), ((w / 2, 0, w, h), NP)], [([(0, h), (w / 2, h), (w / 2 + dx, h + dy), (dx, h + dy)], ST), ([(w / 2, h), (w, h), (w + dx, h + dy), (w / 2 + dx, h + dy)], NT)], [([(w, 0), (w + dx, dy), (w + dx, dy + h), (w, h)], '#b83249')]); A((4.6, y + h / 2), (4.4 + w - .15, y + h / 2)); L(6.0, y - .55, 'Block, along\nthe length')
    ring3(ax, (10.0, y + .35), 1.35, 0, 1.0, None, axial=True); A((10, y - .05), (10, y + .85)); L(10, y - .75, 'Disc,\naxial')
    P = ring3(ax, (14.3, y + .35), 1.35, 0, 1.0, None, split=True); A((13.3, y + 1.35), (15.35, y + 1.35)); L(14.3, y - .75, 'Disc, diametral\n(across the diameter)')
    y = .75; ring3(ax, (1.7, y), 1.45, .7, .9, None, axial=True); [A((1.7 + k, y - .45 + abs(k) * .1), (1.7 + k, y + .35 + abs(k) * .1)) for k in (-.55, .55)]; L(1.7, y - 1.2, 'Ring, axial')
    P = ring3(ax, (6.0, y), 1.6, .6, .9, None, radial=True); [A(P(.62, t, .9), P(1.62, t, .9)) for t in np.radians((20, 90, 160, 215, 270, 325))]; L(6, y - 1.2, 'Ring, radial')
    P = ring3(ax, (10.2, y), 1.6, .75, .9, None, sectors=8); [ax.text(*P(1.18, -np.pi + (k + .5) * np.pi / 4, .9), 'SN'[k % 2], ha='center', va='center', fontsize=14, zorder=6) for k in range(8)]; L(10.2, y - 1.2, 'Ring, multi-pole')
    for a, b, c in ((1.55, 2.1, SP), (2.1, 2.65, NP)): t = np.radians(np.linspace(35, 145, 60)); ax.add_patch(Polygon([(14.3 + b * np.cos(u), y - 1.1 + b * np.sin(u)) for u in t] + [(14.3 + a * np.cos(u), y - 1.1 + a * np.sin(u)) for u in t[::-1]], fc=c, ec='none', zorder=2.5))
    t = np.radians(np.linspace(35, 145, 60)); R0, R1 = 1.55, 2.65; q = np.array([.55, .37]); pt = lambda r, u: np.array((14.3 + r * np.cos(u), y - 1.1 + r * np.sin(u)))
    ax.add_patch(Polygon([pt(R1, u) for u in t] + [pt(R1, u) + q for u in t[::-1]], fc=NT, ec=INK, lw=1.4, zorder=2)); e = t[0]; ax.add_patch(Polygon([pt(R0, e), pt(R1, e), pt(R1, e) + q, pt(R0, e) + q], fc='#b83249', ec=INK, lw=1.4, zorder=2)); m = (R0 + R1) / 2; ax.add_patch(Polygon([pt(R0, e), pt(m, e), pt(m, e) + q, pt(R0, e) + q], fc='#3f64a3', ec='none', zorder=2.05)); ax.add_patch(Polygon([pt(R1, u) for u in t] + [pt(R0, u) for u in t[::-1]], fc='none', ec=INK, lw=1.6, zorder=3))
    [A(pt(R0 + .1, u), pt(R1 - .1, u)) for u in np.radians((58, 90, 122))]; L(14.4, y - 1.2, 'Arc segment, radial')
    for x, c, n in ((6.4, SP, 'S pole'), (9.0, NP, 'N pole')): ax.add_patch(Rectangle((x, 7.0), .5, .32, fc=c, ec=INK, lw=1.2)); ax.text(x + .65, 7.16, n, va='center', fontsize=16)
    ax.annotate('', (12.6, 7.16), (11.6, 7.16), arrowprops=dict(arrowstyle='-|>', color=INK, lw=2.4, mutation_scale=18)); ax.text(12.75, 7.16, 'magnetization', va='center', fontsize=16); return f

@fig('EE361/A02_pm_applications')
def pm_applications():
    f, ax = canvas(14.5, 5.2, (-.2, 18.8), (-1.0, 5.6)); T = np.radians; L = lambda x, n: ax.text(x, -.55, n, ha='center', va='center'); from matplotlib.patches import Wedge
    c = (2.3, 2.7); ax.add_patch(Circle(c, 2.3, fc=STEEL, ec=INK, lw=1.8)); ax.add_patch(Circle(c, 1.42, fc='white', ec=INK, lw=1.4))
    for k in range(12):
        a = 30 * k + 15; ax.add_patch(Wedge(c, 1.98, a - 7, a + 7, width=.5, fc=(RED, BLUE, ORANGE)[k % 3], ec=INK, lw=1)); ax.add_patch(Wedge(c, 1.5, a - 2.5, a + 2.5, width=.12, fc='white', ec='none'))
    ax.add_patch(Circle(c, 1.08, fc=STEEL_SIDE, ec=INK, lw=1.4)); [ax.add_patch(Wedge(c, 1.32, 90 * k + 8, 90 * k + 82, width=.24, fc=(NP, SP)[k % 2], ec=INK, lw=1.2)) for k in range(4)]; ax.add_patch(Circle(c, .35, fc='white', ec=INK, lw=1.4))
    for k in range(4): a = T(90 * k + 45); ax.text(c[0] + .8 * np.cos(a), c[1] + .8 * np.sin(a), 'NS'[k % 2], ha='center', va='center', fontsize=15)
    L(2.3, 'Motors and generators')
    # loudspeaker, section
    x, y = 6.6, 2.7; R = lambda a, b, w, h, fc, z=2: ax.add_patch(Rectangle((x + a, y + b), w, h, fc=fc, ec=INK, lw=1.4, zorder=z))
    R(-1.0, -1.5, .4, 3.0, STEEL_SIDE); R(-.6, -.35, 1.15, .7, STEEL_SIDE); R(.15, .75, .4, .75, STEEL_SIDE); R(.15, -1.5, .4, .75, STEEL_SIDE)
    for s in (1, -1): R(-.6, .75 if s > 0 else -1.5, .375, .75, SP); R(-.225, .75 if s > 0 else -1.5, .375, .75, NP); [ax.add_patch(Circle((x + .2 + .14 * k, y + s * .55), .07, fc=ORANGE, ec=INK, lw=.8, zorder=4)) for k in range(4)]; ax.plot([x + .62, x + .95, x + 2.1], [y + s * .55, y + s * .55, y + s * 2.1], color=INK, lw=2.6); ax.plot([x + .55, x + 1.9, x + 2.1], [y + s * 1.4, y + s * 2.3, y + s * 2.3], color=GREY, lw=2)
    ax.annotate('', (x + 2.5, y), (x + 1.3, y), arrowprops=dict(arrowstyle='<|-|>', color=GREEN, lw=2.4, mutation_scale=18)); L(7.2, 'Loudspeakers')
    # MRI: open magnet with yoke
    x = 10.1; ax.add_patch(Polygon([(x, .6), (x + 3.4, .6), (x + 3.4, 1.35), (x + .75, 1.35), (x + .75, 4.05), (x + 3.4, 4.05), (x + 3.4, 4.8), (x, 4.8)], fc=STEEL, ec=INK, lw=1.8)); xm = x + 1.15
    for y0, a, b in ((1.35, SP, NP), (3.45, SP, NP)): ax.add_patch(Rectangle((xm, y0), 2.1, .3, fc=a, ec=INK, lw=1.2)); ax.add_patch(Rectangle((xm, y0 + .3), 2.1, .3, fc=b, ec=INK, lw=1.2))
    for k in range(5): ax.annotate('', (xm + .25 + .4 * k, 3.4), (xm + .25 + .4 * k, 2.02), arrowprops=dict(arrowstyle='-|>', color=BLUE, lw=2, mutation_scale=15))
    ax.text(xm + 1.05 + .2, 2.68, '$B$', color=BLUE, fontsize=20, ha='center', va='center', bbox=dict(fc='white', ec='none', pad=1), zorder=6); L(11.8, 'Open MRI magnets')
    # magnetic coupling through a wall
    x, y = 15.1, 2.7
    for s, z in ((0, 1), (1.45, -1)):
        ax.add_patch(Rectangle((x + s + (0 if z > 0 else .5), y - 1.6), .35, 3.2, fc=STEEL, ec=INK, lw=1.4)); [ax.add_patch(Rectangle((x + s + (.35 if z > 0 else .0), y - 1.6 + .8 * k), .5, .8, fc=(NP, SP)[(k + (z < 0)) % 2], ec=INK, lw=1.2)) for k in range(4)]
        [ax.text(x + s + (.6 if z > 0 else .25), y - 1.2 + .8 * k, 'NS'[(k + (z < 0)) % 2], color='white', ha='center', va='center', fontsize=15) for k in range(4)]
    ax.add_patch(Rectangle((x + 1.05, y - 2.2), .18, 4.4, fc='#f3dfb8', ec=INK, lw=1.2)); ax.add_patch(Rectangle((x - 1.1, y - .2), 1.1, .4, fc=STEEL_TOP, ec=INK, lw=1.4)); ax.add_patch(Rectangle((x + 2.3, y - .2), 1.1, .4, fc=STEEL_TOP, ec=INK, lw=1.4)); ax.text(x + 1.14, y + 2.5, 'sealed wall', ha='center', va='center', fontsize=15); L(16.3, 'Magnetic couplings'); return f

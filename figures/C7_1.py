"""C7: figures for EE462 that replace tables and empty slides."""
import numpy as np
from matplotlib.patches import ConnectionPatch, Polygon, Ellipse, Circle, Rectangle
from kit import *

@fig('EE462/C7_flux_densities')
def flux_densities():
    """cross-section of a machine; the flux density of every part on one scale"""
    f, (ax, b) = plt.subplots(1, 2, figsize=(15, 6), gridspec_kw=dict(width_ratios=[7.4, 7], wspace=0)); ax.set_aspect('equal'); ax.axis('off')
    pol = lambda r, d: np.column_stack([r * np.sin(np.radians(d)), r * np.cos(np.radians(d))]); W = 33; ring = lambda r0, r1, d0, d1: np.vstack([pol(r1, np.linspace(d0, d1, 40)), pol(r0, np.linspace(d1, d0, 40))])
    cy, ct, cr, crt = '#c9d3e3', '#8ea6cc', '#d9dde3', '#6f8dbf'
    ax.add_patch(Polygon(ring(8.4, 10.3, -W, W), fc=cy, ec=INK, lw=1.6)); ax.add_patch(Polygon(ring(3.4, 4.9, -W, W), fc=cr, ec=INK, lw=1.6))
    for r0, r1, n, c in ((6.32, 8.4, 6, ct), (4.9, 6.1, 6, crt)):                        # teeth, half of the pitch is iron; copper in the slots
        p = 2 * W / n
        for k in range(n + 1): ax.add_patch(Polygon(ring(r0, r1, max(-W, -W + (k - .25) * p), min(W, -W + (k + .25) * p)), fc=c, ec=INK, lw=1.3))
        for k in range(n): ax.add_patch(Polygon(ring(r0 + .12, r1 - .12, -W + (k + .29) * p, -W + (k + .71) * p), fc=ORANGE, alpha=.8, ec='none'))
    for d in np.linspace(-22, 22, 5):                                                     # flux: out of the rotor, through the teeth, then along the stator yoke
        ry = 9.95 - .4 * abs(d) / 11; e = np.sign(d or 1); u = np.linspace(0, np.pi / 2, 12); q = np.vstack([pol(1, [d]) * np.linspace(3.6, ry - .5, 20)[:, None], *[pol(ry - .5 + .5 * np.sin(v), [d + e * 3 * (1 - np.cos(v))]) for v in u], pol(ry, np.linspace(d + 3 * e, e * 31, 20))]); ax.plot(q[:, 0], q[:, 1], color=GREEN, lw=2.2)
        for r in (5.5, 7.4): ax.annotate('', pol(r + .3, [d])[0], pol(r - .3, [d])[0], arrowprops=dict(arrowstyle='-|>', color=GREEN, lw=2, mutation_scale=17))
    ax.set_xlim(-5.8, 6.4); ax.set_ylim(2.3, 10.6)
    rows = [('Stator yoke', 1.1, 1.45, 1.7, 9.3, cy), ('Stator teeth', 1.4, 1.7, 2.1, 7.6, ct), ('Air gap $B_g$ (average)', .65, .82, None, 6.2, '#bfe0c2'), ('Rotor teeth', 1.5, 1.8, 2.2, 5.2, crt), ('Rotor yoke', 1.2, 1.2, 1.7, 3.9, cr)]
    ys = [9.75, 8.2, 6.65, 5.1, 3.55]; b.spines[['top', 'right', 'left']].set_visible(False); b.set_yticks([]); b.set_ylim(2.6, 10.6); b.set_xlim(-1.76, 2.6); b.set_xticks([0, .5, 1, 1.5, 2]); b.spines['bottom'].set_bounds(0, 2.5); b.set_xlabel('Flux density (T)', x=.7)
    for v in (.5, 1, 1.5, 2): b.plot([v, v], [2.6, 10.2], color=SOFT, lw=1.4, zorder=0)
    for (name, lo, hi, mx, yr, c), y in zip(rows, ys):
        b.text(-.03, y + .28, name, ha='right', va='center', fontsize=19, weight='bold'); b.text(-.03, y - .3, (f'{lo} to {hi} T' if hi > lo else f'{lo} T'), ha='right', va='center', fontsize=17)
        b.add_patch(Rectangle((lo if hi > lo else lo - .02, y - .3), max(hi - lo, .04), .6, fc=c if name[0] != 'A' else GREEN, ec=INK, lw=1.4))
        if mx: b.plot([hi, mx], [y, y], color=RED, lw=2, ls=(0, (3, 3))); b.plot([mx, mx], [y - .36, y + .36], color=RED, lw=4); b.text(mx + .05, y, f'max. {mx}', color=RED, va='center', fontsize=16)
        an = np.radians(23.6 if 'teeth' in name else 29); xs = yr * np.sin(an); ye = yr * np.cos(an); b.add_artist(ConnectionPatch((xs, ye), (-1.7 if name[0] == 'A' else -1.02, y + .28), ax.transData, b.transData, color=GREY, lw=1.3)); ax.plot([xs], [ye], 'o', ms=6, color=INK)
    return f

@fig('EE462/C7_tangential_stress')
def tangential_stress():
    """minimum, average and maximum of the tangential stress; the loadings beside it"""
    R = [('Asynchronous machine', 'totally enclosed', '30–65', '0.7–0.9', 12, 21.5, 33, BLUE, r'$\cos\varphi=0.8$'), ('DC machine', '', '25–65', '0.6–1.1', 12, 29, 47.5, BLUE, r'$\alpha_{DC}=2/3$'),
         ('Synchronous machine', 'salient poles or PMSM', '35–65', '0.85–1.05', 21, 33.5, 48, BLUE, r'$\cos\varphi=1$'), ('Turbogenerator', 'air', '30–80', '0.8–1.05', 17, 36, 59.5, PURPLE, r'$\cos\varphi=1$'),
         ('Turbogenerator', 'hydrogen', '90–110', '0.8–1.05', 51, 65.5, 81.5, PURPLE, r'$\cos\varphi=1$'), ('Turbogenerator', 'direct water cooling', '150–200', '0.8–1.05', 85, 114.5, 148.5, PURPLE, r'$\cos\varphi=1$')]
    f, ax = plt.subplots(figsize=(15, 6.8)); ax.spines[['top', 'right', 'left']].set_visible(False); ax.set_yticks([]); ax.set_xlim(-136, 176); ax.set_ylim(-.6, 6.35); ax.set_xticks([0, 25, 50, 75, 100, 125, 150]); ax.spines['bottom'].set_bounds(0, 160)
    for v in range(25, 151, 25): ax.plot([v, v], [-.6, 5.6], color=SOFT, lw=1.4, zorder=0)
    ax.set_xlabel(r'Tangential stress $\sigma_{Ftan}$ (kPa)', x=.68)
    for x, t in ((-50, r'$A$ (kA/m, rms)'), (-17, r'$\hat B_{\delta 1}$ (T)')): ax.text(x, 6.0, t, ha='center', fontsize=17, weight='bold')
    for k, (n, s, A, B, lo, av, hi, c, pf) in enumerate(R):
        y = 5 - k; ax.text(-134, y + (.17 if s else 0), n, va='center', fontsize=19, weight='bold')
        if s: ax.text(-134, y - .22, s, va='center', fontsize=16, color=GREY)
        ax.text(-50, y, A, ha='center', va='center', fontsize=18); ax.text(-17, y, B, ha='center', va='center', fontsize=18)
        ax.add_patch(Rectangle((lo, y - .24), hi - lo, .48, fc=c, alpha=.28, ec='none')); ax.plot([lo, hi], [y, y], color=c, lw=3)
        for v in (lo, hi): ax.plot([v, v], [y - .24, y + .24], color=c, lw=3)
        ax.plot([av], [y], 'o', ms=13, color=c, mec='white', mew=2); ax.text(av, y + .36, f'{av:g}', ha='center', va='center', fontsize=17, weight='bold', color=c); ax.text(hi + 3, y, pf, va='center', fontsize=16)
    ax.text(160, 5.95, 'line: minimum to maximum,  dot: average', ha='right', fontsize=16, color=GREY)
    return f

@fig('EE462/C7_same_torque')
def same_torque():
    """the same rotor at two speeds"""
    f, ax = canvas(9.2, 6.4, x=(0, 11.6), y=(0, 8))
    for y, n, P, w in ((5.9, '1500 rpm', '4 kW', 1.75), (2.0, '3000 rpm', '8 kW', 3.5)):
        cylinder(ax, .5, 5.3, y, .26, z=1); cylinder(ax, 1.3, 4.1, y, 1.35, fc=STEEL); ax.add_patch(Rectangle((4.12, y - .26), 1.18, .52, fc=STEEL, ec='none', zorder=3)); ax.plot([4.1, 5.3], [y + .26] * 2, color=INK, lw=1.6, zorder=3.1); ax.plot([4.1, 5.3], [y - .26] * 2, color=INK, lw=1.6, zorder=3.1); ax.add_patch(Ellipse((5.3, y), .18, .52, fc=STEEL_TOP, ec=INK, lw=1.6, zorder=3.2))
        ax.text(2.45, y + .28, r'$\pi r^2L$', ha='center', va='center', fontsize=23, zorder=4, color=BLUE); ax.text(2.45, y - .5, '0.64 litre', ha='center', va='center', fontsize=18, zorder=4)
        ax.text(6.0, y + .95, n, fontsize=21, weight='bold', va='center', color=GREEN); ax.text(6.0, y + .3, r'$T$ = 25.5 N·m', fontsize=20, va='center', color=RED); ax.add_patch(Rectangle((6.0, y - .85), w, .62, fc=ORANGE, ec=INK, lw=1.4)); ax.text(6.15 + w, y - .55, r'$P$ = ' + P, fontsize=21, va='center', weight='bold', color=ORANGE)
    ax.text(5.8, 3.98, 'same rotor, same torque, twice the speed: twice the power', ha='center', va='center', fontsize=19)
    return f

@fig('EE462/C7_modulation_index')
def modulation_index():
    """carrier and reference with the four quantities of the two definitions"""
    f, ax = plot(10.4, 6.2, grid=False); ax.axis('off'); t = np.linspace(0, 1, 6001); tri = 2 / np.pi * np.arcsin(np.sin(2 * np.pi * 9 * t)); ma = .75
    ax.plot(t, tri, color=GREY, lw=2); ax.plot(t, ma * np.sin(2 * np.pi * t), color=BLUE, lw=3.6); ax.annotate('', (1.04, 0), (0, 0), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.4, mutation_scale=16)); ax.text(1.05, -.1, '$t$', fontsize=21)
    v = dict(arrowstyle='<|-|>', lw=2.2, mutation_scale=16, shrinkA=0, shrinkB=0)
    ax.plot([-.165, 1 / 36], [1, 1], color=GREY, lw=1.2, ls=(0, (4, 4))); ax.annotate('', (-.15, 1), (-.15, 0), arrowprops=dict(color=GREY, **v)); ax.text(-.165, .5, r'$\hat V_{cr}$', ha='right', va='center', fontsize=26, color='#555')
    ax.plot([-.045, .25], [ma, ma], color=BLUE, lw=1.2, ls=(0, (4, 4))); ax.annotate('', (-.03, ma), (-.03, 0), arrowprops=dict(color=BLUE, **v)); ax.text(-.038, .36, r'$\hat V_m$', ha='right', va='center', fontsize=26, color=BLUE); ax.plot([-.17, 0], [0, 0], color=GREY, lw=1.2)
    dim(ax, 0, 1, -1.3, r'$1/f_m$', color=BLUE); dim(ax, 13 / 36, 17 / 36, 1.12, r'$1/f_{cr}$', color='#555')
    for x, a, b in ((0, -1.4, 0), (1, -1.4, 0), (13 / 36, 1, 1.2), (17 / 36, 1, 1.2)): ax.plot([x, x], [a, b], color=GREY, lw=1.1, ls=(0, (4, 4)))
    ax.text(.80, 1.17, 'carrier', color='#555', fontsize=21, ha='center'); ax.text(1.02, -.42, 'reference', color=BLUE, fontsize=21, ha='left', va='center'); ax.plot([1.015, .945], [-.42, -.27], color=BLUE, lw=1.2)
    ax.text(.5, -1.72, r'here: $m_a=0.75$ and $m_f=9$ carrier periods in one period of the reference', ha='center', fontsize=20); ax.set_xlim(-.27, 1.16); ax.set_ylim(-1.85, 1.42)
    return f

@fig('EE462/C7_wye_delta')
def wye_delta():
    """230 V windings on a 400 V inverter, in wye and in delta"""
    f, axs = plt.subplots(1, 3, figsize=(15.5, 5.2), gridspec_kw=dict(width_ratios=[4, 4, 5.4], wspace=.08)); a, b, c = axs
    def wind(ax, p, q, col, n=5):
        p, q = np.array(p, float), np.array(q, float); L = np.hypot(*(q - p)); u = (q - p) / L; m = np.array([-u[1], u[0]]); s = np.linspace(0, 1, 121); z = min(.62 * L, 1.7); x0 = (L - z) / 2
        P = np.array([p, *[p + u * (x0 + z * k) + m * .2 * abs(np.sin(k * n * np.pi)) for k in s], q]); ax.plot(P[:, 0], P[:, 1], color=col, lw=3)
    T = [np.array([0, 2.0]), np.array([1.85, -1.1]), np.array([-1.85, -1.1])]
    for ax in (a, b): ax.set_aspect('equal'); ax.axis('off'); ax.set_xlim(-3.1, 3.1); ax.set_ylim(-2.7, 3.35)
    for k in range(3): wind(a, (0, 0), T[k], PHASE[k]); wind(b, T[(k + 1) % 3], T[k], PHASE[k])
    a.plot([0], [0], 'o', color=INK, ms=8)
    for ax in (a, b):
        for k, n in enumerate('abc'): ax.plot(*T[k], 'o', ms=9, mfc='white', mec=INK, mew=2); ax.text(*(T[k] * 1.2 + (0, .05)), f'${n}$', ha='center', va='center', fontsize=22, color=PHASE[k])
    a.set_title('Wye: 230 V per winding', fontsize=20, weight='bold'); b.set_title('Delta: 400 V per winding', fontsize=20, weight='bold')
    for d in (90, -30, 210): r = np.radians(d + 24); a.annotate('', (1.25 * np.cos(r), 1.25 * np.sin(r)), (.35 * np.cos(r), .35 * np.sin(r)), arrowprops=dict(arrowstyle='-|>', color=PURPLE, lw=2.4, mutation_scale=18))
    a.text(0, -2.2, '3rd harmonics: equal in all phases,\nno way out of the star point', ha='center', va='center', fontsize=17, color=PURPLE)
    w = np.radians(np.linspace(200, -110, 80)); b.plot(.52 * np.cos(w), -.1 + .52 * np.sin(w), color=PURPLE, lw=2.6); b.annotate('', (.52 * np.cos(w[-1]), -.1 + .52 * np.sin(w[-1])), (.52 * np.cos(w[-5]), -.1 + .52 * np.sin(w[-5])), arrowprops=dict(arrowstyle='-|>', color=PURPLE, lw=2.6, mutation_scale=20)); b.text(0, -.1, r'$3f$', ha='center', va='center', color=PURPLE, fontsize=19)
    b.text(0, -2.2, '3rd harmonics find a closed ring,\ncirculating current and loss', ha='center', va='center', fontsize=17, color=PURPLE)
    c.spines[['top', 'right']].set_visible(False); c.set_xlim(0, 128); c.set_ylim(0, 470); c.set_xticks([0, 50, 87]); c.set_xticklabels(['0', '50 Hz', '87 Hz']); c.set_yticks([0, 230, 400]); c.set_yticklabels(['0', '230 V', '400 V']); c.set_title('Voltage of one winding', fontsize=20, weight='bold')
    c.plot([0, 87, 125], [0, 400, 400], color=BLUE, lw=3.4); c.plot([0, 50, 125], [0, 230, 230], color=RED, lw=3.4)
    for x, y in ((50, 230), (87, 400)): c.plot([x, x], [0, y], color=GREY, lw=1.3, ls=(0, (4, 4))); c.plot([0, x], [y, y], color=GREY, lw=1.3, ls=(0, (4, 4))); c.plot([x], [y], 'o', color=INK, ms=9, zorder=5)
    c.text(106, 425, 'delta', color=BLUE, ha='center', fontsize=20, weight='bold'); c.text(106, 252, 'wye', color=RED, ha='center', fontsize=20, weight='bold'); c.text(90, 95, 'full flux\nup to ' + r'$\sqrt{3}\cdot50$ Hz', fontsize=18, va='center', color=BLUE)
    return f

@fig('EE462/C7_two_sensors')
def two_sensors():
    """three wires to the motor, two current sensors, the third current is calculated"""
    f, (ax, b) = plt.subplots(2, 1, figsize=(9.6, 7), gridspec_kw=dict(height_ratios=[4, 5], hspace=.05)); ax.set_aspect('equal'); ax.axis('off'); ax.set_xlim(0, 10); ax.set_ylim(0, 3.9)
    box(ax, .1, .5, 2.1, 2.8, 'Inverter', fontsize=20, fill=SOFT)
    for y, c, n in zip((2.75, 1.9, 1.05), PHASE, 'abc'):
        ax.plot([2.2, 7.45], [y, y], color=c, lw=3.2); vec(ax, (5.6, y), (6.3, y), color=c); ax.text(6.0, y + .32, f'$I_{n}$', color=c, fontsize=21, ha='center')
    for y, c in ((2.75, RED), (1.9, ORANGE)): ax.add_patch(Ellipse((3.7, y), .34, .66, fc='none', ec=INK, lw=4, zorder=4)); ax.plot([3.7, 4.4], [y, y], color=c, lw=3.2, zorder=5)
    ax.text(3.7, 3.45, 'two current sensors', ha='center', fontsize=18); ax.text(4.5, .62, 'no sensor needed', ha='center', fontsize=18, color=BLUE); ax.add_patch(Circle((8.5, 1.9), 1.32, fc=STEEL, ec=INK, lw=2)); ax.text(8.5, 1.9, 'Motor', ha='center', va='center', fontsize=21)
    t = np.linspace(0, 1.5, 700); i = [np.cos(2 * np.pi * t - k * 2 * np.pi / 3) for k in range(3)]; b.axis('off')
    for k in range(3): b.plot(t, i[k], color=PHASE[k], lw=3, ls='-' if k < 2 else (0, (5, 3)))
    b.annotate('', (1.58, 0), (0, 0), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.4, mutation_scale=16)); b.text(1.57, -.2, r'$\omega t$', fontsize=20, ha='center'); x = .30; b.plot([x, x], [-1.1, 1.1], color=GREY, lw=1.4, ls=(0, (4, 4)))
    for k in range(3): v = np.cos(2 * np.pi * x - k * 2 * np.pi / 3); b.plot([x], [v], 'o', ms=11, color=PHASE[k], mec='white', mew=2, zorder=5); b.text(x + .03, v + (.16, .1, -.1)[k], f'{10 * v:.1f} A'.replace('-', '−'), color=PHASE[k], fontsize=18, weight='bold', va='center', bbox=dict(fc='white', ec='none', pad=2), zorder=6)
    b.text(.8, -1.42, r'$I_c=-(I_a+I_b)$', color=BLUE, fontsize=24, ha='center', va='center'); b.set_xlim(-.05, 1.62); b.set_ylim(-1.62, 1.15)
    return f

@fig('EE462/C7_draw_here')
def draw_here():
    """phase voltages and empty axes for the exercise, alpha = 0"""
    f, axs = plt.subplots(3, 1, figsize=(13, 7.2), gridspec_kw=dict(height_ratios=[4, 3.4, 2.4], hspace=.12)); x = np.linspace(-30, 390, 1000); lim = (-34, 412)
    for k, ax in enumerate(axs):
        ax.axis('off'); ax.set_xlim(-62, 418); y0, y1 = ((-1.12, 1.12), (0, 1.95), (-1.25, 1.25))[k]; ax.set_ylim(y0 - .02, y1 * 1.1)
        for v in range(-30, 391, 30): ax.plot([v, v], [y0, y1], color='#dcdcdc', lw=1.4 if v % 60 else 1.8, zorder=0)
        ax.annotate('', (408, 0), (-34, 0), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.5, mutation_scale=16)); ax.annotate('', (-30, y1 * 1.1), (-30, y0), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.5, mutation_scale=16)); ax.text(411, 0, r'$\omega t$', va='center', fontsize=20)
    for k in range(3): v = lambda q: np.sin(np.radians(q + 30 - 120 * k)); axs[0].plot(x, v(x), color=PHASE[k], lw=2.6); axs[0].text(60 + 120 * k, 1.14, f'$v_{{{"abc"[k]}n}}$', color=PHASE[k], fontsize=22, ha='center', va='bottom')
    axs[0].text(-36, .55, r'$v_{Pn}$', ha='right', va='center', fontsize=23); axs[0].text(-36, -.55, r'$v_{Nn}$', ha='right', va='center', fontsize=23)
    for v in (1, np.sqrt(3)): axs[1].plot([-34, 394], [v, v], color='#dcdcdc', lw=1.4, zorder=0)
    axs[1].text(-36, 1.0, r'$v_d$', ha='right', va='center', fontsize=24, color=PURPLE); axs[1].text(397, np.sqrt(3), r'$\sqrt{2}V_{l-l}$', va='center', fontsize=18)
    for v in (1, -1): axs[2].plot([-34, 394], [v, v], color='#dcdcdc', lw=1.4, zorder=0); axs[2].text(397, v, r'$+I_d$' if v > 0 else r'$-I_d$', va='center', fontsize=18)
    axs[2].text(-36, .45, r'$i_a$', ha='right', va='center', fontsize=24, color=RED)
    for v in range(0, 361, 60): axs[2].text(v, -1.33, f'{v}°', ha='center', va='top', fontsize=17)
    return f

from kit import *
from matplotlib.patches import Ellipse
# EE462/01: introduction
def _bars(ax): ax.spines[['top', 'right', 'bottom']].set_visible(False); ax.set_xticks([]); ax.tick_params(length=0)

@fig('EE462/B05_turkey_power')
def turkey_power():
    """installed, highest and average power"""
    f, a = plt.subplots(figsize=(8.2, 5)); _bars(a); av = 326e3 / 8760; it = (('Installed', 114, BLUE, '114 GW'), ('Highest demand', 55, RED, '55 GW'), ('Average demand', av, GREEN, f'{av:.0f} GW = 326 TWh / 8760 h'))
    for k, (n, y, c, s) in enumerate(it): a.barh(k, y, color=c, height=.6); a.text(y + 2 if k else y - 2, k, s, va='center', ha='left' if k else 'right', color=INK if k else 'white', fontsize=20)
    a.set_yticks(range(3)); a.set_yticklabels([q[0] for q in it], fontsize=19); a.invert_yaxis(); a.set_xlim(0, 118); return f

@fig('EE462/B05_sources_share')
def sources_share():
    """generation shares of the slides, by the way they are connected to the grid"""
    f, a = plt.subplots(figsize=(8.4, 5.8)); _bars(a); it = (('Coal', 36, BLUE), ('Natural gas', 22, BLUE), ('Hydro', 20, BLUE), ('Wind', 10, ORANGE), ('Solar', 6, ORANGE), ('Other', 6, LIGHT))
    for k, (n, y, c) in enumerate(it): a.barh(k, y, color=c, height=.66); a.text(y + .6, k, f'{y} %', va='center', fontsize=19)
    a.set_yticks(range(6)); a.set_yticklabels([q[0] for q in it], fontsize=19); a.invert_yaxis(); a.set_xlim(0, 44)
    a.text(43, 1.75, 'generator turns with\nthe grid: 78 %', color=BLUE, ha='right', va='center', fontsize=20); a.text(43, 3.6, 'through a power\nconverter: 16 %', color=ORANGE, ha='right', va='center', fontsize=20); return f

@fig('EE462/B05_motor_cost')
def motor_cost():
    """price and ten years of electricity of a 15 kW motor"""
    P, h, c = 15, 6000, .10; f, a = plt.subplots(figsize=(8.2, 5.2)); _bars(a); e = [P / n * h * c * 10 / 1e3 for n in (.90, .92)]; print('10 years kEUR', e, 'yearly kWh diff', P * h * (1 / .9 - 1 / .92))
    for k, (n, y, col, s) in enumerate((('Price of the motor', 1, GREY, 'about 1000 €'), ('Electricity, 90 %', e[0], RED, f'{1e3*e[0]:,.0f} €'.replace(',', ' ')), ('Electricity, 92 %', e[1], BLUE, '98 000 €'))): a.barh(k, y, color=col, height=.6); a.text(y + 1.5 if not k else y - 2, k, s, va='center', ha='left' if not k else 'right', color=INK if not k else 'white', fontsize=20)
    a.set_yticks(range(3)); a.set_yticklabels(['Price of the motor', 'Electricity, 90 %', 'Electricity, 92 %'], fontsize=19); a.invert_yaxis(); a.set_xlim(0, 102); return f

@fig('EE462/B05_circuits')
def circuits():
    """the electric and the magnetic circuit side by side"""
    f, ax = canvas(9, 10, (0, 12), (0, 13.6)); D = (1.0, .7)
    solid(ax, [(1.8, 7.4), (8.2, 7.4), (8.2, 9.5), (6.8, 9.5), (6.8, 8.7), (3.2, 8.7), (3.2, 11.5), (6.8, 11.5), (6.8, 10.1), (8.2, 10.1), (8.2, 12.8), (1.8, 12.8)], depth=D); coil3d(ax, 1.8, 1.4, 8.9, 11.3, turns=6, depth=D)
    c = BLUE; ax.plot([2.5, 7.5, 7.5], [12.15, 12.15, 10.2], color=c, ls=(0, (6, 4)), lw=2.4, zorder=2.15); ax.annotate('', (7.5, 9.55), (7.5, 10.15), arrowprops=dict(arrowstyle='-|>', color=c, lw=2.2, mutation_scale=16, shrinkA=0, shrinkB=0), zorder=5); ax.plot([7.5, 7.5, 2.5, 2.5], [9.45, 8.05, 8.05, 12.15], color=c, ls=(0, (6, 4)), lw=2.4, zorder=2.15)
    ax.text(5, 12.45, '$\\Phi$', color=c, ha='center', va='center', zorder=6, fontsize=24); ax.text(.3, 11.5, '$I$', color=RED, ha='center', va='center', fontsize=22); ax.text(.45, 10.1, '$N$', color=ORANGE, ha='center', va='center', fontsize=22); ax.text(9.5, 9.8, 'air gap', ha='left', va='center', fontsize=20)
    def loop(x, src, r, flow, col, scol):
        w = 3.0; y0, y1 = 1.2, 5.4; ax.plot([x, x, x + w, x + w], [3.9, y1, y1, 4.3], color=INK, lw=2.2); ax.plot([x, x, x + w, x + w], [2.7, y0, y0, 2.3], color=INK, lw=2.2); ax.add_patch(Circle((x, 3.3), .6, fc='white', ec=INK, lw=2.2)); ax.text(x, 3.55, '+', ha='center', va='center'); ax.text(x, 3.0, '−', ha='center', va='center'); ax.text(x - .85, 3.3, src, color=scol, ha='right', va='center', fontsize=22)
        z = np.linspace(4.3, 2.3, 8); s = np.array([0, .28, -.28, .28, -.28, .28, -.28, 0]); ax.plot(x + w + s, z, color=INK, lw=2.2, solid_joinstyle='miter'); ax.text(x + w + .55, 3.3, r, ha='left', va='center', fontsize=22); ax.annotate('', (x + 2.5, y1), (x + 1.2, y1), arrowprops=dict(arrowstyle='-|>', color=col, lw=2.6, mutation_scale=20, shrinkA=0, shrinkB=0)); ax.text(x + 1.8, y1 + .5, flow, color=col, ha='center', va='center', fontsize=22)
    loop(1.3, '$V$', '$R$', '$I$', RED, BLUE); loop(7.9, '$NI$', '$\\mathcal{R}$', '$\\Phi$', BLUE, RED); ax.text(2.8, .4, 'electric', ha='center', va='center', fontweight='bold', fontsize=20); ax.text(9.4, .4, 'magnetic', ha='center', va='center', fontweight='bold', fontsize=20); ax.set_xlim(-.1, 12); return f

@fig('EE462/B05_power_conversion')
def power_conversion():
    """electrical port and mechanical port of a machine"""
    f, ax = canvas(10, 5.6, (0, 15), (0, 8.4)); y = 4.2; cylinder(ax, 8.2, 11.4, y, .38, z=1.5, fc='#e7e9ed'); solid(ax, [(4, y - 1.8), (8, y - 1.8), (8, y + 1.8), (4, y + 1.8)], depth=(.7, .5)); ax.text(6, y, 'Ideal\nmachine', ha='center', va='center', fontsize=20, zorder=5); cylinder(ax, 11.2, 12, y, 2.1, z=3)
    for s in (-1, 1): ax.plot([1.2, 4], [y + s * 1.1] * 2, color=INK, lw=2.4, zorder=1); ax.add_patch(Circle((1.2, y + s * 1.1), .13, fc='white', ec=INK, lw=2, zorder=4))
    ax.annotate('', (3.4, y + 1.1), (2, y + 1.1), arrowprops=dict(arrowstyle='-|>', color=RED, lw=2.6, mutation_scale=20)); ax.text(2.6, y + 1.65, '$I$', color=RED, ha='center', fontsize=23, va='center'); ax.text(1.2, y + .65, '+', color=BLUE, ha='center', va='center'); ax.text(1.2, y - .65, '−', color=BLUE, ha='center', va='center'); ax.text(1.2, y, '$V$', color=BLUE, ha='center', va='center', fontsize=23)
    ax.annotate('', (12, y + 2.1), (12, y), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.6, mutation_scale=14, shrinkA=0, shrinkB=0), zorder=6); ax.text(12.3, y + 1.05, '$r$', ha='left', va='center', fontsize=22, zorder=6); ax.annotate('', (14.3, y + 2.1), (12, y + 2.1), arrowprops=dict(arrowstyle='-|>', color=RED, lw=2.8, mutation_scale=20, shrinkA=0, shrinkB=0), zorder=6); ax.text(13.4, y + 2.6, '$F,\\; v$', color=RED, ha='center', va='center', fontsize=23)
    ax.text(13.2, y - .7, '$T,\\; \\omega$', color=RED, ha='left', va='center', fontsize=23); ax.text(2.6, .7, '$P = V I$', color=ORANGE, ha='center', va='center', fontsize=24); ax.text(12, .7, '$P = T\\,\\omega$', color=ORANGE, ha='center', va='center', fontsize=24); ax.annotate('', (9.7, .7), (4.8, .7), arrowprops=dict(arrowstyle='-|>', color=ORANGE, lw=3, mutation_scale=24)); return f

@fig('EE462/B05_rotor_stress')
def rotor_stress():
    """force on a strip of the rotor surface"""
    f, ax = canvas(9, 7.4, (0, 12), (0, 9.8)); x0, x1, y, r, q = 2, 9, 4.6, 2.9, .35; cylinder(ax, .4, 2.2, y, .5, z=1); cylinder(ax, x0, x1, y, r); cylinder(ax, x1, x1 + 1.7, y, .5, z=3)
    a = np.radians([20, 48]); e = lambda t, x: (x + r * q * np.cos(t) * (-1), y + r * np.sin(t))   # front (left, visible) side of the surface
    p = [(x0 - r * q * np.cos(t), y + r * np.sin(t)) for t in np.linspace(a[0], a[1], 12)]; w = [(u + (x1 - x0), v) for u, v in p[::-1]]
    ys = y + r * np.sin(a); ax.add_patch(Polygon(p + w, fc=ORANGE, alpha=.55, ec=ORANGE, lw=2, zorder=2.25))
    for u in np.linspace(x0 + .2, x1 - 1.6, 5): ax.annotate('', (u, ys[0] - 1.15), (u, ys.mean()), arrowprops=dict(arrowstyle='-|>', color=RED, lw=2.4, mutation_scale=18, shrinkA=0, shrinkB=0), zorder=5)
    ax.text(4.8, ys[0] - 1.75, '$F = \\bar{B}\\,\\bar{A}\\,w\\,L$', color=RED, ha='center', va='center', fontsize=23, zorder=6); ax.annotate('', (x0 - .55 - .7, ys[1]), (x0 - .55 - .7, ys[0]), arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=1.4, mutation_scale=12, shrinkA=0, shrinkB=0)); ax.text(.5, ys.mean(), '$w$', ha='right', va='center', fontsize=22)
    [ax.plot([.6, x0 - .6], [k, k], color=GREY, lw=1, ls=(0, (4, 3)), zorder=6) for k in ys]
    ax.annotate('', (x1, y + r + .75), (x0, y + r + .75), arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=1.4, mutation_scale=12, shrinkA=0, shrinkB=0)); ax.text(5.5, y + r + 1.2, '$L$', ha='center', va='center', fontsize=22); [ax.plot([k, k], [y + r, y + r + .95], color=GREY, lw=1) for k in (x0, x1)]
    ax.annotate('', (x1, y + r), (x1, y + .5), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.6, mutation_scale=14, shrinkA=0, shrinkB=0), zorder=6); ax.text(x1 + .22, y + 1.6, '$r$', ha='left', va='center', fontsize=22, zorder=6); ax.text(5.5, .7, 'current $\\bar{A}\\,w$ in the strip, field $\\bar{B}$ into the surface', ha='center', va='center', fontsize=18, color=INK); ax.set_xlim(-.1, 11.4); return f

@fig('EE462/B05_power_density')
def power_density():
    """power per rotor volume against speed for three cooling methods"""
    f, a = plot(8.2, 6, 'Speed (rpm)', 'Power per rotor volume (kW/litre)'); n = np.logspace(np.log10(10), np.log10(30000), 100)
    for s, c in ((20e3, BLUE), (60e3, ORANGE)):
        a.loglog(n, 2 * s * 2 * np.pi * n / 60 / 1e6, color=c)
    a.text(40, 2.6, '$\\bar{B}\\bar{A}$ = 60 kPa\nliquid cooling', color=ORANGE, ha='center', va='bottom'); a.text(700, .72, '20 kPa\nfan', color=BLUE, ha='left', va='center')
    for x, s, t, dx, dy, ha in ((12, 20e3, 'wind turbine, 12 rpm', 1.6, .75, 'left'), (1500, 20e3, 'industrial motor, 1500 rpm', 1.25, .6, 'left'), (16000, 60e3, 'electric car, 16 000 rpm', .72, 1.15, 'right')): y = 2 * s * 2 * np.pi * x / 60 / 1e6; a.plot(x, y, 'o', color=INK, ms=9, zorder=5); print(t, y); a.text(x * dx, y * dy, t, ha=ha, va='center', fontsize=16)
    a.grid(True, which='major', color=SOFT); a.set_xlim(8, 60000); a.set_ylim(.02, 400); a.set_yticks([.1, 1, 10, 100]); a.set_yticklabels(['0.1', '1', '10', '100']); a.set_xticks([10, 100, 1000, 10000]); a.set_xticklabels(['10', '100', '1000', '10 000']); a.minorticks_off(); return f

@fig('EE462/B05_aspect')
def aspect():
    """two rotors with the same D2L, to scale"""
    f, ax = canvas(9, 7.6, (0, 12), (0, 10.4)); k = 1 / 40.; D1, L1, D2, L2 = 60, 320, 120, 80; assert D1**2 * L1 == D2**2 * L2
    y = 8.3; x = 1.6; cylinder(ax, x - 1, x, y, .3, z=1); cylinder(ax, x, x + L1 * k, y, D1 * k / 2, z=2); cylinder(ax, x + L1 * k, x + L1 * k + 1, y, .3, z=3); ax.text(x + L1 * k / 2, y, '60 × 320 mm', ha='center', va='center', zorder=6, fontsize=18); ax.text(5.6, y - 1.45, '$J$ = 1, fast', color=RED, ha='center', va='center', fontsize=21)
    y = 3.9; x = 4.4; cylinder(ax, x - 1, x, y, .3, z=1); cylinder(ax, x, x + L2 * k, y, D2 * k / 2, z=2); cylinder(ax, x + L2 * k, x + L2 * k + 1.3, y, .3, z=3); ax.text(x + .55, y, '120 ×\n80 mm', ha='center', va='center', zorder=6, fontsize=18); ax.text(5.6, y - 2.35, '$J$ = 4, slow', color=RED, ha='center', va='center', fontsize=21); ax.text(5.6, .4, 'same volume, same torque', ha='center', va='center', fontsize=19); ax.set_xlim(.3, 11); return f

@fig('EE462/B05_sizing')
def sizing():
    """rotor of a 4 kW motor at two speeds, to scale, D = L, 20 kPa"""
    f, ax = canvas(9, 6.4, (0, 12), (0, 8.6)); k = 1 / 48.; xs = (2.0, 6.2)
    for x, n in zip(xs, (1500, 150)):
        T = 4000 / (2 * np.pi * n / 60); V = T / 2 / 20e3; D = (4 * V / np.pi)**(1 / 3); print(n, 'T', T, 'V l', V * 1e3, 'D mm', D * 1e3); w = D * 1e3 * k; y = 4.9
        cylinder(ax, x - .7, x, y, .13 * w, z=1); cylinder(ax, x, x + w, y, w / 2, z=2); cylinder(ax, x + w, x + w + .8, y, .13 * w, z=3); c = x + w / 2; ax.text(c, 1.9, f'{n} rpm\n{T:.0f} N·m', ha='center', va='center', color=RED, fontsize=20); ax.text(c, .6, f'{V*1e3:.2g} litre, $D$ = {D*1e3:.0f} mm', ha='center', va='center', fontsize=19)
    ax.text(6, 7.9, '4 kW, rotor to scale', ha='center', va='center', fontweight='bold', fontsize=20); return f

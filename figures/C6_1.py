"""EE362/14 and 16: operating modes with the machine cut along its shaft, plugging, cascade control"""
from B08_h import *
from matplotlib.patches import Wedge

def cut(ax, x, y, w=3.0, r=1.15, h=.85, gap=.2, left=.7, right=1.5, heat=False, z=2):
    """induction machine cut along the shaft, centre (x, y): stator core with winding, rotor with cage, shaft"""
    a, b = x - w / 2, x + w / 2; R = lambda x0, y0, x1, y1, c, k=0: ax.add_patch(Rectangle((min(x0, x1), min(y0, y1)), abs(x1 - x0), abs(y1 - y0), fc=c, ec=INK, lw=1.5, zorder=z + k)); cage = '#f08a4b' if heat else '#e2a87a'
    R(a - left, y - .2, b + right, y + .2, '#c3c9d2')
    for s in (-1, 1):
        y0 = y + s * (r + gap); y1 = y0 + s * h
        for q, k in ((a, -1), (b, 1)): ax.add_patch(FancyBboxPatch((min(q, q + k * .45), min(y0, y0 + s * .55 * h)), .45, .55 * h, boxstyle='round,pad=0,rounding_size=.15', fc=ORANGE, ec=INK, lw=1.4, zorder=z))
        R(a, y0, b, y1, STEEL, .1); R(a, y0, b, y0 + s * .42 * h, '#f3c48b', .2)
    R(a, y - r, b, y + r, '#e9edf3', .1)
    for s in (-1, 1): R(a - .2, y + s * r, b + .2, y + s * (r - .3), cage, .2)
    for q in (a - .2, b): R(q, y - r, q + .2, y + r, cage, .3)
    return a, b, y + r + gap + h, y - r - gap - h

@fig('EE362/C6_modes')
def modes():
    f, axs = plt.subplots(1, 3, figsize=(15, 6.0), gridspec_kw=dict(wspace=.02)); g = '#4f9a55'; b_ = '#3d67ad'
    for ax, (s, name, side, pag, psh, heat, ns) in zip(axs, ((.05, '$s=0.05$', 'Load', 1, 1, .05, 'slower than the field'), (-.05, '$s=-0.05$', 'Turbine', -1, -1, .05, 'faster than the field'), (2, '$s=2$', 'Inertia', 1, -1, 2, 'against the field'))):
        ax.set_xlim(-3.1, 4.9); ax.set_ylim(-5.3, 5.6); ax.set_aspect('equal'); ax.axis('off'); a, b, t, u = cut(ax, 0, 0, heat=s == 2); ax.add_patch(Rectangle((b + 1.5, -1.3), .6, 2.6, fc=STEEL, ec=INK, lw=1.5, zorder=2)); tx(ax, b + 1.8, -1.72, side)
        k = .8; tx(ax, 0, 5.15, 'Grid')
        warrow(ax, *(((0, 4.7), (0, .35)) if pag > 0 else ((0, .35), (0, 4.75))), w=k, fc=b_, ec=BLUE, z=6); tx(ax, 1.15, 3.7, '100 %', BLUE, ha='left', fontweight='bold', fontsize=20)
        warrow(ax, *(((.55, 0), (b + 1.45, 0)) if psh > 0 else ((b + 1.45, 0), (.62, 0))), w=k * abs(1 - s), fc=g, ec=GREEN, z=6); tx(ax, b + 1.4, 1.75, f'{100 * abs(1 - s):.0f} %', GREEN, fontweight='bold', fontsize=20)
        warrow(ax, (0, -.4), (0, -3.75), w=max(.1, heat * k), fc='#f0a45a', ec=ORANGE, z=5); tx(ax, 0 if heat > 1 else .35, -4.1 if heat > 1 else -3.4, f'heat {100 * heat:.0f} %', '#a85a00', ha='center' if heat > 1 else 'left', fontweight='bold', fontsize=20)
        tx(ax, .6, -4.95, name + ':  ' + ns, fontsize=20)
    return f

@fig('EE362/C6_plugging')
def plugging():
    f, ax = canvas(15, 5.9, (-1.1, 16.6), (-3.55, 3.45)); L = ((1.0, RED, 'R'), (0, ORANGE, 'Y'), (-1.0, BLUE, 'B'))
    for y, c, n in L: tx(ax, -.35, y, n, c, ha='right'); ax.plot(-.1, y, 'o', mfc='white', mec=c, ms=10, mew=2, zorder=5)
    cx = 5.0; wire(ax, (0, 1), (.8, 1), (1.9, 0), (cx - 2.35, 0), color=RED); wire(ax, (0, 0), (.8, 0), (1.9, 1), (cx - 2.1, 1), color=ORANGE); wire(ax, (0, -1), (cx - 2.1, -1), color=BLUE); tx(ax, 1.35, 2.3, 'two leads\ninterchanged'); ax.plot([1.35, 1.35], [1.62, .72], color=INK, lw=1.2)
    # cross-section: the field turns against the rotor
    ax.add_patch(Wedge((cx, 0), 2.3, 0, 360, width=.75, fc=STEEL, ec=INK, lw=1.6, zorder=3)); ax.add_patch(Circle((cx, 0), 1.42, fc='#e9edf3', ec=INK, lw=1.6, zorder=3))
    for k in range(18): t = np.radians(20 * k + 10); ax.add_patch(Circle((cx + 1.86 * np.cos(t), 1.86 * np.sin(t)), .2, fc=(RED, BLUE, ORANGE)[(k // 3) % 3], ec=INK, lw=1, zorder=4))
    for k in range(12): t = np.radians(30 * k + 15); ax.add_patch(Circle((cx + 1.18 * np.cos(t), 1.18 * np.sin(t)), .14, fc='#e2a87a', ec=INK, lw=1, zorder=4))
    def turn(r, t0, t1, c, lw): t = np.radians(np.linspace(t0, t1, 50)); ax.plot(cx + r * np.cos(t[:-4]), r * np.sin(t[:-4]), color=c, lw=lw, zorder=6); ax.annotate('', (cx + r * np.cos(t[-1]), r * np.sin(t[-1])), (cx + r * np.cos(t[-7]), r * np.sin(t[-7])), arrowprops=dict(arrowstyle='-|>', color=c, lw=lw, mutation_scale=24, shrinkA=0, shrinkB=0), zorder=6)
    turn(2.62, 125, 55, GREEN, 3.4); turn(.72, 20, 160, BLUE, 3.4); tx(ax, cx, 3.05, 'field, $-n_s$', GREEN); tx(ax, cx, .05, 'rotor, $n$', BLUE, zorder=7, fontsize=16)
    # power flow in the machine cut along the shaft
    x = 11.2; a, b, t, u = cut(ax, x, 0, w=3.0, r=.95, h=.7, right=1.9, heat=True); ax.add_patch(Rectangle((b + 1.9, -1.25), .7, 2.5, fc=STEEL, ec=INK, lw=1.5, zorder=2)); tx(ax, b + 2.25, -1.65, 'Inertia of\nthe load', va='top')
    warrow(ax, (x, 3.1), (x, .32), w=.85, fc='#3d67ad', ec=BLUE, z=6); tx(ax, x + .75, 2.65, '$P_{ag}$ from the grid', BLUE, ha='left'); warrow(ax, (b + 1.85, 0), (x + .55, 0), w=.85, fc='#4f9a55', ec=GREEN, z=6); tx(ax, b + 1.15, .85, '$P_m$', GREEN); warrow(ax, (x, -.35), (x, -2.75), w=1.3, fc='#f0a45a', ec=ORANGE, z=5); tx(ax, x, -3.2, 'both powers become heat in the rotor', '#a85a00'); return f

@fig('EE362/C6_closed_loop')
def closed_loop():
    f, ax = canvas(15.2, 6.7, (-.1, 19.2), (-.9, 7.4)); ax.add_patch(Rectangle((.05, .45), 12.3, 5.6, fc='#eef5fc', ec=BLUE, lw=1.4)); tx(ax, 6.1, 6.4, 'Control system', BLUE, fontweight='bold', fontsize=20); y = 4.2; X = (1.6, 5.6, 9.5); W = 2.0
    wire(ax, (.25, y), (1.36, y), head=True)
    for x, n, c in zip(X, ('Position\ncontroller', 'Speed\ncontroller', 'Current\ncontroller'), ('Position\ncommand', 'Speed\ncommand', 'Current\ncommand')):
        summ(ax, x, y, .24); wire(ax, (x + .24, y), (x + .75, y), head=True); box(ax, x + .75, y - .7, W, 1.4, n, fontsize=18); tx(ax, max(x - .35, 1.0), y + .98, c); tx(ax, x - .42, y - .33, '+'); tx(ax, x + .28, y - .55, '\u2212')
    for i in (0, 1): wire(ax, (X[i] + .75 + W, y), (X[i + 1] - .24, y), head=True)
    m = 15.9; wire(ax, (X[2] + .75 + W, y), (m - 1.05, y), head=True); tx(ax, 13.6, y + .8, 'Voltage\ncommand'); box(ax, m - 1.05, y - .7, 2.1, 1.4, 'Converter', fontsize=18); src(ax, m, 6.55, .55); tx(ax, m + .8, 6.55, 'Power source', ha='left')
    for q, c in zip((-.3, 0, .3), PHASE): wire(ax, (m + q, y - .7), (m + q, 1.55), color=c); wire(ax, (m + q, 6.0), (m + q, y + .7), color=c)
    p = machine(ax, m - .65, .85, 1.0); ax.plot(m - .3, 2.75, 'o', color=RED, ms=11, zorder=6); wire(ax, (m - .3, 2.75), (X[2], 2.75), (X[2], y - .24), color=RED, head=True); tx(ax, 11.3, 3.02, 'Current', RED); tx(ax, m + .5, 2.75, 'Current sensor', ha='left')
    wire(ax, (m - 1.45, 1.17), (m - 1.45, 1.95), (X[1], 1.95), (X[1], y - .24), color=BLUE, head=True); tx(ax, 11.3, 2.22, 'Speed', BLUE); wire(ax, (m - 1.6, .85), (X[0], .85), (X[0], y - .24), color=GREEN, head=True); tx(ax, 11.3, 1.12, 'Position', GREEN)
    tx(ax, m - 1.95, .0, 'Position\nsensor', va='center'); tx(ax, m, -.35, 'Motor'); tx(ax, m + 2.0, -.2, 'Load'); return f

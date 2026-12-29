"""EE463/02: the fields that meet in one motor drive, and the converters of an electric car seen from above."""
from kit import *
from matplotlib.patches import FancyBboxPatch, Ellipse, Arc

def tx(ax, x, y, s, c=INK, fs=17, **q): return ax.text(x, y, s, color=c, fontsize=fs, ha=q.pop('ha', 'center'), va=q.pop('va', 'center'), **q)
def rb(ax, x, y, w, h, fc='white', ec=INK, lw=1.8, r=.12, z=3, **q): ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f'round,pad=0,rounding_size={r}', fc=fc, ec=ec, lw=lw, zorder=z, **q))
def igbt(ax, x, y, s=.32, c=INK, lw=2):
    """transistor with its freewheeling diode, height 5.4 s, centred at x, y"""
    L = lambda *p: wire(ax, *[(x + a * s, y + b * s) for a, b in p], color=c, lw=lw)
    L((0, 2.7), (0, 1), (-1, .35)); L((-1, -.35), (0, -1), (0, -2.7)); L((-1, .9), (-1, -.9)); L((-1.4, .8), (-1.4, -.8)); L((-1.4, 0), (-2.2, 0)); ax.add_patch(Polygon([(x - .05 * s, y - .97 * s), (x - .62 * s, y - .87 * s), (x - .32 * s, y - .42 * s)], fc=c, ec=c))
    L((0, 1.7), (1.2, 1.7), (1.2, -1.7), (0, -1.7)); ax.add_patch(Polygon([(x + .7 * s, y - .4 * s), (x + 1.7 * s, y - .4 * s), (x + 1.2 * s, y + .4 * s)], fc='white', ec=c, lw=lw * .8, zorder=4)); L((.7, .42), (1.7, .42))

@fig('EE463/C8_fields')
def fields():
    f, ax = canvas(16, 7.9, (0, 32), (0, 15.8)); F = lambda x, y, s, c=INK, **q: tx(ax, x, y, s, c, 21, fontweight='bold', **q)
    yp = [4.9, 4.2, 3.5]                                                    # three phase wires
    # grid: transmission tower
    X, b = 2.2, 1.2
    for p in ([(X - 1.1, b), (X - .35, 6.2), (X, 9.0), (X + .35, 6.2), (X + 1.1, b)], [(X - 1.9, 6.2), (X + 1.9, 6.2)], [(X - 1.5, 7.5), (X + 1.5, 7.5)], [(X - 1.9, 6.2), (X, 6.9), (X + 1.9, 6.2)], [(X - 1.5, 7.5), (X, 8.2), (X + 1.5, 7.5)], [(X - .95, 2.2), (X + .7, 3.9), (X - .52, 5.0), (X + .35, 6.2)], [(X + .95, 2.2), (X - .7, 3.9), (X + .52, 5.0), (X - .35, 6.2)]): wire(ax, *p, color='#5b6472', lw=2.4)
    for k, (x, y) in enumerate(((X + 1.5, 7.5), (X + 1.9, 6.2), (X - 1.9, 6.2))): ax.plot([x, x], [y, y - .45], color='#8a5a2b', lw=6, solid_capstyle='butt', zorder=4)
    for k, (x, y) in enumerate(((X + 1.5, 7.05), (X + 1.9, 5.75))): wire(ax, (x, y), (5.1, yp[k]), (6.2, yp[k]), color=PHASE[k], lw=2.6)
    q = np.linspace(0, 1, 40); ax.plot(X - 1.9 + q * 4.8, 5.75 + (3.5 - 5.75) * q - 1.0 * q * (1 - q), color=PHASE[2], lw=2.6); wire(ax, (5.1, 3.5), (6.2, 3.5), color=PHASE[2], lw=2.6)
    F(2.6, .35, 'Power systems')
    # line reactor: solid core with three windings
    x0, y0, w, h, l = 6.2, 2.2, 4.4, 4.6, .8; g = (w - 3 * l) / 2; D = (.75, .55)
    solid(ax, [(x0, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h)], [[(x0 + l + k * (l + g), y0 + l), (x0 + 2 * l + k * (l + g) - l + g, y0 + l), (x0 + l + g + k * (l + g), y0 + h - l), (x0 + l + k * (l + g), y0 + h - l)] for k in (0, 1)], depth=D)
    for k in range(3): coil3d(ax, x0 + k * (l + g), l, y0 + 1.15, y0 + 3.45, 5, D, color=PHASE[k], lw=4, lead=0)
    F(8.6, .35, 'Electromagnetics')
    for k in range(3): wire(ax, (11.4, yp[k]), (12.4, yp[k]), color=PHASE[k], lw=2.6)
    # rectifier and inverter: the circuit
    rb(ax, 12.4, 1.5, 10.0, 6.1, fc='#fafafa', r=.3, z=.5); yt, yb = 7.0, 2.0; wire(ax, (13.1, yt), (21.9, yt), color=INK, lw=2.6); wire(ax, (13.1, yb), (21.9, yb), color=INK, lw=2.6)
    for k in range(3):
        x = 13.5 + 1.1 * k; wire(ax, (x, yb), (x, yt), lw=2); wire(ax, (12.4, yp[k]), (x, yp[k]), color=PHASE[k], lw=2.4); ax.plot([x], [yp[k]], 'o', color=PHASE[k], ms=6, zorder=6)
        for y in (6.05, 2.65): ax.add_patch(Polygon([(x - .3, y - .27), (x + .3, y - .27), (x, y + .27)], fc='white', ec=INK, lw=1.8, zorder=5)); wire(ax, (x - .32, y + .29), (x + .32, y + .29), lw=2.2)
        x = 18.6 + 1.45 * k; wire(ax, (x, yt), (x, yb), color='#fafafa', lw=.1)
        for y in (5.95, 2.95): igbt(ax, x, y, .36, lw=1.9)
        wire(ax, (x, 3.95), (x, 5.0), lw=1.9); wire(ax, (x, yp[k]), (23.3, yp[k]), color=PHASE[k], lw=2.4); ax.plot([x], [yp[k]], 'o', color=PHASE[k], ms=6, zorder=6)
    x = 16.9; wire(ax, (x, yt), (x, 4.7), lw=2); wire(ax, (x, 4.35), (x, yb), lw=2); wire(ax, (x - .45, 4.7), (x + .45, 4.7), lw=3.4); wire(ax, (x - .45, 4.35), (x + .45, 4.35), lw=3.4)
    F(17.4, .35, 'Circuit theory')
    # motor
    cylinder(ax, 24.0, 29.0, 4.2, 1.95, squash=.3, z=3)
    for y in np.linspace(-1.5, 1.5, 7): ax.plot([24.4, 28.5], [4.2 + y] * 2, color='#9aa2ae', lw=2, zorder=4)
    cylinder(ax, 29.1, 30.4, 4.2, .3, fc='#c9ced6', z=4); rb(ax, 25.2, 5.9, 1.9, .8, fc='#c3c9d2', z=4.5, r=.08); rb(ax, 24.3, 1.75, 4.2, .4, fc='#aab1bc', z=2.5, r=.05)
    for k in range(3): wire(ax, (23.3, yp[k]), (23.7, yp[k]), color=PHASE[k], lw=2.4)
    a = np.radians(np.linspace(-60, 60, 30)); ax.plot(30.75 + .35 * np.cos(a), 4.2 + .95 * np.sin(a), color=GREEN, lw=2.6); vec(ax, (30.98, 5.0), (30.72, 5.28), color=GREEN, lw=2.4); F(27.0, .35, 'Electric machines')
    # inside one switch: the layers of the chip
    ax.add_patch(Circle((15.0, 11.3), 2.05, fc='white', ec=INK, lw=2.2, zorder=6)); clip = Circle((15.0, 11.3), 2.0, transform=ax.transData)
    for (x, y, w, h, c) in ((12.8, 9.0, 4.4, .75, '#8fb0e0'), (12.8, 9.75, 4.4, 1.9, '#dbe7f7'), (12.8, 11.65, 1.35, .7, '#f4c4c8'), (15.85, 11.65, 1.4, .7, '#f4c4c8'), (13.2, 12.0, .75, .35, '#8fb0e0'), (16.05, 12.0, .75, .35, '#8fb0e0'), (13.95, 12.5, 2.1, .4, '#9aa2ae')):
        p = Rectangle((x, y), w, h, fc=c, ec=INK, lw=1.2, zorder=6.5); ax.add_patch(p); p.set_clip_path(clip)
    for q, s in ((13.85, 1), (16.15, -1)): ax.plot([q - s * .3, q + s * .45, q + s * .7], [12.12, 12.12, 10.1], color=RED, lw=2.6, zorder=7); ax.add_patch(Polygon([(q + s * .55, 10.2), (q + s * .87, 10.17), (q + s * .75, 9.8)], fc=RED, ec=RED, zorder=7))
    tx(ax, 15, 12.7, 'gate', fs=13, zorder=8); tx(ax, 15.0, 10.7, r'$n^-$', fs=17, zorder=8); tx(ax, 13.55, 11.82, r'$p$', fs=14, zorder=8); tx(ax, 16.45, 11.82, r'$p$', fs=14, zorder=8)
    ax.add_patch(Circle((18.55, 5.95), .95, fc='none', ec=INK, lw=1.8, zorder=7)); wire(ax, (17.9, 6.65), (16.45, 9.85), lw=1.6); F(15.0, 14.5, 'Solid state\nphysics')
    # signal path: measured current -> samples -> controller -> gate driver
    ax.add_patch(Ellipse((23.05, 4.9), .34, .62, fc='none', ec=GREEN, lw=3, zorder=8)); wire(ax, (23.05, 5.25), (23.05, 8.3), (29.6, 8.3), (29.6, 9.35), color=GREEN, lw=2.4, head=True)
    rb(ax, 27.3, 9.4, 4.4, 3.6, fc='white', ec=GREEN, r=.2); t = np.linspace(0, 1, 100); ax.plot(27.6 + 3.8 * t, 11.2 + 1.2 * np.sin(2 * np.pi * t), color=LIGHT, lw=2.2, zorder=4); ts = np.linspace(0, 1, 15); ys = 1.2 * np.sin(2 * np.pi * ts); ax.plot([27.6, 31.4], [11.2] * 2, color=INK, lw=1.2, zorder=4)
    for a, y in zip(ts, ys): ax.plot([27.6 + 3.8 * a] * 2, [11.2, 11.2 + y], color=GREEN, lw=1.8, zorder=5); ax.plot([27.6 + 3.8 * a], [11.2 + y], 'o', color=GREEN, ms=5.5, zorder=6)
    F(29.5, 14.1, 'Signal\nprocessing'); wire(ax, (27.3, 11.2), (26.45, 11.2), color=GREEN, lw=2.4, head=True)
    rb(ax, 22.0, 9.4, 4.4, 3.6, fc='white', ec=GREEN, r=.2); t = np.linspace(0, 1, 200); z = 1 - np.exp(-6 * t) * (np.cos(14 * t) + 6 / 14 * np.sin(14 * t)); ax.plot([22.4, 22.4, 26.1], [12.7, 10.0, 10.0], color=INK, lw=1.4, zorder=4); ax.plot([22.4, 26.0], [11.7] * 2, color=GREY, lw=1.6, ls=(0, (5, 4)), zorder=4); ax.plot(22.4 + 3.6 * t, 10.0 + 1.7 * z, color=GREEN, lw=3, zorder=5); tx(ax, 24.75, 10.75, 'follows the\nwanted value', GREY, 13.5, zorder=6)
    F(24.2, 14.1, 'Systems\nand control'); wire(ax, (22.0, 11.2), (21.05, 11.2), color=GREEN, lw=2.4, head=True)
    # gate driver board
    rb(ax, 18.0, 9.9, 3.0, 2.6, fc='#2f7d4f', ec=INK, r=.12); rb(ax, 18.75, 10.75, 1.5, .95, fc='#2b2f36', r=.05, z=4); [ax.plot([18.95 + .28 * k] * 2, [y, y + .28], color='#d5d9de', lw=2.6, zorder=3.8) for k in range(5) for y in (10.5, 11.67)]
    for x, y, c in ((18.3, 10.2, '#e3b04b'), (20.55, 10.2, '#e3b04b'), (18.3, 12.05, '#e8e8e8'), (20.55, 12.05, '#e8e8e8')): rb(ax, x, y, .4, .22, fc=c, r=.02, z=4, lw=1)
    F(19.5, 13.4, 'Electronics'); wire(ax, (19.5, 9.9), (19.5, 7.65), color=GREEN, lw=2.4, head=True); tx(ax, 19.75, 8.55, 'gate signals', GREEN, 16, ha='left')
    # laptop with a simulation
    solid(ax, [(6.4, 9.55), (11.6, 9.55), (11.6, 13.0), (6.4, 13.0)], depth=(.12, .1), fc='#3a3f48', top='#5a606b', side='#2a2e35'); rb(ax, 6.65, 9.85, 4.7, 2.9, fc='white', r=.05, z=4); ax.add_patch(Polygon([(6.4, 9.5), (11.6, 9.5), (12.4, 8.6), (5.6, 8.6)], fc='#c3c9d2', ec=INK, lw=1.6, zorder=4))
    for y in (8.85, 9.05, 9.25): ax.plot([6.5 - .4 * (9.25 - y), 11.5 + .4 * (9.25 - y)], [y, y], color='#8b929c', lw=2.4, ls=(0, (2.2, 1)), zorder=5)
    t = np.linspace(0, 1, 700); s = np.where(.9 * np.sin(2 * np.pi * t) > 2 * np.abs(2 * ((t * 13) % 1) - 1) - 1, 1, -1); ax.plot(6.8 + 4.4 * t, 11.95 + .5 * s, color=BLUE, lw=1.3, zorder=5); ax.plot(6.8 + 4.4 * t, 10.6 + .5 * np.sin(2 * np.pi * t - .5) + .06 * np.sin(2 * np.pi * 26 * t), color=RED, lw=2.2, zorder=5)
    F(8.9, 14.1, 'Simulation\nand computing')
    return f

@fig('EE463/C8_car')
def car():
    f, ax = canvas(16, 7.1, (1, 33), (.4, 14.6)); HV = ORANGE; Y = 8.0
    from matplotlib.path import Path
    from matplotlib.patches import PathPatch
    # body from above, front on the left
    v = [(3.2, Y), (3.2, Y + 3.3), (4.0, Y + 4.9), (7.4, Y + 5.1), (12, Y + 5.25), (20, Y + 5.25), (25.5, Y + 5.1), (28.6, Y + 4.9), (29.3, Y + 3.2), (29.3, Y), (29.3, Y - 3.2), (28.6, Y - 4.9), (25.5, Y - 5.1), (20, Y - 5.25), (12, Y - 5.25), (7.4, Y - 5.1), (4.0, Y - 4.9), (3.2, Y - 3.3), (3.2, Y)]
    ax.add_patch(PathPatch(Path(v, [Path.MOVETO] + [Path.CURVE4] * 18), fc='#f1f3f6', ec='#aab1bc', lw=2.6, zorder=0))
    for a in (1, -1): ax.add_patch(Polygon([(3.9, Y + a * 2.6), (4.9, Y + a * 4.1), (5.3, Y + a * 3.6), (4.4, Y + a * 2.4)], fc='#fff3cf', ec='#aab1bc', lw=1.4))
    # four corners: wheel, machine, inverter
    for x in (7.0, 23.6):
        for a in (1, -1):
            y = Y + a * 5.35; rb(ax, x - 1.7, y - .75, 3.4, 1.5, fc='#3a3f48', r=.4, z=4); [ax.plot([x + k] * 2, [y - .7, y + .7], color='#5e6570', lw=2, zorder=4.2) for k in np.linspace(-1.3, 1.3, 7)]
            wire(ax, (x, y - a * .75), (x, Y + a * 4.2), color='#8b929c', lw=7); yy = Y + a * 3.45; rb(ax, x - 1.35, yy - .75, 2.7, 1.5, fc=STEEL, r=.25, z=5); [ax.plot([x + k] * 2, [yy - .55, yy + .55], color='#9aa2ae', lw=2, zorder=5.2) for k in np.linspace(-1, 1, 7)]
            tx(ax, x + 1.55, yy, 'ac machine', fs=17, ha='left')
            for k, c in zip((-.5, 0, .5), PHASE): wire(ax, (x + k, Y + a * 2.7), (x + k, Y + a * 2.2), color=c, lw=3.2)
            yi = Y + a * 1.45; rb(ax, x - 1.35, yi - .75, 2.7, 1.5, fc='white', r=.12, z=5); igbt(ax, x - .55, yi, .22, lw=1.7); q = np.linspace(-1, 1, 40); ax.plot(x + .55 + .38 * q, yi + .25 * np.sin(np.pi * q), color=RED, lw=2.4, zorder=6)
            [l.set_zorder(6) for l in ax.lines[-14:]]; tx(ax, *((x - 1.55, yi) if x < 10 else (x + 1.6, yi + a * .6)), 'inverter', fs=17, ha='right' if x < 10 else 'left')
    # battery pack between the axles
    solid(ax, [(9.8, Y - 2.2), (20.2, Y - 2.2), (20.2, Y + 2.2), (9.8, Y + 2.2)], depth=(.35, .3), fc='#e9edf2', z=2)
    for i in range(6):
        for j in range(3): rb(ax, 10.0 + 1.7 * i, Y - 2.0 + 1.38 * j, 1.5, 1.2, fc='#cfe3d3', ec='#5f9b6b', lw=1.4, r=.08, z=3)
    tx(ax, 14.9, Y, 'Battery  $v_b$', fs=22, zorder=8, bbox=dict(fc='white', ec=INK, lw=1.4, boxstyle='round,pad=.3')); tx(ax, 9.3, Y + .85, '+', BLUE, 24, zorder=8); tx(ax, 9.3, Y - .85, '\u2212', BLUE, 24, zorder=8)
    # high-voltage bus, two conductors
    for a in (1, -1):
        wire(ax, (7.0, Y + a * .7), (7.0, Y + a * .28), (9.8, Y + a * .28), color=HV, lw=4.5); wire(ax, (20.2, Y + a * .28), (26.3, Y + a * .28), color=HV, lw=4.5); wire(ax, (23.6, Y + a * .7), (23.6, Y + a * .28), color=HV, lw=4.5)
    # charger at the back and its cable
    rb(ax, 26.3, Y - 1.0, 2.4, 2.0, fc='white', r=.12, z=5); ax.plot([26.3, 28.7], [Y - 1.0, Y + 1.0], color=INK, lw=1.6, zorder=6); q = np.linspace(-1, 1, 40); ax.plot(27.95 + .38 * q, Y - .42 + .22 * np.sin(np.pi * q), color=INK, lw=2, zorder=6); ax.plot([26.65, 27.4], [Y + .58] * 2, color=INK, lw=2, zorder=6); ax.plot([26.65, 27.4], [Y + .36] * 2, color=INK, lw=2, zorder=6)
    for k, c in zip((.45, 0, -.45), PHASE): wire(ax, (28.7, Y + k), (31.2, Y + k), color=c, lw=3)
    tx(ax, 29.8, Y + 1.2, r'$3\phi$ ac line', fs=17, ha='left'); tx(ax, 29.8, Y - 1.2, '50/60 Hz', fs=17, ha='left'); tx(ax, 27.5, Y - 1.4, 'charger', fs=17, zorder=9)
    # low-voltage side, above the battery
    dy = Y + 3.85; [wire(ax, (13.4 + k, Y + 2.5), (13.4 + k, dy - .7), color=HV, lw=4.5) for k in (-.4, .4)]; [wire(ax, (15.1, dy + k), (19.2, dy + k), color=GREEN, lw=3.4) for k in (-.2, .2)]
    for x, w, n in ((12.2, 2.9, 'dc-dc\nconverter'), (15.95, 2.7, 'vehicle\nelectronics'), (19.2, 2.7, '\u00b5P system\ncontroller')): rb(ax, x, dy - .75, w, 1.5, r=.12, z=5); tx(ax, x + w / 2, dy, n, fs=15.5, zorder=6, linespacing=.95)
    # control bus: dotted, from the controller to every converter
    dot = dict(color=PURPLE, lw=2.2, ls=(0, (1.2, 1.6))); wire(ax, (20.6, dy - .75), (20.6, Y + 2.8), **dot); wire(ax, (9.0, Y + 2.8), (21.3, Y + 2.8), **dot); wire(ax, (14.7, Y + 2.8), (14.7, dy - .75), color=PURPLE, lw=2.2)
    for x, e in ((9.0, 8.4), (21.3, 22.2)):
        wire(ax, (x, Y + 2.8), (x, Y - 1.7), **dot)
        for a in (1, -1): wire(ax, (x, Y + a * 1.7), (e, Y + a * 1.7), head=True, **{**dot, 'ls': '-'})
    wire(ax, (21.3, Y - .62), (26.2, Y - .62), head=True, **{**dot, 'ls': (0, (1.2, 1.6))})
    # what the colours mean
    x = 2.4
    for c, n, w in ((HV, 'battery bus', 5.6), (GREEN, 'low-voltage dc bus', 7.3), (None, 'variable-frequency, variable-voltage ac', 11.7), (PURPLE, 'control bus', 5)):
        if c is None: [wire(ax, (x, 1.15 + k), (x + 1.2, 1.15 + k), color=q, lw=3) for k, q in zip((.2, 0, -.2), PHASE)]
        else: wire(ax, (x, 1.15), (x + 1.2, 1.15), color=c, lw=2.4 if c == PURPLE else 4.5, ls=(0, (1.2, 1.6)) if c == PURPLE else '-')
        tx(ax, x + 1.5, 1.15, n, fs=17, ha='left'); x += w
    return f

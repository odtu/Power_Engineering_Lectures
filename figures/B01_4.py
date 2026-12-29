"""EE361/03 three-phase systems"""
from kit import *
W3 = np.sqrt(3)
def _t(ax, x, y, s, color=INK, **kw): return ax.text(x, y, s, color=color, ha=kw.pop('ha', 'center'), va=kw.pop('va', 'center'), **kw)
def _imp(ax, a, b, l=1.5, w=.52, color=INK, fc='white', name=None, off=(0, 0), wires=True, **kw):
    """impedance as a box between two points"""
    a, b = np.array(a, float), np.array(b, float); u = (b - a) / np.hypot(*(b - a)); n = np.array([-u[1], u[0]]); m = (a + b) / 2
    if wires: wire(ax, a, m - l / 2 * u, color=color); wire(ax, m + l / 2 * u, b, color=color)
    ax.add_patch(Polygon([m - l / 2 * u - w / 2 * n, m + l / 2 * u - w / 2 * n, m + l / 2 * u + w / 2 * n, m - l / 2 * u + w / 2 * n], fc=fc, ec=color, lw=2.2, zorder=4))
    if name: _t(ax, *(m + np.array(off)), name, color, **kw)
def _open(ax, *p, color=INK): [ax.plot(*q, 'o', mfc='white', mec=color, ms=9, mew=2, zorder=6) for q in p]
def _node(ax, *p): [ax.plot(*q, 'o', color=INK, ms=7, zorder=6) for q in p]

@fig('EE361/B01_conductor_material')
def conductor_material():
    """conductor cross-sections to scale for the same power, line voltage, length and loss"""
    f, ax = canvas(9, 6.6, (-.4, 13), (-.4, 9.4)); r = 1.0; CU = '#e9a35b'
    def col(x, title, n, area, name):
        rad = .82 * np.sqrt(area); _t(ax, x, 8.9, title, fontweight='bold', fontsize=19)
        for k in range(n): q = 7.3 - 2.0 * k; ax.add_patch(Circle((x - 1, q), rad, fc=CU, ec=INK, lw=2)); _t(ax, x + .25, q, name, ha='left', fontsize=19)
    col(3, 'Single phase', 2, 1, '$A$'); col(9.6, 'Three phase', 3, .5, '$A/2$')
    _t(ax, 3, .95, r'$2 \times A = 2A$', fontsize=21); _t(ax, 9.6, .95, r'$3 \times \dfrac{A}{2} = 1.5A$', fontsize=21); _t(ax, 9.6, -.15, '75 %', RED, fontweight='bold', fontsize=22); _t(ax, 3, -.15, '100 %', fontweight='bold', fontsize=22); ax.plot([6.3, 6.3], [0, 9], color=LIGHT, lw=1.4)
    P, V = 1e5, 400.; i1, i3 = P / V, P / (W3 * V); print('loss ratio', 3 * i3 ** 2 / .5 / (2 * i1 ** 2)); return f

@fig('EE361/B01_constant_power')
def constant_power():
    V, I, th = 230., 10., np.arccos(.8); w = 2 * np.pi * 50; t = np.linspace(0, .02, 1200); m = t * 1e3; f, a = plot(8.4, 6.4, 'Time (ms)', 'Power (kW)'); S = 0
    for k, c in enumerate(PHASE):
        d = -k * 2 * np.pi / 3; p = 2 * V * I * np.sin(w * t + d) * np.sin(w * t + d - th) / 1e3; S = S + p; a.plot(m, p, color=c); q = np.argmax(p[:600]); a.text(m[q], p[q] + .28, f'$p_{"abc"[k]}$', color=c, ha='center', fontsize=20)
    a.plot(m, S, color=INK, lw=3.4); print('total', S.min(), S.max(), 'peak one phase', V * I * 1.8 / 1e3, 'min', V * I * -.2 / 1e3); a.text(10, S[0] + .22, '$p_a + p_b + p_c = 5.52$ kW', ha='center', fontsize=19); a.axhline(0, color=INK, lw=1.2); a.axhline(S[0] / 3, color=GREY, lw=1.3, ls=(0, (5, 4))); a.text(20.2, S[0] / 3, '$P_{1ph}$', color=GREY, va='center')
    a.set_ylim(-.9, 6.6); a.set_xlim(0, 20); a.set_xticks(range(0, 21, 5)); return f

@fig('EE361/B01_closed_triangle')
def closed_triangle():
    """three balanced phasors, head to tail"""
    f, ax = canvas(8, 4.2, (-3.4, 9.4), (-3.3, 3.4)); e = lambda d: np.array([np.cos(np.radians(d)), np.sin(np.radians(d))]); L = 2.6
    for d, n, c, o in ((0, 'a', RED, (18, 2)), (-120, 'b', ORANGE, (-16, -8)), (120, 'c', BLUE, (-16, 8))): vec(ax, (0, 0), L * e(d), rf'$\vec V_{n}$', c, off=o, lw=3.2)
    p = np.array([4.9, 1.55]); L = 3.9
    for d, n, c, o in ((0, 'a', RED, (0, 17)), (-120, 'b', ORANGE, (20, -8)), (120, 'c', BLUE, (-20, -8))): q = p + L * e(d); vec(ax, p, q, rf'$\vec V_{n}$', c, at=.5, off=o, lw=3.2); p = q
    _t(ax, 6.85, .42, 'sum = 0'); return f

@fig('EE361/B01_sequence')
def sequence():
    f, ax = canvas(8, 4.0, (-3.4, 9.4), (-3.5, 3.3)); e = lambda d: np.array([np.cos(np.radians(d)), np.sin(np.radians(d))])
    for x, s, t in ((0, 1, 'abc (positive)'), (6.6, -1, 'acb (negative)')):
        o = np.array([x, 0])
        for d, n, c in ((0, 'a', RED), (-120 * s, 'b', ORANGE), (120 * s, 'c', BLUE)): vec(ax, o, o + 2.1 * e(d), '', c, lw=3.2); _t(ax, *(o + 2.55 * e(d)), f'${n}$', c, fontsize=21)
        _t(ax, x + .2, -3.2, t); ax.annotate('', o + 1.3 * e(80), o + 1.3 * e(12), arrowprops=dict(arrowstyle='-|>', connectionstyle='arc3,rad=.22', color=GREY, lw=1.8, mutation_scale=13)); _t(ax, *(o + 1.75 * e(46)), r'$\omega$', GREY)
    return f

@fig('EE361/B01_grid_voltages')
def grid_voltages():
    t = np.linspace(0, 40, 1500); w = 2 * np.pi / 20; f, a = plot(8.8, 6.4, 'Time (ms)', 'Voltage (V)'); vn, vl = 230 * np.sqrt(2) * np.sin(w * t), 230 * np.sqrt(6) * np.sin(w * t + np.pi / 6); a.axhline(0, color=INK, lw=1.2); a.plot(t, vl, color=GREEN); a.plot(t, vn, color=BLUE); print(vl.max(), vn.max(), 230 * W3)
    for v, c, s in ((230 * np.sqrt(2), BLUE, '325 V'), (230 * np.sqrt(6), GREEN, '563 V')): a.plot([0, 41], [v, v], color=c, lw=1.2, ls=(0, (3, 3))); a.text(41.3, v, s + ' peak', color=c, va='center')
    for v, c, s in ((230, BLUE, '230 V'), (230 * W3, GREEN, '398 V')): a.plot([0, 41], [v, v], color=c, lw=2, ls=(0, (8, 3))); a.text(41.3, v, s + ' rms', color=c, va='center', fontweight='bold')
    a.text(16.6, -190, '$v_{an}$', color=BLUE, fontsize=21, bbox=dict(fc='white', ec='none', pad=1)); a.text(11.0, -560, '$v_{ab}$', color=GREEN, fontsize=21, ha='right'); a.set_xlim(0, 40); a.set_ylim(-640, 640); a.set_yticks([-400, 0, 400]); a.set_xticks(range(0, 41, 10)); return f

@fig('EE361/B01_power_angle')
def power_angle():
    """the angle of the power formula is between phase voltage and phase current; star connection, power factor 0.8 lagging"""
    f, ax = canvas(8.4, 7, (-.9, 8.4), (-4.2, 4.0)); e = lambda d: np.array([np.cos(np.radians(d)), np.sin(np.radians(d))]); th = -36.87
    vec(ax, (0, 0), 4.4 * e(0), r'$\vec V_{an}$', BLUE, off=(22, 0), lw=3.2); vec(ax, (0, 0), 4.4 * W3 * e(30), r'$\vec V_{ab}$', GREEN, off=(16, 10), lw=3.2); vec(ax, (0, 0), 4.6 * e(th), r'$\vec I_a$', RED, off=(18, -8), lw=3.2)
    angle(ax, (0, 0), 1.7, 0, th, r'$\theta$', rl=2.1); ax.add_patch(Arc((0, 0), 5.6, 5.6, theta1=th, theta2=30, color=GREY, lw=1.5, ls=(0, (4, 3)))); _t(ax, 3.0, -.9, r'$\theta + 30^\circ$', GREY, ha='left'); angle(ax, (0, 0), 2.2, 0, 30, r'$30^\circ$', rl=2.62)
    _t(ax, 4.0, -3.8, 'power formula: $\\theta$,  not $\\theta + 30^\\circ$'); return f

def _star(ax, c, r, names, **kw):
    e = lambda d: np.array(c) + r * np.array([np.cos(np.radians(d)), np.sin(np.radians(d))])
    for d in (90, 210, 330): _imp(ax, c, e(d), **kw)
    return e(90), e(210), e(330)

@fig('EE361/B01_per_phase')
def per_phase():
    """from the delta load to the circuit of one phase, with the numbers of the example"""
    f, ax = canvas(8.8, 8, (-.6, 13.2), (-1.0, 11.6)); T, L, R = (2.6, 10), (.4, 6.4), (4.8, 6.4)
    for a, b in ((T, L), (L, R), (R, T)): _imp(ax, a, b, l=1.5)
    _open(ax, T, L, R); _t(ax, 2.6, 11.0, '$\\Delta$:  $Z_\\Delta = 24 + j18$ Ω'); vec(ax, (5.5, 8.2), (7.5, 8.2)); _t(ax, 6.5, 8.75, r'$\div\,3$', fontsize=20)
    p = _star(ax, (10.3, 7.8), 2.5, None, l=1.3); _open(ax, *p); _node(ax, (10.3, 7.8)); _t(ax, 10.3, 11.0, 'Y:  $Z_Y = 8 + j6$ Ω'); _t(ax, 10.75, 8.15, '$n$')
    for q, n, o in (((T), 'a', (.45, .1)), (L, 'b', (-.1, -.55)), (R, 'c', (.1, -.55)), (p[0], 'a', (.45, .1)), (p[1], 'b', (-.1, -.55)), (p[2], 'c', (.1, -.55))): _t(ax, q[0] + o[0], q[1] + o[1], f'${n}$')
    ax.add_patch(FancyBboxPatch((9.75, 8.0), 1.1, 2.55, boxstyle='round,pad=0,rounding_size=.3', fc=RED, alpha=.1, ec='none', zorder=0))
    wire(ax, (3, 1), (3, 3.6), (6, 3.6)); wire(ax, (6, 3.6), (10, 3.6), (10, 3.1)); wire(ax, (10, .5), (10, 0), (3, 0), (3, 1)); ax.add_patch(Circle((3, 1.8), .72, fc='white', ec=INK, lw=2.2, zorder=4)); q = np.linspace(-.4, .4, 60); ax.plot(3 + q, 1.8 + .22 * np.sin(q / .4 * np.pi), color=INK, lw=2, zorder=5)
    _imp(ax, (10, 3.6), (10, 0), l=1.7); _t(ax, 10.6, 1.8, '$Z_Y = 10\\angle 36.9^\\circ$ Ω', ha='left', fontsize=14); _t(ax, 4.0, 1.8, '231 V\n$= 400/\\sqrt{3}$', BLUE, ha='left', fontsize=16)
    vec(ax, (5.6, 3.6), (7.0, 3.6), color=RED); _t(ax, 6.4, 4.2, '23.1 A, 36.9° lagging', RED, fontsize=16); _t(ax, .9, 1.8, 'phase $a$\nonly', RED, fontweight='bold'); _t(ax, 10, 4.1, '$a$'); _t(ax, 10, -.55, '$n$'); return f

@fig('EE361/B01_delta_star_equivalence')
def delta_star_equivalence():
    """the resistance seen between two terminals"""
    f, ax = canvas(8.8, 5.6, (-.8, 13), (-.9, 7.6)); c = (3, 3.6); p = _star(ax, c, 2.7, None, l=1.3); _node(ax, c); _open(ax, *p); [_imp(ax, c, q, l=1.3, color=RED, fc='#fbe3e8') for q in p[1:]]
    T, L, R = (10, 6.3), (7.5, 2.25), (12.5, 2.25); _imp(ax, L, R, l=1.4, color=RED, fc='#fbe3e8'); _imp(ax, L, T, l=1.4, color=BLUE, fc='#e3eaf6'); _imp(ax, T, R, l=1.4, color=BLUE, fc='#e3eaf6'); _open(ax, L, R, T)
    _t(ax, 3, 7.1, 'Star', fontweight='bold'); _t(ax, 10, 7.1, 'Delta', fontweight='bold'); _t(ax, 3.75, 4.95, '$Z_Y$', ha='left'); _t(ax, 1.55, 3.55, '$Z_Y$', RED); _t(ax, 4.45, 3.55, '$Z_Y$', RED); _t(ax, 10, 2.85, r'$Z_\Delta$', RED); _t(ax, 8.05, 4.75, r'$Z_\Delta$', BLUE); _t(ax, 11.95, 4.75, r'$Z_\Delta$', BLUE)
    for a, b in ((p[1], p[2]), (L, R)): ax.annotate('', (b[0], b[1] - .75), (a[0], a[1] - .75), arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=1.3, mutation_scale=13, shrinkA=0, shrinkB=0))
    _t(ax, 3, .55, '$2Z_Y$', fontsize=21); _t(ax, 10, .55, r'$Z_\Delta \parallel 2Z_\Delta = \frac{2}{3}Z_\Delta$', fontsize=21); return f

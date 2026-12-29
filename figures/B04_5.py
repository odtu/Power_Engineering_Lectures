"""Package B04, EE361/27 DC machine problems"""
from B04_lib import *
def L(d, *p, c=INK): [d.add(elm.Line().at(a).to(b).color(c)) for a, b in zip(p[:-1], p[1:])]
def Tx(d, x, y, t, c=INK, h='center', fs=16): d.add(elm.Label().at((x, y)).label(t, color=c, halign=h, valign='center', fontsize=fs))
@fig('EE361/B04_ex2_circuit')
def ex2_circuit():
    d = circuit(); H = 4.8; L(d, (0, 0), (0, H / 2 - .16)); L(d, (0, H / 2 + .16), (0, H)); L(d, (-.6, H / 2 + .16), (.6, H / 2 + .16)); L(d, (-.32, H / 2 - .16), (.32, H / 2 - .16)); Tx(d, -.8, H / 2, '120 V', BLUE, 'right')
    L(d, (0, H), (3, H)); d.add(elm.Dot().at((3, H))); d.add(elm.Dot().at((3, 0))); L(d, (0, 0), (6.6, 0)); d.add(elm.Inductor2(loops=4).endpoints((3, H), (3, 2.4))); d.add(elm.Resistor().endpoints((3, 2.4), (3, 0))); Tx(d, 2.6, 1.2, '120 Ω', h='right'); d.add(elm.Resistor().endpoints((3, H), (6.6, H))); Tx(d, 5.2, H + .6, '0.2 Ω'); L(d, (6.6, H), (6.6, 3.5)); d.add(elm.SourceV().endpoints((6.6, 1.3), (6.6, 3.5))); L(d, (6.6, 1.3), (6.6, 0)); Tx(d, 5.75, H / 2, '110.2 V', BLUE, 'right')
    arrow(d, (.8, H), (1.8, H), color=RED); Tx(d, 1.3, H + .5, '50 A', RED); arrow(d, (3.2, H), (3.95, H), color=RED); Tx(d, 3.65, H + .5, '49 A', RED); arrow(d, (3, H - .05), (3, H - .55), color=RED); Tx(d, 2.6, H - .45, '1 A', RED, 'right')
    for k in (-.1, .1): L(d, (7.22, H / 2 + k), (9.98, H / 2 + k), c=ORANGE)
    Tx(d, 8.6, H / 2 + .55, 'one shaft', ORANGE); Tx(d, 6.6, -.7, 'Motor', RED, fs=18); Tx(d, 10.6, -.7, 'Generator', BLUE, fs=18)
    d.add(elm.SourceV().endpoints((10.6, 1.3), (10.6, 3.5))); L(d, (10.6, 3.5), (10.6, H)); L(d, (10.6, 1.3), (10.6, 0)); d.add(elm.Resistor().endpoints((10.6, H), (13.6, H))); Tx(d, 12.1, H + .6, '0.2 Ω'); arrow(d, (13.4, H), (14.2, H), color=RED); Tx(d, 13.9, H + .5, '45.4 A', RED); L(d, (14.2, H), (14.8, H), (14.8, 3.4)); d.add(elm.Resistor().endpoints((14.8, 3.4), (14.8, 1.4))); L(d, (14.8, 1.4), (14.8, 0), (10.6, 0)); Tx(d, 15.3, H / 2, 'load\n101.1 V', BLUE, 'left'); Tx(d, 11.45, H / 2, '110.2 V', BLUE, 'left')
    d.add(elm.Inductor2(loops=3).endpoints((12.0, -1.7), (14.0, -1.7))); L(d, (10.6, -1.7), (12, -1.7)); L(d, (14, -1.7), (14.8, -1.7)); [d.add(elm.Dot(open=True).at(p)) for p in ((10.6, -1.7), (14.8, -1.7))]; Tx(d, 12.7, -2.3, 'separate field, 1 A'); return d
@fig('EE361/B04_ex2_flow')
def ex2_flow():
    f, ax = canvas(13.5, 5, (-.6, 15.4), (-.2, 5.4)); band(ax, [1.2, 3.8, 6.3, 8.8, 11.4], [3, 2.45, 2.1, 1.75, 1.25], ['6000 W', '5400 W', '5200 W', '5000 W', '4588 W'], ['600\nfield 120\narmature 480', '200\nrotation', '200\nrotation', '412\narmature'], end=13.4, start='supply', tip='load', fs=16, y0=1.15)
    for a, b, t, c in ((1.2, 6.3, 'motor 86.7 %', RED), (6.3, 13.4, 'generator 88.2 %', BLUE)): ax.annotate('', (b, 5.05), (a, 5.05), arrowprops=dict(arrowstyle='<|-|>', color=c, lw=1.3, shrinkA=0, shrinkB=0)); ax.text((a + b) / 2, 5.12, t, color=c, ha='center', va='bottom')
    return f
@fig('EE361/B04_hoist')
def hoist():
    f, ax = canvas(8.4, 6.6, (0, 10.6), (0, 8.2)); solid(ax, [(6.9, 5.0), (9.3, 5.0), (9.3, 7.0), (6.9, 7.0)], depth=(.5, .35), z=2); ax.text(8.1, 6.0, 'DC motor', ha='center', va='center', zorder=6); cylinder(ax, 4.6, 6.9, 6.0, .16, z=3); cylinder(ax, 1.6, 4.6, 6.0, 1.1, z=4)
    for x in np.linspace(2.75, 3.95, 7): q = np.linspace(-90, 90, 40); ax.plot(x + .385 * np.cos(np.radians(q)), 6 + 1.12 * np.sin(np.radians(q)), color='#8a4b10', lw=2, zorder=5)
    ax.plot([2.9, 2.9], [4.9, 2.7], color='#8a4b10', lw=2.4, zorder=3.9); solid(ax, [(2.1, 1.1), (3.7, 1.1), (3.7, 2.7), (2.1, 2.7)], depth=(.45, .3), z=3); ax.text(2.9, 1.9, '100 kg', ha='center', va='center', zorder=6); vec(ax, (2.9, 1.05), (2.9, .1), color=ORANGE); ax.text(3.1, .45, '$mg$ = 981 N', color=ORANGE, va='center'); vec(ax, (1.5, 1.5), (1.5, 3.1), color=INK); ax.text(1.35, 2.3, '$v$', ha='right', va='center')
    ax.plot([.9, 4.6], [7.1, 7.1], color=GREY, lw=1.1, ls=(0, (3, 3))); ax.plot([.9, 1.6], [6, 6], color=GREY, lw=1.1, ls=(0, (3, 3))); ax.annotate('', (1.05, 7.1), (1.05, 6), arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=1.2, mutation_scale=12, shrinkA=0, shrinkB=0)); ax.text(.9, 6.55, '0.1 m', ha='right', va='center'); ax.text(8.1, 4.55, '$R_a$ = 0.5 Ω, $I_a$ = 100 A', ha='center', va='top', color=RED); return f
@fig('EE361/B04_hoist_plane')
def hoist_plane():
    k, R, v, T = .981, .5, 99.05, 98.1; f, a = plt.subplots(figsize=(8.4, 6.8)); a.spines[:].set_visible(False); a.tick_params(length=0); a.grid(color=SOFT); a.set_axisbelow(True); a.axhline(0, color=INK, lw=1.4); a.axvline(0, color=INK, lw=1.4); t = np.array((-10, 140)); g = lambda u, t: (u / k - R * t / k ** 2) * .1
    a.axhspan(-20, 0, color=BLUE, alpha=.07, lw=0); a.plot(t, g(v, t), color=RED); a.plot(t, g(-v, t), color=BLUE); a.plot([T, T], [-19, 13], color=GREY, ls=(0, (6, 4)), lw=2)
    for u, c, s, o in ((v, RED, '5 m/s', (12, 12)), (-v, BLUE, '-15.2 m/s', (12, 12))): a.plot(T, g(u, T), 'o', color=c, ms=10, zorder=5); a.annotate(s.replace('-', '\u2212'), (T, g(u, T)), o, textcoords='offset points', color=c, fontweight='bold'); print(g(u, T))
    a.text(4, 11.2, '$V_t$ = +99 V', color=RED); a.text(4, -9.2, '$V_t$ = \u221299 V', color=BLUE); a.text(T + 2, 12, 'load 98.1 Nm', color=GREY, va='center'); a.text(4, 1.0, 'motor: lifting', color=RED, va='bottom'); a.text(4, -17.5, 'generator: lowering', color=BLUE); a.set_xlim(-10, 140); a.set_ylim(-19.5, 13.5); a.set_xlabel('Torque (Nm)'); a.set_ylabel('Speed of the load (m/s)'); return f

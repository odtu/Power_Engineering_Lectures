"""EE361/19 and 20: introduction to power electronics, rectifiers"""
from kit import *
from matplotlib.patches import Ellipse

def area(w, h): return canvas(w, h, (0, w), (0, h))                  # drawing area in inches
def mix(d, x, y, draw):
    """circuit d with matplotlib drawing on top, in the same coordinates; x, y = visible range"""
    r = d.draw(show=False); f, ax = r.fig, r.fig.axes[0]; draw(ax)
    f.set_size_inches((x[1] - x[0]) * .5, (y[1] - y[0]) * .5); ax.set_position([0, 0, 1, 1]); ax.set_xlim(*x); ax.set_ylim(*y); ax.set_aspect('equal'); ax.axis('off'); return f

def converter(ax, x, y, w, h):
    box(ax, x, y, w, h, 'Switching\nconverter', fontsize=22)
    for q in (.82, .2):
        wire(ax, (x - 2.6, y + q * h), (x, y + q * h)); wire(ax, (x + w, y + q * h), (x + w + 2.6, y + q * h))
    ax.text(x - 2.05, y + h / 2, 'Power\ninput', ha='center', va='center', fontsize=20); ax.text(x + w + 2.05, y + h / 2, 'Power\noutput', ha='center', va='center', fontsize=20)

@fig('EE361/power_processing', 'EE463/power_processing')
def power_processing():
    f, ax = area(8.6, 4.2); converter(ax, 2.75, 1.45, 3.1, 2.6)
    wire(ax, (4.3, .1), (4.3, 1.45), head=True); ax.text(4.5, .65, 'Control input', va='center', fontsize=20); return f

@fig('EE361/power_processing_control', 'EE463/power_processing_control')
def power_processing_control():
    f, ax = area(9.4, 6.6); x, y, w, h = 3.15, 3.8, 3.1, 2.6; converter(ax, x, y, w, h)
    box(ax, x, 1.15, w, 1.15, 'Controller', fontsize=22)
    wire(ax, (4.7, 2.3), (4.7, 3.8), head=True); ax.text(4.88, 3.05, 'Control\ninput', va='center', fontsize=18)
    wire(ax, (4.7, .1), (4.7, 1.15), head=True); ax.text(4.88, .5, 'Reference', va='center', fontsize=18)
    hi, lo = y + .82 * h, y + .2 * h
    for q, end, s in ((2.45, 3.15, -1), (6.95, 6.25, 1)):
        ax.plot([q, q], [hi, lo + .15], color=GREY, lw=2.2); ax.add_patch(Arc((q, lo), .3, .3, theta1=-90, theta2=90, color=GREY, lw=2.2)); ax.plot(q, hi, 'o', color=GREY, ms=8)
        wire(ax, (q, lo - .15), (q, 1.72), (end, 1.72), color=GREY, head=True)
    ax.text(2.25, 2.7, 'Feedforward', ha='right', va='center', fontsize=18); ax.text(7.15, 2.7, 'Feedback', va='center', fontsize=18); return f

def conv_box(ax, x, y, w, h, a, b):
    ax.add_patch(Rectangle((x, y), w, h, fc='white', ec=INK, lw=2)); ax.plot([x, x + w], [y, y + h], color=INK, lw=1.6)
    ax.text(x + .27 * w, y + .78 * h, a, ha='center', va='center', fontsize=19); ax.text(x + .73 * w, y + .22 * h, b, ha='center', va='center', fontsize=19)
def slashes(ax, x, y, n=3):
    for k in range(n): ax.plot([x + k * .13 - .1, x + k * .13 + .1], [y - .17, y + .17], color=INK, lw=1.8)
def turbine(ax, x, y, r):
    for s in (1, -1): ax.add_patch(Ellipse((x, y + s * r * .54), .17, r * .98, fc=SOFT, ec=INK, lw=1.6))
    ax.add_patch(Circle((x, y), .13, fc='white', ec=INK, lw=1.8, zorder=4))
def lc_box(ax, x, y, s=.62):
    ax.add_patch(Rectangle((x, y - s / 2), s, s, fc='white', ec=INK, lw=1.6)); t = np.linspace(0, 1, 60)
    ax.plot(x + .08 + .28 * t, y + .12 + .07 * np.abs(np.sin(3 * np.pi * t)), color=INK, lw=1.4); cx = x + .47
    ax.plot([x + .36, cx, cx], [y + .12, y + .12, y - .02], color=INK, lw=1.4); ax.plot([cx, cx], [y - .09, y - .24], color=INK, lw=1.4)
    for q in (-.02, -.09): ax.plot([cx - .1, cx + .1], [y + q] * 2, color=INK, lw=1.4)

@fig('EE361/wind_turbine_power')
def wind_turbine_power():
    f, ax = area(12.8, 3.6); y = 2.1; g = dict(lw=1.8, fc='white')
    ax.plot([.45, 1.0], [y + .04] * 2, [.45, 1.0], [y - .04] * 2, color=INK, lw=1.6); ax.plot([1.75, 2.5], [y + .12] * 2, [1.75, 2.5], [y + .04] * 2, color=INK, lw=1.6)
    turbine(ax, .4, y, 1.25)
    for x, yy, r in ((1.15, y - .1, .2), (1.6, y + .1, .29)): ax.add_patch(Circle((x, yy), r, ec=INK, ls=(0, (3, 2)), **g))
    ax.text(1.35, 1.35, 'Gear', ha='center', fontsize=17)
    ax.add_patch(Circle((2.95, y), .78, ec=INK, **g)); ax.add_patch(Circle((2.95, y), .4, ec=INK, **g)); ax.text(2.95, 1.2, 'Asynchronous or\nsynchronous\ngenerator', ha='center', va='top', fontsize=17, linespacing=1.05)
    wire(ax, (3.73, y), (4.35, y), lw=2.6); slashes(ax, 3.92, y); lc_box(ax, 4.35, y); ax.text(4.66, 1.45, 'Filter', ha='center', fontsize=16)
    wire(ax, (4.97, y), (5.35, y), lw=2.6); conv_box(ax, 5.35, y - .8, 1.6, 1.6, 'AC', 'DC'); conv_box(ax, 7.95, y - .8, 1.6, 1.6, 'DC', 'AC')
    for s in (.48, -.48): wire(ax, (6.95, y + s), (7.95, y + s))
    ax.plot([7.45, 7.45], [y + .48, y + .06], [7.45, 7.45], [y - .06, y - .48], color=INK, lw=2); ax.plot([7.22, 7.68], [y + .06] * 2, [7.22, 7.68], [y - .06] * 2, color=INK, lw=2.6)
    ax.text(7.45, .95, 'Full-scale power converter', ha='center', va='top', fontsize=17)
    wire(ax, (9.55, y), (9.9, y), lw=2.6); lc_box(ax, 9.9, y); ax.text(10.21, 1.45, 'Filter', ha='center', fontsize=16); wire(ax, (10.52, y), (10.8, y), lw=2.6)
    for x in (11.3, 11.75): ax.add_patch(Circle((x, y), .5, fill=False, ec=INK, lw=2))
    ax.text(11.5, y + .72, 'Transformer', ha='center', fontsize=17); wire(ax, (12.25, y), (12.75, y), lw=2.6); slashes(ax, 12.4, y); return f

def bridge_leg(d, x, ymid, n, H=2.3, label=True, w=1.5):
    """half bridge of two IGBTs"""
    switch(d, (x, H / 2 + .0), 'igbt', h=H); switch(d, (x, -H / 2), 'igbt', h=H)
@fig('EE361/A05_back_to_back')
def back_to_back():
    d = circuit(fontsize=17); H = 2.4; X1 = (6.4, 8.6, 10.8); X2 = (15.4, 17.6, 19.8)
    for X in (X1, X2):
        for x in X: bridge_leg(d, x, 0, 0, H)
    for y in (H, -H): d += elm.Line().at((X1[0], y)).to((X2[2], y))
    c = 12.9; d += elm.Capacitor().endpoints((c, H), (c, -H)).label('$C$', loc='top', ofst=.15); pm(d, (13.6, H - .45), (13.6, -H + .45), '$V_{dc}$')
    ys = (.65, 0, -.65)
    def tap(x, y, col): d.add(elm.Dot(radius=.09).at((x, y)).color(col))
    for k, y in enumerate(ys):
        col = PHASE[k]; d += elm.Line().at((3.6, y)).to((X1[k], y)).color(col); tap(X1[k], y, col)
        d += elm.Line().at((X2[k], y)).to((21, y)).color(col); tap(X2[k], y, col)
        d += elm.Inductor(loops=3).endpoints((21, y), (22.4, y)).color(col); d += elm.Line().at((22.4, y)).to((23.4, y)).color(col)
    def more(ax):
        ax.add_patch(Circle((2.7, 0), 1.15, fc='white', ec=INK, lw=2.2, zorder=5)); ax.text(2.7, 0, 'G\n3~', ha='center', va='center', zorder=6, fontsize=19)
        for s in (1, -1): ax.add_patch(Ellipse((.2, s * 1.35), .34, 2.5, fc=SOFT, ec=INK, lw=1.6, zorder=4))
        ax.plot([.2, 1.55], [0, 0], color=INK, lw=5, zorder=3); ax.add_patch(Circle((.2, 0), .25, fc='white', ec=INK, lw=2, zorder=5))
        for x in (24.2, 25.1): ax.add_patch(Circle((x, 0), .95, fill=False, ec=INK, lw=2.2, zorder=5))
        ax.plot([26.05, 27.2], [0, 0], color=INK, lw=2.6)
        for k in range(3): ax.plot([26.25 + .24 * k, 26.55 + .24 * k], [-.32, .32], color=INK, lw=1.8)
        ax.plot([27.2, 27.2], [-1.1, 1.1], color=INK, lw=6, solid_capstyle='butt'); b = dict(ha='center', va='top', fontsize=17)
        ax.text(27.2, -1.4, 'Grid', **b); ax.text(24.65, -1.4, 'Transformer', **b); ax.text(21.7, -1.4, 'Filter', **b); ax.text(1.5, -3, 'Wind turbine\nand generator', **b)
        ax.text(8.6, -3, 'Generator-side converter\n(rectifier, AC/DC)', **b); ax.text(17.6, -3, 'Grid-side converter\n(inverter, DC/AC)', **b); ax.text(c, -3, 'DC link', **b)
        ax.annotate('', (15.3, 3.35), (10.1, 3.35), arrowprops=dict(arrowstyle='-|>', color=GREEN, lw=3, mutation_scale=22)); ax.text(12.7, 3.6, 'Power', color=GREEN, ha='center', va='bottom', fontsize=17)
    return mix(d, (-.2, 28), (-4.7, 4.5), more)

@fig('EE361/A05_hvdc')
def hvdc():
    f, ax = area(13, 4.3); y = 2.7
    for x0, s, names in ((0, 1, ('HVDC\ntransformer', 'Rectifier')), (13, -1, ('HVDC\ntransformer', 'Inverter'))):
        X = lambda q: x0 + s * q
        wire(ax, (X(.75), y), (X(2.3), y)); ax.add_patch(Circle((X(.42), y), .33, fc='white', ec=INK, lw=2)); t = np.linspace(-1, 1, 50); ax.plot(X(.42) + .2 * t, y + .12 * np.sin(np.pi * t), color=INK, lw=1.8)
        ax.plot([X(1.15)] * 2, [y - 1.1, y + 1.1], color=INK, lw=8, solid_capstyle='butt')
        ax.add_patch(Rectangle((min(X(1.75), X(4.65)), y - .62), 2.9, 1.24, fc=SOFT, ec=INK, lw=1.6, zorder=0))
        for q in (2.6, 2.95): ax.add_patch(Circle((X(q), y), .34, fill=False, ec=INK, lw=2))
        wire(ax, (X(3.29), y), (X(3.9), y)); wire(ax, (X(3.95), y), (X(5.4), y), color=RED)
        a = 3.72 if s > 0 else 13 - 4.17                                        # both valves conduct in the direction of the line current
        ax.add_patch(Polygon([(a, y + .27), (a, y - .27), (a + .45, y)], fc='white', ec=RED, lw=2.2, zorder=4)); ax.plot([a + .45] * 2, [y - .28, y + .28], color=RED, lw=2.6, zorder=4); ax.plot([a + .45, a + .68], [y - .06, y - .3], color=RED, lw=2, zorder=4)
        ax.text(X(2.5), 3.5, names[0], ha='center', va='bottom', fontsize=16, linespacing=1); ax.text(X(4.1), 3.5, names[1], ha='center', va='bottom', fontsize=16)
        ax.text(X(3.2), 1.9, 'Converter station', ha='center', va='top', fontsize=17); ax.text(X(.95), 1.4, 'AC system at\nthe terminal', ha='center', va='top', fontsize=17, linespacing=1.05)
    wire(ax, (5.4, y), (7.6, y), color=RED); wire(ax, (5.9, y + .35), (7.1, y + .35), color=RED, head=True); ax.text(6.5, y + .48, '$I_d$', color=RED, ha='center', va='bottom', fontsize=19); ax.text(6.5, y - .25, 'Overhead line\n(DC)', ha='center', va='top', fontsize=17); return f

@fig('EE361/A05_power_frequency')
def power_frequency():
    f, ax = plot(10, 6.9, 'Operation frequency (Hz)', 'Capacity (W)'); ax.set_xscale('log'); ax.set_yscale('log'); ax.set_xlim(10, 1e6); ax.set_ylim(10, 1e8); ax.minorticks_off()
    P = lambda pts, col, name, at, z=2: (ax.add_patch(Polygon([(10 ** a, 10 ** b) for a, b in pts], fc=col, ec=INK, lw=1.3, alpha=1, zorder=z)), ax.text(10 ** at[0], 10 ** at[1], name, ha='center', va='center', fontsize=19, zorder=9))
    R = lambda x0, x1, y0, y1: [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    P(R(1, 2.87, 2.16, 7.1), '#fbeeb0', 'SCR', (1.7, 4.65)); P(R(2.02, 2.97, 5.9, 7.35), '#c3cff0', 'GTO', (2.45, 6.72), 3); P(R(2.9, 3.42, 6.2, 6.9), '#eccdf0', 'IEGT', (3.16, 6.57), 5); P(R(2.55, 4.0, 5.5, 6.3), '#f3c2bd', 'Press-pack IGBT', (3.27, 5.9), 4)
    P(R(2.33, 3.6, 2.05, 3.45), '#c8e6c9', 'Bipolar', (2.97, 2.75), 3); P(R(2.87, 4.45, 3.25, 5.5), '#cfeaf1', 'IGBT', (3.65, 4.4), 4); P([(3.92, 1), (5.6, 1), (5.6, 1.77), (4.98, 3.63), (3.92, 3.63)], '#d9d4ec', 'MOSFET', (4.68, 2.2), 3)
    def to(text, at, *tips, ha='left'):
        ax.text(10 ** at[0], 10 ** at[1], text, ha=ha, va='center', fontsize=16, zorder=9)
        for (x, y), (x0, y0) in tips: ax.annotate('', (10 ** x, 10 ** y), (10 ** x0, 10 ** y0), arrowprops=dict(arrowstyle='-|>', color='#444', lw=1.2, mutation_scale=14, shrinkA=0, shrinkB=0), zorder=8)
    to('Power control,\nHVDC, FACTS', (1.12, 7.62), ((1.5, 6.1), (1.55, 7.33)), ((2.2, 6.95), (1.95, 7.36)))
    to('Motor control', (4.35, 7.62), ((2.85, 7.12), (4.28, 7.62)), ((3.32, 6.78), (4.3, 7.56)), ((3.77, 6.2), (4.4, 7.42)), ((2.4, 4.8), (4.32, 7.48)), ((3.98, 5.35), (4.5, 7.4)))
    to('UPS', (4.72, 5.6), ((4.1, 5.22), (4.69, 5.55))); to('Robot, welder', (4.72, 4.87), ((4.25, 4.55), (4.69, 4.85))); to('Automotive', (4.72, 4.3), ((4.3, 4.22), (4.69, 4.3)), ((4.62, 3.45), (4.75, 4.12)))
    to('SMPS', (5.15, 3.68), ((4.88, 3.15), (5.13, 3.6))); to('Audio, VCR', (5.42, 2.98), ((5.2, 2.56), (5.4, 2.93))); to('Air conditioner', (2.7, 1.45), ((2.8, 2.3), (2.95, 1.65)), ((3.7, 3.65), (3.1, 1.65))); return f

@fig('EE361/rectifier_block', 'EE463/rectifier_block', 'EE464/rectifier_block')
def rectifier_block():
    d = circuit(fontsize=22); d += elm.Rect(corner1=(4.6, -1.05), corner2=(6.7, 1.05)).at((0, 0)); d += elm.Diode().endpoints((5.65, -.85), (5.65, .85)).scale(1.5)
    d += elm.SourceSin().endpoints((.7, -.65), (.7, .65)).scale(1.3); d += elm.Label().at((.7, -1.25)).label('$v_s$', color=BLUE, halign='center', valign='center'); d += elm.Line().at((1.35, 0)).to((4.6, 0))
    d += elm.Line().at((5.65, 1.05)).to((5.65, 2.4)); d += elm.Line().at((5.65, -1.05)).to((5.65, -2.4))
    for y in (2.4, -2.4): d += elm.Arrow().at((9.6, y)).to((12.4, y)); d += elm.Line().at((5.65, y)).to((9.6, y)); d += elm.Dot().at((9.6, y))
    d += elm.Capacitor().endpoints((9.6, 2.4), (9.6, -2.4)); pm(d, (8.4, 1.8), (8.4, -1.8), '$v_d$')
    d += elm.Arrow().at((2.2, .5)).to((3.8, .5)).color(RED).label('$i_s$', color=RED); d += elm.Arrow().at((6.8, 2.9)).to((8.4, 2.9)).color(RED).label('$i_d$', color=RED); return d

def lobes(ax, x0, y0, w, h, f, n, col=BLUE):
    """n half waves of f starting at (x0, y0), each w wide"""
    t = np.linspace(0, n * np.pi, 600); y = f(t); X = x0 + t / np.pi * w; ax.plot(X, y0 + h * y, color=col, lw=2.6); ax.fill_between(X, y0, y0 + h * y, color=col, alpha=.15, lw=0)
@fig('EE361/single_phase_half_wave_rectifier')
def half_wave():
    d = circuit(fontsize=22); d += elm.SourceSin().endpoints((0, 0), (0, 4.4)).label('AC supply\n$v_s$', color=BLUE, ofst=.15); d += elm.Diode().endpoints((0, 4.4), (5.6, 4.4)).scale(1.6); d += elm.Label().at((2.8, 5.2)).label('Diode', halign='center', valign='center')
    d += elm.Resistor().endpoints((5.6, 4.4), (5.6, 0)).label('$R_L$', loc='bottom', ofst=.25); d += elm.Line().at((5.6, 0)).to((0, 0))
    for y in (4.4, 0): d += elm.Dot(open=True).at((5.6, y))
    d += elm.Arrow().at((2.1, 3.75)).to((3.5, 3.75)).color(RED).label('$i$', loc='bottom', color=RED); pm(d, (4.75, 3.7), (4.75, .7), '$v_o$')
    def more(ax):
        x, w = 8.8, 1.7
        lobes(ax, x, 3.35, w, 1.35, np.sin, 4); lobes(ax, x, .4, w, 1.35, lambda t: np.clip(np.sin(t), 0, 1), 4)
        for y in (3.35, .4): ax.annotate('', (x + 4.35 * w, y), (x, y), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.4, mutation_scale=15, shrinkA=0, shrinkB=0)); ax.text(x + 4.42 * w, y - .1, '$t$', va='top', ha='center', fontsize=22)
        for k in range(5): ax.plot([x + k * w] * 2, [.4, 3.35], color=GREY, lw=1.1, ls=(0, (4, 4)), zorder=0)
        for k in range(4): ax.text(x + (k + .5) * w, 3.35 + (.5 if k % 2 == 0 else -.5), '+' if k % 2 == 0 else '\u2212', ha='center', va='center', fontsize=23)
        for k in (0, 2): ax.text(x + (k + .5) * w, .9, '+', ha='center', va='center', fontsize=23)
        ax.text(x - .2, 3.9, '$v_s$', color=BLUE, ha='right', va='center', fontsize=23); ax.text(x - .2, 1.1, '$v_o$', color=BLUE, ha='right', va='center', fontsize=23)
        ax.text(x + 2 * w, -.2, 'Rectified output waveform:\nno negative half-cycle', ha='center', va='top', fontsize=22)
    return mix(d, (-3.1, 17), (-1.8, 5.6), more)

@fig('EE361/single_phase_full_wave_rectifier')
def full_wave():
    d = circuit(fontsize=19); a, b = 3, 6.2
    for x, up, lo in ((a, '$D_1$', '$D_2$'), (b, '$D_3$', '$D_4$')):
        d += elm.Diode().endpoints((x, 0), (x, 2.8)).scale(1.5).label(lo, loc='bottom', ofst=.3); d += elm.Diode().endpoints((x, 4.2), (x, 7)).scale(1.5).label(up, loc='bottom', ofst=.3); d += elm.Line().at((x, 2.8)).to((x, 4.2))
    for y in (0, 7): d += elm.Line().at((a, y)).to((9.6, y)); d += elm.Dot().at((b, y)); d += elm.Dot(open=True).at((9.6, y)).label('A' if y else 'B', loc='right', color=RED)
    d += elm.Resistor().endpoints((9.6, 7), (9.6, 0)).label('$R_L$', loc='bottom', ofst=.25)
    d += elm.Dot().at((a, 4.2)); d += elm.Dot().at((b, 2.8)); d += elm.Line().at((0, 4.2)).to((a, 4.2)); d += elm.Line().at((0, 2.8)).to((a - .25, 2.8)); d += elm.Arc2(arrow=None, k=-.9).at((a - .25, 2.8)).to((a + .25, 2.8)); d += elm.Line().at((a + .25, 2.8)).to((b, 2.8))
    d += elm.SourceSin().endpoints((0, 2.8), (0, 4.2)).label('AC supply\n$V_{IN}$', color=BLUE, ofst=.2)
    d += elm.Arrow().at((8.2, 4.6)).to((8.2, 2.4)).color(RED).label('$i$', color=RED, loc='top'); d += elm.Label().at((9.2, 5.6)).label('+', color=BLUE); d += elm.Label().at((9.2, 1.4)).label('\u2212', color=BLUE); d += elm.Label().at((8, 7.5)).label('$V_{OUT}$', color=BLUE); return d

@fig('EE361/single_phase_full_wave_rectifier_out')
def full_wave_out():
    f, (a, b) = waves(2, w=8.4, h=3.2, ratios=[2, 1.15]); t = np.linspace(0, 4 * np.pi, 1200); f.subplots_adjust(hspace=.22)
    for ax, y, n in ((a, np.sin(t), '$V_{IN}$'), (b, np.abs(np.sin(t)), '$V_{OUT}$')):
        ax.plot(t, y, color=BLUE); shade(ax, t, y, color=BLUE, alpha=.14); axis(ax, '', '', x=(0, 4 * np.pi), y=(y.min(), 1)); ax.annotate('$t$', (4.2 * np.pi, 0), (8, 0), textcoords='offset points', ha='left', va='center'); ax.text(3.5 * np.pi, 1.06, n, color=BLUE, ha='center', va='bottom', fontsize=20); ymark(ax, 1, r'$+A_{max}$'); ax.plot([0, 4 * np.pi], [1, 1], color=GREY, lw=1.1, ls=(0, (4, 4)), zorder=0)
        for k in range(1, 5): ax.plot([k * np.pi] * 2, [y.min(), 1], color=GREY, lw=1.1, ls=(0, (4, 4)), zorder=0)
        for k in range(4): s = 1 if ax is b or k % 2 == 0 else -1; ax.text((k + .5) * np.pi, .5 * s, '+' if s > 0 else '\u2212', ha='center', va='center', fontsize=20)
    ymark(a, -1, r'$-A_{max}$', x1=4 * np.pi)
    for k, n in enumerate((r'$\pi$', r'$2\pi$', r'$3\pi$', r'$4\pi$'), 1): a.annotate(n, (k * np.pi, 0), (7 if k % 2 == 0 else -9, -13) , textcoords='offset points', ha='left' if k % 2 == 0 else 'right', va='center')
    xmarks(b, {k * np.pi: n for k, n in ((1, r'$\pi$'), (2, r'$2\pi$'), (3, r'$3\pi$'), (4, r'$4\pi$'))}); return f

@fig('EE361/single_rectified')
def single_rectified():
    f, ax = plt.subplots(figsize=(9.6, 5.4)); ax.spines[:].set_visible(False); ax.set_xticks([]); ax.set_yticks([]); t = np.linspace(0, 2 * np.pi, 900)
    ax.plot(t, np.abs(np.sin(t)), color=BLUE, lw=4); ax.plot(t, np.sin(t), color=BLUE, lw=1.6, ls=(0, (6, 4))); ax.plot(t, -np.sin(t), color=RED, lw=1.6, ls=(0, (6, 4)))
    shade(ax, t[t <= np.pi], np.sin(t[t <= np.pi]), color=BLUE, alpha=.13); axis(ax, '', '', x=(0, 2 * np.pi), y=(-1, 1)); av = 2 / np.pi; ax.annotate(r'$\omega t$', (2.1 * np.pi, 0), (8, 0), textcoords='offset points', ha='left', va='center')
    ax.plot([0, 2 * np.pi], [av, av], color=GREEN, lw=2.4, ls=(0, (8, 4))); ymark(ax, av, '$V_{DC}$', color=GREEN); ymark(ax, 1, r'$\sqrt{2}\,V_{ph}$', x1=1.5 * np.pi); ax.text(.5 * np.pi, .28, 'Area of one\nhalf period', ha='center', va='center')
    ax.text(1.5 * np.pi, -.86, '$v_s$', color=BLUE, ha='center', va='center', fontsize=20); ax.text(.5 * np.pi, -.86, '$-v_s$', color=RED, ha='center', va='center', fontsize=20)
    for x, n in ((np.pi, r'$\pi$'), (2 * np.pi, r'$2\pi$')): ax.annotate(n, (x, 0), (0, -14) if x < 4 else (8, 8), textcoords='offset points', ha='center', va='top' if x < 4 else 'bottom')
    return f

@fig('EE361/three_phase_full_wave_rectifier')
def three_phase_bridge():
    d = circuit(fontsize=19); X = (4, 6.8, 9.6); ys = (4.4, 3.5, 2.6)
    for k, x in enumerate(X):
        d += elm.Diode().endpoints((x, 0), (x, 2)).scale(1.4).label(f'$D_{2 * k + 2}$', loc='bottom', ofst=.3); d += elm.Diode().endpoints((x, 5), (x, 7)).scale(1.4).label(f'$D_{2 * k + 1}$', loc='bottom', ofst=.3); d += elm.Line().at((x, 2)).to((x, 5))
        y, q = ys[k], 1.9; d += elm.Line().at((.2, y)).to((q, y)).color(PHASE[k]); d += elm.Dot().at((x, y)).color(PHASE[k])
        for x1 in X[:k]: d += elm.Line().at((q, y)).to((x1 - .22, y)).color(PHASE[k]); d += elm.Arc2(arrow=None, k=-.9).at((x1 - .22, y)).to((x1 + .22, y)).color(PHASE[k]); q = x1 + .22
        d += elm.Line().at((q, y)).to((x, y)).color(PHASE[k]); d += elm.Label().at((-.1, y)).label('$V_%s$' % 'ABC'[k], color=PHASE[k], halign='right', valign='center')
    for y in (0, 7): d += elm.Line().at((4, y)).to((13.4, y)); [d.add(elm.Dot().at((x, y))) for x in X[1:]]
    d += (R := elm.Resistor().endpoints((13.4, 7), (13.4, 0)).label('$R_{LOAD}$', loc='bottom', ofst=.25)); d += current(R, '$I_{DC}$'); pm(d, (12.3, 5.7), (12.3, 1.4), '$V_{DC}$')
    def more(ax):
        t = np.linspace(0, 1, 60)
        for k, y in enumerate(ys): ax.plot(.6 + 1.0 * t, y + .3 * np.sin(2 * np.pi * t), color=PHASE[k], lw=2)
        ax.text(-1.2, 3.5, '3-phase\n3-wire\nAC supply', ha='right', va='center', fontsize=18)
    return mix(d, (-4, 15.8), (-.4, 7.4), more)

LL = [('AB', 60), ('AC', 120), ('BC', 180), ('BA', 240), ('CA', 300), ('CB', 360)]      # angle of the maximum when v_A = sin(wt)
@fig('EE361/three_phase_full_wave_rectifier_out')
def three_phase_out():
    f, (a, b) = waves(2, w=10, h=3.7, ratios=[1.7, 1]); f.subplots_adjust(hspace=.12); t = np.linspace(0, 600, 2401); r = np.radians
    for k in range(3): a.plot(t, np.sin(r(t - 120 * k)), color=PHASE[k])
    axis(a, '', 'time', x=(0, 600), y=(-1, 1.45)); ymark(a, 1, '$+V_L$', x1=600); ymark(a, -1, '$-V_L$', x1=600); ymark(a, 0, '0')
    for x, k in ((90, 0), (210, 1), (330, 2), (450, 0), (570, 1)): a.text(x, 1.04, 'ABC'[k], color=PHASE[k], ha='center', va='bottom', fontsize=20)
    a.plot([360, 360], [-.08, 1.52], color=GREY, lw=1.2); dim(a, 0, 360, 1.4, 'Period $T$')
    for x in range(90, 541, 90): a.plot([x, x], [-.03, .03], color=INK, lw=1.2); a.annotate(f'{x}\u00b0', (x, 0), (0, -5 if x in (90, 270, 450) else 5), textcoords='offset points', ha='center', va='top' if x in (90, 270, 450) else 'bottom', fontsize=15, bbox=dict(fc='white', ec='none', pad=.6, alpha=.8))
    s3 = 1; ll = [np.cos(r(t - p)) for _, p in LL]; top = np.max(ll, axis=0)
    for y in ll: b.plot(t, np.where(y >= 0, y, np.nan), color=GREY, lw=1.2, ls=(0, (4, 3)))
    b.plot(t, top, color=INK, lw=3); shade(b, t[(t >= 30) & (t <= 90)], top[(t >= 30) & (t <= 90)], color=BLUE, alpha=.15); axis(b, '$V_{DC}$', 'time', x=(0, 600), y=(0, 1.2)); ymark(b, 0, '0')
    for k, x in enumerate(range(60, 601, 60)): n = LL[k % 6][0]; b.text(min(x, 592), 1.05, '$V_{%s}$' % n, ha='center', va='bottom', fontsize=18)
    m = 3 / np.pi; b.plot([0, 600], [m, m], color=GREEN, lw=1.8, ls=(0, (7, 3))); b.annotate('', (616, m), (616, 0), arrowprops=dict(arrowstyle='<|-|>', color=GREEN, lw=1.3, mutation_scale=12, shrinkA=0, shrinkB=0)); b.annotate('average\n$V_{DC}$', (622, .5), color=GREEN, va='center', annotation_clip=False, fontsize=16)
    for x in range(30, 571, 60): a.plot([x, x], [-1.2, 1], color=LIGHT, lw=1.1, ls=(0, (4, 4)), zorder=0); b.plot([x, x], [0, 1.25], color=LIGHT, lw=1.1, ls=(0, (4, 4)), zorder=0); b.annotate(f'{x}\u00b0', (x, 0), (0, -5), textcoords='offset points', ha='center', va='top', fontsize=15)
    b.annotate('', (90, -.36), (30, -.36), arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=1.2, mutation_scale=11, shrinkA=0, shrinkB=0), annotation_clip=False); b.annotate('60\u00b0', (60, -.4), ha='center', va='top', fontsize=15, annotation_clip=False); return f

@fig('EE361/3phase_full', 'EE463/3phase_full')
def six_line_voltages():
    f, ax = plt.subplots(figsize=(11.5, 5.6)); ax.spines[:].set_visible(False); ax.set_xticks([]); ax.set_yticks([]); t = np.linspace(0, 720, 2881); C = {'AB': RED, 'BC': ORANGE, 'CA': BLUE}
    for x in range(0, 721, 60): ax.plot([x, x], [-1, 1], color=SOFT, lw=1.2, zorder=0)
    for y in (-1, -.5, .5, 1): ax.plot([0, 720], [y, y], color=SOFT, lw=1.2, zorder=0)
    for n, p in LL:
        c = C.get(n) or C[n[::-1]]; ax.plot(t, np.cos(np.radians(t - p)), color=c, lw=2.2, ls='-' if n in C else (0, (6, 3)))
        for q in (p, p + 360):
            if q <= 720: ax.text(q, 1.03, '$v_{%s}$' % n.lower(), color=c, ha='center', va='bottom', fontsize=20)
    axis(ax, '', x=(0, 720), y=(-1, 1.1))
    for q, n in ((180, r'$\pi$'), (360, r'$2\pi$'), (540, r'$3\pi$'), (720, r'$4\pi$')): ax.annotate(n, (q, 0), (0, -4), textcoords='offset points', ha='center', va='top', bbox=dict(fc='white', ec='none', pad=.6, alpha=.8))
    return f

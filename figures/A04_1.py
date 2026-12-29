"""Package A04, circuits: DC machine connections, braking circuits, PWM, power flow, families of motors"""
from kit import *
from schemdraw.segments import SegmentCircle, SegmentPoly, Segment
from matplotlib.patches import Ellipse, FancyArrow

def L(d, *p, color=INK):
    for a, b in zip(p[:-1], p[1:]): d.add(elm.Line().at(a).to(b).color(color))
def machine(d, x, y0, y1, text='', r=.62, label=None, pm=False, loc='left', yc=None):
    """armature on a vertical wire from (x, y0) up to (x, y1): circle with two brushes"""
    y = (y0 + y1) / 2 if yc is None else yc; e = elm.Element(); b = .2; h = .24
    for s in (1, -1): e.segments.append(SegmentPoly([(x - b, y + s * (r - .05)), (x + b, y + s * (r - .05)), (x + b, y + s * (r + h)), (x - b, y + s * (r + h))], fill=INK, color=INK, lw=1))
    e.segments.append(SegmentCircle((x, y), r, fill='white', color=INK, lw=2.2)); d.add(e.at((0, 0)).theta(0))
    L(d, (x, y0), (x, y - r - h)); L(d, (x, y + r + h), (x, y1))
    if text: d.add(elm.Label().at((x, y)).label(text, halign='center', valign='center', fontsize=FS + 3))
    s = -1 if loc == 'left' else 1
    if pm: d.add(elm.Label().at((x + s * .5, y + r + .22)).label('+', halign='center', valign='center', color=BLUE)); d.add(elm.Label().at((x + s * .5, y - r - .22)).label('\u2212', halign='center', valign='center', color=BLUE))
    if label: d.add(elm.Label().at((x + s * (r + .15), y)).label(label, halign='right' if s < 0 else 'left', valign='center', color=BLUE))
def text(d, x, y, t, color=INK, h='center', v='center', fs=FS): d.add(elm.Label().at((x, y)).label(t, halign=h, valign=v, color=color, fontsize=fs))
def term(d, *pts):
    for p in pts: d.add(elm.Dot(open=True, radius=.11).at(p))
def ind(d, a, b, loops=4):
    """inductor that fills the whole length from a to b; its humps are to the left of the direction a -> b"""
    a, b = np.array(a, float), np.array(b, float); q = np.hypot(*(b - a)); u = (b - a) / q; n = np.array([-u[1], u[0]]); r = q / loops / 2; t = np.linspace(np.pi, 0, 24); e = elm.Element()
    e.segments.append(Segment([tuple(a + u * ((2 * k + 1) * r + r * np.cos(w)) + n * min(r, .3) * np.sin(w)) for k in range(loops) for w in t], color=INK, lw=2.2)); d.add(e.at((0, 0)).theta(0))
def res(d, a, b): r = elm.Resistor().endpoints(a, b); d.add(r); return r
def arr(d, a, b, color=RED):
    """current arrow head in the middle of a wire from a to b"""
    a, b = np.array(a, float), np.array(b, float); u = (b - a) / np.hypot(*(b - a)); n = np.array([-u[1], u[0]]); c = (a + b) / 2; e = elm.Element()
    e.segments.append(SegmentPoly([tuple(c + .2 * u), tuple(c - .16 * u + .15 * n), tuple(c - .16 * u - .15 * n)], fill=color, color=color)); d.add(e.at((0, 0)).theta(0))

@fig('EE361/dc_machine_types')
def types():
    d = circuit(); H = 4; r = .8; T = -1.5; y1, y0 = H / 2 + .8, H / 2 - .8
    M = lambda x: machine(d, x, 0, H, '$\\mathbf{M}$', r=r); dot = lambda *p: [d.add(elm.Dot(radius=.09).at(q)) for q in p]
    x = 0; term(d, (x, H), (x, 0)); L(d, (x + .11, H), (x + .3, H)); ind(d, (x + .3, H), (x + 1.9, H)); L(d, (x + 1.9, H), (x + 2.3, H)); M(x + 2.3); L(d, (x + .11, 0), (x + 2.3, 0)); text(d, x + 1.4, T - .2, 'series-wound', v='base')
    x = 5; term(d, (x, H), (x, 0)); L(d, (x + .11, H), (x + 3.4, H), (x + 3.4, y1)); L(d, (x + .11, 0), (x + 3.4, 0), (x + 3.4, y0)); M(x + 1.9); ind(d, (x + 3.4, y0), (x + 3.4, y1)) ; dot((x + 1.9, 0), (x + 1.9, H)); text(d, x + 1.8, T - .2, 'shunt-wound', v='base')
    x = 10.8; term(d, (x, H), (x, 0)); L(d, (x + .11, H), (x + .5, H)); ind(d, (x + .5, H), (x + 2.1, H)); L(d, (x + 2.1, H), (x + 2.5, H)); M(x + 2.5); L(d, (x + .11, 0), (x + 4, 0), (x + 4, y0)); ind(d, (x + 4, y0), (x + 4, y1)); L(d, (x + 4, y1), (x + 4, H + .9), (x + .3, H + .9), (x + .3, H)); dot((x + .3, H), (x + 2.5, 0)); text(d, x + 1.9, T, 'compound-wound', v='base')
    x = 18.3; term(d, (x, H), (x, 0), (x, H + .9), (x, -.7)); L(d, (x + .11, H), (x + 1.9, H)); M(x + 1.9); L(d, (x + .11, 0), (x + 1.9, 0)); L(d, (x + .11, H + .9), (x + 3.4, H + .9), (x + 3.4, y1)); ind(d, (x + 3.4, y0), (x + 3.4, y1)); L(d, (x + 3.4, y0), (x + 3.4, -.7), (x + .11, -.7)); text(d, x + 1.8, T, 'separately-excited', v='base')
    return d

def braking(plug):
    d = circuit(); H = 5; A = 3.9; F = 5.6; B = 7.6
    machine(d, A, 0, H, pm=True, r=.75); text(d, A + .95, H / 2, '$E_a$', BLUE, 'left')
    for p in ((A, H), (A, 0), (F, H), (F, 0)): d.add(elm.Dot().at(p))
    text(d, A, H + .5, '$A_1$'); text(d, A, -.5, '$A_2$'); text(d, F, H + .5, '$F_1$'); text(d, F, -.5, '$F_2$')
    if plug:
        L(d, (0, H), (.8, H)); r = res(d, (.8, H), (3, H)); text(d, 1.9, H - .6, '$R_B$'); L(d, (3, H), (A, H)); L(d, (0, 0), (A, 0)); arr(d, (1.2, 0), (2.6, 0)); text(d, 1.9, .5, '$I_a$', RED)
        L(d, (0, H), (0, H / 2 + .16)); L(d, (0, 0), (0, H / 2 - .16)); d.add(elm.Line().at((-.25, H / 2 + .16)).to((.25, H / 2 + .16))); d.add(elm.Line().at((-.5, H / 2 - .16)).to((.5, H / 2 - .16)))
        text(d, .55, H / 2 + .55, '\u2212', BLUE); text(d, .75, H / 2 - .55, '+', BLUE); text(d, -.75, H / 2, '$V$', BLUE)
    else:
        L(d, (0, H), (A, H)); L(d, (0, 0), (A, 0)); L(d, (0, H), (0, 3.6)); res(d, (0, 3.6), (0, 1.4)); L(d, (0, 1.4), (0, 0)); text(d, .5, H / 2, '$R_B$', h='left'); arr(d, (2.6, H), (1.2, H)); text(d, 1.9, H - .5, '$I_a$', RED)
    L(d, (F, H), (F, 3.6)); ind(d, (F, 3.6), (F, 1.4), 5); L(d, (F, 1.4), (F, 0)); L(d, (F, H), (B, H), (B, H / 2 + .16)); L(d, (F, 0), (B, 0), (B, H / 2 - .16)); arr(d, (B - .3, H), (F + .3, H)); text(d, (F + B) / 2, H - .5, '$I_f$', RED)
    d.add(elm.Line().at((B - .5, H / 2 + .16)).to((B + .5, H / 2 + .16))); d.add(elm.Line().at((B - .25, H / 2 - .16)).to((B + .25, H / 2 - .16))); text(d, B - .5, H / 2 + .6, '+', BLUE); text(d, B - .5, H / 2 - .55, '\u2212', BLUE)
    return d
@fig('EE361/dynamic_braking')
def dyn(): return braking(False)
@fig('EE361/A04_plugging_circuit')
def plug(): return braking(True)

@fig('EE361/A04_series_generator')
def series_gen():
    d = circuit(); X = 5
    term(d, (0, 3.4), (0, 1.6)); L(d, (.11, 3.4), (1.6, 3.4), (1.6, 5), (X, 5), (X, 4.75)); ind(d, (X, 4.75), (X, 3.15)); machine(d, X, 0, 3.15, r=.65, yc=1.55); L(d, (.11, 1.6), (1.6, 1.6), (1.6, 0), (X, 0))
    text(d, X - .5, 3.95, 'Series\nfield', h='right'); text(d, .45, 2.5, 'Generator\noutput', h='left'); arrow(d, (.3, 2.5), (-1, 2.5)); text(d, -1.2, 2.5, 'To\nload\ncircuit', h='right')
    text(d, 3.0, .75, 'Armature'); arrow(d, (3.75, .95), (4.3, 1.3)); return d
@fig('EE361/A04_series_motor')
def series_mot():
    d = circuit(); X = 5.6
    term(d, (0, 5), (0, 0)); L(d, (.11, 5), (X, 5), (X, 4.75)); arr(d, (.6, 5), (1.6, 5)); text(d, 1.1, 5.45, '$I_a = I_f$', RED); ind(d, (X, 4.75), (X, 3.15)); machine(d, X, 0, 3.15, r=.65, yc=1.55, pm=True, label='$E_a$', loc='right'); L(d, (.11, 0), (X, 0))
    text(d, X - .5, 3.95, 'Series field\n$R_f$', h='right'); text(d, 3.1, 1.6, 'Armature\n$R_a$'); arrow(d, (4.1, 1.6), (4.85, 1.6)); pm(d, (0, 4.45), (0, .5), '$V_t$'); return d
@fig('EE361/A04_shunt_generator')
def shunt_gen():
    d = circuit(); X = 5.4; S = 3; H = 5
    term(d, (0, 3.2), (0, 1.8)); L(d, (.11, 3.2), (.9, 3.2), (.9, H), (X, H)); L(d, (.11, 1.8), (.9, 1.8), (.9, 0), (X, 0)); L(d, (S, H), (S, 3.5)); ind(d, (S, 3.5), (S, 1.5)); L(d, (S, 1.5), (S, 0)); machine(d, X, 0, H, r=.7)
    for y in (0, H): d.add(elm.Dot(radius=.12).at((S, y)))
    text(d, .35, 2.5, 'Generator\noutput', h='left'); text(d, S + .5, 2.5, 'Shunt\nfield', h='left'); text(d, 4.05, .55, 'Armature'); arrow(d, (4.5, .85), (4.95, 1.75)); return d
@fig('EE361/A04_shunt_motor')
def shunt_mot():
    d = circuit(); X = 6; S = 3.2; H = 5
    term(d, (0, H), (0, 0)); L(d, (.11, H), (X, H)); L(d, (.11, 0), (X, 0)); L(d, (S, H), (S, 3.5)); ind(d, (S, 3.5), (S, 1.5)); L(d, (S, 1.5), (S, 0)); machine(d, X, 0, H, r=.7, pm=True, label='$E_a$', loc='right')
    for y in (0, H): d.add(elm.Dot(radius=.12).at((S, y)))
    arr(d, (1, H), (2, H)); text(d, 1.5, H + .45, '$I_t$', RED); arr(d, (4.1, H), (5.1, H)); text(d, 4.6, H + .45, '$I_a$', RED); arr(d, (S, 4.7), (S, 3.9)); text(d, S + .35, 4.25, '$I_f$', RED, 'left')
    text(d, S + .5, 2.5, 'Shunt\nfield', h='left'); text(d, 4.45, .55, 'Armature'); arrow(d, (4.95, .85), (5.45, 1.7)); pm(d, (0, 4.45), (0, .5), '$V_t$'); return d
@fig('EE361/A04_compound')
def compound():
    d = circuit(); X = 6; S = 3; H = 6
    term(d, (0, 3.7), (0, 2.3)); L(d, (.11, 3.7), (.9, 3.7), (.9, H), (X, H), (X, 5.6)); L(d, (.11, 2.3), (.9, 2.3), (.9, 0), (X, 0)); L(d, (S, H), (S, 4)); ind(d, (S, 4), (S, 2)); L(d, (S, 2), (S, 0)); ind(d, (X, 5.6), (X, 4)); machine(d, X, 0, 4, r=.7, yc=2.1)
    for y in (0, H): d.add(elm.Dot(radius=.12).at((S, y)))
    text(d, .35, 3, 'Generator\noutput', h='left'); text(d, S + .5, 3, 'Shunt\nfield', h='left'); text(d, X - .45, 4.8, 'Series\nfield', h='right'); text(d, 4.55, .75, 'Armature'); arrow(d, (5.05, 1.02), (5.45, 1.5)); return d

@fig('EE361/A04_pwm_duty')
def pwm_duty():
    f = plt.figure(figsize=(12, 6.2)); ax = f.add_axes([0, 0, .42, 1]); ax.set_xlim(0, 6); ax.set_ylim(0, 6 * 6.2 / 5.04); ax.set_aspect('equal'); ax.axis('off')
    y0, y1, x0, x1 = 2, 5.4, 1.1, 5.0
    wire(ax, (x0, 3.95), (x0, y1), (2.5, y1)); wire(ax, (3.6, y1), (x1, y1), (x1, 4.3)); wire(ax, (x1, 3.1), (x1, y0), (x0, y0), (x0, 3.45))
    for y, w in ((3.95, .42), (3.78, .2), (3.62, .42), (3.45, .2)): wire(ax, (x0 - w, y), (x0 + w, y))
    ax.text(x0 - .55, 4.1, '+', color=BLUE, ha='center'); ax.text(x0 + .6, 3.7, 'BAT1\n9 V', va='center', fontsize=15)
    for x in (2.55, 3.55): ax.add_patch(Circle((x, y1), .08, fc='white', ec=INK, lw=2, zorder=4))
    wire(ax, (2.6, y1 + .06), (3.45, y1 + .5)); ax.annotate('', (3.1, y1 + .4), (3.1, y1 + 1.0), arrowprops=dict(arrowstyle='<|-|>', color=GREY, lw=1.4))
    q = np.array([(0, 0), (.25, 0), (.25, .3), (.5, .3), (.5, 0), (.75, 0), (.75, .3), (1, .3), (1, 0), (1.25, 0)]) + (2.5, y1 + 1.15); ax.plot(q[:, 0], q[:, 1], color=INK, lw=2)
    ax.add_patch(Circle((x1, 3.7), .6, fc='white', ec=INK, lw=2.2, zorder=3)); ax.text(x1, 3.7, 'M', ha='center', va='center', zorder=4, fontsize=20)
    for y in (4.36, 3.04): ax.add_patch(Rectangle((x1 - .17, y - .1), .34, .2, fc=INK, zorder=2))
    b = f.add_axes([.45, 0, .55, 1]); b.axis('off'); b.set_xlim(-1.3, 11.6); b.set_ylim(-.6, 10); T = 1.8
    for k, D in enumerate((1, .8, .5, .2, 0)):
        y = 8.4 - 2 * k; t = np.linspace(0, 9, 4001); s = np.where((t % T) < D * T - 1e-9, 1.1, 0) if D else 0 * t
        if D == 1: s = np.full_like(t, 1.1); s[0] = 0
        b.plot([0, 9.2], [y, y], color=LIGHT, lw=1); b.plot(t, y + s, color=BLUE, lw=2.4); b.plot([0, 9], [y + 1.1 * D] * 2, color=RED, lw=1.6, ls=(0, (5, 4)))
        b.text(-.2, y + 1.1, 'on', ha='right', va='center', fontsize=15); b.text(-.2, y, 'off', ha='right', va='center', fontsize=15); b.text(9.5, y + .55, f'{int(D * 100)} %', va='center')
    b.text(4.5, -.5, 'dashed: average voltage', color=RED, ha='center', fontsize=15); return f

@fig('EE361/A04_hbridge_pwm')
def hbridge_pwm():
    f, ax = canvas(9.6, 7, (-2.3, 9.2), (-1.2, 7.4)); ax.add_patch(FancyBboxPatch((0, 0), 6.7, 6.2, boxstyle='round,pad=0,rounding_size=.35', fc='white', ec=INK, lw=2))
    wire(ax, (3.35, 6.2), (3.35, 6.8)); wire(ax, (2.9, 6.8), (3.8, 6.8)); ax.text(3.35, 7.1, '12 V', ha='center', va='center'); wire(ax, (3.35, 0), (3.35, -.55))
    for k in range(3): wire(ax, (3.35 - .4 + .13 * k, -.55 - .14 * k), (3.35 + .4 - .13 * k, -.55 - .14 * k))
    wire(ax, (-2.2, 4.95), (0, 4.95)); ax.text(-1.2, 5.25, 'PWM IN', ha='center'); ax.text(1.65, 5.65, 'Duty cycle', ha='center', va='center'); ax.text(5.2, 5.65, 'Equivalent to:', ha='center', va='center')
    for k, D in enumerate((25, 50, 75, 100)):
        y = 4.3 - 1.27 * k; T = 2.2; w = T * D / 100; x = .4
        p = [(x, y), (x, y + .6), (x + w, y + .6)] + ([(x + w, y), (x + T, y), (x + T, y + .6)] if D < 100 else []); wire(ax, *p, color=BLUE); wire(ax, (x + T, y + .6), (x + T + 1.1, y + .6), color=BLUE, ls=(0, (3, 2.5)))
        ax.text(x + T / 2, y + .82, f'{D} %', ha='center', va='center'); ax.text(4.95, y + .6, f'{D * 12 // 100} V', ha='right', va='center', color=BLUE); vec(ax, (5.15, y + .6), (6.3, y + .6), lw=1.2 + 1.5 * k)
    ax.text(3.35, .28, 'H bridge', ha='center', va='center'); X = 8.3; wire(ax, (6.7, 4.6), (X, 4.6), (X, 4)); wire(ax, (6.7, 1.6), (X, 1.6), (X, 2.2)); ax.add_patch(Circle((X, 3.1), .68, fc='white', ec=INK, lw=2.2, zorder=3)); ax.text(X, 3.1, 'M', ha='center', va='center', fontsize=21, zorder=4)
    for y in (3.88, 2.32): ax.add_patch(Rectangle((X - .22, y - .13), .44, .26, fc=INK, zorder=2))
    return f

@fig('EE361/A04_motor_types')
def tree():
    f, ax = canvas(11, 6.6, (0, 11), (0, 6.6)); P = dict(m=(5.2, 6), dc=(2, 4.1), ac=(5.9, 4.1), sp=(9, 4.1), sy=(3.4, 2.2), im=(7, 2.2), i1=(5, .4), i3=(9, .4))
    N = dict(m='Motor', dc='DC motor', ac='AC motor', sp='Special motor', sy='Synchronous motor', im='Induction motor', i1='1-phase induction motor', i3='3-phase induction motor'); W = dict(m=1.7, dc=2, ac=2, sp=2.5, sy=3.2, im=2.9, i1=3.7, i3=3.7)
    for p, ch in (('m', ('dc', 'ac', 'sp')), ('ac', ('sy', 'im')), ('im', ('i1', 'i3'))):
        x, y = P[p]; ym = y - .95
        for c in ch: cx, cy = P[c]; wire(ax, (x, y - .3), (x, ym), (cx, ym), (cx, cy + .32), lw=1.8, head=True)
    for k, (x, y) in P.items(): hot = k in ('m', 'dc'); box(ax, x - W[k] / 2, y - .32, W[k], .64, N[k], color=RED if k == 'dc' else INK, fill='white')
    return f

@fig('EE361/A04_power_flow')
def power_flow():
    """shunt motor: widths of the band are in proportion to the powers (losses enlarged)"""
    f, ax = canvas(12, 5.4, (0, 13), (-.2, 5.6)); h = [2.7, 2.25, 1.75, 1.3]; top = 4.7; x = [1.3, 3.5, 6.1, 8.7]; col = '#dbe4f3'; loss = '#f6d5da'; bot = [top - q for q in h]
    pts = [(x[0], top), (11, top), (11, top + .28), (11.75, top - h[3] / 2), (11, bot[3] - .28), (11, bot[3]), (x[3], bot[3]), (x[3], bot[2]), (x[2], bot[2]), (x[2], bot[1]), (x[1], bot[1]), (x[1], bot[0]), (x[0], bot[0])]
    ax.add_patch(Polygon(pts, fc=col, ec=BLUE, lw=1.8, joinstyle='round'))
    for k, t in ((1, '$V_t I_f$\nfield copper\nloss'), (2, '$I_a^2 R_a$\narmature copper\nloss'), (3, '$P_{rot}$\nfriction, windage\nand core loss')):
        w = h[k - 1] - h[k]; x1 = x[k]; y1 = bot[k]; y0 = 1.35
        ax.add_patch(Polygon([(x1, y1), (x1, y0 + .45), (x1 + .15, y0 + .45), (x1 - w / 2, y0), (x1 - w - .15, y0 + .45), (x1 - w, y0 + .45), (x1 - w, bot[k - 1])], fc=loss, ec=RED, lw=1.8, joinstyle='round')); ax.text(x1 - w / 2, y0 - .15, t, color=RED, ha='center', va='top', fontsize=16)
    ym = top - .65; ax.text(x[0] - .15, top - h[0] / 2, '$P_{in}$\n$= V_t I_t$', color=BLUE, ha='right', va='center'); ax.text(4.65, ym, '$V_t I_a$', color=BLUE, ha='center', va='center'); ax.text(7.25, ym, '$E_a I_a = T\\omega_m$', color=BLUE, ha='center', va='center'); ax.text(9.95, ym, 'shaft', color=BLUE, ha='center', va='center'); ax.text(11.9, ym, '$P_{out}$\n$= T_{sh}\\omega_m$', color=BLUE, ha='left', va='center')
    for a, b, t in ((x[0], 6.1, 'electrical'), (6.1, 11, 'mechanical')): ax.annotate('', (b, 5.15), (a, 5.15), arrowprops=dict(arrowstyle='<|-|>', color=GREY, lw=1.2, shrinkA=0, shrinkB=0)); ax.text((a + b) / 2, 5.38, t, color=GREY, ha='center', va='center', fontsize=16)
    return f

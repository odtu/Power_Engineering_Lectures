"""Package B02, part 4: EE361/08 ideal transformers."""
from B02_lib import *

@fig('EE361/B02_volts_per_turn')
def volts_per_turn():
    f, ax = plot(8, 5.6, 'Number of turns', 'Voltage (V)'); ax.plot([0, 520], [0, 260], color=BLUE, lw=3.2)
    for n, v, t, q in ((460, 230, 'primary\n460 turns, 230 V', (330, 238)), (24, 12, 'secondary\n24 turns, 12 V', (150, 14))): ax.plot([0, n, n], [v, v, 0], color=GREY, lw=1.3, ls=(0, (4, 4))); ax.plot(n, v, 'o', color=RED, ms=11, zorder=5); ax.text(*q, t, ha='center', va='center', bbox=dict(fc='white', ec='none', pad=1))
    ax.text(300, 118, 'slope: volts per turn\n$d\\Phi/dt$ = 0.5 V', color=BLUE, ha='left', va='center'); ax.set_xlim(0, 520); ax.set_ylim(0, 270); ax.set_xticks([0, 24, 100, 200, 300, 400, 460]); ax.set_xticklabels(['0', '', '100', '200', '300', '400', '460']); return f

@fig('EE361/B02_same_power')
def same_power():
    """230 V x 1 A = 23 V x 10 A, areas to scale"""
    f, ax = plot(8.4, 5.6, 'Current (A)', 'Voltage (V)'); ax.add_patch(Rectangle((0, 0), 1, 230, fc=BLUE, alpha=.3, ec='none')); ax.add_patch(Rectangle((0, 0), 1, 230, fc='none', ec=BLUE, lw=2.6)); ax.add_patch(Rectangle((0, 0), 10, 23, fc=ORANGE, alpha=.35, ec='none')); ax.add_patch(Rectangle((0, 0), 10, 23, fc='none', ec=ORANGE, lw=2.6))
    ax.text(1.35, 190, 'Primary\n230 V $\\times$ 1 A = 230 VA', color=BLUE, va='center'); ax.text(9.9, 62, 'Secondary\n23 V $\\times$ 10 A = 230 VA', color=ORANGE, va='center', ha='right'); ax.set_xlim(0, 11); ax.set_ylim(0, 250); ax.set_xticks([0, 1, 5, 10]); ax.set_yticks([0, 23, 100, 230]); ax.text(5.6, 125, 'equal areas', ha='center', fontsize=20); return f

@fig('EE361/B02_mmf_balance')
def mmf_balance():
    d = circuit(fontsize=22); d += elm.SourceV().endpoints((0, 0), (0, 4)).label('$N_1i_1$', loc='top', color=RED); d += (a := elm.Line().at((0, 4)).to((2, 4))); d += current(a, r'$\Phi$', BLUE, start=False); d += elm.Resistor().endpoints((2, 4), (6, 4)).label(r'$\mathcal{R}\;\rightarrow\;0$'); d += elm.Line().at((6, 4)).to((8, 4)); d += elm.SourceV().endpoints((8, 0), (8, 4)).label('$N_2i_2$', loc='bottom', color=ORANGE); d += elm.Line().at((8, 0)).to((0, 0))
    d += elm.Label().at((4, 2)).label(r'$N_1i_1 - N_2i_2 = \Phi\,\mathcal{R}$', halign='center', valign='center', fontsize=22); d += elm.Label().at((4, .9)).label('magnetic circuit of the core', halign='center', valign='center', fontsize=16, color=GREY); return d

@fig('EE361/B02_refer_primary')
def refer_primary():
    d = circuit(fontsize=20); w = windings(d, (3, 1.6), 3.2, ('$a$', '$1$')); [d.add(elm.Line().at(p).to((.3, p[1]))) for p in (w['p1'], w['p2'])]; [open_term(d, (.3, y)) for y in (0, 3.2)]; [d.add(elm.Line().at(p).to((6.2, p[1]))) for p in (w['s1'], w['s2'])]; d += elm.ResistorIEC().endpoints((6.2, 3.2), (6.2, 0)).label('$Z_2$', loc='bottom')
    d += (l := elm.Line().at((4.2, 3.2)).to((5.4, 3.2))); d += current(l, '$I_2$', start=False); pm(d, (5.05, 2.6), (5.05, .6), '$V_2$'); pm(d, (.3, 2.7), (.3, .5), '$V_1$')
    d += elm.Label().at((3.2, -1.05)).label('the same from the primary terminals:', halign='center', valign='center', fontsize=17, color=GREY)
    y = -6; [d.add(elm.Line().at((.3, y + h)).to((6.2, y + h))) for h in (0, 3.2)]; [open_term(d, (.3, y + h)) for h in (0, 3.2)]; d += elm.ResistorIEC().endpoints((6.2, y + 3.2), (6.2, y)).color(RED).label("$Z_2'=a^2Z_2$", loc='bottom', color=RED); d += (l := elm.Line().at((2, y + 3.2)).to((3.6, y + 3.2))); d += current(l, "$I_2'=I_2/a$", start=False); pm(d, (.3, y + 2.7), (.3, y + .5), ''); d += elm.Label().at((.3, y + 1.6)).label("$V_2'=aV_2$", halign='left', valign='center', color=BLUE); return d
@fig('EE361/B02_refer_secondary')
def refer_secondary():
    d = circuit(fontsize=20); d += source_v((0, 0), (0, 3.2), '$V_1$'); d += elm.ResistorIEC().endpoints((0, 3.2), (3.4, 3.2)).label('$Z_1$'); w = windings(d, (4.4, 1.6), 3.2, ('$a$', '$1$')); d += elm.Line().at((3.4, 3.2)).to(w['p1']); d += elm.Line().at((0, 0)).to(w['p2']); [d.add(elm.Line().at(p).to((7.4, p[1]))) for p in (w['s1'], w['s2'])]; [open_term(d, (7.4, y)) for y in (0, 3.2)]
    d += elm.Label().at((3.7, -1.05)).label('the same from the secondary terminals:', halign='center', valign='center', fontsize=17, color=GREY)
    y = -6; d += source_v((0, y), (0, y + 3.2), "$V_1/a$"); d += elm.ResistorIEC().endpoints((0, y + 3.2), (3.4, y + 3.2)).color(RED).label("$Z_1'=Z_1/a^2$", color=RED); d += elm.Line().at((3.4, y + 3.2)).to((7.4, y + 3.2)); d += elm.Line().at((0, y)).to((7.4, y)); [open_term(d, (7.4, y + h)) for h in (0, 3.2)]; d += (l := elm.Line().at((4.6, y + 3.2)).to((6.2, y + 3.2))); d += current(l, '$aI_1$', start=False); return d
def source_v(a, b, label): return elm.SourceSin().endpoints(a, b).label(label, loc='top', color=BLUE)

@fig('EE361/B02_refer_example')
def refer_example():
    d = circuit(fontsize=20); d += source_v((0, 0), (0, 3.2), '230 V'); d += elm.ResistorIEC().endpoints((0, 3.2), (3.4, 3.2)).label('4 \u03a9'); w = windings(d, (4.6, 1.6), 3.2, ('10', '1')); d += elm.Line().at((3.4, 3.2)).to(w['p1']); d += elm.Line().at((0, 0)).to(w['p2']); [d.add(elm.Line().at(p).to((8.4, p[1]))) for p in (w['s1'], w['s2'])]; d += elm.ResistorIEC().endpoints((8.4, 3.2), (8.4, 0)).label('2 \u03a9', loc='bottom'); d += (l := elm.Line().at((5.3, 3.2)).to((6.6, 3.2))); d += current(l, '11.3 A', start=False); pm(d, (7.2, 2.7), (7.2, .5), ''); d += elm.Label().at((7.2, 1.6)).label('22.5 V', color=BLUE, halign='center', valign='center', fontsize=17)
    y = -6.1; d += source_v((0, y), (0, y + 3.2), '230 V'); d += elm.ResistorIEC().endpoints((0, y + 3.2), (3.4, y + 3.2)).label('4 \u03a9'); d += elm.Line().at((3.4, y + 3.2)).to((8.4, y + 3.2)); d += elm.ResistorIEC().endpoints((8.4, y + 3.2), (8.4, y)).color(RED).label('200 \u03a9', loc='bottom', color=RED); d += elm.Line().at((8.4, y)).to((0, y)); d += (l := elm.Line().at((4.2, y + 3.2)).to((5.6, y + 3.2))); d += current(l, '1.13 A', start=False); pm(d, (7.2, y + 2.7), (7.2, y + .5), ''); d += elm.Label().at((7.2, y + 1.6)).label('225 V', color=BLUE, halign='center', valign='center', fontsize=17)
    d += elm.Label().at((3.7, -1.1)).label('referred to the primary:', halign='center', valign='center', fontsize=17, color=GREY); return d

@fig('EE361/B02_ideal_missing')
def ideal_missing():
    """the ideal transformer (black) and what it leaves out (purple)"""
    d = circuit(fontsize=15); S = PURPLE; H = 4; I = lambda a, b, t, **k: elm.Inductor2(loops=3).endpoints(a, b).color(S).label(t, color=S, **k); R = lambda a, b, t, **k: elm.Resistor().endpoints(a, b).color(S).label(t, color=S, **k)
    open_term(d, (0, H)); open_term(d, (0, 0)); d += R((0, H), (3.1, H), 'resistance'); d += I((3.1, H), (6, H), 'leakage'); d += elm.Line().at((6, H)).to((11.4, H)); d += elm.Line().at((0, 0)).to((11.4, 0)); d += R((6.4, H), (6.4, 0), 'core loss', loc='top'); d += I((7.6, H), (7.6, 0), 'magnetizing', loc='bottom')
    w = windings(d, (12.4, H / 2), H, ('', '')); d += elm.Line().at((11.4, H)).to(w['p1']); d += elm.Line().at((11.4, 0)).to(w['p2']); d += elm.Line().at(w['s1']).to((13.6, H)); d += I((13.6, H), (16.4, H), 'leakage'); d += R((16.4, H), (19.5, H), 'resistance'); d += elm.Line().at(w['s2']).to((19.5, 0)); open_term(d, (19.5, H)); open_term(d, (19.5, 0))
    d += elm.Line().at((11.4, H)).to((11.4, H + 1.7)).color(S); d += elm.Capacitor().endpoints((11.4, H + 1.7), (13.4, H + 1.7)).color(S).label('capacitance', color=S); d += elm.Line().at((13.4, H + 1.7)).to((13.4, H)).color(S); return d

def shell(ax, x, c, col=ORANGE):
    """shell-type transformer of centre leg width c (E and I sheets without waste, stack depth c), lower left corner at x"""
    D = (.45 * c, .3 * c); W, H = 3 * c, 2.5 * c; solid(ax, [(x, 0), (x + W, 0), (x + W, H), (x, H)], [[(x + .5 * c, .5 * c), (x + c, .5 * c), (x + c, 2 * c), (x + .5 * c, 2 * c)], [(x + 2 * c, .5 * c), (x + 2.5 * c, .5 * c), (x + 2.5 * c, 2 * c), (x + 2 * c, 2 * c)]], depth=D, lw=1.2)
    ax.add_patch(FancyBboxPatch((x + .58 * c, .58 * c), 1.84 * c, 1.34 * c, boxstyle=f'round,pad=0,rounding_size={.08 * c}', fc=col, ec=INK, lw=1.2, zorder=4)); [ax.plot([x + .58 * c, x + 2.42 * c], [y] * 2, color=kit._dark(col, .75), lw=.9, zorder=4.1) for y in np.linspace(.58 * c, 1.92 * c, 12)[1:-1]]
@fig('EE361/B02_size_frequency')
def size_frequency():
    """1 kVA at 50 Hz and at 100 kHz, same scale"""
    J, k, S = 3e6, .3, 1000; r = {}
    for f_, B in ((50, 1.4), (1e5, .1)): p = S / (2.22 * f_ * B * J * k); c = (p / .75) ** .25; r[f_] = c * 100; print(f_, 'AcAw cm4', p * 1e8, 'c cm', c * 100, 'width', 3 * c * 100, 'height', 250 * c, 'core volume cm3', 6 * c ** 3 * 1e6)
    f, ax = canvas(9, 6.4, (-1.5, 30), (-4.6, 17.5)); a, b = r[50], r[1e5]; shell(ax, 0, a); shell(ax, 22, b)
    for x, w, t, c in ((1.5 * a, 3 * a, '50 Hz, 1.4 T\nsteel', INK), (22 + 1.5 * b, 3 * b, '100 kHz, 0.1 T\nferrite', INK)): ax.text(x, -3.2, t, ha='center', va='center'); dim(ax, x - w / 2, x + w / 2, -.8, '', INK); ax.text(x, -1.3, f'{w:.0f} cm', ha='center', va='center', fontsize=15)
    ax.text(22 + 1.5 * b, 9, 'both:\n1 kVA', ha='center', va='center', fontsize=20); return f

@fig('EE361/B02_iron_or_air')
def iron_or_air():
    """magnetizing current of 300 turns at 230 V, 50 Hz; path 0.5 m, 25 cm2"""
    X = lambda m: 2 * np.pi * 50 * 300 ** 2 * MU0 * m * 2.5e-3 / .5; v = [230 / X(4000), 230 / X(1)]; print('Im', v, 'X', X(4000), X(1)); f, ax = plt.subplots(figsize=(8, 4.4)); ax.barh([1, 0], v, left=.01, color=[BLUE, RED], height=.55); ax.set_xscale('log'); ax.set_xlim(.01, 9000); nocap(ax); ax.set_yticks([1, 0]); ax.set_yticklabels(['iron,\n$\\mu_r$ = 4000', 'air']); ax.minorticks_off(); ax.set_xticks([.01, .1, 1, 10, 100, 1000]); ax.set_xticklabels(['0.01', '0.1', '1', '10', '100', '1000']); ax.set_xlabel('Magnetizing current (A) for the same flux'); ax.set_ylim(-.5, 1.5)
    ax.text(v[0] * 1.25, 1, f'{v[0]:.2f} A', color=BLUE, va='center', fontsize=20); ax.text(v[1] * 1.15, 0, f'{v[1]:.0f} A', color=RED, va='center', fontsize=20); return f

"""Package B04, EE361/17 Review of DC machines. All numbers are those of the example motor in B04_lib."""
from B04_lib import *

@fig('EE361/B04_open_circuit')
def open_circuit():
    d = circuit(); H = 4.4; L = lambda *p: [d.add(elm.Line().at(a).to(b)) for a, b in zip(p[:-1], p[1:])]
    L((0, 0), (0, 1.2)); d.add(elm.MeterV().endpoints((0, 1.2), (0, 3.2))); L((0, 3.2), (0, H), (1.4, H)); d.add(elm.Resistor().endpoints((1.4, H), (3.6, H)).label('$R_a$')); L((3.6, H), (5, H), (5, 3.3)); d.add(elm.SourceV().endpoints((5, 1.1), (5, 3.3))); L((5, 1.1), (5, 0), (0, 0)); d.add(elm.Label().at((4.15, 2.2)).label('$E_a$', color=BLUE, halign='right', valign='center')); d.add(elm.Label().at((-.75, 2.2)).label('190 V', color=BLUE, halign='right', valign='center')); d.add(elm.Label().at((2.5, H - .75)).label('$I_a = 0$', color=RED, halign='center', valign='center'))
    for k in (-.1, .1): L((5.62, 2.2 + k), (7.3, 2.2 + k))
    block(d, (8.5, 2.2), 2.4, 1.5, 'drive motor\n1500 rpm', color=ORANGE, fontsize=16); return d
@fig('EE361/B04_mode_line')
def mode_line():
    f, a = plot(8.4, 6.2, 'Armature current $I_a$ (A)', 'Induced voltage $E_a$ (V)'); i = np.linspace(-110, 110, 3); a.axvspan(-110, 0, color=BLUE, alpha=.08, lw=0); a.axvspan(0, 110, color=RED, alpha=.07, lw=0); a.plot(i, V - RA * i, color=INK); a.axvline(0, color=INK, lw=1.3); dash(a, [-110, 110], [V, V], GREY)
    for x, c, t, o in ((-IR, BLUE, '210 V\n1658 rpm', (-12, -44)), (0, INK, '', (0, 0)), (IR, RED, '190 V\n1500 rpm', (12, 6))): a.plot(x, V - RA * x, 'o', color=c, ms=10, zorder=5); a.annotate(t, (x, V - RA * x), o, textcoords='offset points', color=c, ha='right' if x < 0 else 'left')
    print('speeds', 210 / K * RPM, W0 * RPM); a.text(-55, 181, 'Generator', color=BLUE, ha='center', fontweight='bold'); a.text(55, 181, 'Motor', color=RED, ha='center', fontweight='bold'); a.text(106, 201, '$V_a$ = 200 V', color=GREY, ha='right', va='bottom'); a.set_xlim(-110, 110); a.set_ylim(176, 224); a.set_xticks([-100, -50, 0, 50, 100]); return f
@fig('EE361/B04_torque_current')
def torque_current():
    """ideal line, and the same with a flux loss of 2 % at rated current that grows with its square (assumption)"""
    f, a = plot(8, 6, 'Armature current $I_a$ (A)', 'Torque $T$ (Nm)'); i = np.linspace(0, 200, 400); y = K * i * (1 - .02 * (i / IR) ** 2); a.plot(i, K * i, color=ORANGE); a.plot(i, y, color=PURPLE); a.plot([IR, IR, 0], [0, TR, TR], color=GREY, lw=1.3, ls=(0, (5, 4))); a.plot(IR, TR, 'o', color=ORANGE, ms=10, zorder=5); a.annotate('rated: 50 A, 60.5 Nm', (IR, TR), (12, -14), textcoords='offset points')
    a.text(150, K * 150 + 10, '$T = K_a\\Phi_{pp}I_a$', color=ORANGE, ha='right'); a.text(200, 100, 'with armature reaction\n(saturated iron)', color=PURPLE, ha='right', va='center'); print('at 200 A', K * 200, y[-1]); a.set_xlim(0, 205); a.set_ylim(0, 260); return f
@fig('EE361/B04_current_speed')
def current_speed():
    f, (a, b) = chart(2, 8.2, 6.8, [1.35, 1]); w = np.linspace(0, W0, 800); i = (V - K * w) / RA; il = np.minimum(i, 100); a.plot(w * RPM, i, color=RED, ls=(0, (6, 3))); a.plot(w * RPM, il, color=RED); b.plot(w * RPM, 0 * w + V, color=BLUE, ls=(0, (6, 3))); b.plot(w * RPM, K * w + RA * il, color=BLUE); a.set_ylabel('$I_a$ (A)', color=RED); b.set_ylabel('$V_t$ (V)', color=BLUE); b.set_xlabel('Speed (rpm)')
    a.text(330, 830, 'full voltage: $I_a = (V_t - K_a\\Phi\\,\\omega)/R_a$', color=RED); a.text(60, 130, 'limited to 100 A', color=RED); b.text(1080, 118, 'raised with the speed', color=BLUE, ha='left', va='top'); a.set_xlim(0, 1650); a.set_ylim(0, 1050); b.set_ylim(0, 225); print('V at 0', RA * 100, 'limit ends at', (V - 20) / K * RPM); return f
@fig('EE361/B04_speed_torque')
def speed_torque():
    f, (a, b) = plt.subplots(2, 1, figsize=(8.2, 7.4), gridspec_kw=dict(hspace=.42)); Ts = K * V / RA
    for q in (a, b): q.spines[['top', 'right']].set_visible(False); q.grid(color=SOFT); q.set_axisbelow(True); q.set_ylabel('Speed (rpm)')
    a.plot([0, Ts], [W0 * RPM, 0], color=INK); a.plot(TR, 1500, 'o', color=RED, ms=9, zorder=5); a.plot(Ts, 0, 'o', color=ORANGE, ms=9, zorder=5, clip_on=False); a.annotate('start: 1210 Nm', (Ts, 0), (-60, 9), textcoords='offset points', ha='right', color=ORANGE); a.axvspan(0, 2 * TR, color=RED, alpha=.12, lw=0); a.annotate('normal operation', (2 * TR, 700), (12, 0), textcoords='offset points', color=RED, va='center'); a.set_xlim(0, 1300); a.set_ylim(0, 1700)
    t = np.array((0, 2 * TR)); b.plot(t, (W0 - RA * t / K ** 2) * RPM, color=INK); b.set_xlim(0, 2 * TR); b.set_ylim(1390, 1610); b.set_facecolor('#fdf3f5'); b.plot([0, TR, TR], [1500, 1500, 1390], color=GREY, lw=1.3, ls=(0, (5, 4))); b.plot(TR, 1500, 'o', color=RED, ms=9, zorder=5); b.plot(0, W0 * RPM, 'o', color=INK, ms=9, zorder=5, clip_on=False)
    b.annotate('no load: 1579 rpm', (0, W0 * RPM), (16, 6), textcoords='offset points'); b.annotate('rated: 60.5 Nm, 1500 rpm', (TR, 1500), (12, 8), textcoords='offset points', color=RED); b.set_xlabel('Torque (Nm)'); print('Tst', Ts, 'n0', W0 * RPM); return f
@fig('EE361/B04_real_model')
def real_model():
    d = circuit(fontsize=19); S = PURPLE; H = 5; L = lambda *p, c=INK: [d.add(elm.Line().at(a).to(b).color(c)) for a, b in zip(p[:-1], p[1:])]; X = 11.2
    open_term(d, (0, H)); open_term(d, (0, 0)); L((.1, H), (1.2, H)); d.add(elm.Resistor().endpoints((1.2, H), (3.6, H)).label('$R_a(\\vartheta)$', color=INK)); d.add(elm.Inductor2(loops=4).endpoints((3.6, H), (6.2, H)).color(S).label('$L_a$', color=S)); block(d, (7.3, H), 1.3, .8, '$V_b$', color=S, fontsize=19); L((6.2, H), (6.65, H)); L((7.95, H), (X, H), (X, 3.7)); d.add(elm.SourceV().endpoints((X, 1.3), (X, 3.7))); L((X, 1.3), (X, 0), (.1, 0)); d.add(elm.Label().at((X + .85, H / 2)).label('$E_a$', color=BLUE, halign='left', valign='center'))
    L((9.2, H), (9.2, 3.7), c=S); d.add(elm.Resistor().endpoints((9.2, 3.7), (9.2, 1.3)).color(S)); L((9.2, 1.3), (9.2, 0), c=S); d.add(elm.Dot().at((9.2, H)).color(S)); d.add(elm.Dot().at((9.2, 0)).color(S)); d.add(elm.Label().at((8.75, H / 2 + .25)).label('$R_c$', color=S, halign='right', valign='center')); pm(d, (0, H - .6), (0, .6), '$V_a$'); arrow(d, (.2, H), (1.0, H), color=RED); d.add(elm.Label().at((.6, H + .5)).label('$I_a$', color=RED))
    d.add(elm.Label().at((4.9, H - .75)).label('transients', color=S, fontsize=16)); d.add(elm.Label().at((7.3, H - .85)).label('brushes', color=S, fontsize=16)); d.add(elm.Label().at((2.4, H - .75)).label('temperature', fontsize=16)); d.add(elm.Label().at((8.75, H / 2 - .85)).label('core loss,\nfriction', color=S, halign='right', valign='center', fontsize=16)); return d
hot = RA * (1 + .00393 * 75); print('hot', hot, 'E', V - 2 - hot * IR, 'rpm', (V - 2 - hot * IR) / K * RPM)

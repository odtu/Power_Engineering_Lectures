"""Package B07, part 2: synchronous machine in parallel with others and on the infinite bus (EE362/06)"""
from kit import *
def P(r, deg): return np.array([r * np.cos(np.radians(deg)), r * np.sin(np.radians(deg))])
def dash(ax, *p, color=GREY, lw=1.4): ax.plot(*zip(*p), color=color, lw=lw, ls=(0, (5, 4)), zorder=1)
def xy(z, s=1): return np.array([z.real * s, z.imag * s])

@fig('EE362/B07_control_loops')
def control_loops():
    f, ax = canvas(11, 5.6, (0, 22), (0, 11.2)); y = 8.2
    box(ax, .4, y - 1, 3.2, 2, 'Valve'); box(ax, 5.6, y - 1.2, 3.8, 2.4, 'Prime\nmover'); ax.add_patch(Circle((13.4, y), 1.5, fc='white', ec=INK, lw=1.8)); ax.text(13.4, y, 'G', ha='center', va='center', fontsize=22); box(ax, 18.4, y - 1, 3, 2, 'Load')
    wire(ax, (3.6, y), (5.6, y), head=True); wire(ax, (9.4, y), (11.9, y), lw=7, color=GREY); wire(ax, (14.9, y), (18.4, y), color=BLUE); ax.text(4.6, y + .5, '$P_{mech}$', ha='center', color=ORANGE); ax.text(16.6, y + .4, '$V_t,\\ f$', ha='center', color=BLUE)
    box(ax, 2.6, 2.2, 4.4, 2, 'Governor', RED); wire(ax, (10.6, y), (10.6, 3.2), (7, 3.2), color=RED, head=True); wire(ax, (2.6, 3.2), (2, 3.2), (2, y - 1), color=RED, head=True); ax.text(10.35, 5.4, 'speed', color=RED, ha='right', va='center')
    box(ax, 12.2, 2.2, 3.4, 2, 'AVR', BLUE); wire(ax, (17, y), (17, 3.2), (15.6, 3.2), color=BLUE, head=True); wire(ax, (13.4, 4.2), (13.4, y - 1.5), color=BLUE, head=True); ax.text(13.65, 5.4, '$I_f$', color=BLUE, ha='left', va='center'); ax.text(17.25, 5.4, '$V_t$', color=BLUE, va='center')
    ax.text(4.8, 1.0, 'active power, frequency', ha='center', color=RED); ax.text(14.2, 1.0, 'reactive power, voltage', ha='center', color=BLUE); return f

@fig('EE362/B07_switch_errors')
def switch_errors():
    t = np.linspace(0, 100, 1600); w = lambda A, fr, p, t=t: A * np.sin(2 * np.pi * fr * t / 1000 + np.radians(p)); f, axs = plt.subplots(4, 1, figsize=(8.4, 8), sharex=True, gridspec_kw=dict(hspace=.12))
    for ax, n, a, b in zip(axs, ('voltage', 'frequency', 'phase angle', 'sequence\n(phase b)'), [w(1, 50, 0)] * 3 + [w(1, 50, -120)], (w(.7, 50, 0), w(1, 45, 0), w(1, 50, -30), w(1, 50, 120))):
        ax.spines[:].set_visible(False); ax.set_xticks([]); ax.set_yticks([]); ax.axhline(0, color=INK, lw=1.1); shade(ax, t, a - b, color=RED, alpha=.18); ax.plot(t, a - b, color=RED, lw=1.8); ax.plot(t, a, color=INK, lw=2); ax.plot(t, b, color=BLUE, lw=2); ax.set_ylim(-2.05, 2.05); ax.set_xlim(0, 100); ax.text(-2, 0, n, ha='right', va='center', fontsize=18)
    axs[0].text(0, 2.1, 'Generator 1', color=INK, va='bottom'); axs[0].text(28, 2.1, 'Generator 2', color=BLUE, va='bottom'); axs[0].text(56, 2.1, 'across the open switch', color=RED, va='bottom'); return f

@fig('EE362/B07_phase_error')
def phase_error():
    X = .25; f, (a, b) = plt.subplots(1, 2, figsize=(11, 4.9), gridspec_kw=dict(width_ratios=[1, 1.35], wspace=.18)); a.set_aspect('equal'); a.axis('off'); al = 40; v, w = np.array([1, 0]), P(1, al)
    vec(a, (0, 0), v, color=INK); vec(a, (0, 0), w, color=BLUE); vec(a, v, w, color=RED); angle(a, (0, 0), .32, 0, al, r'$\alpha$', rl=.43); a.text(.6, -.1, '$V_t$ (grid)', ha='center'); a.text(.3, .48, "$V'_t$", color=BLUE, ha='center', fontsize=20); a.text(.96, .4, r'$\Delta V$', color=RED, fontsize=20); a.set_xlim(-.05, 1.3); a.set_ylim(-.25, .8)
    x = np.linspace(0, 180, 300); g = lambda q: 2 * np.sin(np.radians(q / 2)) / X; b.plot(x, g(x), color=RED); b.spines[['top', 'right']].set_visible(False); b.grid(color=SOFT); b.set_axisbelow(True); b.set_xticks(range(0, 181, 30)); b.set_xlim(0, 180); b.set_ylim(0, 8.8); b.set_xlabel(r'Phase error $\alpha$ (degrees)'); b.set_ylabel('Current at closing (pu)')
    for q, dx, dy in ((10, 12, -.1), (60, 10, -.7), (180, -12, -1.1)): b.plot([q], [g(q)], 'o', color=RED, ms=8, clip_on=False); b.text(q + dx, g(q) + dy, '%.1f pu' % g(q), color=RED, ha='left' if dx > 0 else 'right', va='center')
    return f

S1, S2, F0 = 2 / 500, 2 / 250, 51            # Hz per MW: 4 % droop, 500 MW and 250 MW; no-load frequency 51 Hz
@fig('EE362/B07_droop_share')
def droop_share():
    f, ax = plt.subplots(figsize=(9.6, 6)); ax.spines[['top', 'right', 'left']].set_visible(False); ax.spines['bottom'].set_position(('data', 48.8)); ax.set_yticks([]); ax.plot([-500, 0], [49, F0], color=BLUE); ax.plot([0, 250], [F0, 49], color=ORANGE); ax.annotate('', (0, 51.6), (0, 48.8), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.4, mutation_scale=15, shrinkA=0, shrinkB=0)); ax.text(12, 51.55, '$f$ (Hz)', va='center')
    for PL, c in ((300, GREY), (600, RED)):
        fr = F0 - PL / (1 / S1 + 1 / S2); p1, p2 = (F0 - fr) / S1, (F0 - fr) / S2; print(PL, fr, p1, p2); ax.plot([-p1, p2], [fr, fr], color=c, lw=2, ls=(0, (5, 3))); [ax.plot([q], [fr], 'o', color=c, ms=9, zorder=5) for q in (-p1, p2)]; [ax.plot([q, q], [48.8, fr], color=c, lw=1.1, ls=(0, (4, 4))) for q in (-p1, p2)]
        ax.text(-8, fr + .04, '%d MW: %.1f Hz' % (PL, fr), color=c, ha='right', va='bottom', fontsize=14)
    ax.set_xticks([-400, -200, 0, 100, 200], ['400', '200', '0', '100', '200']); ax.set_xlim(-520, 290); ax.set_ylim(48.8, 51.7); 
    ax.text(-330, 50.35, 'Generator 1\n500 MW', color=BLUE, ha='center', va='center'); ax.text(165, 50.35, 'Generator 2\n250 MW', color=ORANGE, ha='center', va='center'); ax.text(-260, 48.4, '$P_1$ (MW)', ha='center', va='top', color=BLUE); ax.text(150, 48.4, '$P_2$ (MW)', ha='center', va='top', color=ORANGE); return f

@fig('EE362/B07_droop_bus')
def droop_bus():
    f, ax = plot(8.6, 5.8, 'Active power (% of rated)', 'Frequency (Hz)'); x = np.array([0, 125]); ax.axhline(50, color=RED, lw=2.6); ax.text(122, 50.05, 'grid', color=RED, ha='right', va='bottom')
    for f0, c in ((50, '#a9bddd'), (51, '#6c8cc4'), (52, BLUE)):
        ax.plot(x, f0 - 2 * x / 100, color=c); p = (f0 - 50) / 2 * 100; ax.plot([p], [50], 'o', color=INK, ms=9, zorder=5, clip_on=False); ax.plot([p, p], [48, 50], color=GREY, lw=1.1, ls=(0, (4, 4)), zorder=0); ax.text(3, f0 + .06, 'set point %d Hz' % f0 if f0 > 50 else '', color=c, va='bottom')
    ax.annotate('', (30, 51.35), (30, 50.45), arrowprops=dict(arrowstyle='-|>', color=BLUE, lw=1.6, mutation_scale=16)); ax.text(32, 50.66, 'open the valve', color=BLUE, va='center', fontsize=16); ax.set_xlim(0, 125); ax.set_ylim(48, 52.6); return f

@fig('EE362/B07_gen_motor')
def gen_motor():                     # V = 1, X I = .5, R I = .06, lagging 25 deg
    f, axs = plt.subplots(1, 2, figsize=(13, 5.2), gridspec_kw=dict(wspace=.04)); th = 25
    for ax, s, n in zip(axs, (1, -1), ('Generating: $+$', 'Motoring: $-$')):
        I = np.exp(-1j * np.radians(th)); a = 1 + s * .08 * I; E = a + s * .5j * I; ax.set_aspect('equal'); ax.axis('off'); vec(ax, (0, 0), (1, 0), color=BLUE); vec(ax, (0, 0), xy(E), color=BLUE); vec(ax, (1, 0), xy(a), color=PURPLE, lw=2.2); vec(ax, xy(a), xy(E), color=PURPLE); vec(ax, (0, 0), xy(.36 * I), color=RED)
        d = np.degrees(np.angle(E)); print(n, abs(E), d); angle(ax, (0, 0), .52 if s > 0 else .24, 0, d, r'$\delta$', rl=.59 if s > 0 else .28) if s > 0 else (angle(ax, (0, 0), .62, 0, d), ax.text(.66, -.12, r'$\delta$', ha='center', va='center')); ax.text(.72, .045 * -s, '$V_t$', color=BLUE, ha='center', va='center'); m = xy(E) * .62; ax.text(m[0], m[1] + .075 * s, '$E_f$', color=BLUE, ha='center', va='center'); m = xy(a + E) / 2; ax.text(m[0] + .04, m[1], '$jX_sI_a$' if s > 0 else '$-jX_sI_a$', color=PURPLE, ha='left', va='center'); m = xy(1 + a) / 2; ax.text(m[0] + (.06 if s > 0 else 0), m[1] - .06 if s > 0 else m[1] + .06, '$R_aI_a$' if s > 0 else '$-R_aI_a$', color=PURPLE, ha='center', va='center'); m = xy(.36 * I); ax.text(m[0] + .04, m[1] - (.02 if s > 0 else -.0), '$I_a$', color=RED, va='center'); ax.set_xlim(-.05, 1.55); ax.set_ylim(-.66, .66); ax.text(.0, .6, n, fontsize=20, fontweight='bold')
    return f

@fig('EE362/B07_two_sources')
def two_sources():
    d = circuit(fontsize=20); d += elm.SourceSin().endpoints((0, 0), (0, 4)).label(r'$E_f\angle\delta$', loc='top', color=BLUE); d += elm.Line().at((0, 4)).to((1.6, 4)); L = elm.Inductor2(loops=4).endpoints((1.6, 4), (5, 4)).label('$jX_s$'); d += L; e = elm.Line().at((5, 4)).to((7.6, 4)); d += e; d += current(e, '$I_a$'); d += elm.SourceSin().endpoints((7.6, 0), (7.6, 4)).label(r'$V_t\angle 0^\circ$', loc='bottom', color=BLUE); d += elm.Line().at((7.6, 0)).to((0, 0)); d += elm.Label().at((-.2, -1.0)).label('Machine', halign='center'); d += elm.Label().at((7.6, -1.0)).label('Infinite bus', halign='center'); return d

@fig('EE362/B07_circle')
def circle():                        # E = 1.3, V = X = 1; current scaled by .8
    E0, k = 1.3, .72; f, ax = plt.subplots(figsize=(8.6, 6.6)); ax.set_aspect('equal'); ax.axis('off'); t = np.radians(np.linspace(-5, 97, 100)); ax.plot(E0 * np.cos(t), E0 * np.sin(t), color=BLUE, lw=1.4, ls=(0, (5, 4))); I = lambda d: (E0 * np.exp(1j * d) - 1) / 1j; z = k * I(t); ax.plot(z.real, z.imag, color=RED, lw=1.4, ls=(0, (5, 4)))
    vec(ax, (0, 0), (1, 0), color=BLUE); ax.text(.82, -.085, '$V_t$', color=BLUE, ha='center', va='center', fontsize=20)
    for d, a in ((18, .35), (40, .6), (68, 1)):
        E = E0 * np.exp(1j * np.radians(d)); i = k * I(np.radians(d)); m = lambda c: tuple(1 - a * (1 - np.array(matplotlib.colors.to_rgb(c)))); vec(ax, (0, 0), xy(E), color=m(BLUE)); vec(ax, (1, 0), xy(E), color=m(PURPLE), lw=1.8); vec(ax, (0, 0), xy(i), color=m(RED))
    e = E0 * np.exp(1j * np.radians(68)); ax.text(e.real + .03, e.imag + .08, '$E_f$', color=BLUE, fontsize=20); i = k * I(np.radians(68)); ax.text(i.real + .04, i.imag - .0, '$I_a$', color=RED, fontsize=20, va='center'); ax.text(.63, 1.02, '$jX_sI_a$', color=PURPLE, fontsize=18, ha='left', va='center')
    ax.text(E0 * np.cos(.9) + .06, E0 * np.sin(.9) + .05, 'more shaft power', color=BLUE, ha='left'); ax.annotate('', P(1.42, 40), P(1.42, 18), arrowprops=dict(arrowstyle='-|>', color=BLUE, lw=1.8, mutation_scale=17, connectionstyle='arc3,rad=.18')); ax.set_xlim(-.1, 1.95); ax.set_ylim(-.3, 1.42); return f

@fig('EE362/B07_const_power')
def const_power():                   # P = .55 pu: E sin d = .55
    h, k = .55, .75; f, ax = plt.subplots(figsize=(9, 6.2)); ax.set_aspect('equal'); ax.axis('off'); dash(ax, (-.05, h), (1.75, h), color=BLUE); dash(ax, (k * h, -.62), (k * h, .4), color=RED); vec(ax, (0, 0), (1, 0), color=BLUE); ax.text(.86, -.07, '$V_t$', color=BLUE, ha='center', va='center', fontsize=20)
    for x, a, n in ((.62, .4, 1), (1, .65, 2), (1.5, 1, 3)):
        E = x + 1j * h; i = k * (E - 1) / 1j; m = lambda c: tuple(1 - a * (1 - np.array(matplotlib.colors.to_rgb(c)))); vec(ax, (0, 0), xy(E), color=m(BLUE)); vec(ax, (1, 0), xy(E), color=m(PURPLE), lw=1.8); vec(ax, (0, 0), xy(i), color=m(RED)); ax.text(x, h + .07, '$E_{f%d}$' % n, color=m(BLUE), ha='center', va='center'); ax.text(*((i.real + .035, i.imag + (0 if n != 2 else .055)) if n > 1 else (.27, .4)), '$I_{a%d}$' % n, color=m(RED), va='center')
    ax.annotate('', (1.72, h), (1.72, 0), arrowprops=dict(arrowstyle='<|-|>', color=ORANGE, lw=1.6, mutation_scale=13, shrinkA=0, shrinkB=0)); dash(ax, (1, 0), (1.78, 0)); ax.text(1.75, h / 2, r'$E_f\sin\delta$', color=ORANGE, va='center', fontsize=19); ax.text(k * h + .04, -.58, r'$I_a\cos\theta$ constant', color=RED, va='center'); ax.annotate('', (1.42, h + .2), (.7, h + .2), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.6, mutation_scale=16)); ax.text(1.06, h + .28, 'more field current', ha='center'); ax.set_xlim(-.08, 2.15); ax.set_ylim(-.66, .95); return f

@fig('EE362/B07_power_triangle')
def power_triangle():                # V = 1, X I = .62, lagging 28
    th = 28; XI = .62; S = 9; v = np.array([S, 0]); e = v + P(XI * S, 90 - th); k = np.array([e[0], 0]); f, ax = canvas(9, 5.6, (-.4, 13.8), (-3.4, 5.7)); ax.add_patch(Polygon([v, k, e], fc='#fdebd3', ec='none')); vec(ax, (0, 0), v, color=BLUE); vec(ax, (0, 0), e, color=BLUE); vec(ax, v, e, color=PURPLE); vec(ax, (0, 0), P(4.4, -th), color=RED); dash(ax, v, k); ax.plot(*zip(k, e), color=ORANGE, lw=4)
    dash(ax, v, v + (0, 2.2)); angle(ax, v, 1.5, 90 - th, 90); ax.text(v[0] + .48, 1.95, r'$\theta$', ha='center', va='center'); angle(ax, (0, 0), 1.7, -th, 0, r'$\theta$', rl=2.2); d = np.degrees(np.arctan2(e[1], e[0])); angle(ax, (0, 0), 3, 0, d, r'$\delta$', rl=3.5); ax.plot([k[0] - .35, k[0] - .35, k[0]], [0, .35, .35], color=INK, lw=1.3)
    ax.text(5, -.5, '$V_t$', color=BLUE, ha='center', va='center', fontsize=20); ax.text(*(e * .5 + (-.2, .55)), '$E_f$', color=BLUE, ha='center', va='center', fontsize=20); q = (v + e) / 2; ax.text(q[0] - .25, q[1] + .5, '$X_sI_a$', color=PURPLE, ha='right', va='center', fontsize=19); q = P(4.4, -th); ax.text(q[0] + .5, q[1], '$I_a$', color=RED, ha='center', va='center', fontsize=20); ax.text(k[0] + .25, 3.1, r'$E_f\sin\delta$', color=ORANGE, va='center', fontsize=19); ax.text(k[0] + .25, 2.25, r'$=X_sI_a\cos\theta$', color=ORANGE, va='center', fontsize=19); ax.set_xlim(-.3, 15.6); return f

@fig('EE362/B07_torque_family')
def torque_family():
    f, ax = plot(8.4, 5.6, r'Load angle $\delta$ (degrees)', 'Torque (pu)'); x = np.linspace(0, 180, 400); ax.axvspan(90, 180, color=GREY, alpha=.13, lw=0)
    for E, c in ((1, '#a9bddd'), (1.5, '#6c8cc4'), (2, BLUE)):
        ax.plot(x, E * np.sin(np.radians(x)), color=c); ax.text(90, E + .03, '$E_f=%g$' % E, ha='center', va='bottom', color=c); d = np.degrees(np.arcsin(.7 / E)); print(E, d); ax.plot([d], [.7], 'o', color=RED, ms=8, zorder=5)
    ax.plot([0, 90], [.7, .7], color=RED, lw=1.6, ls=(0, (5, 4))); ax.text(60, .62, 'load torque 0.7', color=RED, va='top'); ax.text(135, 2.18, 'unstable', ha='center', color=GREY); ax.text(30, 2.18, 'stable', ha='center', color=GREY); ax.set_xticks(range(0, 181, 30)); ax.set_xlim(0, 180); ax.set_ylim(0, 2.4); return f

@fig('EE362/B07_dc_ac_flow')
def dc_ac_flow():
    d = circuit(fontsize=19)
    for y, ac in ((6.2, 0), (0, 1)):
        S = elm.SourceSin if ac else elm.SourceV; d += S().endpoints((0, y), (0, y + 3)).label(r'$V_1\angle\delta$' if ac else '$V_1$', loc='top', color=BLUE); d += elm.Line().at((0, y + 3)).to((2.4, y + 3)); d += (elm.Inductor2(loops=4) if ac else elm.Resistor()).endpoints((2.4, y + 3), (5.4, y + 3)).label('$jX$' if ac else '$R$'); d += elm.Line().at((5.4, y + 3)).to((7.8, y + 3)); d += S().endpoints((7.8, y), (7.8, y + 3)).label(r'$V_2\angle 0^\circ$' if ac else '$V_2$', loc='bottom', color=BLUE); d += elm.Line().at((7.8, y)).to((0, y))
        d += elm.Arrow().at((2.3, y + 1.75 if not ac else y + 1.9)).to((5.5, y + 1.75 if not ac else y + 1.9)).color(ORANGE); d += elm.Label().at((3.9, y + (.95 if not ac else 1.25))).label(r'$P=V_2\,\dfrac{V_1-V_2}{R}$' if not ac else r'$P=\dfrac{3V_1V_2}{X}\,\sin\delta$', color=ORANGE, halign='center', valign='center' if not ac else 'top')
    return d

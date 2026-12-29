from A03_h import *
DASH = (0, (5, 4)); R, X = .01, .04                       # per unit, an ordinary small power transformer
Pc, Pcu, S = 100., 190., 10e3                             # the 10 kVA transformer of the test lecture
def load_v(x, phi, r=.0190, xx=.0352):
    """output voltage at constant input voltage 1 pu, load current x (pu) at the angle phi (lagging positive); exact"""
    z = x * np.exp(-1j * phi) * (r + 1j * xx); return np.sqrt(1 - z.imag ** 2) - z.real

@fig('EE361/B03_vout_load')
def vout_load():
    f, ax = plot(8, 5.4, 'Load current (% of rated)', 'Output voltage (% of no load)'); x = np.linspace(0, 1.15, 200); v = load_v(x, np.arccos(.8)) * 100; e = load_v(1, np.arccos(.8)) * 100
    ax.axhline(100, color=GREY, lw=2.4, ls=DASH); ax.plot(x * 100, v, color=BLUE); ax.plot([100, 100], [90, 100], color=GREY, lw=1.2, ls=(0, (2, 3))); ax.annotate('', (100, e), (100, 100), arrowprops=dict(arrowstyle='<|-|>', color=RED, lw=2, mutation_scale=15, shrinkA=0, shrinkB=0)); ax.text(97, (100 + e) / 2 + .15, r'$\Delta V$', color=RED, ha='right', va='center', fontsize=20)
    ax.text(20, 100.25, 'ideal', color=GREY); ax.text(28, 97.4, 'practical, 0.8 pf lagging', color=BLUE, ha='center'); ax.set_ylim(94, 101.2); ax.set_xlim(0, 115); ax.plot(100, e, 'o', color=BLUE); print('V at rated', e, 'reg', (100 - e) / e * 100); return f

@fig('EE361/B03_regulation_approx')
def regulation_approx():
    """phasor diagram with the drops enlarged (R = 0.08, X = 0.28 pu): what counts is the projection on V2"""
    f, ax = cv(-.5, 11.8, -3.3, 2.6, .6); L = 6.4; phi = np.arccos(.8); r, x = .13 * L, .40 * L; i = np.exp(-1j * phi); a = L; b = a + r * i; c = b + 1j * x * i; P = lambda z: (z.real, z.imag); V1 = abs(c)
    vec(ax, (0, 0), P(4 * i), '$I$', RED, off=(0, -16)); vec(ax, (0, 0), (L, 0), '$V_2$', BLUE, at=.55, off=(0, 16)); vec(ax, (L, 0), P(b), '', ORANGE); T(ax, L + .12, -.62, '$IR$', ORANGE); vec(ax, P(b), P(c), '$IX$', GREEN, at=.62, off=(-24, 6)); vec(ax, (0, 0), P(c), '$V_1$', BLUE, at=.6, off=(-6, 18))
    q = np.linspace(0, np.angle(c), 60); ax.plot(V1 * np.cos(q), V1 * np.sin(q), color=GREY, ls=DASH, lw=1.4); ax.plot([L, 10.2], [0, 0], color=GREY, lw=1.2); ax.plot([c.real] * 2, [c.imag, -1.75], color=GREY, ls=(0, (2, 3)), lw=1.3); ax.plot([b.real] * 2, [b.imag, -1.75], color=GREY, ls=(0, (2, 3)), lw=1.3); ax.plot([L, L], [0, -1.75], color=GREY, ls=(0, (2, 3)), lw=1.3); y = -1.65
    for p, s, t, col, dx in ((L, b.real, r'$IR\cos\varphi$', ORANGE, -.75), (b.real, c.real, r'$IX\sin\varphi$', GREEN, .3)): ar(ax, (p, y), (s, y), col, 1.8, style='<|-|>', ms=13); T(ax, (p + s) / 2 + dx, y - .5, t, col)
    angle(ax, (0, 0), 1.5, 0, -np.degrees(phi), r'$\varphi$', rl=1.85); note(ax, 'neglected', (V1 - (V1 - c.real) * .5, .06), (10.3, 1.0), GREY); return f

@fig('EE361/B03_power_flow')
def power_flow():
    f, ax = cv(-2.7, 10.9, -3.6, 2.2, .56); col = '#f6d7ad'; w = 1.5
    ax.add_patch(Polygon([(0, 1.5), (7.2, 1.5), (7.2, 1.9), (8.4, .55), (7.2, -.8), (7.2, -.4), (5.9, -.4), (5.9, -1.7), (6.15, -1.7), (5.55, -2.3), (4.95, -1.7), (5.2, -1.7), (5.2, -.85), (3.3, -.85), (3.3, -1.7), (3.5, -1.7), (3.05, -2.3), (2.6, -1.7), (2.8, -1.7), (2.8, -1.2), (0, -1.2)], fc=col, ec=ORANGE, lw=2.2, joinstyle='round'))
    T(ax, -.2, .15, '$P_{in}$\n8290 W', ha='right', fontsize=19); T(ax, 8.6, .55, '$P_{out}$\n8000 W', ha='left', fontsize=19); T(ax, 3.05, -2.85, 'core loss\n100 W', ORANGE); T(ax, 5.75, -2.85, 'copper loss\n190 W', ORANGE); T(ax, 3.9, .4, '10 kVA, rated current, 0.8 pf', fontsize=15); return f

def losses(x): return Pcu * x ** 2
@fig('EE361/B03_loss_load')
def loss_load():
    f, ax = plot(8, 5.6, 'Load current (% of rated)', 'Loss (W)'); x = np.linspace(0, 1.2, 200); ax.fill_between(x * 100, 0, Pc, color='#f3c98b', lw=0); ax.fill_between(x * 100, Pc, Pc + losses(x), color='#eaa5b1', lw=0); ax.plot(x * 100, Pc + 0 * x, color=ORANGE); ax.plot(x * 100, Pc + losses(x), color=RED)
    ax.set_xlim(0, 120); ax.set_ylim(0, 390); T(ax, 30, 50, 'core loss, constant: 100 W'); T(ax, 96, 150, r'copper loss $\propto I^2$'); 
    for q in (.5, 1): ax.plot(q * 100, Pc + losses(q), 'o', color=RED); ax.annotate(f'{Pc + losses(q):.0f} W', (q * 100, Pc + losses(q)), (-10, 8), textcoords='offset points', ha='right', color=RED)
    return f

@fig('EE361/B03_leakage_choice')
def leakage_choice():
    """regulation at 0.8 pf lagging (exact) and fault current against the reactance, R = 1 %"""
    x = np.linspace(.004, .16, 400); phi = np.arccos(.8); g = np.abs(1 + np.exp(-1j * phi) * (R + 1j * x)) - 1; I = 1 / np.hypot(R, x); print('X=4%: reg', np.interp(.04, x, g), 'I', np.interp(.04, x, I), 'X=12%', np.interp(.12, x, g), np.interp(.12, x, I))
    f, ax = plot(7.8, 5.6, 'Leakage reactance $X_{eq}$ (%)', 'Regulation at 0.8 pf lagging (%)', grid=False); ax.plot(x * 100, g * 100, color=BLUE); ax.set_ylim(0, 12); ax.set_xlim(0, 16); ax.yaxis.label.set_color(BLUE); b = ax.twinx(); b.spines[['top', 'left']].set_visible(False); b.plot(x * 100, I, color=RED); b.set_ylim(0, 60); b.set_ylabel('Fault current (× rated)', color=RED); ax.text(12.9, 9.6, 'voltage\ndrop', color=BLUE, ha='right'); b.text(3.4, 42, 'short-circuit\ncurrent', color=RED); return f

@fig('EE361/B03_resistance_temperature')
def resistance_temperature():
    f, ax = plot(7.8, 5.6, 'Temperature (°C)', 'R(T) / R(20 °C)'); t = np.linspace(-20, 160, 50)
    for a, c, s, dy in ((.00393, ORANGE, 'copper', -.075), (.00017, GREY, 'heating wire (NiCr)', .03)): y = 1 + a * (t - 20); ax.plot(t, y, color=c); ax.text(158, y[-1] + dy, s, color=c, ha='right', va='center' if a > .001 else 'bottom') if a < .001 else ax.text(128, 1.36, s, color=c)
    ax.plot([-20, 100, 100], [1.3144, 1.3144, .8], color=GREY, ls=DASH, lw=1.4); ax.plot([20, 100], [1, 1.3144], 'o', color=INK, zorder=5); ax.text(-16, 1.335, '+31 % at 100 °C', color=INK); ax.set_xlim(-20, 160); ax.set_ylim(.8, 1.6); return f

@fig('EE361/B03_scaling')
def scaling():
    f, ax = plot(7.8, 5.8, 'Size $l$ (relative)', 'Relative value'); l = np.linspace(1, 3.2, 200); ax.set_yscale('log'); ax.set_ylim(.9, 120); ax.set_xlim(1, 3.75); ax.set_yticks([1, 2, 4, 8, 16, 100]); ax.set_yticklabels(['1', '2', '4', '8', '16', '100']); ax.minorticks_off()
    for n, c, s in ((4, RED, 'rating $S$'), (3, ORANGE, 'losses'), (2, BLUE, 'surface'), (1, PURPLE, 'temperature\nrise')): ax.plot(l, l ** n, color=c); ax.text(3.26, 3.2 ** n, s, color=c, va='center'); ax.plot(2, 2 ** n, 'o', color=c)
    ax.axvline(2, color=GREY, ls=DASH, lw=1.3); return f

@fig('EE361/B03_max_efficiency')
def max_efficiency():
    """loss per delivered VA against the load (10 kVA transformer)"""
    x = np.linspace(.12, 1.5, 400); a, b = Pc / (S * x) * 100, Pcu * x / S * 100; m = np.sqrt(Pc / Pcu); f, ax = plot(7.8, 5.6, 'Load $x$ (% of rated)', 'Loss per VA delivered (%)'); ax.plot(x * 100, a, color=ORANGE); ax.plot(x * 100, b, color=RED); ax.plot(x * 100, a + b, color=INK); ax.set_ylim(0, 6); ax.set_xlim(0, 150)
    y = np.sqrt(Pc * Pcu) / S * 100; ax.plot([m * 100] * 2, [0, 2 * y], color=GREY, ls=DASH, lw=1.4); ax.plot([m * 100] * 2, [y, 2 * y], 'o', color=INK, zorder=5); print('x', m, 'min', 2 * y, 'eta max pf1', S * m / (S * m + 2 * Pc), 'eta 0.8', .8 * S * m / (.8 * S * m + 2 * Pc), 'full load pf1', S / (S + 290))
    ax.text(27, 5.0, r'sum', color=INK, ha='left'); ax.text(118, .45, r'core  $\propto 1/x$', color=ORANGE, ha='center'); ax.text(108, 2.3, r'copper  $\propto x$', color=RED, ha='right'); note(ax, 'minimum: both equal', (m * 100, 2 * y), (88, 4.2)); return f

@fig('EE361/B03_all_day')
def all_day():
    """one day of a 100 kVA distribution transformer (145 W, 1750 W): assumed load profile, losses computed from it"""
    h = np.arange(24); q = np.array([20, 18, 16, 16, 16, 18, 25, 32, 35, 36, 38, 40, 42, 40, 38, 38, 42, 52, 66, 74, 72, 58, 40, 28]) / 100; pf = .9; Wo = 100 * pf * q.sum(); Wc = .145 * 24; Wcu = 1.75 * (q ** 2).sum(); print('all day: out', Wo, 'core', Wc, 'cu', Wcu, 'eta', Wo / (Wo + Wc + Wcu), 'mean load', q.mean())
    f, (a, b) = plt.subplots(2, 1, figsize=(8, 6.8), sharex=True, gridspec_kw=dict(hspace=.16)); H = np.append(h, 24); st = lambda ax, y, **k: ax.fill_between(H, 0, np.append(y, y[-1]), step='post', lw=0, **k)
    st(a, q * 100, color='#a9bfe3'); a.step(H, np.append(q, q[-1]) * 100, where='post', color=BLUE); a.set_ylabel('Load (%)', color=BLUE); a.set_ylim(0, 100); p = 1750 * q ** 2; b.fill_between(H, 145, 145 + np.append(p, p[-1]), step='post', color='#eaa5b1', lw=0); b.fill_between(H, 0, 145, color='#f3c98b', lw=0); b.step(H, 145 + np.append(p, p[-1]), where='post', color=RED); b.set_ylabel('Loss (W)'); b.set_xlabel('Hour of the day'); b.set_xlim(0, 24); b.set_xticks(range(0, 25, 4)); b.set_ylim(0, 1200)
    for x in (a, b): x.spines[['top', 'right']].set_visible(False)
    T(b, 9, 72, f'core: {Wc:.1f} kWh'); T(b, 11, 620, f'copper: {Wcu:.1f} kWh', RED); return f

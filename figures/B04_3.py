"""Package B04, EE361/18 Speed control of DC motors. The curves are solved for the example motor in B04_lib."""
from B04_lib import *
JJ = .4                                                            # inertia of motor and load, kg m^2
def L(d, *p, c=INK): [d.add(elm.Line().at(a).to(b).color(c)) for a, b in zip(p[:-1], p[1:])]
def T(d, x, y, t, c=INK, h='center', fs=FS): d.add(elm.Label().at((x, y)).label(t, color=c, halign=h, valign='center', fontsize=fs))

@fig('EE361/B04_direction')
def direction():
    t = np.linspace(-.05, .65, 70001); v = lambda x, *_: 200. if x < 0 or x >= .3 else 180.; w, i = run(t, v, .5 * TR, JJ, w=195 / K); vt = np.array([v(x) for x in t]); f, (a, b, c) = chart(3, 8.4, 8, [1.1, 1.1, .9])
    a.plot(t, vt, color=BLUE); a.plot(t, K * w, color=GREEN); b.plot(t, i, color=RED); b.axhline(0, color=INK, lw=1.2); b.fill_between(t, i, 0, where=i < 0, color=BLUE, alpha=.25, lw=0); c.plot(t, w * RPM, color=INK); a.set_ylabel('Voltage (V)'); b.set_ylabel('$I_a$ (A)', color=RED); c.set_ylabel('Speed (rpm)'); c.set_xlabel('Time (s)')
    k = i < 0; a.axvspan(t[k][0], t[k][-1], color=BLUE, alpha=.08, lw=0); a.text(.62, 203.5, '$V_t$', color=BLUE, ha='right', va='bottom'); a.text(.42, 187, '$E_a$', color=GREEN, va='top'); b.annotate('generating', (.02, -30), (.09, -45), color=BLUE, va='center'); b.text(.5, 55, 'motoring', color=RED, ha='center'); a.set_ylim(170, 212); b.set_ylim(-90, 140); c.set_ylim(1340, 1580); c.set_xlim(-.05, .65); print('I after steps', i.min(), i.max(), 'gen until', t[k][-1]); return f

@fig('EE361/B04_regeneration')
def regeneration():
    d = circuit(); H = 4.6; X = 7.4; L(d, (0, 0), (0, H / 2 - .16)); L(d, (0, H / 2 + .16), (0, H)); L(d, (-.6, H / 2 + .16), (.6, H / 2 + .16)); L(d, (-.32, H / 2 - .16), (.32, H / 2 - .16)); T(d, -.45, H / 2 + .55, '+', BLUE); T(d, -1.0, H / 2, '$V_t$\n200 V', BLUE, 'right')
    L(d, (0, H), (2.6, H)); d.add(elm.Resistor().endpoints((2.6, H), (4.9, H))); T(d, 3.75, H + .65, '$R_a$ = 0.2 Ω'); L(d, (4.9, H), (X, H), (X, H / 2 + 1.1)); d.add(elm.SourceV().endpoints((X, H / 2 - 1.1), (X, H / 2 + 1.1))); L(d, (X, H / 2 - 1.1), (X, 0), (0, 0)); T(d, X + .85, H / 2, '$E_a$\n210 V', GREEN, 'left')
    arrow(d, (2.1, H), (1.0, H), color=RED); T(d, 1.55, H + .5, '50 A', RED); arrow(d, (6.9, 1.2), (.7, 1.2), color=ORANGE); T(d, 5.9, 1.65, '10.5 kW', ORANGE); T(d, 1.5, 1.65, '10 kW', ORANGE); arrow(d, (3.75, 1.2), (3.75, 3.7), color=ORANGE); T(d, 3.95, 2.7, '0.5 kW', ORANGE, 'left'); T(d, X / 2, -.6, 'braking power flows back to the source', ORANGE); return d

def plane(xr, yr, w=8.4, h=6.6):
    f, a = plt.subplots(figsize=(w, h)); a.spines[:].set_visible(False); a.axhline(0, color=INK, lw=1.4); a.axvline(0, color=INK, lw=1.4); a.grid(color=SOFT); a.set_axisbelow(True); a.set_xlim(*xr); a.set_ylim(*yr); a.set_xlabel('Torque (Nm)'); a.set_ylabel('Speed (rpm)'); a.tick_params(length=0); return f, a
@fig('EE361/B04_dynamic_lines')
def dynamic_lines():
    f, a = plane((-140, 100), (0, 1800)); n = np.array((0, 1700)); t = np.array((0, 100)); a.plot(t, (V / K - RA * t / K ** 2) * RPM, color=INK); a.text(98, 1610, 'motor', ha='right', va='center')
    for R, c, dy in ((2.1, RED, 0), (4.0, ORANGE, 0)): a.plot(-K ** 2 / R * n / RPM, n, color=c); x = -K * E0 / R; a.plot(x, 1500, 'o', color=c, ms=9, zorder=5); print('R', R, 'I', E0 / R, 'T', x, 'tau', JJ * R / K ** 2)
    a.annotate('', (-108, 1500), (TR, 1500), arrowprops=dict(arrowstyle='-|>', color=GREY, lw=2, ls=(0, (4, 3)), mutation_scale=18)); a.plot(TR, 1500, 'o', color=INK, ms=9); a.text(4, 1410, 'the speed cannot jump', color=GREY, ha='left', va='center', fontsize=15); a.text(-84, 960, '$R_a+R_b$\n= 2.1 Ω', color=RED, ha='right', va='center'); a.text(-20, 200, '4 Ω', color=ORANGE, ha='right');
    note(a, 'no torque\nat standstill', (0, 0), (38, 330)); a.axvspan(-140, 0, color=BLUE, alpha=.07, lw=0); a.text(-136, 60, 'braking', color=BLUE, va='bottom'); a.set_xticks([-100, -50, 0, 50, 100]); return f

@fig('EE361/B04_plugging_waves')
def plugging_waves():
    R = 4.; tau = JJ * R / K ** 2; t = np.linspace(0, 1.05, 2000); f, (a, b) = chart(2, 8.4, 6.8, [1, 1]); w = W0 * (2 * np.exp(-t / tau) - 1); i = (-V - K * w) / R; z = np.log(2) * tau; m = t <= z; print('stop at', z, 'I', i[0], i[m][-1], 'direct', -2 * V / RA)
    a.plot([-.15, 0, 0], [0, 0, i[0]], color=RED); a.plot(t[m], i[m], color=RED); a.plot(t[~m], i[~m], color=RED, ls=(0, (4, 3))); b.plot([-.15, 0], [W0 * RPM] * 2, color=INK); b.plot(t[m], w[m] * RPM, color=INK); b.plot(t[~m], w[~m] * RPM, color=INK, ls=(0, (4, 3))); a.axhline(0, color=INK, lw=1.1); b.axhline(0, color=INK, lw=1.1)
    a.set_ylabel('$I_a$ (A)', color=RED); b.set_ylabel('Speed (rpm)'); b.set_xlabel('Time (s)'); a.set_xlim(-.15, 1.05); a.set_ylim(-112, 14); b.set_ylim(-520, 1750); [dash(q, [z, z], [-1000, 2000]) for q in (a, b)]; a.text(.22, -92, '$V_t$ and $E_a$ act together', color=RED); b.text(z - .02, 1350, 'open the\nswitch here', ha='right', va='center'); a.text(z + .02, -20, 'still current\nat standstill', va='center', color=RED); return f

@fig('EE361/B04_braking_energy')
def braking_energy():
    k = .5 * JJ * W0 ** 2; I = 100; tb = JJ * W0 / (K * I); loss = I * I * RA * tb; r = loss / k; print('KE', k, 'time', tb, 'loss', loss, r); f, a = plt.subplots(figsize=(8.4, 6.2)); a.spines[:].set_visible(False); a.set_xticks([]); a.set_yticks([]); C = '#f3b27a'
    a.bar([0], [1], .95, color=ORANGE); a.text(0, 1.06, r'$\frac{1}{2}J\omega_0^2$', ha='center', va='bottom', fontsize=21)
    a.bar(1.3, 1 - r, .95, color=GREEN); a.bar(1.3, r, .95, bottom=1 - r, color=RED); a.text(1.3, (1 - r) / 2, f'{100 * (1 - r):.0f} %\nreturned', color='white', ha='center', va='center', fontweight='bold'); a.text(1.3, 1.08, f'heat {100 * r:.0f} %', color=RED, ha='center', va='bottom')
    a.bar(2.6, 1, .95, color=RED); a.text(2.6, .5, 'heat\n1 ×', color='white', ha='center', va='center', fontweight='bold'); a.bar(3.9, 3, .95, color=RED); a.plot([3.425, 4.375], [1, 1], color='white', lw=2, ls=(0, (4, 3))); a.text(3.9, .5, 'from the\nrotor 1 ×', color='white', ha='center', va='center', fontweight='bold', fontsize=15); a.text(3.9, 2, 'from the\nsupply 2 ×', color='white', ha='center', va='center', fontweight='bold', fontsize=15)
    for x, s in ((0, 'stored in\nthe rotor'), (1.3, 'regenerative'), (2.6, 'dynamic'), (3.9, 'plugging')): a.text(x, -.08, s, ha='center', va='top')
    a.axhline(0, color=INK, lw=1.4); a.set_xlim(-.6, 4.5); a.set_ylim(-.55, 3.1); return f

@fig('EE361/B04_speed_options')
def speed_options():
    f, a = plot(8.4, 6.4, 'Torque (Nm)', 'Speed (rpm)'); t = np.array((0, 120.)); n = lambda v, p: (v / (K * p) - RA * t / (K * p) ** 2) * RPM
    for v, p, c, s in ((200, .7, ORANGE, '70 % flux'), (200, 1, INK, 'rated'), (120, 1, BLUE, '120 V')): y = n(v, p); a.plot(t, y, color=c); a.text(118, y[1] + 60, s, color=c, ha='right', va='bottom'); print(s, y, np.interp(40, t, y))
    q = np.linspace(0, 120, 200); ld = 40 * np.ones(2); a.plot([40, 40], [0, 2500], color=GREY, ls=(0, (6, 4)), lw=2); a.text(42, 150, 'load', color=GREY); [a.plot(40, np.interp(40, t, n(v, p)), 'o', color=c, ms=10, zorder=5) for v, p, c in ((200, .7, ORANGE), (200, 1, INK), (120, 1, BLUE))]
    a.set_xlim(0, 120); a.set_ylim(0, 2500); return f
@fig('EE361/B04_speed_voltage')
def speed_voltage():
    f, a = plot(8.4, 6, 'Armature voltage $V_t$ (V)', 'Speed (rpm)'); v = np.linspace(0, 200, 201); a.plot(v, v / K * RPM, color=GREY, ls=(0, (6, 4))); w = np.maximum(v - IR * RA, 0) / K * RPM; a.plot(v, w, color=BLUE); a.plot(200, 1500, 'o', color=BLUE, ms=10, zorder=5, clip_on=False); a.plot(29, 150, 'o', color=BLUE, ms=10, zorder=5); note(a, '29 V: 150 rpm', (29, 150), (75, 110), BLUE); note(a, '200 V: 1500 rpm', (200, 1500), (176, 960), BLUE)
    a.text(112, 980, 'no load', color=GREY, ha='right'); a.text(110, 740, 'rated torque', color=BLUE, ha='left', va='top'); a.set_xlim(0, 205); a.set_ylim(0, 1650); return f
@fig('EE361/B04_series_resistor')
def series_resistor():
    d = circuit(); H = 4.6; X = 6.4; L(d, (0, 0), (0, H / 2 - .16)); L(d, (0, H / 2 + .16), (0, H)); L(d, (-.6, H / 2 + .16), (.6, H / 2 + .16)); L(d, (-.32, H / 2 - .16), (.32, H / 2 - .16)); T(d, -.9, H / 2, '48 V', BLUE, 'right'); L(d, (0, H), (1.9, H)); d.add(elm.Resistor().endpoints((1.9, H), (4.5, H)).color(PURPLE)); L(d, (4.5, H), (X, H), (X, H / 2 + .9)); d.add(elm.Motor().endpoints((X, H / 2 + .9), (X, H / 2 - .9))); L(d, (X, H / 2 - .9), (X, 0), (0, 0))
    arrow(d, (.4, H), (1.4, H), color=RED); T(d, .9, H + .5, '10 A', RED); T(d, 3.2, H - .7, '24 V', BLUE); T(d, X - .95, H / 2, '24 V', BLUE, 'right'); T(d, 3.2, H + 1.0, '240 W heat', ORANGE); T(d, X + .95, H / 2, '240 W\nto the motor', ORANGE, 'left'); T(d, -.9, H / 2 - .7, '480 W', ORANGE, 'right'); return d

@fig('EE361/B04_chopper')
def chopper():
    d = circuit(); H = 4.8; X = 6.6; L(d, (0, 0), (0, H / 2 - .16)); L(d, (0, H / 2 + .16), (0, H)); L(d, (-.6, H / 2 + .16), (.6, H / 2 + .16)); L(d, (-.32, H / 2 - .16), (.32, H / 2 - .16)); T(d, -.85, H / 2, '48 V', BLUE, 'right'); L(d, (0, H), (1.1, H)); d.add(elm.Dot(radius=.09).at((1.1, H))); d.add(elm.Dot(radius=.09).at((2.2, H))); L(d, (1.1, H), (2.1, H + .55)); T(d, 1.6, H + 1.0, '$S$'); L(d, (2.2, H), (X, H))
    d.add(elm.Diode().endpoints((3.5, 0), (3.5, H)).color(RED)); d.add(elm.Dot().at((3.5, H))); d.add(elm.Dot().at((3.5, 0))); T(d, 3.05, H / 2, 'free-\nwheeling', RED, 'right', 15); d.add(elm.Inductor2(loops=3).endpoints((X, H), (X, H - 1.6)).label('$L_a$', loc='bottom')); d.add(elm.Resistor().endpoints((X, H - 1.6), (X, H - 3.0)).label('$R_a$', loc='bottom')); d.add(elm.SourceV().endpoints((X, 0), (X, H - 3.0)).label('$E_a$', loc='bottom', color=GREEN)); L(d, (X, 0), (0, 0)); arrow(d, (4.6, H), (5.7, H), color=RED); T(d, 5.15, H + .5, '$i_a$', RED); pm(d, (4.35, H - .6), (4.35, .6), '$v_a$'); return d
@fig('EE361/B04_pwm_ripple')
def pwm_ripple():
    Vs, D, La, Ra, I0 = 48., .5, .5e-3, .2, 10.; E = D * Vs - Ra * I0; f, axs = chart(3, 8.4, 7, [.8, 1.15, 1.15]); T0 = 1e-3; t = np.linspace(0, T0, 200001)
    def wave(fs): x = (t * fs) % 1; h = t[1]; r0 = Ra / La; T1 = 1 / fs; ion, iof = (Vs - E) / Ra, -E / Ra; a, b = np.exp(-r0 * D * T1), np.exp(-r0 * (1 - D) * T1); i0 = (ion * (1 - a) * b + iof * (1 - b)) / (1 - a * b); ip = ion + (i0 - ion) * a; return np.where(x < D, Vs, 0), np.where(x < D, ion + (i0 - ion) * np.exp(-r0 * x * T1), iof + (ip - iof) * np.exp(-r0 * (x - D) * T1))
    v, i = wave(2000); axs[0].plot(t * 1e3, v, color=BLUE); axs[0].set_ylabel('$v_a$ (V)', color=BLUE); axs[0].plot([0, 1], [24, 24], color=GREY, ls=(0, (5, 4)), lw=1.6); axs[0].text(.985, 27, 'mean 24 V', color=GREY, ha='right', va='bottom'); axs[0].set_yticks([0, 24, 48])
    for a, fs in zip(axs[1:], (2000, 20000)): _, i = wave(fs); a.plot(t * 1e3, i, color=RED); a.set_ylim(0, 24); a.set_yticks([0, 10, 20]); a.set_ylabel('$i_a$ (A)', color=RED); print(fs, 'ripple', np.ptp(i), 'mean', i.mean(), 'formula', Vs * D * (1 - D) / La / fs); a.text(.985, 21.6, f'{fs // 1000} kHz: $\\Delta I$ = {np.ptp(i):.1f} A', ha='right', va='center', color=RED, bbox=dict(fc='white', ec='none', pad=2))
    axs[2].set_xlabel('Time (ms)'); axs[2].set_xlim(0, 1); return f

@fig('EE361/B04_weakening')
def weakening():
    p = np.linspace(.25, 1.1, 300); f, (a, b) = chart(2, 8.4, 6.6); i = IR * .5 / p; n = (V - RA * i) / (K * p) * RPM; a.plot(p * 100, n, color=INK); b.plot(p * 100, i, color=RED); b.axhline(IR, color=GREY, ls=(0, (5, 4)), lw=1.5); m = p < .5; [q.axvspan(25, 50, color=RED, alpha=.08, lw=0) for q in (a, b)]; a.set_ylabel('Speed (rpm)'); b.set_ylabel('$I_a$ (A)', color=RED); b.set_xlabel('Flux (% of rated)'); a.set_xlim(110, 25); a.set_ylim(0, 6500); b.set_ylim(0, 108); b.text(108, 54, 'rated current', color=GREY, va='bottom'); a.text(37.5, 700, 'overload', color=RED, ha='center')
    for x in (1, .5): y = (V - RA * 25 / x) / (K * x) * RPM; a.plot(100 * x, y, 'o', color=INK, ms=9, zorder=5); b.plot(100 * x, 25 / x, 'o', color=RED, ms=9, zorder=5); a.annotate(f'{y:.0f} rpm', (100 * x, y), (-8, 12), textcoords='offset points', ha='right' if x < 1 else 'center'); print(x, y)
    return f

@fig('EE361/B04_block_diagram')
def block_diagram():
    f, ax = canvas(9.6, 5.6, (-.2, 14.2), (0, 8.4)); y = 5.2; B = lambda x, w, t, c, yy=y, h=1.7: box(ax, x, yy - h / 2, w, h, t, color=c, fontsize=20); V_ = lambda a, b, yy=y: vec(ax, (a, yy), (b, yy), lw=2)
    for x in (1.6, 9.1): ax.add_patch(Circle((x, y), .33, fc='white', ec=INK, lw=2, zorder=3))
    V_(0, 1.27); V_(1.93, 2.7); B(2.7, 2.6, r'$\dfrac{1}{R_a+sL_a}$', RED); V_(5.3, 6.3); B(6.3, 1.5, r'$K_a\Phi$', ORANGE, h=1.2); V_(7.8, 8.77); V_(9.43, 10.2); B(10.2, 2.1, r'$\dfrac{1}{sJ+b}$', INK); V_(12.3, 14.1); ax.plot(13.1, y, 'o', color=INK, ms=7)
    vec(ax, (9.1, 7.4), (9.1, y + .33), lw=2); ax.text(9.1, 7.5, '$T_{load}$', ha='center', va='bottom'); ax.text(9.35, y + .62, '\u2212', ha='left', va='center'); ax.text(1.25, y - .7, '\u2212', ha='center', va='center')
    B(6.3, 1.5, r'$K_a\Phi$', GREEN, yy=2.2, h=1.2); wire(ax, (13.1, y), (13.1, 2.2), (7.8, 2.2), lw=2, head=True); wire(ax, (6.3, 2.2), (1.6, 2.2), (1.6, y - .33), lw=2, head=True)
    for x, yy, t, c in ((.45, y, '$V_t$', BLUE), (5.8, y, '$I_a$', RED), (8.25, y, '$T$', ORANGE), (13.6, y, r'$\omega_m$', INK), (4, 2.2, '$E_a$', GREEN)): ax.text(x, yy + .25, t, color=c, ha='center', va='bottom', fontsize=20)
    ax.text(4, y + 1.05, 'electrical', color=RED, ha='center', va='bottom', fontsize=16); ax.text(11.25, y + 1.05, 'mechanical', ha='center', va='bottom', fontsize=16); return f
@fig('EE361/B04_step_response')
def step_response():
    t = np.linspace(0, .3, 60001); f, (a, b) = chart(2, 8.4, 6.4); w, i = run(t, 20., 0., JJ, L=LA); w0, i0 = run(t, 20., 0., JJ); a.plot(t * 1e3, i0, color=GREY, ls=(0, (5, 4)), lw=2); a.plot(t * 1e3, i, color=RED); b.plot(t * 1e3, w0 * RPM, color=GREY, ls=(0, (5, 4)), lw=2); b.plot(t * 1e3, w * RPM, color=INK); a.set_ylabel('$I_a$ (A)', color=RED); b.set_ylabel('Speed (rpm)'); b.set_xlabel('Time (ms)'); a.set_xlim(0, 300); a.set_ylim(0, 108); b.set_ylim(0, 175)
    print('peak', i.max(), t[i.argmax()], 'te', LA / RA, 'tm', JJ * RA / K ** 2); a.text(24, 84, 'without inductance', color=GREY); a.text(75, 44, '20 V step on the motor at rest', color=RED); return f
@fig('EE361/B04_control_loop')
def control_loop():
    f, ax = canvas(9.4, 5.6, (0, 14.2), (0, 8.4)); y = 5.3; B = lambda x, w, s, c=INK: box(ax, x, y - .75, w, 1.5, s, color=c, fontsize=16)
    ax.add_patch(Circle((1.5, y), .33, fc='white', ec=INK, lw=2)); vec(ax, (0, y), (1.17, y), lw=2); ax.text(.45, y + .3, 'command', ha='center', va='bottom', fontsize=15); vec(ax, (1.83, y), (2.5, y), lw=2); B(2.5, 2.2, 'Processing\n(controller)', BLUE); vec(ax, (4.7, y), (5.4, y), lw=2); B(5.4, 2.2, 'Power\nelectronics', BLUE); vec(ax, (7.6, y), (8.2, y), lw=2); B(8.2, 2.2, 'Motor\ninductance', RED); vec(ax, (10.4, y), (11, y), lw=2); B(11, 1.6, 'Inertia', ORANGE); wire(ax, (12.6, y), (13.4, y), lw=2); vec(ax, (13.4, y), (14.2, y), lw=2); ax.text(13.85, y + .3, r'$\omega,\ \theta$', ha='center', va='bottom')
    box(ax, 6.6, 1.75, 2.8, 1.3, 'Measurement', color=GREEN, fontsize=16); wire(ax, (13.4, y), (13.4, 2.4), (9.4, 2.4), lw=2, head=True); wire(ax, (6.6, 2.4), (1.5, 2.4), (1.5, y - .33), lw=2, head=True); ax.plot(13.4, y, 'o', color=INK, ms=7); ax.text(1.15, y - .75, '\u2212', ha='center', va='center')
    for x, s in ((3.6, 'delay\n50–100 μs'), (6.5, 'delay $1/f_s$\nlimit $V_{dc}$, $I_{max}$'), (9.25, r'$\frac{di}{dt}=\frac{V-E}{L}$'), (11.75, r'$\frac{d\omega}{dt}=\frac{T}{J}$')): ax.text(x, y + 1.0, s, ha='center', va='bottom', color=GREY, fontsize=15 if 'frac' not in s else 20)
    ax.text(8, 1.45, 'resolution, noise', ha='center', va='top', color=GREY, fontsize=15); return f

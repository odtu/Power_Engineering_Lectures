"""Package B07, part 1: synchronous generator alone (EE362/05)"""
from kit import *
from matplotlib.patches import FancyArrowPatch
def P(r, deg): return np.array([r * np.cos(np.radians(deg)), r * np.sin(np.radians(deg))])
def turn(ax, c, r, t0, t1, color=INK, lw=2.2):
    """curved arrow around c from the angle t0 to t1"""
    t = np.radians(np.linspace(t0, t1, 60)); ax.plot(c[0] + r * np.cos(t[:-3]), c[1] + r * np.sin(t[:-3]), color=color, lw=lw); a, b = [(c[0] + r * np.cos(q), c[1] + r * np.sin(q)) for q in (t[-9], t[-1])]
    ax.annotate('', b, a, arrowprops=dict(arrowstyle='-|>', color=color, lw=lw, mutation_scale=18, shrinkA=0, shrinkB=0))
def dash(ax, *p, color=GREY, lw=1.4): ax.plot(*zip(*p), color=color, lw=lw, ls=(0, (5, 4)), zorder=1)

@fig('EE362/B07_torque_fields')
def torque_fields():
    """rotor field, armature field and their sum in the machine"""
    f, ax = canvas(7, 7, (-4.4, 4.4), (-4.3, 4.3)); ax.add_patch(Circle((0, 0), 4.1, fc=STEEL, ec=INK, lw=1.8)); ax.add_patch(Circle((0, 0), 3.35, fc='white', ec=INK, lw=1.8)); ax.add_patch(Circle((0, 0), 3.05, fc=STEEL_TOP, ec=INK, lw=1.8))
    a = P(2.75, 118); r = P(2.45, 72); o = np.array([0, -1.0]); vec(ax, o, o + a, color=BLUE, lw=3.4); vec(ax, o, o + r, color=GREEN, lw=3.4); vec(ax, o + a, o + r, color=RED, lw=3.4)
    ax.text(*(o + .55 * a + (-.5, -.1)), r'$\Phi_f$', color=BLUE, ha='center', va='center', fontsize=22); ax.text(*(o + .5 * r + (.5, -.1)), r'$\Phi_R$', color=GREEN, ha='center', va='center', fontsize=22); ax.text(*(o + .5 * (a + r) + (-.1, .38)), r'$\Phi_{ar}$', color=RED, ha='center', va='center', fontsize=22)
    angle(ax, o, .95, 72, 118, r'$\delta$', rl=1.3); turn(ax, (0, 0), 2.7, 205, 250); ax.text(-1.45, -1.75, r'$\omega_s$', ha='center', va='center'); ax.text(0, 3.72, 'Stator', ha='center', va='center'); ax.text(1.35, -1.9, 'Rotor', ha='center', va='center'); return f

@fig('EE362/B07_load_angle_cases')
def cases():
    """rotor magnet against the resultant field: ahead, aligned, behind"""
    f, ax = canvas(13, 5, (0, 26), (0, 10)); R = 3.35
    for k, (d, name, sub, col) in enumerate(((44, 'Generator', 'rotor pulls the field', RED), (0, 'No torque', r'$\delta=0$', GREY), (-44, 'Motor', 'field pulls the rotor', GREEN))):
        c = np.array([4.3 + 8.7 * k, 5.1]); ax.add_patch(Circle(c, R, fc=STEEL, ec=INK, lw=1.6)); ax.add_patch(Circle(c, 2.75, fc='white', ec=INK, lw=1.6))
        u, n = P(1, 90 + d), P(1, d); w = .5
        for s, cc, t in ((1, '#f3b6c0', 'N'), (-1, '#b9cbe8', 'S')):
            ax.add_patch(Polygon([c - w * n, c + w * n, c + w * n + s * 2.35 * u, c - w * n + s * 2.35 * u], fc=cc, ec=INK, lw=1.6, zorder=3)); ax.text(*(c + s * 1.75 * u), t, ha='center', va='center', zorder=4)
        vec(ax, c + (0, -3.9), c + (0, 4.35), color=GREEN, lw=2.6); ax.text(c[0] + .75, c[1] + 4.05, r'$\Phi_R$', color=GREEN, ha='center', va='center')
        if d:
            vec(ax, c + 2.35 * u, c + 3.95 * u, color=BLUE, lw=2.6); q = c + 4.55 * u; ax.text(q[0], q[1], r'$\Phi_f$', color=BLUE, ha='center', va='center')
            ax.add_patch(Arc(c, 5.1, 5.1, theta1=min(90, 90 + d), theta2=max(90, 90 + d), color=INK, lw=1.6, zorder=6)); q = c + P(2.0, 90 + d * .5); ax.text(q[0], q[1], r'$\delta$', ha='center', va='center', zorder=6)
        turn(ax, c, 3.05, 205, 245, lw=1.8); ax.text(c[0], .72, sub, ha='center', va='center', fontsize=18); 
        ax.text(c[0], -.1, name, ha='center', va='center', fontsize=21, fontweight='bold', color=INK)
    ax.set_ylim(-.6, 10.1); return f

@fig('EE362/B07_vi_waves')
def vi_waves():                     # V = 1, X_s I = .7, lagging 30 deg
    th = 30; D = 1 + .7 * np.exp(1j * np.radians(90 - th)); E, d = abs(D), np.degrees(np.angle(D)); print('E, delta', E, d); x = np.linspace(0, 420, 900); s = lambda A, p: A * np.sin(np.radians(x + p))
    f, ax = waves(1, 9, 5.4); ax.plot(x, s(E, d), color=BLUE); ax.plot(x, s(1, 0), color=BLUE, ls=(0, (6, 3))); ax.plot(x, s(.75, -th), color=RED); ax.set_xlim(0, 420); axis(ax, '', r'$\omega t$', y=(-E, E))
    for a, A, c, n, dy in ((90 - d, E, BLUE, '$e_f$', .09), (90, 1, BLUE, '$v_t$', .09), (90 + th, .75, RED, '$i_a$', -.13)): ax.plot([a, a], [-2.05 if a == 90 else (-1.72 if a > 90 else -2.05), A], color=GREY, lw=1.1, ls=(0, (4, 4)), zorder=0)
    ax.text(90 - d - 8, E + .03, '$e_f$', color=BLUE, ha='right', va='bottom', fontsize=21); ax.text(418, .62, '$v_t$', color=BLUE, ha='right', va='top', fontsize=21); ax.text(133, .74, '$i_a$', color=RED, ha='left', va='bottom', fontsize=21)
    ax.set_ylim(-2.35, E * 1.25)
    for a, b, y, n in ((90 - d, 90, -1.95, r'$\delta$'), (90, 90 + th, -1.62, r'$\theta$')):
        ax.annotate('', (b, y), (a, y), arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=1.4, mutation_scale=11, shrinkA=0, shrinkB=0)); ax.text((a + b) / 2, y - .06, n, ha='center', va='top', fontsize=21)
    return f

@fig('EE362/B07_vt_triangle')
def vt_triangle():                   # E = 1, X I = .35 .. drawn with .55 for clarity, cos = .8
    th = np.degrees(np.arccos(.8)); XI = .52; V = np.sqrt(1 - (XI * .8) ** 2) - XI * .6; S = 11; f, ax = canvas(9, 5.6, (-.4, 12.6), (-3.2, 5.4)); v = np.array([V * S, 0]); e = v + P(XI * S, 90 - th); k = np.array([e[0], 0])
    vec(ax, (0, 0), v, color=BLUE); vec(ax, (0, 0), e, color=BLUE); vec(ax, v, e, color=PURPLE); vec(ax, (0, 0), P(3.4, -th), color=RED, lw=3); dash(ax, v, k); dash(ax, k, e); ax.plot([k[0] - .35, k[0] - .35, k[0]], [0, .35, .35], color=INK, lw=1.3)
    angle(ax, (0, 0), 3.2, 0, np.degrees(np.arctan2(*e[::-1])), r'$\delta$', rl=3.7); angle(ax, (0, 0), 1.5, -th, 0, r'$\theta$', rl=2.0); angle(ax, v, 1.3, 90 - th, 90, '')
    dash(ax, v, v + (0, 2.0)); ax.text(v[0] + .55, 1.75, r'$\theta$', ha='center', va='center')
    ax.text(3.6, -.45, '$V_t$', color=BLUE, ha='center', va='center'); ax.text(*(.52 * e + (-.1, .5)), '$E_f$', color=BLUE, ha='center', va='center'); q = (v + e) / 2; ax.text(q[0] - .25, q[1] + .55, '$X_sI_a$', color=PURPLE, ha='right', va='center')
    ax.annotate('', (k[0], -.75), (v[0], -.75), arrowprops=dict(arrowstyle='<|-|>', color=PURPLE, lw=1.3, mutation_scale=12, shrinkA=0, shrinkB=0)); ax.text((v[0] + k[0]) / 2, -1.3, r'$X_sI_a\sin\theta$', color=PURPLE, ha='center', va='center'); ax.text(k[0] + .2, e[1] / 2, r'$X_sI_a\cos\theta$', color=PURPLE, ha='left', va='center'); q = P(3.4, -th); ax.text(q[0] + .45, q[1] - .1, '$I_a$', color=RED, ha='center', va='center'); ax.set_xlim(-.3, 13.6); return f

RA, XS, IR, VR = .015, .1, 1200 / np.sqrt(3), 480   # Chapman 4.2
def Eof(I, pf, s): return np.abs(VR + (RA + 1j * XS) * I * (pf + 1j * s * np.sqrt(1 - pf ** 2)))
@fig('EE362/B07_regulation')
def regulation():
    """terminal voltage of the exercise generator with the field current that gives 480 V at full load"""
    f, ax = plot(8.4, 5.8, 'Load current (% of full load)', 'Terminal voltage (V)'); I = np.linspace(0, 1.25, 126) * IR
    for pf, s, c, n in ((.8, -1, RED, '0.8 lagging'), (1, 0, ORANGE, 'unity'), (.8, 1, BLUE, '0.8 leading')):
        E = Eof(IR, pf, s); z = (RA + 1j * XS) * I * (pf + 1j * s * np.sqrt(1 - pf ** 2)); V = np.sqrt(E ** 2 - z.imag ** 2) - z.real; ax.plot(I / IR * 100, V, color=c); print(n, E, 100 * (E - VR) / VR, 'E^2 V')
        ax.text(3, E + (6 if s <= 0 else -6), n, color=c, va='bottom' if s <= 0 else 'top'); ax.plot([0], [E], 'o', color=c, ms=7, clip_on=False)
        ax.annotate('%+.1f %%' % (100 * (E - VR) / VR), (0, E), (-10, 0), textcoords='offset points', ha='right', va='center', color=c, fontsize=15)
    ax.plot([100], [VR], 'o', color=INK, ms=9, zorder=5); ax.axvline(100, color=GREY, lw=1.2, ls=(0, (5, 4)), zorder=0); ax.axhline(VR, color=GREY, lw=1.2, ls=(0, (5, 4)), zorder=0); ax.text(102, 487, 'full load, 480 V', va='bottom'); ax.set_xlim(0, 125); ax.set_ylim(425, 560); ax.set_yticks([]); ax.spines['left'].set_visible(True); ax.set_ylabel('Terminal voltage', labelpad=78); return f

OCC = np.array([(0, 0), (.25, 31), (.75, 95), (1.25, 162), (1.75, 229), (2.25, 291), (2.75, 347), (3.25, 396.5), (3.75, 438.5), (4.25, 471), (4.75, 497), (5.25, 521), (5.75, 538.5), (6.25, 553.5), (6.75, 564.5), (7.25, 571), (7.75, 577.5), (8.25, 582), (8.75, 586), (9.25, 589), (9.75, 591.5), (10, 593)])   # exercise, as in A07_1
@fig('EE362/B07_field_vs_load')
def field_vs_load():
    """field current for a constant 480 V, with the saturated open-circuit curve of the exercise"""
    f, ax = plot(8.4, 5.8, 'Load current (% of full load)', 'Field current for 480 V (A)'); I = np.linspace(0, 1.2, 100) * IR; xx, vv = OCC[:, 0], OCC[:, 1]; from scipy.interpolate import PchipInterpolator; g = PchipInterpolator(vv, xx)
    for pf, s, c, n, dy in ((.8, -1, RED, '0.8 lagging', .1), (1, 0, ORANGE, 'unity', .1), (.8, 1, BLUE, '0.8 leading', -.12)):
        y = g(Eof(I, pf, s)); ax.plot(I / IR * 100, y, color=c); y1 = g(Eof(IR, pf, s)); print(n, 'If0', y[0], 'IfFL', y1); ax.text(84, float(np.interp(.84 * IR, I, y)) + dy, n, color=c, ha='right', va='bottom' if s <= 0 else 'top'); ax.plot([100], [y1], 'o', color=c, ms=8)
    ax.axvline(100, color=GREY, lw=1.2, ls=(0, (5, 4)), zorder=0); ax.set_xlim(0, 120); ax.set_ylim(3, 7); return f

def rk(fun, x0, t):
    x = np.zeros((len(t), len(x0))); x[0] = x0; h = t[1] - t[0]
    for k in range(len(t) - 1): a = fun(t[k], x[k]); b = fun(t[k] + h / 2, x[k] + h / 2 * a); c = fun(t[k] + h / 2, x[k] + h / 2 * b); d = fun(t[k] + h, x[k] + h * c); x[k + 1] = x[k] + h / 6 * (a + 2 * b + 2 * c + d)
    return x
@fig('EE362/B07_avr_step')
def avr_step():
    """an inductive load of 0.5 pu is switched on at t = 0: flux decay model Xd = 2, Xd' = 0.25, Td0' = 3 s, exciter 0.1 s, PI regulator"""
    Xd, X1, Td, XL, Te, Kp, Ki = 2, .25, 3, 2, .1, 12, 12; t = np.arange(0, 6, .001)
    def m(avr):
        def g(_, x):
            e, ef, q = x; Id = e / (X1 + XL); V = XL * Id; u = np.clip(1 + Kp * (1 - V) + q, 0, 5) if avr else 1; return np.array([(ef - e - (Xd - X1) * Id) / Td, (u - ef) / Te, Ki * (1 - V) if avr and 0 < 1 + Kp * (1 - V) + q < 5 else 0])
        x = rk(g, [1, 1, 0], t); return XL * x[:, 0] / (X1 + XL), x[:, 1]
    f, (a, b) = plt.subplots(2, 1, figsize=(8.4, 6.4), sharex=True, gridspec_kw=dict(hspace=.16, height_ratios=[1.5, 1]))
    for avr, c in ((0, GREY), (1, BLUE)):
        v, ef = m(avr); tt = np.r_[-.6, 0, t]; a.plot(tt, np.r_[1, 1, v], color=c); b.plot(tt, np.r_[1, 1, ef], color=GREY if not avr else RED); print('avr', avr, 'min', v.min(), 'end', v[-1], ef.max(), ef[-1], 't(>.97)', t[np.argmax((v > .97))])
    a.text(5.9, .62, 'constant field current', ha='right', color=GREY); a.text(1.5, 1.035, 'with AVR', color=BLUE, va='bottom'); a.annotate('dip', (.03, .885), (-.18, .78), color=BLUE, ha='center', arrowprops=dict(arrowstyle='-', color=BLUE, lw=1.1)); a.set_ylabel('$V_t$ (pu)', color=BLUE); b.set_ylabel('Field voltage\n(pu)', color=RED); b.set_xlabel('Time after the load is connected (s)'); a.set_ylim(.45, 1.12); b.set_ylim(0, 3.3)
    for q in (a, b): q.spines[['top', 'right']].set_visible(False); q.grid(color=SOFT); q.set_axisbelow(True); q.set_xlim(-.6, 6)
    return f

@fig('EE362/B07_frequency_step')
def frequency_step():
    """load step 0.5 -> 0.8 pu: H = 2 s, turbine and valve 0.4 s, droop 4 %"""
    H, Tg, R = 2, .4, .04; t = np.arange(0, 14, .002); f, ax = plot(8.4, 5.4, 'Time after the load step (s)', 'Frequency (Hz)')
    def run(mode):
        def g(_, x): w, p, q = x; return np.array([(p - .8) / (2 * H), (.5 - (w / R if mode else 0) + q - p) / Tg, -4 * w if mode == 2 else 0])
        return 50 * (1 + rk(g, [0, .5, 0], t)[:, 0])
    for md, c, n in ((0, RED, None), (1, BLUE, None), (2, GREEN, None)): y = run(md); print(md, y.min(), y[-1]); ax.plot(np.r_[-1, 0, t], np.r_[50, 50, y], color=c)
    ax.set_ylim(47.6, 50.5); ax.set_xlim(-1, 14); ax.text(.85, 47.75, 'valve fixed', color=RED); ax.text(7.5, 49.3, 'governor with 4 % droop: 49.4 Hz', color=BLUE, va='top', ha='center'); ax.text(7.5, 50.08, 'set point corrected: 50 Hz', color=GREEN, ha='center', va='bottom'); return f

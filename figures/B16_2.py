from B16_h import *
VLL = 400.; W0 = 2 * pi * 50; S_ = lambda x: np.sin(np.asarray(x) * DEG)

def half_wave(a):
    """three-phase half-wave rectifier: one 120 degree pulse with its limits"""
    t = np.linspace(0, 400, 6000); f, ax = bare(9.4, 5.9, (-45, 455), (-1.75, 1.5)); tax(ax, 0, 425, 0); k = np.floor((t - 30 - a) / 120); vo = S_(t - 120 * k)
    for j, c in enumerate(PHASE): ax.plot(t, S_(t - 120 * j), color=c, lw=1.5, alpha=.65)
    q = (t >= 30 + a) & (t <= 150 + a); shade(ax, t[q], vo[q], color=BLUE, alpha=.18); ax.plot(t, vo, color=INK, lw=3); m = 3 * np.sqrt(3) / 2 / pi * np.cos(a * DEG); dots(ax, 0, 405, m, GREEN); lab(ax, 412, m, '$V_{dc}$', GREEN, ha='left')
    for j, (c, n) in enumerate(zip(PHASE, ('$v_1$', '$v_2$', '$v_3$'))): lab(ax, 90 + 120 * j, 1.13, n, c)
    for x in (30 + a, 150 + a): guide(ax, x, -1.42, max(0, float(S_(30 + a))) if x < 100 else float(S_(150 + a)))
    if a: guide(ax, 30, -1.42, .5); span(ax, 30, 30 + a, -1.38, r'$\alpha$')
    span(ax, 30 + a, 150 + a, -1.38, r'$2\pi/3$'); ax.plot([0, 90], [1, 1], color=GREY, lw=1.1, ls=DASH); lab(ax, -4, 1, r'$\sqrt{2}V_{ph}$', ha='right'); w = dict(bbox=dict(fc='white', ec='none', pad=.8, alpha=.85))
    lab(ax, 30 + a - 3, -.17, r'$\pi/6$' if not a else r'$\pi/6+\alpha$', ha='right' if a else 'center', **w); lab(ax, 150 + a + 3, -.17, r'$5\pi/6$' if not a else r'$5\pi/6+\alpha$', ha='left' if a else 'center', **w); return f
@fig('EE463/B16_half_wave_average')
def hw0(): return half_wave(0)
@fig('EE463/B16_half_wave_average_alpha')
def hw45(): return half_wave(45)

@fig('EE463/B16_firing_sequence')
def firing_sequence():
    """six gate signals with double pulses, conduction intervals and output voltage at 30 degrees"""
    a = 30; t = np.linspace(0, 480, 8000); f, ax = bare(14, 7.6, (-52, 512), (-8.5, 2.5)); s = (t - a) % 60 + a + 60; v = S_(s); ax.plot(t, 1.9 * v, color=BLUE, lw=3); tax(ax, 0, 492, 0); lab(ax, -8, 1.7, '$v_d$', BLUE, ha='right', fontsize=20)
    pairs = ('$v_{cb}$', '$v_{ab}$', '$v_{ac}$', '$v_{bc}$', '$v_{ba}$', '$v_{ca}$', '$v_{cb}$', '$v_{ab}$')
    for k, n in enumerate(pairs): lab(ax, (15 if k == 0 else a + 60 * k - 30), .55, n, fontsize=18)
    for j in range(6):
        y = -1.7 - 1.12 * j; c = PHASE[(0, 2, 1, 0, 2, 1)[j]]; lab(ax, -8, y + .33, '$T_%d$' % (j + 1), c, ha='right', fontsize=20); ax.plot([0, 480], [y, y], color=LIGHT, lw=1.2, zorder=0)
        for n in (-1, 0, 1):
            x0 = a + 60 * j + 360 * n; x1 = x0 + 120
            if min(x1, 480) > max(x0, 0): ax.add_patch(Rectangle((max(x0, 0), y), min(x1, 480) - max(x0, 0), .66, fc=c, alpha=.2, ec='none'))
            for x, col in ((x0, INK), (x0 + 60, GREY)):
                if 0 <= x <= 470: ax.add_patch(Rectangle((x, y), 7, .82, fc=col, ec='none', zorder=3))
    for k in range(8): guide(ax, a + 60 * k, -1.7 - 5.6, 1.9 * float(S_(a + 120)) if 0 else 0)
    ax.annotate('first pulse', (a + 7, -1.0), (52, -.5), color=INK, ha='left', va='center', arrowprops=dict(arrowstyle='-', color=INK, lw=1.1), fontsize=16); ax.annotate('second pulse', (a + 67, -1.0), (112, -.5), color=GREY, ha='left', va='center', arrowprops=dict(arrowstyle='-', color=GREY, lw=1.1), fontsize=16)
    lab(ax, a + 5, -7.8, r'$\alpha$'); span(ax, a + 60, a + 120, -7.8, r'$60^\circ$'); return f

@fig('EE463/B16_p_pulse')
def p_pulse():
    """one pulse of a p-pulse rectifier with the peak of the phase at the origin"""
    p = 6; a = 25; w = 180 / p; t = np.linspace(-100, 100, 2000); f, ax = bare(8.6, 6.2, (-112, 122), (-.55, 1.35)); ax.plot(t, np.cos(t * DEG), color=BLUE, **THIN); q = (t >= a - w) & (t <= a + w); shade(ax, t[q], np.cos(t[q] * DEG), color=BLUE, alpha=.2); ax.plot(t[q], np.cos(t[q] * DEG), color=BLUE, lw=3.6); tax(ax, -100, 110, 0, r'$\theta$', zero=False); yaxis(ax, 0, 1.28, '$v$', BLUE)
    for x in (a - w, a + w): guide(ax, x, -.36, np.cos(x * DEG))
    m = p / pi * np.sin(pi / p) * np.cos(a * DEG); ax.plot([a - w, a + w], [m, m], color=GREEN, ls=DASH, lw=2); lab(ax, a + w + 3, m + .02, '$V_d$', GREEN, ha='left'); lab(ax, -3, 1.06, '$V_m$', BLUE, ha='right'); ax.plot([a, a], [0, -.13], color=INK, lw=1.4); span(ax, 0, a, -.09, '', dy=0); lab(ax, a / 2, -.17, r'$\alpha$'); span(ax, a - w, a + w, -.33, r'$2\pi/p$'); ax.plot([0, 0], [0, -.13], color=INK, lw=1.4)
    lab(ax, a - w - 3, -.17, r'$\alpha-\pi/p$', ha='right'); lab(ax, a + w + 3, -.17, r'$\alpha+\pi/p$', ha='left', bbox=dict(fc='white', ec='none', pad=1)); return f

@fig('EE463/B16_line_current_rms')
def line_current():
    """phase current of the bridge: 120 degree blocks, fundamental and rms value"""
    t = np.linspace(-10, 400, 5000); x = t % 360; i = np.where((x > 30) & (x < 150), 1, np.where((x > 210) & (x < 330), -1, 0)); k = 2 * np.sqrt(3) / pi; f, ax = bare(9, 8, (-52, 445), (-4.55, 1.55))
    ax.plot(t, i, color=RED, lw=3); ax.plot(t, k * S_(t), color=RED, lw=1.8, ls=DASH); tax(ax, -10, 415, 0); lab(ax, -14, .98, '$I_d$', RED, ha='right'); dots(ax, -10, 30, 1); lab(ax, 172, .8, '$i_{a1}$', RED); lab(ax, 345, -.85, '$i_a$', RED)
    span(ax, 30, 150, .42, r'$120^\circ$'); y = -4; q = i ** 2; ax.fill_between(t, y, y + 1.5 * q, color=RED, alpha=.18, lw=0); ax.plot(t, y + 1.5 * q, color=RED); tax(ax, -10, 415, y); lab(ax, -14, y + 1.5, '$I_d^2$', RED, ha='right'); dots(ax, -10, 400, y + 1, GREEN); lab(ax, 403, y + 1.03, r'$\frac{2}{3}I_d^2$', GREEN, ha='left', fontsize=22); lab(ax, 90, y + .5, '$i_a^2$', RED, fontsize=20)
    for z in (180, 360): lab(ax, z, y - .25, r'$%s\pi$' % ('' if z == 180 else '2'))
    return f

@fig('EE463/B16_pq_locus')
def pq_locus():
    """active and reactive power at constant dc current"""
    f, ax = canvas(9.4, 6.4, (-1.45, 1.5), (-.42, 1.45)); s = dict(arrowstyle='-|>', color=INK, lw=1.6, mutation_scale=18, shrinkA=0, shrinkB=0); ax.annotate('', (1.4, 0), (-1.35, 0), arrowprops=s); ax.annotate('', (0, 1.33), (0, -.1), arrowprops=s); ax.text(1.4, -.1, '$P$', color=ORANGE, ha='center', fontsize=21); ax.text(.05, 1.33, '$Q_1$', color=RED, va='center', fontsize=21)
    t = np.linspace(0, 180, 200) * DEG
    for r, c, w, n in ((1, INK, 2.8, '$I_d$'), (.5, GREY, 1.8, '$I_d/2$')): ax.plot(r * np.cos(t), r * np.sin(t), color=c, lw=w)
    ax.text(-.5 * np.cos(50 * DEG) + .05, .5 * np.sin(50 * DEG) - .08, 'half the current', color=GREY, ha='center', va='center', fontsize=14, bbox=dict(fc='white', ec='none', pad=1)) if 0 else None
    for a in (0, 30, 60, 90, 120, 150, 180): x, y = np.cos(a * DEG), np.sin(a * DEG); ax.plot([x], [y], 'o', color=INK, ms=7); ax.text(1.1 * x + (.02 if a == 90 else 0) + (.1 if a == 90 else 0), 1.1 * y + (.07 if a in (0, 180) else .02), r'$%d^\circ$' % a, ha='center', va='center')
    x, y = np.cos(30 * DEG), .5; ax.annotate('', (x, y), (0, 0), arrowprops=dict(arrowstyle='-|>', color=INK, lw=2.4, mutation_scale=20, shrinkA=0, shrinkB=0)); ax.text(.5, .37, '$S_1$', ha='center', va='center'); ax.plot([x, x], [0, y], color=RED, lw=2.6); ax.plot([0, x], [0, 0], color=ORANGE, lw=4, zorder=3); angle(ax, (0, 0), .27, 0, 30, r'$\alpha$')
    ax.text(.55, -.12, 'rectifier', ha='center', va='center'); ax.text(-.6, -.12, 'inverter', ha='center', va='center'); ax.text(-.3, .27, '$I_d/2$', color=GREY, ha='center', va='center'); return f

@fig('EE463/B16_commutation_loop')
def commutation_loop():
    """phases a and c during the overlap of T1 and T5"""
    d = circ(22); y1, y5, yb = 4.6, 2.3, -.6
    for y, n, i, t, c in ((y1, '$v_{an}$', '$i_a$', '$T_1$', RED), (y5, '$v_{cn}$', '$i_c$', '$T_5$', BLUE)):
        d += elm.SourceSin().endpoints((0, y), (1.8, y)).color(c); T(d, (.9, y + .85), n, c); W(d, (1.8, y), (2.4, y)); E(d, elm.Inductor2, (2.4, y), (5, y)); T(d, (3.7, y + .7), '$L_s$'); W(d, (5, y), (6.8, y)); arr(d, (5.3, y + .32), (6.4, y + .32), c); T(d, (5.85, y + .78), i, c); d += elm.SCR().endpoints((6.8, y), (8.8, y)).color(c); T(d, (7.8, y + .9), t, c)
    W(d, (0, y1), (0, yb), (1.2, yb)); W(d, (8.8, y1), (8.8, y5)); W(d, (8.8, y5), (8.8, 2.3)); dot(d, (0, y5), (8.8, y5)); W(d, (8.8, 3.45), (11.6, 3.45), (11.6, 2.1)); dot(d, (8.8, 3.45)); T(d, (9.6, 3.95), 'P'); arr(d, (10.2, 3.75), (11.2, 3.75), RED); T(d, (10.8, 4.25), '$I_d$', RED); T(d, (-.4, y5), '$n$', ha='right')
    bx(d, (11.6, 1.5), 1.7, 1.2, 'Load'); W(d, (11.6, .9), (11.6, yb), (9.6, yb)); d += elm.SCR().endpoints((9.6, yb), (7.6, yb)); T(d, (8.6, yb - .95), '$T_6$'); W(d, (7.6, yb), (5, yb)); E(d, elm.Inductor2, (5, yb), (2.9, yb)); T(d, (3.95, yb - .65), '$L_s$'); d += elm.SourceSin().endpoints((2.9, yb), (1.2, yb)).color(ORANGE); T(d, (2.05, yb - .95), '$v_{bn}$', ORANGE)
    carc(d, (3.2, 3.35), 2.1, .42, 200, -160 + 20, heads=(1, 0), color=PURPLE) if 0 else None; return d

@fig('EE463/B16_overlap3_zoom')
def overlap3():
    """potential of P and the two currents during one commutation"""
    a, u = 35, 22; t = np.linspace(-15, 80, 4000); va, vc = S_(t + 30), S_(t + 150); vp = np.where(t < a, vc, np.where(t < a + u, (va + vc) / 2, va)); i = np.where(t < a, 0, np.where(t < a + u, (np.cos(a * DEG) - np.cos(t * DEG)) / (np.cos(a * DEG) - np.cos((a + u) * DEG)), 1)); f, ax = bare(8.8, 8, (-27, 92), (-2.45, 1.32)); on = (t >= a) & (t <= a + u); ax.fill_between(t[on], vp[on], va[on], color=GREEN, alpha=.3, lw=0)
    ax.plot(t, va, color=RED, lw=1.6, alpha=.8); ax.plot(t, vc, color=BLUE, lw=1.6, alpha=.8); ax.plot(t, vp, color=INK, lw=3.2); tax(ax, -15, 85, 0, zero=False); lab(ax, -10, .2, '$v_{an}$', RED); lab(ax, 72, -.52, '$v_{cn}$', BLUE); lab(ax, 72, 1.08, '$v_{Pn}$'); lab(ax, a + 14.5, .72, '$A_u$', GREEN, fontsize=20); q = a + 9; ax.annotate(r'$\frac{1}{2}(v_{an}+v_{cn})$', (q, float(np.interp(q, t, vp))), (20, -.42), ha='center', va='center', fontsize=20, arrowprops=dict(arrowstyle='-', color=INK, lw=1.1))
    y = -1.95; ax.plot(t, y + .85 * i, color=RED); ax.plot(t, y + .85 * (1 - i), color=BLUE); tax(ax, -15, 85, y, zero=False); lab(ax, 72, y + .97, '$i_a=i_{T1}$', RED); lab(ax, 0, y + .97, '$i_c=i_{T5}$', BLUE); lab(ax, -17, y + .85, '$I_d$', RED, ha='right')
    for x in (a, a + u): guide(ax, x, y - .25, float(np.interp(x, t, va)))
    guide(ax, 0, 0 - .65, .5); span(ax, 0, a, -.62, r'$\alpha$'); span(ax, a, a + u, y - .2, '$u$'); return f

@fig('EE463/B16_dc_equivalent_3ph')
def dc_equivalent3():
    f, (c, b) = plt.subplots(2, 1, figsize=(8, 8.4), gridspec_kw=dict(hspace=.22, height_ratios=[1, 1.35])); c.set_xlim(0, 10); c.set_ylim(-.3, 4.3); c.axis('off'); c.set_aspect('equal')
    wire(c, (1.6, 1.2), (1.6, .3), (8.4, .3)); wire(c, (1.6, 2.4), (1.6, 3.5), (3.6, 3.5)); wire(c, (5.6, 3.5), (8.4, 3.5)); c.add_patch(Circle((1.6, 1.8), .6, fc='white', ec=INK, lw=2.2)); c.text(1.6, 2.08, '+', color=BLUE, ha='center', va='center'); c.text(1.6, 1.5, MIN, color=BLUE, ha='center', va='center')
    c.text(2.4, 1.8, r'$1.35\,V_{ll}\cos\alpha$', color=BLUE, va='center', fontsize=19); z = np.r_[3.6, 3.6 + 2 * (np.arange(12) + .5) / 12, 5.6]; c.plot(z, 3.5 + .22 * np.r_[0, np.tile([1, -1], 6), 0], color=PURPLE, lw=2.2); c.text(4.6, 3.95, r'$R_c=3\omega L_s/\pi$', color=PURPLE, ha='center', va='bottom', fontsize=19); c.text(4.6, 3.1, 'no loss', color=PURPLE, ha='center', va='top')
    for y in (.3, 3.5): c.add_patch(Circle((8.4, y), .1, fc='white', ec=INK, lw=2, zorder=4))
    c.text(8.75, 1.9, r'$V_{d\alpha}$', color=BLUE, va='center', fontsize=20); c.text(8.75, 3.2, '+', color=BLUE, va='center'); c.text(8.75, .6, MIN, color=BLUE, va='center'); c.annotate('', (7.7, 3.85), (6.5, 3.85), arrowprops=dict(arrowstyle='-|>', color=RED, lw=2, mutation_scale=16)); c.text(7.1, 4.15, '$I_a$', color=RED, ha='center')
    I = np.linspace(0, 100, 50); chart(b, '$I_a$ (A)', r'$V_{d\alpha}$ (V)', BLUE); R = 3 * W0 * 1e-3 / pi; print('R', R, 'V', 3 * R2 / pi * VLL * np.cos(30 * DEG), 'drop', 50 * R)
    for a in (0, 30, 45): V = 3 * R2 / pi * VLL * np.cos(a * DEG); b.plot(I, 0 * I + V, color=GREY, lw=1.3, ls=DASH); b.plot(I, V - R * I, color=BLUE); b.text(101, V - R * 100, r'$\alpha=%d^\circ$' % a, va='center', ha='left')
    b.plot([50], [452.8], 'o', color=RED, ms=9); b.annotate('$-15$ V', (50, 460), (57, 492), color=RED, arrowprops=dict(arrowstyle='-', color=RED, lw=1.1), va='center'); b.set_xlim(0, 100); b.set_ylim(330, 560); return f

def overlap_deg(a, I, L=1e-3, V=VLL):
    c = np.cos(np.asarray(a) * DEG) - 2 * W0 * L * I / (R2 * V); return np.where(c < -1, np.nan, np.degrees(np.arccos(np.clip(c, -1, 1))) - a)
@fig('EE463/B16_overlap_angle')
def overlap_angle():
    f, ax = plot(8.4, 6.6, r'Firing angle $\alpha$ (degrees)', 'Overlap $u$ (degrees)'); a = np.linspace(0, 180, 18001)
    for I, c in ((50, BLUE), (100, ORANGE), (200, RED)): u = overlap_deg(a, I); ax.plot(a, u, color=c); print(I, 'u(0,30,90)', overlap_deg(np.array([0, 30, 90.]), I), 'last alpha', a[np.isfinite(u)][-1]); k = 90; ax.text(k, float(overlap_deg(k, I)) + .8, '%d A' % I, color=c, ha='center', va='bottom')
    ax.fill_between([140, 180], [40, 0], [45, 45], color=GREY, alpha=.16, lw=0); ax.plot([135, 180], [45, 0], color=GREY, ls=DASH, lw=1.6); ax.fill_between([135, 140], [45, 40], [45, 45], color=GREY, alpha=.16, lw=0); ax.text(163, 38, 'commutation\nfails', color=INK, ha='center', va='center'); ax.text(128, 41, r'$\alpha+u=180^\circ$', color=GREY, ha='right', va='center'); ax.plot([30], [float(overlap_deg(30, 50))], 'o', color=BLUE, ms=9); ax.annotate('$5.9^\\circ$', (30, 5.9), (22, 2.6), color=BLUE, ha='center', va='center')
    ax.set_xlim(0, 180); ax.set_ylim(0, 45); ax.set_xticks(range(0, 181, 30)); return f

def pcc(I, L1, L2, a):
    """line voltage v_ab at the common point between grid inductance L1 and converter reactor L2, over one period (degrees)"""
    t = np.linspace(0, 420, 84001); vm = R2 * VLL; u = float(overlap_deg(a, I, L1 + L2)); ph = [vm / np.sqrt(3) * S_(t + 30 - 120 * k) for k in range(3)]; di = [0 * t for _ in range(3)]      # v_an crosses v_cn at 0
    for up, x0, inn, out in ((1, 0, 0, 2), (0, 60, 2, 1), (1, 120, 1, 0), (0, 180, 0, 2), (1, 240, 2, 1), (0, 300, 1, 0)):
        s = (t - x0 - a) % 360 < u; q = (ph[inn] - ph[out]) / (2 * (L1 + L2)); di[inn] = di[inn] + np.where(s, q, 0); di[out] = di[out] - np.where(s, q, 0)
    v = [p - L1 * d for p, d in zip(ph, di)]; return t, ph[0] - ph[1], v[0] - v[1], u
@fig('EE463/B16_notches')
def notches():
    f, axs = plt.subplots(2, 1, figsize=(8.6, 7.8), sharex=True, gridspec_kw=dict(hspace=.24))
    for ax, L2, n in zip(axs, (0, .2e-3), ('without converter reactor', 'with 0.2 mH reactor')):
        t, v0, v, u = pcc(200, .1e-3, L2, 30); chart(ax, '', 'Voltage (V)', BLUE); ax.plot(t, v0, color=GREY, lw=1.4, ls=DASH); ax.plot(t, v, color=BLUE, lw=2.2); ax.set_xlim(0, 420); ax.set_ylim(-640, 640); ax.set_xticks(range(0, 421, 60)); ax.set_title(n, fontsize=18, loc='left', pad=6)
        rho = .1e-3 / (.1e-3 + L2); area = 2 * W0 * .1e-3 * 200; w = v0 - v; sel = (t > 145) & (t < 165) if 0 else abs(w) > 1; print(n, 'u', u, 'us', u / 360 * 2e4, 'depth', rho * R2 * VLL * .5, 'area', area, 'max', w.max(), w.min())
        d = rho * R2 * VLL * .5; ax.annotate('%.0f V deep' % d + ('\nfor %.0f µs' % (u / 360 * 2e4)), (150 + u, -283 + .55 * d), (225, 330), ha='left', va='center', color=RED, arrowprops=dict(arrowstyle='-', color=RED, lw=1.1)); q = (t >= 150) & (t <= 150 + u); ax.fill_between(t[q], v0[q], v[q], color=RED, alpha=.35, lw=0)
    axs[0].text(24, 250, '$v_{ab}$', color=BLUE, ha='center')
    axs[1].set_xlabel(r'$\omega t$ (degrees)'); return f

@fig('EE463/B16_notch_circuit')
def notch_circuit():
    f, ax = canvas(8, 5.6, (0, 9), (0, 6.3)); y = 4.6; acsrc(ax, .7, y, .5); wire(ax, (1.2, y), (1.9, y)); t = np.linspace(0, 4 * pi, 200)
    for x in (1.9, 5.0): ax.plot(x + 1.5 * t / t[-1], y + .24 * abs(np.sin(t)), color=PURPLE, lw=2.4)
    wire(ax, (3.4, y), (5.0, y)); wire(ax, (6.5, y), (7.3, y)); thybox(ax, 7.95, y, 1.3); ax.plot([4.2], [y], 'o', color=BLUE, ms=11, zorder=5); wire(ax, (4.2, y), (4.2, 2.2)); box(ax, 3.1, 1.2, 2.2, 1.0, 'other loads')
    ax.text(2.65, y + .62, '$L_{s1}$', color=PURPLE, ha='center', fontsize=21); ax.text(5.75, y + .62, '$L_{s2}$', color=PURPLE, ha='center', fontsize=21); ax.text(.7, y - .95, 'grid', ha='center', va='center'); ax.text(2.65, y - .5, 'grid and\ntransformer', ha='center', va='center', color=GREY, fontsize=15) if 0 else None; ax.text(5.75, y - .4, 'reactor', ha='center', va='center', color=GREY); ax.text(2.65, y - .4, 'supply', ha='center', va='center', color=GREY)
    ax.text(7.95, y - 1.0, 'converter', ha='center', va='center'); ax.annotate('common point:\n$v_{ab}$ has notches', (4.2, y + .15), (4.2, 5.95), color=BLUE, ha='center', va='center', arrowprops=dict(arrowstyle='-', color=BLUE, lw=1.1)); return f

from kit import *
from A16_h import *
D = np.pi / 180
PH = lambda t, k: np.sin((t + 30 - 120 * k) * D)                    # phase voltages, t in degrees from the crossing of v_cn and v_an
LL = lambda t, a, b: PH(t, a) - PH(t, b)
SEQ = ((2, 1), (0, 1), (0, 2), (1, 2), (1, 0), (2, 0))              # (top, bottom) phase of v_d: cb ab ac bc ba ca, pair k starts at alpha + 60 (k - 1)
def pair(t, a): k = np.floor((t - a) / 60).astype(int) + 1; return k % 6
def pn(t, a, u=0):
    """potentials of the terminals P and N against n; overlap u in degrees"""
    top, bot = np.array([p[0] for p in SEQ]), np.array([p[1] for p in SEQ]); k = pair(t, a); x = (t - a) % 60; P = PH(t, top[k]); N = PH(t, bot[k]); q = (k - 1) % 6; return np.where(x < u, (P + PH(t, top[q])) / 2, P), np.where(x < u, (N + PH(t, bot[q])) / 2, N)
def ia(t, a): x = (t - a) % 360; return np.where(x < 120, 1, np.where((x >= 180) & (x < 300), -1, 0))
def dimr(ax, x0, x1, y, s, dy): ax.annotate('', (x1, y), (x0, y), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.2, shrinkA=0, shrinkB=0)); lab(ax, (x0 + x1) / 2, y + dy, s)
NAMES = ('$v_{an}$', '$v_{bn}$', '$v_{cn}$')

@fig('EE463/3ph_thyristor_nonzero2')
def nz2():
    a = 45; t = np.linspace(-70, 360, 9000); f, ax = bare(14, 4.9, (-85, 378), (-1.75, 2.35)); r3 = 3 ** .5
    for i in range(3):
        ax.plot(t, PH(t, i), color=PHASE[i], lw=1.4, alpha=.8)
        for j in range(3):
            if i != j: ax.plot(t, np.where(LL(t, i, j) >= 0, LL(t, i, j), np.nan), color=GREY, lw=1.1)
    P, N = pn(t, a); ax.plot(t, P - N, color=INK, lw=3.2); u = np.linspace(0, a, 100); ax.fill_between(u, LL(u, 2, 1), LL(u, 0, 1), color=GREEN, alpha=.35, lw=0); m = 3 / np.pi * r3 * np.cos(a * D); ax.plot([-70, 360], [m, m], color=BLUE, ls=(0, (6, 4)), lw=1.8); tax(ax, -70, 368, 0); lab(ax, 27, 1.5, r'$A_\alpha$')
    for k, n in enumerate(('cb', 'ab', 'ac', 'bc', 'ba', 'ca', 'cb')): lab(ax, -30 + 60 * k + (4 if k == 1 else 0), 2.12, f'$v_{{{n}}}$')
    for k in range(-1, 6): guide(ax, a + 60 * k, 1.85, 2.3)
    note(ax, '$v_d$', (-10, LL(-10, 2, 1)), (4, 2.15)); guide(ax, 0, -1.45, 1.5); guide(ax, a, -1.45, 0); lab(ax, -2, -.2, r'$\omega t=0$', bbox=dict(fc='white', ec='none', pad=1)); dimr(ax, 0, a, -1.35, r'$\alpha$', -.2)
    for x, y, i in ((-52, .72, 2), (78, .72, 0), (197, .72, 1), (300, .73, 2)): lab(ax, x, y, NAMES[i], PHASE[i], bbox=dict(fc='white', ec='none', pad=1, alpha=.8))
    ax.annotate('', (310, m), (310, 0), arrowprops=dict(arrowstyle='<|-|>', color=BLUE, lw=1.3, shrinkA=0, shrinkB=0)); lab(ax, 313, .38, r'$V_{d\alpha}$', BLUE, ha='left', bbox=dict(fc='white', ec='none', pad=1)); return f

@fig('EE463/3ph_thyristor_current')
def cur():
    a = 46; t = np.linspace(-60, 360, 9000); f, ax = bare(13, 5.2, (-78, 380), (-2.75, 1.5))
    for i in range(3): ax.plot(t, PH(t, i), color=PHASE[i], lw=1.4, alpha=.9)
    P, N = pn(t, a); ax.plot(t, P, color=INK, lw=3); ax.plot(t, N, color=INK, lw=3); u = np.linspace(0, a, 100); ax.fill_between(u, PH(u, 2), PH(u, 0), color=GREEN, alpha=.35, lw=0); lab(ax, 29, .52, r'$A_\alpha$'); tax(ax, -60, 366, 0)
    for x, y, s, c in ((-42, 1.17, '$v_{Pn}$', INK), (22, 1.17, '$v_{an}$', RED), (142, 1.12, '$v_{bn}$', ORANGE), (262, 1.12, '$v_{cn}$', BLUE), (78, -.72, '$v_{cn}$', BLUE), (18, -1.17, '$v_{Nn}$', INK)): lab(ax, x, y, s, c, bbox=dict(fc='white', ec='none', pad=.5, alpha=.8))
    y = -2.1; ax.plot(t, y + .42 * ia(t, a), color=RED, lw=3); tax(ax, -60, 366, y); lab(ax, a + 62, y + .62, '$i_a$', RED); lab(ax, a + 240, y - .62, '$i_a$', RED); lab(ax, -40, y - .62, '$i_a$', RED)
    for k in (a - 60, a, a + 120, a + 180, a + 300): guide(ax, k, y - .5, 0 if k != a - 60 else .2)
    guide(ax, 0, -.55, 1.3); lab(ax, 2, -.17, r'$\omega t=0$', bbox=dict(fc='white', ec='none', pad=.5)); dimr(ax, 0, a, -.42, r'$\alpha$', -.17); return f

@fig('EE463/3ph_tyhristor_current')
def cur2():
    f, (ax, b) = plt.subplots(2, 1, figsize=(10.5, 8.6), gridspec_kw=dict(height_ratios=(1.25, 1), hspace=.08)); a = 46; t = np.linspace(-72, 360, 9000); ax.axis('off'); b.axis('off'); ax.set_xlim(-90, 385); ax.set_ylim(-1.75, 1.35)
    for i in range(3): ax.plot(t, PH(t, i), color=PHASE[i], lw=1.4, alpha=.9)
    ax.plot(t, .34 * ia(t, a), color=RED, lw=3); ax.plot(t, .34 * 2 * 3 ** .5 / np.pi * np.sin((t + 30 - a) * D), color=RED, ls=(0, (6, 4)), lw=2); tax(ax, -72, 366, 0)
    for x, i in ((-22, 2), (92, 0), (212, 1), (332, 2)): lab(ax, x, 1.1, NAMES[i], PHASE[i])
    lab(ax, a + 112, .5, '$i_a$', RED); lab(ax, 64, .13, '$i_{a1}$', RED); K = dict(color=INK, lw=1.1); ax.plot([-30, -30], [-.62, 0], **K); ax.plot([a - 30] * 2, [-.62, 0], **K); dimr(ax, -30, a - 30, -.52, r'$\phi_1=\alpha$', -.17); ax.plot([0, 0], [-1.5, .5], **K); ax.plot([a, a], [-1.5, .34], **K); dimr(ax, 0, a, -1.25, r'$\alpha$', .15); lab(ax, 0, -1.65, r'$\omega t=0$')
    b.set_xlim(-1.5, 30.5); b.set_ylim(-.17, 1.12); tax(b, 1, 28, 0, '$h$', zero=False); lab(b, .55, .55, r'$\dfrac{I_{sh}}{I_{s1}}$', RED, ha='right')
    for h in (1, 5, 7, 11, 13, 17, 19, 23, 25): b.annotate('', (h, 1 / h), (h, 0), arrowprops=dict(arrowstyle='-|>', color=RED, lw=2.4, mutation_scale=13 if h < 15 else 9, shrinkA=0, shrinkB=0)); lab(b, h, -.09, str(h)); b.annotate({1: '1.0', 5: '0.2', 7: r'$\frac{1}{7}$', 11: r'$\frac{1}{11}$', 13: r'$\frac{1}{13}$'}.get(h, ''), (h, 1 / h), (0, 4), textcoords='offset points', ha='center', va='bottom', fontsize=22 if h > 5 else FS)
    return f

@fig('EE463/thyristor_power_factor')
def pf():
    f, ax = bare(16, 7.8, (-130, 1340), (-1.45, 6.2)); t = np.linspace(0, 360, 4000)
    for k, a in enumerate((0, 30, 60, 90, 120, 150)):
        y = 4.8 - 2.5 * (k % 3); X0 = 720 * (k // 3); ax.plot(t + X0, y + np.sin(t * D), color=BLUE, lw=2); ax.plot(t + X0, y + .45 * ia(t - 30, a), color=RED, lw=2.8); ax.annotate('', (398 + X0, y), (X0, y), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.3, shrinkA=0, shrinkB=0)); lab(ax, 404 + X0, y, r'$\omega t$', ha='left'); lab(ax, X0 - 16, y, rf'$\alpha={a}^\circ$', ha='right')
        ax.plot(t + X0, y + .45 * 2 * 3 ** .5 / np.pi * np.sin((t - a) * D), color=RED, lw=1.5, ls=(0, (5, 4)))
        if a: ax.plot([X0 + 30 + a] * 2, [y + .45, y + .85], color=INK, lw=1); ax.annotate('', (X0 + 30 + a, y + .7), (X0 + 30, y + .7), arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=1.2, mutation_scale=10, shrinkA=0, shrinkB=0)); lab(ax, X0 + 30 + a / 2, y + .7, r'$\alpha$', bbox=dict(fc='white', ec='none', pad=1), fontsize=16)
        ox, sx = 478 + X0, 1470 / 7.65 * 7.8 / 16; O = (ox, y - .25); L = 1.25; ax.plot(*O, 'o', color=INK, ms=6); ax.annotate('', (ox, O[1] + L), O, arrowprops=dict(arrowstyle='-|>', color=BLUE, lw=2.6, mutation_scale=18, shrinkA=0, shrinkB=0)); v = .92 if a else .8; e = (ox + v * sx * np.sin(a * D), O[1] + v * np.cos(a * D)); ax.annotate('', e, O, arrowprops=dict(arrowstyle='-|>', color=RED, lw=3, mutation_scale=18, shrinkA=0, shrinkB=0)); lab(ax, ox - 10, O[1] + L, r'$\mathbf{V}_{an}$', BLUE, ha='right'); lab(ax, e[0] + 9, e[1] - (.0 if a else .1), r'$\mathbf{I}_{a1}$', RED, ha='left')
        if a: q = np.linspace(0, a, 60) * D; ax.plot(ox + .42 * sx * np.sin(q), O[1] + .42 * np.cos(q), color=INK, lw=1.4); lab(ax, ox + .62 * sx * np.sin(a / 2 * D), O[1] + .62 * np.cos(a / 2 * D), r'$\phi$', fontsize=16)
    guide(ax, 30, -.75, 5.9); guide(ax, 750, -.75, 5.9); y = 4.8; lab(ax, 165, y + .85, '$v_{an}$', BLUE); lab(ax, 90, y + .22, '$i_a$', RED); lab(ax, 192, y + .35, '$i_{a1}$', RED); y -= 2.5; ax.annotate('', (105, y + .45), (105, y), arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=1.2, mutation_scale=10, shrinkA=0, shrinkB=0)); lab(ax, 111, y + .2, '$I_d$', RED, ha='left', fontsize=16); return f

@fig('EE463/3ph_thyristor_commutation')
def com3():
    a, u = 27, 22; t = np.linspace(-62, 322, 12000); f, ax = bare(12, 6.8, (-80, 345), (-3.75, 1.75))
    for i in range(3): ax.plot(t, PH(t, i), color=PHASE[i], lw=1.6, ls=(0, (6, 4)))
    P, N = pn(t, a, u); ax.plot(t, P, color=INK, lw=3.2); ax.plot(t, N, color=INK, lw=3.2); q = np.linspace(a, a + u, 50); ax.fill_between(q, (PH(q, 0) + PH(q, 2)) / 2, PH(q, 0), color=GREEN, alpha=.4, lw=0); tax(ax, -62, 332, 0)
    for x, y, s, c in ((-28, 1.12, '$v_{cn}$', BLUE), (140, 1.0, '$v_{bn}$', ORANGE), (258, 1.0, '$v_{cn}$', BLUE)): lab(ax, x, y, s, c)
    note(ax, '$v_{an}$', (13, PH(13, 0)), (6, 1.28), RED); note(ax, '$A_u$', (a + 11, .78), (a + 9, 1.45), GREEN)
    for x, y, s in ((-46, .72, '5'), (72, .72, '1'), (190, .72, '3'), (310, .72, '5'), (-4, -.82, '6'), (133, -.72, '2'), (252, -.72, '4')): lab(ax, x, y, s, fontsize=20)
    for xy in ((a - 4, PH(a - 4, 2)), (a + 14, (PH(a + 14, 0) + PH(a + 14, 2)) / 2), (a + u, .75)): ax.annotate('', xy, (86, .28), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.1, shrinkA=8, shrinkB=0, mutation_scale=12))
    lab(ax, 92, .28, '$v_{Pn}$', bbox=dict(fc='white', ec='none', pad=1)); guide(ax, 0, -.68, .5); lab(ax, 4, -.17, r'$(\omega t=0)$', bbox=dict(fc='white', ec='none', pad=.5), ha='center'); y = -3.2; h = 1.05
    for x in (a, a + u): guide(ax, x, y, 0)
    dimr(ax, 0, a, -.55, r'$\alpha$', .14); lab(ax, a + u / 2, -.55, '$u$'); ax.annotate('', (a + u, -.55), (a + u + 13, -.55), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.2, shrinkA=0, shrinkB=0)); x = np.linspace(a, a + u, 200); i1 = (np.cos(a * D) - np.cos(x * D)) / (np.cos(a * D) - np.cos((a + u) * D)); ax.plot(np.r_[a - 32, x], y + h * np.r_[1, 1 - i1], color=BLUE, lw=3); ax.plot(np.r_[x, a + u + 27], y + h * np.r_[i1, 1], color=RED, lw=3); tax(ax, -62, 332, y)
    lab(ax, -14, y + h + .28, '$I_d$', BLUE); lab(ax, 72, y + h + .28, '$I_d$', RED); note(ax, '$i_c=i_5$', (a + 6, y + h * .8), (-8, y + .45), BLUE); note(ax, '$i_a=i_1$', (a + 17, y + h * .72), (88, y + .45), RED); lab(ax, a - 3, y - .3, r'$\alpha$'); lab(ax, a + u + 9, y - .3, r'$(\alpha+u)$'); return f

@fig('EE463/3ph_thyristor_two_quadrant')
def quad():
    f, ax = bare(8.6, 7, (-.6, 10.8), (-3.6, 4.2)); s = dict(arrowstyle='-|>', color=INK, lw=1.8, mutation_scale=18, shrinkA=0, shrinkB=0); ax.annotate('', (9.6, 0), (0, 0), arrowprops=s); ax.annotate('', (0, 4), (0, -3.4), arrowprops=s); lab(ax, 9.7, 0, '$I_d$', RED, ha='left', fontsize=20); lab(ax, .25, 4, '$V_d$', BLUE, ha='left', fontsize=20); lab(ax, -.25, 0, '0')
    for k in range(6): y = 3 - k; g = lambda x: y - .085 * x; ax.plot([0, 1.9], [g(0), g(1.9)], color=BLUE, lw=3, ls=(0, (4, 2.5))); ax.plot([2.1, 6.6], [g(2.1), g(6.6)], color=BLUE, lw=3); lab(ax, 6.8, g(6.6), rf'$\alpha_{k}$' + (r'$\,=90^\circ$' if k == 3 else ''), ha='left', bbox=dict(fc='white', ec='none', pad=1), zorder=5)
    lab(ax, 8.1, 1.0, 'Rectifier', ha='left'); lab(ax, 8.1, -1.0 - .1, 'Inverter', ha='left'); return f

@fig('EE463/A16_three_phase_bridge_voltage')
def p98():
    t = np.linspace(0, 600, 6000); f, ax = bare(10, 8.3, (-55, 660), (-4.6, 1.95)); y = -3.7; s = 1.15
    for i, c in enumerate(PHASE): ax.plot(t, np.sin((t - 120 * i) * D), color=c)
    ax.plot([0, 600], [1, 1], color=GREY, lw=1, ls=(0, (5, 4))); ax.plot([0, 600], [-1, -1], color=GREY, lw=1, ls=(0, (5, 4))); lab(ax, -8, 1, '$+V_L$', ha='right'); lab(ax, -8, -1, '$-V_L$', ha='right'); tax(ax, 0, 622, 0, 'time'); yaxis(ax, -1.2, 1.75); span(ax, 0, 360, 1.55, 'Periodic time ($T$)'); ax.plot([360, 360], [0, 1.65], color=INK, lw=1.1)
    for x, n, c in ((90, 'A', 0), (210, 'B', 1), (330, 'C', 2), (450, 'A', 0), (570, 'B', 1)): lab(ax, x, 1.2, n, PHASE[c])
    for x in range(90, 541, 90): ax.plot([x, x], [-.05, .05], color=INK, lw=1.3); lab(ax, x + 6, .17 if x != 270 else -.17, f'{x}°', fontsize=14, bbox=dict(fc='white', ec='none', pad=.3, alpha=.8))
    V = lambda i, j: np.sin((t - 120 * i) * D) - np.sin((t - 120 * j) * D)
    for i in range(3):
        for j in range(3):
            if i != j: ax.plot(t, np.where(V(i, j) >= 0, y + s * V(i, j) / 3 ** .5, np.nan), color=GREY, lw=1.1, ls=(0, (5, 4)))
    ax.plot(t, y + s * np.max([V(i, j) for i in range(3) for j in range(3)], 0) / 3 ** .5, color=INK, lw=3); ax.axvspan(30, 90, ymin=(y + 4.6) / 6.55, ymax=(y + s + 4.6) / 6.55, color=BLUE, alpha=.1, lw=0); m = y + s * 3 / np.pi; ax.plot([0, 612], [m, m], color=BLUE, lw=1.4); tax(ax, 0, 622, y, 'time'); yaxis(ax, y, y + 1.75); lab(ax, -8, y + 1.35, r'$V_{DC}$', BLUE, ha='right')
    for k, n in enumerate(('AB', 'AC', 'BC', 'BA', 'CA', 'CB', 'AB', 'AC', 'BC')): guide(ax, 30 + 60 * k, y, .0 if False else np.sin(30 * D)); lab(ax, 60 + 60 * k, y + 1.5, rf'$V_{{{n}}}$', fontsize=16); lab(ax, 30 + 60 * k, y - .2, f'{30 + 60 * k}°', fontsize=14)
    lab(ax, 570, y - .2, '570°', fontsize=14); guide(ax, 570, y, .5); ax.annotate('', (608, m), (608, y), arrowprops=dict(arrowstyle='<|-|>', color=BLUE, lw=1.3, shrinkA=0, shrinkB=0)); lab(ax, 615, y + .6, '$V_{DC}$', BLUE, ha='left'); dimr(ax, 30, 90, y - .5, '60°', -.2); return f

def two(d, x, y0, y1, up, n, lab_=(.5, 0)): e = elm.SCR().endpoints((x, y0), (x, y1)) if up else elm.SCR().endpoints((x, y1), (x, y0)); d += e; T(d, (x + lab_[0], (y0 + y1) / 2 + lab_[1]), n, ha='left' if lab_[0] > 0 else 'right')
@fig('EE463/3ph_thyristor_line_inductance')
def li():
    d = circ(22); H = 10; ys = (7, 5, 3); xs = (0, 2.2, 4.4); W(d, (0, H), (8.4, H)); W(d, (0, 0), (8.4, 0))
    for x, y, a, b, p, c in zip(xs, ys, ('$T_1$', '$T_3$', '$T_5$'), ('$T_4$', '$T_6$', '$T_2$'), 'abc', PHASE):
        two(d, x, 7.6, H, True, a); two(d, x, 0, 2.4, True, b, (-.5, 0) if x == 0 else (-.5, 0)); W(d, (x, 2.4), (x, 7.6)); d += elm.SourceSin().endpoints((-6.6, y), (-4.4, y)).color(c); T(d, (-4.3, y + .55), f'${p}$', c); dot(d, (-4.3, y), open=True); E(d, elm.Inductor2, (-4.2, y), (-1.4, y)); hop(d, -1.4, x, y, [q for q in xs if q < x]); dot(d, (x, y))
    T(d, (-2.8, 7.75), '$L_s$'); W(d, (-6.6, 7), (-6.6, 3)); dot(d, (-6.6, 5), open=True); T(d, (-7.2, 5), '$n$'); isrc(d, (8.4, H), (8.4, 0), '$I_d$'); vdl(d, 6.4, H); dot(d, (2.2, H), (4.4, H), (2.2, 0), (4.4, 0)); T(d, (2.2, H + .55), '$P$'); T(d, (2.2, -.6), '$N$'); return d
def vdl(d, x, H, n='$v_d$'): T(d, (x, H - .7), '+', BLUE); T(d, (x, H / 2), n, BLUE); T(d, (x, .7), MIN, BLUE)

@fig('EE463/dc_motor_thyristor')
def dual():
    d = circ(17); H = 9; ys = (5.6, 4.5, 3.4); W(d, (0, H), (18.8, H)); W(d, (0, 0), (18.8, 0)); T(d, (2.4, H + .8), 'Positive converter'); T(d, (16.4, H + .8), 'Negative converter')
    for x, y, a, b, n in zip((0, 2.4, 4.8), ys, ('$S_{1P}$', '$S_{3P}$', '$S_{5P}$'), ('$S_{4P}$', '$S_{6P}$', '$S_{2P}$'), 'RYB'): two(d, x, 6.2, H, True, a, (-.45, -.25)); two(d, x, 0, 2.8, True, b, (-.45, -.25)); W(d, (x, 2.8), (x, 6.2)); hop(d, -2.4, x, y, [q for q in (0, 2.4) if q < x]); T(d, (-2.6, y), f'$v_{n}$', BLUE, ha='right'); dot(d, (x, y), (x, H), (x, 0))
    for x, y, a, b, n in zip((14, 16.4, 18.8), ys, ('$S_{4N}$', '$S_{6N}$', '$S_{2N}$'), ('$S_{1N}$', '$S_{3N}$', '$S_{5N}$'), 'RYB'): two(d, x, 6.2, H, False, a, (.4, .4)); two(d, x, 0, 2.8, False, b, (-.4, .4)); W(d, (x, 2.8), (x, 6.2)); hop(d, x, 21.2, y, [q for q in (16.4, 18.8) if q > x]); T(d, (21.4, y), f'$v_{n}$', BLUE, ha='left'); dot(d, (x, y), (x, H), (x, 0))
    W(d, (8.6, H), (8.6, 8)); rect(d, 8.35, 5.9, 8.85, 8, INK); W(d, (8.1, 5.9), (8.1, 8)); W(d, (8.6, 5.9), (8.6, 4.6)); W(d, (8.6, 0), (8.6, 1.2)); d += elm.Line().endpoints((8.6, 2.9), (8.6, 2.9)); circle(d, 8.6, 2.9, 1.35); rect(d, 8.2, 4.2, 9.0, 4.6, INK); rect(d, 8.2, 1.2, 9.0, 1.6, INK); T(d, (9.3, 5.1), 'Armature', ha='left'); dot(d, (8.6, H), (8.6, 0)); return d
def circle(d, x, y, r): e = elm.Element(); e.segments.append(schemdraw.segments.SegmentCircle((x, y), r)); d.add(e.at((0, 0)).theta(0))

@fig('EE463/A16_three_phase_half_wave_thyristor')
def half3():
    d = circ(22)
    for y, n, c, k in ((5.6, '$V_{AN}$', RED, 1), (3.6, '$V_{BN}$', ORANGE, 2), (1.6, '$V_{CN}$', BLUE, 3)): W(d, (0, y), (2, y)); d += elm.SCR().endpoints((2, y), (4.4, y)).flip(); W(d, (4.4, y), (5.6, y)); T(d, (-.2, y), n, c, ha='right'); T(d, (2.9, y + .85), f'$S_{k}$')
    W(d, (5.6, 1.6), (5.6, 5.6)); dot(d, (5.6, 3.6)); W(d, (5.6, 3.6), (10, 3.6)); W(d, (10, 3.6), (10, 1.9)); bx(d, (10, .8), 1.9, 2.2, 'Load'); W(d, (10, -.3), (10, -1.6), (0, -1.6)); T(d, (-.2, -1.6), '$N$', ha='right'); ihead(d, (7, 4.05), (8.4, 4.05), '$i_o$'); arr(d, (7.4, -1), (7.4, 2.9), BLUE); T(d, (7.8, 1), '$V_o$', BLUE, ha='left'); return d

@fig('EE463/A16_dual_converter')
def conv12():
    d = circ(22); W(d, (0, 0), (0, 1.8)); W(d, (0, 4), (0, 6), (7, 6), (7, 4)); W(d, (0, 1.8), (0, 0), (7, 0), (7, 1.8)); rect(d, -1.1, 1.8, 1.1, 4); rect(d, 5.9, 1.8, 8.1, 4); d += elm.SCR().endpoints((0, 2), (0, 3.8)); d += elm.SCR().endpoints((7, 3.8), (7, 2)); circle(d, 3.5, 3, 1.15); rect(d, 3.25, 4.15, 3.75, 4.65); rect(d, 3.25, 1.35, 3.75, 1.85); W(d, (3.5, 6), (3.5, 4.65)); W(d, (3.5, 0), (3.5, 1.35)); dot(d, (3.5, 6), (3.5, 0)); T(d, (.35, 1.25), r'conv$_1$', ha='left'); T(d, (6.65, 1.25), r'conv$_2$', ha='right')
    W(d, (-3.4, 3), (-1.1, 3)); dot(d, (-2.5, 3)); T(d, (-3.6, 3), 'ac', ha='right'); W(d, (-2.5, 3), (-2.5, -1.4), (9.2, -1.4), (9.2, 3), (8.1, 3)); return d

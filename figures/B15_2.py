"""EE464/07 three-phase inverters, second pass."""
from A15_lib import *
DASH = dict(color=GREY, lw=1.2, ls=(0, (4, 4)), zorder=0); PI = np.pi
def yname(a, text, color=INK, dx=8): a.annotate(text, (0, a.get_ylim()[1]), (dx, -2), textcoords='offset points', ha='left', va='top', color=color, annotation_clip=False)
def tidy(a, g='y'): a.spines[['top', 'right']].set_visible(False); a.grid(color=SOFT, axis=g); a.set_axisbelow(True)

@fig('EE464/B15_leg_paths')
def leg_paths():
    """one leg: forbidden state, current out of the leg, current into the leg"""
    d = circuit(fontsize=19); y0, m, y1 = 0, 3, 6
    for x, k in ((0, 0), (5.6, 1), (11.4, 2)):
        ln(d, (x - .8, y1), (x + 1.9, y1)); ln(d, (x - .8, y0), (x + 1.9, y0)); cu, cd = [(RED, RED), (RED, ORANGE), (ORANGE, RED)][k]
        if k == 0:
            for a, b, n in ((m, y1, '$T_{A+}$'), (y0, m, '$T_{A-}$')): ln(d, (x, a), (x, b), color=RED); lab(d, (x - .35, (a + b) / 2), n, RED, ha='right'); diode(d, x + 1.4, a, b, None, color=GREY)
            tip(d, (x, 4.9), (x, 4.3), .4, RED); tip(d, (x, 1.8), (x, 1.2), .4, RED); lab(d, (x + .5, -1), 'short circuit', RED)
        else:
            blade(d, x, m, y1, '$T_{A+}$', color=cu if k == 1 else GREY); blade(d, x, y0, m, '$T_{A-}$', color=cd if k == 2 else GREY); diode(d, x + 1.4, m, y1, '$D_{A+}$', color=cu if k == 2 else GREY); diode(d, x + 1.4, y0, m, '$D_{A-}$', color=cd if k == 1 else GREY)
            ln(d, (x + 1.4, m), (x + 3.4, m), color=RED); tip(d, *(((x + 2.4, m), (x + 3.0, m)) if k == 1 else ((x + 3.0, m), (x + 2.4, m))), .4, RED); lab(d, (x + 2.8, m + .5), '$i_A$', RED); lab(d, (x + 1, -1), '$T_{A+}$ or $D_{A-}$' if k == 1 else '$T_{A-}$ or $D_{A+}$', INK)
        ln(d, (x, m), (x + 1.4, m), color=GREY if k == 0 else RED); dot(d, (x, m), (x + 1.4, m), (x, y0), (x, y1))
    return d

def hyst(n=20000, HB=.14, slope=14):
    t = np.linspace(0, 2 * PI, n); r = np.sin(t); i = np.zeros(n); u = 1; h = t[1]
    for k in range(n - 1):
        if i[k] > r[k] + HB: u = -1
        elif i[k] < r[k] - HB: u = 1
        i[k + 1] = i[k] + h * (u * slope / 2 - 3 * r[k]) / 2
    return t, r, i
@fig('EE464/B15_pwm_overview')
def pwm_overview():
    """the five methods, each by its characteristic picture"""
    f, axs = plt.subplots(3, 2, figsize=(9, 7.6), gridspec_kw=dict(hspace=.5, wspace=.12)); axs = axs.ravel(); t = np.linspace(0, 2 * PI, 2000); q = 1 / np.sin(PI / 3)
    for a in axs: a.spines[:].set_visible(False); a.set_xticks([]); a.set_yticks([]); a.set_xlim(-.1, 2 * PI + .1); a.set_ylim(-1.35, 1.35)
    ti = lambda a, s: a.set_title(s, fontsize=18, fontweight='bold', pad=4)
    a = axs[0]; ti(a, 'Square-wave'); a.plot([0, 0, PI, PI, 2 * PI, 2 * PI], [0, 1, 1, -1, -1, 0], color=BLUE); a.plot([0, 2 * PI], [0, 0], color=INK, lw=1)
    a = axs[1]; ti(a, 'Sinusoidal'); a.plot(*corners(15, 2 * PI), color=GREY, lw=1.3); a.plot(t, .9 * np.sin(t), color=BLUE)
    a = axs[2]; ti(a, 'Hysteresis'); T, r, i = hyst(); a.plot(T, r + .14, color=GREY, lw=1.1, ls='--'); a.plot(T, r - .14, color=GREY, lw=1.1, ls='--'); a.plot(T[::5], i[::5], color=RED, lw=1.8)
    a = axs[3]; ti(a, 'Space-Vector'); a.set_aspect('equal'); a.set_xlim(-1.05, 1.05); a.set_ylim(-1, 1); w = np.arange(7) * PI / 3; a.plot(np.cos(w), np.sin(w), color=INK, lw=1.6)
    for k in w[:6]: a.annotate('', (np.cos(k), np.sin(k)), (0, 0), arrowprops=dict(arrowstyle='-|>', color=BLUE, lw=1.6, mutation_scale=12, shrinkA=0, shrinkB=0))
    a.annotate('', (.66 * np.cos(.6), .66 * np.sin(.6)), (0, 0), arrowprops=dict(arrowstyle='-|>', color=RED, lw=2.6, mutation_scale=16, shrinkA=0, shrinkB=0))
    a = axs[4]; ti(a, 'Third harmonic injection'); a.plot(t, q * np.sin(t), color=GREY, lw=1.5, ls=(0, (4, 3))); a.plot(t, q * (np.sin(t) + np.sin(3 * t) / 6), color=BLUE); [a.plot([0, 2 * PI], [k, k], **DASH) for k in (-1, 1)]
    axs[5].axis('off'); return f

@fig('EE464/B15_six_step_legs')
def six_step_legs():
    f, axs = waves(3, w=8, h=1.85); f.subplots_adjust(hspace=.3); th = np.linspace(0, 2 * PI, 7201)[:-1] + 1e-4
    for a, k, c, n, up, lo in zip(axs, range(3), PHASE, 'ABC', ('S_1', 'S_3', 'S_5'), ('S_4', 'S_6', 'S_2')):
        s = np.where(np.sin(th - k * 2 * PI / 3) > 0, .5, -.5); x, y = edges(th, s); a.plot(x, y, color=c, lw=3); shade(a, x, y, color=c, alpha=.1); axis(a, f'$v_{{{n}0}}$', '', x=(0, 2 * PI), y=(-.5, .5))
        for j in range(7): a.plot([j * PI / 3] * 2, [-.62, .62], **DASH)
        for p, sg in ((k * 2 * PI / 3 + PI / 2, 1), (k * 2 * PI / 3 + 3 * PI / 2, -1)):
            for z in (p - 2 * PI, p, p + 2 * PI):
                if .4 < z < 2 * PI - .4: a.text(z, sg * .25, f'${up if sg > 0 else lo}$', ha='center', va='center', color=c)
    for j in range(1, 7): axs[2].text(j * PI / 3, -.72, f'{60 * j}°', ha='center', va='top')
    axs[2].set_ylim(-.95, .7); return f

@fig('EE464/B15_star_point')
def star_point():
    """load seen by the dc link in two of the six states"""
    d = circuit(fontsize=23)
    for x, up, dn, k in ((0, 'A', 'BC', 0), (9.2, 'AB', 'C', 1)):
        d += elm.BatteryCell().endpoints((x, 6), (x, 0)); lab(d, (x - .5, 3), '$V_{dc}$', BLUE, ha='right'); ln(d, (x, 6), (x + 3.4, 6)); ln(d, (x, 0), (x + 3.4, 0)); X = x + 3.4
        for y, names in (((6, 3), up), ((3, 0), dn)):
            xs = [X] if len(names) == 1 else [X - .85, X + .85]
            for q, n in zip(xs, names): d += elm.ResistorIEC().endpoints((q, y[0]), (q, y[1])).color(PHASE['ABC'.index(n)]); lab(d, (q + (-.42 if q <= X and len(names) == 2 else .42), (y[0] + y[1]) / 2), f'${n}$', PHASE['ABC'.index(n)], ha='right' if q <= X and len(names) == 2 else 'left')
            if len(names) == 2: ln(d, (X - .85, y[0]), (X + .85, y[0])); ln(d, (X - .85, y[1]), (X + .85, y[1]))
        dot(d, (X, 3)); t1, t2 = (r'$\frac{2}{3}V_{dc}$', r'$\frac{1}{3}V_{dc}$') if k == 0 else (r'$\frac{1}{3}V_{dc}$', r'$\frac{2}{3}V_{dc}$')
        lab(d, (X + (2.1 if k == 0 else 2.7), 4.5), t1, BLUE, fs=27); lab(d, (X + (2.7 if k == 0 else 2.1), 1.5), t2, BLUE, fs=27); lab(d, (X + 1.35, 3), '$N$', INK); lab(d, (x + 2.2, -1), ('$A$ high' if k == 0 else '$A$ and $B$ high'), INK)
    return d

@fig('EE464/B15_triplen_phasors')
def triplen_phasors():
    """harmonic of leg A, of leg B, and their difference"""
    f, axs = plt.subplots(1, 3, figsize=(8.2, 4.1), gridspec_kw=dict(wspace=.05))
    for a, n in zip(axs, (1, 3, 5)):
        a.set_aspect('equal'); a.axis('off'); a.set_xlim(-1.75, 1.75); a.set_ylim(-1.9, 1.9); A = np.array([1, 0.]) if n != 3 else np.array([1, .0]); w = -n * 2 * PI / 3; B = np.array([np.cos(w), np.sin(w)]); R = np.array([[0, -1], [1, 0]]); A, B = R @ A, R @ B
        a.add_patch(Circle((0, 0), 1, fc='none', ec=LIGHT, lw=1.2)); off = .06 if n == 3 else 0
        vec(a, (-off, 0), A + [-off, 0], color=RED, lw=3); vec(a, (off, 0), B + [off, 0], color=ORANGE, lw=3); a.text(A[0] - (.36 if n == 3 else 0), A[1] + (.22 if n != 3 else .1), '$V_A$', color=RED, ha='center', va='center', fontsize=20); a.text(*(1.28 * B if n != 3 else [.42, 1.1]), '$V_B$', color=ORANGE, ha='center', va='center', fontsize=20)
        if n != 3: vec(a, B, A, color=BLUE, lw=2.4); M = (A + B) / 2; a.text(M[0] + (.42 if B[0] > 0 else -.42), M[1] + .2, r'$\sqrt{3}$', color=BLUE, ha='center', va='center', fontsize=20)
        a.set_title(f'$n={n}$', fontsize=22, pad=2); a.text(0, -1.65, '$V_{AB}=0$' if n == 3 else r'$V_{AB}=\sqrt{3}\,V_A$', color=BLUE, ha='center', fontsize=20)
    return f

@fig('EE464/B15_vab_fundamental')
def vab_fundamental():
    f, a = waves(1, w=8, h=5); t = np.linspace(0, 2 * PI, 1000); p = PI / 6; x = [0, p, p, 5 * p, 5 * p, 7 * p, 7 * p, 11 * p, 11 * p, 2 * PI]; y = [0, 0, 1, 1, 0, 0, -1, -1, 0, 0]; q = 4 / PI * np.cos(p)
    shade(a, x, y, color=BLUE, alpha=.1); a.plot(t, q * np.sin(t), color=RED); a.plot(x, y, color=BLUE, lw=3); axis(a, '', r'$\omega t$', x=(0, 2 * PI), y=(-1.15, 1.2)); yname(a, '$v_{AB}$', BLUE); ymark(a, 1, '', x1=p); ymark(a, q, '', x1=PI / 2)
    a.annotate('$V_{dc}$', (0, 1), (-8, -5), textcoords='offset points', ha='right', va='center', color=BLUE); a.annotate(r'$1.10\,V_{dc}$', (0, q), (-8, 6), textcoords='offset points', ha='right', va='center', color=RED)
    for v, s, c in ((.816, 'rms, all harmonics: 0.816', BLUE), (.78, 'rms, fundamental: 0.780', RED)): a.plot([5 * p + .05, 2 * PI], [v if c == BLUE else v] * 2, color=c, lw=1.6, ls=(0, (5, 3)))
    a.text(4.5, .88, 'rms, all harmonics: 0.816', color=BLUE, ha='center', va='bottom', fontsize=16); a.text(4.5, .71, 'rms, fundamental: 0.780', color=RED, ha='center', va='top', fontsize=16); return f

def stair(t): s = lambda x: np.where(np.sin(x) > 0, 1., 0.); a, b, c = s(t), s(t - 2 * PI / 3), s(t + 2 * PI / 3); return a - (a + b + c) / 3
@fig('EE464/B15_phase_staircase')
def phase_staircase():
    f, a = waves(1, w=8, h=5); t = np.linspace(1e-6, 2 * PI - 1e-6, 72001); x, y = edges(t, np.round(stair(t), 6)); shade(a, x, y, color=BLUE, alpha=.1); a.plot(t[::50], 2 / PI * np.sin(t[::50]), color=RED); a.plot(np.r_[0, x], np.r_[0, y], color=BLUE, lw=3); axis(a, '', r'$\theta$', x=(0, 2 * PI), y=(-.68, .68)); yname(a, '$v_{AN}$', BLUE)
    ymark(a, 1 / 3, r'$\frac{1}{3}V_{dc}$', color=BLUE); ymark(a, 2 / 3, r'$\frac{2}{3}V_{dc}$', x1=PI / 3, color=BLUE)
    for k, s in ((1, '60°'), (2, '120°'), (3, '180°')): a.plot([k * PI / 3] * 2, [0, 1 / 3], **DASH); a.annotate(s, (k * PI / 3, 0), (0 if k < 3 else 20, -5 if k < 3 else 6), textcoords='offset points', ha='center', va='top' if k < 3 else 'bottom')
    a.annotate(r'fundamental $\frac{2}{\pi}V_{dc}=0.637\,V_{dc}$', (1.9, .603), (3.0, .74), color=RED, va='center', arrowprops=dict(arrowstyle='-', color=RED, lw=1.1)); a.set_ylim(-.75, .88); return f

@fig('EE464/B15_same_harmonics')
def same_harmonics():
    """orders 1, 5, 7, 11, 13 added with the signs of the phase voltage and of the line voltage"""
    f, axs = waves(2, w=8.2, h=3.2); t = np.linspace(0, 2 * PI, 3000)
    for a, sg, k, n, e in zip(axs, ((1, 1, 1, 1, 1), (1, -1, -1, 1, 1)), (2 / PI, 2 * 3 ** .5 / PI), ('$v_{AN}$', '$v_{AB}$'), ('all in phase', '5th and 7th reversed')):
        p = [s * k / h * np.sin(h * t) for s, h in zip(sg, (1, 5, 7, 11, 13))]; a.plot(t, p[0], color=GREY, lw=1.6, ls=(0, (5, 3))); a.plot(t, p[1], color=ORANGE, lw=1.8); a.plot(t, p[2], color=PURPLE, lw=1.8); a.plot(t, sum(p), color=BLUE, lw=3); M = abs(sum(p)).max()
        axis(a, '', r'$\omega t$', x=(0, 2 * PI), y=(-M, M)); yname(a, n, BLUE); a.text(3.35, .82 * M, e, va='center'); a.text(3.35, .42 * M, '5th', color=ORANGE, va='center'); a.text(3.95, .42 * M, '7th', color=PURPLE, va='center')
    return f

@fig('EE464/B15_harmonic_circuit')
def harmonic_circuit():
    d = circuit(fontsize=21); d += elm.SourceSin().endpoints((0, 0), (0, 3.2)).label('$V_{n,L-N}$', color=BLUE); d += elm.Resistor().endpoints((0, 3.2), (3, 3.2)).label('$R$'); d += elm.Inductor2(loops=4).endpoints((3, 3.2), (6, 3.2)).label(r'$j\,n\omega L$'); ln(d, (6, 3.2), (6, 0), (0, 0)); flow(d, (4.6, 0), (3.4, 0), '$I_n$', off=(0, .45)); lab(d, (3, 1.75), 'one circuit for\neach harmonic $n$', GREY); return d

@fig('EE464/B15_example_harmonics')
def example_harmonics():
    """Hart 8-12: 100 V, 60 Hz, 10 ohm, 20 mH"""
    N = 2 ** 16; t = np.arange(N) / N * 2 * PI + 1e-6; v = 100 * stair(t); F = np.fft.rfft(v) / N; h = np.arange(len(F)); F[0] = 0; I = F / (10 + 1j * h * 377 * .02); i = np.fft.irfft(I * N, N); V, J = 2 * abs(F), 2 * abs(I); print('V', V[[1, 5, 7, 11, 13]].round(2), 'I', J[[1, 5, 7, 11, 13]].round(3), 'THD', np.sqrt((V[2:] ** 2).sum()) / V[1], np.sqrt((J[2:] ** 2).sum()) / J[1])
    f, (a, b) = plt.subplots(2, 1, figsize=(8, 6.6), gridspec_kw=dict(hspace=.45)); tidy(a); tidy(b, 'both')
    for n in (1, 5, 7, 11, 13): a.bar(n - .22, 100 * V[n] / V[1], .4, color=BLUE); a.bar(n + .22, 100 * J[n] / J[1], .4, color=RED); n > 1 and (a.text(n - .24, 100 * V[n] / V[1] + 2, f'{100 * V[n] / V[1]:.0f}', color=BLUE, ha='center', fontsize=15), a.text(n + .3, 100 * J[n] / J[1] + 2, f'{100 * J[n] / J[1]:.1f}', color=RED, ha='center', fontsize=15))
    a.set_xticks([1, 5, 7, 11, 13]); a.set_xlabel('$n$', labelpad=0); a.set_ylabel('% of fundamental'); a.text(3, 80, '$V_{n,L-N}$', color=BLUE); a.text(5, 80, '$I_n$', color=RED)
    T = t / 377 * 1e3; x, y = edges(T, np.round(v, 4)); b.plot(x, y, color=BLUE, lw=2.2); b.plot(T[::50], 10 * i[::50], color=RED); b.set_xlabel('Time (ms)'); b.set_xlim(0, 1e3 / 60); b.set_ylim(-80, 80); b.text(8.7, 52, '$v_{AN}$ (V)', color=BLUE); b.text(12, 52, r'$10\times i_A$ (A)', color=RED); return f

@fig('EE464/B15_line_phasor')
def line_phasor():
    f, a = canvas(6.4, 6, (-1.45, 1.75), (-1.35, 1.6)); P = [np.array([np.cos(q), np.sin(q)]) for q in (PI / 2, PI / 2 - 2 * PI / 3, PI / 2 + 2 * PI / 3)]
    for p, c, n, o in zip(P, PHASE, 'ABC', ((-44, -22), (18, -22), (-18, -22))): vec(a, (0, 0), p, f'$V_{{{n}o}}$', c, off=o)
    vec(a, P[1], P[0], '$V_{AB}$', PURPLE, at=.5, off=(34, 8), lw=3); a.add_patch(Arc((0, 0), .36, .36, theta1=-30, theta2=90, color=INK, lw=1.4)); a.text(.36, .04, '120°', ha='center', va='center', fontsize=17)
    a.text(.02, 1.42, r'$|V_{AB}| = 2\,V_{Ao}\sin 60^\circ = \sqrt{3}\,V_{Ao}$', ha='center', va='center', fontsize=20, color=PURPLE); return f

@fig('EE464/B15_voltage_ladder')
def voltage_ladder():
    """rms line voltages, from a 400 V grid with a diode rectifier, V_d = 540 V"""
    f, a = plt.subplots(figsize=(8, 5.4)); a.spines[['top', 'right', 'left']].set_visible(False); a.set_yticks([]); V = 540
    for x, (v, c, n) in enumerate(((400, GREY, 'grid and\nmotor rating'), (V * 3 ** .5 / 2 / 2 ** .5, BLUE, 'SPWM\n$m_a=1$'), (V * 6 ** .5 / PI, RED, 'square\nwave'))): a.bar(x, v, .56, color=c, alpha=.85); a.text(x, v + 8, f'{v:.0f} V', ha='center', color=c, fontsize=22, fontweight='bold')
    a.axhline(400, color=GREY, lw=1.3, ls=(0, (5, 4))); a.set_xticks(range(3)); a.set_xticklabels(['grid and\nmotor rating', 'SPWM\n$m_a=1$', 'square\nwave'], fontsize=18); a.tick_params(length=0); a.text(1, 160, '$0.612\\,V_d$', color='white', ha='center', fontsize=21); a.text(2, 160, '$0.78\\,V_d$', color='white', ha='center', fontsize=21); a.set_ylim(0, 480); a.set_xlim(-.5, 2.5); return f

def sim_dc(ma, ph, mf=45, N=2 ** 18):
    """dc-side current of the bridge for sinusoidal load currents with the amplitude 1"""
    th = np.arange(N) / N * 2 * PI; c = tri(th, mf); return th, sum((ma * np.sin(th - k * 2 * PI / 3) > c) * np.sin(th - k * 2 * PI / 3 - ph) for k in range(3))
def icap(m, ph): return np.sqrt(2 * m * (3 ** .5 / 4 / PI + np.cos(ph) ** 2 * (3 ** .5 / PI - 9 * m / 16)))      # in units of the rms phase current
@fig('EE464/B15_dc_link_3ph')
def dc_link_3ph():
    ph = np.arccos(.85); f, (a, b) = plt.subplots(2, 1, figsize=(8, 7), gridspec_kw=dict(hspace=.42)); th, i = sim_dc(.8, ph, 21); x, y = th[::8], i[::8] * 20 * 2 ** .5; g = th <= 2 * PI / 3 + .01
    tidy(a); a.plot(np.degrees(th[g]), i[g] * 20 * 2 ** .5, color=RED, lw=1.6); m = .75 * .8 * 20 * 2 ** .5 * .85; a.axhline(m, color=PURPLE, ls=(0, (6, 4)), lw=2.2); a.set_xlim(0, 120); a.set_xticks([0, 60, 120]); a.set_xticklabels(['0°', '60°', '120°']); a.set_ylabel('$i_d$ (A)', color=RED); a.set_ylim(-3, 36); a.text(119, m + 1.2, f'average {m:.1f} A', color=PURPLE, ha='right', va='bottom', bbox=dict(fc='white', ec='none', alpha=.85, pad=1.5)); print('average', m, i.mean() * 28.284)
    for M in (.4, .8, 1.):
        for q in (.5, .85, 1): _, j = sim_dc(M, np.arccos(q)); print(M, q, 'sim', j.std() * 2 ** .5, 'formula', icap(M, np.arccos(q)))
    tidy(b, 'both'); M = np.linspace(0, 1, 200)
    for q, c, o in ((1, BLUE, (.62, .585)), (.85, RED, (.8, .44) ), (.5, ORANGE, (.5, .29))): b.plot(M, icap(M, np.arccos(q)), color=c)
    b.text(.33, .64, r'$\cos\varphi=1$', color=BLUE, ha='center'); b.text(.7, .535, '0.85', color=RED, ha='center', va='center'); b.text(.9, .36, '0.5', color=ORANGE, ha='center')
    b.set_xlabel('$m_a$', labelpad=0); b.set_ylabel(r'$I_{C}\,/\,I_{o}$ (rms)'); b.set_xlim(0, 1); b.set_ylim(0, .72); b.plot(.8, icap(.8, ph), 'o', color=RED, ms=9); print('Ic at .8', icap(.8, ph), 20 * icap(.8, ph)); return f

@fig('EE464/B15_inverter_losses')
def inverter_losses():
    """7.8 kW inverter: 540 V, 20 A rms, ma 0.8, cos phi 0.85; IGBT 1.0 V + 25 mohm, diode 1.1 V + 20 mohm, 13 mJ at 600 V, 50 A (Eon + Eoff + Err)"""
    I, m, c = 20 * 2 ** .5, .8, .85; T = 1.0 * I * (1 / (2 * PI) + m * c / 8) + .025 * I * I * (1 / 8 + m * c / (3 * PI)); Dd = 1.1 * I * (1 / (2 * PI) - m * c / 8) + .02 * I * I * (1 / 8 - m * c / (3 * PI)); E = 13e-3 * I / 50 * 540 / 600; Po = 3 * m * 540 / 2 / 2 ** .5 * 20 * c
    N = 200000; q = (np.arange(N) + .5) / N * PI; D = .5 * (1 + m * np.sin(q + np.arccos(c))); i = I * np.sin(q); print('T', T, (D * (i + .025 * i * i)).mean() / 2, 'D', Dd, ((1 - D) * (1.1 * i + .02 * i * i)).mean() / 2, 'E mJ', E * 1e3, 'Psw 8k', 8e3 * E / PI, 'total', 6 * (T + Dd + 8e3 * E / PI), 'Po', Po)
    f, (a, b) = plt.subplots(2, 1, figsize=(8, 7.2), gridspec_kw=dict(hspace=.45, height_ratios=[1, 1.1])); a.spines[:].set_visible(False); a.set_xticks([]); a.set_yticks([]); t = np.linspace(0, 2 * PI, 60000); s = m * np.sin(t + np.arccos(c)) > tri(t, 21); w = np.sin(t); u = np.where(s & (w > 0), w, 0); v = np.where(~s & (w > 0), w, 0)
    a.fill_between(t, u, 0, color=RED, alpha=.75, lw=0); a.fill_between(t, v, 0, color=ORANGE, alpha=.5, lw=0); a.plot(t, w, color=GREY, lw=1.6); axis(a, '$i_A$', '$t$', x=(0, 2 * PI), y=(-1, 1)); a.text(3.4, .8, '$T_{A+}$ conducts', color=RED); a.text(3.4, .4, '$D_{A-}$ conducts', color=ORANGE)
    tidy(b, 'both'); fs = np.linspace(0, 20, 50); y1, y2, y3 = 6 * T + 0 * fs, 6 * Dd + 0 * fs, 6 * E / PI * fs * 1e3; b.stackplot(fs, y1, y2, y3, colors=[RED, ORANGE, BLUE], alpha=.6, lw=0); b.set_xlim(0, 20); b.set_xlabel('$f_s$ (kHz)', labelpad=0); b.set_ylabel('loss (W)'); b.text(.5, 6 * T / 2, 'conduction, IGBT', va='center'); b.text(.5, 6 * T + 3 * Dd, 'conduction, diode', va='center', fontsize=14); b.text(17.2, 175, 'switching', ha='center', color=INK); tot = 6 * (T + Dd + 8e3 * E / PI); b.plot([8, 8], [0, tot], **DASH); b.plot(8, tot, 'o', color=INK); b.annotate(f'{tot:.0f} W at 8 kHz', (8, tot), (3.6, tot + 85), ha='center', arrowprops=dict(arrowstyle='-', lw=1)); return f

@fig('EE464/B15_push_pull_path')
def push_pull_path():
    """conducting path of a full bridge and of a push-pull from a 12 V battery"""
    d = circuit(fontsize=20)
    for y, n, t in ((5.6, 2, 'Full bridge'), (0, 1, 'Push-pull')):
        d += elm.BatteryCell().endpoints((0, y + 3.2), (0, y)); lab(d, (-.6, y + 1.6), '12 V', BLUE, ha='right'); xs = (2, 5.6) if n == 2 else (2,); ln(d, (0, y + 3.2), (.9, y + 3.2))
        rect(d, (2, y + 3.2), 1.9, 1, '1 V', RED, '#fbe9ec'); ln(d, (.9, y + 3.2), (1.05, y + 3.2)); ln(d, (2.95, y + 3.2), (6.4, y + 3.2), (6.4, y + 2.5)); rect(d, (6.4, y + 1.6), 1.7, 1.8, ('10 V' if n == 2 else '11 V'), BLUE, '#e9eef7'); ln(d, (6.4, y + .7), (6.4, y))
        if n == 2: ln(d, (6.4, y), (2.95, y)); rect(d, (2, y), 1.9, 1, '1 V', RED, '#fbe9ec'); ln(d, (1.05, y), (0, y))
        else: ln(d, (6.4, y), (0, y))
        lab(d, (3.5, y + 1.6), t, INK, fs=22); lab(d, (7.6, y + 1.6), 'loss 17 %' if n == 2 else 'loss 8 %', RED, ha='left')
    return d

@fig('EE464/B15_push_pull_vt')
def push_pull_vt():
    """T1 turns off at 10 A: 12 V battery, 20 nH leakage, 10 nF at the transistor, 0.15 ohm"""
    Vd, I, L, C, R = 12, 10, 20e-9, 10e-9, .15; h = 1e-10; n = 20000; v = np.zeros(n); il = np.full(n, float(I)); S = False
    for k in range(n - 1): S = S or v[k] >= 2 * Vd; v[k + 1] = v[k] + h * il[k] / C; il[k + 1] = il[k] + (h * (2 * Vd - v[k + 1] - R * il[k]) / L if S else 0)
    t = np.arange(n) * h * 1e6; t = np.r_[0, 1, 1 + t, 3.0, 3.03, 4]; v = np.r_[.3, .3, v, 24, .3, .3]; f, a = waves(1, w=8, h=4.8); a.plot(t, v, color=BLUE); axis(a, '', 'time', x=(0, 4), y=(0, 40)); yname(a, '$v_{T1}$', BLUE); print('peak', v.max(), 2 * Vd + I * np.sqrt(L / C))
    ymark(a, 24, '$2V_d$', x1=4, color=INK); ymark(a, 12, '$V_d$', x1=4, color=GREY); note(a, 'leakage inductance', (1.09, v.max() - 1), (2.3, 37), PURPLE); a.text(.5, 3, '$T_1$ on', ha='center'); a.text(2, 6, '$T_2$ on', ha='center'); a.text(3.5, 3, '$T_1$ on', ha='center'); return f

@fig('EE464/B15_switch_rating')
def switch_rating():
    """half bridge in square-wave operation, sinusoidal current with a lag of 40 degrees"""
    f, (a, b) = waves(2, w=8, h=3); t = np.linspace(0, 2 * PI, 4000); ph = np.radians(40); i = np.sin(t - ph); on = t < PI
    a.plot([0, 0, PI, PI, 2 * PI, 2 * PI], [0, 0, 0, 1, 1, 0], color=BLUE, lw=3); shade(a, [PI, 2 * PI], [1, 1], color=BLUE, alpha=.1); axis(a, '', r'$\omega t$', x=(0, 2 * PI), y=(0, 1)); yname(a, '$v_{T+}$', BLUE); ymark(a, 1, '$V_{d,max}$', x1=PI, color=BLUE)
    b.plot(t, i, color=LIGHT, lw=1.8, ls=(0, (5, 3))); j = np.where(on, i, 0); b.plot(t[on], i[on], color=RED, lw=3); b.fill_between(t, np.maximum(j, 0), 0, color=RED, alpha=.2, lw=0); b.fill_between(t, np.minimum(j, 0), 0, color=ORANGE, alpha=.35, lw=0); axis(b, '', r'$\omega t$', x=(0, 2 * PI), y=(-1, 1)); yname(b, '$i_{o}$', RED); ymark(b, 1, r'$\sqrt{2}\,I_{o,max}$', x1=PI / 2 + ph, color=RED)
    b.text(2.2, .4, '$T_+$', color=RED, ha='center'); b.text(.42, -.62, '$D_+$', color=ORANGE, ha='center'); return f

@fig('EE464/B15_utilization_table')
def utilization_table():
    F = r'$\frac{4}{\pi\sqrt{2}}\,$'
    return table(['', '$q$', '$V_T$', '$I_T$', '$V_{o1,max}$', 'Utilization', 'Used for'], [['Half bridge', '2', '$V_d$', r'$\sqrt{2}\,I_o$', F + r'$\frac{V_d}{2}$', '0.16', 'low power, split dc link'], ['Full bridge', '4', '$V_d$', r'$\sqrt{2}\,I_o$', F + '$V_d$', '0.16', 'high voltage, high power'], ['Push-pull', '2', '$2V_d$', r'$\sqrt{2}\,I_o/n$', F + r'$\frac{V_d}{n}$', '0.16', 'batteries, low voltage']], (1.9, .7, 1.1, 1.7, 1.9, 1.6, 3.2), rules=(1, 2), rh=.95, fs=21, align0='left')

@fig('EE464/B15_utilization_ma')
def utilization_ma():
    f, a = plot(8, 5, '$m_a$', 'Switch utilization'); m = np.linspace(0, 1, 50); a.plot(m, m / 8, color=BLUE, lw=3); a.axhline(1 / (2 * PI), color=RED, ls=(0, (6, 4))); a.set_xlim(0, 1.05); a.set_ylim(0, .18); a.text(.04, .164, 'square wave, 0.16', color=RED); a.text(.5, .075, '$m_a/8$', color=BLUE, ha='right'); a.plot(1, .125, 'o', color=BLUE, ms=9); a.annotate('0.125: 8 kVA of switches\nfor 1 kVA of output', (1, .125), (.93, .062), ha='right', va='top', arrowprops=dict(arrowstyle='-', color=INK, lw=1)); return f

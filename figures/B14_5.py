"""EE464/09 multilevel inverters: legs as selector switches, distortion and device voltage, switching angles, ripple, neutral point, part count, dead time"""
from B14_lib import *
PI = np.pi
ANG = lambda n: np.arcsin((np.arange(1, n + 1) - .5) / n)
def stair(t, angles): t = np.mod(t, 2 * PI); q = np.where(t < PI, t, t - PI); return np.where(t < PI, 1, -1) * sum(((q > a) & (q < PI - a)) * 1. for a in angles)
def thd(a, n=None):
    """total distortion of the staircase, from its exact rms value"""
    a = np.sort(a); k = np.arange(1, len(a) + 1); e = np.r_[a[1:], PI / 2]; r2 = (k ** 2 * (e - a)).sum() * 2 / PI; v1 = 4 / PI * np.cos(a).sum(); return np.sqrt(2 * r2 / v1 ** 2 - 1), v1

@fig('EE464/B14_level_selector')
def level_selector():
    f, ax = cv(-1.6, 17.2, -6.2, 6.2, .62); t = np.linspace(0, 2 * PI, 3000); u = np.linspace(0, 12, 12001)
    for k, (m, n) in enumerate(((2, 'Two levels'), (3, 'Three levels'), (5, 'Five levels'))):
        x = 6.0 * k; ys = np.linspace(.4, 4.8, m); L(ax, (x, .4), (x, 4.8), lw=2)
        for a, b in zip(ys[:-1], ys[1:]): ax.add_patch(Rectangle((x - .4, (a + b) / 2 - .11), .8, .22, fc='white', ec='none', zorder=3.5)); L(ax, (x - .32, (a + b) / 2 + .11), (x + .32, (a + b) / 2 + .11), lw=2.8, z=4); L(ax, (x - .32, (a + b) / 2 - .11), (x + .32, (a + b) / 2 - .11), lw=2.8, z=4)
        for y in ys: L(ax, (x, y), (x + 1.35, y)); term(ax, (x + 1.45, y)); dots(ax, (x, y))
        ar(ax, (x + 3.0, 2.6), (x + 1.6, ys[-1] - .02), RED, lw=2.8, ms=18); dots(ax, (x + 3.0, 2.6), r=.1); L(ax, (x + 3, 2.6), (x + 3.9, 2.6)); term(ax, (x + 4.0, 2.6)); T(ax, x + 1.6, 5.8, n, fs=20, fontweight='bold')
        ar(ax, (x - .85, .45), (x - .85, 4.75), BLUE, style='<|-|>', lw=1.3) if k == 0 else None; T(ax, x - 1.25, 2.6, '$V_{dc}$', BLUE, fs=19) if k == 0 else None
        N = m - 1; r = .92 * np.sin(t) * N / 2 + N / 2; c = np.abs((t * 21 / 2 / PI) * 2 % 2 - 1); lo = np.clip(np.floor(r), 0, N - 1); y = (lo + (r - lo > c)) / N * 3.6 - 5.4; X = x - .4 + t / 2 / PI * 4.6; ax.plot(X, y, color=BLUE, lw=1.7); ax.plot(X, r / N * 3.6 - 5.4, color=RED, lw=2, ls=(0, (5, 3)))
        s = 3.6 / N; ar(ax, (x + 4.65, -5.4), (x + 4.65, -5.4 + s), PURPLE, style='<|-|>', lw=1.4, ms=11); T(ax, x + 4.8, -5.4 + s / 2, ('$V_{dc}$', r'$\frac{V_{dc}}{2}$', r'$\frac{V_{dc}}{4}$')[k], PURPLE, ha='left', fs=19)
    return f

@fig('EE464/B14_levels_thd')
def levels_thd():
    m = np.array([2, 3, 4, 5, 6, 7, 8, 9, 10, 11]); D = []
    for q in m:
        n = q - 1
        if n % 2 == 0: a = ANG(n // 2)
        else:                                                                                           # even number of levels: no zero level, half steps first
            j = np.arange(0, (n + 1) // 2); a = np.arcsin(2 * j / n)
        w = np.ones(len(a)) if n % 2 == 0 else np.r_[.5, np.ones(len(a) - 1)]; t = (np.arange(400000) + .5) / 400000 * PI / 2; v = sum(c * (t > b) for c, b in zip(w, a)); v1 = 4 / PI * (w * np.cos(a)).sum(); D.append(100 * np.sqrt(2 * (v ** 2).mean() / v1 ** 2 - 1))
    D = np.array(D); print('THD', dict(zip(m, np.round(D, 1)))); f, (a, b) = plt.subplots(2, 1, figsize=(8, 7.4), sharex=True, gridspec_kw=dict(hspace=.2)); [clean(x) for x in (a, b)]
    a.bar(m, D, color=BLUE, width=.55); b.bar(m, 6 / (m - 1), color=PURPLE, width=.55); a.set_ylabel('Voltage THD (%)'); b.set_ylabel('Device blocks (kV)'); b.set_xlabel('Number of levels $m$'); b.set_xticks(m); a.set_ylim(0, 56); b.set_ylim(0, 6.9)
    for q, v in zip(m, D): a.text(q, v + 1.2, f'{v:.0f}', ha='center', color=BLUE)
    for q in m: b.text(q, 6 / (q - 1) + .15, f'{6 / (q - 1):.2g}', ha='center', color=PURPLE)
    a.text(11.4, 47, 'staircase, no PWM', ha='right'); b.text(11.4, 5.7, '$V_{dc}$ = 6 kV', ha='right'); return f

@fig('EE464/B14_angles')
def angles():
    f, axs = plt.subplots(2, 2, figsize=(9.6, 7.4), gridspec_kw=dict(width_ratios=[1, 1.05], hspace=.5, wspace=.36)); t = np.linspace(0, 2 * PI, 4000); H = np.arange(1, 20, 2)
    for (a, b), an, c in zip(axs, ((22.5, 58.5), (20.571, 56.571)), (BLUE, GREEN)):
        r = np.radians(an); a.plot(t, stair(t, r), color=c); a.set_xticks([]); a.set_yticks([]); a.spines[:].set_visible(False); axis(a, '$v_o/V_{dc}$', '$\\omega t$', x=(0, 2 * PI), y=(-2, 2)); V = 4 / PI / H * np.abs(np.cos(np.outer(H, r)).sum(1)); print(an, np.round(V, 4), 'THD', thd(r)); p = 100 * V / V[0]
        a.text(PI * 1.05, 1.75, f'$\\alpha_1$ = {an[0]:.1f}°\n$\\alpha_2$ = {an[1]:.1f}°', fontsize=18, va='center'); b.bar(H[1:], p[1:], color=[c if h % 3 else LIGHT for h in H[1:]], width=1.1); clean(b); b.set_xticks(H[1:]); b.set_ylim(0, 16); b.set_ylabel('% of $V_1$', fontsize=16); b.set_xlim(1.8, 20.2)
        for h, q in zip(H[1:], p[1:]):
            if q < .3: b.text(h, .5, '0', ha='center', color=RED, fontweight='bold')
    axs[1, 1].set_xlabel('Harmonic order'); return f

@fig('EE464/B14_level_ripple')
def level_ripple():
    Vd, Lf, fc, fo = 800., 1e-3, 1e4, 50; h = 1e-7; t = np.arange(0, .02, h); e = .85 * np.sin(2 * PI * fo * t); f, axs = plt.subplots(3, 1, figsize=(9, 7.4), sharex=True, gridspec_kw=dict(hspace=.22))
    for ax, m, c in zip(axs, (2, 3, 5), (RED, ORANGE, GREEN)):
        N = m - 1; r = (e + 1) / 2 * N; tri = np.abs((t * fc) * 2 % 2 - 1); lo = np.clip(np.floor(r), 0, N - 1); v = (lo + (r - lo > tri)) / N * Vd - Vd / 2; di = np.cumsum(v - e * Vd / 2) * h / Lf; k = int(1 / fc / h); av = np.convolve(di, np.ones(k) / k, 'same'); di = di - av
        k0 = 4 * k; pp = [di[j:j + k].max() - di[j:j + k].min() for j in range(k0, len(di) - k0, k)]; print(m, 'max p-p', max(pp), 'theory', Vd / 4 / Lf / fc / N); s = slice(2 * k, -2 * k); ax.plot(t[s] * 1e3, di[s], color=c, lw=1); clean(ax); ax.set_ylim(-12, 18); ax.set_yticks([-10, 0, 10]); ax.text(19.8, 13.6, f'{m} levels: {Vd / 4 / Lf / fc / N:.0f} A', ha='right', color=c, fontsize=19, fontweight='bold', bbox=dict(fc='white', ec='none', pad=1.5))
    axs[1].set_ylabel('Current ripple (A)'); axs[2].set_xlabel('Time (ms)'); axs[2].set_xlim(0, 20); return f

@fig('EE464/B14_np_balance')
def np_balance():
    """averaged three-phase three-level inverter, 800 V bus, 2 mF per half, 100 A peak, cos phi 0.9, M = 0.9; an offset of 0.01 in the reference stands for unequal devices"""
    C, I, M, ph0, h = 2e-3, 100, .9, np.arccos(.9), 1e-5; t = np.arange(0, .24, h); d = 0; D, IO = [], []; th = 2 * PI * 50 * t; sh = np.array([0, -2 * PI / 3, 2 * PI / 3])
    for q, x in zip(t, th):
        m0 = .01 + (0 if q < .12 else np.clip(.0025 * d - 0, -.08, .08)); m = M * np.sin(x + sh) + (m0 if q < .12 else m0); i = I * np.sin(x + sh - ph0); io = ((1 - np.abs(m)) * i).sum(); D.append(d); IO.append(io); d += h * io / C
    D, IO = np.array(D), np.array(IO); n = int(.02 / h); print('mean iO', IO[:n].mean(), 'theory', -.01 * 6 / PI * I * .9, 'drift V in 120 ms', D[int(.12 / h)], 'ripple pp', np.ptp(D[-n:]), 'end', D[-n:].mean(), 'iO pp', np.ptp(IO[:n]))
    f, (a, b) = plt.subplots(2, 1, figsize=(8.4, 7.2), sharex=True, gridspec_kw=dict(hspace=.22, height_ratios=[1, 1.35])); [clean(x) for x in (a, b)]; a.plot(t * 1e3, IO, color=RED, lw=1.6); a.set_ylabel('$i_O$ (A)'); b.plot(t * 1e3, 400 + D / 2, color=BLUE); b.plot(t * 1e3, 400 - D / 2, color=ORANGE); b.set_ylabel('Capacitor voltage (V)'); b.set_xlabel('Time (ms)')
    for x in (a, b): x.axvline(120, color=INK, lw=1.3, ls=(0, (5, 4)))
    b.set_xlim(0, 240); b.text(20, 466, 'balance control off', fontsize=17); b.text(128, 466, 'control on', fontsize=17); b.text(6, 357, '$v_{C1}$ (upper)', color=BLUE); b.text(6, 436, '$v_{C2}$ (lower)', color=ORANGE); b.set_ylim(335, 480); return f
@fig('EE464/B14_np_circuit')
def np_circuit():
    f, ax = cv(-1.6, 8.4, -.3, 6.3, .5); L(ax, (0, 0), (4.4, 0)); L(ax, (0, 6), (4.4, 6)); batt(ax, (0, 0), (0, 6), 1.1); T(ax, -.55, 3, '$V_{dc}$', BLUE, ha='right', fs=20)
    for y, n in ((4.5, '1'), (1.5, '2')): cap(ax, (2, y - 1.5), (2, y + 1.5), 1.2); T(ax, 2.6, y, f'$v_{{C{n}}}$', BLUE, ha='left', fs=20); T(ax, 1.55, y + .5, '+', BLUE); T(ax, 1.55, y - .5, '\u2212', BLUE)
    L(ax, (2, 3), (7, 3), color=RED); ar(ax, (3.6, 3), (4.8, 3), RED); T(ax, 4.3, 3.45, '$i_O$', RED, fs=21); T(ax, 1.6, 3.0, '$O$', fs=19); dots(ax, (2, 3), (2, 0), (2, 6)); L(ax, (4.4, 6), (5, 6), ls=(0, (2, 2))); L(ax, (4.4, 0), (5, 0), ls=(0, (2, 2))); T(ax, 6.7, 3.6, "to the legs", RED, fs=17); return f

@fig('EE464/B14_part_count')
def part_count():
    m = np.arange(3, 12, 2); f, ax = plot(8, 6.2, 'Number of levels $m$', 'Parts per phase leg')
    for y, c, n, k in ((2 * (m - 1), INK, 'switches (all types)', 's'), ((m - 1) * (m - 2), RED, 'clamping diodes (NPC)', 'o'), ((m - 1) * (m - 2) / 2, ORANGE, 'flying capacitors (FC)', 'o'), ((m - 1) / 2, GREEN, 'isolated sources (cascaded)', 'o')): ax.plot(m, y, k + '-', color=c, ms=8); print(n, y)
    ax.set_xticks(m); ax.set_ylim(0, 95); ax.set_xlim(2.8, 11.1); [ax.text(11.25, y, n, color=c, va='center') for y, n, c in ((90, 'clamping diodes', RED), (45, 'flying capacitors', ORANGE), (20, 'switches', INK), (5, 'isolated sources', GREEN))]; return f

@fig('EE464/B14_dead_current')
def dead_current():
    """star-connected R-L load at 5 Hz, averaged legs; dead time takes eps*sign(i) from each leg voltage"""
    R, Lx, V, eps, fo, h = 1.0, 5e-3, 30., 12., 5., 2e-5; t = np.arange(0, .6, h); sh = np.array([0, -2 * PI / 3, 2 * PI / 3]); out = []
    for e in (0, eps):
        i = np.zeros(3); I = []
        for q in t: v = V * np.sin(2 * PI * fo * q + sh) - e * np.tanh(i / .1); v = v - v.mean(); i = i + h * (v - R * i) / Lx; I.append(i[0])
        out.append(np.array(I))
    s = slice(-int(.4 / h), None); T_ = (t[s] - t[s][0]) * 1e3; f, (a, b) = plt.subplots(2, 1, figsize=(8.4, 7), gridspec_kw=dict(hspace=.42, height_ratios=[1.5, 1])); [clean(x) for x in (a, b)]; a.plot(T_, out[0][s], color=GREY, ls=(0, (6, 4))); a.plot(T_, out[1][s], color=RED); a.set_xlim(0, 400); a.set_ylabel('Phase current (A)'); a.set_xlabel('Time (ms)'); a.text(66, 29.5, 'ideal', color=GREY); note(a, 'with dead time', (101, .5), (154, 19), RED); a.set_ylim(-34, 36)
    n = int(.2 / h); y = np.fft.rfft(out[1][-n:]) / n * 2; print('I1', abs(y[1]), 'ideal', V / np.hypot(R, 2 * PI * fo * Lx), '5th 7th %', 100 * abs(y[5]) / abs(y[1]), 100 * abs(y[7]) / abs(y[1])); H = np.array([5, 7, 11, 13]); b.bar(H, [100 * abs(y[k]) / abs(y[1]) for k in H], color=RED, width=.9); b.set_xticks(H); b.set_xlabel('Harmonic order of the current'); b.set_ylabel('% of $I_1$'); b.set_xlim(3, 15); return f

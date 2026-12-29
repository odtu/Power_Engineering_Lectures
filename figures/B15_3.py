"""EE464/08 other PWM techniques and FOC, second pass."""
from A15_lib import *
DASH = dict(color=GREY, lw=1.2, ls=(0, (4, 4)), zorder=0); PI = np.pi; UVW = (RED, ORANGE, BLUE)
def yname(a, text, color=INK, dx=8): a.annotate(text, (0, a.get_ylim()[1]), (dx, -2), textcoords='offset points', ha='left', va='top', color=color, annotation_clip=False)
def tidy(a, g='both'): a.spines[['top', 'right']].set_visible(False); a.grid(color=SOFT, axis=g); a.set_axisbelow(True)
def P(r, deg): return np.array([r * np.cos(np.radians(deg)), r * np.sin(np.radians(deg))])

@fig('EE464/B15_hyst_spectrum')
def hyst_spectrum():
    """leg voltage: hysteresis (600 V, 20 mH, +-1 A, back emf 200 V) against a carrier with the same number of switchings"""
    Vd, L, HB = 600, .02, 1.; per = 10; n = 2 ** 21; T = .02 * per; h = T / n; t = np.arange(n) * h; w = 2 * PI * 50; ref = 10 * np.sin(w * t); e = 200 * np.sin(w * t); s = np.empty(n); i = 0.; u = 1
    lr, le = ref.tolist(), e.tolist()
    for k in range(n):
        d = i - lr[k]
        if d > HB: u = -1
        elif d < -HB: u = 1
        s[k] = u; i += h * (u * Vd / 2 - le[k]) / L
    m = np.count_nonzero(np.diff(s)) / 2 / T; mf = 2 * round(m / 50 / 2) + 1; H = 2 * abs(np.fft.rfft(s)) / n; c = np.where(H[per] * np.sin(w * t) > tri(w * t, mf), 1., -1.); G = 2 * abs(np.fft.rfft(c)) / n; f = np.arange(len(H)) / T / 1e3; print('mean fs', m, 'mf', mf, 'V1', H[per], G[per])
    fg, axs = plt.subplots(2, 1, figsize=(8, 6.4), sharex=True, gridspec_kw=dict(hspace=.35))
    for a, X, c, tx in zip(axs, (G, H), (BLUE, RED), (f'Carrier, $f_s = {mf * .05:.2f}$ kHz', 'Hysteresis, same number of switchings')):
        tidy(a, 'y'); g = f < 8; a.vlines(f[g], 0, X[g], color=c, lw=1.8 if X is H else 3); a.set_ylim(0, 1.05); a.set_yticks([0, .5, 1]); a.set_title(tx, fontsize=18, fontweight='bold', color=c); a.set_ylabel(r'$\hat{V}_h\,/\,\frac{V_d}{2}$')
    axs[1].set_xlim(-.1, 8); axs[1].set_xlabel('Frequency (kHz)'); return fg

@fig('EE464/B15_hyst_frequency')
def hyst_frequency():
    """above: straight pieces of the current in the band; below: fs over one period for two output amplitudes"""
    f, (a, b) = plt.subplots(2, 1, figsize=(8, 7.2), gridspec_kw=dict(hspace=.5, height_ratios=[1, 1.05])); a.spines[:].set_visible(False); a.set_xticks([]); a.set_yticks([]); u = .3; r1, r2 = .5 - u, .5 + u; Ton, Toff = 2 / r1, 2 / r2; T = Ton + Toff      # HB = L = Vd = 1
    x = [0, Ton, T, T + Ton, 2 * T]; y = [-1, 1, -1, 1, -1]; a.plot(x, y, color=RED); [a.plot([0, 2 * T], [k, k], **DASH) for k in (-1, 1)]; a.plot([0, 2 * T], [0, 0], color=BLUE, lw=2.2); a.set_xlim(-2.2, 2 * T + 5.5); a.set_ylim(-2.1, 1.9)
    vdim(a, 2 * T + .7, -1, 1, '$2HB$'); a.text(-.3, 0, '$i^*$', color=BLUE, ha='right', va='center'); a.text(T + Ton - 3.0, 1.2, r'$\frac{V_d/2-u}{L}$', color=RED, ha='right', va='bottom', fontsize=21); a.text(T + Ton + 1.2, 1.2, r'$-\frac{V_d/2+u}{L}$', color=RED, ha='left', va='bottom', fontsize=21)
    for p, q, s in ((0, Ton, '$T_{on}$'), (Ton, T, '$T_{off}$')): dim(a, p, q, -1.35, s, above=False)
    [a.plot([k, k], [-1.5, (1 if k == Ton else -1)], **DASH) for k in (0, Ton, T)]
    w = np.linspace(0, 360, 600); tidy(b); Vd, L, HB = 600, .02, 1.
    for A, c, n, p in ((100, BLUE, '$\\hat{u}=100$ V', (90, 3.62)), (250, RED, '$\\hat{u}=250$ V', (90, .5))): b.plot(w, ((Vd / 2) ** 2 - (A * np.sin(np.radians(w))) ** 2) / (2 * HB * L * Vd) / 1e3, color=c); b.text(*p, n, color=c, ha='center')
    b.set_xlim(0, 360); b.set_ylim(0, 4.3); b.set_xticks([0, 90, 180, 270, 360]); b.set_xticklabels(['0°', '90°', '180°', '270°', '360°']); b.set_ylabel('$f_s$ (kHz)'); return f

@fig('EE464/B15_clarke_sum')
def clarke_sum():
    """phase currents at 20 degrees along their axes, tip to tail"""
    f, ax = canvas(7.4, 6.6, (-1.1, 2.2), (-1.15, 1.75)); th = 20; I = [np.cos(np.radians(th - k * 120)) for k in range(3)]; print('ia ib ic', np.round(I, 3))
    for k, (c, n) in enumerate(zip(PHASE, 'abc')): e = P(1.05 if k else 1.95, 120 * k); ax.annotate('', e, (0, 0), arrowprops=dict(arrowstyle='-|>', color=LIGHT, lw=1.6, mutation_scale=14, shrinkA=0, shrinkB=0)); q = P(1.17 if k else 2.07, 120 * k); ax.text(*q, f'${n}$', color=GREY, ha='center', va='center')
    p = np.zeros(2)
    for k, (c, n, o) in enumerate(zip(PHASE, ('$i_a$', '$i_b$', '$i_c$'), ((0, -18), (22, -6), (24, 0)))): q = p + I[k] * P(1, 120 * k); vec(ax, p, q, n, c, at=.5, off=o, lw=3); p = q
    vec(ax, (0, 0), p, '', INK, lw=3.4); print('sum', np.hypot(*p), np.degrees(np.arctan2(p[1], p[0]))); ax.text(.62, .42, r'$\frac{3}{2}\hat{I}$', fontsize=26, ha='center', va='center'); ax.text(1.62, .62, r'$\omega t = 20^\circ$', color=GREY, ha='center'); return f

def rl_loop(wc, w, steps, h=2e-6, T=.04, R=.5, L=5e-3, dq=True, dec=True, lam=0.):
    """PI current control of an R-L phase with back emf; complex numbers. dq: controller in the rotating frame"""
    n = int(T / h); i = np.zeros(n + 1, complex); z = 0j; t = np.arange(n + 1) * h; Kp, Ki = wc * L, wc * R; ref = np.zeros(n + 1, complex)
    for k in range(n):
        r = steps(t[k]); ref[k] = r
        if dq: er = r - i[k]; v = Kp * er + z + (1j * w * (L * i[k] + lam) if dec else 0); i[k + 1] = i[k] + h * (v - (R + 1j * w * L) * i[k] - 1j * w * lam) / L
        else: er = r * np.exp(1j * w * t[k]) - i[k]; v = Kp * er + z; i[k + 1] = i[k] + h * (v - R * i[k]) / L
        z += h * Ki * er
    ref[n] = r; return t, ref, i
@fig('EE464/B15_pi_frames')
def pi_frames():
    """the same PI gains (bandwidth 200 Hz) on 50 Hz currents, R = 0.5 ohm, L = 5 mH"""
    w, wc = 2 * PI * 50, 2 * PI * 200; f, (a, b) = plt.subplots(2, 1, figsize=(8, 6.8), sharex=True, gridspec_kw=dict(hspace=.35)); s = lambda t: 10. if t < .02 else 15.
    t, r, i = rl_loop(wc, w, s, dq=False); T = t * 1e3; a.plot(T, (r * np.exp(1j * w * t)).real, color=GREY, ls=(0, (5, 3))); a.plot(T, i.real, color=RED); G = wc / (1j * w + wc); print('gain', abs(G), 'lag', -np.degrees(np.angle(G)), 'error', abs(1 - G))
    t, r, i = rl_loop(wc, w, s); b.plot(T, r.real, color=GREY, ls=(0, (5, 3))); b.plot(T, i.real, color=RED)
    for q, n in ((a, r'PI on $i_\alpha$: always late'), (b, 'PI on $i_q$: no error')): tidy(q); q.set_title(n, fontsize=18, fontweight='bold'); q.set_ylabel('A')
    b.set_ylim(0, 18); b.set_xlim(0, 40); b.set_xlabel('Time (ms)'); a.set_ylim(-18, 18); b.text(39, 3, 'dashed: reference', color=GREY, ha='right'); return f

@fig('EE464/B15_rotor_dq')
def rotor_dq():
    """two-pole rotor with surface magnets, its axes and the stator current vector"""
    f, a = canvas(7.4, 6.8, (-3.4, 3.9), (-3.3, 3.5)); g = 30; from matplotlib.patches import Wedge
    a.add_patch(Circle((0, 0), 3.1, fc=STEEL_TOP, ec=INK, lw=1.6)); a.add_patch(Circle((0, 0), 2.15, fc='white', ec=INK, lw=1.6))
    a.add_patch(Wedge((0, 0), 1.95, g - 75, g + 75, width=.42, fc='#f3c6ce', ec=INK, lw=1.4)); a.add_patch(Wedge((0, 0), 1.95, g + 105, g + 255, width=.42, fc='#c9d5ea', ec=INK, lw=1.4)); a.add_patch(Circle((0, 0), 1.53, fc=STEEL, ec=INK, lw=1.4))
    for s, q in (('N', g - 40), ('S', g + 180)): a.text(*P(1.74, q), s, ha='center', va='center', fontsize=17, fontweight='bold')
    vec(a, (0, 0), P(3.35, g), '$d$', INK, off=(14, 6), lw=1.8); vec(a, (0, 0), P(3.35, g + 90), '$q$', INK, off=(-12, 10), lw=1.8); idq = (.9, 2.3); A, B = P(idq[0], g), P(idq[1], g + 90)
    vec(a, (0, 0), A, '$i_d$', RED, off=(4, -20), lw=3.4); vec(a, (0, 0), B, '$i_q$', BLUE, at=.36, off=(-18, -8), lw=3.4); vec(a, (0, 0), A + B, '$i_s$', INK, off=(12, 12), lw=3.4); a.plot(*zip(A, A + B), **DASH | dict(zorder=5)); a.plot(*zip(B, A + B), **DASH | dict(zorder=5)); return f

@fig('EE464/B15_dq_circuits')
def dq_circuits():
    d = circuit(fontsize=20)
    for y, ax, src, col in ((5, 'd', r'$\omega L\,i_q$', RED), (0, 'q', r'$\omega (L\,i_d+\lambda_{pm})$', BLUE)):
        d += elm.Dot(open=True).at((0, y + 3)); d += elm.Dot(open=True).at((0, y)); lab(d, (-.15, y + 2.55), '+', BLUE); lab(d, (-.15, y + 1.5), f'$v_{ax}$', BLUE); lab(d, (-.15, y + .45), '\u2212', BLUE)
        flow(d, (.35, y + 3), (1.3, y + 3), f'$i_{ax}$', off=(0, .45), color=col); d += elm.Resistor().endpoints((1.4, y + 3), (3.8, y + 3)).label('$R$'); d += elm.Inductor2(loops=4).endpoints((3.8, y + 3), (6.6, y + 3)).label('$L$'); ln(d, (6.6, y + 3), (7.4, y + 3)); ln(d, (.1, y + 3), (.35, y + 3)); ln(d, (.1, y), (7.4, y))
        a, b = ((7.4, y), (7.4, y + 3)); d += elm.SourceV().endpoints(*((b, a) if ax == 'd' else (a, b))).color(PURPLE); lab(d, (8.2, y + 1.5), src, PURPLE, ha='left')
    return d

@fig('EE464/B15_current_loop')
def current_loop():
    """step of iq to 10 A, 500 Hz bandwidth, 200 Hz electrical, R 0.5, L 5 mH, 0.1 Wb: with and without decoupling"""
    wc, w = 2 * PI * 500, 2 * PI * 200; f, axs = plt.subplots(2, 1, figsize=(8, 6.8), sharex=True, gridspec_kw=dict(hspace=.35))
    for a, dec, n in zip(axs, (True, False), ('With decoupling', 'Without decoupling')):
        t0 = .06; t, r, i = rl_loop(wc, w, lambda t: 0j if t < t0 else 10j, T=t0 + .008, dec=dec, lam=.1); T = (t - t0) * 1e3; tidy(a); a.plot(T, i.imag, color=BLUE); a.plot(T, i.real, color=RED); a.plot([-1, 0, 0, 8], [0, 0, 10, 10], color=GREY, lw=1.5, ls=(0, (5, 3))); a.set_title(n, fontsize=18, fontweight='bold'); a.set_ylabel('A'); a.set_ylim(-4, 12.5); print(n, 'id peak', i[t > t0].real.min(), i[t > t0].real.max(), 'iq max', i.imag.max(), 't90', T[(T > 0) & (i.imag > 9)][0], 't10', T[(T > 0) & (i.imag > 1)][0])
        a.text(6.8, 7.4, '$i_q$', color=BLUE, fontsize=21, ha='center'); a.text(6.8, 1.6 if dec else 4.0, '$i_d$', color=RED, fontsize=21, ha='center')
    axs[1].set_xlim(-1, 8); axs[1].set_xlabel('Time (ms)'); return f

@fig('EE464/B15_inverse_park')
def inverse_park():
    f, a = canvas(7.4, 6, (-1.5, 2.2), (-.68, 2.55)); g = 28; Id, Iq = 1.35, 1.7; D, Q = P(Id, g), P(Iq, g + 90); S = D + Q
    vec(a, (-1.35, 0), (2.05, 0), r'$\alpha$', GREY, off=(6, -14), lw=1.5); vec(a, (0, -.3), (0, 2.45), r'$\beta$', GREY, off=(12, 0), lw=1.5); a.plot(*zip((0, 0), P(2.1, g)), color=LIGHT, lw=1.4); a.plot(*zip((0, 0), P(2.2, g + 90)), color=LIGHT, lw=1.4)
    a.text(*P(2.2, g), '$d$', color=GREY, ha='center', va='center'); a.text(*P(2.32, g + 90), '$q$', color=GREY, ha='center', va='center'); vec(a, (0, 0), D, '$I_d$', RED, at=.75, off=(-8, 15), lw=3); vec(a, (0, 0), Q, '$I_q$', BLUE, at=.75, off=(-18, -6), lw=3); vec(a, D, S, '', LIGHT, lw=2); vec(a, (0, 0), S, '', INK, lw=3)
    y = -.36; a.annotate('', (D[0], y), (0, y), arrowprops=dict(arrowstyle='-|>', color=RED, lw=2, mutation_scale=14, shrinkA=0, shrinkB=0)); a.text(D[0] / 2, y - .05, r'$I_d\cos\theta$', color=RED, ha='center', va='top'); a.annotate('', (S[0], .1), (D[0], .1), arrowprops=dict(arrowstyle='-|>', color=BLUE, lw=2, mutation_scale=14, shrinkA=0, shrinkB=0)); a.text((S[0] + D[0]) / 2 + .1, .14, r'$I_q\sin\theta$', color=BLUE, ha='center', va='bottom')
    a.plot([D[0]] * 2, [y, D[1]], **DASH); a.plot([S[0]] * 2, [0, S[1]], **DASH); angle(a, (0, 0), .5, 0, g, r'$\theta$', GREY, rl=.62); a.text(S[0] + .08, S[1] + .08, '$I_s$', fontsize=20); a.plot(S[0], 0, 'o', color=INK, ms=7); a.text(S[0] - .03, -.09, r'$I_\alpha$', ha='right', va='top', fontsize=20); return f

@fig('EE464/B15_vector_sum')
def vector_sum():
    """phase voltages of the states 001 and 011 along their axes, tip to tail, in units of V_DC"""
    f, axs = plt.subplots(1, 2, figsize=(8, 4.6), gridspec_kw=dict(wspace=.02))
    for a, st, ang, n, off in zip(axs, ((1, 0, 0), (1, 1, 0)), (0, 60), ('001', '011'), (((0, 16), (-22, -2), (22, -8)), ((0, -18), (24, 0), (32, -6)))):
        a.set_aspect('equal'); a.axis('off'); a.set_xlim(-.55, 1.3); a.set_ylim(-.62, 1.15); v = np.array(st) - np.mean(st); p = np.zeros(2)
        for k in range(3): a.plot(*zip(P(.5, 120 * k + 180), P(1.05, 120 * k)), color=SOFT, lw=1.8, zorder=0)
        order = (0, 1, 2)
        for k in order: q = p + v[k] * P(1, 120 * k); vec(a, p, q, '$' + ('+' if v[k] > 0 else '-') + (r'\frac{2}{3}' if abs(v[k]) > .5 else r'\frac{1}{3}') + '$', UVW[k], at=.5, off=off[k], lw=3); p = q
        assert np.allclose(p, P(1, ang)); sh = np.array([0, -.38]) if ang == 0 else P(.13, 150); a.annotate('', p * 2 / 3 + sh, sh, arrowprops=dict(arrowstyle='-|>', color=INK, lw=4, mutation_scale=22, shrinkA=0, shrinkB=0)); m = p / 3 + sh * (1.4 if ang == 0 else 2.3); a.text(*m, f'$v_{{{1 if ang == 0 else 3}}}$', fontsize=22, ha='center', va='center'); a.set_title(n, fontsize=22, pad=2)
    for x, s, c in ((.30, '$v_u$', RED), (.45, '$v_v$', ORANGE), (.60, '$v_w$', BLUE)): f.text(x + .05, .03, s, color=c, ha='center', fontsize=21)
    return f

@fig('EE464/B15_dwell_heights')
def dwell_heights():
    f, a = canvas(8, 6.6, (-.12, 1.22), (-.13, .98)); ph, m = 38.3, .82; t3 = np.sin(np.radians(ph)) * m / np.sin(PI / 3); t1 = np.sin(np.radians(60 - ph)) * m / np.sin(PI / 3); r = P(m, ph); assert np.allclose(t1 * P(1, 0) + t3 * P(1, 60), r)
    for g, s in ((0, '$v_1$'), (60, '$v_3$')): vec(a, (0, 0), P(1, g), s, GREY, off=(16, 0) if g == 0 else (4, 12), lw=1.8)
    a.plot(*zip(P(1, 0), P(1, 60)), color=GREY, lw=1.3); vec(a, (0, 0), P(t1, 0), r'$\frac{T_1}{T_s}v_1$', RED, at=.5, off=(0, -20), lw=3.6); vec(a, P(t1, 0), r, r'$\frac{T_3}{T_s}v_3$', BLUE, at=.35, off=(-32, 0), lw=3.6); vec(a, (0, 0), r, '$v_{ref}$', INK, at=.62, off=(-14, 14), lw=3.2)
    a.plot([r[0]] * 2, [0, r[1]], color=PURPLE, lw=2.2, ls=(0, (4, 3))); a.text(r[0] + .02, r[1] / 2, r'$|v_{ref}|\sin\phi$', color=PURPLE, va='center'); angle(a, (0, 0), .17, 0, ph, r'$\phi$', rl=.225); angle(a, (t1, 0), .1, 0, 60, '60°', rl=.165); return f

@fig('EE464/B15_sequence')
def sequence():
    """one switching period for phi = 46 degrees and |vref| = V_DC/3, with equal zero times"""
    T1, T3 = np.sin(np.radians(14)) / 3 ** .5, np.sin(np.radians(46)) / 3 ** .5; T0 = 1 - T1 - T3; print('T1 T3 T0', T1, T3, T0); f, a = plt.subplots(figsize=(9, 5.6)); a.axis('off'); e = np.cumsum([0, T0 / 4, T1 / 2, T3 / 2, T0 / 2, T3 / 2, T1 / 2, T0 / 4])
    for x0, x1, s, n, z in zip(e[:-1], e[1:], ('000', '001', '011', '111', '011', '001', '000'), (r'$\frac{T_0}{4}$', r'$\frac{T_1}{2}$', r'$\frac{T_3}{2}$', r'$\frac{T_0}{2}$', r'$\frac{T_3}{2}$', r'$\frac{T_1}{2}$', r'$\frac{T_0}{4}$'), (1, 0, 0, 1, 0, 0, 1)): a.axvspan(x0, x1, ymin=.02, ymax=.9, color=GREY if z else BLUE, alpha=.1 if z else (.1 if s == '001' else .2), lw=0); a.text((x0 + x1) / 2, 4.45, s, ha='center', va='center', fontsize=17, fontweight='bold'); a.text((x0 + x1) / 2, -.45, n, ha='center', va='center', fontsize=22)
    for k, (c, n) in enumerate(zip(UVW, 'UVW')): y = 3 - 1.45 * k; b = e[k + 1]; a.plot([0, b, b, 1 - b, 1 - b, 1], [y, y, y + 1, y + 1, y, y], color=c, lw=3.2); a.fill_between([b, 1 - b], y, y + 1, color=c, alpha=.25, lw=0); a.text(-.02, y + .4, f'${n}$', color=c, ha='right', va='center', fontsize=21)
    dim(a, 0, 1, -1.05, '$T_s$', above=False); a.set_xlim(-.07, 1.01); a.set_ylim(-1.6, 4.9); return f

def refs(m, N, kind):
    th = np.arange(N) / N * 2 * PI; r = [m * np.sin(th - k * 2 * PI / 3) for k in range(3)]; z = 0 if kind == 's' else (m / 6 * np.sin(3 * th) if kind == 't' else -(np.maximum.reduce(r) + np.minimum.reduce(r)) / 2); return th, r, z
@fig('EE464/B15_distortion')
def distortion():
    """rms of the ripple flux of a phase over the modulation, for the same carrier (mf = 63); 1 = V_DC Ts / 24-type scale, shown relative to SPWM at m = 1"""
    N = 63 * 4096; f, a = plot(8, 5.4, r'$\hat{V}_1\,/\,\frac{V_{DC}}{2}$', 'Current ripple (rms)'); out = {}
    for kind, c, M in (('s', RED, 1.0), ('v', BLUE, 2 / 3 ** .5)):
        ms = np.linspace(.02, M, 45); y = []
        for m in ms:
            th, r, z = refs(m, N, kind); s = [(q + z > tri(th, 63)) * 1. for q in r]; v = s[0] - sum(s) / 3; F = np.fft.rfft(v); F[0] = F[1] = 0; h = np.arange(len(F)); h[0] = 1; y.append(np.sqrt((abs(F / h / N * 2) ** 2).sum() / 2))
        out[kind] = ms, np.array(y)
    k = out['s'][1][-1]; [a.plot(*(out[q][0], out[q][1] / k), color=c) for q, c in (('s', RED), ('v', BLUE))]; print('at m=1: sv/s', np.interp(1, *out['v']) / k, 'at .8', np.interp(.8, *out['v']) / np.interp(.8, *out['s']), 'at .5', np.interp(.5, *out['v']) / np.interp(.5, *out['s']))
    a.axvline(1, color=RED, lw=1.2, ls=(0, (4, 4))); a.axvline(2 / 3 ** .5, color=BLUE, lw=1.2, ls=(0, (4, 4))); a.set_xlim(0, 1.25); a.set_ylim(0, 1.15); a.set_xticks([0, .25, .5, .75, 1, 1.155]); a.set_xticklabels(['0', '0.25', '0.5', '0.75', '1', '1.15']); a.text(.6, .86, 'SPWM', color=RED, ha='right'); a.text(.8, .6, 'SVPWM', color=BLUE, ha='left'); return f

@fig('EE464/B15_third_ratio')
def third_ratio():
    f, (a, b) = plt.subplots(2, 1, figsize=(8, 7), gridspec_kw=dict(hspace=.5, height_ratios=[1.15, 1])); t = np.linspace(0, PI, 1500); a.spines[:].set_visible(False); a.set_xticks([]); a.set_yticks([])
    for k, c in ((0, GREY), (1 / 6, RED), (.5, BLUE)): a.plot(t, np.sin(t) + k * np.sin(3 * t), color=c, lw=3 if c == RED else 2)
    axis(a, '', r'$\omega t$', x=(0, PI), y=(0, 1.15)); [a.plot([q, q], [0, 3 ** .5 / 2], **DASH) for q in (PI / 3, 2 * PI / 3)]; [a.plot(q, 3 ** .5 / 2, 'o', color=INK, ms=8, zorder=5) for q in (PI / 3, 2 * PI / 3)]; a.text(PI / 3, -.04, '60°', ha='center', va='top'); a.text(2 * PI / 3, -.04, '120°', ha='center', va='top')
    a.text(PI / 2, 1.04, '$k=0$', color=GREY, ha='center', va='bottom'); a.text(PI / 2, .81, '$k=1/6$', color=RED, ha='center', va='top'); a.text(PI / 2, .46, '$k=1/2$', color=BLUE, ha='center', va='top')
    K = np.linspace(0, .5, 300); y = [(np.sin(t) + k * np.sin(3 * t)).max() for k in K]; tidy(b); b.plot(K, y, color=INK); b.plot(1 / 6, 3 ** .5 / 2, 'o', color=RED, ms=10); b.axhline(3 ** .5 / 2, color=GREY, ls=(0, (4, 4)), lw=1.2); b.set_xlim(0, .5); b.set_ylim(.8, 1.2); b.set_xticks([0, 1 / 6, 1 / 3, .5]); b.set_xticklabels(['0', '1/6', '1/3', '1/2']); b.set_xlabel('$k$', labelpad=0); b.set_ylabel('peak'); b.text(.49, .87, r'$\sqrt{3}/2$', color=GREY, ha='right', va='bottom'); print('min', K[np.argmin(y)], min(y)); return f

@fig('EE464/B15_common_mode')
def common_mode():
    """leg voltages and their average for two carrier periods, phi = 46 degrees, |vref| = V_DC/3, SVPWM"""
    f, axs = waves(4, w=8, h=1.45, ratios=[1, 1, 1, 2]); f.subplots_adjust(hspace=.18); n = 40000; t = np.linspace(0, 2, n); v = P(2 / 3, 46); r = [v[0], -v[0] / 2 + 3 ** .5 / 2 * v[1], -v[0] / 2 - 3 ** .5 / 2 * v[1]]; z = -(max(r) + min(r)) / 2; c = 2 * abs(2 * (t % 1) - 1) - 1; S = [np.where(q + z > c, .5, -.5) for q in r]; cm = sum(S) / 3
    for a, s, co, nm in zip(axs, S, UVW, 'UVW'): x, y = edges(t, s); a.plot(x, y, color=co, lw=2.4); a.plot([0, 2], [0, 0], color=INK, lw=1); a.set_xlim(-.02, 2.1); a.set_ylim(-.6, .6); a.text(-.04, 0, f'$v_{{{nm}o}}$', color=co, ha='right', va='center')
    a = axs[3]; x, y = edges(t, np.round(cm, 6)); shade(a, x, y, color=PURPLE, alpha=.15); a.plot(x, y, color=PURPLE, lw=2.8); axis(a, '', '$t$', x=(0, 2), y=(-.5, .5)); a.set_xlim(-.02, 2.1)
    for q, s in ((.5, r'$\frac{1}{2}V_{DC}$'), (1 / 6, r'$\frac{1}{6}V_{DC}$'), (-1 / 6, r'$-\frac{1}{6}V_{DC}$'), (-.5, r'$-\frac{1}{2}V_{DC}$')): a.plot([0, 2], [q, q], **DASH); a.text(-.04, q, s, ha='right', va='center', color=PURPLE, fontsize=18)
    a.text(.08, .62, '$v_{cm}$', color=PURPLE, va='center'); print(np.unique(np.round(cm, 3))); return f

@fig('EE464/B15_min_max')
def min_max():
    f, (a, b) = plt.subplots(2, 1, figsize=(8.2, 7), gridspec_kw=dict(hspace=.4)); m = 2 / 3 ** .5
    for q, k, n in ((a, 's', 'Sine references: outside the limits'), (b, 'v', 'With $v_0$ added: inside')):
        th, r, z = refs(m, 3600, k); _, _, z0 = refs(m, 3600, 'v'); q.spines[:].set_visible(False); q.set_xticks([]); q.set_yticks([])
        for c, y in zip(UVW, r): q.plot(th, y + z, color=c, lw=2.6)
        q.plot(th, z0, color=INK, lw=2.2, ls='-'); axis(q, '', r'$\omega t$', x=(0, 2 * PI), y=(-1.16, 1.16)); [q.plot([0, 2 * PI], [s, s], color=GREY, lw=1.6, ls=(0, (5, 3))) for s in (-1, 1)]; ymark(q, 1, r'$\frac{V_{DC}}{2}$'); ymark(q, -1, r'$-\frac{V_{DC}}{2}$'); q.set_title(n, fontsize=18, fontweight='bold', pad=4); q.text(2 * PI + .12, z0[-1] + .32, '$v_0$', va='center'); print(k, (r[0] + z).max())
    return f

@fig('EE464/B15_half_half')
def half_half():
    f, a = canvas(7, 6.2, (-.1, .85), (-.12, .72)); A, B = P(2 / 3, 0), P(2 / 3, 60); a.plot(*zip(A, B), color=GREY, lw=1.6); vec(a, (0, 0), A, '$v_1$', GREY, off=(14, 6), lw=1.8); vec(a, (0, 0), B, '$v_3$', GREY, off=(4, 12), lw=1.8); vec(a, (0, 0), A / 2, r'$0.5\,v_1$', RED, at=.5, off=(0, -16), lw=3.4); vec(a, A / 2, (A + B) / 2, r'$0.5\,v_3$', BLUE, at=.5, off=(32, -6), lw=3.4); vec(a, (0, 0), (A + B) / 2, '', INK, lw=3.4)
    q = np.radians(np.linspace(-4, 64, 100)); a.plot(np.cos(q) / 3 ** .5, np.sin(q) / 3 ** .5, color=INK, lw=1.4, ls=(0, (5, 4))); a.text(.265, .27, r'$\frac{V_{DC}}{\sqrt{3}}$', fontsize=23, ha='center', va='center'); angle(a, (0, 0), .11, 0, 30, '30°', rl=.16); return f

@fig('EE464/B15_line_voltage_bars')
def line_voltage_bars():
    f, a = plt.subplots(figsize=(8, 5.6)); a.spines[['top', 'right', 'left']].set_visible(False); a.set_yticks([]); V = 540
    for x, (k, c, n) in enumerate(((3 ** .5 / 2 / 2 ** .5, RED, 'SPWM'), (1 / 2 ** .5, BLUE, 'SVPWM,\nTHIPWM'), (6 ** .5 / PI, GREY, 'six-step'))): a.bar(x, V * k, .58, color=c, alpha=.88); a.text(x, V * k - 12, f'{V * k:.0f} V', ha='center', va='top', color='white', fontsize=24, fontweight='bold'); a.text(x, 150, f'${k:.3f}\\,V_{{dc}}$', color='white', ha='center', fontsize=20)
    a.axhline(400, color=INK, lw=1.4, ls=(0, (5, 4)), zorder=0); a.text(-.42, 408, 'motor: 400 V', va='bottom'); a.set_xticks(range(3)); a.set_xticklabels(['SPWM', 'SVPWM,\nTHIPWM', 'six-step'], fontsize=18); a.tick_params(length=0); a.set_ylim(0, 480); a.set_xlim(-.5, 2.5); return f

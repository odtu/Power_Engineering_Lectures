"""EE464/01, 02 and 04: volt-second balance of boost and buck-boost, the next converters, states of the forward converter, loss of the RCD reset, extra parts of the two-switch forward converter, bipolar and unipolar output"""
from A13_lib import *
import A14_lib as Q
from B13_lib import thin, shade
DASH = (0, (4, 4)); TEAL = '#00798c'

@fig('EE464/C10_boost_balance')
def boost_balance():
    """boost converter 24 V to 60 V, load 1 A: D = 0.6"""
    Vd, Vo, Io = 24, 60, 1; D = 1 - Vd / Vo; IL = Io / (1 - D); r = .3 * IL; t = np.linspace(0, 1.9999, 9000); q = t % 1; on = q < D; v = np.where(on, Vd, Vd - Vo); i = np.where(on, IL - r / 2 + r * q / D, IL + r / 2 - r * (q - D) / (1 - D)); iD = np.where(on, 0, i)
    print('D', D, 'mean vL', v.mean(), 'Id', i.mean(), 'mean iD', iD.mean(), 'areas', Vd * D, (Vo - Vd) * (1 - D))
    f, (a, b, c) = waves(3, w=9, h=2.5, ratios=[1.35, .9, .9]); f.subplots_adjust(hspace=.34)
    a.plot(t, v, color=BLUE); shade(a, t, np.maximum(v, 0), color=BLUE); shade(a, t, np.minimum(v, 0), color=RED); axis(a, '$v_L$', '$t$', x=(0, 2), y=(-36, 30), color=BLUE); ymark(a, 24, '$V_d$'); ymark(a, -36, '$V_d-V_o$', x1=D)
    for k in (0, 1): a.text(k + D / 2, 12, 'A', ha='center', va='center', fontsize=20); a.text(k + D + (1 - D) / 2, -18, 'A', ha='center', va='center', fontsize=20)
    a.annotate('', (D, 33), (0, 33), arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=1.2, mutation_scale=12, shrinkA=0, shrinkB=0)); a.text(D / 2, 35, '$t_{on}$', ha='center', va='bottom'); a.annotate('', (1, 33), (D, 33), arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=1.2, mutation_scale=12, shrinkA=0, shrinkB=0)); a.text((1 + D) / 2, 35, '$t_{off}$', ha='center', va='bottom'); a.set_ylim(-40, 48)
    for ax, y, n, m, s, w in ((b, i, '$i_L$', IL, '$I_d$', 'source: smooth'), (c, iD, '$i_D$', Io, '$I_o$', 'to C and the load: pulses')):
        ax.plot(t, y, color=RED); shade(ax, t, y, alpha=.14); axis(ax, n, '$t$', x=(0, 2), y=(0, 3), color=RED); ax.plot([0, 2], [m, m], color=INK, ls=DASH, lw=1.7); ax.text(2.02, m, s, ha='left', va='center'); ax.text(1.98, 3.55, w, ha='right', va='center', fontsize=16, color=GREY)
    xmarks(c, {D: '$DT_s$', 1: '$T_s$', 2: '$2T_s$'}); return f

@fig('EE464/C10_buckboost_areas')
def buckboost_areas():
    """inductor voltage of the buck-boost converter for three duty cycles"""
    f, axs = plt.subplots(1, 3, figsize=(11, 7), sharey=True, gridspec_kw=dict(wspace=.12))
    for ax, D, s in zip(axs, (.25, .5, .75), (r'$\dfrac{V_d}{3}$', '$V_d$', '$3V_d$')):
        V = D / (1 - D); print(D, V); ax.spines[:].set_visible(False); ax.set_xticks([]); ax.set_yticks([])
        for x0, w, h, c in ((0, D, 1, BLUE), (D, 1 - D, -V, RED)): ax.add_patch(Rectangle((x0, min(0, h)), w, abs(h), fc=c, alpha=.2, lw=0)); ax.text(x0 + w / 2, h / 2, 'A', ha='center', va='center', fontsize=21)
        ax.plot([0, D, D, 1, 1], [1, 1, -V, -V, 0], color=BLUE, solid_joinstyle='miter'); ar = dict(arrowstyle='-|>', color=INK, lw=1.4, mutation_scale=15, shrinkA=0, shrinkB=0); ax.annotate('', (1.12, 0), (0, 0), arrowprops=ar); ax.annotate('', (0, 1.55), (0, -3.1), arrowprops=ar); ax.text(1.12, -.12, '$t$', va='top', ha='center')
        ax.text(.06, 1.52, '$v_L$', color=BLUE, ha='left', va='center'); ax.text(D / 2, 1.06, '$V_d$', color=BLUE, ha='center', va='bottom'); ax.annotate('', (D + (1 - D) * .84, -V), (D + (1 - D) * .84, 0), arrowprops=dict(arrowstyle='<|-|>', color=RED, lw=1.5, mutation_scale=13, shrinkA=0, shrinkB=0)); ax.text(D + (1 - D) / 2, -V - .1, '$V_o$ = ' + s, color=RED, ha='center', va='top', fontsize=21); ax.text(.5, 1.95, f'$D$ = {D}', ha='center', va='center', fontsize=21); ax.set_xlim(-.05, 1.18); ax.set_ylim(-3.55, 2.15)
    return f

@fig('EE464/C10_next_converters')
def next_converters():
    f, ax = Q.cv(-1.5, 22.6, -.9, 12.6, .6); K = dict(s=1.25); G = '#5a5a5a'
    def out(x, y0, y1, pol=1):
        Q.cap(ax, (x, y1), (x, y0), **K); Q.res(ax, (x + 1.5, y1), (x + 1.5, y0), **K); Q.L(ax, (x, y1), (x + 1.5, y1)); Q.L(ax, (x, y0), (x + 1.5, y0)); Q.dots(ax, (x, y1), (x, y0)); Q.T(ax, x + 2.05, y1 - .35, '+' if pol > 0 else '\u2212', BLUE); Q.T(ax, x + 2.05, y0 + .35, '\u2212' if pol > 0 else '+', BLUE); Q.T(ax, x + 2.2, (y0 + y1) / 2, '$V_o$', BLUE, fs=19)
    def head_(x, y, n, s): Q.T(ax, x, y, n, fs=21, ha='left', fontweight='bold'); Q.T(ax, x, y - .72, s, G, fs=17, ha='left')
    # Cuk and SEPIC: a is the switch node, b the node behind the coupling capacitor
    for x, sep in ((0, False), (11.6, True)):
        y0, y1 = 6.9, 10.1; Q.src(ax, (x, y0), (x, y1), 1.1, '+-'); Q.T(ax, x - .62, (y0 + y1) / 2, '$V_d$', BLUE, fs=19, ha='right'); Q.ind(ax, (x, y1), (x + 2.6, y1), **K); Q.sw(ax, (x + 2.6, y0), (x + 2.6, y1), s=1.25, side=1); Q.cap(ax, (x + 2.6, y1), (x + 4.6, y1), s=1.25, color=PURPLE); Q.T(ax, x + 3.6, y1 + .72, '$C_1$', PURPLE, fs=19); b = x + 4.6; Q.dots(ax, (x + 2.6, y1), (x + 2.6, y0), (b, y1), (b, y0)); Q.L(ax, (x, y0), (x + 6.8, y0))
        if sep: Q.ind(ax, (b, y1), (b, y0), **K); Q.dio(ax, (b, y1), (x + 6.8, y1), 1.25); head_(x - .3, 12.2, 'SEPIC', 'up or down, output not inverted')
        else: Q.dio(ax, (b, y1), (b, y0), 1.25); Q.ind(ax, (b, y1), (x + 6.8, y1), **K); head_(x - .3, 12.2, 'Ćuk', 'up or down, inverted, both currents smooth')
        out(x + 6.8, y0, y1, 1 if sep else -1)
    # flyback
    y0, y1 = -.5, 3.4; Q.src(ax, (0, y0), (0, y1), 1.1, '+-'); Q.T(ax, -.62, (y0 + y1) / 2, '$V_d$', BLUE, fs=19, ha='right'); a = Q.trafo(ax, 3.3, 2.1, h=2.0, gap=1.4, n=4, dc=False, dotsat=('t', 'b')); Q.L(ax, (0, y1), (2.6, y1), a[0]); Q.sw(ax, (2.6, y0), a[1], s=1.25, side=1); Q.L(ax, (0, y0), (2.6, y0)); Q.L(ax, a[2], (4.0, y1), (4.3, y1)); Q.dio(ax, (4.3, y1), (6.8, y1), 1.25); Q.L(ax, a[3], (4.0, .8), (6.8, .8)); out(6.8, .8, y1); head_(-.3, 5.5, 'Flyback', 'isolated, the transformer stores the energy')
    # LLC-type series resonant converter
    x = 11.6; Q.src(ax, (x, y0), (x, y1), 1.1, '+-'); Q.T(ax, x - .62, (y0 + y1) / 2, '$V_d$', BLUE, fs=19, ha='right'); m = (y0 + y1) / 2; h = x + 1.7; Q.L(ax, (x, y1), (h, y1)); Q.L(ax, (x, y0), (x + 5.1, y0)); Q.sw(ax, (h, m), (h, y1), s=1.05, side=1, on=True); Q.sw(ax, (h, y0), (h, m), s=1.05, side=1); Q.dots(ax, (h, m), (h, y0)); Q.L(ax, (h, m), (h + .5, m), (h + .5, 3.0)); Q.ind(ax, (h + .5, 3.0), (h + 2.0, 3.0), 1.1, color=PURPLE); Q.cap(ax, (h + 2.0, 3.0), (h + 3.4, 3.0), 1.1, color=PURPLE); Q.T(ax, h + 1.25, 3.62, '$L_r$', PURPLE, fs=19); Q.T(ax, h + 2.7, 3.72, '$C_r$', PURPLE, fs=19)
    a = Q.trafo(ax, x + 5.75, 1.75, h=1.9, gap=1.3, n=4, dc=False); Q.L(ax, (h + 3.4, 3.0), (x + 5.1, 3.0), a[0]); Q.L(ax, a[1], (x + 5.1, y0)); x2 = x + 6.4; Q.L(ax, a[2], (x2, 3.4)); Q.dio(ax, (x2, 3.4), (x2 + 1.4, 3.4), 1.1); Q.L(ax, a[3], (x2, .1)); Q.dio(ax, (x2, .1), (x2 + 1.4, .1), 1.1); Q.L(ax, (x2 + 1.4, .1), (x2 + 1.4, 3.4)); Q.L(ax, (x2 + .0, 1.75), (x2 + 1.2, 1.75)); ax.add_patch(Arc((x2 + 1.4, 1.75), .4, .4, theta1=0, theta2=180, color=INK, lw=2, zorder=5)); Q.dots(ax, (x2 + 1.4, 3.4), (x2, 1.75)); Q.L(ax, (x2 + 1.6, 1.75), (x2 + 3.6, 1.75)); Q.L(ax, (x2 + 1.4, 3.4), (x2 + 3.6, 3.4)); Q.cap(ax, (x2 + 2.4, 3.4), (x2 + 2.4, 1.75), 1.1); Q.res(ax, (x2 + 3.6, 3.4), (x2 + 3.6, 1.75), 1.1); Q.dots(ax, (x2 + 2.4, 3.4), (x2 + 2.4, 1.75)); Q.T(ax, x2 + 4.1, 3.3, '+', BLUE); Q.T(ax, x2 + 4.35, 2.58, '$V_o$', BLUE, fs=19); Q.T(ax, x2 + 4.1, 1.85, '\u2212', BLUE); head_(x - .3, 5.5, 'Resonant', 'sine currents, soft switching'); return f

@fig('EE464/C10_forward_states')
def forward_states():
    """the two states of the forward converter and empty axes for the inductor voltage"""
    f, ax = Q.cv(-1.5, 24.4, -5.4, 6.6, .56); K = dict(s=1.2); O = '#b9b9b9'
    for x, on in ((0, True), (13, False)):
        cp, cd, y0, y1 = (RED if on else O), (O if on else RED), .4, 4.2; Q.T(ax, x + 4.4, 6.2, 'Switch on' if on else 'Switch off', fs=21, fontweight='bold')
        Q.batt(ax, (x, -.4), (x, y1), 1.1, color=cp); Q.T(ax, x - .6, 1.9, '$V_d$', BLUE, fs=20, ha='right'); a, b = x + 2.2, x + 3.6; Q.L(ax, (x, y1), (a, y1), (a, 3.7), color=cp); Q.L(ax, (x, -.4), (a, -.4), color=cp); Q.sw(ax, (a, -.4), (a, 1.7), s=1.15, side=1, on=on, color=cp)
        for u, k, y, s, c in ((a, 1, 0, 1, cp), (b, -1, 0, 1, cp)):
            p = []; r = .25
            for i in range(4): t = np.linspace(np.pi / 2, -np.pi / 2, 16); p += list(zip(u + k * r * np.cos(t), 3.7 - r * (2 * i + 1) + r * np.sin(t)))
            Q.L(ax, *p, color=c)
        [Q.L(ax, (x + 2.9 + q, 1.7), (x + 2.9 + q, 3.7)) for q in (-.08, .08)]; Q.dots(ax, (a - .28, 3.55), (b + .28, 3.55), r=.09); Q.T(ax, x + 2.9, 4.75, '$N_1:N_2$', fs=18)
        c = x + 5.6; Q.L(ax, (b, 3.7), (b, y1), color=cp); Q.dio(ax, (b, y1), (c, y1), 1.2, color=cp); Q.L(ax, (b, 1.7), (b, y0), (c, y0), color=cp); Q.dio(ax, (c, y0), (c, y1), 1.2, color=cd); Q.ind(ax, (c, y1), (c + 2.7, y1), 1.4, color=RED); Q.L(ax, (c, y0), (c + 4.3, y0), color=RED); Q.L(ax, (c + 2.7, y1), (c + 4.3, y1), color=RED); Q.cap(ax, (c + 2.8, y1), (c + 2.8, y0), **K); Q.res(ax, (c + 4.3, y1), (c + 4.3, y0), color=RED, **K); Q.dots(ax, (c + 2.8, y1), (c + 2.8, y0), (c, y1), (c, y0)); Q.T(ax, c + 5.0, 3.6, '+', BLUE); Q.T(ax, c + 5.05, 2.3, '$V_o$', BLUE, fs=20); Q.T(ax, c + 5.0, 1.0, '\u2212', BLUE); Q.T(ax, c + .15, 4.75, '+', BLUE); Q.T(ax, c + 2.55, 4.75, '\u2212', BLUE); Q.T(ax, c + 1.35, 5.1, '$v_L=$ ?', BLUE, fs=20)
    # empty axes, two periods, D = 0.4
    x0, w, D, y = 1.4, 9.6, .4, -3.3
    for k in (0, 1): ax.add_patch(Rectangle((x0 + k * w, y - 1.9), D * w, 3.3, fc='#fbe9ec', lw=0, zorder=0)); Q.T(ax, x0 + (k + D / 2) * w, y - 1.55, 'on', RED, fs=17); Q.T(ax, x0 + (k + (1 + D) / 2) * w, y - 1.55, 'off', GREY, fs=17); [ax.plot([x0 + (k + q) * w] * 2, [y - 1.9, y + 1.4], color=LIGHT, lw=1.2, zorder=1) for q in (D, 1)]
    Q.ar(ax, (x0, y), (x0 + 2 * w + .9, y)); Q.ar(ax, (x0, y - 1.9), (x0, y + 1.75)); Q.T(ax, x0 - .6, y + 1.4, '$v_L$', BLUE, fs=21); Q.T(ax, x0 + 2 * w + 1.0, y - .45, '$t$', fs=20); Q.T(ax, x0 - .4, y, '0', fs=17); Q.T(ax, x0 + D * w + .5, y - .42, '$DT_s$', fs=17); Q.T(ax, x0 + w + .4, y - .42, '$T_s$', fs=17); return f

@fig('EE464/C10_rcd_loss')
def rcd_loss():
    """RCD reset: 48 V, D = 0.4, 100 kHz, Lm = 1 mH, Vsn = 40 V"""
    Vd, D, T_, Lm, Vs = 48, .4, 10, 1e-3, 40; im = Vd * D * T_ * 1e-6 / Lm * 1e3; tr = Lm * im * 1e-3 / Vs * 1e6; E = .5 * Lm * (im * 1e-3) ** 2; print('im mA', im, 'reset us', tr, 'uJ', E * 1e6, 'W', E * 1e5, 'Rsn', Vs ** 2 / (E * 1e5)); t = np.linspace(0, 19.999, 9000); q = t % T_; v = np.where(q < 4, 0, np.where(q < 4 + tr, Vd + Vs, Vd)); i = np.interp(q, [0, 4, 4 + tr, 10], [0, im, 0, 0]); s = np.where((q >= 4) & (q < 4 + tr), i, 0)
    f, (a, b) = waves(2, w=9, h=3.6, ratios=[1, 1.05]); f.subplots_adjust(hspace=.32); a.plot(t, v, color=BLUE); shade(a, t, v, color=BLUE, alpha=.13); axis(a, '$V_{ds}$', '$t$', x=(0, 20), y=(0, 96), color=BLUE); ymark(a, 48, '$V_{DC}$', x1=20); ymark(a, 88, '$V_{DC}+V_{sn}$', x1=20)
    b.plot(t, i, color=RED, lw=2); shade(b, t, s, color=ORANGE, alpha=.5); axis(b, '$I_M$', '$t$', x=(0, 20), y=(0, 215), color=RED); b.text(4.2, 222, '192 mA', color=RED, ha='center', va='center'); xmarks(b, {4: '4 µs', 10: '10 µs', 20: '20 µs'}); b.annotate('$I_{sn}$: into $R_{sn}$', (6.0, 70), (8.1, 150), color='#a85a04', ha='left', va='center', arrowprops=dict(arrowstyle='-', color='#a85a04', lw=1.1)); b.text(10, -88, '18 µJ in every period × 100 kHz = 1.8 W of heat', ha='center', va='center', color='#a85a04', fontsize=20, fontweight='bold'); b.set_ylim(-105, 262); return f

@fig('EE464/C10_two_switch_parts')
def two_switch_parts():
    d = circ(.5); X = ORANGE; t, a, b, z = 10, 6.6, 3.4, 0; k = dict(color=X)
    W(d, (0, t), (9.7, t)); W(d, (0, z), (8.2, z)); O(d, (0, t), (0, z)); V(d, (0, t - .6), (0, z + .6), '$V_d$')
    MOS(d, (6, t), (6, a), side=-1, **k); MOS(d, (6, b), (6, z), side=-1); T(d, (7.1, 8.3), '$Q_1$', X, 'left', fs=20); T(d, (7.1, 1.7), '$Q_2$', INK, 'left', fs=20)
    # drivers: gate at x = 4.88, 0.36 below the middle
    for y, c, s in ((8.3, X, 'floating\ngate drive'), (1.7, INK, 'gate drive')): BOX(d, 1.5, y - 1.15, 4.0, y + .75, s, color=c, fs=16); W(d, (4.0, y - .36), (4.9, y - .36), color=c)
    W(d, (2.75, 7.15), (2.75, a), (6, a), color=X); W(d, (2.75, .55), (2.75, z)); N(d, (2.75, z)); N(d, (6, a), color=X); T(d, (3.0, 5.35), 'the source of $Q_1$ jumps\nbetween 0 and $V_d$', X, fs=16)
    W(d, (6, a), (11, a)); W(d, (6, b), (11, b)); C(d, 'D', (8.2, z), (8.2, b - .3), color=INK); HOP(d, (8.2, b - .3), (8.2, a), [b]); HOP(d, (9.7, b), (9.7, a + .4), [a], color=X); C(d, 'D', (9.7, a + .4), (9.7, t), color=X); N(d, (8.2, a), (8.2, z), (9.7, b), (9.7, t), (6, b)); T(d, (10.25, 8.5), 'second\ndiode', X, 'left', fs=17)
    WIND(d, 11, b, a, 1, 5, .3); WIND(d, 12.4, b, a, -1, 5, .3); CORE(d, 11.7, 3.8, 6.2); PD(d, (10.65, 6.05), (12.75, 6.05)); h = a; C(d, 'D', (12.4, h), (14.4, h)); q = 14.8; W(d, (14.4, h), (q, h)); C(d, 'D', (q, b), (q, h)); C(d, 'L', (q, h), (q + 2.8, h)); W(d, (q + 2.8, h), (q + 4.8, h)); W(d, (12.4, b), (q + 4.8, b)); C(d, 'C', (q + 3, h), (q + 3, b)); C(d, 'R', (q + 4.8, h), (q + 4.8, b)); N(d, (q, h), (q, b), (q + 3, h), (q + 3, b)); V(d, (q + 5.6, h - .3), (q + 5.6, b + .3), '$V_o$')
    T(d, (12.6, 1.9), '$i$ passes $Q_1$ and $Q_2$: two on-state losses', INK, 'left', fs=17); T(d, (12.6, .9), '$D$ stays below 0.5', INK, 'left', fs=17); return d

@fig('EE464/C10_pwm_preview')
def pwm_preview():
    """the same average with both methods, vcontrol = 0.4 Vtri"""
    x = .4; n = 6000; t = np.arange(2 * n) / n; tri = 1 - 4 * np.abs(((t - .75) % 1) - .5); f, axs = plt.subplots(2, 2, figsize=(12.4, 6.2), gridspec_kw=dict(hspace=.34, wspace=.16, height_ratios=[1, 1.35]))
    for c, (name, sub) in enumerate((('Bi-polar', 'both legs switch at the same instant'), ('Uni-polar', 'each leg has its own instant'))):
        A = (x > tri) * 1.; B = 1 - A if c == 0 else (-x > tri) * 1.; v = A - B; print(name, v.mean()); a, b = axs[:, c]
        for ax in (a, b): ax.spines[:].set_visible(False); ax.set_xticks([]); ax.set_yticks([])
        for y, s, col, nm in ((1.5, A, ORANGE, '$v_{AN}$'), (0, B, TEAL, '$v_{BN}$')): a.plot(t, y + s, color=col); a.plot([0, 2], [y, y], color=LIGHT, lw=1.2, zorder=0); a.text(-.04, y + .5, nm, color=col, ha='right', va='center')
        a.set_xlim(-.02, 2.14); a.set_ylim(-.2, 2.7); a.set_title(name, fontweight='bold', fontsize=22, pad=34); a.text(1, 3.0, sub, ha='center', va='center', color=GREY, fontsize=17)
        b.plot(t, v, color=BLUE); shade(b, t, v, color=BLUE, alpha=.15); axis(b, '', '$t$', x=(0, 2), y=(-1, 1)); b.text(.03, 1.3, '$v_o$', color=BLUE, ha='left', va='center'); ymark(b, 1, '$V_d$'); ymark(b, -1, '$-V_d$'); b.plot([0, 2], [x, x], color=RED, ls=DASH, lw=2); b.text(2.03, x, '$V_o$', color=RED, va='center', ha='left')
    return f

@fig('EE464/C10_design_loop')
def design_loop():
    """the four steps of the inductor design on the inductor of this lecture: E32, 100 uH, 5 A, 24 turns, gap 0.56 mm, copper 0.26 W, core 0.04 W"""
    f, ax = Q.cv(-.6, 17.4, -1.4, 15.6, .72); CU = '#e8a050'; D = (.85, .6); Z = dict(zorder=6); B = dict(color=BLUE, lw=2.2, ls=(0, (5, 3)), zorder=5)
    def ecore(x, y, s=1, gap=.0, fc=STEEL):
        """two E halves with a gap in the centre leg, w = 5, h = 4.4"""
        P = lambda *q: [(x + s * u, y + s * v) for u, v in q]; solid(ax, P((0, 0), (5, 0), (5, 4.4), (0, 4.4)), holes=[P((.75, .7), (.75, 3.7), (1.85, 3.7), (1.85, .7)), P((3.15, .7), (3.15, 3.7), (4.25, 3.7), (4.25, .7))], depth=D, fc=fc); return P
    def title(x, y, n, s): Q.T(ax, x, y, n, fs=22, ha='left', fontweight='bold'); Q.T(ax, x, y - .95, s, fs=20, ha='left')
    # 1 magnetic
    x, y = 0, 7.6; P = ecore(x, y); g = P((1.85, 2.02), (3.15, 2.02), (3.15, 2.38), (1.85, 2.38)); ax.add_patch(Polygon(g, fc='white', ec=INK, lw=1.4, zorder=4))
    for a, b in ((.38, 2.2), (2.8, 4.62)): p = P((a, .35), (b, .35), (b, 4.05), (a, 4.05), (a, .35)); ax.plot(*zip(*p), **B)
    for u in (2.2, 2.8): Q.ar(ax, *P((u, 2.7), (u, 3.2)), color=BLUE, lw=2.4, z=6)
    ax.annotate('', P((2.5, 2.2))[0], P((5.95, 2.75))[0], arrowprops=dict(arrowstyle='-', color=PURPLE, lw=1.3), zorder=7); Q.T(ax, x + 6.0, y + 2.75, 'gap $g$', PURPLE, fs=19, ha='left'); title(x, 15.0, '1  Magnetic', '$N\\geq\\dfrac{L\\,\\hat I}{B_{max}A_c}$'); Q.T(ax, x + 3.6, 14.05, '24 turns', RED, fs=20, ha='left')
    # 2 electrical: one window with the conductors
    x, y = 10.0, 7.6; ax.add_patch(Rectangle((x, y), 5, 4.4, fc=STEEL, ec=INK, lw=1.6)); ax.add_patch(Rectangle((x + .8, y + .7), 3.4, 3.0, fc='white', ec=INK, lw=1.6)); n = 0
    for i in range(6):
        for j in range(4): ax.add_patch(Circle((x + 1.14 + .544 * i, y + 1.12 + .72 * j), .262, fc=CU, ec='#8a4b06', lw=1.2, zorder=5)); n += 1
    print('conductors', n); title(x, 15.0, '2  Electrical', '$A_{wire}=\\dfrac{k_{cu}A_w}{N}$'); Q.T(ax, x + 3.9, 14.05, '3.2 mm²', RED, fs=20, ha='left')
    # 3 parameters: what a meter sees
    x, y = 10.0, -.6; Q.term(ax, (x, y + 2.2), (x + 6, y + 2.2)); Q.L(ax, (x + .1, y + 2.2), (x + .5, y + 2.2)); Q.ind(ax, (x + .5, y + 2.2), (x + 3.2, y + 2.2), 1.7, color=BLUE); Q.res(ax, (x + 3.2, y + 2.2), (x + 5.9, y + 2.2), 1.7, color=ORANGE); Q.T(ax, x + 1.85, y + 1.35, '100 µH', BLUE, fs=20); Q.T(ax, x + 4.55, y + 1.35, '10 mΩ', '#a85a04', fs=20); title(x, 5.3, '3  Parameters', '$L$, $L_{leak}$, $R$')
    # 4 thermal
    x, y = 0, -1.0; P = ecore(x, y, .86, fc='#f6cfa6')
    for a in (.75, 3.15): ax.add_patch(Rectangle(P((a, .7))[0], 1.1 * .86, 3 * .86, fc='#e07b28', ec=INK, lw=1.4, zorder=4))
    for k in range(3):
        t = np.linspace(0, 1, 60); ax.plot(x + 5.7 + .55 * k + .13 * np.sin(4 * np.pi * t), y + .8 + 2.0 * t, color=RED, lw=2.4, zorder=6); Q.ar(ax, (x + 5.7 + .55 * k, y + 2.8), (x + 5.7 + .55 * k, y + 3.25), RED, lw=2.2, z=6)
    title(x, 5.3, '4  Thermal', '$P_{cu}+P_{fe}\\Rightarrow\\Delta T$'); Q.T(ax, x + 4.4, 4.35, '0.29 W', RED, fs=20, ha='left')
    # the way round
    k = dict(lw=3.4, ms=24); Q.ar(ax, (7.9, 9.0), (9.5, 9.0), **k); Q.ar(ax, (12.5, 7.3), (12.5, 6.0), **k); Q.ar(ax, (9.6, 1.6), (8.0, 1.6), **k); Q.ar(ax, (2.2, 6.0), (2.2, 7.3), color=RED, **k); Q.T(ax, 2.6, 6.6, 'too hot: larger core', RED, fs=19, ha='left'); return f

@fig('EE464/C10_dead_time')
def dead_time():
    """one leg: gate signals and real conduction (turn-on delay 0.1 us, turn-off delay 0.4 us and 0.2 us fall time) without and with 1 us of dead time"""
    t = np.linspace(0, 10, 20001); f, axs = plt.subplots(2, 2, figsize=(14, 7), gridspec_kw=dict(wspace=.13, hspace=.2))
    def cond(on, off):                                                      # conduction 0..1 of a device that is commanded on at `on` and off at `off`
        y = np.interp(t, [on + .1, on + .2], [0, 1]); return np.minimum(y, np.interp(t, [off + .4, off + .6], [1, 0]))
    for c, (td, name) in enumerate(((0, 'Without dead time'), (1., 'With dead time $t_\\Delta$'))):
        up = [(3 + td, 7)]; gu = ((t >= 3 + td) & (t < 7)) * 1.; gl = ((t < 3) | (t >= 7 + td)) * 1.; cu = cond(3 + td, 7); cl = np.maximum(np.interp(t, [3.4, 3.6], [1, 0]), np.interp(t, [7 + td + .1, 7 + td + .2], [0, 1])); both = np.minimum(cu, cl); print(name, 'time with both on (us):', (both > .5).sum() * (t[1] - t[0]))
        a, b = axs[:, c]; a.set_title(name, fontweight='bold', fontsize=22, pad=12)
        for ax in (a, b): ax.spines[:].set_visible(False); ax.set_xticks([]); ax.set_yticks([]); ax.set_xlim(-.1, 10.3); ax.set_ylim(-.75, 2.95)
        for ax, u, l in ((a, gu, gl), (b, cu, cl)):
            for y, s, col in ((1.7, u, RED), (0, l, BLUE)): x_, s_ = thin(t, s); ax.plot(x_, y + s_, color=col); ax.fill_between(x_, y, y + s_, color=col, alpha=.13, lw=0); ax.plot([0, 10], [y, y], color=LIGHT, lw=1.2, zorder=0)
            for y, n, col in ((2.2, '$T_+$', RED), (.5, '$T_-$', BLUE)): ax.text(-.25, y, n, color=col, ha='right', va='center', fontsize=21) if c == 0 else None
        if td:
            for x in (3, 7): [ax.axvspan(x, x + td, color=PURPLE, alpha=.16, lw=0, ymin=.17) for ax in (a, b)]; a.annotate('', (x + td, 1.35), (x, 1.35), arrowprops=dict(arrowstyle='<|-|>', color=PURPLE, lw=1.4, mutation_scale=12, shrinkA=0, shrinkB=0)); a.text(x + td + .15, 1.35, '$t_\\Delta$', color=PURPLE, ha='left', va='center')
            b.text(5.5, -.55, 'one device is off before the other turns on', ha='center', va='center', color=GREEN, fontsize=19, fontweight='bold')
        else:
            for m in (3.33, 7.33): b.axvspan(m - .22, m + .22, color=ORANGE, alpha=.45, lw=0, ymin=.17)
            b.text(5.33, -.55, 'both conduct: the dc link is short-circuited', ha='center', va='center', color='#a85a04', fontsize=19, fontweight='bold')
    axs[0, 0].text(-1.45, 1.3, 'gate signals', rotation=90, ha='center', va='center', color=GREY); axs[1, 0].text(-1.45, 1.3, 'device conducts', rotation=90, ha='center', va='center', color=GREY); return f

"""EE464/02 circuits: flyback with parasitic elements, the three states of the push-pull converter, its waveforms and flux walking"""
from A13_lib import *
import kit
from B13_lib import thin, shade
OFF, DASH = '#b9b9b9', (0, (4, 4))

@fig('EE464/B13_flyback_parasitics')
def flyback_parasitics():
    d = circ(.5); P = PURPLE; h = 7.6; C(d, 'V', (0, 1.6), (0, 5), '$V_d$', off=.75, side=-1, tc=BLUE); W(d, (0, 5), (0, h), (5, h)); W(d, (0, 1.6), (0, 0), (5, 0)); C(d, 'L', (2.6, h), (2.6, 5.2), '$L_m$', off=.35, side=-1); W(d, (2.6, 5.2), (5, 5.2)); WIND(d, 5, 5.2, h, 1, 4, .2); N(d, (2.6, h), (5, 5.2)); PD(d, (4.65, h - .4)); CORE(d, 5.75, 5.4, h - .2); WIND(d, 6.5, 5.2, h, -1, 4, .2); PD(d, (6.85, 5.6)); T(d, (5.75, h + .5), '$N_1:N_2$')
    C(d, 'L', (5, 5.2), (5, 3), '$L_{lk}$', off=.5, color=P); MOS(d, (5, 3), (5, 0), side=-1, text='', diode=False); W(d, (5, 2.75), (6.7, 2.75), color=P); C(d, 'C', (6.7, 2.75), (6.7, .25), '$C_{oss}$', off=.5, color=P); W(d, (6.7, .25), (5, .25), color=P); N(d, (5, 2.75), (5, .25)); T(d, (9.1, 2.6), '+', BLUE); T(d, (9.1, 1.5), '$v_{DS}$', BLUE); T(d, (9.1, .4), '\u2212', BLUE)
    C(d, 'D', (6.5, h), (9.2, h)); W(d, (9.2, h), (11.6, h)); W(d, (6.5, 5.2), (11.6, 5.2)); C(d, 'C', (9.8, h), (9.8, 5.2)); C(d, 'R', (11.6, h), (11.6, 5.2)); V(d, (12.4, h - .4), (12.4, 5.6), '$V_o$'); N(d, (9.8, h), (9.8, 5.2)); I(d, (4.55, 3.9), 'd', '$\\hat I_{sw}$', side=-1); return d

def push_pull(k):
    """k = 1: Sw1 on, 2: Sw2 on, 0: both off (load current in both diodes); red = conducting"""
    d = circ(.43); yt, ym, yb, y0 = 7, 3.6, .2, -3.4; xp, xs, x, a = 4.6, 1.8, 7.9, 11.3; c = a + 4.4; r = c + 2.4; R = lambda on: RED if on else OFF; Z = lambda on: dict(color=RED if on else OFF, lw=3 if on else 2.2, z=1.2 if on else .6)
    p, s1, s2, d1, d2 = k > 0, k == 1, k == 2, k in (0, 1), k in (0, 2)
    C(d, 'V', (0, -2), (0, 2), '$V_s$', off=.75, side=-1, color=R(p), tc=BLUE); W(d, (0, 2), (0, ym), (xp, ym), **Z(p)); W(d, (0, -2), (0, y0), (xs, y0), **Z(p)); W(d, (xs, y0), (xp, y0), **Z(s1))
    WIND(d, xp, ym, yt, 1, 5, .4, color=R(s2)); WIND(d, xp, yb, ym, 1, 5, .4, color=R(s1)); W(d, (xp, yt), (xs, yt), **Z(s2)); HOP(d, (xs, yt), (xs, yb), [ym], color=R(s2), lw=3 if s2 else 2.2); W(d, (xp, yb), (xp, yb - .3), **Z(s1))
    SW(d, (xs, yb), (xs, y0), side=1, closed=s2, color=R(s2)); SW(d, (xp, yb - .3), (xp, y0), side=1, closed=s1, color=R(s1)); T(d, (xs - .35, -1.6), '$Sw_2$', RED if s2 else GREY, 'right'); T(d, (xp - .35, -1.75), '$Sw_1$', RED if s1 else GREY, 'right')
    PD(d, (xp + .55, yt - .35), (xp + .55, ym - .35), (x - .5, yt - .35), (x - .5, ym - .35)); CORE(d, 6.25, yb + .5, yt - .5)
    WIND(d, x, ym, yt, -1, 5, .4, color=R(d1)); WIND(d, x, yb, ym, -1, 5, .4, color=R(d2)); C(d, 'D', (x, yt), (a, yt), '$D_1$', off=.6, color=R(d1), tc=INK if d1 else GREY); C(d, 'D', (x, yb), (a, yb), '$D_2$', off=.8, side=-1, color=R(d2), tc=INK if d2 else GREY); HOP(d, (a, yb), (a, yt), [ym], color=R(d2), lw=3 if d2 else 2.2)
    C(d, 'L', (a, yt), (a + 3.4, yt), '$L_x$', off=.62, color=RED); W(d, (a + 3.4, yt), (r, yt), **Z(1)); W(d, (x, ym), (r, ym), **Z(1)); C(d, 'C', (c, yt), (c, ym)); C(d, 'R', (r, yt), (r, ym), color=RED); V(d, (r + .8, yt - .3), (r + .8, ym + .3), '$V_o$'); N(d, (a, yt), (c, yt), (c, ym), (x, ym), (xp, ym)); I(d, (a + 3.7, yt + .42), 'r', '$i_L$')
    V(d, (a + .6, yt - .6), (a + .6, ym + .5), '$v_x$')
    if k: V(d, *(((xp - .65, ym - .5), (xp - .65, yb + .5)) if k == 1 else ((xp - .65, ym + .5), (xp - .65, yt - .5))), '$V_s$'); I(d, (.9 if k == 1 else 2.9, ym - .42 if k == 1 else yt + .42), 'r' if k == 1 else 'l', '$i_s$', side=-1 if k == 1 else 1)
    else: T(d, (xp - .5, ym + 1.7), '0', BLUE); T(d, (xp - .5, ym - 1.7), '0', BLUE); T(d, (x + 1.6, yt - .8), '$i_L/2$', RED); T(d, (x + 1.6, yb + .85), '$i_L/2$', RED)
    return d
kit.fig('EE464/B13_pushpull_s1')(lambda: sized(push_pull(1))); kit.fig('EE464/B13_pushpull_s2')(lambda: sized(push_pull(2))); kit.fig('EE464/B13_pushpull_off')(lambda: sized(push_pull(0)))

DD = .33
@kit.fig('EE464/B13_pushpull_half')
def pp_half():
    f, axs = waves(3, w=9, h=1.9, ratios=[.8, .8, 1.15]); f.subplots_adjust(hspace=.42); t = np.linspace(0, 1.4999, 6000)
    for ax, o, n in ((axs[0], 0, '$Sw_1$'), (axs[1], .5, '$Sw_2$')): s = (((t - o) % 1) < DD) * (t >= o) * 1.; ax.plot(t, s, color=INK); shade(ax, t, s, color='#d3d8e0', alpha=1); axis(ax, n, '$t$', x=(0, 1.5), y=(0, 1))
    a = axs[2]; v = (t % .5 < DD) * 1.; a.plot(t, v, color=BLUE); shade(a, t, v, color=BLUE, alpha=.13); axis(a, '$v_x$', '$t$', x=(0, 1.5), y=(0, 1), color=BLUE); a.set_ylim(-1.05, 1.2)
    for x in (0, DD, .5, 1): a.plot([x, x], [-.95 if x in (.5, 0) else -.42 if x < 1 else -.0, 0], color=GREY, lw=1)
    dim(a, 0, DD, -.3, '$DT_s$', above=False); a.annotate('', (.5, -.3), (DD, -.3), arrowprops=dict(arrowstyle='<|-|>', color=PURPLE, lw=1.2, mutation_scale=12, shrinkA=0, shrinkB=0)); a.annotate('$\\Delta$', ((DD + .5) / 2, -.3), (0, -4), textcoords='offset points', ha='center', va='top', color=PURPLE); dim(a, 0, .5, -.85, '$T_s/2$', above=False); return f

@kit.fig('EE464/B13_pushpull_vL')
def pp_vl():
    """inductor voltage of the push-pull converter over one period"""
    t = np.linspace(0, .99999, 6000); on = t % .5 < DD; n = 1; Vo = 2 * DD * n; vL = np.where(on, n - Vo, -Vo); i = np.interp(t % .5, [0, DD, .5], [.8, 1.1, .8]); f, (a, b) = waves(2, w=8.6, h=3, ratios=[1.35, 1]); a.plot(t, vL, color=BLUE); shade(a, t, np.maximum(vL, 0), color=BLUE); shade(a, t, np.minimum(vL, 0), color=RED); axis(a, '$v_L$', '$t$', x=(0, 1), y=(-Vo, .55), color=BLUE); ymark(a, n - Vo, r'$\dfrac{N_2}{N_1}V_d-V_o$'); ymark(a, -Vo, '$-V_o$')
    for x in (0, .5): a.text(x + DD / 2, .17, 'A', ha='center', va='center', fontsize=19); a.text(x + (DD + .5) / 2, -.33, 'A', ha='center', va='center', fontsize=19)
    b.plot(t, i, color=RED); shade(b, t, i, alpha=.1); axis(b, '$i_L$', '$t$', x=(0, 1), y=(0, 1.15), color=RED); xmarks(b, {DD: '$DT_s$', .5: r'$\dfrac{T_s}{2}$', 1: '$T_s$'}); return f

@kit.fig('EE464/B13_flux_walking')
def flux_walking():
    """magnetizing inductance with a saturating core, 48 V, 40 turns, 50 mm2, 60 mm, mu_r 2000, 50 kHz, D = 0.4; T1 stays on 100 ns longer, 0.1 ohm in series"""
    N1, A_, lc, mu, Bs, f0, R = 40, 50e-6, .06, 2000 * 4e-7 * np.pi, .4, 5e4, .1; h = 1e-8; T_ = 1 / f0; t = np.arange(0, 4.5e-3, h); q = np.round((t % T_) / h).astype(int); m = round(T_ / h); on1 = q < round(.4 * m) + 10; on2 = (q >= m // 2) & (q < m // 2 + round(.4 * m)); u = 48. * (on1 * 1 - on2 * 1)
    B, im = np.zeros(len(t)), np.zeros(len(t)); b = -.096
    for k in range(len(t)):
        H = b / mu + np.sign(b) * max(abs(b) - Bs, 0) / (5 * 4e-7 * np.pi); i = H * lc / N1; B[k] = b; im[k] = i; b += h * (u[k] - R * i * (u[k] != 0)) / (N1 * A_)
        if im[k] > 12: break
    t, B, im = t[:k] * 1e3, B[:k], im[:k]; print('trip at ms', t[-1], 'drift mT/period', 48 * 100e-9 / N1 / A_ * 1e3, 'im at Bsat', Bs / mu * lc / N1); j = np.argmax(B > Bs); print('Bsat reached ms', t[j])
    f, (a, c) = plt.subplots(2, 1, figsize=(8.2, 6.8), sharex=True, gridspec_kw=dict(hspace=.16)); n = 50; a.plot(t[::n], B[::n], color=PURPLE, lw=.9); a.axhline(Bs, color=RED, lw=1.6, ls=DASH); a.text(.03, Bs + .02, '$B_{sat}$', color=RED, va='bottom'); a.set_ylabel('$B$ (T)', color=PURPLE); a.set_ylim(-.15, .52); c.plot(t[::n], im[::n], color=RED, lw=1.2); c.set_ylabel('$i_m$ (A)', color=RED); c.set_xlabel('Time (ms)'); c.set_ylim(-1, 12.5)
    for x in (a, c): x.spines[['top', 'right']].set_visible(False); x.grid(color=SOFT); x.set_axisbelow(True); x.set_xlim(0, t[-1] + .12)
    c.annotate('core saturated:\ncurrent spike in $Sw_1$', (t[-1] - .28, 8), (t[-1] - .62, 8), ha='right', va='center', color=RED, arrowprops=dict(arrowstyle='-', color=RED, lw=1.1)); a.annotate('2.4 mT more in every period', (1.25, B[(t < 1.25)][-m * 2:].max()), (.95, .32), ha='center', color=PURPLE, arrowprops=dict(arrowstyle='-', color=PURPLE, lw=1)); return f

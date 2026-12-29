"""EE463/05 three-phase diode rectifiers."""
from A10_kit import *
DG = np.pi / 180
def ph(k, t):
    """phase voltage a, b, c (k = 0, 1, 2) with v_ab at its peak at t = 0 (degrees)"""
    return np.cos((t - 30 - 120 * k) * DG)
def flat(ax, X, Y, xl=r'$\omega t$'):
    dx = X[1] - X[0]; ax.set_xlim(X[0] - .01 * dx, X[1] + .07 * dx); ax.set_ylim(*Y); ax.annotate('', (X[1] + .05 * dx, 0), (X[0], 0), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.4, mutation_scale=15, shrinkA=0, shrinkB=0)); ax.annotate(xl, (X[1] + .05 * dx, 0), (4, -4), textcoords='offset points', ha='center', va='top'); ax.annotate('0', (X[0], 0), (-6, 0), textcoords='offset points', ha='right', va='center')
def guide(f, a, b, x, ya, yb):
    from matplotlib.patches import ConnectionPatch
    f.add_artist(ConnectionPatch((x, ya), (x, yb), 'data', 'data', axesA=a, axesB=b, color=GREY, lw=1.3, ls=(0, (5, 4)), zorder=.5))
def lead(ax, s, xy, pts, color=INK):
    """name with arrows to several points"""
    ax.text(*xy, s, color=color, ha='center', va='center', zorder=6)
    for q in pts: ax.annotate('', q, xy, arrowprops=dict(arrowstyle='-|>', color=color, lw=1.3, mutation_scale=13, shrinkA=13, shrinkB=2))

@fig('EE463/n_phase_half_bridge', 'EE464/n_phase_half_bridge')
def n_phase():
    d = circuit(); P = px(38); xb = P(298, 0)[0]
    for y, n in ((42, '1'), (117, '2'), (197, '3'), (344, 'm')): W(d, P(70, y), (xb, P(0, y)[1])); D(d, P(150, y), P(232, y), True); odot(d, P(120, y)); T(d, P(56, y), f'$v_{n}$', BLUE, 'right'); T(d, P(224, y + 33), f'$D_{n}$')
    W(d, (xb, P(0, 42)[1]), (xb, P(0, 344)[1])); dot(d, (xb, P(0, 117)[1]), (xb, P(0, 197)[1])); xl = P(580, 0)[0]; W(d, (xb, P(0, 117)[1]), (xl, P(0, 117)[1]), P(580, 195)); B(d, P(535, 195), P(625, 308), 'Load'); W(d, P(580, 308), P(580, 362)); d.add(elm.Ground().at(P(580, 362)))
    for y in (255, 273, 291): dot(d, P(180, y), r=.05)
    pol(d, P(430, 248), 4.2, '$v_o$'); return d

@fig('EE463/3ph_half_bridge_voltage', 'EE464/3ph_half_bridge_voltage')
def half_v():
    t = np.linspace(0, 745, 4000); v = [np.sin((t - 120 * k) * DG) for k in range(3)]; f, (a, b) = waves(2, 10.5, 3, ratios=[1.6, 1]); f.subplots_adjust(hspace=.16)
    for k in range(3): a.plot(t, v[k], color=PHASE[k], ls=('-', (0, (7, 4)), (0, (9, 3, 2, 3)))[k])
    axis(a, '', '$t$', x=(0, 750), y=(-1.05, 1.05)); b.plot(t, np.max(v, axis=0), color=INK, lw=3); axis(b, '$v_o$', '$t$', x=(0, 750), y=(0, 1.1)); ymark(a, 1, '$V_s$', 0, 90)
    for k in range(3): a.text(90 + 120 * k, 1.07, f'$v_{k + 1}$', color=PHASE[k], ha='center')
    for x, s in ((30, '$t_1$'), (150, '$t_2$'), (270, '$t_3$'), (360, '$T$')): guide(f, a, b, x, .5 if x != 360 else 0, 0); b.annotate(s, (x, 0), (0, -5), textcoords='offset points', ha='center', va='top')
    return f

@fig('EE463/3phase_half')
def sheet():
    t = np.linspace(0, 480, 2400); f, ax = plt.subplots(figsize=(10.4, 6.2)); ax.spines[['top', 'right', 'bottom']].set_visible(False); ax.grid(color='#e2e2e2', lw=1.1); ax.set_axisbelow(True); ax.axhline(0, color=INK, lw=1.4)
    for k, n in enumerate('abc'): ax.plot(t, np.sin((t - 120 * k) * DG), color=PHASE[k], lw=2.2); ax.text(90 + 120 * k, 1.03, f'$v_{{{n}n}}$', color=PHASE[k], ha='center', va='bottom')
    ax.set_xlim(0, 482); ax.set_ylim(-1.02, 1.15); ax.set_xticks(range(0, 481, 30)); ax.set_xticklabels([str(k) + '\u00b0' if k % 60 == 0 else '' for k in range(0, 481, 30)]); ax.set_yticks(np.arange(-1, 1.01, .2)); ax.set_yticklabels(['$-V_m$' if k == 0 else '0' if k == 5 else '$V_m$' if k == 10 else '' for k in range(11)]); ax.tick_params(length=0); ax.set_xlabel(r'$\omega t$'); return f

@fig('EE463/3ph_full_bridge', 'EE464/3ph_full_bridge')
def full_bridge():
    d = circuit(); xs = (5.6, 7.0, 8.4); y = (5.5, 3.7, 1.9); h = 7.6; xr = 12.8; xc = 10.6
    W(d, (xs[0], h), (xr, h)); W(d, (xs[0], 0), (xr, 0)); W(d, (0, y[0]), (0, y[2])); T(d, (-.35, y[1]), '$n$', ha='right'); dot(d, (0, y[1]))
    for k in range(3):
        W(d, (0, y[k]), (2.6, y[k])); ac(d, (1, y[k]), .42); T(d, (.35, y[k] + .4), '\u2212', BLUE); T(d, (1.68, y[k] + .4), '+', BLUE); odot(d, (2.15, y[k])); T(d, (2.15, y[k] + .47), '$%s$' % 'abc'[k])
        L(d, (2.5, y[k]), (5.1, y[k])); hopx(d, (5, y[k]), (xs[k], y[k]), xs[:k]); dot(d, (xs[k], y[k]))
        D(d, (xs[k], 6), (xs[k], 7.3)); D(d, (xs[k], .35), (xs[k], 1.65)); W(d, (xs[k], 7.2), (xs[k], h)); W(d, (xs[k], 1.6), (xs[k], 6.1)); W(d, (xs[k], 0), (xs[k], .45)); T(d, (xs[k] + .38, 6.62), '$D_%d$' % (1, 3, 5)[k], ha='left'); T(d, (xs[k] + .38, .98), '$D_%d$' % (4, 6, 2)[k], ha='left')
    T(d, (3.8, y[0] + .65), '$L_s$'); AR(d, (3.3, y[0] - .4), (4.4, y[0] - .4), color=RED); T(d, (3.85, y[0] - .85), '$i_a$', RED)
    C(d, (xc, h), (xc, 0)); R(d, (xr, h), (xr, 0)); dot(d, *[(x, z) for x in (*xs[1:], xc) for z in (0, h)]); T(d, (xc - .5, h / 2), '$C_d$', ha='right'); T(d, (xr + .45, h / 2), r'$R_{\mathrm{load}}$', ha='left'); pol(d, (11.75, h / 2), 6.4, '$v_d$'); AR(d, (9.1, h + .4), (10.3, h + .4), color=RED); T(d, (9.7, h + .85), '$i_d$', RED); return d

@fig('EE463/3ph_full_bridge2')
def full_bridge2():
    d = circuit(); P = px(44); X = lambda v: P(v, 0)[0]; Y = lambda v: P(0, v)[1]; xn, xp = X(34), X(485); node = [(X(203), Y(169)), (X(286), Y(274)), (X(367), Y(379))]; top, bot = (56, 111, 169), (493, 435, 379)
    W(d, (xn, Y(169)), (xn, Y(379))); dot(d, (xn, Y(274))); T(d, (xn - .3, Y(274)), '$n$', ha='right')
    for k in range(3):
        x, y = node[k]; hopx(d, (xn, y), (x, y), [q[0] for q in node[:k]]); ac(d, (X(79), y), .42); T(d, (X(53), y + .48), '\u2212', BLUE); T(d, (X(107), y + .48), '+', BLUE)
        yt, yb = Y(top[k]), Y(bot[k]); W(d, (x, yb), (x, yt), (X(400), yt)); D(d, (X(395), yt), (X(460), yt)); W(d, (X(455), yt), (xp, yt)); W(d, (x, yb), (X(400), yb)); D(d, (X(460), yb), (X(395), yb)); W(d, (X(455), yb), (xp, yb)); odot(d, (x, y)); T(d, (x + .32, y - .42 if k == 2 else y), '$%s$' % 'abc'[k], ha='left' if k < 2 else 'center'); T(d, (X(410), yt + .42), '$D_%d$' % (1, 3, 5)[k], ha='right'); T(d, (X(446), yb + .45), '$D_%d$' % (4, 6, 2)[k], ha='left')
    W(d, (xp, Y(56)), (xp, Y(169))); W(d, (xp, Y(379)), (xp, Y(493))); W(d, (xp, Y(111)), (X(600), Y(111))); W(d, (xp, Y(435)), (X(600), Y(435))); odot(d, (xp, Y(111)), (xp, Y(435))); T(d, (X(502), Y(92)), '$P$'); T(d, (X(502), Y(455)), '$N$')
    AR(d, (X(560), Y(92)), (X(612), Y(92)), color=RED); T(d, (X(586), Y(70)), '$I_d$', RED); AR(d, (X(612), Y(455)), (X(560), Y(455)), color=RED); T(d, (X(586), Y(478)), '$I_d$', RED); AR(d, (X(130), Y(152)), (X(178), Y(152)), color=RED); T(d, (X(154), Y(130)), '$i_a$', RED)
    x1, x2 = X(520), X(576); dot(d, (x1, Y(274))); T(d, (x1 - .3, Y(274)), '$n$', ha='right')
    for x, y, s in ((x1, 137, '+'), (x2, 137, '+'), (x1, 246, '\u2212'), (x1, 303, '\u2212'), (x1, 409, '+'), (x2, 409, '\u2212')): T(d, (x, Y(y)), s, BLUE)
    T(d, (x1, Y(192)), '$v_{Pn}$', BLUE); T(d, (x1, Y(357)), '$v_{Nn}$', BLUE); T(d, (x2, Y(274)), '$v_d$', BLUE); return d

def six(ax, t, names=True, u=0):
    """three phase voltages, thin; the potentials of P and N, thick, in the colour of the phase that conducts"""
    v = np.array([ph(k, t) for k in range(3)])
    for k in range(3): ax.plot(t, v[k], color=PHASE[k], lw=1.5)
    for sel in (v.argmax(0), v.argmin(0)):
        for k in range(3): ax.plot(t, np.where(sel == k, v[k], np.nan), color=PHASE[k], lw=4.4)
    return v
def names6(a, y=.62):
    for x, k in ((30, 0), (150, 1), (270, 2)): a.text(x, y, '$v_{%sn}$' % 'abc'[k], color=PHASE[k], ha='center')
    lead(a, '$v_{Pn}$', (91, 1.5), [(66, .85), (116, .85)]); lead(a, '$v_{Nn}$', (150, -1.52), [(126, -.88), (176, -.88)])
    a.plot([0, 0], [.35, -1.2], color=GREY, lw=1.4, ls=(0, (5, 4))); a.text(0, -1.25, r'$\omega t=0$', ha='center', va='top')
@fig('EE463/3ph_diode_voltage', 'EE464/3ph_diode_voltage')
def v6():
    f, a = waves(1, 13, 3.9); t = np.linspace(-90, 690, 6000); six(a, t); flat(a, (-100, 690), (-1.7, 1.75)); names6(a); return f
@fig('EE463/3ph_diode_voltage2', 'EE464/3ph_diode_voltage2')
def v6d():
    f, (a, b) = waves(2, 13, 3.6); f.subplots_adjust(hspace=.02); t = np.linspace(-90, 690, 6000); v = six(a, t); flat(a, (-100, 690), (-1.7, 1.75)); names6(a); vd = v.max(0) - v.min(0); b.plot(t, vd, color=BLUE, lw=3.4); flat(b, (-100, 690), (-.25, 2.05)); m = (t >= -30) & (t <= 30); shade(b, t[m], vd[m], color=BLUE); s3 = 3 ** .5
    b.plot([-30, -30], [0, 1.5], color=GREY, lw=1.4, ls=(0, (5, 4))); b.plot([30, 30], [0, 1.5], color=GREY, lw=1.4, ls=(0, (5, 4))); b.annotate('', (0, s3), (0, 0), arrowprops=dict(arrowstyle='-|>', color=BLUE, lw=1.8, mutation_scale=15, shrinkA=0, shrinkB=0)); note(b, r'$\sqrt{2}\,V_{LL}$', (0, .95), (72, .95), BLUE); note(b, 'Area $A$', (-18, .6), (-68, .75)); lead(b, '$v_d$', (45, 2.12), [(17, 1.69)], BLUE); b.set_ylim(-.25, 2.25)
    for x, s in ((-30, r'$-\dfrac{\pi}{6}$'), (0, '0'), (30, r'$\dfrac{\pi}{6}$')): b.annotate(s, (x, 0), (0, -6), textcoords='offset points', ha='center', va='top', fontsize=15)
    V = 3 / np.pi * s3; b.plot([500, 690], [V, V], color=INK, lw=1.5, ls=(0, (5, 4)), zorder=5); b.annotate('', (585, V), (585, 0), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.5, mutation_scale=15, shrinkA=0, shrinkB=0)); b.text(596, .8, '$V_{d0}$', va='center'); return f

@fig('EE463/3ph_diode_current')
def cur():
    f, axs = waves(3, 11, 2.5); f.subplots_adjust(hspace=.1); X = (-90, 689); t = np.linspace(-90, 689, 7801)
    for k, a in enumerate(axs):
        p = (t + 30 - 120 * k) % 360; a.plot(t, np.where(p < 120, 1, np.where((p >= 180) & (p < 300), -1, 0)), color=PHASE[k], lw=3); flat(a, X, (-1.15, 1.3)); on = [q for q in (-30 + 120 * k + 360 * j for j in range(-2, 3))]
        for s, off, y, D_ in ((1, 0, -.32, (1, 3, 5)[k]), (-1, 180, .3, (4, 6, 2)[k])):
            for q in on:
                x0, x1 = max(q + off, X[0]), min(q + off + 120, X[1])
                if x1 - x0 < 25: continue
                a.annotate('', (x1, y), (x0, y), arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=1.2, mutation_scale=11, shrinkA=0, shrinkB=0)); a.text((x0 + x1) / 2, y, '$D_%d$' % D_, ha='center', va='center', bbox=dict(fc='white', ec='none', pad=1.5))
        x = (-30 + 120 * k) + 120 if k < 2 else 330; a.text(x + 9, .82, '$i_%s$' % 'abc'[k], color=PHASE[k]); a.annotate('$I_d$', (0, 1), (-6, 0), xycoords=('axes fraction', 'data'), textcoords='offset points', ha='right', va='center'); a.annotate('$-I_d$', (0, -1), (-6, 0), xycoords=('axes fraction', 'data'), textcoords='offset points', ha='right', va='center')
    a = axs[0]
    for x0, x1, y, s in ((-30, 90, .55, '120\u00b0'), (150, 270, -.55, '120\u00b0'), (90, 150, -.55, '60\u00b0')): a.annotate('', (x1, y), (x0, y), arrowprops=dict(arrowstyle='<|-|>', color=GREY, lw=1.2, mutation_scale=11, shrinkA=0, shrinkB=0)); a.text((x0 + x1) / 2, y - (.22 if s[0] == '6' else 0), s, ha='center', va='center', color=GREY, bbox=dict(fc='white', ec='none', pad=1.5))
    return f

@fig('EE463/3ph_diode_current2')
def cur2():
    f, (a, b) = plt.subplots(1, 2, figsize=(13.5, 4.8), gridspec_kw=dict(width_ratios=(1.35, 1), wspace=.24)); PI = np.pi
    for x in (a, b): x.spines[:].set_visible(False); x.set_xticks([]); x.set_yticks([])
    t = np.linspace(-.23 * PI, 2.2 * PI, 8001); u = t % (2 * PI); A = .44; i = np.where((u > PI / 6) & (u < 5 * PI / 6), A, np.where((u > 7 * PI / 6) & (u < 11 * PI / 6), -A, 0)); a.plot(t, np.sin(t), color=BLUE); a.plot(t, i, color=RED, lw=3); a.plot(t, A * 2 * 3 ** .5 / PI * np.sin(t), color=INK, lw=2, ls=(0, (5, 3)))
    flat(a, (-.27 * PI, 2.3 * PI), (-1.05, 1.05)); a.text(2.2, .86, '$v_s$', color=BLUE); a.text(2.2, .1, '$i_s$', color=RED); a.text(PI / 2, .55, '$i_{s1}$', ha='center'); s = dict(arrowstyle='-|>', color=INK, lw=1.4, mutation_scale=15, shrinkA=0, shrinkB=0)
    b.set_xlim(.2, 14.6); b.set_ylim(-.02, 1.12); b.annotate('', (14.8, 0), (.2, 0), arrowprops=s, annotation_clip=False); b.annotate('$h$', (14.8, 0), (4, -5), textcoords='offset points', va='top', annotation_clip=False); b.annotate('0', (.2, 0), (-6, 0), textcoords='offset points', ha='right', va='center'); b.annotate(r'$\dfrac{I_{sh}}{I_{s1}}$', (.2, .6), (-8, 0), textcoords='offset points', ha='right', va='center')
    for h in (1, 5, 7, 11, 13): b.annotate('', (h, 1 / h), (h, 0), arrowprops=dict(arrowstyle='-|>', color=RED, lw=3, mutation_scale=16, shrinkA=0, shrinkB=0)); b.annotate('1.0' if h == 1 else rf'$\dfrac{{1}}{{{h}}}$', (h, 1 / h), (0, 4), textcoords='offset points', ha='center', va='bottom', color=RED, fontsize=15); b.annotate(str(h), (h, 0), (0, -6), textcoords='offset points', ha='center', va='top')
    for h in (3, 9): b.annotate(str(h), (h, 0), (0, -6), textcoords='offset points', ha='center', va='top', color=LIGHT)
    return f

def smooth(p, n=4, closed=True):
    """polygon with rounded corners (Chaikin)"""
    p = np.array(p, float)
    for _ in range(n): q = np.roll(p, -1, 0); p = np.stack([.75 * p + .25 * q, .25 * p + .75 * q], 1).reshape(-1, 2)
    return [*p, p[0]]
@fig('EE463/3ph_commutation1')
def com3():
    d = circuit(); y = (9.2, 6.2, 3.0); xn, xe, xl = 0, 8.3, 11.8
    for k, (n, c, j) in enumerate(zip('acb', (PHASE[0], PHASE[2], PHASE[1]), '156')):
        W(d, (xn, y[k]), (2.8, y[k])); ac(d, (.95, y[k]), .42); T(d, (.32, y[k] + .4), '\u2212', BLUE); T(d, (1.6, y[k] + .4), '+', BLUE); odot(d, (2.2, y[k])); T(d, (2.2, y[k] + .47), f'${n}$', c); L(d, (2.7, y[k]), (4.8, y[k])); W(d, (4.7, y[k]), (6.2, y[k]))
        if k < 2: D(d, (6.1, y[k]), (7.4, y[k])); W(d, (7.3, y[k]), (xe, y[k]))
        else: D(d, (7.4, y[k]), (6.1, y[k])); W(d, (7.3, y[k]), (xl, y[k]))
        T(d, (6.75, y[k] + (.6 if k == 0 else -.6)), f'${j}$')
    W(d, (xn, y[0]), (xn, y[2])); odot(d, (xn, y[1])); T(d, (-.3, y[1]), '$n$', ha='right'); W(d, (xe, y[0]), (xe, y[1])); ym = 7.7; dot(d, (xe, ym)); W(d, (xe, ym), (xl, ym), (xl, y[2])); odot(d, (9.5, ym), (9.5, y[2])); T(d, (9.5, ym + .45), '$P$'); T(d, (9.5, y[2] - .45), '$N$'); m = (ym + y[2]) / 2; isrc(d, (xl, m), .45); T(d, (xl + .65, m), '$i_d = I_d$', RED, 'left')
    polx(d, (3.75, y[0] + .62), 1.7, '$v_{La}$'); polx(d, (3.75, y[1] - .42), 1.7, '$v_{Lc}$'); T(d, (3.75, y[0] - .42), '$L_s$'); T(d, (3.75, y[2] - .45), '$L_s$')
    AR(d, (5, y[0] + .35), (6, y[0] + .35), color=RED); T(d, (5.5, y[0] + .8), '$i_a$', RED); AR(d, (5, y[1] - .35), (6, y[1] - .35), color=RED); T(d, (5.5, y[1] - .8), '$i_c$', RED); AR(d, (6, y[2] - .35), (5, y[2] - .35), color=RED); T(d, (5.5, y[2] - .82), '$i_d$', RED)
    W(d, *smooth([(1.8, 6.95), (1.8, 8.3), (7.8, 8.3), (7.8, 6.95)]), color=GREEN, lw=1.8); head(d, (5, 8.3), (5.4, 8.3), GREEN); head(d, (5.4, 6.95), (5, 6.95), GREEN); T(d, (3.75, 7.62), r'$v_{\mathrm{comm}}$', BLUE); T(d, (6.4, 7.62), '$i_u$', GREEN); T(d, (2.75, 7.93), "+", BLUE); T(d, (2.75, 7.36), '\u2212', BLUE)
    W(d, *smooth([(1.8, 3.8), (1.8, 4.75), (7.6, 4.75), (8.7, 7.1), (11, 7.1), (11, 3.8)]), color=RED, lw=1.6); head(d, (4.8, 4.75), (5.2, 4.75), RED); head(d, (11, 5.4), (11, 5.0), RED); head(d, (5.4, 3.8), (5, 3.8), RED); T(d, (6.4, 4.28), '$I_d$', RED); pol(d, (9.9, 5.5), 1.9, '$v_d$')
    x0, x1, xa, xb, b, h = 2.7, 8.4, .2, 11, -1.0, 2.1; AR(d, (xa - .2, b), (xb + .6, b), lw=1.6); T(d, (xa - .45, b), '0', ha='right'); T(d, (xb + .7, b - .4), r'$\omega t$'); U = np.radians(40); q = np.linspace(0, 1, 60); k = (1 - np.cos(U * q)) / (1 - np.cos(U)); X = x0 + (x1 - x0) * q
    W(d, (xa, b), *zip(X, b + h * k), (xb, b + h), color=PHASE[0], lw=3); W(d, (xa, b + h), *zip(X, b + h * (1 - k)), (xb, b), color=PHASE[2], lw=3); T(d, (5.0, b + h + .1), '$i_c$', PHASE[2]); T(d, (7.1, b + h + .05), '$i_a$', PHASE[0]); T(d, (x0, b - .4), '0'); T(d, (x1, b - .4), '$u$')
    W(d, (x0, b - .12), (x0, b + .12), lw=1.6); W(d, (x1, b - .12), (x1, b + .12), lw=1.6)
    for x in (1.3, 9.8): AR(d, (x, b), (x, b + h), lw=1.6, color=RED); T(d, (x + .2, b + h / 2), '$I_d$', RED, 'left')
    return d

@fig('EE463/3ph_commutation2')
def com3v():
    U = 26; t = np.linspace(-85, 181, 9000); v = [np.cos((t - c) * DG) for c in (60, 180, -60)]; f, ax = waves(1, 13, 4.9)      # a, b, c; diode 5 hands over to diode 1 at 0
    for k in range(3): ax.plot(t, v[k], color=PHASE[k], lw=1.5)
    P = np.select([(t >= 0) & (t < U), (t >= 120) & (t < 120 + U)], [(v[0] + v[2]) / 2, (v[0] + v[1]) / 2], np.max(v, 0)); N = np.select([(t >= -60) & (t < U - 60), (t >= 60) & (t < 60 + U)], [(v[0] + v[1]) / 2, (v[1] + v[2]) / 2], np.min(v, 0)); ax.plot(t, P, color=INK, lw=3.4); ax.plot(t, N, color=INK, lw=3.4)
    for a, s, w, e in ((0, 0, P, v[0]), (60, 2, N, v[2])): m = (t >= a) & (t < a + U); ax.fill_between(t[m], w[m], e[m], color=GREEN, alpha=.4, lw=0)
    flat(ax, (-88, 183), (-1.32, 1.3)); ax.text(-38, .76, '$v_{cn}$', color=PHASE[2], ha='center'); ax.text(45, .76, '$v_{an}$', color=PHASE[0], ha='center'); ax.text(160, .74, '$v_{bn}$', color=PHASE[1], ha='center')
    lead(ax, '$v_{Pn}$', (2, 1.2), [(-14, .72), (28, .86)]); lead(ax, '$v_{Nn}$', (62, -1.2), [(46, -.72), (88, -.9)]); note(ax, 'Area $A_u$', (18, .57), (47, .42)); note(ax, '$A_u$', (78, -.57), (100, -.42))
    for x in (0, U): ax.plot([x, x], [.5 if x == 0 else .45, -.3], color=GREY, lw=1.3, ls=(0, (4, 3)))
    ax.annotate('', (U, -.2), (0, -.2), arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=1.3, mutation_scale=12, shrinkA=0, shrinkB=0)); ax.text(U / 2, -.24, '$u$', ha='center', va='top'); ax.annotate('0', (0, 0), (-8, -4), textcoords='offset points', ha='center', va='top'); ax.annotate('$u$', (U, 0), (8, -4), textcoords='offset points', ha='center', va='top'); return f

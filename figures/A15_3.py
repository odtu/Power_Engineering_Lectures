from A15_lib import *
from math import sqrt
SQ = lambda k: sqrt(3) if k else 1

@fig('EE464/three_phase_inverter')
def three_phase():
    d = circuit(); y0, y1, m = 0, 6.4, 3.4; dclink(d, 0, y0, y1, N=True); xs = (3.6, 9.5, 15.4)
    ln(d, (0, y1), (16.9, y1)); flow(d, (1, y1 + .4), (2.4, y1 + .4), '$i_d$'); r = .22; c = .75; x = 0
    for q in xs: ln(d, (x, y0), (q + c - r, y0)); d += elm.Arc2(arrow=None, k=.9).at((q + c - r, y0)).to((q + c + r, y0)); x = q + c + r
    ln(d, (x, y0), (16.9, y0))
    for q, k in zip(xs, 'ABC'): leg(d, q, y0, y1, k, m); dot(d, (q + c, m)); ln(d, (q + c, m), (q + c, -1.7)); dot(d, (q + c, -1.7), open=True); lab(d, (q + c + .4, -1.7), f'${k}$')
    dot(d, (0, 0), open=True); return d

@fig('EE464/six_step')
def six_step():
    d = circuit(); H = 7.4; xs = (3.2, 5.8, 8.4); ys = (4.4, 3.7, 3.0); d += elm.Battery().endpoints((0, 0), (0, H)); lab(d, (-.9, H / 2), '$V_{dc}$', BLUE); lab(d, (-.6, H / 2 + .8), '+', BLUE); lab(d, (-.6, H / 2 - .8), '\u2212', BLUE)
    ln(d, (0, H), (xs[2], H)); ln(d, (0, 0), (xs[2], 0)); lx = (12, 14, 16)
    for x, y, k, up, lo, q in zip(xs, ys, 'ABC', 'S_1 S_3 S_5'.split(), 'S_4 S_6 S_2'.split(), lx):
        blade(d, x, 4.6, H, f'${up}$', dx=.85, ha='left'); blade(d, x, 0, 2.8, f'${lo}$', dx=.85, ha='left'); ln(d, (x, 2.8), (x, 4.6)); dot(d, (x, y), (x, H), (x, 0)); lab(d, (x - .5, y), f'${k}$')
        ln(d, (x, y), (q, y), (q, 2.6)); rect(d, (q, 1.9), .75, 1.4); ln(d, (q, 1.2), (q, .5))
    ln(d, (lx[0], .5), (lx[2], .5)); dot(d, (lx[1], .5)); lab(d, (lx[1], -.1), '$N$'); flow(d, (9.7, 4.75), (11, 4.75), '$i_A$'); return d

T3 = np.linspace(0, 720, 72001)[:-1]
def on(a): return ((T3 - a) % 360 < 180).astype(float)
LEG = dict(A=on(0), B=on(120), C=on(240)); K = T3 <= 700
XM = {60 * k: f'{60 * k}°' for k in range(1, 12, 1)}
@fig('EE464/six_step_switches')
def switches():
    f, ax = plt.subplots(figsize=(10, 6.2)); ax.axis('off')
    for k in range(6):
        y = -1.25 * k; s = on(60 * k); X, Y = edges(T3[K], s[K]); ax.plot([0, 712], [y, y], color=INK, lw=1.4); ax.plot(X, y + .85 * Y, color=INK, lw=2); ax.fill_between(X, y, y + .85 * Y, facecolor='#e9eef7', edgecolor=BLUE, hatch='//', lw=0); ax.text(-14, y + .4, f'$S_{k + 1}$', ha='right', va='center')
    ax.text(90, .42, 'Closed', ha='center', va='center', bbox=dict(fc='white', ec='none', pad=2)); ax.text(270, .42, 'Open', ha='center', va='center')
    for g in range(0, 12): ax.plot([60 * g] * 2, [-6.25, .95], color=LIGHT, lw=1, zorder=0); ax.text(60 * g, -6.4, f'{60 * g}°' if g % 2 == 0 else '', ha='center', va='top', fontsize=15)
    ax.set_xlim(-50, 740); return f
def levels(axs, names, waves_, lev, w0=700):
    for ax, n, v, c in zip(axs, names, waves_, PHASE if len(axs) > 1 else [BLUE]):
        X, Y = edges(T3[K], v[K]); ax.plot(X, Y, color=c, lw=3); m = max(abs(Y)); axis(ax, '', '$\\omega t$', x=(0, 700), y=(-m, m)); ax.annotate(n, (0, 1.24 * m), (9, 0), textcoords='offset points', ha='left', va='center', color=c, annotation_clip=False)
        for y, t in lev: ymark(ax, y, t, x1=None); ax.plot([0, 700], [y, y], color=SOFT, lw=1.2, zorder=0)
        for g in range(1, 12): ax.plot([60 * g] * 2, [-.03 * m, .03 * m], color=INK, lw=1.2)
D = lambda a, b: LEG[a] - LEG[b]
LL = ((1, '$+V_{dc}$'), (0, '0'), (-1, '$-V_{dc}$'))
@fig('EE464/six_step_vab')
def vab(): f, ax = waves(1, 10.5, 3.8); levels([ax], ['$v_{AB}$'], [D('A', 'B')], LL); xmarks(ax, {180: '', 360: ''}); ax.text(186, -.09, '180°', va='top', ha='left', fontsize=15); ax.text(366, -.09, '360°', va='top', ha='left', fontsize=15); return f
@fig('EE464/six_step_line_voltages')
def vll(): f, axs = waves(3, 9, 2.6); levels(axs, ['$v_{AB}$', '$v_{BC}$', '$v_{CA}$'], [D('A', 'B'), D('B', 'C'), D('C', 'A')], LL); return f
@fig('EE464/six_step_phase_voltages')
def vph():
    f, axs = waves(3, 10, 2.55); n = sum(LEG.values()) / 3; L = ((2 / 3, r'$\frac{2}{3}V_{dc}$'), (1 / 3, r'$\frac{1}{3}V_{dc}$'), (0, '0'), (-1 / 3, r'$-\frac{1}{3}V_{dc}$'), (-2 / 3, r'$-\frac{2}{3}V_{dc}$'))
    levels(axs, ['$v_{AN}$', '$v_{BN}$', '$v_{CN}$'], [LEG[k] - n for k in 'ABC'], L); return f
@fig('EE464/six_step_harmonics_l_l')
def hll():
    H = np.zeros(20)
    for h in (1, 5, 7, 11, 13): H[h] = 4 / np.pi / h * abs(np.cos(h * np.pi / 6))
    return spectrum(H, 13, '$\\dfrac{\\hat{V}_{LL_h}}{V_d}$  ', {h: str(h) for h in range(1, 14, 2)}, ytop=1.2, w=9, h=4.8, xl='Harmonics of $f_1$')[0]

def tab(s): return [[c.strip() for c in r.split('|')] for r in s.strip().split('\n')]
@fig('EE464/six_step_ex')
def t87(): return table(['$n$', '$V_{n,L\\text{-}N}$ (V)'.replace('\\text{-}', '-'), '$Z_n$ ($\\Omega$)', '$I_n$ (A)', '$I_{n,\\mathrm{rms}}$ (A)'], tab('1|63.6|12.5|5.08|3.59\n5|12.73|39.0|0.33|0.23\n7|9.09|53.7|0.17|0.12\n11|5.79|83.5|0.07|0.05\n13|4.90|98.5|0.05|0.04'), [1] + [1.9] * 4, rh=.5)
@fig('EE464/3ph_vll_harmonics2')
def t82():
    r = tab('''1 (fundamental)|0.122|0.245|0.367|0.490|0.612
$m_f\\pm 2$|0.010|0.037|0.080|0.135|0.195
$m_f\\pm 4$||||0.005|0.011
$2m_f\\pm 1$|0.116|0.200|0.227|0.192|0.111
$2m_f\\pm 5$||||0.008|0.020
$3m_f\\pm 2$|0.027|0.085|0.124|0.108|0.038
$3m_f\\pm 4$||0.007|0.029|0.064|0.096
$4m_f\\pm 1$|0.100|0.096|0.005|0.064|0.042
$4m_f\\pm 5$|||0.021|0.051|0.073
$4m_f\\pm 7$||||0.010|0.030''')
    return table(['$h$   \\   $m_a$', *'0.2 0.4 0.6 0.8 1.0'.split()], r, [2.4] + [1.35] * 5, (1, 3, 5, 7), rh=.46, foot='$(V_{LL})_h/V_d$ (rms values) as a function of $m_a$,\nfor a large and odd $m_f$ that is a multiple of 3')

MA, MFQ = .8, 15; REF = lambda t, k: MA * np.sin(t - 2 * np.pi * k / 3)
@fig('EE464/3ph_carrier')
def carrier3():
    e = 2 * np.pi * 1.06; t = np.linspace(0, e, 1500); f, a = waves(1, 11, 4.8); x, y = corners(MFQ, e); a.plot(x, y, color=GREY, lw=1.6)
    for k in range(3): a.plot(t, REF(t, k), color=PHASE[k], lw=3)
    axis(a, '', '$t$', x=(0, e), y=(-1, 1)); a.set_ylim(-1.1, 1.5); ymark(a, 0, '0'); note(a, VT, (.69, .82), (.62, 1.35), GREY)
    for k, n in enumerate('ABC'): u = np.pi / 2 + 2 * np.pi * k / 3; note(a, f'$v_{{\\mathrm{{control}},{n}}}$', (u + .08, .8), (u + .3, 1.33), PHASE[k])
    return f
@fig('EE464/3ph_van')
def van3():
    e = 2 * np.pi * 1.03; t = np.linspace(0, e, 60000); f, axs = waves(2, 11, 2.6)
    for k, a in enumerate(axs): x, y = edges(t, (REF(t, k) > tri(t, MFQ)).astype(float)); a.plot(x, y, color=PHASE[k], lw=2.2); axis(a, f'$v_{{{"AB"[k]}N}}$', '$t$', x=(0, e), y=(0, 1)); ymark(a, 0, '0'); vdim(a, e * 1.1, 0, 1, '$V_d$'); a.plot([e, e * 1.11], [1, 1], color=GREY, lw=1, clip_on=False); a.set_xlim(-.05, e * 1.13)
    return f
@fig('EE464/3ph_vll')
def vll3():
    e = 2 * np.pi * 1.03; t = np.linspace(0, e, 60000); f, a = waves(1, 11, 4.2); c = tri(t, MFQ); x, y = edges(t, (REF(t, 0) > c).astype(float) - (REF(t, 1) > c)); a.plot(x, y, color=INK, lw=1.9); a.plot(t[::60], .5 * (REF(t, 0) - REF(t, 1))[::60], color=BLUE, lw=3, ls=(0, (5, 3))); axis(a, '', '$t$', x=(0, e), y=(-1, 1)); ymark(a, 0, '0'); a.annotate('$v_{AB}=v_{AN}-v_{BN}$', (0, 1.27), (10, 0), textcoords='offset points', ha='left', va='center', annotation_clip=False)
    note(a, 'Fundamental $v_{LL1}$', (2.35, .5 * (REF(2.35, 0) - REF(2.35, 1))), (3.9, .72), BLUE); vdim(a, e * 1.1, 0, 1, '$V_d$'); a.plot([e, e * 1.11], [1, 1], color=GREY, lw=1, clip_on=False); a.set_xlim(-.05, e * 1.13); return f
@fig('EE464/3ph_vll_harmonics')
def hll3():
    c = tri(TH, 15); H = harm((REF(TH, 0) > c).astype(float) - (REF(TH, 1) > c)); f, ax = spectrum(H, 53, '$\\dfrac{(\\hat{V}_{LL})_h}{V_d}$  ', {1: '1', 15: '$m_f$', 30: '$2m_f$', 45: '$3m_f$'}, ytop=1.0, note_='$m_a=0.8,\\ m_f=15$', tol=.005, xl='Harmonics of $f_1$')
    for h, y, t in ((17, .45, '$(m_f+2)$'), (31, .52, '$(2m_f+1)$'), (47, .42, '$(3m_f+2)$')): note(ax, t, (h, H[h] + .02), (h + 2.2, y))
    return f
@fig('EE464/3ph_voltage_levels')
def levels3():
    g = lambda x: harm(np.where(x * np.sin(TH) > tri(TH, 15), 1., -1.))[1]; m = np.r_[0, 1, np.linspace(1, 3.24, 60)[1:], 4.1]; a1, q = sqrt(3) / 2 / sqrt(2), sqrt(6) / np.pi; v = np.array([a1 * (x if x <= 1 else g(x)) for x in m]); f, ax = plt.subplots(figsize=(7.4, 7.2)); ax.spines[:].set_visible(False); ax.set_xticks([]); ax.set_yticks([])
    ax.plot(m, v, color=BLUE, lw=3.2); axis(ax, '', '$m_a$', x=(0, 4.1), y=(0, .83)); ax.annotate('$\\dfrac{V_{LL_1}\\,(\\mathrm{rms})}{V_d}$', (0, .935), (12, 0), textcoords='offset points', va='center', ha='left', annotation_clip=False)
    ymark(ax, q, '$\\dfrac{\\sqrt{6}}{\\pi}\\approx 0.78$', x1=3.24); ymark(ax, a1, '$\\dfrac{\\sqrt{3}}{2\\sqrt{2}}\\approx 0.612$', x1=1); ymark(ax, 0, '0')
    for x, t in ((1, '1'), (3.24, '3.24\n(for $m_f=15$)')): xmarks(ax, {x: t}, line=a1 if x == 1 else q)
    dim(ax, 0, 1, .22, ''); dim(ax, 1, 3.24, .22, 'overmodulation'); ax.annotate('', (3.24, .22), (4.0, .22), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.2, mutation_scale=12, shrinkA=0)); ax.text(3.32, .25, 'square wave', ha='left', va='bottom'); note(ax, 'linear', (.62, .62 * a1), (1.5, .44)); return f

@fig('EE464/push_pull_inverter')
def push_pull():
    d = circuit(); xp, xs, B, T, U, M, L = 10, 11.3, -1.2, 8.2, 7, 4.2, 1.4; r = .22; xt = 8.4
    dot(d, (0, T), (0, B), open=True); lab(d, (0, T - .5), '+', BLUE); lab(d, (0, B + .5), '\u2212', BLUE); lab(d, (0, 3.5), '$V_d$', BLUE); ln(d, (.12, T), (xt, T), (xt, U + r)); d += elm.Arc2(arrow=None, k=-.9).at((xt, U + r)).to((xt, U - r)); ln(d, (xt, U - r), (xt, M), (xp, M)); ln(d, (.12, B), (9, B)); cap(d, (1.6, T), (1.6, B)); flow(d, (3.4, T + .4), (4.8, T + .4), '$i_d$')
    d += elm.Inductor(loops=4).endpoints((xp, U), (xp, M)).flip() ; d += elm.Inductor(loops=4).endpoints((xp, M), (xp, L)).flip(); d += elm.Inductor(loops=6).endpoints((xs, 6), (xs, 2.4))
    for k in (-.08, .08): ln(d, (10.65 + k, 1.6), (10.65 + k, 6.8))
    ln(d, (3.4, U), (xp, U)); diode(d, 3.4, B, 1.4, '$D_1$', side=-1); ln(d, (3.4, 1.4), (3.4, U)); blade(d, 5.2, B, 1.4, '$T_1$', dx=.85, ha='left'); ln(d, (5.2, 1.4), (5.2, U)); blade(d, 7.4, B, L, '$T_2$', dx=.85, ha='left'); diode(d, 9, B, L, '$D_2$'); ln(d, (7.4, L), (xp, L))
    dot(d, (1.6, T), (1.6, B), (5.2, U), (3.4, B), (5.2, B), (7.4, B), (9, B), (9, L), (xp, M)); d += elm.Dot(radius=.1).at((xp + .3, U - .25)); d += elm.Dot(radius=.1).at((xp + .3, M - .3)); d += elm.Dot(radius=.1).at((xs - .3, 2.65))
    ln(d, (xs, 6), (14, 6)); ln(d, (xs, 2.4), (14, 2.4)); dot(d, (14.1, 6), (14.1, 2.4), open=True); flow(d, (12.3, 6.4), (13.6, 6.4), '$i_o$'); pm(d, (14.1, 5.45), (14.1, 2.95), '$v_o$'); lab(d, (10.65, 7.5), '$n:1$'); lab(d, (10.65, .8), '$n:1$'); return d

@fig('EE464/A15_bldc_control')
def bldc():
    d = circuit(); C = dict(zip('123', PHASE)); T, B = 9, 3
    rect(d, (1.6, 6), 2.9, 2.6, 'PWM\npower\ncontrol', fill=SOFT); lab(d, (-1.9, 6), 'Power\ninput', ha='right'); [arrow(d, (-1.7, y), (.15, y)) for y in (6.5, 5.5)]
    rect(d, (9.4, 6), 10.8, 7.9, '', color=GREY, fill='#f8f8f8', ls='--'); lab(d, (9.4, 10.35), 'Inverter'); ln(d, (1.6, 7.3), (1.6, T), (12.6, T)); ln(d, (1.6, 4.7), (1.6, B), (12.6, B)); lab(d, (2.3, 9.4), '$V$+', BLUE); cap(d, (4.9, T), (4.9, B)); lab(d, (5.55, 6), '$C$')
    out = {}
    for x, y, u, l, p in ((7, 6.6, '1', '4', '1'), (9.8, 6, '5', '2', '3'), (12.6, 5.4, '3', '6', '2')):
        for yy, n in ((7.8, u), (4.2, l)): switch(d, (x, yy), 'igbt', h=2.4, color=C[p]); lab(d, (x - .9, yy + .55), n, C[p])
        ln(d, (x, 6.6), (x, 5.4), color=C[p]); d += elm.Dot().at((x, y)).color(C[p]); out[p] = (x, y)
    ln(d, out['1'], (16, 6.6), (16, 9.5), (20.2, 9.5), (20.2, 8.7), color=C['1']); ln(d, out['3'], (16.6, 6), (16.6, 5.1), (18.2, 5.1), color=C['3']); ln(d, out['2'], (15.8, 5.4), (15.8, 3.9), (22.2, 3.9), (22.2, 5.1), color=C['2'])
    s = (20.2, 6.3); d += elm.Inductor2().endpoints((20.2, 8.7), s).color(C['1']); d += elm.Inductor2().endpoints((18.2, 5.1), s).color(C['3']); d += elm.Inductor2().endpoints(s, (22.2, 5.1)).color(C['2']); dot(d, s)
    for p, q in (('1', (19.6, 7.6)), ('3', (18.8, 6.2)), ('2', (21.6, 6.2))): lab(d, q, p, C[p])
    rect(d, (20.0, 5.9), 6.0, 8.6, '', color=GREY, fill=None, ls='--'); lab(d, (18.9, 8.2), '') ; lab(d, (21.7, 8.2), 'Motor\nwindings'); rect(d, (20, 2.55), 4.9, 1.1, 'Position sensor(s)')
    rect(d, (9.6, -.6), 5.4, 1.7, 'Position / speed\ncontrol triggers'); ln(d, (20, 2), (20, -.6), (12.4, -.6)); tip(d, (14, -.6), (12.3, -.6)); lab(d, (16.3, -.15), 'Rotor position feedback')
    for x, n, p in ((7.5, '1', '1'), (8.2, '4', '1'), (9.3, '5', '3'), (10.0, '2', '3'), (11.1, '3', '2'), (11.8, '6', '2')): ln(d, (x, .25), (x, 1.95), color=C[p]); tip(d, (x, .3), (x, 1.95), color=C[p]); lab(d, (x - .22, .95), n, C[p], fs=15)
    X = lambda a: 26.8 + a / 360 * 8
    for p, y, sh in (('1', 8.3, 0), ('3', 5, 240), ('2', 1.7, 120)):
        ln(d, (X(0), y), (X(372), y), color=GREY); tip(d, (X(0), y), (X(378), y), color=GREY); th = np.arange(0, 361, 1.); u = (th - sh) % 360; e = np.interp(u, [0, 60, 180, 240, 360], [-1, 1, 1, -1, -1]); i = np.where((u > 60) & (u < 180), .6, np.where(u > 240, -.6, 0))
        k = np.flatnonzero(np.r_[True, np.abs(np.diff(e, 2)) > 1e-9, True] if False else np.r_[True, np.abs(np.diff(e[:-1]) - np.diff(e[1:])) > 1e-9, True]); ln(d, *[(X(th[q]), y + 1.15 * e[q]) for q in k]); a, b = edges(th, i); ln(d, *zip(X(a), y + 1.15 * b), color=C[p]); lab(d, (X(-8), y + .55), 'Phase ' + p, C[p], ha='right')
    lab(d, (X(120), 10.1), 'Back EMF'); lab(d, (X(305), 8.85), 'phase current', C['1'], fs=16)
    for a in range(0, 361, 60): ln(d, (X(a), .2), (X(a), .35)); lab(d, (X(a), -.15), str(a), fs=14)
    ln(d, (X(0), .28), (X(360), .28)); lab(d, (X(180), -.85), 'Rotor electrical angle (degrees)'); return wide(d, 15.5)

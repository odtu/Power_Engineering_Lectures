from A15_lib import *

def leg_h(ma, mf): return harm(np.where(ma * np.sin(TH) > tri(TH, mf), 1., -1.))
@fig('EE464/pwm_linear_harmonics')
def lin_h():
    f, ax = spectrum(leg_h(.8, 15), 53, '$\\dfrac{(\\hat{V}_{Ao})_h}{V_d/2}$  ', {1: '1', 15: '$m_f$', 30: '$2m_f$', 45: '$3m_f$'}, note_='$m_a=0.8,\\ m_f=15$')
    for h, y, t in ((17, .52, '$(m_f+2)$'), (31, .56, '$(2m_f+1)$'), (47, .46, '$(3m_f+2)$')): note(ax, t, (h, leg_h(.8, 15)[h] + .02), (h + 2.2, y))
    return f
@fig('EE464/harmonics_overmodulation')
def over_h():
    H = leg_h(2.5, 15); f, ax = spectrum(H, 27, '$\\dfrac{(\\hat{V}_{Ao})_h}{V_d/2}$  ', {h: str(h) for h in range(1, 28, 2)}, ytop=1.35, xl='Harmonic $h$', tol=.001, w=10, h=5, note_='$m_a=2.5$\n$m_f=15$'); ax.annotate('$(m_f)$', (15, H[15] + .02), (15, .5), ha='center', arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.1)); return f
@fig('EE464/harmonics_square')
def sq_h():
    H = np.zeros(20); H[1::2] = 4 / np.pi / np.arange(1, 20, 2); return spectrum(H, 15, '$\\dfrac{(\\hat{V}_{Ao})_h}{V_d/2}$  ', {h: str(h) for h in range(1, 16, 2)}, ytop=1.4, xl='$h$ (harmonics of $f_1$)', w=9, h=4.8)[0]
@fig('EE464/unipolar_pwm_harmonics')
def uni_h():
    mf, ma = 15, .8; s = ma * np.sin(TH); c = tri(TH, mf); H = harm((s > c).astype(float) - (-s > c)); f, ax = spectrum(H, 68, '$\\dfrac{(\\hat{V}_{o})_h}{V_d}$  ', {1: '1', 15: '$m_f$', 30: '$2m_f$', 45: '$3m_f$', 60: '$4m_f$'}, ytop=1, w=12, h=4.2)
    for h, x, t in ((29, 25, '$(2m_f-1)$'), (31, 35, '$(2m_f+1)$')): note(ax, t, (h, H[h] + .02), (x, .55))
    return f

HEAD = '0.2 0.4 0.6 0.8 1.0'.split()
def tab(s): return [[c.strip() for c in r.split('|')] for r in s.strip().split('\n')]
@fig('EE464/pwm_harmonics_table')
def t81():
    r = tab('''1 (fundamental)|0.2|0.4|0.6|0.8|1.0
$m_f$|1.242|1.15|1.006|0.818|0.601
$m_f\\pm 2$|0.016|0.061|0.131|0.220|0.318
$m_f\\pm 4$|||||0.018
$2m_f\\pm 1$|0.190|0.326|0.370|0.314|0.181
$2m_f\\pm 3$||0.024|0.071|0.139|0.212
$2m_f\\pm 5$||||0.013|0.033
$3m_f$|0.335|0.123|0.083|0.171|0.113
$3m_f\\pm 2$|0.044|0.139|0.203|0.176|0.062
$3m_f\\pm 4$||0.012|0.047|0.104|0.157
$3m_f\\pm 6$||||0.016|0.044
$4m_f\\pm 1$|0.163|0.157|0.008|0.105|0.068
$4m_f\\pm 3$|0.012|0.070|0.132|0.115|0.009
$4m_f\\pm 5$|||0.034|0.084|0.119
$4m_f\\pm 7$||||0.017|0.050''')
    return table(['$h$   \\   $m_a$', *HEAD], r, [2.4] + [1.35] * 5, (1, 4, 7, 11), rh=.4, foot='$(\\hat{V}_{Ao})_h\\,/\\,(V_d/2)=(\\hat{V}_{AN})_h\\,/\\,(V_d/2)$ as a function of $m_a$, for a large $m_f$')
HH = ['$m_a=1$', *'0.9 0.8 0.7 0.6 0.5 0.4 0.3 0.2 0.1'.split()]
@fig('EE464/bipolar_harmonics2')
def t83(): return ntable('Bipolar PWM: normalized Fourier coefficients $V_n/V_{dc}$', '$n=1$|1.00|0.90|0.80|0.70|0.60|0.50|0.40|0.30|0.20|0.10\n$n=m_f$|0.60|0.71|0.82|0.92|1.01|1.08|1.15|1.20|1.24|1.27\n$n=m_f\\pm 2$|0.32|0.27|0.22|0.17|0.13|0.09|0.06|0.03|0.02|0.00')
@fig('EE464/unipolar_harmonics2')
def t85(): return ntable('Unipolar PWM: normalized Fourier coefficients $V_n/V_{dc}$', '$n=1$|1.00|0.90|0.80|0.70|0.60|0.50|0.40|0.30|0.20|0.10\n$n=2m_f\\pm 1$|0.18|0.25|0.31|0.35|0.37|0.36|0.33|0.27|0.19|0.10\n$n=2m_f\\pm 3$|0.21|0.18|0.14|0.10|0.07|0.04|0.02|0.01|0.00|0.00')
def ntable(foot, s): return table(['', *HH], tab(s), [1.7, 1.25] + [.92] * 9, rh=.46, foot=foot)
@fig('EE464/harmonics_example')
def t84(): return table(['$n$', '$f_n$ (Hz)', '$V_n$ (V)', '$Z_n$ ($\\Omega$)', '$I_n$ (A)', '$I_{n,\\mathrm{rms}}$ (A)', '$P_n$ (W)'], tab('1|60|80.0|12.5|6.39|4.52|204.0\n19|1140|22.0|143.6|0.15|0.11|0.1\n21|1260|81.8|158.7|0.52|0.36|1.3\n23|1380|22.0|173.7|0.13|0.09|0.1'), [1] + [1.7] * 6, rh=.5)

@fig('EE464/overmodulation_variation')
def over_var():
    m = np.r_[0, 1, np.linspace(1, 3.24, 60)[1:], 4.1]; v = np.array([x if x <= 1 else leg_h(x, 15)[1] for x in m]); f, ax = plt.subplots(figsize=(7.4, 7.2)); ax.spines[:].set_visible(False); ax.set_xticks([]); ax.set_yticks([])
    ax.plot(m, v, color=BLUE, lw=3.2); axis(ax, '', '$m_a$', x=(0, 4.1), y=(0, 1.35)); ax.annotate('$\\dfrac{(\\hat{V}_{Ao})_1}{V_d/2}$', (0, 1.52), (12, 0), textcoords='offset points', va='center', ha='left', annotation_clip=False)
    q = 4 / np.pi; ymark(ax, q, '$\\dfrac{4}{\\pi}$ (= 1.273)', x1=3.24); ymark(ax, 1, '1.0', x1=1); ymark(ax, 0, '0')
    for x, t in ((1, '1.0'), (3.24, '3.24\n(for $m_f=15$)')): xmarks(ax, {x: t}, line=1 if x == 1 else q)
    dim(ax, 0, 1, .42, ''); dim(ax, 1, 3.24, .42, 'overmodulation'); ax.annotate('', (3.24, .42), (4.0, .42), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.2, mutation_scale=12, shrinkA=0)); ax.text(3.32, .47, 'square wave', ha='left', va='bottom'); note(ax, 'linear', (.62, .62), (1.5, .72)); return f

@fig('EE464/pwm_square')
def pwm_square():
    f, ax = waves(1, 9, 4.4); ax.plot([0, 1, 1, 2, 2, 2.35], [1, 1, -1, -1, 1, 1], color=BLUE, lw=3); axis(ax, '$v_{Ao}$', '$t$', x=(0, 2.45), y=(-1.9, 1)); ymark(ax, 0, '0'); vdim(ax, 2.2, 0, 1, r'$\dfrac{V_d}{2}$'); vdim(ax, 2.2, -1, 0, r'$-\dfrac{V_d}{2}$'); ax.plot([2.02, 2.28], [-1, -1], color=GREY, lw=1.2, ls=(0, (4, 4)))
    ax.plot([2, 2], [-1, -1.95], color=INK, lw=1.2); ax.plot([0, 0], [-1, -1.95], color=INK, lw=1.2); ax.annotate('', (2, -1.65), (0, -1.65), arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=1.2, mutation_scale=12, shrinkA=0, shrinkB=0)); ax.text(1, -1.65, r'$\dfrac{1}{f_1}$', ha='center', va='center', bbox=dict(fc='white', ec='none', pad=3)); return f

AL = 28
def sq(t, a, b): return ((t - a) % 360 < (b - a)).astype(float)
@fig('EE464/square_off')
def square_off():
    t = np.linspace(0, 545, 54501); f, (a, b) = waves(2, 9.5, 3.1); f.subplots_adjust(hspace=.45)
    for x, o, n in ((a, 0, '$v_{AN}$'), (b, 180 - AL, '$v_{BN}$')):
        X, Y = edges(t, sq(t, o, o + 180)); x.plot(X, Y, color=BLUE, lw=3); axis(x, n, '$\\theta=\\omega_1 t$', x=(0, 590), y=(0, 1)); ymark(x, 0, '0'); x.set_ylim(-.62, 1.3); x.set_xlim(-6, 650)
    vdim(a, 575, 0, 1, '$V_d$'); vdim(b, 575, 0, 1, '$V_d$'); [x.plot([545, 582], [1, 1], color=GREY, lw=1) for x in (a, b)]
    def d(x, p, q, t): x.plot([p, p], [-.04, -.42], color=INK, lw=1.2); x.plot([q, q], [-.04, -.42], color=INK, lw=1.2); dim(x, p, q, -.32, ''); x.text((p + q) / 2, -.32, t, ha='center', va='center', bbox=dict(fc='white', ec='none', pad=2))
    d(a, 360, 540, '180°'); d(b, 180 - AL, 360 - AL, '180°'); link(a, 0, b, 1, 180 - AL); inward(a, 180 - AL, 180, -.32, 30); a.text(180 - AL / 2, -.17, '$\\alpha$', ha='center', va='center'); return f
@fig('EE464/square_off2')
def square_off2():
    t = np.linspace(0, 580, 58001); f, a = waves(1, 9.5, 5.4); X, Y = edges(t, sq(t, 0, 180) - sq(t, 180 - AL, 360 - AL)); a.plot(X, Y, color=BLUE, lw=3); axis(a, '$v_o$', '$\\theta=\\omega_1 t$', x=(0, 625), y=(-1.6, 1.3)); a.set_ylim(-2.15, 1.65); ymark(a, 0, '0'); w = 180 - AL
    def d(p, q, y, t, s): [a.plot([x, x], [s * 1.03, y + .08 * s], color=INK, lw=1.2) for x in (p, q)]; dim(a, p, q, y, t, above=s > 0)
    d(360, 360 + w, 1.2, '$(180-\\alpha)$°', 1); d(180, 180 + w, -1.2, '$(180-\\alpha)$°', -1); a.plot([360 + w / 2] * 2, [-.35, 1], color=GREY, lw=1.3, ls=(0, (4, 4))); a.plot([360 + w] * 2, [-.04, -.35], color=INK, lw=1.2); dim(a, 360 + w / 2, 360 + w, -.25, ''); a.text(360 + .75 * w, -.42, '$\\beta$', ha='center', va='center')
    inward(a, w, 180, .3, 28); a.text(w + AL / 2, .47, '$\\alpha$', ha='center', va='center'); vdim(a, 610, 0, 1, '$V_d$'); vdim(a, 610, -1, 0, '$-V_d$'); [a.plot([p, 618], [y, y], color=GREY, lw=1) for p, y in ((360 + w, 1), (580, -1))]
    a.text(470, -1.75, '$\\beta=\\dfrac{(180-\\alpha)^\\circ}{2}=\\left(90-\\dfrac{\\alpha}{2}\\right)^\\circ$', ha='center', va='center'); return f
@fig('EE464/square_off_harmonics')
def square_off_h():
    f, ax = plot(9.5, 5.6, '$\\alpha$ (degrees)', '$\\hat{V}_h\\,/\\,(4V_d/\\pi)$'); a = np.linspace(0, 180, 1801); r = np.radians(a); k = 80
    for h, c, n, x, y in ((1, BLUE, 'Fundamental', 92, .84), (3, RED, '3rd', 47, .235), (5, GREEN, '5th', 13, .23), (7, ORANGE, '7th', 7, .065)):
        v = np.abs(np.cos(h * r / 2)) / h; ax.plot(a[a <= k], v[a <= k], color=c); ax.plot(a[a >= k], v[a >= k], color=c, ls=(0, (4, 3))); ax.text(x, y, n, color=c, ha='center', va='center')
    q = a <= 80; v1 = 8 / np.pi ** 2 * np.cos(r[q] / 2) ** 2; ax.plot(a[q], np.sqrt((1 - a[q] / 180) / v1 - 1), color=INK); ax.text(52, .47, 'Total harmonic\ndistortion', ha='center', va='center'); ax.set_xlim(0, 184); ax.set_ylim(0, 1.05); ax.set_xticks([0, 30, 60, 90, 120, 150, 180]); return f

@fig('EE464/full_bridge_inverter')
def full_bridge():
    d = circuit(); y0, y1 = 0, 7; dclink(d, 0, y0, y1); xa, xb = 3.6, 9.4; leg(d, xa, y0, y1, 'A', 4.1); leg(d, xb, y0, y1, 'B', 2.9)
    ln(d, (0, y1), (xb + 1.5, y1)); ln(d, (0, y0), (xb + 1.5, y0)); r = .22; x = xa + 1.5
    for q in (xb, xb + 1.5): ln(d, (x, 4.1), (q - r, 4.1)); d += elm.Arc2(arrow=None, k=.9).at((q - r, 4.1)).to((q + r, 4.1)); x = q + r
    ln(d, (x, 4.1), (14.4, 4.1)); ln(d, (xb + 1.5, 2.9), (14.4, 2.9)); lab(d, (xa + .75, 4.45), '$A$'); lab(d, (xb + .75, 3.25), '$B$'); flow(d, (12.9, 4.6), (14.2, 4.6), '$i_o$'); flow(d, (.8, y1 + .4), (2.1, y1 + .4), '$i_d$')
    lab(d, (14.0, 3.82), '+', BLUE); lab(d, (14.0, 3.15), '\u2212', BLUE); lab(d, (14.4, 3.5), '$v_o=v_{Ao}-v_{Bo}$', BLUE, ha='left'); return d

@fig('EE464/inverter_RL')
def inv_rl():
    d = circuit(); X0, xl, xr, H, M = 0, 4.6, 11.4, 8, 4; src = elm.Battery().endpoints((X0, 0), (X0, H)); d += src; lab(d, (.55, M), '$V_{dc}$\n100 V', BLUE, ha='left')
    ln(d, (X0, H), (xr, H)); ln(d, (X0, 0), (xr, 0))
    for x, s, y, n, k, c in ((xl, -1, M, '1', 'D1', 'Cont12'), (xr, 1, M, '3', 'D3', 'Cont34'), (xl, -1, 0, '4', 'D4', 'Cont34'), (xr, 1, 0, '2', 'D2', 'Cont12')):
        t, b = y + 3.55, y + .45; ln(d, (x, t), (x, y + 4)); ln(d, (x, b), (x, y)); ln(d, (x, t), (x, y + 3.0)); ln(d, (x, y + 3.0), (x + s * .5, y + 2.1)); ln(d, (x, y + 2.05), (x, y + 1.9)); d += elm.Diode().endpoints((x, y + 1.9), (x, b)).scale(.8)
        q = x - s * 1.25; ln(d, (x, t), (q, t)); ln(d, (x, b), (q, b)); diode(d, q, b, t); lab(d, (q - s * .4, (t + b) / 2), k, ha='left' if s < 0 else 'right'); dot(d, (x, t), (x, b)); lab(d, (x + s * .45, y + 3.25), 'S' + n, ha='right' if s < 0 else 'left')
        arrow(d, (x + s * 1.6, y + 2.4), (x + s * .5, y + 2.4)); lab(d, (x + s * 1.7, y + 2.4), c, ha='right' if s < 0 else 'left')
    dot(d, (xl, 0), (xl, H), (xl, M), (xr, M)); ln(d, (xl, M), (xl + 1, M)); d += (R := elm.Resistor().endpoints((xl + 1, M), (xl + 3.2, M))); d += elm.Inductor2().endpoints((xl + 3.6, M), (xl + 5.8, M)); ln(d, (xl + 3.2, M), (xl + 3.6, M)); ln(d, (xl + 5.8, M), (xr, M))
    lab(d, (xl + 2.1, M + .6), '$R$'); lab(d, (xl + 2.1, M - .6), '10 $\\Omega$'); lab(d, (xl + 4.7, M + .6), '$L$'); lab(d, (xl + 4.7, M - .6), '20 mH'); lab(d, (xl - .25, M + .0), 'Out+', ha='right'); lab(d, (xr + .25, M), 'Out\u2212', ha='left'); d += elm.Ground().at((xl, 0))
    lab(d, (-3.6, H - .3), 'Parameters:\n$m_f=21$\n$m_a=0.8$\n$f=60$ Hz', ha='left', va='top'); return d

def rl(v, f=60, R=10, L=.02):
    """steady state current of an R-L load for one period of v (exact for piecewise constant voltage)"""
    n = len(v); a = np.exp(-R / L / f / n); i = np.zeros(n); x = 0
    for turn in range(2):
        y = x
        for k in range(n): i[k] = y; y = a * y + (1 - a) * v[k] / R
        if turn == 0: x = y / (1 - a ** n)
    return i
def rl_fig(v, i, iname, vname):
    t = (2 + np.arange(len(v)) / len(v)) / 60 * 1e3; f, ax = plot(10, 6, 'Time (ms)', ''); ax.axhline(0, color=INK, lw=1.2); x, y = edges(t, v); ax.plot(x, y, color=BLUE, lw=1.7, label=vname); ax.plot(t[::16], 10 * i[::16], color=RED, lw=3, label=iname); ax.set_xlim(t[0], 50); ax.set_xticks([35, 40, 45, 50]); ax.set_yticks([-100, -50, 0, 50, 100]); ax.set_ylim(-112, 112)
    ax.legend(loc='upper center', bbox_to_anchor=(.5, 1.12), ncol=2, frameon=False); return f
TT = TH[::4]
@fig('EE464/inverter_RL_bipolar')
def rlb1(): v = np.where(.9 * np.sin(TT) > tri(TT, 21), 100., -100.); return rl_fig(v, rl(v), '$10\\,i_o$ (A)', '$v_o$ (V), bipolar, $m_a=0.9,\\ m_f=21$')
@fig('EE464/inverter_RL_bipolar2')
def rlb2(): v = np.where(.9 * np.sin(TT) > tri(TT, 41), 100., -100.); return rl_fig(v, rl(v), '$10\\,i_o$ (A)', '$v_o$ (V), bipolar, $m_a=0.9,\\ m_f=41$')
@fig('EE464/inverter_RL_unipolar')
def rlu(): s = .9 * np.sin(TT); c = tri(TT, 10); v = 100. * ((s > c).astype(float) - (-s > c)); return rl_fig(v, rl(v), '$10\\,i_o$ (A)', '$v_o$ (V), unipolar, $m_a=0.9,\\ m_f=10$')

@fig('EE464/bipolar_sine')
def bipolar_sine():
    mf, ma = 15, .8; e = 2 * np.pi * 1.03; t = np.linspace(0, e, 60000); f, (a, b) = waves(2, 11, 3.4); f.subplots_adjust(hspace=.1); x, y = corners(mf, e); a.plot(x, y, color=GREY, lw=1.7); a.plot(t[::60], ma * np.sin(t[::60]), color=BLUE, lw=3); axis(a, '', '$t$', x=(0, e), y=(-1, 1)); a.set_ylim(-1.8, 1.5)
    note(a, VC, (1.72, .8), (1.95, 1.33), BLUE); note(a, VT, (2.55, .85), (2.95, 1.33), GREY); p = np.pi / mf; k = 8.5 * p; dim(a, k, k + 2 * p, -1.2, ''); [a.plot([q, q], [-1.02, -1.34], color=INK, lw=1.2) for q in (k, k + 2 * p)]; a.text(k + 2.4 * p, -1.4, r'$\dfrac{1}{f_s}$', ha='left', va='center')
    x, y = edges(t, np.where(ma * np.sin(t) > tri(t, mf), 1, -1)); b.plot(x, y, color=INK, lw=2); b.plot(t[::60], ma * np.sin(t[::60]), color=BLUE, lw=2.8, ls=(0, (5, 3))); axis(b, '$v_o$', '$t$', x=(0, e), y=(-1, 1)); b.set_ylim(-1.2, 1.5); ymark(a, 0, '0'); ymark(b, 0, '0')
    for q in cross(lambda u: ma * np.sin(u) - tri(u, mf), 5 * p, 7.5 * p)[1:]: link(a, 1.05, b, 1, q)
    note(b, '$v_{o1}$', (2.72, .8 * np.sin(2.72)), (4.7, 1.36), BLUE); X = e * 1.11; vdim(b, X, .02, 1, '$V_d$'); vdim(b, X, -1, -.02, '$-V_d$'); [b.plot([e, X * 1.012], [s, s], color=GREY, lw=1, clip_on=False) for s in (1, -1)]; [q.set_xlim(-.05, e * 1.14) for q in (a, b)]; return f
UM, UA = 12, .8
@fig('EE464/unipolar_sine')
def unipolar_sine():
    e = 2 * np.pi * 1.04; t = np.linspace(0, e, 60000); f, (a, b, c) = waves(3, 11, 2.9, ratios=[1.75, 1, 1]); f.subplots_adjust(hspace=.18); x, y = corners(UM, e); a.plot(x, y, color=GREY, lw=1.7); s = UA * np.sin(t); q = tri(t, UM)
    a.plot(t[::60], s[::60], color=RED, lw=3); a.plot(t[::60], -s[::60], color=BLUE, lw=3); axis(a, '', '$t$', x=(0, e), y=(-1, 1)); a.set_ylim(-2.15, 1.5); ymark(a, 0, '0'); note(a, VT, (.4, .98), (.62, 1.36), GREY); note(a, VC, (1.72, .8), (2.1, 1.36), RED); note(a, '$(-v_{\\mathrm{control}})$', (1.72, -.8), (2.75, -1.32), BLUE)
    for ax, z, n, col in ((b, s, '$v_{AN}$', RED), (c, -s, '$v_{BN}$', BLUE)): x, y = edges(t, (z > q).astype(float)); ax.plot(x, y, color=col, lw=2.2); axis(ax, n, '$t$', x=(0, e), y=(0, 1)); ymark(ax, 0, '0'); vdim(ax, e * 1.11, 0, 1, '$V_d$'); ax.plot([e, e * 1.12], [1, 1], color=GREY, lw=1, clip_on=False)
    A = cross(lambda u: UA * np.sin(u) - tri(u, UM), .02, 1); B = cross(lambda u: -UA * np.sin(u) - tri(u, UM), .02, 1)
    def iv(p, q, y, txt, col, tx): dim(a, p, q, y, '', col); [a.plot([z, z], [y - .08, (0 if z < .01 else tri(z, UM))], color=col, lw=1.2) for z in (p, q)]; a.annotate(txt, ((p + q) / 2, y - .03), (tx, -1.86), color=col, ha='center', va='center', arrowprops=dict(arrowstyle='-', color=col, lw=1))
    iv(0, B[0], -1.18, '$T_{B+}$ on:\n$(-v_{\\mathrm{control}})>v_{\\mathrm{tri}}$', BLUE, .35); iv(A[1], A[2], -1.18, '$T_{A+}$ on:\n$v_{\\mathrm{control}}>v_{\\mathrm{tri}}$', RED, 1.75); [z.set_xlim(-.05, e * 1.14) for z in (a, b, c)]; return f
@fig('EE464/unipolar_sine2')
def unipolar_sine2():
    e = 2 * np.pi * 1.0; t = np.linspace(0, e, 60000); f, b = waves(1, 12, 3.9); s = UA * np.sin(t); q = tri(t, UM); x, y = edges(t, (s > q).astype(float) - (-s > q)); b.plot(x, y, color=INK, lw=2); b.plot(t[::60], s[::60], color=BLUE, lw=2.8, ls=(0, (5, 3))); axis(b, '', '$t$', x=(0, e), y=(-1, 1)); ymark(b, 1, '$V_d$'); ymark(b, 0, '0'); ymark(b, -1, '$-V_d$'); note(b, '$v_{o1}$', (2.85, .8 * np.sin(2.85)), (3.6, .62), BLUE); b.annotate('$v_o\\ (=v_{AN}-v_{BN})$', (0, 1.27), (10, 0), textcoords='offset points', ha='left', va='center', annotation_clip=False); return f

from A12_lib import *

def buck(parasitic):
    P = '#1f7fbf'; d = circuit(); x0, x1, xs, xo, xr = 0, 2.4, 5.4, 10.4, 12.8
    I = lambda a, b: poly(d, a, b); top, sw = (11, 5.6) if parasitic else (8, 4)
    d.add(elm.BatteryCell().endpoints((x0, top), (x0, 0)).reverse()); T(d, x0 + .5, top / 2, '$V_{IN}$', 'left')
    def swt(ya, yb, n):                                   # ideal switch with its two contacts
        m = (ya + yb) / 2; poly(d, (xs, ya), (xs, m + .62)); poly(d, (xs, m - .62), (xs, yb)); dot(d, (xs, m + .5), (xs, m - .5), open=True); poly(d, (xs + .07, m + .42), (xs + .75, m - .42)); T(d, xs - .4, m, f'$SW_{n}$', 'right')
    poly(d, (x0, 0), (x1, 0)); poly(d, (x0, top), (x1, top)); dot(d, (x1, top), (x1, 0), (xs, sw), (xo, sw), (xo, 0))
    if not parasitic:
        poly(d, (x1, top), (xs, top)); poly(d, (x1, 0), (xr, 0)); two(d, 'C', (x1, top), (x1, 0), '$C_{IN}$', (.5, 0)); swt(top, sw, 'H'); swt(sw, 0, 'L'); dot(d, (xs, 0)); two(d, 'L', (xs, sw), (xo, sw), '$L$', (0, .55)); two(d, 'C', (xo, sw), (xo, 0), '$C_O$', (.5, 0))
    else:
        two(d, 'Z', (x1, top), (xs, top), '$R_{P1}$', (0, .55), P); two(d, 'L', (x1, 0), (xs, 0), '$L_{P3}$', (0, .55), P); poly(d, (xs, 0), (xr, 0)); dot(d, (xs, 0))
        two(d, 'C', (x1, top), (x1, 5), '$C_{IN}$', (.5, 0)); two(d, 'L', (x1, 5), (x1, 2), '$L_{P4}$', (.5, 0), P); poly(d, (x1, 2), (x1, 0))
        for (ya, yb), n, k in (((10.4, 7.6), 'H', 1), ((3.6, .8), 'L', 2)):
            swt(ya, yb, n); dot(d, (xs, ya), (xs, yb), (xs + 1.5, ya), (xs + 1.5, yb)); poly(d, (xs, ya), (xs + 2.7, ya)); poly(d, (xs, yb), (xs + 2.7, yb)); two(d, 'D', (xs + 1.5, yb), (xs + 1.5, ya), color=P); two(d, 'C', (xs + 2.7, ya), (xs + 2.7, yb), f'$C_{{P{k}}}$', (.45, 0), P)
        poly(d, (xs, top), (xs, 10.4)); two(d, 'L', (xs, 7.6), (xs, sw), '$L_{P1}$', (.45, 0), P); two(d, 'L', (xs, sw), (xs, 3.6), '$L_{P2}$', (.45, 0), P); poly(d, (xs, .8), (xs, 0))
        two(d, 'L', (xs, sw), (xo, sw), '$L$', (0, .55)); two(d, 'C', (xo, sw), (xo, 4), '$C_O$', (.45, 0)); two(d, 'Z', (xo, 4), (xo, 2.2), 'ESR', (.45, 0), P); two(d, 'L', (xo, 2.2), (xo, 0), 'ESL', (.45, 0), P)
    poly(d, (xo, sw), (xr, sw)); two(d, 'Z', (xr, sw), (xr, 0), '$R_L$', (.5, 0)); return S(d)
@fig('EE463/sync_buck')
def sync_buck(): return buck(False)
@fig('EE463/sync_buck2')
def sync_buck2(): return buck(True)

def ind(d, a, b, label, off):
    """inductor as a filled bar, as in the drawing of the module maker"""
    (x0, y0), (x1, y1) = a, b; m = np.array([(x0 + x1) / 2, (y0 + y1) / 2]); u = np.array([x1 - x0, y1 - y0]) / np.hypot(x1 - x0, y1 - y0); n = np.array([-u[1], u[0]]); l, w = .55, .17
    poly(d, a, b); area(d, [m - l * u - w * n, m + l * u - w * n, m + l * u + w * n, m - l * u + w * n], INK, z=3); T(d, m[0] + off[0], m[1] + off[1], label, 'left' if off[0] > 0 else 'right' if off[0] < 0 else 'center')
@fig('EE463/igbt_parasitic')
def igbt_par():
    d = circuit(); t, x1, x2, xs = 7, .8, 5.6, 10.6
    for y, n, m in ((t, '$L_{DC+}$', '$L_C$'), (0, '$L_{DC-}$', '$L_E$')):
        poly(d, (-1.1, y), (0, y), ls='--'); poly(d, (0, y), (x1, y)); s = .6 if y else -.6; ind(d, (x1, y), (x2, y), n, (0, s)); ind(d, (x2, y), (xs, y), m, (0, s)); dot(d, (x1, y), (x2, y), open=True)
    T(d, x2, t + .6, 'DC+'); T(d, x2, -.6, 'DC\u2212')
    ind(d, (x1, t), (x1, 4.9), '$L_{ESR}$', (-.4, 0)); two(d, 'Z', (x1, 4.9), (x1, 2.7), '$R_{ESR}$', (-.4, 0)); two(d, 'CP', (x1, 2.7), (x1, 0), '$C_{DC-link}$', (-.45, 0))
    ind(d, (x2, t), (x2, 4), '$L_{Snubber}$', (-.4, 0)); two(d, 'C', (x2, 4), (x2, 0), '$C_{Snubber}$', (-.45, 0))
    a = switch(d, (xs, 5.2), 'igbt', h=3.6); b = switch(d, (xs, 1.8), 'igbt', h=3.6); T(d, xs + 1.2, 5.2, 'TOP', 'left'); T(d, xs + 1.2, 1.8, 'BOT', 'left')
    dot(d, (xs, 3.5)); poly(d, (xs, 3.5), (14, 3.5)); dot(d, (14, 3.5), open=True); T(d, 14, 4.05, 'AC'); ind(d, (14, 3.5), (17, 3.5), 'Load', (0, .55)); poly(d, (17, 3.5), (18, 3.5), ls='--')
    blk(d, (8.15, 3.5), 1.7, 5.4, 'IGBT\ndriver'); 
    for g, y in ((a['g'], 5.2), (b['g'], 1.8)): poly(d, (9, g[1]), g); poly(d, (9, y - .95), (xs, y - .95)); dot(d, (xs, y - .95))
    dashed(d, 6.9, -1.2, 13, 8.1); T(d, 9.95, -1.65, 'IGBT module')
    for k, (s, n) in enumerate((('DC+, DC\u2212, AC', 'IGBT module terminals'), ('$L_C,\\ L_E$', 'IGBT module parasitic inductance'), ('$L_{DC+},\\ L_{DC-}$', 'Bus bar parasitic inductance'), ('$C_{Snubber}$', 'Snubber capacitor capacitance'), ('$L_{Snubber}$', 'Snubber capacitor series inductance'), ('$C_{DC-link}$', 'DC-link capacitor capacitance'), ('$L_{ESR},\\ R_{ESR}$', 'DC-link capacitor parasitics'))): T(d, (-1.6, 9.6)[k // 4], -3 - .85 * (k % 4), s, 'left'); T(d, (1.4, 12.6)[k // 4], -3 - .85 * (k % 4), n, 'left')
    return S(d)

@fig('EE463/rcd_snubber')
def rcd():
    d = circuit(); X = 4.2; two(d, 'V', (0, 0), (0, 9), '$V$', (-.75, 0)); poly(d, (0, 9), (X + 1.4, 9)); poly(d, (0, 0), (X, 0))
    two(d, 'L', (X, 9), (X, 6.2)); poly(d, (X + 1.4, 6.2), (X, 6.2)); two(d, 'D', (X + 1.4, 6.2), (X + 1.4, 9), '$D_f$', (.45, 0)); arrow(d, (X - .75, 8.2), (X - .75, 7), color=RED); T(d, X - 1.05, 7.6, '$I$', 'right', color=RED)
    s = switch(d, (X, 2.3), 'mosfet', h=2.6, diode=False); poly(d, (X, 6.2), s['t']); poly(d, s['b'], (X, 0)); poly(d, (X - 2, s['g'][1]), s['g']); T(d, X - 1.4, 2.65, '$Q$')
    c = BLUE; x, r = X + 1.7, X + 3.7; poly(d, (X, 5.3), (r, 5.3), color=c); two(d, 'D', (x, 5.3), (x, 2.9), '$D$', (.45, 0), c); two(d, 'R', (r, 5.3), (r, 2.9), '$R$', (.45, 0), c); poly(d, (r, 2.9), (x, 2.9), color=c); two(d, 'C', (x, 2.9), (x, 0), '$C$', (.5, 0), c); poly(d, (x, 0), (X, 0), color=c); dot(d, (X, 6.2), (X, 5.3), (X, 0)); dot(d, (x, 5.3), (x, 2.9), color=c); return S(d)

@fig('EE463/delta_wye_harmonics')
def dw():
    d = circuit(); A, B, C = (4, 5.2), (1.6, 1), (6.4, 1)
    poly(d, (0, 5.2), A); poly(d, (0, 1), B); poly(d, C, (6.4, 0), (0, 0)); I = lambda s: f"${s}\\,\\sin 3\\omega t$"
    for a, b in ((B, A), (A, C), (C, B)): two(d, 'L', a, b); u = np.subtract(b, a) / np.hypot(*np.subtract(b, a)); head(d, a, np.array(a) + 1.02 * u, .34, RED)
    for x, y, h in ((1.95, 3.4, 'right'), (6.05, 3.4, 'left'), (4, .45, 'center')): T(d, x, y, I("I'_3"), h, color=RED)
    dot(d, A, B, C); poly(d, (9.6, 6), (8.3, -1), color=GREY, lw=1.6)
    N, P, Q = (13, 2.8), (11.7, 5.2), (11.7, .4)
    two(d, 'L', N, P); two(d, 'L', N, Q); two(d, 'L', N, (15.2, 2.8)); dot(d, N); poly(d, P, (18.6, 5.2)); poly(d, (15.2, 2.8), (18.6, 2.8)); poly(d, Q, (18.6, .4)); poly(d, N, (10.4, 2.8), (10.4, -.8), (18.6, -.8))
    for y in (5.2, 2.8, .4): head(d, (15, y), (17, y), .34, RED); T(d, 16.8, y + .5, I('I_3'), color=RED)
    head(d, (18, -.8), (16.5, -.8), .34, RED); T(d, 16.8, -1.35, I('3I_3'), color=RED); T(d, 12.6, -1.35, 'Neutral', color=GREY); T(d, 3, -.6, 'Delta', color=GREY); return S(d)

@fig('EE463/single_phase_filter')
def spf():
    d = circuit(); xa, xb, t = 4.4, 6.8, 5
    two(d, 'AC', (0, 1), (0, 4), '$v_s$', (-.75, 0), ); poly(d, (0, 4), (0, 4.3), (1.9, 4.3), (1.9, 3.1), (xa, 3.1)); head(d, (2, 3.1), (3.4, 3.1), .34, RED); T(d, 3.1, 3.65, '$i_s$', color=RED)
    poly(d, (0, 1), (0, .7), (1.9, .7), (1.9, 1.9), (xa - .25, 1.9)); d.add(elm.Arc2(arrow=None, k=-.9).at((xa - .25, 1.9)).to((xa + .25, 1.9))); poly(d, (xa + .25, 1.9), (xb, 1.9))
    for x, m in ((xa, 3.1), (xb, 1.9)): two(d, 'D', (x, 0), (x, 2.1)); two(d, 'D', (x, 2.9), (x, t)); poly(d, (x, 2.1), (x, 2.9)); dot(d, (x, m), (x, t), (x, 0))
    T(d, xa - .45, 4.45, '$i_1$', 'right', color=RED); head(d, (xa, 4.4), (xa, 4.9), .34, RED)
    blk(d, (10.6, 2.5), 3, 6, 'Filter')
    for y in (t, 0): poly(d, (xa, y), (9.1, y)); poly(d, (12.1, y), (14.8, y)); dot(d, (8.4, y), (12.8, y), open=True)
    two(d, 'Z', (14.8, t), (14.8, 0), '$R$', (-.5, 0)); pm(d, (15.7, 4.2), (15.7, .8), '$v_L$'); return S(d)

def filt(kind):
    """filter circuit on the left, the three waveforms on the right. Continuous conduction for L and LC, ideal peak detector for C."""
    w = np.linspace(0, 2 * np.pi, 4001); src = np.abs(np.sin(w)); f = plt.figure(figsize=(11.5, 5.6)); a0 = f.add_axes([0, .2, .4, .6]); d = circuit()
    top = 2.8; dot(d, (0, 0), (0, top), open=True); xr = 4.6
    if 'L' in kind: two(d, 'L', (0, top), (2.7, top), '$L$', (0, .55))
    else: poly(d, (0, top), (2.7, top))
    if 'C' in kind: two(d, 'C', (2.7, top), (2.7, 0), '$C$', (-.5, 0)); dot(d, (2.7, 0), (2.7, top))
    poly(d, (2.7, top), (xr, top)); poly(d, (0, 0), (xr, 0)); two(d, 'Z', (xr, top), (xr, 0), '$R$', (.5, 0)); pm(d, (xr + 1.5, top - .3), (xr + 1.5, .3), '$v_L$'); panel(a0, d, (-.4, 7), (-.7, 3.9))
    if kind == 'C':
        q = 14; t2 = np.pi / 2 + np.arctan(1 / q); g = lambda x: np.sin(t2) * np.exp(-(x - t2) / q); from scipy.optimize import brentq; t1 = brentq(lambda x: g(x + np.pi) - np.sin(x), .5, 1.57); p = w % np.pi; on = (p >= t1) & (p <= t2); v = np.where(on, src, np.where(p > t2, g(p), g(p + np.pi))); i = np.where(on, np.sin(p) + q * np.cos(p), 0); i /= i.max()
    else:
        X, Y = (1.3, 0) if kind == 'L' else (1.3, .45); k = np.arange(1, 40); h = lambda j: 1 / (1 + 1j * j * Y); A = -4 / np.pi / (4 * k ** 2 - 1)   # |sin| = 2/pi + sum A cos 2kwt
        Z = 1j * 2 * k * X + h(2 * k); I = A / Z; V = I * h(2 * k); i = 2 / np.pi + np.real(np.exp(2j * np.outer(w, k)) @ I); v = 2 / np.pi + np.real(np.exp(2j * np.outer(w, k)) @ V)
    pos = np.where(w < np.pi, i, 0); ac = np.where(w < np.pi, i, -i); L = ((.70, .29, 1), (.40, .2, 1), (.04, .27, 1)); m = max(i.max(), 1)
    for (y, h_, _), data, nm in zip(L, ((src, v), (pos,), (ac,)), ('$v_L$', '$i_1$', '$i_s$')):
        ax = f.add_axes([.47, y, .5, h_]); ax.spines[:].set_visible(False); ax.set_xticks([]); ax.set_yticks([])
        if nm == '$v_L$': ax.plot(w, data[0], color=GREY, lw=1.6); ax.plot(w, data[1], color=BLUE, lw=3); axis(ax, nm, x=(0, 2 * np.pi), y=(0, 1.02), color=BLUE)
        else: ax.plot(w, data[0], color=RED); axis(ax, nm, x=(0, 2 * np.pi), y=((-m if nm == '$i_s$' else 0), m), color=RED)
        for x in ((t1, t2, t1 + np.pi, t2 + np.pi) if kind == 'C' else (np.pi, 2 * np.pi)): ax.axvline(x, color=GREY, lw=1.1, ls=(0, (4, 4)), zorder=0)
        xmarks(ax, {2 * np.pi: r'$2\pi$'} if nm == '$i_s$' else {np.pi: r'$\pi$', 2 * np.pi: r'$2\pi$'})
        if nm == '$i_s$': ax.annotate(r'$\pi$', (np.pi, 0), (-9, -4), textcoords='offset points', ha='center', va='top')
    return f
@fig('EE463/single_phase_filter_L')
def spfL(): return filt('L')
@fig('EE463/single_phase_filter_C')
def spfC(): return filt('C')
@fig('EE463/single_phase_filter_LC')
def spfLC(): return filt('LC')

def bode(xl, yl, w=9.6, h=5.2, ylabel='Gain (dB)'):
    f, ax = plot(w, h, 'Frequency (Hz)', ylabel); ax.set_xscale('log'); ax.set_xlim(*xl); ax.set_ylim(*yl); ax.grid(True, which='minor', color='#f3f3f3', lw=1); ax.set_yticks(range(yl[0], yl[1] + 1, 10 if yl[1] - yl[0] < 80 else 20)); ax.axhline(0, color=GREY, lw=1.2, zorder=1); return f, ax
dB = lambda h: 20 * np.log10(np.abs(h))
@fig('EE463/LC_filter_gain')
def gain():
    f, ax = bode((100, 1e5), (-40, 20), ylabel='Magnitude (dB)'); F = np.logspace(2, 5, 3000); u = F / 1000; H = lambda z: dB(1 / (1 - u ** 2 + 2j * z * u))
    for z, c, ls in ((.1, INK, '-'), (.707, BLUE, '--'), (1, RED, '-')): ax.plot(F, H(z), color=c, ls=ls)
    note(ax, r'$\zeta_3 = 0.1$', (1070, 13), (2300, 13)); note(ax, r'$\zeta_2 = 0.707$', (1000, -3), (4200, -4), BLUE); note(ax, r'$\zeta_1 = 1$', (700, -3.5), (350, -11), RED); ax.axvline(1000, color=GREY, lw=1.2, ls=(0, (4, 4)), zorder=1); ax.text(1040, -37.5, '$f_o$', color=GREY); note(ax, '\u221240 dB per decade', (7000, -33.8), (22000, -24)); return f
par = lambda a, b: a * b / (a + b)
F0 = 1780.
def filters(F):
    """normalised L = C = 1 at f0 = 1.78 kHz (same high-frequency gain as in the application note)"""
    s = 1j * F / F0; C = 1 / s; und = 1 / (1 + 2 * .092 * s + s * s)
    p = par(C, 1 + 1 / (4 * s)); pd = p / (p + s); z = par(s, 1 + s * 2 / 15); sd = C / (C + z)
    return und, pd, sd, s
@fig('EE463/parallel_damped_LC2')
def pdg():
    f, ax = bode((100, 1e4), (-40, 20)); F = np.logspace(2, 4, 3000); u, p, *_ = filters(F); ax.plot(F, dB(u), color=RED); ax.plot(F, dB(p), color=BLUE, ls='--')
    note(ax, 'Undamped filter', (1950, 13), (4000, 15), RED); note(ax, 'Parallel damped filter', (900, 2.4), (430, -10), BLUE); return f
@fig('EE463/multiple_filter2')
def mfg():
    from scipy.optimize import least_squares
    f, ax = bode((100, 1e6), (-80, 20)); F = np.logspace(2, 6, 5000); u, p, sd, s = filters(F)
    def two_stage(q, F):
        L1, C1, L2, C2, Rd = np.exp(q); s = 1j * F / F0; Z2 = par(L2 * s, Rd + L2 * s / 8); a = 1 / (C2 * s); m = par(1 / (C1 * s), Z2 + a); return m / (m + L1 * s) * a / (a + Z2)
    pt = np.array([[600, 2.5], [1100, 5.5], [1600, 4], [2400, -10], [3000, -20], [4700, -40], [10000, -67]]); q = least_squares(lambda q: dB(two_stage(q, pt[:, 0])) - pt[:, 1], np.log([.3, 1, 2, 1, 1]), bounds=(-4, 4)).x
    ax.plot(F, dB(u), color=RED); ax.plot(F, dB(sd), color=BLUE, ls='--'); ax.plot(F, dB(two_stage(q, F)), color=INK, ls='-.'); print('two-stage fit', np.exp(q).round(2), dB(two_stage(q, pt[:, 0])).round(1))
    note(ax, 'Undamped filter', (1950, 13), (9000, 14), RED); note(ax, 'Series damped filter', (60000, -42.5), (180000, -25), BLUE); note(ax, 'Two-stage filter', (5200, -45), (900, -45)); return f

def damped(kind):
    d = circuit(); t = 3.8; G = GREY
    def zbox(x0, y0, x1, y1, n, at): dashed(d, x0, y0, x1, y1, color=BLUE, lw=1.5); T(d, *at, n, color=BLUE)
    two(d, 'V', (0, 0), (0, t), '$V_1$', (.75, 0)); x = 0
    if kind == 'p':
        two(d, 'L', (0, t), (5, t), '$L$', (0, -.45)); zbox(1.6, t - .8, 3.4, t + .55, '$Z_1$', (2.5, t + .95)); a, b, e = 5, 7.8, 10.6
        two(d, 'C', (a, t), (a, 0), '$C$', (-.45, 0)); zbox(a - 1, 1.1, a + .55, 2.7, '$Z_2$', (a + .95, 1.9)); two(d, 'R', (b, t), (b, 1.7), '$R_d$', (.4, 0)); two(d, 'C', (b, 1.7), (b, 0), '$C_d$', (.45, 0)); zbox(b - .5, .3, b + 1.3, 3.5, '$Z_3$', (b + 1.6, 1.9)); D = [(a, t), (a, 0), (b, t), (b, 0)]; x = a
    elif kind == 's':
        a, b, c, e = 1.7, 6.1, 7.4, 10; poly(d, (0, t), (a, t)); two(d, 'L', (a, t), (b, t), '$L$', (0, -.45)); poly(d, (a, t), (a, t + 2.1)); two(d, 'R', (a, t + 2.1), (3.9, t + 2.1), '$R_d$', (0, .5)); two(d, 'L', (3.9, t + 2.1), (b, t + 2.1), '$L_d$', (0, .55)); poly(d, (b, t + 2.1), (b, t))
        zbox(2.9, t - .8, 4.9, t + .5, '$Z_1$', (3.9, t + .95)); zbox(2.1, t + 1.6, 5.7, t + 3, '$Z_3$', (3.9, t + 3.4)); two(d, 'C', (c, t), (c, 0), '$C$', (-.45, 0)); zbox(c - 1, 1.1, c + .55, 2.7, '$Z_2$', (c + .95, 1.9)); D = [(a, t), (b, t), (c, t), (c, 0)]; x = b
    else:
        a, m, b, c, e = 4.1, 4.7, 9.1, 10.4, 13; two(d, 'L', (0, t), (a, t), '$L_1$', (0, -.45)); zbox(1.1, t - .8, 3, t + .5, '$Z_{m1}$', (2.05, t + .95)); two(d, 'C', (a, t), (a, 0), '$C_1$', (-.5, 0)); zbox(a - 1.1, 1.1, a + .55, 2.7, '$Z_{m3}$', (a + 1.1, 1.9))
        poly(d, (a, t), (m, t)); two(d, 'L', (m, t), (b, t), '$L_2$', (0, -.45)); poly(d, (m, t), (m, t + 2)); two(d, 'R', (m, t + 2), (6.9, t + 2), '$R_d$', (0, .5)); two(d, 'L', (6.9, t + 2), (b, t + 2), '$L_d$', (0, .55)); poly(d, (b, t + 2), (b, t)); zbox(5.1, t - .8, 8.7, t + 2.9, '$Z_{m2}$', (6.9, t + 3.3))
        two(d, 'C', (c, t), (c, 0), '$C_2$', (-.5, 0)); zbox(c - 1.1, 1.1, c + .55, 2.7, '$Z_{m4}$', (c + 1.1, 1.9)); D = [(a, t), (a, 0), (m, t), (b, t), (c, t), (c, 0)]; x = b
    poly(d, (x, t), (e, t)); poly(d, (0, 0), (e, 0)); dot(d, *D); blk(d, (e + 1.5, t / 2), 3, 4.6, 'Switching\npower\nsupply'); return S(d)
@fig('EE463/parallel_damped_LC')
def pd_(): return damped('p')
@fig('EE463/series_damped_LC')
def sd_(): return damped('s')
@fig('EE463/multiple_filter')
def ms_(): return damped('m')

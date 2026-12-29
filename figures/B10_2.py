"""EE463/04 Single Phase Diode Rectifiers, second pass."""
from B10_lib import *
VM = 230 * 2 ** .5; wt = 100 * PI
def noax(a, x, y, yl, xl=r'$\omega t$', c=INK): bare(a); axis(a, yl, xl, x=x, y=y, color=c)
PIM = {PI: r'$\pi$', 2 * PI: r'$2\pi$'}

@fig('EE463/B10_ideal_rectifier')
def ideal_rectifier():
    th, i, v = cap_rect(100, 330e-6); I = odd(i); V = np.r_[v, v]; t = 2 * PI * (np.arange(len(I)) + 1) / len(I); q = quality(I); P = np.mean(V ** 2) / 100; Ii = P / 230 * 2 ** .5; print('real', q, 'ripple', np.ptp(v), 'ideal peak', Ii, 'peak', i.max())
    f, ax = plt.subplots(2, 2, figsize=(9.6, 6.8), sharey='row', gridspec_kw=dict(hspace=.3, wspace=.2)); t2 = np.r_[t, t + 2 * PI]; s = np.sin(t2)
    for k, (cur, vd, n, c) in enumerate(((Ii * s, 0 * t2 + V.mean(), 'Ideal', INK), (np.r_[I, I], np.r_[V, V], 'Bridge and capacitor', RED))):
        a, b = ax[:, k]; m = i.max(); a.plot(t2, s * m * .62, color=BLUE, lw=1.8, ls=(0, (5, 3))); a.plot(t2, cur, color=RED); noax(a, (0, 4 * PI), (-m, m), '$i_s$'); a.set_title(n, fontsize=20, fontweight='bold', color=c, pad=10); b.plot(t2, vd, color=BLUE); noax(b, (0, 4 * PI), (0, 330), '$v_d$'); a.text(3.2, m * .55, '$v_s$', color=BLUE)
    ax[0, 0].text(3 * PI, m * .95, 'THD = 0', ha='center', color=RED); ax[0, 1].text(3.45 * PI, m * .72, f"THD = {100 * q['thd']:.0f} %", ha='center', color=RED); return f

@fig('EE463/B10_half_wave_R')
def half_wave_r():
    t = np.linspace(0, 4 * PI, 8001); s = np.sin(t); f, (a, b, c) = plt.subplots(3, 1, figsize=(8, 7.8), sharex=True, gridspec_kw=dict(hspace=.2)); X = (0, 4 * PI)
    a.plot(t, s, color=BLUE, lw=1.7, ls=(0, (5, 4))); v = np.maximum(s, 0); a.plot(t, v, color=BLUE); shade(a, t, np.where(t < PI, v, 0), color=BLUE, alpha=.18); noax(a, X, (-1, 1), '$v_d$', c=BLUE); a.plot(X, [1 / PI] * 2, color=INK, lw=1.8, ls=(0, (6, 4))); a.text(1.47 * PI, .37, '$V_d = 0.45\\,V_s$', ha='center', va='bottom'); a.text(1.5 * PI, -.6, '$v_s$', color=BLUE, ha='center')
    b.plot(t, v, color=RED); noax(b, X, (0, 1), '$i$', c=RED); c.plot(t, np.minimum(s, 0), color=PURPLE); noax(c, X, (-1, .25), '$v_{diode}$', c=PURPLE); ymark(c, -1, '$-\\sqrt{2}V_s$', x1=1.5 * PI, color=PURPLE)
    for x in (a, b): [below(x, k * PI, ('$\\pi$', '$2\\pi$', '$3\\pi$')[k - 1]) for k in (1, 2, 3)]
    return f

def rl(R=10, Lx=40e-3):
    """half-wave rectifier with R-L load: current and extinction angle"""
    X = wt * Lx; Z = np.hypot(R, X); ph = np.arctan2(X, R); g = lambda x: VM / Z * (np.sin(x - ph) + np.sin(ph) * np.exp(-x * R / X)); lo, hi = PI, 2 * PI
    for _ in range(60): m = (lo + hi) / 2; lo, hi = (m, hi) if g(m) > 0 else (lo, m)
    return g, lo
@fig('EE463/B10_half_wave_RL')
def half_wave_rl():
    g, e = rl(); va = VM / (2 * PI) * (1 - np.cos(e)); print('t3 deg', np.degrees(e), 'Vd', va, 'R', VM / PI)
    t = np.linspace(0, 2.35 * PI, 9001); u = t % (2 * PI); on = u < e; s = VM * np.sin(t); v = np.where(on, s, 0); f, (a, b) = plt.subplots(2, 1, figsize=(8, 7), sharex=True, gridspec_kw=dict(hspace=.16, height_ratios=(1.7, 1))); X = (0, 2.35 * PI)
    a.plot(t, s, color=BLUE, lw=1.5, ls=(0, (5, 4))); a.plot(t, v, color=BLUE); shade(a, t, np.where((t < PI), v, 0), color=BLUE, alpha=.15); shade(a, t, np.where((t > PI) & (t < e), v, 0), color=RED, alpha=.35); noax(a, X, (-VM, VM), '$v_d$', c=BLUE); a.plot(X, [VM / PI] * 2, color=GREY, lw=1.8, ls=(0, (2, 3))); a.plot(X, [va] * 2, color=INK, lw=2, ls=(0, (6, 4)))
    a.text(1.62 * PI, VM / PI + 12, 'R load: 103.5 V', color=GREY, ha='center', va='bottom'); a.text(1.62 * PI, va - 14, f'R-L load: {va:.1f} V', ha='center', va='top'); a.annotate('negative part', (1.12 * PI, -.24 * VM), (.62 * PI, -.62 * VM), color=RED, ha='center', arrowprops=dict(arrowstyle='-', color=RED, lw=1.2))
    i = np.where(on, g(u), 0); b.plot(t, i, color=RED); noax(b, X, (0, i.max()), '$i$', c=RED); below(b, PI, r'$\pi$'); below(b, e, '$t_3$'); below(b, 2 * PI, r'$2\pi$'); [x.plot([e, e], [y0, y1], color=GREY, lw=1.1, ls=(0, (4, 4)), zorder=0) for x, y0, y1 in ((a, -VM, 0), (b, 0, i.max()))]; return f

@fig('EE463/B10_bridge_average')
def bridge_average():
    t = np.linspace(0, 2.6 * PI, 8001); s = np.abs(np.sin(t)); f, a = plt.subplots(figsize=(8, 5.6)); a.plot(t, s, color=BLUE); a.plot(t, np.sin(t), color=BLUE, lw=1.5, ls=(0, (5, 4))); shade(a, t, np.where(t < PI, s, 0), color=BLUE, alpha=.18); m = 2 / PI; noax(a, (0, 2.6 * PI), (-1, 1), '$v_d$', c=BLUE); a.plot([0, 2.6 * PI], [m, m], color=INK, lw=2, ls=(0, (6, 4))); ymark(a, m, '$V_d$'); ymark(a, 1, '$\\sqrt{2}V_s$', x1=PI / 2, color=BLUE); a.text(PI / 2, .28, 'area\n$2\\sqrt{2}V_s$', ha='center', va='center', color=BLUE, linespacing=1.3); below(a, PI, r'$\pi$'); a.annotate(r'$2\pi$', (2 * PI, 0), (0, -6), textcoords='offset points', ha='left', va='top'); a.text(1.72 * PI, -.88, '$v_s$', color=BLUE); return f

@fig('EE463/B10_fourier_square')
def fourier_square():
    """b_n of the square wave as an area: f(x) sin(nx)"""
    t = np.linspace(0, 2 * PI, 8001); sq = np.where(t < PI, 1., -1.); f, ax = plt.subplots(3, 1, figsize=(8, 8.2), sharex=True, gridspec_kw=dict(hspace=.24))
    for a, n in zip(ax, (1, 2, 3)):
        p = sq * np.sin(n * t); a.plot(t, sq, color=RED, lw=1.8, ls=(0, (5, 3))); a.plot(t, np.sin(n * t), color=GREY, lw=1.6); a.plot(t, p, color=PURPLE); noax(a, (0, 2 * PI), (-1, 1), '', '$x$'); shade(a, t, np.maximum(p, 0), color=GREEN, alpha=.3); shade(a, t, np.minimum(p, 0), color=RED, alpha=.25); b = np.trapezoid(p, t) / PI; print('b', n, b, 4 / PI / n)
        a.text(-.35, 0, f'$n = {n}$', ha='right', va='center', fontsize=20); a.text(2 * PI + .75, .42, {1: r'$b_1 = \dfrac{4}{\pi}I_d$', 2: '$b_2 = 0$', 3: r'$b_3 = \dfrac{4}{3\pi}I_d$'}[n], va='center', fontsize=20, color=PURPLE)
    return f

def sym(y, marks, w=5.6):
    f, a = plt.subplots(figsize=(w, 2.5)); bare(a); t = np.linspace(-1.12, 1.12, 9001); a.plot(t, y(t), color=BLUE); a.set_ylim(-1.3, 1.45); s = dict(arrowstyle='-|>', color=INK, lw=1.4, mutation_scale=15, shrinkA=0, shrinkB=0); a.annotate('', (1.24, 0), (-1.2, 0), arrowprops=s); a.annotate('', (0, 1.45), (0, -1.3), arrowprops=s); a.set_xlim(-1.25, 1.3); a.text(1.24, -.12, '$t$', va='top', ha='center')
    for x in marks: a.plot([x, x], [0, y(np.array([x]))[0]], color=RED, lw=1.6, ls=(0, (3, 2))); a.plot([x], y(np.array([x])), 'o', color=RED, ms=9)
    return f, a
@fig('EE463/B10_sym_even')
def sym_even(): f, a = sym(lambda t: 1 - 2 * np.abs(np.sin(PI * t)) ** 1.0, (-.36, .36)); return f
@fig('EE463/B10_sym_odd')
def sym_odd(): f, a = sym(lambda t: 2 * ((t + .5) % 1) - 1, (-.36, .36)); return f
def half(t): u = t % 1; h = u % .5 * 2; y = np.sin(PI * h) * np.exp(-2.2 * h) * 2.05; return np.where(u < .5, y, -y)
@fig('EE463/B10_sym_half')
def sym_half():
    f, a = sym(half, (.14, .64)); a.annotate('', (.64, 1.2), (.14, 1.2), arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=1.2, mutation_scale=12, shrinkA=0, shrinkB=0)); a.text(.7, 1.12, '$T/2$', va='center'); return f
@fig('EE463/B10_sym_quarter')
def sym_quarter(): f, a = sym(lambda t: np.where(np.abs((t + .5) % 1 - .5) < 1 / 6, 1., 0) - np.where(np.abs(t % 1 - .5) < 1 / 6, 1., 0), ()); return f

def Tx(d, xy, s, color=INK, ha='center'): T(d, xy, s, color, ha, fs=22)
def comm(state):
    """the two-diode circuit; parts without current are light grey. state 0: D2, 1: both, 2: D1"""
    d = circuit(); h = 4; m = 2; a = INK if state else LIGHT; b = INK if state < 2 else LIGHT; al = '#cfe6d0'
    if state: seg(d, SegC((5.1, h), .7, fill=al, color=al, lw=.5, zorder=-3))
    if state < 2: seg(d, SegC((6.9, m), .7, fill=al, color=al, lw=.5, zorder=-3))
    W(d, (0, 0), (0, h), (.6, h), color=a); W(d, (3.1, h), (4.3, h), color=a); d.add(elm.Diode().endpoints((4.1, h), (6.1, h)).color(a)); W(d, (6, h), (6.9, h), color=a); W(d, (6.9, h), (9.6, h), (9.6, 0), (6.9, 0)); W(d, (6.9, 0), (0, 0), color=a); d.add(elm.Diode().endpoints((6.9, 0), (6.9, h)).color(b))
    r = .23; k = np.linspace(PI, 0, 16); W(d, (.4, h), *[(.88 + (2 * i + 1) * r + r * np.cos(q), h + 1.25 * r * np.sin(q)) for i in range(4) for q in k], (3.2, h), color=a); ac(d, (0, m), color=a); isrc(d, (9.6, m)); dot(d, (6.9, 0), (6.9, h)); Tx(d, (-.75, m), '$v_s$', BLUE if state else LIGHT, 'right'); Tx(d, (5.1, h + 1.1), '$D_1$', a); Tx(d, (6.05, m), '$D_2$', b, 'right'); Tx(d, (10.35, m), '$I_d$', RED, 'left')
    if state: AR(d, (1.1, h - .55), (2.5, h - .55), color=RED); Tx(d, (1.8, h - 1.3), '$i_s$' if state == 1 else '$i_s = I_d$', RED)
    Tx(d, (1.8, h + .85), {0: '$i_s = 0$', 1: '$v_L = v_s$', 2: '$v_L = 0$'}[state], RED if not state else BLUE); Tx(d, (8.3, m + 1.05), {0: '$v_d = 0$', 1: '$v_d = 0$', 2: '$v_d = v_s$'}[state], BLUE); Tx(d, (4.8, -1), {0: '$v_s < 0$', 1: '$0 < \\omega t < u$', 2: '$u < \\omega t < \\pi$'}[state]); return d
@fig('EE463/B10_comm_0')
def comm0(): return comm(0)
@fig('EE463/B10_comm_1')
def comm1(): return comm(1)
@fig('EE463/B10_comm_2')
def comm2(): return comm(2)

XL = wt * 5e-3
def zoom(k):
    """enlarged commutation: k = 1 two diodes (0 to Id), k = 2 bridge (-Id to Id); 230 V, 5 mH, 20 A"""
    u = np.arccos(1 - k * XL * 20 / VM); print('u', np.degrees(u), 'ms', u / wt * 1e3); t = np.linspace(-.18, 1.25, 4001); s = np.sin(t); on = (t >= 0) & (t < u); i0 = 0 if k == 1 else -1; i = np.where(t < 0, i0, np.where(on, i0 + k * (1 - np.cos(t)) / (1 - np.cos(u)), 1))
    f, (a, b) = plt.subplots(2, 1, figsize=(8, 7 if k == 1 else 4.9), sharex=True, gridspec_kw=dict(hspace=.14, height_ratios=(1.25, 1))); X = (-.18, 1.25); a.plot(t, s, color=BLUE, lw=1.6, ls=(0, (5, 4))); a.plot(t, np.where(t < u, 0 if k == 1 else np.where(t < 0, -s, 0), s), color=BLUE); shade(a, t, np.where(on, s, 0), color=GREEN, alpha=.35); noax(a, X, (-.18, 1), ''); a.text(.98, .95, '$v_d$', color=BLUE, ha='right'); a.annotate('$A_u$', (u * .72, .5 * np.sin(u * .72)), (.1, .62), fontsize=22, color=GREEN, ha='center', arrowprops=dict(arrowstyle='-', color=GREEN, lw=1.3)); a.text(u + .06, .5 * np.sin(u), '$v_s$ lies across $L_s$', color=GREEN, va='center')
    b.plot(t, i, color=RED, lw=3); noax(b, X, (-1.05 if k == 2 else 0, 1.3), '$i_s$', c=RED); ymark(b, 1, '$I_d$', x1=u, color=RED); [q.plot([u, u], [0 if q is b else 0, 1 if q is b else np.sin(u)], color=GREY, lw=1.1, ls=(0, (4, 4)), zorder=0) for q in (a, b)]; below(b, u, '$u$'); [x.annotate('0', (0, 0), (-4, -5), textcoords='offset points', ha='right', va='top') for x in (a, b)]
    if k == 2: b.text(.34, -.97, '$-I_d$', color=RED, va='center')
    b.text(u + .06, .5, 'rises by $%sI_d$' % ('' if k == 1 else '2'), color=RED, va='center'); return f
@fig('EE463/B10_u_two_diodes')
def z1(): return zoom(1)
@fig('EE463/B10_u_bridge')
def z2(): return zoom(2)

@fig('EE463/B10_u_chart')
def u_chart():
    f, a = plot(8, 6.2, '$I_d$ (A)', '$u$ (degrees)'); I = np.linspace(0, 40, 400)
    for Lx, c in ((1, GREEN), (2, ORANGE), (5, RED)): u = np.degrees(np.arccos(1 - wt * Lx * 1e-3 * I / VM)); a.plot(I, u, color=c); a.text(40.6, u[-1], f'{Lx} mH', color=c, va='center')
    a.plot(20, np.degrees(np.arccos(1 - XL * 20 / VM)), 'o', color=RED, ms=10); a.annotate('20 A, 5 mH: 25.4°', (20, 25.4), (3, 33), color=RED, arrowprops=dict(arrowstyle='-', color=RED, lw=1.2)); a.set_xlim(0, 40); a.set_ylim(0, 40); a.set_title('$V_s$ = 230 V, 50 Hz', fontsize=17); return f

@fig('EE463/B10_lossless_R')
def lossless_r():
    """output side of the rectifier: DC source with a resistance that makes no heat"""
    d = circuit(); h = 5; cellv(d, (0, h), (0, 0), .6); T(d, (-.9, h / 2), '$0.45\\,V_s$', BLUE, 'right'); W(d, (0, h), (1, h)); d.add(elm.Resistor().endpoints((1, h), (5, h)).color(PURPLE)); T(d, (3, h + 1.15), r'$\dfrac{\omega L_s}{2\pi}$', PURPLE, fs=20); T(d, (3, h - .8), 'no heat', PURPLE, fs=16); W(d, (4.9, h), (9, h), (9, 0), (0, 0)); isrc(d, (9, h / 2)); T(d, (9.75, h / 2), '$I_d$', RED, 'left'); pol(d, (7, h / 2), 3.6, '$V_d$'); return d

@fig('EE463/B10_load_lines')
def load_lines():
    f, a = plot(8, 6.2, '$I_d$ (A)', '$V_d$ (V)'); I = np.array([0, 40])
    for V0, r, c, n in ((2 * VM / PI, 2 * XL / PI, RED, 'bridge'), (VM / PI, XL / 2 / PI, BLUE, 'two diodes')): V = V0 - r * I; a.plot(I, 0 * I + V0, color=c, lw=1.4, ls=(0, (5, 4))); a.plot(I, V, color=c); a.plot(20, V0 - 20 * r, 'o', color=c, ms=10); print(n, V0, V0 - 20 * r, r); a.annotate(f'{V0 - 20 * r:.0f} V' if n == 'bridge' else f'{V0 - 20 * r:.1f} V', (20, V0 - 20 * r), (0, -14), textcoords='offset points', ha='center', va='top', color=c); a.text(1, V0 + 4, n + ', $L_s = 0$', color=c, va='bottom')
    a.set_xlim(0, 40); a.set_ylim(0, 235); a.set_title('$V_s$ = 230 V, $L_s$ = 5 mH', fontsize=17); return f

@fig('EE463/B10_bridge_short')
def bridge_short():
    d = circuit(); bridge(d, right=8.8, on='0123'); W(d, (8.8, 7.2), (8.8, 0)); isrc(d, (8.8, 3.6)); T(d, (9.55, 3.6), '$I_d$', RED, 'left'); T(d, (7.0, 3.6), '$v_d = 0$', BLUE); return d

@fig('EE463/B10_vdc_curve')
def vdc_curve():
    """bridge with a stiff DC voltage behind L_s: average current against V_d, exact for both conduction modes"""
    x = np.linspace(0, 1, 401); y = np.zeros_like(x); lim = 1 / np.hypot(1, PI / 2)
    for k, e in enumerate(x):
        if e >= 1: continue
        t0 = np.arccos(PI * e / 2) if e < lim else np.arcsin(e); th = np.linspace(t0, t0 + PI, 8001); g = np.cos(t0) - np.cos(th) - e * (th - t0)
        if e >= lim: z = np.where((g < 0) & (th > PI - t0))[0]; g[z[0] if len(z) else len(g):] = 0
        y[k] = np.trapezoid(g, th) / PI * 2 ** .5                                      # in units of V_s / (w L_s)
    print('at Vd=0', y[0], 'boundary Vd/Vm', lim, 'I', np.interp(lim, x, y)); [print('Vd/Vm', e, 'I', np.interp(e, x, y)) for e in (.8, .87, .9, 2 / PI)]
    f, a = plot(8, 6.4, r'$I_{d}\,/\,\dfrac{V_s}{\omega L_s}$', r'$V_d\,/\,\sqrt{2}V_s$'); yb = np.interp(lim, x, y); a.plot(y, x, color=RED, lw=3); a.plot(yb, lim, 'o', color=INK, ms=9); a.axhspan(lim, 1.03, color=BLUE, alpha=.07, lw=0); a.text(.98, .93, 'current in pulses', ha='right', color=BLUE, fontsize=18); a.text(.98, .455, 'current never stops', ha='right', color=GREY, fontsize=18); a.plot(y[0], 0, 'o', color=RED, ms=12, clip_on=False, zorder=5); a.annotate('short circuit: 0.9', (y[0], 0), (.6, .13), color=RED, arrowprops=dict(arrowstyle='-', color=RED, lw=1.2), ha='center'); a.annotate('no load: peak of $v_s$', (0, 1), (.18, .83), color=RED, arrowprops=dict(arrowstyle='-', color=RED, lw=1.2)); a.set_xlim(0, 1); a.set_ylim(0, 1.03); return f

@fig('EE463/B10_cap_filter')
def cap_filter():
    """470 uF and 100 ohm with three line inductances"""
    f, (a, b) = plt.subplots(2, 1, figsize=(8.2, 7.4), sharex=True, gridspec_kw=dict(hspace=.14, height_ratios=(1.15, 1))); open_axes(a, b); g = np.linspace(0, 20, 2001); a.plot(g, VM * np.abs(np.sin(wt * g / 1e3)), color=GREY, lw=1.5, ls=(0, (5, 4)))
    for Lg, c in ((.2, RED), (1, ORANGE), (5, GREEN)):
        n = 8000 if Lg < .5 else 4000; th, i, v = cap_rect(100, 470e-6, Lg * 1e-3, n=n, cycles=120); q = quality(odd(i)); on = np.sum(i > 0) / n * 180; I = v.mean() / 100; print(Lg, 'Vd %.1f Id %.2f pp %.1f est %.1f peak %.1f width %.1f avg i %.2f' % (v.mean(), I, np.ptp(v), I / (100 * 470e-6), i.max(), on, i.mean()), {k: round(float(x), 3) for k, x in q.items()})
        t = np.r_[th, th + PI] / wt * 1e3; a.plot(t, np.r_[v, v], color=c); b.plot(t, np.r_[i, i], color=c, label=f'{Lg:g} mH')
    a.set_ylabel('$v_d$ (V)', color=BLUE); b.set_ylabel('$|i_s|$ (A)', color=RED); b.set_xlabel('Time (ms)'); a.set_ylim(0, 375); b.set_xlim(0, 20); b.set_xticks(range(0, 21, 5)); b.set_ylim(0, None); b.legend(frameon=False, loc='upper center', bbox_to_anchor=(.5, 1.05), title='line inductance'); a.text(10, 150, '$|v_s|$', color=GREY, ha='center'); return f

@fig('EE463/B10_pcc_voltage')
def pcc_voltage():
    """voltage at the PCC, L_s1 = L_s2 = 1 mH: capacitor load (15 A pulses) and constant load current"""
    L1 = L2 = 1e-3; f, ax = plt.subplots(2, 2, figsize=(14, 6.2), sharex=True, gridspec_kw=dict(hspace=.16, wspace=.16)); n = 4000; th, i, v = cap_rect(20, 2200e-6, L1 + L2, n=n); I = odd(i); dt = .01 / n; di = (np.roll(I, -1) - np.roll(I, 1)) / 2 / dt; vs = VM * np.sin(2 * PI * (np.arange(2 * n) + 1) / 2 / n); vp = vs - L1 * di
    Id = 40; X = wt * (L1 + L2); u = np.arccos(1 - 2 * X * Id / VM); w = 2 * PI * (np.arange(2 * n) + 1) / 2 / n; h = w % PI; s = np.sign(np.sin(w + 1e-9)); on = h < u; I2 = s * np.where(on, -Id + VM * (1 - np.cos(h)) / X, Id); vp2 = np.where(on, vs * L2 / (L1 + L2), vs)
    for k, (cur, vp_, name) in enumerate(((I, vp, 'Capacitor filter: flat top'), (I2, vp2, 'Constant load current: notches'))):
        q = quality(vp_); print(name, 'I peak', cur.max(), 'THDv', q['thd'], 'V peak', vp_.max(), 'u', np.degrees(u), 'Irms', np.mean(cur ** 2) ** .5); a, b = ax[:, k]; W2 = np.r_[w, w + 2 * PI] - .0; m = W2 < 3.2 * PI; a.plot(W2[m], np.r_[vs, vs][m], color=GREY, lw=1.6, ls=(0, (5, 4))); a.plot(W2[m], np.r_[vp_, vp_][m], color=BLUE); b.plot(W2[m], np.r_[cur, cur][m], color=RED); noax(a, (0, 3.2 * PI), (-VM, VM), '$v_{PCC}$', c=BLUE); noax(b, (0, 3.2 * PI), (-cur.max(), cur.max()), '$i_s$', c=RED); a.set_title(name, fontsize=20, fontweight='bold', pad=12); a.text(1.5 * PI, .45 * VM, f"THD {100 * q['thd']:.1f} %", color=BLUE, ha='center')
    return f

@fig('EE463/B10_neutral_cable')
def neutral_cable():
    """cross-section of two four-core cables; the colour is the loss in each conductor"""
    f, a = canvas(8.4, 5.2, (.4, 15.2), (0, 9.1)); from matplotlib.colors import LinearSegmentedColormap; cm = LinearSegmentedColormap.from_list('q', ['#e9e9e9', '#f6b26b', '#cf0a2c'])
    for x0, name, nI, q in ((3.4, 'Resistors', '0', 0), (10.6, 'Rectifiers', '17.3 A', 3)):
        D_ = np.array([.75, .5]); [a.add_patch(Circle((x0 + k * D_[0], 4.5 + k * D_[1]), 2.75, fc=STEEL_SIDE if k else '#f7f7f7', ec=INK, lw=1.6)) for k in (1, .66, .33, 0)]; a.add_patch(Circle((x0, 4.5), 2.75, fc='#f7f7f7', ec=INK, lw=1.8))
        for (dx, dy), n, I, z in (((-1.15, 1.15), 'a', '10 A', 1), ((1.15, 1.15), 'b', '10 A', 1), ((1.15, -1.15), 'c', '10 A', 1), ((-1.15, -1.15), 'n', nI, q)):
            a.add_patch(Circle((x0 + dx, 4.5 + dy), 1.06, fc=cm(z / 3), ec=INK, lw=1.6)); a.text(x0 + dx, 4.5 + dy, f'${n}$\n{I}', ha='center', va='center', fontsize=16, linespacing=1.15, color='white' if z == 3 else INK)
        a.text(x0, 8.4, name, ha='center', fontsize=20, fontweight='bold'); a.text(x0, .9, 'loss: $3\\,I^2R$' if not q else 'loss: $3\\,I^2R + 3\\,I^2R$', ha='center', fontsize=20, color=RED)
    return f

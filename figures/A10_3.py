"""EE463/04 single-phase diode rectifiers: waveforms, all computed."""
from A10_kit import *
PI = np.pi; GL = dict(color=GREY, lw=1.3, ls=(0, (5, 4)), zorder=0)
def guide(f, axs, x, lo=None, hi=None):
    """dashed line at time x through several axes, from height hi in the first to lo in the last"""
    from matplotlib.patches import ConnectionPatch
    f.add_artist(ConnectionPatch((x, hi if hi is not None else axs[0].get_ylim()[1]), (x, lo if lo is not None else axs[-1].get_ylim()[0]), 'data', 'data', axesA=axs[0], axesB=axs[-1], **{**GL, 'zorder': .5}))
def zero(*axs):
    for a in axs: ymark(a, 0, '0', a.get_xlim()[0] + .0)
def tag(ax, x, s, y=0, dx=0, **kw): ax.annotate(s, (x, y), (dx, -5), textcoords='offset points', ha='center', va='top', **kw)

@fig('EE463/one_diode_RL_waveform')
def rl_wave():
    q = .75; phi = np.arctan(q); t = np.linspace(0, 2.42 * PI, 6000); g = lambda x: (np.sin(x - phi) + np.sin(phi) * np.exp(-x / q)) * np.cos(phi); u = t % (2 * PI)      # v_R with peak source voltage 1
    x = np.linspace(2, 2 * PI, 200000); t3 = x[np.argmax(g(x) < 0)]; x = np.linspace(.5, t3, 200000); t1 = x[np.argmax(g(x))]; on = u < t3; vs = np.sin(t); vr = np.where(on, g(u), 0); vl = np.where(on, vs - vr, 0); vd = np.where(on, vs, 0)
    f, (a, b, c) = waves(3, 10.5, 2.8, ratios=[2.2, 1.25, 1.55]); f.subplots_adjust(hspace=.12); X = (0, 2.42 * PI)
    a.plot(t, vs, color=BLUE, lw=1.6); a.plot(t, vd, color=BLUE, lw=3.4); a.plot(t, vr, color=PURPLE); a.plot(t, .58 * vr, color=RED); axis(a, '', '$t$', x=X, y=(-1.35, 1.05))
    b.plot(t, vl, color=GREEN); m = t < 2 * PI; shade(b, t[m], np.clip(vl, 0, 9)[m], color=GREEN); shade(b, t[m], np.clip(vl, -9, 0)[m], color=RED); axis(b, '$v_L$', '$t$', x=X, y=(-.75, .6), color=GREEN)
    c.plot(t, np.where(on, 0, vs), color=ORANGE); axis(c, '', '$t$', x=X, y=(-1.75, .15))
    a.text(.72, .93, '$v_s,\\,v_d$', color=BLUE, ha='right'); a.text(2.95, .62, '$v_R$', color=PURPLE); a.text(1.45, .16, '$i$', color=RED); a.text(5.75, -.75, '$v_s$', color=BLUE); a.text(3.5, -.62, '$v_d$', color=BLUE, ha='right'); note(a, '$v_d$', (t3, -.27), (4.55, -.36), BLUE); note(a, '', (4.35, -.01), (4.5, -.24), BLUE)
    tag(a, t1, '$t_1$', dx=12); tag(a, PI, '$t_2$', dx=-11); a.annotate('$t_3$', (t3, 0), (13, 4), textcoords='offset points', ha='center', va='bottom'); tag(a, 0, '0', dx=10); tag(b, t1, '$t_1$', dx=11); dim(a, 0, 2 * PI, -1.3, r'$T = 1/f$')
    note(b, 'Area $A$', (1.0, .22), (.62, -.42)); note(b, 'Area $B$', (3.35, -.3), (2.45, -.6)); c.text(3.72, -.45, r'$v_{\mathrm{diode}}$', color=ORANGE, ha='right')
    dim(c, 0, t3, -1.68, 'diode conducts'); dim(c, t3, 2 * PI, -1.68, 'diode blocks'); zero(a, b, c)
    for x in (0, t3, 2 * PI): guide(f, (a, c), x, -1.72, 0)
    guide(f, (a, b), t1, 0, g(t1)); return f

def emf(E, phase=0):
    """series L with a constant voltage E: current starts at sin = E, ends when its volt-seconds are used up. Peak source voltage 1, omega L = 1"""
    b = np.arcsin(E); x = np.linspace(b, b + 2 * PI, 400001); i = np.cos(b) - np.cos(x) - E * (x - b); e = x[5 + np.argmax(i[5:] <= 0)]
    return b, PI - b, e, lambda q: np.where((q > b) & (q < e), np.cos(b) - np.cos(q) - E * (q - b), 0)

@fig('EE463/one_diode_Ea_waveform')
def ea_wave():
    E = .8; t1, t2, t3, g = emf(E); t = np.linspace(0, 3 * PI, 9000); u = t % (2 * PI); on = (u > t1) & (u < t3); vs = np.sin(t); vl = np.where(on, vs - E, 0)
    f, (a, b, c) = waves(3, 10.5, 2.7, ratios=[1.75, .8, 1.75]); f.subplots_adjust(hspace=.1); X = (0, 3.05 * PI)
    a.plot(t, vs, color=BLUE); a.plot([0, 2.9 * PI], [E, E], color=INK, lw=2.4); a.plot(t, 1.55 * g(u), color=RED); axis(a, '', '$t$', x=X, y=(-1.05, 1.05)); a.annotate('', (4.75, E), (4.75, 0), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.5, mutation_scale=16, shrinkA=0, shrinkB=0)); a.text(4.85, .4, '$E_d$', va='center'); a.text(.42, .48, '$v_s$', color=BLUE, ha='right'); a.text(1.62, .4, '$i$', color=RED); note(a, r'$\hat V_s$', (1.62, 1), (2.45, 1.12), BLUE)
    for x, s, dx in ((t1, '$t_1$', 11), (t2, '$t_2$', 11), (t3, '$t_3$', 11)): tag(a, x, s, dx=dx)
    b.plot(t, vl, color=GREEN); m = t < 2 * PI; shade(b, t[m], np.clip(vl, 0, 9)[m], color=GREEN); shade(b, t[m], np.clip(vl, -9, 0)[m], color=RED); axis(b, '', '$t$', x=X, y=(-.55, .4)); note(b, '$A$', (1.45, .1), (1.2, .42)); note(b, '$B$', (2.55, -.1), (2.95, .3)); b.text(2.33, -.42, '$v_L$', color=GREEN, ha='right')
    c.plot(t, np.where(on, 0, vs - E), color=ORANGE); axis(c, '', '$t$', x=X, y=(-1.85, .1)); c.text(3.25, -1.25, r'$v_{\mathrm{diode}}$', color=ORANGE, ha='right'); zero(a, b, c)
    ymark(c, -E, '$-E_d$', 0, .3); ymark(c, -1 - E, r'$-(\hat V_s + E_d)$', 0, 1.5 * PI)
    for x, h in ((t1, E), (t2, E), (t3, 0)): guide(f, (a, c), x, 0, h)
    return f

def spectrum(ax, hs, names):
    ax.set_xlim(.2, hs[-1] + 1.6); ax.set_ylim(-.02, 1.12); s = dict(arrowstyle='-|>', color=INK, lw=1.4, mutation_scale=15, shrinkA=0, shrinkB=0); ax.annotate('', (hs[-1] + 1.8, 0), (.2, 0), arrowprops=s, annotation_clip=False); ax.annotate('$h$', (hs[-1] + 1.8, 0), (4, -5), textcoords='offset points', va='top', annotation_clip=False)
    for h, n in zip(hs, names): ax.annotate('', (h, 1 / h), (h, 0), arrowprops=dict(arrowstyle='-|>', color=RED, lw=3, mutation_scale=16, shrinkA=0, shrinkB=0)); ax.annotate(n, (h, 1 / h), (0, 4), textcoords='offset points', ha='center', va='bottom', color=RED, fontsize=15); ax.annotate(str(h), (h, 0), (0, -6), textcoords='offset points', ha='center', va='top')
    ax.annotate('0', (.2, 0), (-6, 0), textcoords='offset points', ha='right', va='center'); ax.annotate(r'$\dfrac{I_{sh}}{I_{s1}}$', (.2, .6), (-8, 0), textcoords='offset points', ha='right', va='center')
def current_and_spectrum(sq, i1, hs, names, sname='$i_s$', lab=None):
    """square-like current with its fundamental and the source voltage; spectrum on the right"""
    f, (a, b) = plt.subplots(1, 2, figsize=(13.5, 5), gridspec_kw=dict(width_ratios=(1.35, 1), wspace=.24))
    for x in (a, b): x.spines[:].set_visible(False); x.set_xticks([]); x.set_yticks([])
    t = np.linspace(-.23 * PI, 2.2 * PI, 8001); a.plot(t, np.sin(t), color=BLUE); a.plot(t, sq(t), color=RED, lw=3); a.plot(t, i1 * np.sin(t), color=INK, lw=2, ls=(0, (5, 3)))
    s = dict(arrowstyle='-|>', color=INK, lw=1.4, mutation_scale=15, shrinkA=0, shrinkB=0); a.annotate('', (2.4 * PI, 0), (-.27 * PI, 0), arrowprops=s); a.set_xlim(-.27 * PI, 2.42 * PI); a.set_ylim(-1.05, 1.05); a.annotate(r'$\omega t$', (2.4 * PI, 0), (0, -6), textcoords='offset points', ha='center', va='top'); a.annotate('0', (-.27 * PI, 0), (-6, 0), textcoords='offset points', ha='right', va='center')
    spectrum(b, hs, names); return f, a
@fig('EE463/bridge_rectifier_is')
def is_wave():
    f, a = current_and_spectrum(lambda t: .42 * np.sign(np.sin(t)), .42 * 4 / PI, (1, 3, 5, 7, 9, 11, 13), ['1.0'] + [rf'$\dfrac{{1}}{{{h}}}$' for h in (3, 5, 7, 9, 11, 13)]); a.text(2.35, .82, '$v_s$', color=BLUE); a.text(3.28, .3, '$i_s$', color=RED); note(a, '$i_{s1}$', (2.6, .28), (1.75, .2)); a.text(.2, -.42, r'$\phi_1 = 0$'); return f

U = np.radians(27); CU = 1 - np.cos(U)
@fig('EE463/commutation_2_diode')
def comm2():
    t = np.linspace(-.25, 2 * PI + .75, 12000); u = t % (2 * PI); vs = np.sin(t); c1 = u < U; c2 = (u >= PI) & (u < PI + U); vd = np.where((u >= U) & (u < PI), vs, 0); vl = np.where(c1 | c2, vs, 0); i = np.select([c1, u < PI, c2], [(1 - np.cos(u)) / CU, 1, 1 - (1 + np.cos(u)) / CU], 0)
    f, (a, b, c) = waves(3, 10.5, 2.4, ratios=[2, 1.05, 1.05]); f.subplots_adjust(hspace=.12); X = (-.5, 2 * PI + .8)
    for ax, v, col, Y in ((a, vd, BLUE, (-1.05, 1.05)), (b, vl, GREEN, (-.55, .6)), (c, i, RED, (-.25, 1.05))): ax.plot(t, v, color=col, lw=3); flat(ax, X, Y)
    a.plot(t, vs, color=BLUE, lw=1.6, ls=(0, (5, 4))); a.text(2.35, .82, '$v_d$', color=BLUE); a.text(4.35, -.72, '$v_s$', color=BLUE); a.text(4.6, .1, '$v_d = 0$', color=BLUE, ha='center'); m = t < 1; shade(b, t[m], vl[m], color=GREEN, alpha=.35); note(b, 'Area $A_u$', (.32, .15), (-.55, .48), ha='center'); b.text(.62, .22, '$v_L$', color=GREEN); c.text(3.75, .6, '$i_s$', color=RED); ymark(c, 1, '$I_d$', -.5, U, RED)
    for ax in (a, b): tag(ax, 0, '0', dx=-7)
    tag(c, 0, '0', dx=-7); tag(c, U, '$u$', dx=3)
    tag(c, PI, r'$\pi$'); tag(c, PI + U, r'$\pi+u$', dx=10); tag(c, 2 * PI, r'$2\pi$')
    guide(f, (a, c), U, 0, np.sin(U)); guide(f, (a, c), PI, 0, 0); guide(f, (a, c), 0, 0, 0); return f
def flat(ax, X, Y, xl=r'$\omega t$'):
    """time axis with a 0 at its left end, no vertical axis"""
    dx = X[1] - X[0]; ax.set_xlim(X[0] - .01 * dx, X[1] + .07 * dx); ax.set_ylim(*Y); ax.annotate('', (X[1] + .05 * dx, 0), (X[0], 0), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.4, mutation_scale=15, shrinkA=0, shrinkB=0)); ax.annotate(xl, (X[1] + .05 * dx, 0), (4, -4), textcoords='offset points', ha='center', va='top'); ax.annotate('0', (X[0], 0), (-6, 0), textcoords='offset points', ha='right', va='center')

@fig('EE463/1ph_rectifier_commutation')
def comm1ph():
    t = np.linspace(-.35, 2 * PI + .75, 12000); u = t % PI; s = np.sign(np.sin(t)); vs = np.sin(t); on = u < U; vd = np.where(on, 0, np.abs(vs)); vl = np.where(on, vs, 0); i = s * np.where(on, -1 + 2 * (1 - np.cos(u)) / CU, 1)
    f, (a, b, c) = waves(3, 10.5, 2.6, ratios=[2, 1.05, 1.5]); f.subplots_adjust(hspace=.12); X = (-.5, 2 * PI + .8)
    for ax, v, col, Y in ((a, vd, BLUE, (-1.05, 1.1)), (b, vl, GREEN, (-.55, .6)), (c, i, RED, (-1.15, 1.3))): ax.plot(t, v, color=col, lw=3); flat(ax, X, Y)
    a.plot(t, vs, color=BLUE, lw=1.6, ls=(0, (5, 4))); m = (t >= 0) & (t < U); shade(a, t[m], vs[m], color=GREEN, alpha=.35); shade(b, t[m], vl[m], color=GREEN, alpha=.35); note(a, '$A_u$', (.36, .16), (.95, .28)); a.text(.02, .5, '$v_s$', color=BLUE, ha='right'); a.text(2.72, .62, '$v_d$', color=BLUE); a.text(4.2, -.72, '$v_s$', color=BLUE, ha='right'); note(b, '$A_u$', (.32, .15), (0, .5)); b.text(.62, .22, '$v_L$', color=GREEN); c.text(3.72, .45, '$i_s$', color=RED); ymark(c, 1, '$I_d$', -.5, U, RED); ymark(c, -1, '$-I_d$', -.5, None, RED)
    tag(a, 0, '0', dx=-7); tag(a, U, '$u$', dx=4); tag(c, PI, r'$\pi$', dx=-8); tag(c, PI + U, r'$\pi+u$', dx=24); tag(c, 2 * PI, r'$2\pi$', dx=-14)
    guide(f, (a, c), 0, -1, 0); guide(f, (a, c), U, 0, np.sin(U)); return f

@fig('EE463/rectifier_Vdc_voltage')
def vdc_wave():
    E = .87; b0, p0, e0, g = emf(E); t = np.linspace(-.6, 3 * PI + .6, 16000); u = t % PI; k = .36 / g(p0); on = (u > b0) & (u < e0) if e0 < PI else None; s = np.sign(np.sin(t)); id_ = k * g(u); vl = np.where(on, s * (np.abs(np.sin(t)) - E), 0)
    f, (a, b) = waves(2, 11, 3.4, ratios=[2, 1]); f.subplots_adjust(hspace=.12); X = (-.75, 3 * PI + .75); a.plot(t, np.abs(np.sin(t)), color=BLUE); a.plot(X, [E, E], color=INK, lw=2.4); a.plot(t, id_, color=RED); avg = np.trapezoid(k * g(np.linspace(0, PI, 20001)), dx=PI / 20000) / PI; a.plot(X, [avg, avg], color=RED, lw=1.8, ls=(0, (6, 4)))
    flat(a, X, (-.02, 1.05)); flat(b, X, (-.42, .42)); b.plot(t, vl, color=GREEN); q = (t > 0) & (t < PI); shade(b, t[q], np.clip(vl, 0, 9)[q], color=GREEN, alpha=.3); shade(b, t[q], np.clip(vl, -9, 0)[q], color=RED, alpha=.3)
    a.text(2.12, .93, '$|v_s|$', color=BLUE); a.text(3.35, E + .02, '$V_d$'); a.text(1.55, .27, '$i_d$', color=RED, ha='right'); a.annotate('', (3.72, avg), (3.72, 0), arrowprops=dict(arrowstyle='-|>', color=RED, lw=1.5, mutation_scale=14, shrinkA=0, shrinkB=0)); a.text(3.8, avg + .015, '$I_d$', color=RED, va='bottom')
    for x, n in ((0, '0'), (b0, r'$\theta_b$'), (p0, r'$\theta_p$'), (e0, r'$\theta_f$'), (PI, r'$\pi$'), (PI + b0, r'$\pi+\theta_b$')): tag(a, x, n)
    b.text((b0 + p0) / 2, .16, '$v_L$', color=GREEN, ha='center'); note(b, 'Area $A$', (1.5, .07), (1.25, -.3)); note(b, 'Area $B$', (e0 - .1, -.13), (3.5, -.3))
    for x, h in ((b0, E), (p0, E), (e0, 0)): guide(f, (a, b), x, 0, h)
    return f

def pulse(E=.80, R=.0, X=1., n=36000):
    """line current of a rectifier with R + jX in the line and a stiff dc voltage E; one period, steady state"""
    th = np.arange(n) * 2 * PI / n; d = th[1]; i = np.zeros(n); v = np.abs(np.sin(th)); c = 0.
    for m in range(n): c = max(0., c + d * (v[m] - E - R * c) / X) if (c > 0 or v[m] > E) else 0.; i[m] = c
    for m in range(n): c = max(0., c + d * (v[m] - E - R * c) / X) if (c > 0 or v[m] > E) else 0.; i[m] = c
    return th, i * np.sign(np.sin(th - .0)) * 1.
def harm(th, i, h): return 2 * np.mean(i * np.exp(-1j * h * th))
def rebuilt(th, c, h): return np.real(c * np.exp(1j * h * th))

@fig('EE463/current_distortion')
def distortion():
    th, i = pulse(.92, .1); c1, c3 = harm(th, i, 1), harm(th, i, 3); z = -np.angle(c1) - PI / 2; n = len(th)          # i_s1 crosses zero upwards at z
    t = np.linspace(-.9, 2 * PI + .6, 9000); per = lambda y: np.interp((t + z) % (2 * PI), th, y, period=2 * PI); k = 1 / np.max(i); s = per(i) * k; s1 = rebuilt(t + z, c1, 1) * k; s3 = rebuilt(t + z, c3, 3) * k
    f, ax = waves(1, 11, 6.2); flat(ax, (-1, 2 * PI + .65), (-1.08, 1.1)); ax.plot(t, s1, color=BLUE); ax.plot(t, s3, color=ORANGE, lw=2.2, ls=(0, (8, 3, 1.5, 3))); ax.plot(t, s - s1, color=GREEN, lw=2.2, ls=(0, (5, 3))); ax.plot(t, s, color=RED, lw=3.2)
    m = t[np.argmax(np.where((t > 0) & (t < PI), s, 0))]; ax.annotate('', (m - .95, 1), (m - .95, 0), arrowprops=dict(arrowstyle='-|>', color=RED, lw=1.5, mutation_scale=15, shrinkA=0, shrinkB=0)); ax.plot([m - 1, m - .1], [1, 1], color=RED, lw=1.2); ax.text(m - 1.02, .68, r'$I_{s,\mathrm{peak}}$', color=RED, ha='right', va='center')
    ax.text(m + .34, .74, '$i_s$', color=RED); ax.text(2.45, .36, '$i_{s1}$', color=BLUE); q = (t > PI) & (t < PI + 1); x3 = t[q][np.argmax(s3[q])]; ax.text(x3 - .1, s3[q].max() + .05, '$i_{s3}$', color=ORANGE, ha='center'); ax.text(m - .02, (s - s1).max() + .06, r'$i_{\mathrm{dis}}$', color=GREEN, ha='center', bbox=dict(fc='white', ec='none', pad=.5, alpha=.85)); return f

@fig('EE463/neutral_line_current')
def neutral():
    th, i = pulse(.83, .55, .8); t = np.linspace(-.3, 2 * PI + .75, 8000); per = lambda x: np.interp(x % (2 * PI), th, i, period=2 * PI); s = per(t) + per(t - 2 * PI / 3) + per(t + 2 * PI / 3)
    f, ax = waves(1, 10.5, 4.6); flat(ax, (-.45, 2 * PI + .8), (-1.08, 1.1)); ax.plot(t, np.sin(t), color=BLUE); ax.plot(t, .45 * s / s.max(), color=RED); ax.text(2.35, .8, '$v_a$', color=BLUE); ax.text(1.55, .5, '$i_n$', color=RED, ha='right')
    tag(ax, PI, r'$\pi$', dx=-10); tag(ax, 2 * PI, r'$2\pi$', dx=12); return f

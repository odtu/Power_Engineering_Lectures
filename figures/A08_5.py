"""EE462/05 ac to dc drives"""
from kit import *
from A08_h import *
from scipy.optimize import brentq
P = np.pi; D = np.pi / 180; wl = dict(lw=2.6); MX = dict(color=GREY, lw=1.2, ls=(0, (4, 3)), zorder=0)
def shift(ax, x0, x1, y, text, above=True, color=INK):
    ax.annotate('', (x1, y), (x0, y), arrowprops=dict(arrowstyle='<|-|>', color=color, lw=1.2, mutation_scale=12, shrinkA=0, shrinkB=0)); ax.annotate(text, ((x0 + x1) / 2, y), (0, 5 if above else -5), textcoords='offset points', ha='center', va='bottom' if above else 'top', color=color, bbox=dict(fc='white', ec='none', pad=1), zorder=4)
def vline(ax, x, y0, y1): ax.plot([x, x], [y0, y1], **MX)
def vd1(t, a): return np.where(((t - a) // P) % 2 == 0, np.sin(t), -np.sin(t))

@fig('EE462/A08_half_wave')
def half_wave():
    d = circuit(); vsrc(d, (0, 0), (0, 4)); txt(d, (-.95, 2), '$v_s$', BLUE); L(d, (0, 4), (1.2, 4)); two(d, elm.SCR(), (1.2, 4), (3.2, 4)); L(d, (3.2, 4), (4.6, 4), (4.6, 3.4)); zig(d, (4.6, 3.4), (4.6, .6)); L(d, (4.6, .6), (4.6, 0), (0, 0)); txt(d, (5.15, 2), '$R$', ha='left'); pm(d, (3.9, 3.3), (3.9, .7), '$v_o$'); arr(d, (3.4, 4.45), (4.5, 4.45), '$i_o$'); txt(d, (2.2, 3.05), '$T$')
    x0, w = 8, 1.05; t = np.linspace(0, 4 * P, 900); al = 60 * D
    for y, v, c, n in ((4.6, 1.1 * np.sin(t), BLUE, '$v_s$'), (0.3, np.where((t % (2 * P) > al) & (t % (2 * P) < P), 1.6 * np.sin(t), 0), RED, '$v_o,\\ i_o$')): curve(d, x0, y, t * w * .62, v, c, 3); arrow(d, (x0, y), (x0 + 8.9, y)); arrow(d, (x0, y - (1.2 if y > 3 else 0)), (x0, y + (1.7 if y > 3 else 2.1))); txt(d, (x0 - .2, y + 1.6), n, c, ha='right')
    y = 2.75; arrow(d, (x0, y), (x0 + 8.9, y)); txt(d, (x0 - .2, y + .3), 'Gate', GREEN, ha='right'); k = .62 * w
    for q in (0, 2 * P): curve(d, x0, y, [(q + al) * k, (q + al) * k, (q + al) * k + .25, (q + al) * k + .25], [0, .55, .55, 0], GREEN, 2.6); L(d, (x0 + (q + al) * k, 0.3), (x0 + (q + al) * k, 5.55), ls='--', color=GREY, lw=1.1)
    d.add(elm.Arrow(double=True).at((x0, 3.72)).to((x0 + al * k, 3.72)).linewidth(1.2)); txt(d, (x0 + al * k + .3, 3.72), '$\\alpha$', ha='left'); txt(d, (x0 + P * k, -.15), '$\\pi$'); txt(d, (x0 + 2 * P * k, -.15), '$2\\pi$'); txt(d, (x0 + 8.8, -.15), '$\\omega t$'); return d

@fig('EE462/single_phase_full_wave2')
def full_wave2():
    al = 40 * D; t = np.linspace(-.18, 2.42 * P, 5000); f, (a, b) = waves(2, 10.5, 3.2); vs = np.sin(t); a.plot(t, vs, color=BLUE, lw=1.6); a.plot(t, -vs, color=BLUE, lw=1.2, ls=(0, (2, 2))); a.plot(t[t >= 0], vd1(t, al)[t >= 0], color=RED, lw=3.4); s = np.linspace(0, al, 60); a.fill_between(s, -np.sin(s), np.sin(s), facecolor='none', edgecolor=GREY, hatch='////', lw=0)
    b.plot(t, vs, color=BLUE, lw=1.6); b.plot(t, np.where(((t - al) // P) % 2 == 0, .45, -.45), color=RED, lw=3.4)
    for x in (a, b): axis(x, '', x=(-.18, 2.42 * P), y=(-1.25 if x is a else -1.95, 1))
    a.text(1.95 * P - .4, -1.02, '$v_s$', color=BLUE); note(a, '$v_d$', (2.42, np.sin(2.42)), (2.95, 1.05), RED); a.annotate('', (P + al, .5), (3.02, .98), arrowprops=dict(arrowstyle='-', color=RED, lw=1.1)); note(a, r'$A_\alpha$', (.5, .1), (1.15, .32)); xmarks(a, {P: r'$\pi$'}); ymark(a, 0, '0', -.2); ymark(b, 0, '0', -.2); a.text(.05, 1.12, r'$\omega t=0$', ha='left', va='center')
    shift(a, 0, al, -.95, r'$\alpha$', above=False); shift(a, P, P + al, -.95, r'$\alpha$', above=False); vline(a, P, -.95, 0); vline(a, al, -1.25, 0); vline(a, P + al, -1.25, 0); b.text(1.9, .85 + .1, '$v_s$', color=BLUE); b.text(P + al + .1, .22, '$i_s$', color=RED); shift(b, 0, al, -.75, r'$\alpha$', above=False); vline(b, 0, -.75, 0)
    for x in (al, P + al, 2 * P + al): vline(b, x, -1.75, 1.2)
    for x0, x1, n in ((-.18, al, '3, 4'), (al, P + al, '1, 2'), (P + al, 2 * P + al, '3, 4')): b.annotate('', (x1, -1.6), (x0, -1.6), arrowprops=dict(arrowstyle='<|-|>' if x0 > 0 else '-|>', color=INK, lw=1.2, mutation_scale=12, shrinkA=0, shrinkB=0)); b.text((x0 + x1) / 2, -1.6, n, ha='center', va='center', bbox=dict(fc='white', ec='none', pad=2))
    return f

@fig('EE462/Vd_full_wave_rectifier')
def vd_curve():
    f, ax = plt.subplots(figsize=(10, 4.8)); ax.spines[:].set_visible(False); ax.set_xticks([]); ax.set_yticks([]); x = np.linspace(0, 180, 300); y = np.cos(x * D); ax.plot(x, y, color=BLUE, lw=3.4); m = x <= 90; shade(ax, x[m], y[m], color=BLUE, alpha=.1); shade(ax, x[~m], y[~m], color=RED, alpha=.1); axis(ax, '', r'$\alpha$', x=(0, 185), y=(-1, 1.15)); ax.text(5, 1.32, r'$V_d\,/\,V_{do}$', va='center'); [ymark(ax, k, n) for k, n in ((1, '1.0'), (0, '0'), (-1, '\u22121.0'))]
    xmarks(ax, {90: '90°', 180: '180°'}); ax.text(4, -.07, '0°', va='top'); ax.text(27, .38, 'Rectifier mode', ha='center', va='center', color=BLUE); ax.text(152, -.35, 'Inverter mode', ha='center', va='center', color=RED); return f

def bars(ax, hs, names, ylab, lim):
    for h in hs: ax.annotate('', (h, 1 / h if h > 1 else 1), (h, 0), arrowprops=dict(arrowstyle='-|>', color=RED, lw=3, mutation_scale=15 if h < 20 else 9, shrinkA=0, shrinkB=0)); ax.text(h, -.035, str(h), ha='center', va='top', fontsize=15)
    for h, n in names.items(): ax.text(h, 1 / h + .03, n, ha='center', va='bottom', fontsize=20 if 'frac' in n else 16)
    ax.annotate('', (lim, 0), (0, 0), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.4, mutation_scale=15)); ax.text(lim, -.035, '$h$', ha='center', va='top'); ax.set_xlim(-1, lim + .5); ax.set_ylim(-.12, 1.12); ax.text(.45, 1, '1.0', ha='right', va='center'); ax.text(-.6, .5, ylab, ha='center', va='center', fontsize=23)
@fig('EE462/single_phase_rectifier_harmonics')
def harmonics1():
    al = 36 * D; f, (a, b) = waves(2, 10.5, 3.1, sharex=False); t = np.linspace(-.2, 2.45 * P, 4000); a.plot(t, 1.3 * np.sin(t), color=BLUE); a.plot(t, np.where(((t - al) // P) % 2 == 0, .6, -.6), color=RED, lw=3); a.plot(t, .6 * 4 / P * np.sin(t - al), color=ORANGE, lw=2.2, ls=(0, (5, 3))); axis(a, '', x=(-.2, 2.45 * P), y=(-1.45, 1.3)); ymark(a, 0, '0', -.2); a.text(2.05, 1.28, '$v_s$', color=BLUE); a.text(3.3, .66, '$i_s$', color=RED); a.text(1.2, .68, '$i_{s1}$', color=ORANGE, ha='right')
    a.annotate('', (al + P / 2, .764), (al + P / 2, 0), arrowprops=dict(arrowstyle='-|>', color=ORANGE, lw=1.6, shrinkA=0, shrinkB=0)); a.text(al + P / 2 - .06, .1, r'$\sqrt{2}\,I_{s1}$', color=ORANGE, ha='right'); shift(a, 0, al, -.95, r'$\phi_1=\alpha$', above=False); vline(a, 0, -.95, 0); vline(a, al, -.95, 0); bars(b, range(1, 24, 2), {3: r'$\frac{1}{3}$', 5: r'$\frac{1}{5}$', 7: r'$\frac{1}{7}$', 9: r'$\frac{1}{9}$'}, r'$\frac{I_{sh}}{I_{s1}}$', 25); return f
@fig('EE462/3ph_thyristor_input_current')
def harmonics3():
    al = 45 * D; f, (a, b) = waves(2, 10.5, 3.3, sharex=False); t = np.linspace(-85 * D, 1.6 * P + 45 * D, 6000); v = lambda k: np.sin(t + P / 6 - k * 2 * P / 3)      # wt = 0 where v_an = v_cn
    for k, n in enumerate('abc'): a.plot(t, v(k), color=PHASE[k], lw=1.8)
    p = (t - al) % (2 * P); a.plot(t, np.where(p < 2 * P / 3, .5, np.where((p > P) & (p < 5 * P / 3), -.5, 0)), color=INK, lw=3.2); a.plot(t, .5 * 2 * np.sqrt(3) / P * np.sin(t + P / 6 - al), color=INK, lw=1.8, ls=(0, (5, 3))); axis(a, '', x=(t[0], t[-1]), y=(-1.75, 1)); ymark(a, 0, '0', t[0])
    for x, n, c in ((-62, '$v_{cn}$', BLUE), (62, '$v_{an}$', RED), (182, '$v_{bn}$', ORANGE), (302, '$v_{cn}$', BLUE)): a.text(x * D, 1.06, n, color=c, ha='center', va='bottom')
    a.text(150 * D, .55, '$i_a$', va='bottom'); a.text(38 * D, .3, '$i_{a1}$', ha='right', va='center', bbox=dict(fc='white', ec='none', pad=.5)); shift(a, -30 * D, 15 * D, -1.12, r'$\phi_1=\alpha$', above=False); vline(a, -30 * D, -1.12, 0); vline(a, 15 * D, -1.12, 0); shift(a, 0, al, -1.55, r'$\alpha$', above=False); vline(a, 0, -1.7, .5); vline(a, al, -1.6, 0); a.text(-.04, -1.78, r'$\omega t=0$', ha='right', va='center')
    bars(b, (1, 5, 7, 11, 13, 17, 19, 23, 25), {5: '0.2', 7: r'$\frac{1}{7}$', 11: r'$\frac{1}{11}$', 13: r'$\frac{1}{13}$'}, r'$\frac{I_{sh}}{I_{s1}}$', 27); return f

def bridge(d, x=0, Ls=False):
    """single-phase thyristor bridge, input from the left"""
    for q in (x, x + 2.4):
        for y in (0, 3.4): two(d, elm.SCR(), (q, y), (q, y + 2.8)); 
        L(d, (q, 2.8), (q, 3.4)); dot(d, (q, 6.2), (q, 0)) if q > x else None
    y1, y2 = 3.6, 2.5; hop(d, (x - 3.4, y2), (x + 2.4, y2), (x,)); dot(d, (x, y1), (x + 2.4, y2)); vsrc(d, (x - 3.4, y2 - 1.2 + .0), (x - 3.4, y1)) if False else None
@fig('EE462/single_phase_full_wave_Ls')
def full_wave_ls():
    d = circuit(); core(d); L(d, (0, 6.4), (6.6, 6.4)); L(d, (0, 0), (6.6, 0)); L(d, (6.6, 6.4), (6.6, 4)); d.add(source_i((6.6, 6.4), (6.6, 0))); txt(d, (7.5, 3.2), '$I_d$', RED, ha='left'); pm(d, (4.6, 5.8), (4.6, .6), '$v_d$'); return d
def core(d, w=2.4):
    T = 6.4; L(d, (0, T), (w, T)); L(d, (0, 0), (w, 0)); y1, y2 = 4.0, 2.2
    for q in (0, w): two(d, elm.SCR(), (q, 0), (q, 2.0)); L(d, (q, 2.0), (q, 4.3)); two(d, elm.SCR(), (q, 4.3), (q, T))
    dot(d, (0, y1), (w, y2), (w, T), (w, 0)); L(d, (-4.6, y1), (-3.6, y1)); ind(d, (-3.6, y1), (-1.8, y1)); L(d, (-1.8, y1), (0, y1)); vsrc(d, (-4.6, 1.6), (-4.6, y1 - .4)) if False else None
    L(d, (-4.6, y1), (-4.6, 3.7)); vsrc(d, (-4.6, .9), (-4.6, 3.7)); L(d, (-4.6, .9), (-1.6, .9), (-1.6, y2)); hop(d, (-1.6, y2), (w, y2), (0,)); txt(d, (-5.6, 2.3), '$v_s$', BLUE); txt(d, (-5.1, 3.3), '+', BLUE); txt(d, (-5.1, 1.3), '\u2212', BLUE); txt(d, (-2.7, 3.55), '$L_s$'); arr(d, (-1.5, 3.55), (-.5, 3.55), '$i_s$', off=(0, -.4)); txt(d, (-2.7, 4.75), '$v_{L_s}$', BLUE); txt(d, (-3.6, 4.5), '+', BLUE); txt(d, (-1.8, 4.5), '\u2212', BLUE)
@fig('EE462/single_phase_thyristor_drive')
def thyr_drive():
    d = circuit(); core(d); L(d, (2.4, 6.4), (3.4, 6.4)); ind(d, (3.4, 6.4), (5.6, 6.4)); L(d, (5.6, 6.4), (6.4, 6.4), (6.4, 5.6)); zig(d, (6.4, 5.6), (6.4, 3.4)); L(d, (6.4, 3.4), (6.4, 2.6)); two(d, elm.SourceV(), (6.4, .4), (6.4, 2.6)); L(d, (6.4, .4), (6.4, 0), (0, 0)); txt(d, (4.5, 7.1), '$L_d$'); txt(d, (6.95, 4.5), '$r_d\\approx 0$', ha='left'); txt(d, (7.2, 1.5), '$E_d$', ha='left', color=BLUE); pm(d, (3.9, 5.7), (3.9, .6), '$v_d$'); return d

def comm(ax, al, u, i=.45):
    t = np.linspace(-.25, 2.42 * P, 9000); p = (t - al) % P; s = np.where(((t - al) // P) % 2 == 0, 1, -1); g = (np.cos(al) - np.cos(al + np.minimum(p, u))) / (np.cos(al) - np.cos(al + u)); return t, np.where(p < u, 0, s * np.sin(t)), s * i * (2 * g - 1), p
@fig('EE462/single_phase_rectifier_commutation')
def commutation1():
    al, u = 40 * D, 9 * D; f, (a, b) = waves(2, 10.5, 3.0); t, vd, cur, p = comm(None, al, u, .5); a.plot(t, np.sin(t), color=BLUE, lw=1.8); a.plot(t, cur, color=RED, lw=3); a.plot(t, .5 * 4 / P * np.sin(t - al - u / 2), color=ORANGE, lw=2, ls=(0, (5, 3))); b.plot(t, np.sin(t), color=BLUE, lw=1.6); b.plot(t, -np.sin(t), color=BLUE, lw=1, ls=(0, (2, 2))); b.plot(t, vd, color=INK, lw=3.2); s = np.linspace(al, al + u, 30); b.fill_between(s, 0, np.sin(s), color=GREEN, alpha=.45, lw=0)
    for x in (a, b): axis(x, '', x=(t[0], t[-1]), y=(-1.3, 1)); ymark(x, 0, '0', t[0])
    a.text(2.2, .88, '$v_s$', color=BLUE); a.text(3.35, .56, '$i_s$', color=RED); a.text(1.95, .7, '$i_{s1}$', color=ORANGE, ha='right'); shift(a, 0, al + u / 2, -.85, r'$\phi_1\approx\alpha+\frac{1}{2}u$', above=False); vline(a, 0, -.85, 0); vline(a, al + u / 2, -.85, 0); b.text(2.2, .88, '$v_d$'); b.text(5.4, -.95, '$v_s$', color=BLUE); note(b, '$A_u$', (al + u * .4, .35), (.22, .72), GREEN); shift(b, 0, al, -.95, r'$\alpha$', above=False); vline(b, 0, -.95, 0); vline(b, al, -1.15, 0); vline(b, al + u, -1.15, 0); b.annotate('', (al + u, -.95), (al + u + .3, -.95), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.2, shrinkB=0)); b.text(al + u / 2, -1.05, '$u$', ha='center', va='top'); return f

def drive1(al, Ls, Ld, i0=None, gap=None):
    """bridge with source inductance feeding L_d and E_d (peak of v_s = 1). Continuous: smallest current i0; discontinuous: gap in radians. Returns theta, v_d, i_d over one half period after firing, and E_d"""
    n = 6000; th = al + np.linspace(0, P, n); h = th[1] - th[0]
    if gap:
        E = brentq(lambda e: np.sum(np.sin(th[th < al + P - gap]) - e), 0, 1); i = np.zeros(n); v = np.full(n, E); k = th < al + P - gap; i[k] = np.cumsum(np.sin(th[k]) - E) * h / (Ls + Ld); v[k] = E + Ld * (np.sin(th[k]) - E) / (Ls + Ld); return th, v, np.maximum(i, 0), E
    def run(E):
        i, s, v = np.zeros(n), -i0, np.zeros(n); x = i0; busy = True
        for k in range(n):
            if busy: s += np.sin(th[k]) / Ls * h; x -= E / Ld * h; busy = s < x; v[k] = 0
            else: dx = (np.sin(th[k]) - E) / (Ls + Ld); x += dx * h; v[k] = E + Ld * dx
            i[k] = x
        return i, v
    E = brentq(lambda e: run(e)[0][-1] - i0, .05, .9, xtol=1e-5); i, v = run(E); return th, v, i, E
def show_drive(al, cont):
    th, v, i, E = drive1(al, .08, .75, i0=.3) if cont else drive1(al, .08, .75, gap=13 * D); t = np.linspace(-.45, 2.4 * P, 9000); p = (t - al) % P + al; V, I = np.interp(p, th, v), np.interp(p, th, i); f, a = waves(1, 13, 4.6)
    a.plot(t, np.sin(t), color=BLUE, lw=1.8); a.plot(t, 0 * t + E, color=INK, lw=1.8, ls=(0, (5, 3))); a.plot(t, V, color=RED, lw=3); q = .75 if cont else .8; a.plot(t, q * I, color=GREEN, lw=3); axis(a, '', x=(t[0], t[-1]), y=(-1.25, 1)); ymark(a, 0, '0', t[0]); a.text(2.05, .97, '$v_s$', color=BLUE); a.text(P + al + .55, 1.02, '$v_d$', color=RED, ha='center', va='bottom'); a.text(-.4, E + .03, '$E_d$', va='bottom'); a.text(1.9 if cont else 1.75, q * np.interp(1.9, t, I) + (-.12 if cont else .05), '$i_d$', color=GREEN, va='center' if cont else 'bottom'); return a, th, v, i, E
@fig('EE462/single_phase_thyristor_drive_cont')
def drive_cont():
    al = 45 * D; a, th, v, i, E = show_drive(al, True); u = th[np.argmax(v > .01)] - al; shift(a, 0, al, -.88, r'$\alpha$', above=False); vline(a, 0, -.95, 0); vline(a, al, -1.1, 0); vline(a, al + u, -1.1, .3); a.annotate('', (al + u, -.88), (al + u + .3, -.88), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.2, shrinkB=0)); a.text(al + u / 2, -1.02, '$u$', ha='center', va='top'); return a.figure
@fig('EE462/single_phase_thyristor_drive_discont')
def drive_discont():
    al = 55 * D; g = 13 * D; a, th, v, i, E = show_drive(al, False); shift(a, 0, al, -1.15, r'$\alpha$', above=False); vline(a, 0, -1.2, 0); vline(a, al, -1.2, E); vline(a, al - g, -.95, 0); s = dict(arrowstyle='-|>', color=INK, lw=1.2, shrinkB=0); a.annotate('', (al - g, -.85), (al - g - .3, -.85), arrowprops=s); a.annotate('', (al, -.85), (al + .3, -.85), arrowprops=s); a.text(al + .36, -.85, 'Period of\ndiscontinuity', va='center'); return a.figure

# ---------- three-phase bridge ----------
def src3(d, x, Y, names=True, xe=0):
    L(d, (x, Y[0]), (x, Y[2])); dot(d, (x, Y[1]), open=True); txt(d, (x - .3, Y[1]), '$n$', ha='right')
    for k, y in enumerate(Y): vsrc(d, (x + (.07 if k == 1 else 0), y), (x + 2, y), color=PHASE[k])
@fig('EE462/3ph_thyristor_rectifier')
def rect3():
    d = circuit(); T = 8; Y = (5.4, 4, 2.6); X = (4.6, 6.4, 8.2); src3(d, -.6, Y)
    for k, (x, y, a, b) in enumerate(zip(X, Y, (1, 3, 5), (4, 6, 2))): scr(d, (x, 0), (x, 2), f'$T_{b}$'); L(d, (x, 2), (x, 6)); scr(d, (x, 6), (x, T), f'$T_{a}$'); dot(d, (x, y)); L(d, (1.4, y), (1.9, y), color=PHASE[k]); dot(d, (1.97, y), open=True, color=PHASE[k]); hop(d, (2.04, y), (x, y), X[:k], color=PHASE[k]); txt(d, (1.97, y + .4), f'${"abc"[k]}$', PHASE[k]); arr(d, (2.6, y + .3), (3.7, y + .3), f'$i_{"abc"[k]}$', PHASE[k])
    L(d, (X[0], T), (11, T), (11, 6)); L(d, (X[0], 0), (11, 0)); dot(d, (X[1], T), (X[1], 0), open=True); dot(d, (X[2], T), (X[2], 0)); txt(d, (X[1], T + .5), '$P$'); txt(d, (X[1], -.5), '$N$'); d.add(source_i((11, T), (11, 0))); txt(d, (11.9, 4), '$I_d$', RED, ha='left'); pm(d, (9.7, 7.3), (9.7, .7), '$v_d$'); return d
@fig('EE462/3ph_thyristor_rectifier_simplified', 'EE463/3ph_thyristor_rectifier_simplified')
def rect3s():
    d = circuit(); Y = (6.2, 5, 3.8); X = (3, 3.9, 4.8); src3(d, -1.6, Y); top = (9.8, 8.4, 7.0); bot = (3.0, 1.6, .2); xl, xr = 5.6, 7.6
    for k, (x, y, a, b) in enumerate(zip(X, Y, (1, 3, 5), (4, 6, 2))):
        c = PHASE[k]; L(d, (.4, y), (x - .07, y), color=c) if k == 0 else hop(d, (.4, y), (x - .07, y), X[:k], color=c); dot(d, (x, y), open=True, color=c); L(d, (x, y + .07), (x, top[k]), color=c); hop(d, (x, top[k]), (xl, top[k]), (), color=c); L(d, (x, y - .07), (x, bot[k]), color=c); hop(d, (x, bot[k]), (xl, bot[k]), X[k + 1:], color=c); txt(d, (x + .3, y - .3 if k else y + .35), f'${"abc"[k]}$', c); arr(d, (1.0, y + .3), (2.1, y + .3), f'$i_{"abc"[k]}$', c); scr(d, (xl, top[k]), (xr, top[k]), f'$T_{a}$'); scr(d, (xr, bot[k]), (xl, bot[k]), f'$T_{b}$')
    L(d, (xr, top[0]), (xr, top[2])); L(d, (xr, bot[0]), (xr, bot[2])); dot(d, (xr, top[1]), (xr, bot[1]), open=True); txt(d, (xr + .35, top[1] + .4), '$P$'); txt(d, (xr + .35, bot[1] - .4), '$N$'); L(d, (xr + .07, top[1]), (10.2, top[1])); L(d, (xr + .07, bot[1]), (10.2, bot[1])); d.add(source_i((10.2, top[1]), (10.2, bot[1]))); txt(d, (11.1, 5), '$I_d$', RED, ha='left'); pm(d, (8.8, 7.7), (8.8, 2.3), '$v_d$'); return d
@fig('EE462/3ph_thyristor_motor_drive')
def drive3():
    d = circuit(); T = 8; Y = (5.4, 4, 2.6); X = (5.8, 7.6, 9.4); src3(d, -.6, Y)
    for k, (x, y) in enumerate(zip(X, Y)): two(d, elm.SCR(), (x, 0), (x, 2)); L(d, (x, 2), (x, 6)); two(d, elm.SCR(), (x, 6), (x, T)); dot(d, (x, y)); L(d, (1.4, y), (1.9, y), color=PHASE[k]); dot(d, (1.97, y), open=True, color=PHASE[k]); L(d, (2.04, y), (2.8, y), color=PHASE[k]); ind(d, (2.8, y), (4.6, y), PHASE[k]); hop(d, (4.6, y), (x, y), X[:k], color=PHASE[k]); txt(d, (1.97, y + .4), f'${"abc"[k]}$', PHASE[k])
    txt(d, (3.7, 6.1), '$L_s$'); L(d, (X[0], T), (13, T), (13, 7.6)); L(d, (X[0], 0), (13, 0), (13, .4)); dot(d, *[(x, y) for x in X[1:] for y in (0, T)]); zig(d, (13, 7.6), (13, 5.6)); ind(d, (13, 5.4), (13, 3.2)); L(d, (13, 5.6), (13, 5.4)); L(d, (13, 3.2), (13, 2.6)); two(d, elm.SourceV(), (13, .4), (13, 2.6)); txt(d, (13.6, 6.6), '$r_d$', ha='left'); txt(d, (13.6, 4.3), '$L_d$', ha='left'); txt(d, (13.85, 1.5), '$E_d$', BLUE, ha='left'); pm(d, (11.2, 7.3), (11.2, .7), '$v_d$'); arr(d, (10.4, T + .4), (12, T + .4), '$i_d$'); return d

R3 = np.sqrt(3)
def phase(t, k): return np.sin(t + P / 6 - k * 2 * P / 3)                     # wt = 0 at the natural firing point of T1
def pn(t, al):
    s = np.floor((t - al) / (P / 3)).astype(int) % 6; up = np.array([0, 0, 1, 1, 2, 2])[s]; lo = np.array([1, 2, 2, 0, 0, 1])[s]; V = np.array([phase(t, k) for k in range(3)]); j = np.arange(len(t)); return V[up, j], V[lo, j], s
def natural(a, t, big=False):
    """phase voltages at alpha = 0 with v_d above, firing points and i_a"""
    p, n, s = pn(t, 0); [a.plot(t, phase(t, k), color=PHASE[k], lw=1.5) for k in range(3)]; a.plot(t, p, color=INK, lw=3.2); a.plot(t, n, color=INK, lw=3.2); a.plot(t, p - n, color=PURPLE, lw=3); a.plot(t, 0 * t + 3 * R3 / P, color=GREY, lw=1.4, ls=(0, (5, 3))); q = t % (2 * P); a.plot(t, np.where(q < 2 * P / 3, .3, np.where((q > P) & (q < 5 * P / 3), -.3, 0)), color=RED, lw=2.2, ls=(0, (6, 2)))
    axis(a, '', x=(t[0], t[-1]), y=(-1.2, 1.75)); ymark(a, 0, '0', t[0]); fs = 17 if big else 15
    for x, n, c in ((-32, '$v_{cn}$', BLUE), (60, '$v_{an}$', RED), (180, '$v_{bn}$', ORANGE), (300, '$v_{cn}$', BLUE)): a.text(x * D, .8, n, color=c, ha='center', va='center', fontsize=fs)
    for k in range(-1, 6): a.text(60 * k * D, (.62 if k % 2 == 0 else -.66), str((k % 6) + 1), ha='center', va='center', fontsize=fs)
    a.text(38 * D, .38, '$i_a$', color=RED, fontsize=fs); a.text(255 * D, -.42, '$i_a$', color=RED, fontsize=fs, va='center'); a.text(95 * D, 1.79, '$v_d$', color=PURPLE, ha='center', va='bottom', fontsize=fs); note(a, '$v_{Pn}$', (-18 * D, .75 if False else np.sin(12 * D + 2 * P / 3)), (-5 * D, 1.27), fontsize=fs); note(a, '$v_{Nn}$', (75 * D, phase(np.array([75 * D]), 2)[0]), (62 * D, -1.24), fontsize=fs); a.annotate('', (250 * D, 3 * R3 / P), (250 * D, 0), arrowprops=dict(arrowstyle='-|>', color=PURPLE, lw=1.4, shrinkA=0, shrinkB=0)); a.text(246 * D, 1.22, '$V_{do}$', color=PURPLE, ha='right', va='center', fontsize=fs); a.text(2 * D, -.05, r'$\omega t=0$', ha='left', va='top', fontsize=fs - 2)
@fig('EE462/3ph_thyristor_voltage2')
def volt2(): f, a = waves(1, 12, 5); natural(a, np.linspace(-65 * D, 368 * D, 6000), True); return f
@fig('EE462/3ph_thyristor_voltage')
def volt1():
    al = 45 * D; t = np.linspace(-65 * D, 368 * D, 9000); f, (a, b, c, e) = waves(4, 11.5, 2.05, ratios=[1.6, 1.25, .6, 1.45]); natural(a, t); p, n, s = pn(t, al); lims = (t[0], t[-1])
    for k in range(3): b.plot(t, phase(t, k), color=PHASE[k], lw=1.5); e.plot(t, phase(t, k), color=PHASE[k], lw=1.1, ls=(0, (4, 3)))
    b.plot(t, p, color=INK, lw=3); b.plot(t, n, color=INK, lw=3); q = np.linspace(0, al, 80); ln = dict(facecolor='none', edgecolor=GREEN, hatch='////', lw=0); b.fill_between(q, phase(q, 2), phase(q, 0), **ln); axis(b, '', x=lims, y=(-1.15, 1)); g = (t - al) % (2 * P); c.plot(t, np.where(g < 2 * P / 3, 1, np.where((g > P) & (g < 5 * P / 3), -1, 0)), color=RED, lw=3); axis(c, '', x=lims, y=(-1, 1))
    LL = ((2, 1, -60, '$v_{cb}$'), (0, 1, 0, '$v_{ab}$'), (0, 2, 60, '$v_{ac}$'), (1, 2, 120, '$v_{bc}$'), (1, 0, 180, '$v_{ba}$'), (2, 0, 240, '$v_{ca}$'), (2, 1, 300, '$v_{cb}$'))
    for i, j, x, m in LL: w = phase(t, i) - phase(t, j); e.plot(t, np.where(w >= 0, w, np.nan), color=PURPLE, lw=1.2); e.text((x + 30) * D if x > -60 else -42 * D, R3 + .06, m, ha='center', va='bottom', fontsize=15, color=PURPLE)
    e.plot(t, p - n, color=PURPLE, lw=3.2); e.fill_between(q, phase(q, 2) - phase(q, 1), phase(q, 0) - phase(q, 1), **ln); V = 3 * R3 / P * np.cos(al); e.plot(t, 0 * t + V, color=GREY, lw=1.4, ls=(0, (5, 3))); axis(e, '', x=lims, y=(-1.35, 1.75)); e.annotate('', (318 * D, V), (318 * D, 0), arrowprops=dict(arrowstyle='-|>', color=PURPLE, lw=1.4, shrinkA=0, shrinkB=0)); e.text(322 * D, .55, r'$V_{d\alpha}$', color=PURPLE, va='center', fontsize=15)
    for a_, m in zip((a, b, c, e), 'abcd'): a_.text(t[0] - .75, 0, f'({m})', ha='center', va='center')
    for a_ in (b, c, e): ymark(a_, 0, '0', t[0])
    for x, m, y in ((-45, '$v_{Pn}$', 1.02), (28, '$v_{an}$', 1.02), (180, '$v_{bn}$', 1.02), (300, '$v_{cn}$', 1.02)): b.text(x * D, y, m, ha='center', va='bottom', fontsize=15, color={'a': RED, 'b': ORANGE, 'c': BLUE}.get(m[4], INK))
    b.text(-15 * D, -1.05, '$v_{Nn}$', ha='center', va='top', fontsize=15); b.text(27 * D, .3 if False else .5, r'$A_\alpha$', color=GREEN, ha='center', va='center', fontsize=15, bbox=dict(fc='white', ec='none', pad=.5)); e.text(28 * D, 1.4, r'$A_\alpha$', color=GREEN, ha='center', va='center', fontsize=15, bbox=dict(fc='white', ec='none', pad=.5)); shift(b, 0, al, -.62, r'$\alpha$', above=False); shift(e, 0, al, -1.12, r'$\alpha$', above=False); c.text(100 * D, 1.08, '$i_a$', color=RED, ha='center', va='bottom'); c.text(280 * D, -.7, '$i_a$', color=RED, ha='center', va='bottom'); c.text(-40 * D, -.7, '$i_a$', color=RED, ha='center', va='bottom')
    for x in (0, al): vline(b, x, -.7, .5); vline(e, x, -1.2, R3)
    for x in (-15, 45, 165, 225, 345):
        for a_ in (b, c, e): vline(a_, x * D, a_.get_ylim()[0], a_.get_ylim()[1])
    e.text(-14 * D, 1.32, '$v_d$', color=PURPLE, ha='right', va='center', fontsize=15) if False else None; return f

def alpha_fig(deg):
    def draw():
        al = deg * D; t = np.linspace(-90 * D, 330 * D, 9000); lo, hi = (0, R3) if deg <= 60 else (-R3, R3) if deg == 90 else (-R3, 0); f, a = waves(1, 12, 3.6 if deg != 90 else 5.4)
        for k in range(6): w = R3 * np.sin(t + P / 3 - k * P / 3); a.plot(t, np.where((w >= lo - 1e-9) & (w <= hi + 1e-9), w, np.nan), color=GREY, lw=1.5)
        p, n, s = pn(t, al); a.plot(t, p - n, color=PURPLE, lw=3.4); q = np.linspace(al + 1e-6, al + P / 3 - 1e-6, 200); y = R3 * np.sin(q + P / 3); a.fill_between(q, 0, y, color=RED, alpha=.25, lw=0); V = 3 * R3 / P * np.cos(al); a.plot(t, 0 * t + V, color=RED, lw=1.8, ls=(0, (5, 3))); axis(a, '', x=(t[0], t[-1]), y=(lo, hi)) if deg != 0 else axis(a, '', x=(t[0], t[-1]), y=(0, hi))
        up = deg >= 120; ym = {90: -2.05}.get(deg, .28 if up else -.3); a.set_ylim(min(lo, ym) - .35, max(hi, ym) + .3); ymark(a, 0, '0', t[0]); a.text(t[-1] + .1, V, '$V_d$', color=RED, va='center', ha='left') if deg != 90 else a.text(t[-1] + .1, .12, '$V_d=0$', color=RED, va='bottom', ha='left')
        if deg: shift(a, 0, al, ym, r'$\alpha$', above=up); vline(a, al, min(ym, 0), max(ym, 0))
        else: a.text(0, -.12, r'$\alpha=0$', ha='center', va='top')
        a.text(al + P / 6, {0: .8, 30: .75, 60: .45, 90: 0, 120: -.5, 150: -.75, 180: -.8}[deg], '$A$' if deg != 90 else '', ha='center', va='center', fontsize=22, bbox=dict(fc='#f3c2ca', ec='none', pad=1) if deg != 90 else None); a.text(338 * D + .55, (lo + hi) / 2 if deg != 90 else 1.35, rf'$\alpha={deg}^\circ$', fontsize=24, va='center', ha='left'); return f
    return draw
@fig('EE462/3phase_thyristor_0', 'EE464/3phase_thyristor_0', 'EE463/3phase_thyristor_0')
def alpha_0(): return alpha_fig(0)()
@fig('EE462/3phase_thyristor_30', 'EE464/3phase_thyristor_30', 'EE463/3phase_thyristor_30')
def alpha_30(): return alpha_fig(30)()
@fig('EE462/3phase_thyristor_60', 'EE464/3phase_thyristor_60', 'EE463/3phase_thyristor_60')
def alpha_60(): return alpha_fig(60)()
@fig('EE462/3phase_thyristor_90', 'EE464/3phase_thyristor_90', 'EE463/3phase_thyristor_90')
def alpha_90(): return alpha_fig(90)()
@fig('EE462/3phase_thyristor_120', 'EE464/3phase_thyristor_120', 'EE463/3phase_thyristor_120')
def alpha_120(): return alpha_fig(120)()
@fig('EE462/3phase_thyristor_150', 'EE464/3phase_thyristor_150', 'EE463/3phase_thyristor_150')
def alpha_150(): return alpha_fig(150)()
@fig('EE462/3phase_thyristor_180', 'EE464/3phase_thyristor_180', 'EE463/3phase_thyristor_180')
def alpha_180(): return alpha_fig(180)()

def sim3(al, Ls, Ld, i0=None, gap=None):
    """one 60 degree interval of the bridge with E_d and L_d; th from firing, returns v_d, i_d, current of the incoming thyristor, E_d"""
    n = 4000; th = al + np.linspace(0, P / 3, n); h = th[1] - th[0]; va, vb, vc = (phase(th, k) for k in range(3)); vl = va - vb
    if gap: k = th < al + P / 3 - gap; E = brentq(lambda e: np.sum(vl[k] - e), 0, 2); i = np.zeros(n); i[k] = np.cumsum(vl[k] - E) * h / (Ld + 2 * Ls); v = np.where(k, E + Ld * (vl - E) / (Ld + 2 * Ls), E); return th, v, np.maximum(i, 0), i, E
    def run(E):
        x, y, busy = i0, 0, True; I, J, v = np.zeros(n), np.zeros(n), np.zeros(n)
        for k in range(n):
            if busy: dx = ((va[k] + vc[k]) / 2 - vb[k] - E) / (Ld + 1.5 * Ls); y += ((va[k] - vc[k]) / 2 / Ls + dx / 2) * h; x += dx * h; busy = y < x; J[k] = min(y, x)
            else: dx = (vl[k] - E) / (Ld + 2 * Ls); x += dx * h; J[k] = x
            I[k] = x; v[k] = E + Ld * dx
        return I, J, v
    E = brentq(lambda e: run(e)[0][-1] - i0, .5, 1.73, xtol=1e-5); I, J, v = run(E); return th, v, I, J, E
def spread(t, al, th, y): return np.interp((t - al) % (P / 3) + al, th, y)
@fig('EE462/3ph_thyristor_motor_drive2')
def drive3cont():
    al = 25 * D; th, v, I, J, E = sim3(al, .06, .3, i0=.42); t = np.linspace(-60 * D, 385 * D, 9000); f, (a, b) = waves(2, 13, 3, ratios=[.75, 1.3]); a.plot(t, spread(t, al, th, v), color=PURPLE, lw=3); a.plot(t, 0 * t + E, color=INK, lw=1.8, ls=(0, (5, 3))); a.set_ylim(.85, 1.95); a.text(66 * D, 1.72, '$v_d$', color=PURPLE, va='bottom'); a.text(388 * D, E, '$E_d$', va='center')
    s = np.floor((t - al) / (P / 3)).astype(int) % 6; i, j = spread(t, al, th, I), spread(t, al, th, J); ia = np.choose(s, [j, i, i - j, -j, -i, j - i]); b.plot(t, np.sin(t + P / 6), color=BLUE, lw=2.4); b.plot(t, .8 * ia, color=RED, lw=3); axis(b, '', x=(t[0], t[-1]), y=(-1, 1)); a.set_xlim(b.get_xlim()); ymark(b, 0, '0', t[0]); b.text(108 * D, .72, '$v_a$', color=BLUE, va='center'); b.text(65 * D, .68, '$i_a$', color=RED, ha='center', va='center'); return f
@fig('EE462/3ph_thyristor_motor_drive3')
def drive3disc():
    al = 45 * D; th, v, I, J, E = sim3(al, .06, .3, gap=11 * D); t = np.linspace(-60 * D, 385 * D, 9000); f, (a, b) = waves(2, 13, 2.2, ratios=[1.1, .9]); a.plot(t, spread(t, al, th, v), color=PURPLE, lw=3); a.plot(t, 0 * t + E, color=INK, lw=1.8, ls=(0, (5, 3))); a.set_ylim(.35, 1.95); a.text(60 * D, 1.62, '$v_d$', color=PURPLE, va='bottom', ha='center'); a.text(388 * D, E, '$E_d$', va='center'); b.plot(t, spread(t, al, th, I) / I.max(), color=GREEN, lw=3); axis(b, '', x=(t[0], t[-1]), y=(0, 1)); a.set_xlim(b.get_xlim()); ymark(b, 0, '0', t[0]); b.text(70 * D, 1.05, '$i_d$', color=GREEN, ha='center', va='bottom'); return f
@fig('EE462/3ph_thyristor_motor_drive_current')
def drive3step():
    tau = 1.4 * P / 3; h = .002; t = np.arange(0, 40 * P / 3, h); sw = 20 * P / 3; al = np.where(t < sw, 0, P / 4); p = np.sin((t - al) % (P / 3) + P / 3 + al) * R3; av = 3 * R3 / P * np.cos(al); i = np.zeros_like(t); m = np.zeros_like(t); x = y = 0
    for k in range(len(t)): x += h * (p[k] - x) / tau; y += h * (av[k] - y) / tau; i[k], m[k] = x, y
    q = 550 / (3 * R3 / P); f, ax = waves(1, 12, 4.8); ax.plot(t, i * q, color=RED, lw=2); ax.plot(t, m * q, color=INK, lw=2, ls=(0, (5, 2))); axis(ax, '', '$t$', x=(0, t[-1]), y=(0, 1000)); [ymark(ax, k, str(k)) for k in (0, 500, 1000)]; [ax.plot([0, .3], [k, k], color=INK, lw=1.4) for k in (500, 1000)]; ax.annotate(r'$\alpha$ changed from 0° to 45°', (sw, 570), (sw + 2, 930), ha='left', va='center', arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.4, connectionstyle='angle,angleA=180,angleB=90,rad=0')); note(ax, '$i_d$', (sw + 6.35, 415), (sw + 8.2, 560), RED); note(ax, r'$\hat i_d$ (average)', (sw + 5, 389), (sw + 4.2, 200)); nm(ax, '$i_d$, A\n' + r'$\hat i_d$, A', 700, dx=-52); return f

def convbox(d, x, y, s=1.9, flip=False):
    rect(d, x - s / 2, y - s / 2, x + s / 2, y + s / 2); two(d, elm.SCR(), (x, y + (.8 if flip else -.8)), (x, y + (-.8 if flip else .8)))
def contact(d, x, y0, y1, name, side=1): m = (y0 + y1) / 2; L(d, (x, y0), (x, m - .14)); L(d, (x, m + .14), (x, y1)); L(d, (x - .5, m - .14), (x + .5, m - .14), lw=3); L(d, (x - .5, m + .14), (x + .5, m + .14), lw=3); txt(d, (x + side * .75, m), name, ha='left' if side > 0 else 'right')
@fig('EE462/3ph_thyristor_motor_drive_contactor')
def contactor():
    d = circuit(); T, y = 6, 3; L(d, (-1.2, y), (.05, y)); txt(d, (-1.35, y), 'ac', ha='right'); convbox(d, 1, y); L(d, (1, y + .95), (1, T), (10.4, T)); L(d, (1, y - .95), (1, 0), (10.4, 0)); contact(d, 4.6, y, T, '$M_1$'); contact(d, 4.6, 0, y, '$R_2$'); contact(d, 10.4, y, T, '$R_1$', -1); contact(d, 10.4, 0, y, '$M_2$', -1); dot(d, (4.6, T), (4.6, 0), (4.6, y), (10.4, y)); ring(d, 7.5, y, .85); [rect(d, 7.5 + s * .83 - .14, y - .22, 7.5 + s * .83 + .28 - .14, y + .22, fill='white') for s in (1, -1)]; L(d, (4.6, y), (6.53, y)); L(d, (8.47, y), (10.4, y)); txt(d, (6.4, y - .7), '+', BLUE); txt(d, (8.6, y - .7), '\u2212', BLUE); txt(d, (7.5, y - 1.35), '$E_a$', BLUE); pm(d, (3, 5.4), (3, .6), '$v_t$'); return d
@fig('EE462/3ph_thyristor_motor_drive_regenerative')
def dual():
    d = circuit(); T, y = 6, 3; txt(d, (-1.6, y), 'ac', ha='right'); L(d, (-1.4, y), (1.05, y)); dot(d, (-.4, y)); convbox(d, 2, y); convbox(d, 8, y, flip=True); L(d, (2, y + .95), (2, T), (8, T), (8, y + .95)); L(d, (2, y - .95), (2, 0), (8, 0), (8, y - .95)); a, b = motor(d, 5, y, .95); L(d, (5, T), a); L(d, b, (5, 0)); dot(d, (5, T), (5, 0)); L(d, (-.4, y), (-.4, -1.2), (10, -1.2), (10, y), (8.95, y)); txt(d, (3.1, 1.5), 'conv$_1$'); txt(d, (6.95, 1.5), 'conv$_2$'); return d

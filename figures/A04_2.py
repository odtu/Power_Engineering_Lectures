"""Package A04, characteristics of DC machines. All curves are computed (per unit or with the values of the original)."""
from kit import *
from scipy.optimize import brentq

def ax0(ax, x1, y1, xl, yl, x0=0, y0=0, ha='right'):
    """plain axes with arrow heads; names at the tips"""
    ax.axis('off'); s = dict(arrowstyle='-|>', color=INK, lw=1.6, mutation_scale=17, shrinkA=0, shrinkB=0)
    ax.annotate('', (x1, 0), (x0, 0), arrowprops=s); ax.annotate('', (0, y1), (0, y0), arrowprops=s)
    ax.annotate(xl, (x1, 0), (0, -8), textcoords='offset points', ha=ha, va='top'); ax.annotate(yl, (0, y1), (-9, 0), textcoords='offset points', ha='right', va='top')
def lab(ax, x, y, t, color=INK, ha='left', va='center', **k): ax.text(x, y, t, color=color, ha=ha, va=va, **k)
def dash(ax, x, y, color=GREY, lw=1.4): ax.plot(x, y, color=color, lw=lw, ls=(0, (5, 4)), zorder=1)

@fig('EE361/A04_full_wave')
def full_wave():
    f, ax = waves(1, w=10, h=4.6); t = np.linspace(0, 3 * np.pi, 1500); dash(ax, t, np.sin(t), BLUE, 1.6); ax.plot(t, abs(np.sin(t)), color=BLUE, lw=3); ax.set_ylim(-1.05, 1.05); axis(ax, '$V_{brush}$', x=(0, 3 * np.pi), y=(-1.05, 1.05), color=BLUE); ymark(ax, 1, '', x1=3 * np.pi)
    ax.annotate('$E_{max}$', (0, 1), (-8, -4), textcoords='offset points', ha='right', va='center'); [ax.plot([x, x], [-1.05, 1.05], color=LIGHT, lw=1.2, ls=(0, (4, 4)), zorder=0) for x in (np.pi, 2 * np.pi, 3 * np.pi)]
    for x, s in ((np.pi, r'$\pi$'), (2 * np.pi, r'$2\pi$'), (3 * np.pi, r'$3\pi$')): ax.annotate(s, (x, 0), (-13 if x > 9 else 12, -5), textcoords='offset points', ha='center', va='top')
    lab(ax, .5 * np.pi, -.62, 'coil voltage without\ncommutator', BLUE, ha='center', fontsize=16); return f

@fig('EE361/A04_characteristics')
def characteristics():
    f, ax = plt.subplots(figsize=(10, 5.6)); T = np.linspace(0, 1.25, 400); R = .1
    def speed(phi, Tm):                                          # phi(i) in p.u., V = 1: T = phi*i, w = (1 - R i)/phi
        i = np.linspace(1e-3, 3, 6000); t = phi(i) * i; k = np.argmax(np.diff(t) <= 0) or len(t) - 1; j = np.interp(Tm, t[:k], i[:k]); return (1 - R * j) / phi(j)
    di = speed(lambda i: 1 - .13 * i, T); sh = 1 - R * T; cu = speed(lambda i: 1 + .42 * i, T); Ts = np.linspace(.065, 1.25, 400); se = speed(lambda i: 5 * i, Ts)
    dash(ax, [0, 1.25], [1, 1]); ax0(ax, 1.42, 1.95, '$T$', r'$\omega$')
    for q, y, c, n, dy in ((T, di, GREEN, 'Differentially compound', .07), (T, sh, INK, 'Shunt', .0), (T, cu, ORANGE, 'Cumulatively compound', -.0), (Ts, se, RED, 'Series', 0)):
        ax.plot(q, y, color=c); lab(ax, 1.28, y[-1] + dy, n, c)
    load = lambda t: np.sqrt(np.maximum(t - .1, 0) / .62); q = np.linspace(.1, 1.2, 400); ax.plot(q, load(q), color=BLUE, lw=2.2, ls=(0, (6, 4))); lab(ax, 1.22, load(1.2) + .06, 'load curve', BLUE)
    for x, y in ((T, di), (T, sh), (T, cu), (Ts, se)): g = lambda t: np.interp(t, x, y) - load(t); t0 = brentq(g, .12, 1.2); ax.plot(t0, load(t0), 'o', color=BLUE, ms=8, zorder=5)
    ax.annotate(r'$\omega_0$', (0, 1), (-9, 0), textcoords='offset points', ha='right', va='center'); ax.set_xlim(-.05, 1.95); ax.set_ylim(-.12, 2); return f

@fig('EE361/A04_four_quadrants')
def quadrants():
    f, ax = canvas(10.5, 7, (-5.4, 5.4), (-3.7, 3.7)); vec(ax, (-5, 0), (5, 0), lw=1.8); vec(ax, (0, -3.5), (0, 3.5), lw=1.8); ax.text(5, -.18, 'Torque ($M$)', color=BLUE, ha='right', va='top'); ax.text(.18, 3.55, 'Speed ($n$)', color=RED, ha='left', va='top')
    def turn(c, r, cw, color, name):
        a = np.radians(np.linspace(235, -55, 80) if cw else np.linspace(-55, 235, 80)); p = np.c_[c[0] + r * np.cos(a), c[1] + r * np.sin(a)]; ax.plot(p[:-4, 0], p[:-4, 1], color=color, lw=2.4); ax.annotate('', p[-1], p[-6], arrowprops=dict(arrowstyle='-|>', color=color, lw=2.4, mutation_scale=20, shrinkA=0, shrinkB=0))
    for sx, sy, q, t in ((1, 1, 'I', 'Driving'), (-1, 1, 'II', 'Braking'), (-1, -1, 'III', 'Driving'), (1, -1, 'IV', 'Braking')):
        c = (sx * 2.15, sy * 1.85); turn(c, 1.05, sx > 0, BLUE, 'M'); turn(c, .62, sy > 0, RED, 'n'); ax.text(c[0], c[1] - 1.05, '$M$', color=BLUE, ha='center', va='center'); ax.text(c[0], c[1] - .5, '$n$', color=RED, ha='center', va='center')
        ax.text(sx * 3.5, c[1] + .55, t, ha='left' if sx > 0 else 'right', va='center', fontweight='bold'); ax.text(sx * 3.5, c[1] - .1, ('clockwise' if sy > 0 else 'anticlockwise') + '\nrotation', ha='left' if sx > 0 else 'right', va='center', fontsize=15, color=GREY); ax.text(sx * .35, sy * .32, q, ha='center', va='center')
    return f

def pair(curves, names, colors, note_):
    f, (a, b) = plt.subplots(1, 2, figsize=(12, 5.2), gridspec_kw=dict(wspace=.18))
    for ax, k, sub in ((a, 0, 'Separate'), (b, 1, 'Series')):
        ax0(ax, 1.25, 2.05, '$T$', r'$\omega_m$')
        for (T, w, at), n, c in zip(curves[k], names, colors):
            ax.plot(T, w, color=c); lab(ax, T[-1] + .04, w[-1] + (.07 * (names.index(n) - 1) if k and 'Phi' in n else 0), n + (' natural' if '_r' in n else ''), c)
        lab(ax, .6, -.2, sub, ha='center', va='top'); ax.set_xlim(-.05, 1.42); ax.set_ylim(-.5, 2.1)
    f.text(.5, .0, note_, ha='center', va='bottom'); return f
@fig('EE361/A04_voltage_control')
def voltage_control():
    T = np.linspace(0, 1, 200); sep = [(T, V * 1.6 - .13 * T, 0) for V in (1, .72, .44)]
    ser = [(t := np.linspace(t0, t1, 200), .62 * (V / np.sqrt(t) - .16), .3) for V, t0, t1 in ((1, .095, 1), (.72, .06, .8), (.44, .035, .6))]
    return pair([sep, ser], ('$V_r$', '$V_1$', '$V_2$'), (RED, ORANGE, BLUE), 'Armature voltage control: $V_r$ (rated) $> V_1 > V_2$')
@fig('EE361/A04_flux_control')
def flux_control():
    T = np.linspace(0, 1, 200); sep = [(T, .85 / p - .1 * T / p ** 2, .35) for p in (1, .74, .52)]
    ser = [(t := np.linspace(t0, t1, 200), .42 * (1 / np.sqrt(k * t) - .16 / k), .3) for k, t0, t1 in ((1, .05, 1), (.45, .1, 1), (.22, .18, 1))]
    return pair([sep, ser], (r'$\Phi_r$', r'$\Phi_1$', r'$\Phi_2$'), (RED, ORANGE, BLUE), r'Field flux control: $\Phi_r$ (rated) $> \Phi_1 > \Phi_2$')

@fig('EE361/A04_operating_range')
def operating_range():
    f, (a, b) = plt.subplots(2, 1, figsize=(9.5, 8.6), gridspec_kw=dict(hspace=.28)); w = np.linspace(1, 2, 200)
    ax0(a, 2.3, 1.38, '', ''); ax0(b, 2.3, 1.38, '', '')
    a.fill([0, 1, *w, 2, 0], [1, 1, *(1 / w), 0, 0], color=BLUE, alpha=.08, lw=0); b.fill([0, 1, 2, 2], [0, 1, 1, 0], color=RED, alpha=.07, lw=0)
    a.plot([0, 1, *w, 2], [1, 1, *(1 / w), 0], color=BLUE); b.plot([0, 1, 2], [0, 1, 1], color=RED); dash(b, [2, 2], [0, 1])
    for ax in (a, b): dash(ax, [1, 1], [0, 1]); lab(ax, 1, -.05, 'base speed', ha='center', va='top'); lab(ax, 2, -.05, 'maximum speed', ha='center', va='top'); lab(ax, 2.33, 0, r'$\omega_m$'); ax.set_xlim(-.35, 2.45); ax.set_ylim(-.16, 1.4)
    lab(a, .5, 1.03, 'constant torque', BLUE, ha='center', va='bottom'); lab(a, 1.5, .79, r'constant power, $T\propto 1/\omega_m$', BLUE); lab(b, .5, .6, 'constant torque', RED, ha='center', va='bottom', rotation=np.degrees(np.arctan(1.0 * (7.75 * .77 * .46 / 1.56) / (9.5 * .775 / 2.8))), rotation_mode='anchor'); lab(b, 1.5, 1.03, 'constant power', RED, ha='center', va='bottom')
    lab(a, .5, .45, 'armature voltage\ncontrol', ha='center'); lab(a, 1.5, .28, 'field control', ha='center'); lab(b, .72, .27, 'armature\nvoltage\ncontrol', ha='center'); lab(b, 1.5, .45, 'field control', ha='center')
    a.text(-.12, .6, 'Maximum allowable\ntorque $T$', rotation=90, ha='center', va='center', color=BLUE); b.text(-.12, .6, 'Maximum allowable\npower $P_m$', rotation=90, ha='center', va='center', color=RED); return f

@fig('EE361/A04_plugging_curves')
def plugging_curves():
    f, ax = plot(9.6, 6.2, 'Time', 'Speed (%)'); t = np.linspace(0, 6, 500); k = np.log(2)
    ax.plot(t, 100 - 3 * t, color=INK); ax.plot(t, 100 * np.exp(-k * t), color=BLUE); p = 100 * (2 * np.exp(-k * t / 2) - 1); ax.plot(t[t <= 2], p[t <= 2], color=RED); q = (t >= 2) & (t < 2.75); ax.plot(t[q], p[q], color=RED, ls=(0, (4, 3)))
    ax.axhline(0, color=INK, lw=1.4); ax.set_xlim(0, 6); ax.set_ylim(-24, 104); ax.set_yticks([0, 25, 50, 75, 100]); ax.set_xticks(range(7), ['0', '$T_0$', '$2T_0$', '$3T_0$', '$4T_0$', '$5T_0$', '$6T_0$'])
    lab(ax, 4.3, 91, 'coasting'); note(ax, 'dynamic braking', (1, 50), (2.3, 64), BLUE); note(ax, 'plugging', (1.35, 100 * (2 * np.exp(-k * 1.35 / 2) - 1)), (.55, 13), RED); lab(ax, 2.85, -17, 'reverses if the supply stays on', RED, fontsize=16); return f

# magnetization curve of 26#12 through the four marked points
P4 = ((0, 14), (.25, 50), (1.15, 215), (2.5, 278))
@fig('EE361/A04_magnetization')
def magnetization():
    from scipy.interpolate import PchipInterpolator
    f, ax = plot(8, 6.8, 'Field current $I_f$ (A)', 'Generated voltage $E_a$ (V)'); q = np.array([(0, 14), (.25, 50), (.5, 100), (.75, 154), (1, 200), (1.15, 215), (1.5, 243), (2, 267), (2.5, 278)]); t = np.linspace(0, 2.5, 300); ax.plot(t, PchipInterpolator(*q.T)(t), color=BLUE, lw=3)
    for (x, y), n, o in zip(P4, 'ABCD', ((14, -2), (-13, 8), (14, -8), (-4, 14))): ax.plot(x, y, 'o', color=INK, ms=8, zorder=5, clip_on=False); ax.annotate(n, (x, y), o, textcoords='offset points', ha='center', va='center', fontweight='bold')
    ax.set_xlim(0, 2.6); ax.set_ylim(0, 300); ax.set_xticks(np.arange(0, 2.6, .5)); lab(ax, 2.5, 258, '1200 rpm', BLUE, ha='right', va='top'); return f

# shunt generator, per unit: E(If) with residual voltage and an S-shaped foot
Er, Rn = .11, 1.0
def E(i): i = np.abs(i); return Er + 1.02 * (1 - np.exp(-(i / .52) ** 1.75)) + .02 * i
def meet(R, lo=.3, hi=3): return brentq(lambda i: E(i) - R * i, lo, hi)
_i = np.linspace(.15, .9, 4000); Rc = np.max(E(_i) / _i); ic = _i[np.argmax(E(_i) / _i)]        # critical resistance: line that touches the curve
@fig('EE361/A04_build_up')
def build_up():
    f, ax = plt.subplots(figsize=(9, 7)); R = 1.02; t = np.linspace(0, 1.55, 400); ax.plot(t, E(t), color=BLUE, lw=3); ax.plot([0, 1.3], [0, 1.3 * R], color=RED); ax0(ax, 1.68, 1.45, '$I_f$', '$E_a$')
    i, pts, lev = 0, [], []
    for k in range(12):
        e = E(i); pts += [(i, e), (e / R, e)]; lev.append((e, e / R)); i = e / R
    ax.plot(*np.array(pts).T, color=INK, lw=1.7); ip = meet(R); ax.plot(ip, E(ip), 'o', color=INK, ms=9, zorder=6); ax.annotate('$P$', (ip, E(ip)), (-6, 14), textcoords='offset points', ha='center')
    for (e, i), a, b in zip(lev, ('$E_{ar}$', '$E_{a1}$', '$E_{a2}$'), ('$I_{f1}$', '$I_{f2}$', None)):
        ax.annotate(a, (0, e), (-9, 0), textcoords='offset points', ha='right', va='center'); dash(ax, [0, i], [e, e])
        if b: dash(ax, [i, i], [0, E(i)]); ax.annotate(b, (i, 0), (-7 if '1' in b else 10, -8), textcoords='offset points', ha='center', va='top')
    note(ax, 'Field resistance line\n$I_f R_f$ versus $I_f$', (.68, .68 * R), (1.0, .42), RED, ha='left', va='top'); lab(ax, 1.58, E(1.5), 'magnetization\ncurve', BLUE); ax.set_xlim(-.14, 2); ax.set_ylim(-.12, 1.5); return f
@fig('EE361/A04_critical_resistance')
def critical():
    f, ax = plt.subplots(figsize=(9, 7)); t = np.linspace(0, 1.75, 400); ax.plot(t, E(t), color=BLUE, lw=3); ax0(ax, 1.9, 1.75, '$I_f$', '$E_a$')
    for R, n, top, c, d in ((.72, '$R_{f1}$', 1.28, INK, (8, 8)), (.98, '$R_{f2}$', 1.38, INK, (6, 10)), (Rc, '$R_{f3}$', 1.42, RED, (6, 10)), (2.35, '$R_{f4}$', 1.5, INK, (2, 11))):
        ax.plot([0, top / R], [0, top], color=c, lw=2); ax.annotate(n, (top / R, top), d, textcoords='offset points', ha='center', va='center', color=c)
    for R, n, d in ((.72, '$V_{t1}$', (4, -16)), (.98, '$V_{t2}$', (12, -14))): i = meet(R); ax.plot(i, E(i), 'o', color='white', mec=INK, mew=2, ms=9, zorder=6); ax.annotate(n, (i, E(i)), d, textcoords='offset points', ha='center', va='center')
    i4 = brentq(lambda i: E(i) - 2.35 * i, .01, .3); ax.plot(i4, E(i4), 'o', color='white', mec=INK, mew=2, ms=9, zorder=6); ax.annotate('$V_{t4}$', (i4, E(i4)), (-30, 44), textcoords='offset points', ha='center', arrowprops=dict(arrowstyle='-', lw=1.1, color=INK))
    note(ax, 'Critical field circuit resistance', (1.2 / Rc, 1.2), (1.1, 1.68), RED, ha='left'); ax.set_xlim(-.22, 2.1); ax.set_ylim(-.12, 1.8); return f

def fold(E, k, Ra, R, V0, n=600):
    """external characteristic of a self-excited generator, V from no load to 0: E(V/R - k Ia) - Ra Ia = V; rows (load current, V)"""
    out = []; s = np.linspace(0, 14, 9000)
    for v in np.linspace(V0, 0, n):
        y = E(np.maximum(v / R - k * s, 0)) - Ra * s - v; j = np.nonzero((y[:-1] >= 0) & (y[1:] < 0))[0]
        if len(j): out.append((max(s[j[0]] - v / R * .0, 0), v))
    return np.array(out)
@fig('EE361/A04_separate_generator')
def sep_gen():
    f, ax = plt.subplots(figsize=(10, 5.8)); q = np.linspace(0, 1.18, 300); v = 1 - .08 * q - .13 * q ** 2.2; ax0(ax, 1.42, 1.22, 'Load current $I_a$', ''); ax.plot(q, v, color=BLUE, lw=3); dash(ax, [0, 1.18], [1, 1], INK); ax.plot(q, 1 - .08 * q, color=GREY, lw=1.6, ls=(0, (2, 3)))
    ax.plot([1, 1], [0, 1.08], color=INK, lw=1.6); ax.text(.975, .3, 'Full-load current', rotation=90, ha='right', va='center'); ax.text(-.04, .55, 'Terminal voltage $V_t$', rotation=90, ha='right', va='center', color=BLUE)
    for x, a, b, n in ((1.18, 1, 1 - .08 * 1.18, 1), (1.18, 1 - .08 * 1.18, v[-1], 2)): ax.annotate('', (x, b), (x, a), arrowprops=dict(arrowstyle='<->', lw=1.3, color=RED, shrinkA=0, shrinkB=0))
    lab(ax, 1.22, 1.06, 'Drop due to:', RED); lab(ax, 1.22, .955, '1. $I_aR_a$', RED); lab(ax, 1.22, .81, '2. armature\n    reaction', RED); ax.set_xlim(-.12, 1.62); ax.set_ylim(-.12, 1.25); return f
@fig('EE361/A04_shunt_generator_curve')
def shunt_curve():
    f, ax = plt.subplots(figsize=(10, 6.6)); R, Ra, k = .9, .11, .022; E = lambda i: .09 + 1.02 * (1 - np.exp(-np.abs(i) / .5)); V0 = R * brentq(lambda i: E(i) - R * i, .2, 5)
    g = lambda i, v: E(v / R) * (1 - k * i ** 2) - Ra * i - v; c = np.array([(brentq(g, 0, 9, args=(v,)), v) for v in np.linspace(V0 * .99999, 0, 500)])      # armature reaction lowers the flux by k Ia^2
    m = c[:, 0].max(); q = np.linspace(0, m * 1.08, 200); ar = V0 * (1 - k * q ** 2) - Ra * q
    ax0(ax, m * 1.55, V0 * 1.2, 'Load current $I_L$', ''); dash(ax, q, 0 * q + V0, INK); ax.plot(q, V0 - Ra * q, color=GREY, ls=(0, (6, 4)), lw=2); ax.plot(q, ar, color=GREY, lw=2); ax.plot(*c.T, color=BLUE, lw=3); ax.annotate('$V_{nL}$', (0, V0), (-9, 0), textcoords='offset points', ha='right', va='center')
    r = .9 * m; vr = c[np.argmax(c[:, 0] >= r), 1]; dash(ax, [r, r], [0, vr], INK); L = (V0, V0 - Ra * r, np.interp(r, q, ar), vr)
    for a, b, t, y in zip(L[:-1], L[1:], ('armature resistance\ndrop', 'armature reaction drop', 'reduction in\nfield current drop'), (V0 * 1.02, V0 * .78, V0 * .5)): ax.annotate('', (r, b), (r, a), arrowprops=dict(arrowstyle='<->', lw=1.4, color=RED, shrinkA=0, shrinkB=0)); ax.annotate(t, (r, (a + b) / 2), (m * 1.15, y), color=RED, ha='left', va='center', arrowprops=dict(arrowstyle='-', color=RED, lw=1.1))
    note(ax, 'rated load', (r, .0), (m * 1.12, .13), ha='left'); ax.text(-.05 * m, V0 * .5, 'Terminal voltage $V_t$', rotation=90, ha='right', va='center', color=BLUE); ax.set_xlim(-.12 * m, m * 1.75); ax.set_ylim(-.12, V0 * 1.22); return f
@fig('EE361/A04_compound_generator')
def compound_curves():
    f, ax = plt.subplots(figsize=(10, 6.6)); Ra, kar, R = .05, .035, 1.0; E = lambda i: .06 + .78 * (1 - np.exp(-(np.abs(i) / .5) ** 1.6)) + .22 * np.abs(i); V0 = R * brentq(lambda i: E(i) - R * i, .4, 5); FL = 1.6
    def curve(ser, X):
        i = np.linspace(0, X, 200); v = []; last = V0
        for q in i:
            s = np.linspace(last + .06, 0, 1200); y = E(np.maximum(s / R + (ser - kar) * q, 0)) - Ra * q - s; k = np.nonzero((y[:-1] < 0) & (y[1:] >= 0))[0]
            if not len(k): break
            last = s[k[0]] + (s[1] - s[0]) * y[k[0]] / (y[k[0]] - y[k[0] + 1]); v.append(last)
        return i[:len(v)], np.array(v)
    flat = brentq(lambda s: np.interp(FL, *curve(s, 1.9)) - V0, .05, .9); X = 1.9
    for s, n, c, dy in ((flat * 1.9, 'Over-compounded', RED, .02), (flat, 'Flat-compounded', INK, .0), (flat * .55, 'Under-compounded', ORANGE, -.025), (0, 'Shunt generator', BLUE, 0)): i, v = curve(s, X); ax.plot(i, v, color=c, lw=2.8); lab(ax, i[-1] + .05, v[-1] + dy, n, c)
    d = fold(E, kar + .09, Ra, R, V0); d = d[d[:, 1] > .45 * V0]; d = d[: np.argmax(d[:, 0]) + 6]; ax.plot(*d.T, color=PURPLE, lw=2.8); lab(ax, d[-1, 0], d[-1, 1] - .04, 'Differentially compounded', PURPLE, ha='center', va='top')
    ax0(ax, 2.2, V0 * 1.32, 'Load current $I_L$', ''); dash(ax, [0, X], [V0, V0], INK); dash(ax, [FL, FL], [0, V0], INK); ax.text(FL + .04, V0 * .22, 'Full load', rotation=90, va='center'); ax.text(-.06, V0 * .6, 'Output voltage $V_t$', rotation=90, ha='right', va='center'); ax.set_xlim(-.2, 2.8); ax.set_ylim(-.12, V0 * 1.34); return f

@fig('EE361/A04_series_torque_speed')
def series_ts():
    f, ax = plt.subplots(figsize=(9, 5.8)); w = np.linspace(.42, 3.6, 400); ax.plot(w, 1 / (.15 + w) ** 2 / 3.06 * 9.4 / 3, color=RED, lw=3)
    ax0(ax, 3.95, 3.55, 'Speed', ''); ax.text(-.1, 1.7, 'Torque', rotation=90, ha='right', va='center'); note(ax, 'no load: speed runs away', (3.4, 1 / 3.55 ** 2 * 1.02), (2.9, .95)); note(ax, 'high starting torque', (.45, 2.8), (1.6, 2.95)); ax.set_xlim(-.35, 4); ax.set_ylim(-.35, 3.6); return f
@fig('EE361/A04_series_characteristics')
def series_ch():
    f, axs = plt.subplots(1, 3, figsize=(14, 4.9), gridspec_kw=dict(wspace=.3)); i = np.linspace(0, 1.25, 400); phi = i / (1 + .18 * i ** 2) ; T = phi * i; a, b, c = axs; j = i > .3; w = (1 - .1 * i[j]) / phi[j] * .42
    a.plot(i, T, color=RED); ts = T - .13; a.plot(i[ts > 0], ts[ts > 0], color=GREY, ls=(0, (5, 3))); lab(a, 1.13, 1.22, '$T_a$', RED, ha='right'); lab(a, 1.27, .92, '$T_{sh}$', GREY)
    b.plot(i[j], w, color=BLUE); c.plot(T[j], w, color=BLUE)
    for ax, x, y in ((a, 'Armature current $I_a$', 'Torque'), (b, 'Armature current $I_a$', 'Speed $N$'), (c, 'Torque $T_a$', 'Speed $N$')): ax0(ax, 1.4, 1.5, '', ''); ax.text(.7, -.07, x, ha='center', va='top'); ax.text(-.06, .75, y, rotation=90, ha='right', va='center'); ax.set_xlim(-.18, 1.45); ax.set_ylim(-.2, 1.55)
    return f

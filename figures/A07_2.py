"""Package A07, part 2: V-curves, limits, salient-pole machines (EE362/07, 08)"""
from kit import *
from matplotlib.patches import Wedge
MAG = '#e8a317'
def P(r, deg): return np.array([r * np.cos(np.radians(deg)), r * np.sin(np.radians(deg))])
def ang(v): return np.degrees(np.arctan2(v[1], v[0]))
def arr(ax, a, b, color=INK, lw=2, z=6, style='-|>', ms=17, **kw): ax.annotate('', b, a, arrowprops=dict(arrowstyle=style, color=color, lw=lw, mutation_scale=ms, shrinkA=0, shrinkB=0, **kw), zorder=z)
def sweep(ax, r, t0, t1, color=INK, c=(0, 0), lw=1.6):
    """arc with an arrow head at t1"""
    t = np.radians(np.linspace(t0, t1, 40)); x, y = c[0] + r * np.cos(t), c[1] + r * np.sin(t); ax.plot(x[:-3], y[:-3], color=color, lw=lw); arr(ax, (x[-5], y[-5]), (x[-1], y[-1]), color, lw, ms=14)

@fig('EE362/p_q_flow')
def pq():
    f, ax = canvas(10.4, 9.4, (0, 20.8), (0, 18.8)); xs, ys = (0, 3.8, 12.3, 20.8), (18.8, 16.4, 8.2, 0)
    for x in xs: ax.plot([x, x], [0, 18.8], color=INK, lw=1.8, clip_on=False)
    for y in ys: ax.plot([0, 20.8], [y, y], color=INK, lw=1.8, clip_on=False)
    ax.add_patch(Rectangle((3.8, 16.4), 17, 2.4, fc='#f3f5f9', ec='none', zorder=0)); ax.add_patch(Rectangle((0, 0), 3.8, 16.4, fc='#f3f5f9', ec='none', zorder=0))
    for x, t, q in ((3.8, 'Supply\nreactive power $Q$', '>'), (12.3, 'Consume\nreactive power $Q$', '<')): ax.text(x + 2.4, 17.6, t, ha='center', va='center'); ax.text(x + 6.5, 17.6, r'$E_A\cos\delta %s V_\phi$' % q, ha='center', va='center')
    for y, a, b, c in ((8.2, 'Supply\npower $P$', 'Generator', 'leads'), (0, 'Consume\npower $P$', 'Motor', 'lags')):
        ax.text(1.9, y + 6.8, a, ha='center', va='center'); ax.text(1.9, y + 4.2, b, ha='center', va='center', weight='bold'); ax.text(1.9, y + 1.7, '$E_A$ %s\n$V_\\phi$' % c, ha='center', va='center')
    for i, gen in enumerate((True, False)):
        for j, sup in enumerate((True, False)):
            X0, Y0 = xs[j + 1], ys[i + 2]; o = np.array([X0 + 1.2, Y0 + (5.1 if gen else 6.2)]); V = 4.7
            ip, iq = 1.75, (1.0 if sup else -1.0)                                      # current components: P = V ip, supplied Q = V iq
            E = np.array([V + (.75 if sup else -.55), 1.7 if gen else -1.7])           # E = V + jX I, sign of I according to the generator direction
            if gen: I = np.array([ip, -(E[0] - V) * ip / 1.7])
            else: I = np.array([ip, (E[0] - V) * ip / 1.7])                            # motor: E = V - jX I
            I = I * 1.25
            vec(ax, o, o + (V, 0), color=BLUE, lw=2.2); vec(ax, o, o + E, color=BLUE, lw=2.2); vec(ax, *((o + (V, 0), o + E) if gen else (o + E, o + (V, 0))), color=BLUE, lw=2.2); vec(ax, o, o + I, color=RED, lw=2.6)
            ax.text(*(o + E + (.45, .3 if gen else -.35)), '$E_A$', color=BLUE, ha='center', va='center'); ax.text(*(o + (V + .5, -.35 if gen else .4)), r'$V_\phi$', color=BLUE, ha='center', va='center')
            ax.text(*(o + I + ((-.55, -.5) if I[1] < 0 else (-.55, .5))), '$I_A$', color=RED, ha='center', va='center')
            d = ang(E); r = 3.1; angle(ax, o, r, 0, d); m = np.radians(d / 2); ax.text(o[0] + r + .4, o[1] + .5 * r * np.tan(np.radians(d)) , r'$\delta$', ha='center', va='center')
            ax.text(X0 + 1.55, Y0 + 1.5, 'Electro-\nmechanical\nsystem', ha='center', va='center', fontsize=15); ax.text(X0 + 7.05, Y0 + 1.5, 'Electrical\nsystem', ha='center', va='center', fontsize=15)
            a, b = X0 + 3.1, X0 + 5.6; arr(ax, *(((a, Y0 + 1.9), (b, Y0 + 1.9)) if gen else ((b, Y0 + 1.9), (a, Y0 + 1.9))), color=INK); arr(ax, *(((a, Y0 + .9), (b, Y0 + .9)) if sup else ((b, Y0 + .9), (a, Y0 + .9))), color=GREEN)
            ax.text(X0 + 4.35, Y0 + 2.0, '$P$', ha='center', va='bottom'); ax.text(X0 + 4.35, Y0 + 1.0, '$Q$', color=GREEN, ha='center', va='bottom')
    return f

@fig('EE362/generator_v_curve')
def gen_v():
    f, ax = canvas(9.4, 7, (-2.4, 11.4), (-4.4, 6)); V, h, k = 7, 4, .875; D = (0, (6, 4))
    ax.plot([-1, 10.6], [h, h], color=BLUE, lw=1.4, ls=D); ax.plot([k * h] * 2, [-4.2, 5.4], color=RED, lw=1.4, ls=D); ax.plot([0, 0], [-3.6, 0], color=GREY, lw=1.3, ls=D)
    arr(ax, (0, 0), (0, h), INK, 2, ls='--'); ax.text(-.25, 2.2, r'$E_a\sin\delta$', ha='right', va='center'); arr(ax, (0, -2.55), (k * h, -2.55), RED, 2, ls='--'); ax.text(k * h / 2, -3.1, r'$I_a\cos\theta$', color=RED, ha='center', va='center')
    vec(ax, (0, 0), (V, 0), color=BLUE, lw=3.4); ax.text(6.4, -.55, r'$V_\phi$', color=BLUE, ha='center', va='center')
    for n, x in enumerate((5, 7, 9), 1):
        E = np.array([x, h]); I = k * np.array([h, -(x - V)]); vec(ax, (0, 0), E, color=BLUE, lw=2.4); vec(ax, (V, 0), E, color=PURPLE, lw=2.4); vec(ax, (0, 0), I, color=RED, lw=3)
        ax.text(x, h + .5, '$E_{a%d}$' % n, color=BLUE, ha='center', va='center')
    ax.text(1.95, 1.55, '$I_{a1}$', color=RED, ha='center', va='center') if False else None
    ax.text(k * h + .22, k * 2 + .02, '$I_{a1}$', color=RED, va='center', bbox=dict(fc='white', ec='none', pad=1), zorder=5); ax.text(2.6, -.45, '$I_{a2}$', color=RED, ha='center', va='center'); ax.text(2.4, -1.75, '$I_{a3}$', color=RED, ha='center', va='center')
    ax.text(5.85, 1.4, '$jX_sI_{a1}$', color=PURPLE, ha='right', va='center'); ax.text(7.0, 2.55, '$jX_sI_{a2}$', color=PURPLE, ha='center', va='center', bbox=dict(fc='white', ec='none', pad=1.5)); ax.text(8.3, 1.9, '$jX_sI_{a3}$', color=PURPLE, va='center')
    ax.text(.3, 5.1, 'Locus of induced voltage', color=BLUE, va='center', ha='left', bbox=dict(fc='white', ec='none', pad=1), zorder=5); ax.text(3.75, -3.7, 'Locus of phase current', color=RED, va='center'); return f

@fig('EE362/motor_v_curve')
def mot_v():
    f, ax = canvas(11, 5, (-.8, 16.4), (-3.6, 4.2)); V, h, k = 9, 2.7, 1.0; D = (0, (5, 4)); xs = (7.1, 9, 10.2, 11.4)
    ax.plot([0, 0], [-2.4, 3.2], color=GREY, lw=1.3, ls=D); ax.plot([k * h] * 2, [-2.4, 3.2], color=RED, lw=1.4, ls=D); ax.plot([5.6, 13.4], [-h, -h], color=BLUE, lw=1.4, ls=D); ax.plot([V, 13.4], [0, 0], color=GREY, lw=1.3, ls=D)
    for x in (xs[2], xs[3]): q = np.array([V - x, h]) / h; ax.plot([V, V + q[0] * 2.6], [0, 2.6], color=GREY, lw=1.2, ls=D)
    q = np.array([xs[0] - V, -h]) / h; ax.plot([xs[0], xs[0] + .7 * q[0]], [-h, -h - .7], color=GREY, lw=1.2, ls=D)
    for n, x in enumerate(xs, 1):
        I = k * np.array([h, x - V]); vec(ax, (0, 0), (x, -h), color=BLUE, lw=2); vec(ax, (x, -h), (V, 0), color=PURPLE, lw=2.2); vec(ax, (0, 0), I, color=RED, lw=2.6); ax.text(x + (.35 if n == 1 else .1), -h - .5, '$E_{A%d}$' % n, color=BLUE, ha='center', va='center')
        ax.text(I[0] + .2, I[1] + (.32 if n == 2 else 0), '$I_{A%d}$' % n, color=RED, va='center')
    vec(ax, (0, 0), (V, 0), color=BLUE, lw=3); vec(ax, (0, 0), (k * h, 0), color=RED, lw=3); ax.text(V + .35, .45, r'$V_\phi$', color=BLUE, ha='center', va='center')
    br = lambda x0, x1, y, s: ax.plot([x0, x0, (x0 + x1) / 2, (x0 + x1) / 2, (x0 + x1) / 2, x1, x1], [y - s, y, y, y + s, y, y, y - s], color=INK, lw=1.5)
    br(0, k * h, 3.4, .2); ax.text(k * h / 2, 3.7, r'$\propto P$ (= constant)', ha='center', va='bottom'); ax.plot([13.5, 13.7, 13.7, 13.9, 13.7, 13.7, 13.5], [0, 0, -h / 2, -h / 2, -h / 2, -h, -h], color=INK, lw=1.5); ax.text(14.0, -h / 2, r'$\propto P$ (= constant)', va='center'); return f

def hatch(ax, x, y, step=.32, L=.3, side=1, color=INK, lean=.5):
    """short strokes on one side of a curve: the forbidden side of a limit"""
    s = np.r_[0, np.cumsum(np.hypot(np.diff(x), np.diff(y)))]
    for d in np.arange(step / 2, s[-1], step):
        i = min(np.searchsorted(s, d), len(x) - 1); u = np.array([x[i] - x[i - 1], y[i] - y[i - 1]]); u /= np.hypot(*u); n = np.array([-u[1], u[0]]) * side + lean * u; p = np.array([np.interp(d, s, x), np.interp(d, s, y)]); ax.plot(*zip(p, p + L * n), color=color, lw=1.3)
@fig('EE362/synch_limits')
def limits():
    f, ax = canvas(9.4, 7.2, (-5.2, 5.6), (-1.1, 7.2)); a, S, Pm, R, m = 4.35, 4.87, 4.1, 7.78, .18                       # A = (-a, 0): centre of the circles E = constant
    y = np.linspace(0, Pm, 200); xs = -a + np.sqrt(2 * m * y + m * m); t = np.radians(np.linspace(43, 145, 200)); sx, sy = S * np.cos(t), S * np.sin(t); q = np.radians(np.linspace(0, 47, 200)); rx, ry = -a + R * np.cos(q), R * np.sin(q)
    c1 = np.arccos(((R ** 2 - S ** 2 - a ** 2) / (2 * a)) / S); xr = -a + np.sqrt(R ** 2 - Pm ** 2); lim_l = -np.sqrt(S ** 2 - Pm ** 2)
    px = [*np.linspace(-a + m, a * 0, 2)]; yy = np.linspace(0, Pm, 300); left = np.maximum(-a + np.sqrt(2 * m * yy + m * m), -np.sqrt(S ** 2 - yy ** 2)); right = np.minimum(-a + np.sqrt(R ** 2 - yy ** 2), np.sqrt(S ** 2 - yy ** 2)); ax.fill_betweenx(yy, left, right, color='#e4efe5', lw=0)
    for x, yv, c, s in ((xs, y, PURPLE, 1), (sx, sy, RED, -1), (rx, ry, ORANGE, -1), (np.linspace(-4.3, 3.6, 100), np.full(100, Pm), GREEN, 1)): ax.plot(x, yv, color=c, lw=2.6); hatch(ax, x, yv, side=s, color=c)
    arr(ax, (-a, 0), (4.3, 0), INK, 1.8); arr(ax, (0, -.35), (0, 6.6), INK, 1.8); ax.text(-.2, 6.5, 'Watts', ha='right', va='center'); ax.text(4.4, -.1, 'VARs', ha='left', va='center')
    A, p = np.array([-a, 0]), np.array([1.85, 3.2]); ax.plot(*zip(A, p, (0, 0)), color=BLUE, lw=2.4); ax.plot([0, p[0], p[0]], [p[1], p[1], 0], color=GREY, lw=1.4, ls=(0, (5, 4))); ax.plot(*p, 'o', color=BLUE, ms=9)
    ax.text(p[0] + .22, p[1] + .12, '$P$', color=BLUE, va='center'); angle(ax, A, 1.5, 0, ang(p - A), r'$\delta$', rl=1.8); angle(ax, (0, 0), .9, ang(p), 90, r'$\varphi$', rl=1.2)
    ax.text(-a, -.4, '$A$', ha='center', va='center'); ax.text(0.2, -.4, '$O$', ha='center', va='center'); ax.text(-2.2, -.45, 'Absorb VARs', ha='center', va='center'); ax.text(1.9, -.45, 'Generate VARs', ha='center', va='center')
    note(ax, 'Prime-mover\nlimit', (-3.5, Pm), (-4.2, 5.6), color=GREEN); note(ax, 'Stator heating limit', (S * np.cos(np.radians(77)), S * np.sin(np.radians(77))), (3.6, 6.3), color=RED); ax.text(-2.75, 2.75, 'Practical\nstability limit', color=PURPLE, va='center'); note(ax, 'Rotor\nheating\nlimit', (-a + R * np.cos(.3), R * np.sin(.3)), (4.5, 3.4), color=ORANGE); return f

@fig('EE362/A07_v_curves_motor')
def v_curves():
    f, ax = plot(8.4, 6.4, grid=False); ax.set_xticks([]); ax.set_yticks([]); X = .62; occ = lambda e: .9 * e + .02 * e ** 7   # field current for the voltage e, with saturation
    ax.spines[['left', 'bottom']].set_visible(False)
    for p, l in ((0, 'No load'), (.5, None), (.95, 'Full load')):                                                        # p = Ia at unity power factor = power / V
        e = np.linspace(max(p * X * 1.08, .02), 1.75, 600); d = np.arcsin(np.clip(p * X / e, 0, 1)); I = np.abs(1 - e * np.exp(-1j * d)) / X; keep = (I < (1.55 if p == 0 else 1.6)) & (occ(e) < 1.98); e, I = e[keep], I[keep]
        ax.plot(occ(e), I, color=BLUE, lw=2.8); e0 = np.hypot(1, p * X); ax.plot(occ(e0), p, 'o', color=RED, ms=7, zorder=5)
        if p == 0: note(ax, l, (occ(1.1), .1 / X), (1.45, .1 / X), ha='left'); k = np.argmin(abs(e - 1.45)); note(ax, 'Curvature due to\nmagnetic saturation', (occ(e[k]), I[k]), (1.98, .55), ha='left')
        if l == 'Full load': k = np.argmin(abs(e - .72)); note(ax, l, (occ(e[k]), I[k]), (1.0, 1.42), ha='center')
    x = np.linspace(0, 1.62, 50); u = occ(np.hypot(1, x * X)); ax.plot(u, x, color=RED, lw=1.8, ls=(0, (5, 4))); xu = u[-1]
    ax.set_xlim(0, 2.6); ax.set_ylim(0, 2.15); arr(ax, (0, 0), (2.55, 0), INK, 1.6); arr(ax, (0, 0), (0, 2.1), INK, 1.6); ax.text(2.5, -.05, '$I_f$', ha='center', va='top'); ax.text(-.04, 2.05, '$I_a$', ha='right', va='center')
    ax.text(xu, 1.67, 'Unity power\nfactor', color=RED, ha='center', va='bottom'); arr(ax, (xu - .35, 1.82), (.15, 1.82), INK, 1.5); arr(ax, (xu + .35, 1.82), (2.5, 1.82), INK, 1.5); ax.text(.5, 1.87, 'Lagging power factor', ha='center', va='bottom'); ax.text(2.08, 1.87, 'Leading power factor', ha='center', va='bottom'); return f

# ---------- machine cross-sections ----------
def stator(ax, c=(0, 0), Ro=5, Ri=3.15, n=36, sl=(3.42, 4.05), half=False, fc=STEEL, lw=1.4):
    """slotted stator ring; n slots between the radii sl, the first one at angle 0 (half=True: upper half, slots off the cut)"""
    c = np.array(c); ax.add_patch(Wedge(c, Ro, 0, 180 if half else 360, width=Ro - Ri, fc=fc, ec=INK, lw=lw, zorder=1)); st = 360 / n
    for a in np.arange(st / 2 if half else 0, 180 if half else 360, st):
        r = np.radians(a); u, v = np.array([np.cos(r), np.sin(r)]), np.array([-np.sin(r), np.cos(r)]); w = lambda q: .27 * 2 * np.pi * q / n; o = .09 * Ri * 6.28 / n
        ax.add_patch(Polygon([c + u * (Ri - .02) - v * o, c + u * (sl[0] - .1) - v * o, c + u * sl[0] - v * w(sl[0]), c + u * sl[1] - v * w(sl[1]), c + u * sl[1] + v * w(sl[1]), c + u * sl[0] + v * w(sl[0]), c + u * (sl[0] - .1) + v * o, c + u * (Ri - .02) + v * o], closed=False, fc='white', ec=INK, lw=lw * .8, zorder=1.5, joinstyle='round'))
def ring(ax, c, r0, r1, t0, t1, fc, z=3, lw=1.4): ax.add_patch(Wedge(c, r1, t0, t1, width=r1 - r0, fc=fc, ec=INK, lw=lw, zorder=z))
def disc(ax, c, r, fc, z=2, lw=1.4): ax.add_patch(Circle(c, r, fc=fc, ec=INK, lw=lw, zorder=z))

@fig('EE362/spm')
def spm():
    f, ax = canvas(8, 6.8, (-5.2, 7.2), (-5.2, 5.4)); stator(ax); disc(ax, (0, 0), 3.15, 'white', 1.2); disc(ax, (0, 0), 2.62, STEEL); disc(ax, (0, 0), 1.3, 'white')
    for a, n in ((0, 'N'), (90, 'S'), (180, 'N'), (270, 'S')): ring(ax, (0, 0), 2.62, 3.02, a - 34, a + 34, MAG)
    arr(ax, (0, 0), (5.9, 0), RED, 2.4); arr(ax, (0, 0), P(5.9, 45), BLUE, 2.4); ax.text(6.0, .1, 'd-axis', color=RED, va='bottom', ha='center'); ax.text(*(P(5.9, 45) + (.15, .2)), 'q-axis', color=BLUE, va='bottom', ha='center'); note(ax, 'Magnet', P(2.85, -25), (5.9, -3.8)); return f

@fig('EE362/ipm')
def ipm():
    f, ax = canvas(10, 6.4, (-.3, 14.7), (-3.2, 6.6)); g = '#c3c7cd'
    c = np.array((3.4, 3.2)); disc(ax, c, 3.15, g)
    for a, n in ((0, 'N'), (90, 'S'), (180, 'N'), (270, 'S')): ring(ax, c, 2.78, 3.15, a - 42, a + 42, MAG); ax.text(*(c + P(2.05, a)), n, ha='center', va='center', weight='bold', fontsize=21, zorder=6)
    disc(ax, c, .5, 'white', 5); c = np.array((11, 3.2)); disc(ax, c, 3.15, g)
    for a, out, inn in ((0, 'S', 'N'), (90, 'N', 'S'), (180, 'S', 'N'), (270, 'N', 'S')):
        u, v = P(1, a), P(1, a + 90)
        for s in (-1, 1):                                             # two flat magnets per pole; they form a V that opens outwards
            p0 = c + 1.72 * u + s * .06 * v; p1 = c + 2.05 * u + s * 1.62 * v; w = (p1 - p0) / np.hypot(*(p1 - p0)); n = np.array([-w[1], w[0]]); n = n if n @ u > 0 else -n
            ax.add_patch(Polygon([p0, p1, p1 + .42 * n, p0 + .42 * n], fc=MAG, ec=INK, lw=1.4, zorder=3))
        ax.text(*(c + 2.62 * u), out, ha='center', va='center', weight='bold', fontsize=19, zorder=6); ax.text(*(c + 1.12 * u), inn, ha='center', va='center', weight='bold', fontsize=19, zorder=6)
    disc(ax, c, .5, 'white', 5); box(ax, .1, -1.35, 6.6, .95, 'SPM (Surface Permanent Magnet)', lw=1.5); box(ax, 7.7, -1.35, 6.6, .95, 'IPM (Interior Permanent Magnet)', lw=1.5)
    for x, k, t in ((2.6, MAG, 'Permanent magnet'), (8.6, g, 'Silicon steel plate')): ax.add_patch(Rectangle((x, -2.7), 1.2, .5, fc=k, ec=INK, lw=1.2)); ax.text(x + 1.45, -2.45, t, va='center')
    return f

def barrier(C1, C2, Re, Rs, q, k=4):
    """air barrier between two flux lines (r^2 - Rs^4/r^2) sin(2 a) = C of a 4-pole rotor; it is centred on the axis q (degrees). Returns its outline."""
    def line(C):
        f = lambda r: r ** 2 - Rs ** 4 / r ** 2; a0 = .5 * np.arcsin(min(1, C / f(Re))); a = np.linspace(a0, np.pi / 2 - a0, 80); y = C / np.sin(2 * a); r = np.sqrt((y + np.sqrt(y * y + 4 * Rs ** 4)) / 2); return np.c_[r * np.cos(a), r * np.sin(a)]
    a, b = line(C1), line(C2); t = np.radians(q - 45); M = np.array([[np.cos(t), -np.sin(t)], [np.sin(t), np.cos(t)]]); mid = lambda p, s: p + (0, 0)
    return (M @ np.r_[a, b[::-1]].T).T
def on_q(C, Rs): return np.sqrt((C + np.sqrt(C * C + 4 * Rs ** 4)) / 2)
LEVELS = [(1.15, 2.55), (3.9, 5.05), (6.35, 7.15)]

@fig('EE362/flux-barrier')
def flux_barrier():
    f, ax = canvas(10.4, 6.6, (-6.1, 6.1), (-1.5, 6.4)); stator(ax, Ro=5, Ri=3.27, sl=(3.5, 4.15), half=True, n=36, fc='#c9ccd1'); Rr, Rs = 3.17, 1.05; ax.add_patch(Wedge((0, 0), Rr, 0, 180, width=Rr - Rs, fc=SOFT, ec=INK, lw=1.5, zorder=2))
    for c1, c2 in LEVELS:
        for q in (45, 135): ax.add_patch(Polygon(barrier(c1, c2, 3.09, Rs, q), fc='white', ec=INK, lw=1.4, zorder=3, joinstyle='round'))
        r0, r1 = on_q(c1, Rs), on_q(c2, Rs); u, v = P(1, 45), P(1, 135); h = .62 if c1 < 2 else .6 if c1 < 6 else .38; ax.add_patch(Polygon([r0 * u - h * v, r0 * u + h * v, r1 * u + h * v, r1 * u - h * v], fc='#e03131', ec=INK, lw=1.4, zorder=4))
        if c1 < 6: m = (r0 + r1) / 2; ax.annotate('', (m + .16) * u, (m - .17) * u, arrowprops=dict(arrowstyle='-|>', color='white', lw=2.4, mutation_scale=15, shrinkA=0, shrinkB=0), zorder=7)
    arr(ax, (0, 0), (0, 5.75), INK, 2.2, z=8); arr(ax, (0, 0), P(6.1, 135), INK, 2.2, z=8); ax.text(.25, 5.72, 'along the d-axis the flux\nlines are not obstructed', va='center'); ax.text(-4.0, 5.2, 'along the q-axis the flux\nlines are obstructed', va='center', ha='center')
    q = lambda k, a: P((on_q(LEVELS[k][0], Rs) + on_q(LEVELS[k][1], Rs)) / 2, a)
    for p in (q(0, 141), q(1, 147)): arr(ax, (-2.6, -.6), p, INK, 1.6, z=9, ms=14)
    for p in ((on_q(1.15, Rs) + .25) * P(1, 45) + .4 * P(1, -45), (on_q(3.9, Rs) + .2) * P(1, 45) + .42 * P(1, -45)): arr(ax, (2.0, -.6), p, INK, 1.6, z=9, ms=14)
    ax.text(-2.6, -.95, 'Flux barriers', ha='center', va='center'); ax.text(2.6, -.95, 'Magnets assisting reluctance motor', ha='center', va='center'); return f

@fig('EE362/A07_dq_rotors')
def dq_rotors():
    f, ax = canvas(11.6, 6.4, (-5.6, 18.6), (-6.4, 7.0)); Rr, Rs = 3.05, .75
    for k, cx in enumerate((0, 12)):
        c = np.array((cx, 0)); stator(ax, c, n=36); disc(ax, c, 3.15, 'white', 1.8)
        if k == 0:
            disc(ax, c, Rr, STEEL_SIDE)
            for q in (45, 135, 225, 315):
                for c1, c2 in ((1.3, 2.2), (3.1, 4.0), (4.9, 5.7), (6.6, 7.3)): ax.add_patch(Polygon(barrier(c1, c2, 2.97, Rs, q) + c, fc='white', ec=INK, lw=1.1, zorder=3))
            disc(ax, c, Rs, 'white', 4)
        else:
            t = np.radians(28); pts = []; w = 1.45
            for a in (0, 90, 180, 270): pts += [P(1, a) * w + P(1, a - 90) * w] + [P(Rr, a + b) for b in np.linspace(-28, 28, 16)]
            ax.add_patch(Polygon(np.array(pts) + c, fc=STEEL_SIDE, ec=INK, lw=1.5, zorder=3, joinstyle='round'))
        arr(ax, c, c + (0, 6.0), RED, 2.2, z=8); arr(ax, c, c + P(6.6, 45), BLUE, 2.2, z=8); ax.text(cx + .25, 6.1, '$d$-axis', color=RED, va='center'); ax.text(cx + 4.85, 4.75, '$q$-axis', color=BLUE, va='center'); ax.text(cx, -5.9, '(%s)' % 'ab'[k], ha='center', va='center')
    return f

def two_pole(ax, d, R=3.0, w=1.05, tip=48, foot=.62, fc=STEEL, z=2):
    """salient two-pole rotor with its d axis at the angle d"""
    s = np.sqrt(R * R - 0); a = np.radians(np.linspace(-tip, tip, 40)); arc = np.c_[R * np.cos(a), R * np.sin(a)]; x = arc[-1][0] - foot; yb = arc[-1][1]
    right = [(x, -w), (x, -yb + .15), *arc, (x, yb - .15), (x, w)]; left = [(-p[0], -p[1]) for p in right]; t = np.radians(d); M = np.array([[np.cos(t), -np.sin(t)], [np.sin(t), np.cos(t)]])
    ax.add_patch(Polygon((M @ np.array(right + left).T).T, fc=fc, ec=INK, lw=2, zorder=z, joinstyle='round'))
@fig('EE362/A07_dq_axis')
def dq_axis():
    f, ax = canvas(7.4, 6.8, (-5.9, 6.2), (-4.4, 6.5)); ax.add_patch(Circle((0, 0), 3.4, fc='white', ec=INK, lw=2, zorder=1)); two_pole(ax, 125); D = (0, (5, 4))
    for a in (90, 210, 330, 125, 35): ax.plot(*zip((0, 0), P(3.4, a + 180)), color=GREY, lw=1.3, ls=D, zorder=3)
    for a, n, c, L in ((90, '$a$', PHASE[0], 5.6), (210, '$b$', PHASE[1], 5.3), (330, '$c$', PHASE[2], 5.3), (125, '$d$ axis', INK, 5.5), (35, '$q$ axis', INK, 5.3)):
        arr(ax, (0, 0), P(L, a), c, 2.2, z=5); q = P(L + .42, a); ax.text(*(q + ((.3, .1) if a == 35 else (-.3, .1) if a == 125 else (0, 0))), n, color=c, ha='center', va='center', fontsize=19)
    sweep(ax, 4.3, 90, 125, GREEN); ax.text(*P(4.75, 106), r'$\theta$', color=GREEN, ha='center', va='center', fontsize=20); sweep(ax, 4.0, 150, 200, INK); ax.text(-4.35, 1.1, 'rotation', ha='right', va='center'); return f
@fig('EE362/A07_dq_flux')
def dq_flux():
    f, ax = canvas(8.6, 6.8, (-5.6, 9.4), (-5.2, 5.2)); disc(ax, (0, 0), 4.7, '#c9ccd1', 1); disc(ax, (0, 0), 3.7, 'white', 1.1); two_pole(ax, 90, R=3.5, w=1.15, tip=32, foot=.5, fc='#bcd3ee')
    def loop(ax, s, vert, color, r):                                                             # through the rotor and back in the stator yoke
        t = np.radians(np.linspace(78, -78, 80)); x, y = r * np.cos(t), r * np.sin(t); k = .45; p = np.c_[np.r_[k, k, .6, x, .6, k, k], np.r_[0, 3.4, r * .97, y, -r * .97, -3.4, 0]] * (s, 1)
        if not vert: p = p[:, ::-1]
        ax.plot(*p.T, color=color, lw=3, zorder=4, solid_joinstyle='round')
    for s in (-1, 1): loop(ax, s, True, RED, 4.05); loop(ax, s, False, GREEN, 4.38)
    for s in (-1, 1): arr(ax, (s * .45, 1.6), (s * .45, 2.3), RED, 3, z=5, ms=20); arr(ax, (1.9, s * .45), (2.6, s * .45), GREEN, 3, z=5, ms=20)
    note(ax, 'Direct-axis flux:\niron all the way,\nshort air gap', P(4.05, 50), (5.4, 3.7), color=RED, ha='left'); note(ax, 'Quadrature-axis flux:\nlong path in air', (3.0, -.45), (5.4, -1.2), color=GREEN, ha='left', zorder=6)
    note(ax, 'Stator', P(4.55, -40), (5.4, -3.6), ha='left', zorder=6); ax.text(0, 0, 'Iron\nrotor', ha='center', va='center', zorder=6, bbox=dict(fc='#bcd3ee', ec='none', pad=2)); ax.text(-2.45, 1.55, 'Air', ha='center', va='center', zorder=6); return f

# ---------- phasors of the salient-pole machine: computed from Vt = 1, I, Xd, Xq ----------
def salient(V, I, th, Xd, Xq, Ra=0, gen=True):
    """per unit phasors with V on the real axis, th = lag of the current; motor: E = V - (Ra + jX) I. Returns E, Id, Iq (complex), delta"""
    i = I * np.exp(-1j * np.radians(th)); s = 1 if gen else -1; a = V + s * (Ra + 1j * Xq) * i; d = np.angle(a); u = np.exp(1j * d); iq = (i * np.conj(u)).real * u; id_ = i - iq; return a - s * 1j * Xq * id_ + s * 1j * Xd * id_, id_, iq, d
c2 = lambda z: np.array([z.real, z.imag])
@fig('EE362/salient_generator_phasor')
def sg():
    S, K = 9, 7.4; f, ax = canvas(10.5, 5.6, (-1, 19.2), (-4.2, 6.6)); i = .48; E, d_, q_, d = salient(1, i, 30, 1.95, .82); O = np.zeros(2); A = c2(S + 0j); H = A + S * c2(1.95 * 1j * d_); G = H + S * c2(.82 * 1j * q_)
    ax.plot([S, S], [-1, 6.3], color=LIGHT, lw=1.4); ax.plot([S, 18.6], [0, 0], color=LIGHT, lw=1.4)
    vec(ax, O, G, color=BLUE, lw=3); vec(ax, O, A, color=BLUE, lw=3); vec(ax, A, H, color=PURPLE); vec(ax, H, G, color=PURPLE); I = c2(d_ + q_) * K; vec(ax, O, I, color=RED, lw=3); vec(ax, O, c2(d_) * K, color=RED, lw=2); vec(ax, c2(d_) * K, I, color=RED, lw=2)
    dd = np.degrees(d); angle(ax, O, 2.9, 0, dd, r'$\delta$', rl=3.3); angle(ax, O, 1.9, -30, 0, r'$\varphi$', rl=2.35)
    ax.text(-.4, 0, '$O$', ha='center', va='center'); ax.text(S + .35, -.5, '$A$', ha='center', va='center'); ax.text(H[0] + .4, H[1] - .1, '$H$', ha='center', va='center'); ax.text(G[0] + .1, G[1] + .5, '$G$', ha='center', va='center')
    m = .72 * G; ax.text(m[0] - .4, m[1] + .55, '$E_o$', color=BLUE, ha='center', va='center'); ax.text(5.6, -.5, '$E_t$', color=BLUE, ha='center', va='center'); m = (A + H) / 2; ax.text(m[0] + .45, m[1] - .5, '$I_dX_d$', color=PURPLE, ha='center', va='center'); m = (H + G) / 2; ax.text(m[0] + .3, m[1] + .2, '$I_qX_q$', color=PURPLE, va='center')
    ax.text(I[0] + .3, I[1], '$I$', color=RED, va='center'); m = c2(d_) * K / 2; ax.text(m[0] - .4, m[1] - .1, '$I_d$', color=RED, ha='right', va='center'); m = c2(d_ + .5 * q_) * K; ax.text(m[0] + .3, m[1] - .5, '$I_q$', color=RED, ha='center', va='center'); return f
@fig('EE362/salient_motor_phasor')
def sm():
    S = 11; f, ax = canvas(10, 5.6, (-1, 13), (-4, 4.4)); E, d_, q_, d = salient(1, 1, 52, .55, .357, gen=False); r = np.exp(-1j * d); E, d_, q_, V = E * r, d_ * r, q_ * r, r; K = 3.5; O = np.zeros(2); D = (0, (6, 4)); e, v, I = c2(E) * S, c2(V) * S, c2(d_ + q_) * K
    vec(ax, O, v, color=BLUE, lw=3); vec(ax, O, e, color=BLUE, lw=3); x = c2(E + 1j * .55 * d_) * S; vec(ax, e, x, color=PURPLE, ls='--', lw=2.2); vec(ax, x, v, color=PURPLE, ls='--', lw=2.2); vec(ax, O, I, color=RED, lw=3); vec(ax, O, c2(q_) * K, color=RED, lw=2.2); vec(ax, O, c2(d_) * K, color=RED, lw=2.2, ls='--')
    ax.plot([I[0], I[0], 0], [0, I[1], I[1]], color=GREY, lw=1.4, ls=(0, (1, 2.5))); a = ang(I); dd = ang(v); sweep(ax, 4.0, 0, dd); ax.text(*P(4.5, dd / 2), r'$\delta$', ha='center', va='center'); sweep(ax, 1.5, dd, a); ax.text(*P(1.95, -12), r'$\theta$', ha='center', va='center'); sweep(ax, 2.35, 0, a * .98); ax.text(*P(2.75, a * .42), r'$\varphi$', ha='center', va='center')
    ax.text(*(.62 * v + (-.2, .5)), '$V_s$', color=BLUE, ha='center', va='center'); ax.text(.82 * e[0], .45, '$E_f$', color=BLUE, ha='center', va='center'); ax.text((e[0] + x[0]) / 2, -.55, '$I_d\\,jX_d$', color=PURPLE, ha='center', va='center'); ax.text(x[0] + .25, v[1] / 2, '$I_q\\,jX_q$', color=PURPLE, va='center')
    ax.text(I[0] + .25, .4 - .85, '$I_q$', color=RED, ha='left', va='center'); ax.text(-.3, I[1], '$I_d$', color=RED, ha='right', va='center'); ax.text(I[0] + .3, I[1] - .1, '$I_s$', color=RED, va='center'); return f
@fig('EE362/salient_phasor')
def sr():
    S = 8.8; f, ax = canvas(10.5, 5.4, (-1.2, 17), (-7, 2.2)); Ra, Xd, Xq = .1, 1.05, .68; E, d_, q_, d = salient(1, .75, 22, Xd, Xq, Ra); r = np.exp(-1j * d); E, d_, q_, V = E * r, d_ * r, q_ * r, r; K = 7.4; O = np.zeros(2); D = (0, (6, 4)); e, v, I = c2(E) * S, c2(V) * S, c2(d_ + q_) * K
    a = v + c2(Ra * (d_ + q_)) * S; b = a + c2(1j * Xd * d_) * S; ax.plot([e[0], e[0] + 2.2], [0, 0], color=GREY, lw=1.4, ls=D); ax.plot([0, 0], [I[1], -6.7], color=GREY, lw=1.4, ls=D)
    vec(ax, O, e, color=BLUE, lw=3); vec(ax, O, v, color=BLUE, lw=3); [vec(ax, p, q, color=PURPLE) for p, q in ((v, a), (a, b), (b, e))]; vec(ax, O, I, color=RED, lw=3); vec(ax, O, c2(q_) * K, color=RED, lw=3); vec(ax, O, c2(d_) * K, color=RED, lw=3); ax.plot([0, I[0], I[0]], [I[1], I[1], 0], color=GREY, lw=1.4, ls=D)
    dv, di = ang(v), ang(I); sweep(ax, 2.6, 0, dv); ax.text(*P(3.0, dv / 2), r'$\delta$', ha='center', va='center'); sweep(ax, 3.2, dv, di); ax.text(*P(3.65, (dv + di) / 2), r'$\phi$', ha='center', va='center')
    ax.text(I[0], .5, r'$\hat I_q$', color=RED, ha='center', va='center'); ax.text(e[0] - .2, .55, r'$\hat E_{af}$', color=BLUE, ha='center', va='center'); ax.text(-.3, I[1], r'$\hat I_d$', color=RED, ha='right', va='center'); ax.text(I[0] - .15, I[1] - .5, r'$\hat I_a$', color=RED, ha='center', va='center'); ax.text(v[0] + .1, v[1] + .55, r'$\hat V_a$', color=BLUE, ha='center', va='center')
    note(ax, r'$\hat I_aR_a$', (v + a) / 2, ((v + a)[0] / 2 - .3, a[1] - 1.1), color=PURPLE); ax.text((a[0] + b[0]) / 2 + .3, b[1] - .55, r'$j\hat I_dX_d$', color=PURPLE, ha='center', va='center'); ax.text(e[0] + .25, b[1] / 2, r'$j\hat I_qX_q$', color=PURPLE, va='center')
    ax.text(e[0] + 2.3, .55, 'Quadrature\naxis', ha='center', va='bottom' if False else 'center'); ax.text(.25, -6.3, 'Direct axis', va='center'); return f

@fig('EE362/power_salient')
def ps():
    f, ax = plt.subplots(figsize=(10, 6.6)); ax.axis('off'); d = np.linspace(-180, 180, 721); r = np.radians(d); A, B = 1, .25; a, b = A * np.sin(r), B * np.sin(2 * r); p = a + b
    ax.plot(d, a, color=BLUE, lw=2.4); ax.plot(d, b, color=ORANGE, lw=2.4); ax.plot(d, p, color=RED, lw=3.4); axis(ax, '$P$', r'$\delta$', x=(-185, 205), y=(-1.15, 1.2))
    for x, t, up in ((-180, r'$-180^\circ$', 0), (-90, r'$-90^\circ$', 0), (90, r'$90^\circ$', 0), (180, r'$180^\circ$', 0)): ax.plot([x, x], [-.02, .02], color=INK, lw=1.4); ax.text(x + (4 if x == 180 else -4), -.05, t, bbox=dict(fc='white', ec='none', pad=.5), zorder=1, ha='left' if x == 180 else 'right', va='top')
    ax.text(6, -.05, '0', ha='left', va='top'); note(ax, 'Resultant = $P$', (62, p[(62 + 180) * 2]), (118, 1.24), color=RED, ha='left'); note(ax, r'$\dfrac{E_{af}V_{EQ}}{X_{dT}}\,\sin\delta$', (128, np.sin(np.radians(128))), (165, .93), color=BLUE, ha='left'); note(ax, r'$\dfrac{V_{EQ}^2(X_{dT}-X_{qT})}{2X_{dT}X_{qT}}\,\sin 2\delta$', (118, B * np.sin(np.radians(236))), (118, -.62), color=ORANGE); ax.set_xlim(-215, 265); return f

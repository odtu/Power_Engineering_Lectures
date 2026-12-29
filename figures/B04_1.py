"""Package B04, EE361/16 DC machines"""
from B04_lib import *
from matplotlib.patches import Ellipse

# ---------- review: torque from inductance ----------
def icons(ax, ths, kind):
    """small rotor pictures above the curve at the angles ths"""
    for th in ths:
        q = ax.inset_axes([th - .52, 1.22, 1.04, .62], transform=ax.get_xaxis_transform()); q.set_xlim(-1.7, 1.7); q.set_ylim(-1.05, 1.05); q.set_aspect('equal'); q.axis('off')
        d = np.degrees(th)
        for k in (-1, 1): q.add_patch(Rectangle((k * 1.32 - .3, -.42), .6, .84, fc=STEEL, ec=INK, lw=1.2))
        if kind == 'L': q.add_patch(Ellipse((0, 0), 1.86, .8, angle=d, fc=STEEL_TOP, ec=INK, lw=1.4))
        else:
            q.add_patch(Circle((0, 0), .9, fc=STEEL_TOP, ec=INK, lw=1.4)); a = th + np.pi / 2
            for s in (1, -1): sign(q, s * .7 * np.cos(a), s * .7 * np.sin(a), s, r=.2)
            q.annotate('', (.62 * np.cos(th), .62 * np.sin(th)), (-.62 * np.cos(th), -.62 * np.sin(th)), arrowprops=dict(arrowstyle='-|>', color=BLUE, lw=1.8, mutation_scale=11, shrinkA=0, shrinkB=0))
def inductance(kind):
    t = np.linspace(-.12 * np.pi, 1.12 * np.pi, 800); f, (a, b) = plt.subplots(2, 1, figsize=(8.4, 7), gridspec_kw=dict(hspace=.3)); f.subplots_adjust(top=.76)
    y = .62 + .3 * np.cos(2 * t) if kind == 'L' else .85 * np.cos(t); d = -.85 * np.sin(2 * t) if kind == 'L' else -.85 * np.sin(t)
    for ax, q, c, n in ((a, y, PURPLE, '$L$' if kind == 'L' else '$M$'), (b, d, ORANGE, '$T$')): ax.plot(t, q, color=c); axes0(ax, 1.2 * np.pi, 1.12, '', n, x0=-.12 * np.pi, y0=-1, yc=c); ax.set_xlim(-.6, 1.24 * np.pi); ax.set_ylim(-1.02 if kind != 'L' or ax is b else -.1, 1.15); ax.text(1.22 * np.pi, 0, r'$\theta$', va='center')
    for x, s in ((np.pi / 2, '90°'), (np.pi, '180°')): b.annotate(s, (x, 0), (4, 5 if (kind == 'L') == (x > 2) else -5), textcoords='offset points', ha='left', va='bottom' if (kind == 'L') == (x > 2) else 'top'); [dash(q, [x, x], [-.95 if q is b or kind != 'L' else 0, .95], LIGHT) for q in (a, b)]
    icons(a, (0, np.pi / 2, np.pi), kind)
    if kind == 'L': b.text(np.pi / 4, .32, 'back to\nalignment', ha='center', va='center', color=ORANGE, fontsize=15)
    else: b.text(np.pi / 2 - .1, -.36, 'largest at 90°', ha='center', va='center', color=ORANGE, fontsize=15)
    return f
@fig('EE361/B04_reluctance_torque')
def rel(): return inductance('L')
@fig('EE361/B04_mutual_torque')
def mut(): return inductance('M')

@fig('EE361/B04_coupling')
def coupling():
    f, ax = canvas(9, 6, (0, 12), (0, 8)); X = (.1, 4.6, 9.1); W = 2.8
    for x, t, s, c in zip(X, ('Electrical', 'Coupling', 'Mechanical'), ('$R,\\ L$', 'magnetic field\n$W\'_{mag}$', '$M,\\ B,\\ K$'), (BLUE, INK, ORANGE)): box(ax, x, 3, W, 2.6, '', color=c); ax.text(x + W / 2, 4.95, t, ha='center', va='center', fontweight='bold', color=c); ax.text(x + W / 2, 3.95, s, ha='center', va='center', color=c)
    for x, a, b, ca, cb in ((2.9, '$i$', '$e$', RED, BLUE), (7.4, '$T$', r'$\omega$', ORANGE, INK)): vec(ax, (x + .05, 4.9), (x + 1.65, 4.9), color=ca); ax.text(x + .82, 5.25, a, color=ca, ha='center'); vec(ax, (x + 1.65, 3.7), (x + .05, 3.7), color=cb); ax.text(x + .82, 3.45, b, color=cb, ha='center', va='top')
    vec(ax, (1.5, 7.3), (1.5, 5.65), color=BLUE); ax.text(1.75, 6.7, '$V_o$', color=BLUE); vec(ax, (10.5, 7.3), (10.5, 5.65), color=ORANGE); ax.text(10.75, 6.7, 'load', color=ORANGE)
    vec(ax, (1.5, 2.95), (1.5, 1.6), color=GREY, lw=2); ax.text(1.5, 1.4, 'heat $i^2R$', color=GREY, ha='center', va='top'); vec(ax, (10.5, 2.95), (10.5, 1.6), color=GREY, lw=2); ax.text(10.5, 1.4, 'friction', color=GREY, ha='center', va='top'); return f

# ---------- force on a wire ----------
@fig('EE361/B04_wire_force')
def wire_force():
    """wire above a magnet: current to the right, field up, so the force points to the viewer"""
    f, ax = canvas(8.4, 6.4, (-1.6, 9), (-1.2, 6.9)); D = np.array((1.9, 1.3)); solid(ax, [(1, 0), (6, 0), (6, 1.5), (1, 1.5)], depth=tuple(D)); ax.text(3.5, .75, 'N', ha='center', va='center', fontsize=26, fontweight='bold', zorder=5)
    top = lambda u, v: np.array((1 + 5 * u, 1.5)) + v * D; y = 3.3; m = .5
    for u in (.08, .29, .5, .71, .92):
        for v in (.85, .15): p = top(u, v); ax.annotate('', p + (0, 3.1), p, arrowprops=dict(arrowstyle='-|>', color=BLUE, lw=1.7, mutation_scale=14, shrinkA=0, shrinkB=0), zorder=2.6 if v > .5 else 4)
    a, b = np.array((1, 1.5)) + m * D, np.array((6, 1.5)) + m * D; h = 1.55; cylinder(ax, -.7, 8.4, a[1] + h, .17, fc='#e8a35c', end='#f3c79a', z=3)
    q = a[1] + h; ax.annotate('', (.75, q + .55), (-.75, q + .55), arrowprops=dict(arrowstyle='-|>', color=RED, lw=3, mutation_scale=22, shrinkA=0, shrinkB=0)); ax.text(0, q + .8, '$I$', color=RED, ha='center', fontsize=21)
    s = np.array(((a[0] + b[0]) / 2, q)); e = s - 1.5 * D * .8; ax.annotate('', e, s, arrowprops=dict(arrowstyle='-|>', color=ORANGE, lw=4.5, mutation_scale=28, shrinkA=0, shrinkB=0), zorder=6); ax.text(e[0] - .15, e[1] + .35, '$F$', color=ORANGE, ha='right', fontsize=22, zorder=7, bbox=dict(fc='white', ec='none', pad=1.5))
    ax.text(8.15, 5.7, '$B$', color=BLUE, fontsize=21); ax.annotate('', (b[0], q - .5), (a[0], q - .5), arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=1.3, mutation_scale=13, shrinkA=0, shrinkB=0), zorder=5); ax.text(a[0] + 4.1, q - .5, '$l$', ha='center', va='center', fontsize=20, zorder=6, bbox=dict(fc='white', ec='none', pad=2)); return f

# ---------- machine cross-section ----------
@fig('EE361/B04_section_parts')
def section_parts():
    f, ax = canvas(9.4, 7, (-6.3, 6.3), (-4.3, 4.6)); dc_section(ax, comm=True)
    for t, p, q, c, h in (('Stator structure\n(yoke and poles)', (-2.55, 2.1), (-4.3, 3.6), INK, 'right'), ('Field winding', (2.75, 1.1), (4.2, 2.7), '#8a4b10', 'left'), ('Armature winding', (1.38, .6), (4.2, .0), RED, 'left'), ('Rotor structure', (-1.1, -.6), (-4.1, -2.6), INK, 'right'), ('Commutator', (.5, -.55), (4.2, -2.9), COPPER, 'left'), ('Brush', (0, 1.1), (1.6, 4.25), INK, 'left')):
        ax.annotate(t, p, q, color=c, ha=h, va='center', arrowprops=dict(arrowstyle='-', color=c, lw=1.3), zorder=9)
    return f
def loop3d(ax, r=2.3, D=(2.6, 1.9), z=3): return np.array([(-r, 0), (r, 0), (r + D[0], D[1]), (-r + D[0], D[1])])
@fig('EE361/B04_coil_area')
def coil_area():
    """the loop facing the field: a rectangle 2r wide and L long"""
    f, ax = canvas(9, 6, (-3.6, 6.2), (-1.7, 5)); q = loop3d(ax); ax.add_patch(Polygon(q, fc=BLUE, alpha=.13, lw=0, zorder=2)); ax.add_patch(Polygon(q, fc='none', ec='#8a4b10', lw=6.5, joinstyle='round', zorder=3)); ax.add_patch(Polygon(q, fc='none', ec=COPPER, lw=4.2, joinstyle='round', zorder=3.1))
    for u in (.12, .37, .63, .88):
        for v in (.8, .25): p = q[0] + u * (q[1] - q[0]) + v * (q[3] - q[0]); ax.plot([p[0], p[0]], [p[1] - 1.45, p[1]], color=BLUE, lw=1.5, ls=(0, (3, 3)), zorder=1.5); ax.annotate('', p + (0, 1.9), p, arrowprops=dict(arrowstyle='-|>', color=BLUE, lw=1.8, mutation_scale=15, shrinkA=0, shrinkB=0), zorder=4)
    dim(ax, -2.3, 2.3, -.42, '', above=False); ax.text(0, -.42, '$2r$', ha='center', va='center', bbox=dict(fc='white', ec='none', pad=2), zorder=6); a, b = q[1] + (.45, -.1), q[2] + (.45, -.1); ax.annotate('', b, a, arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=1.2, mutation_scale=12, shrinkA=0, shrinkB=0)); ax.text(*((a + b) / 2 + (.3, -.25)), '$L$', ha='left')
    ax.text(-2.75, 2.7, r'$\hat{B}$', color=BLUE, fontsize=21); ax.text(1.3, .95, 'area $2rL$', ha='center', va='center', fontsize=20, zorder=5, bbox=dict(fc='white', ec='none', alpha=.85, pad=2)); return f
@fig('EE361/B04_flux_voltage')
def flux_voltage():
    t = np.linspace(0, 2 * np.pi, 800); f, (a, b) = waves(2, w=8.6, h=3); f.subplots_adjust(top=.82); a.plot(t, np.cos(t), color=PURPLE); b.plot(t, np.sin(t), color=BLUE); axis(a, r'$\Phi$', r'$\omega t$', y=(-1, 1), color=PURPLE); axis(b, '$V_{coil}$', r'$\omega t$', y=(-1, 1), color=BLUE)
    a.annotate(r'$\Phi_{max}$', (0, 1), (34, 6), textcoords='offset points', color=PURPLE, va='center')
    for x in (np.pi / 2, np.pi, 1.5 * np.pi): [dash(q, [x, x], [-1, 1], LIGHT) for q in (a, b)]
    b.annotate(r'$N\omega\Phi_{max}$', (np.pi / 2, 1), (16, 2), textcoords='offset points', color=BLUE, va='center')
    for x, s in ((np.pi / 2, r'$\frac{\pi}{2}$'), (np.pi, r'$\pi$'), (1.5 * np.pi, r'$\frac{3\pi}{2}$'), (2 * np.pi, r'$2\pi$')): b.annotate(s, (x, 0), (-6 if x == np.pi else 7, -5), textcoords='offset points', ha='right' if x == np.pi else 'left', va='top')
    for x in np.arange(5) * np.pi / 2:                                # the loop seen from its end: field up, turned by x from the horizontal
        q = a.inset_axes([x - .42, 1.26, .84, .38], transform=a.get_xaxis_transform()); q.set_xlim(-1, 1); q.set_ylim(-1, 1); q.set_aspect('equal'); q.axis('off'); u = np.array((np.cos(x), np.sin(x))) * .72
        for k in (-.6, 0, .6): q.annotate('', (k, .98), (k, -.98), arrowprops=dict(arrowstyle='-|>', color=BLUE, lw=.9, mutation_scale=7, alpha=.6, shrinkA=0, shrinkB=0))
        q.plot([-u[0], u[0]], [-u[1], u[1]], color='#8a4b10', lw=3.2); [q.add_patch(Circle(k * u, .2, fc=COPPER if k > 0 else 'white', ec='#8a4b10', lw=1.6, zorder=5)) for k in (1, -1)]
    return f
@fig('EE361/B04_mean_voltage')
def mean_voltage():
    t = np.linspace(0, 2 * np.pi, 900); f, ax = waves(1, w=8.6, h=5); y = abs(np.sin(t)); m = 2 / np.pi; ax.plot(t, y, color=BLUE); shade(ax, t, np.minimum(y, m), color=BLUE, alpha=.12); ax.fill_between(t, y, m, where=y > m, color=ORANGE, alpha=.45, lw=0); ax.fill_between(t, y, m, where=y < m, color=ORANGE, alpha=.18, lw=0, hatch='//', edgecolor=ORANGE)
    axis(ax, '$V_{brush}$', y=(0, 1), color=BLUE); ax.plot([0, 2 * np.pi], [m, m], color=RED); ymark(ax, 1, '$E_{max}$', x1=np.pi / 2); ymark(ax, m, '$E_{av}$', color=RED); xmarks(ax, {np.pi: r'$\pi$', 2 * np.pi: r'$2\pi$'}); ax.text(np.pi / 2, .3, 'area under the arch = 2', ha='center', va='center', color=BLUE, fontsize=16); ax.text(1.5 * np.pi, .3, r'area $\pi\cdot\frac{2}{\pi}$ = 2', ha='center', va='center', color=RED, fontsize=16); return f

# ---------- four ways to more torque ----------
@fig('EE361/B04_torque_b')
def torque_b():
    f, ax = plt.subplots(figsize=(5, 3.7)); h = np.linspace(0, 1, 300); b = 1.55 * np.tanh(4.2 * h) + .28 * h; ax.plot(h, b, color=BLUE, lw=3); axes0(ax, 1.12, 2.15, 'field current', '$B$', yc=BLUE); ax.text(.97, 1.42, 'iron saturates', ha='right', va='top', color=BLUE); dash(ax, [0, 1], [1.75, 1.75]); ax.text(-.02, 1.72, '1.5–2 T', ha='right', va='center', fontsize=15); ax.set_xlim(-.27, 1.16); ax.set_ylim(-.35, 2.2); return f
@fig('EE361/B04_torque_i')
def torque_i():
    f, ax = plt.subplots(figsize=(5, 3.7)); i = np.linspace(0, 2, 300); ax.plot(i, i, color=ORANGE, lw=3); ax.plot(i, i ** 2, color=RED, lw=3); axes0(ax, 2.6, 4.4, '', '', xc=INK); ax.text(1.5, -.55, 'current / rated', ha='center', va='top'); dash(ax, [1, 1], [0, 1]); dash(ax, [2, 2], [0, 4]); ax.text(1.95, 3.95, r'heat $\propto I^2$', color=RED, ha='right', va='center'); ax.text(2.06, 2, 'torque', color=ORANGE, va='center')
    for x in (1, 2): ax.text(x, -.12, str(x), ha='center', va='top')
    for y, c in ((4, RED),): ax.text(2.06, y, '×4', color=c, va='center')
    ax.set_xlim(-.1, 2.75); ax.set_ylim(-1.1, 4.5); return f
def rotors(k_l, k_r, t1, t2):
    f, ax = canvas(5, 3.7, (-.6, 7.4), (-.4, 5.5)); r, l = .8, 1.3; y = 2.4; cylinder(ax, .2, .2 + l, y, r); ax.text(.2 + l / 2, .15, '$T$', ha='center', color=ORANGE, fontsize=20); x = 3.3 if k_l > 1 else 3.6
    cylinder(ax, x, x + l * k_l, y, r * k_r); ax.text(x + l * k_l / 2, .15 if k_r == 1 else -.2, t2, ha='center', color=ORANGE, fontsize=20, va='baseline')
    if k_l > 1: dim(ax, .2, .2 + l, 3.55, '$l$'); dim(ax, x, x + k_l * l, 3.55, '$2l$')
    else: ax.set_ylim(-.6, 5.3); [(ax.plot([q, q + .35 * R + .3], [y + k * R] * 2, color=GREY, lw=1.2, ls=(0, (3, 3)), zorder=9), ax.annotate('', (q + .35 * R + .2, y + R), (q + .35 * R + .2, y), arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=1.2, mutation_scale=11, shrinkA=0, shrinkB=0), zorder=9), ax.text(q + .35 * R + .3, y + R * .5, n, va='center', zorder=9)) for q, R, n in ((.2 + l, r, '$r$'), (x + l, 2 * r, '$2r$')) for k in (0, 1)]
    return f
@fig('EE361/B04_torque_l')
def torque_l(): return rotors(2, 1, '', '$2T$')
@fig('EE361/B04_torque_r')
def torque_r(): return rotors(1, 2, '', '$4T$')

# ---------- ripple ----------
@fig('EE361/B04_ripple')
def ripple():
    """n equal coils in series, spread over 180 degrees: sum of |sin|, divided by its mean 2n/pi"""
    t = np.linspace(0, 360, 7201); f, (a, b) = plt.subplots(2, 1, figsize=(8.4, 7.4), gridspec_kw=dict(height_ratios=[1.5, 1], hspace=.42))
    for n, c in ((1, LIGHT), (2, ORANGE), (4, BLUE), (12, RED)):
        y = sum(abs(np.sin(np.radians(t) - k * np.pi / n)) for k in range(n)) * np.pi / 2 / n; a.plot(t, y, color=c, lw=2.8, zorder=2 + n); p = np.ptp(y); q = np.pi / 2 / n * np.tan(np.pi / 4 / n); assert abs(p - q) < 1e-3; print(n, 'coils: ripple', round(100 * p, 2), '%')
    a.set_xlim(0, 360); a.set_ylim(0, 1.68); a.set_xticks(range(0, 361, 90)); a.set_xlabel('Rotor angle (°)'); a.set_ylabel('$T$ / mean'); a.legend([f'{n} coil{"s" * (n > 1)}' for n in (1, 2, 4, 12)], ncol=4, loc='lower center', bbox_to_anchor=(.5, 1.0), frameon=False, handlelength=1.3, columnspacing=1.4, fontsize=16)
    n = np.arange(1, 17); r = 100 * np.pi / 2 / n * np.tan(np.pi / 4 / n); b.semilogy(n, r, 'o', color=INK, ms=7); x = np.linspace(1, 16, 200); b.semilogy(x, 100 * np.pi ** 2 / 8 / x ** 2, color=GREY, lw=1.6, ls=(0, (5, 4))); b.set_xlabel('Number of coils $n$'); b.set_ylabel('Ripple (%)'); b.set_yticks([1, 10, 100], ['1', '10', '100']); b.set_ylim(.35, 250); b.set_xticks([1, 2, 4, 8, 12, 16]); b.minorticks_off()
    b.text(6.2, 11, r'$\approx\pi^2/8n^2$', color=GREY); [(q.spines[['top', 'right']].set_visible(False), q.grid(color=SOFT), q.set_axisbelow(True)) for q in (a, b)]; return f

# ---------- commutation ----------
@fig('EE361/B04_commutation_steps')
def commutation_steps():
    """one coil between two commutator segments while the brush passes. Each of the two paths brings the current I_c"""
    f, axs = plt.subplots(3, 1, figsize=(7.4, 8.6), gridspec_kw=dict(hspace=.06))
    for ax, s, n, i in zip(axs, (0, .5, 1), ('before', 'short-circuited', 'after'), (1, 0, -1)):
        ax.set_xlim(-.4, 11.2); ax.set_ylim(-.75, 3.35); ax.set_aspect('equal'); ax.axis('off'); W = 1.8; x0 = 1.0; hot = int(s == .5)
        for k in range(3): ax.add_patch(Rectangle((x0 + k * W, .75), W - .12, .5, fc=COPPER, ec=INK, lw=1.4))
        c = [x0 + k * W + (W - .12) / 2 for k in range(3)]; mid = lambda k: (c[k] + c[k + 1]) / 2
        for k in range(2):
            m = mid(k); col = RED if k == 0 else INK; ax.plot([c[k], c[k], m - .5], [1.25, 1.9, 1.9], color=col, lw=2.4); ax.plot([m + .5, c[k + 1], c[k + 1]], [1.9, 1.9, 1.25], color=col, lw=2.4)
            u = np.linspace(0, 3 * np.pi, 120); ax.plot(m - .5 + u / (3 * np.pi), 1.9 + .28 * abs(np.sin(u)), color=col, lw=2.4)
        ax.plot([x0 - .75, c[0]], [1.9, 1.9], color=INK, lw=2.4); ax.plot([c[2], c[2] + 1.4], [1.9, 1.9], color=INK, lw=2.4)
        b = c[1] - .84 - s * W; b = {0: c[1] - .84, .5: mid(0) - .84, 1: c[0] - .84}[s]; ax.add_patch(Rectangle((b, .16), W - .12, .56, fc='#555555', ec=INK, lw=1.4)); ax.annotate('', (b + .84, -.62), (b + .84, .14), arrowprops=dict(arrowstyle='-|>', color=RED, lw=2.4, mutation_scale=18, shrinkA=0, shrinkB=0)); ax.text(b + 1.05, -.42, '$2I_c$', color=RED, ha='left', va='center')
        if i: ax.annotate('', (mid(0) + i * .55, 2.55), (mid(0) - i * .55, 2.55), arrowprops=dict(arrowstyle='-|>', color=RED, lw=2.6, mutation_scale=19, shrinkA=0, shrinkB=0)); ax.text(mid(0), 2.98, '$i=+I_c$' if i > 0 else '$i=-I_c$', color=RED, ha='center', va='center')
        else: ax.text(mid(0), 2.62, '$i\\rightarrow 0$', color=RED, ha='center', va='center')
        ax.text(8.3, 1.9, n, ha='left', va='center', fontweight='bold')
        if s == 0: ax.annotate('', (9.6, .85), (7.9, .85), arrowprops=dict(arrowstyle='-|>', color=GREY, lw=2, mutation_scale=16)); ax.text(8.75, .62, 'rotation', color=GREY, ha='center', va='top', fontsize=15)
    return f
def commutate(beta, n=200000, e=0.):
    """L di/dt + R_b [(I+i)/(1-x) - (I-i)/x] = -e, x = t/T: brush contact resistance shared by the two contact areas; beta = R_b T / L"""
    from scipy.integrate import solve_ivp
    g = lambda x, i: -beta * ((1 + i) / (1 - x) - (1 - i) / x) - e
    x0, x1 = 1e-6, 1 - 1e-5; s = solve_ivp(g, (x0, x1), [1 - 2 * x0], method='Radau', rtol=1e-8, atol=1e-10, dense_output=True); x = np.linspace(x0, x1, 4000); return x, s.sol(x)[0]
@fig('EE361/B04_commutation')
def commutation():
    n, D, wb, Lc, Ic = 1500, .1, .010, 60e-6, 12.5; v = np.pi * D * n / 60; T = wb / v; Rb = 1. / (2 * Ic); beta = Rb * T / Lc; print('T_c ms', T * 1e3, 'beta', beta, 'reactance voltage', Lc * 2 * Ic / T)
    f, ax = plot(8.2, 6.6, 'Time / commutation time $T_c$', 'Coil current $i\\,/\\,I_c$'); x = np.linspace(0, 1, 5); ax.plot([-.25, 0], [1, 1], color=RED); ax.plot([1, 1.3], [-1, -1], color=RED); ax.plot(x, 1 - 2 * x, color=GREEN); q, i = commutate(beta); ax.plot(q, i, color=RED); ax.plot([1, 1], [i[-1], -1], color=RED, ls=(0, (2, 2))); q2, i2 = commutate(beta / 3); ax.plot(q2, i2, color=ORANGE); ax.plot([1.0, 1.0], [i2[-1], -1], color=ORANGE, lw=1.6, ls=(0, (2, 2)))
    print('left at the end', i[-1], i2[-1]); ax.axvspan(0, 1, color=GREY, alpha=.09, lw=0); ax.axhline(0, color=INK, lw=1); ax.set_xlim(-.25, 1.3); ax.set_ylim(-1.2, 1.25); ax.set_yticks([-1, 0, 1]); ax.set_xticks([0, .5, 1])
    note(ax, 'ideal, or with interpoles', (.7, -.4), (.36, -.82), GREEN); note(ax, 'with coil inductance', (.75, np.interp(.75, q, i)), (.2, -.3), RED); note(ax, 'three times the speed', (.55, np.interp(.55, q2, i2)), (.62, 1.1), ORANGE); note(ax, 'spark', (1.0, (i2[-1] - 1) / 2), (1.17, -.1), PURPLE); return f

# ---------- machine constant ----------
@fig('EE361/B04_pole_flux')
def pole_flux():
    """air-gap flux density along the circumference; the mean over a pole pitch is the pole flux over its area"""
    f, ax = plt.subplots(figsize=(8.6, 6.2)); x = np.linspace(-.12, 2.12, 3000); g = lambda u: np.clip((.36 - abs(u - .5)) / .1 + .5, 0, 1); b = np.where(x < 0, -g(x + 1), np.where(x < 1, g(x), -g(x - 1))); m = np.mean(g(np.linspace(0, 1, 20001)))
    ax.plot(x, b, color=BLUE, lw=3); shade(ax, x[(x >= 0) & (x <= 1)], b[(x >= 0) & (x <= 1)], color=BLUE, alpha=.15); axes0(ax, 2.25, 1.25, '', '$B$', x0=-.12, y0=-1.1, yc=BLUE); ax.text(2.27, 0, 'position', va='center'); dash(ax, [0, 1], [m, m], RED, 2.2); ax.text(-.03, m, '$B_{av}$', color=RED, ha='right', va='center'); ax.text(.5, .35, r'area $\times\ l=\Phi_{pp}$', ha='center', va='center', color=BLUE)
    for k, t in ((.5, 'N'), (1.5, 'S')): ax.add_patch(Rectangle((k - .34, 1.45), .68, .36, fc=STEEL, ec=INK, lw=1.6)); ax.text(k, 1.63, t, ha='center', va='center', fontweight='bold')
    dim(ax, 0, 1, -1.12, r'pole pitch $\dfrac{2\pi r}{p}$', above=False); dash(ax, [1, 1], [-1.2, 0]); dash(ax, [0, 0], [-1.2, 0]); sign(ax, .62, 1.28, 1, r=.0); ax.plot(.42, 1.27, 'o', color='white', mec=RED, mew=2, ms=13); ax.plot(.42, 1.27, 'o', color=RED, ms=5); ax.annotate('', (.72, 1.27), (.46, 1.27), arrowprops=dict(arrowstyle='-|>', color=INK, lw=2, mutation_scale=16)); ax.text(.75, 1.27, r'$v=\omega_m r$', va='center'); ax.set_xlim(-.2, 2.55); ax.set_ylim(-1.75, 1.9); return f

# ---------- motor and generator ----------
@fig('EE361/B04_motor_generator')
def motor_generator():
    f, axs = plt.subplots(1, 2, figsize=(11.5, 6.6), gridspec_kw=dict(wspace=.04))
    for ax, s, n, t in zip(axs, (-1, 1), ('Motor', 'Generator'), ('torque with the rotation', 'torque against the rotation')):
        ax.set_xlim(-3.8, 3.8); ax.set_ylim(-5.0, 4.5); ax.set_aspect('equal'); ax.axis('off'); q = dc_section(ax, s=s); ax.text(0, 4.05, n, ha='center', va='center', fontweight='bold', fontsize=21, color=RED if s < 0 else BLUE)
        turn(ax, (0, 0), .62, 200, 520, INK, lw=2.2); ax.text(0, 0, r'$\omega$', ha='center', va='center', zorder=9)
        r = 1.05; turn(ax, (0, 0), r, *((225, 315) if s < 0 else (315, 225)), ORANGE, lw=3.4); turn(ax, (0, 0), r, *((45, 135) if s < 0 else (135, 45)), ORANGE, lw=3.4); ax.text(0, -4.0, t, ha='center', va='center', color=ORANGE); ax.text(0, -4.65, '$E_a<V_a$' if s < 0 else '$E_a>V_a$', ha='center', va='center')
    return f
@fig('EE361/B04_voltage_speed')
def voltage_speed():
    f, ax = plot(8, 6, 'Speed (rpm)', 'Induced voltage $E_a$ (V)'); n = np.array((0, 2200)); g = lambda n, p=1: K * p * n / RPM; ax.plot(n, g(n), color=BLUE); ax.plot(n, g(n, .5), color=BLUE, ls=(0, (6, 3))); ax.text(1950, g(1950) + 14, r'$\Phi_{pp}$', color=BLUE, ha='right'); ax.text(1950, g(1950, .5) + 12, r'$\frac{1}{2}\Phi_{pp}$', color=BLUE, ha='right')
    for m in (750, 1500): ax.plot([m, m, 0], [0, g(m), g(m)], color=GREY, lw=1.3, ls=(0, (5, 4))); ax.plot(m, g(m), 'o', color=RED, ms=9, zorder=5); ax.annotate(f'{g(m):.0f} V', (m, g(m)), (-10, 10), textcoords='offset points', ha='right', color=RED)
    ax.set_xlim(0, 2200); ax.set_ylim(0, 290); ax.set_xticks([0, 750, 1500, 2200]); return f
@fig('EE361/B04_forces')
def forces():
    f, ax = canvas(8, 7, (-3.8, 3.8), (-3.7, 3.7)); q = dc_section(ax, s=-1, coils=True)
    for x, y, s in q:
        a = np.arctan2(y, x); u = np.array((-np.sin(a), np.cos(a)))
        if abs(np.degrees(np.arctan2(abs(y), abs(x)))) < 50: p = np.array((1.16 * np.cos(a), 1.16 * np.sin(a))); ax.annotate('', p + .2 * u, p - .2 * u, arrowprops=dict(arrowstyle='-|>', color=ORANGE, lw=2.8, mutation_scale=15, shrinkA=0, shrinkB=0), zorder=8)
    turn(ax, (0, 0), .62, 200, 520, INK, 2.2); ax.text(0, 0, '$T$', ha='center', va='center', color=ORANGE, zorder=9)
    return f

# ---------- start ----------
JS = .4
@fig('EE361/B04_start_direct')
def start_direct():
    t = np.linspace(-.05, .4, 20001); w, i = run(t[t >= 0], V, .5 * TR, JS); tt = np.r_[-.05, 0, t[t >= 0]]; w, i = np.r_[0, 0, w], np.r_[0, 0, i]; f, (a, b) = chart(2, 8.2, 6.8, [1.35, 1]); a.plot(tt, i, color=RED); a.set_ylabel('$I_a$ (A)', color=RED); b.plot(tt, w * RPM, color=INK); b.set_ylabel('Speed (rpm)'); b.set_xlabel('Time (s)'); a.set_xlim(-.05, .4); a.axhline(IR, color=GREY, lw=1.5, ls=(0, (5, 4)))
    a.text(.395, 75, 'rated 50 A', color=GREY, ha='right', va='bottom'); note(a, '$V_t/R_a$ = 1000 A', (0.002, 1000), (.13, 960), RED); a.set_ylim(0, 1080); b.set_ylim(0, 1750); note(b, '$E_a$ grows with the speed', (.08, np.interp(.08, tt, w) * RPM), (.22, 650)); print('peak', i.max(), 'tau', JS * RA / K ** 2, 'end', i[-1], w[-1] * RPM); return f
N = 4; I1 = 100.; G = (V / I1 / RA) ** (1 / N); I2 = I1 / G; RS = [RA * G ** k for k in range(N, -1, -1)]
@fig('EE361/B04_starter')
def starter():
    d = circuit(); L = lambda *p, c=INK: [d.add(elm.Line().at(a).to(b).color(c)) for a, b in zip(p[:-1], p[1:])]; x = [1.6 + 2.0 * k for k in range(N + 1)]; y = 4.4; L((0, y), (x[0], y))
    for k in range(N):
        d.add(elm.Resistor().endpoints((x[k], y), (x[k + 1], y)).color(PURPLE)); d.add(elm.Label().at(((x[k] + x[k + 1]) / 2, y + .62)).label(f'{RS[k] - RS[k + 1]:.2f}'.rstrip('0') + ' Ω', color=PURPLE, halign='center', valign='center'))
        d.add(elm.Dot().at((x[k], y))); m = (x[k] + x[k + 1]) / 2; L((x[k], y), (x[k], y - 1.2), (m - .4, y - 1.2)); L((m - .4, y - 1.2), (m + .32, y - .78)); L((m + .4, y - 1.2), (x[k + 1], y - 1.2), (x[k + 1], y)); d.add(elm.Label().at((m, y - 1.65)).label(f'$S_{k + 1}$', halign='center', valign='center'))
    d.add(elm.Dot().at((x[N], y))); X = x[N] + 1.7; d.add(elm.Resistor().endpoints((x[N], y), (X + .3, y)).label('$R_a$', loc='top')); L((X + .3, y), (X + .3, 2.9)); d.add(elm.SourceV().endpoints((X + .3, 1.1), (X + .3, 2.9)).label('$E_a$', loc='bottom', color=BLUE)); L((X + .3, 1.1), (X + .3, 0), (0, 0)); open_term(d, (0, y)); open_term(d, (0, 0)); pm(d, (0, y - .55), (0, .55), '$V_t$'); arrow(d, (.35, y), (1.25, y), color=RED); d.add(elm.Label().at((.8, y + .45)).label('$I_a$', color=RED)); return d
@fig('EE361/B04_start_steps')
def start_steps():
    t = np.linspace(0, 1.2, 60001); h = t[1]; w = 0; k = 0; W, I, KS = [], [], []; Tl = .5 * TR
    for x in t:
        i = (V - K * w) / RS[k]
        if k < N and i <= I2: k += 1; KS.append(x); i = (V - K * w) / RS[k]
        W.append(w); I.append(i); w += h * (K * i - Tl) / JS
    print('steps', [round(r, 3) for r in RS], 'I2', I2, 'times', KS, 'max', max(I)); f, (a, b) = chart(2, 8.2, 6.4, [1.3, 1]); a.plot(t, I, color=RED); b.plot(t, np.array(W) * RPM, color=INK); a.set_ylabel('$I_a$ (A)', color=RED); b.set_ylabel('Speed (rpm)'); b.set_xlabel('Time (s)'); a.set_ylim(0, 125); a.set_xlim(0, 1.2); b.set_ylim(0, 1750)
    for q, x in enumerate(KS): [dash(z, [x, x], [0, 1700], LIGHT) for z in (a, b)]; a.text(x, 106, f'$S_{q + 1}$', ha='center', va='bottom')
    a.axhline(I1, color=GREY, lw=1.2, ls=(0, (2, 3))); a.set_yticks([0, 25, 50, 100]); return f

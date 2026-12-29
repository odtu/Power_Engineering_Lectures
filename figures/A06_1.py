from kit import *
from A06_lib import *

# ---------- multiply excited system ----------
@fig('EE362/multiply_excited')
def multiply_excited():
    f, ax = canvas(10.4, 6.5, (-.1, 9.1), (0, 5.75)); c = np.array([5.13, 2.77]); th = 25; R = 1.62
    a = np.linspace(np.pi / 2 + .22, np.pi / 2 - .22, 30); up = [(c[0] + R * np.cos(t), c[1] + R * np.sin(t)) for t in a]; dn = [(x, 2 * c[1] - y) for x, y in up]; xl, xr = up[0][0], up[-1][0]
    core = [(1.62, 5.4), (xr, 5.4), *up[::-1], (xl, 4.7), (2.32, 4.7), (2.32, .84), (xl, .84), *dn, (xr, .14), (1.62, .14)]
    ax.add_patch(Polygon(core, fc=STEEL, ec=INK, lw=1.8, joinstyle='round', zorder=2)); ax.text(3.6, 5.05, 'Stator', ha='center', va='center', zorder=3)
    rr = 1.5; b = np.linspace(np.pi / 2 + .47, np.pi / 2 - .47, 30); cap = [(rr * np.cos(t), rr * np.sin(t)) for t in b]; w = .33
    top = [(-w, 1.02), (cap[0][0] + .02, 1.2), *cap, (cap[-1][0] - .02, 1.2), (w, 1.02)]; body = top + [(-x, -y) for x, y in top]
    ax.add_patch(Polygon(rot(body, -th, c), fc=STEEL_SIDE, ec=INK, lw=1.8, joinstyle='round', zorder=3))
    P = lambda x, y: rot((x, y), -th, c)[0]
    # winding 1: the current enters at the dot and runs left to right on the front, so the flux goes up in the left limb
    ys = np.linspace(4.0, 1.75, 6)
    for k, y in enumerate(ys):
        ax.plot([1.62, 2.32], [y, y - .07], color=RED, lw=2.4, zorder=4); t = np.linspace(np.pi / 2, -np.pi / 2, 20); ax.plot(2.32 + .13 * np.cos(t), y - .16 + .09 * np.sin(t), color=RED, lw=2.4, zorder=4)
        if k < 5: ax.plot(1.62 - .13 * np.cos(t), y - .36 + .09 * np.sin(t), color=RED, lw=2.4, zorder=4)
    yb = 1.3; wire(ax, (.72, 3.32), (.72, 4.0), (1.62, 4.0)); wire(ax, (.72, 2.62), (.72, yb), (1.62, yb)); ax.add_patch(Circle((.72, 2.97), .35, fc='white', ec=INK, lw=2, zorder=3))
    midarrow(ax, (.72, 4.0), (1.62, 4.0), .55, RED); ax.text(1.12, 4.24, '$i_1$', color=RED, ha='center', va='center'); ax.plot(1.45, 4.3, 'o', color=INK, ms=8)
    for y, s in ((3.5, '+'), (2.44, '\u2212')): ax.text(.5, y, s, ha='center', va='center', color=BLUE)
    ax.text(.2, 2.97, '$v_1$', color=BLUE, ha='center', va='center'); ax.text(1.27, 2.97, r'$\lambda_1$', ha='center', va='center'); ax.text(2.68, 2.97, '1', ha='center', va='center')
    # winding 2: the current enters at the dot (lower end) and runs right to left on the front, so the flux goes down in the rotor
    for k, y in enumerate((-.72, -.27, .18, .63)):
        q = np.array([P(w, y), P(-w, y + .1)]); ax.plot(q[:, 0], q[:, 1], color=RED, lw=2.4, zorder=4); t = np.linspace(-np.pi / 2, np.pi / 2, 20)
        l = rot(np.c_[-w - .12 * np.cos(t), y + .19 + .09 * np.sin(t)], -th, c); ax.plot(l[:, 0], l[:, 1], color=RED, lw=2.4, zorder=4)
        if k: l = rot(np.c_[w + .12 * np.cos(t), y - .09 + .09 * np.sin(t)], -th, c); ax.plot(l[:, 0], l[:, 1], color=RED, lw=2.4, zorder=4)
    e0, e1 = P(w, -.72), P(w, .9); wire(ax, e1, (6.75, e1[1]), (6.75, 3.95), (8.1, 3.95), (8.1, 3.12)); wire(ax, e0, (6.75, e0[1]), (6.75, 1.45), (8.1, 1.45), (8.1, 2.42)); ax.add_patch(Circle((8.1, 2.77), .35, fc='white', ec=INK, lw=2, zorder=3))
    midarrow(ax, (8.1, 1.45), (6.75, 1.45), .5, RED); ax.text(7.42, 1.17, '$i_2$', color=RED, ha='center', va='center'); q = P(w + .22, -1.0); ax.plot(*q, 'o', color=INK, ms=8, zorder=7)
    for y, s in ((3.3, '\u2212'), (2.24, '+')): ax.text(8.33, y, s, ha='center', va='center', color=BLUE)
    ax.text(8.65, 2.77, '$v_2$', color=BLUE, ha='center', va='center'); q = P(-.72, .1); ax.text(*q, '2', ha='center', va='center'); q = P(.72, .1); ax.text(*q, r'$\lambda_2$', ha='center', va='center')
    ax.plot([c[0]] * 2, [c[1], 5.72], color=INK, lw=1.4, ls=(0, (6, 4)), zorder=5); q = P(0, 3.1); ax.plot([c[0], q[0]], [c[1], q[1]], color=INK, lw=1.4, ls=(0, (6, 4)), zorder=5); ax.add_patch(Circle(c, .07, fc='white', ec=INK, lw=1.8, zorder=6))
    arcarrow(ax, c, 2.78, 90, 90 - th); q = P(-.62, 3.0); ax.text(5.83, 5.62, r'$\theta$', ha='center', va='center'); arcarrow(ax, c, 1.95, 90 - th - 3, 90 - th - 26, BLUE, 2.4); ax.text(6.95, 4.22, '$T_f$', color=BLUE, ha='center', va='center')
    ax.annotate('Rotor', P(0, -1.12), (3.45, 1.3), ha='center', va='center', arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.4, mutation_scale=15), zorder=8); return f

@fig('EE362/multiply_excited_block')
def multiply_excited_block():
    f, ax = canvas(8.8, 3.7, (-.4, 10.1), (0, 4.4)); box(ax, 3.1, 1.35, 4, 2.7, 'Lossless magnetic\nenergy storage\nsystem', fill=SOFT, fontsize=19)
    for y, n in ((3.3, '1'), (1.7, '2')):
        for s, t in ((.3, '+'), (-.3, '\u2212')): wire(ax, (1.05, y + s), (3.1, y + s), lw=1.8); ax.plot(1.05, y + s, 'o', mfc='white', mec=INK, mew=1.8, ms=8); ax.text(.68, y + s, t, ha='center', va='center')
        ax.text(.2, y, rf'$\lambda_{n}$', ha='center', va='center', fontsize=20); vec(ax, (1.45, y + .55), (2.45, y + .55), color=RED); ax.text(1.95, y + .84, f'$i_{n}$', color=RED, ha='center', va='center', fontsize=20)
    for y, t in ((3.5, '+'), (1.9, '\u2212')): wire(ax, (7.1, y), (9.1, y), lw=1.8); ax.plot(9.1, y, 'o', mfc='white', mec=INK, mew=1.8, ms=8); ax.text(9.5, y, t, ha='center', va='center')
    vec(ax, (7.55, 3.77), (8.55, 3.77), color=BLUE); ax.text(8.0, 4.13, r'$T_{\mathrm{fld}}$', color=BLUE, ha='center', va='center', fontsize=20); ax.text(9.1, 2.7, r'$\theta$', ha='center', va='center', fontsize=20)
    ax.text(1.0, .95, 'Electric\nterminals', ha='center', va='top'); ax.text(9.0, 1.45, 'Mechanical\nterminal', ha='center', va='top'); return f

@fig('EE362/salient_alternator')
def salient_alternator():
    f, ax = canvas(6.2, 6, (-3.1, 3.1), (-3.05, 3.05)); alternator_section(ax); return f

@fig('EE362/slot_q6')
def slot_q6():
    f = plt.figure(figsize=(11.6, 8)); mk = lambda r, x, y: (lambda a: (a.set_xlim(*x), a.set_ylim(*y), a.set_aspect('equal'), a.axis('off'), a)[-1])(f.add_axes(r))
    a = mk([0, .47, .5, .53], (-3.9, 4.3), (-3.65, 3.3)); R, r1, r2 = 3.2, 2.05, 1.45
    a.add_patch(Circle((0, 0), R, fc=SOFT, ec=INK, lw=1.8)); a.add_patch(Circle((0, 0), r1, fc='none', ec=INK, lw=1.6)); a.add_patch(Circle((0, 0), r2, fc='white', ec=INK, lw=1.8))
    for k in range(6): t = np.radians(60 * k); a.plot([r2 * np.cos(t), r1 * np.cos(t)], [r2 * np.sin(t), r1 * np.sin(t)], color=INK, lw=1.4)
    a.plot([-1.2, 1.2], [0, 0], color=GREY, lw=1.2, ls='-.'); a.plot([0, 0], [-1.2, 1.2], color=GREY, lw=1.2, ls='-.')
    for s in (1, -1):                                                                      # flux around the slots 6 1 2 and 3 4 5
        x = [-1.45, -2.35, -2.35, -1.25, 0, 1.25, 2.35, 2.35, 1.45, 0, -1.45]; y = [.5, .85, 1.75, 2.45, 2.72, 2.45, 1.75, .85, .5, .33, .5]
        from scipy.interpolate import splprep, splev
        q = splev(np.linspace(0, 1, 300), splprep([x, y], s=0, per=1)[0]); a.plot(q[0], s * q[1], color=BLUE, lw=1.9, ls=(0, (2, 1.6)), zorder=4); midarrow(a, (.6, s * .34), (-.6, s * .34), .5, BLUE)
    for n, (name, i, ph) in SLOT.items():
        t = np.radians(150 - 60 * n); rm = (r1 + r2) / 2; cond(a, rm * np.cos(t), rm * np.sin(t), .2, i, PHASE[ph]); q = t + np.radians({1: -14, 2: -17, 3: -17, 4: 14, 5: 17, 6: 17}[n])
        a.text(rm * np.cos(q), rm * np.sin(q), str(n), ha='center', va='center', fontsize=14); a.text(*((2.32 * np.cos(t), 2.32 * np.sin(t)) if n in (1, 4) else (2.42 * np.cos(t), 2.42 * np.sin(t))), name, color=PHASE[ph], ha='center', va='center', zorder=7, bbox=dict(fc=SOFT, ec='none', pad=1))
    a.text(.07, -.55, '$p=1$', ha='left', va='center', fontsize=14); a.text(.07, -.9, '$m=3$', ha='left', va='center', fontsize=14); a.plot([3.05, 4.1], [0, 0], color=INK, lw=1.8); arcarrow(a, (0, 0), 3.75, 0, 24); a.text(3.42, .62, r'$\alpha$', ha='center', va='center', fontsize=20); a.text(-3.4, -3.35, '(a)', ha='center')
    b = mk([.53, .47, .46, .53], (-.2, 7.6), (-3.55, 3.05))
    for n, (name, i, ph) in SLOT.items():
        x = n; co = PHASE[ph]; b.plot([x, x], [-2.6, 1.1], color=co, lw=2.4); midarrow(b, (x, -.8), (x, 1.1), .5 + (.03 if i < 0 else 0), co) if i < 0 else midarrow(b, (x, 1.1), (x, -.8), .47, co); b.text(x - .3, .45, str(n), ha='center', va='center', fontsize=15)
        if n < 4:
            for y, h in ((1.1, 1.0), (-.8, -1.0)): b.plot([x, x + 1.5, x + 3], [y, y + h, y], color=co, lw=2.4, solid_joinstyle='round')
    for y in (1.1, -.8): b.plot([.4, 6.7], [y, y], color=INK, lw=1.6, ls=(0, (1.5, 1.5)))
    b.text(1, -2.85, 'U1', color=RED, ha='center', va='center'); b.text(4, -2.85, 'U2', color=RED, ha='center', va='center'); b.text(3.4, -3.25, '(b)', ha='center')
    c = mk([0, 0, .56, .47], (-2.9, 6.6), (-2.75, 3.75)); R, r, D = 1.95, 1.35, np.array([3.7, 1.7]); u = np.degrees(np.arctan2(D[1], D[0]))
    n1 = np.array([np.cos(np.radians(u + 90)), np.sin(np.radians(u + 90))]) * R; t = np.radians(np.linspace(u - 90, u + 90, 80))
    c.add_patch(Polygon([*[tuple(D + R * np.array([np.cos(q), np.sin(q)])) for q in t], tuple(n1), *[tuple(R * np.array([np.cos(q), np.sin(q)])) for q in t[::-1]]], fc='#f6f7f9', ec=INK, lw=2.2, zorder=1)); c.add_patch(Circle((0, 0), R, fc=SOFT, ec=INK, lw=2.4, zorder=2)); c.add_patch(Circle((0, 0), r, fc='white', ec=INK, lw=1.8, ls=(0, (1.5, 1.2)), zorder=2.1))
    for k in range(6): q = np.radians(60 * k); c.plot([r * np.cos(q), R * np.cos(q)], [r * np.sin(q), R * np.sin(q)], color=INK, lw=1.3, ls=(0, (2, 2)), zorder=2.2)
    rm = (R + r) / 2; pos = {n: np.array([rm * np.cos(np.radians(150 - 60 * n)), rm * np.sin(np.radians(150 - 60 * n))]) for n in SLOT}
    for n, (name, i, ph) in SLOT.items():
        p, co = pos[n], PHASE[ph]; c.plot([p[0], p[0] + D[0]], [p[1], p[1] + D[1]], color=co, lw=1.9, ls=(0, (6, 2.2)), zorder=3); A, B = (p, p + D) if i < 0 else (p + D, p); midarrow(c, A, B, .62 if i < 0 else .38, co); cond(c, *p, .19, i, co)
        c.text(*{1: (-.25, 2.32), 2: (2.3, .4), 3: (2.35, -1.55), 4: (0, -2.32), 5: (-2.25, -1.15), 6: (-2.25, 1.15)}[n], name, color=co, ha='center', va='center', zorder=7)
        if n < 4: c.plot([p[0] + D[0], pos[n + 3][0] + D[0]], [p[1] + D[1], pos[n + 3][1] + D[1]], color=co, lw=1.9, ls=(0, (6, 2.2)), zorder=3)
    c.text(-2.3, -2.6, '(c)', ha='center')
    d = f.add_axes([.62, .07, .34, .34]); d.axis('off'); currents3(d); axis(d, '$i$', '$t$', x=(0, 5.9), y=(-1.35, 1.25)); d.text(2.9, -1.95, '(d)', ha='center', clip_on=False); return f

@fig('EE362/3ph_mmf1')
def mmf_steps():
    f = plt.figure(figsize=(8.6, 7.2)); a = f.add_axes([.02, .44, .96, .56]); b = f.add_axes([.12, .03, .72, .36]); [q.axis('off') for q in (a, b)]
    al = np.array([-30, 30, 90, 150, 210, 270, 330, 390, 415]); lv = np.array([-1, -.5, .5, 1, .5, -.5, -1, -.5]); xs, ys = np.repeat(al, 2)[1:-1], np.repeat(lv, 2)
    x = np.linspace(-85, 445, 500); a.plot(x, -3 / np.pi * np.cos(np.radians(x)), color=GREY, lw=2.2); a.plot(xs, ys, color=INK, lw=5, solid_joinstyle='miter', solid_capstyle='butt')
    for q, n in zip(range(30, 420, 60), (2, 1, 6, 5, 4, 3, 2)): a.text(q, 1.5, str(n), ha='center', va='center', color=PHASE[SLOT[n][2]], fontsize=20)
    a.text(-22, 1.5, 'slot', ha='center', va='center', fontsize=19); a.annotate('', (440, 0), (-40, 0), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.6, mutation_scale=17)); a.annotate('', (0, 1.32), (0, -1.35), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.6, mutation_scale=17))
    a.text(428, .2, r'$\alpha$', fontsize=21, ha='center', va='center'); a.text(-15, 1.02, r'$\Theta$', fontsize=21, ha='center', va='center')
    for q in (180, 360): a.plot([q, q], [-1.3, 1.25], color=INK, lw=1.4, ls='-.')
    for q in (0, 180, 360): a.text(q, -1.58, f'{q}°', ha='center', va='center')
    a.set_xlim(-88, 448); a.set_ylim(-1.75, 1.7); currents3(b); axis(b, '$i$', '$t$', x=(0, 5.9), y=(-1.35, 1.25)); return f

@fig('EE362/synchronous_load_angle')
def load_angle():
    f, ax = plt.subplots(figsize=(9, 6.4)); ax.axis('off'); x = np.linspace(-180, 180, 500); ax.plot(x, np.sin(np.radians(x)), color=BLUE, lw=3)
    axis(ax, '$T$', r'$\delta_{RF}$', x=(-205, 215), y=(-1.12, 1.05))
    for q in (-180, -90, 90, 180):
        ax.plot([q, q], [-.025, .025], color=INK, lw=1.6); ax.text(q + (12 if q == 180 else -8 if q == -180 else 0), -.06 if q > 0 else .06, f'{q}°'.replace('-', '\u2212'), ha='center', va='top' if q > 0 else 'bottom')
    ax.text(9, -.06, '0', ha='center', va='top')
    for q, n in ((43, 'g'), (-43, 'm')):
        y = np.sin(np.radians(q)); ax.plot([q, q, 0], [0, y, y], color=INK, lw=1.4, ls=(0, (5, 4))); ax.plot(q, y, 'o', color=RED, ms=9, zorder=5); ax.text(q + (14 if q > 0 else -14), y - .02, f'${n}$', color=RED, ha='center', va='center', fontsize=20)
    ax.text(97, .36, 'Generator', ha='center', va='center'); ax.text(-97, -.36, 'Motor', ha='center', va='center'); return f

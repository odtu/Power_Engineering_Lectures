from A09_lib import *
P = np.pi
def pol(r, d): return np.array([r * np.cos(np.radians(d)), r * np.sin(np.radians(d))])
def sm(ax, x, y, up='', left='+', down='', r=.34):
    """summing point with signs"""
    ax.add_patch(Circle((x, y), r, fc='white', ec=INK, lw=2, zorder=3)); k = r * .707
    for s in (1, -1): ax.plot([x - k, x + k], [y - s * k, y + s * k], color=INK, lw=1.4, zorder=4)
    if left: T(ax, x - r - .22, y + .3, left, fs=15)
    if up: T(ax, x + .28, y + r + .25, up, fs=15)
    if down: T(ax, x + .28, y - r - .25, down, fs=15)

@fig('EE462/reference_frames', 'EE464/reference_frames')
def frames():
    f, ax = cv((-2.2, 17.4), (-3.9, 4.1), .68); X = (0, 6.6, 12.6)
    for x, s in zip((.4, 6.9, 13.9), ('Three-phase reference frame', 'Two-phase reference frame', 'Rotating reference frame')): T(ax, x + .1, 3.8, s)
    for a, c, n, o in ((0, PHASE[0], '$I_a$', (-10, 14)), (120, PHASE[1], '$I_b$', (18, 0)), (240, PHASE[2], '$I_c$', (-18, 4))): vec(ax, (.1, 1.4), (.1, 1.4) + pol(2.0, a), n, c, 1, o)
    ax.add_patch(Circle((.1, 1.4), .26, fc='none', ec=INK, lw=1.4)); T(ax, .8, 1.95, '120°', fs=15); T(ax, -.75, 1.4, '120°', fs=15); T(ax, .85, .85, '120°', fs=15)
    vec(ax, (6, .7), (8.4, .7), r'$I_\alpha$', GREEN, 1, (12, 10)); vec(ax, (6, .7), (6, 3.1), r'$I_\beta$', PURPLE, 1, (18, -4)); ax.plot([6, 6.25, 6.25], [.95, .95, .7], color=INK, lw=1.4)
    O = np.array([12.9, .7]); th = 22; vec(ax, O, O + pol(2.7, th), '$I_d$', RED, 1, (6, 12)); vec(ax, O, O + pol(2.5, th + 90), '$I_q$', BLUE, 1, (18, 0)); ax.plot([12.9, 15.6], [.7, .7], color=INK, lw=1.6); T(ax, 14.6, .28, r'$\alpha$ axis', fs=16); angle(ax, O, 1.5, 0, th, r'$\theta$', rl=1.85); q = [O + pol(.28, th), O + pol(.28, th) + pol(.28, th + 90), O + pol(.28, th + 90)]; ax.plot(*zip(*q), color=INK, lw=1.4)
    w = 4.2; t = np.linspace(0, 1, 300); u = 2 * P * t; Y = -2.2
    for x0 in (-1.6, 5, 11.6): W(ax, (x0, Y), (x0 + w + .4, Y), lw=1.5, head=True); W(ax, (x0, Y - 1.25), (x0, Y + 1.6), lw=1.5, head=True); T(ax, x0 + w + .35, Y - .32, r'$\omega t$', fs=15)
    for k in range(3): ax.plot(-1.6 + w * t, Y + np.cos(u - 2 * P / 3 * k), color=PHASE[k], lw=2.4); T(ax, -1.6 + w * (k / 3 + (.07 if k == 0 else 0)), Y + 1.28, f'$I_{"abc"[k]}$', PHASE[k], fs=16)
    ax.plot(5 + w * t, Y + np.cos(u), color=GREEN, lw=2.4); ax.plot(5 + w * t, Y + np.sin(u), color=PURPLE, lw=2.4); T(ax, 5.35, Y + 1.28, r'$I_\alpha$', GREEN, fs=16); T(ax, 6.15, Y + 1.28, r'$I_\beta$', PURPLE, fs=16)
    for y, n, c in ((.95, '$I_q$', BLUE), (.35, '$I_d$', RED)): ax.plot([11.6, 11.6 + w], [Y + y] * 2, color=c, lw=2.8); T(ax, 11.6 + w + .4, Y + y, n, c, fs=16)
    for x in (3.7, 10.2): ax.annotate('', (x + .9, 1.4), (x, 1.4), arrowprops=dict(arrowstyle='-|>', color=GREY, lw=3, mutation_scale=22))
    T(ax, 4.1, 2.0, 'Clarke', GREY, fs=16); T(ax, 10.6, 2.0, 'Park', GREY, fs=16); return f

@fig('EE462/voltage_vectors', 'EE464/voltage_vectors')
def vvec():
    f, ax = cv((-4.7, 4.7), (-4.1, 4.1), .72)
    for a in range(0, 360, 30):
        if a % 60: ax.plot(*zip((0, 0), pol(3.1, a)), color=GREY, lw=1.2, ls=(0, (1.5, 3)))
        T(ax, *pol(3.55 if a % 60 else 4.05 if a % 180 else 4.4, a), f'{a}°', GREY, fs=15)
    for n, b, a in ((1, '001', 0), (3, '011', 60), (2, '010', 120), (6, '110', 180), (4, '100', 240), (5, '101', 300)): vec(ax, (0, 0), pol(2.75, a), '', BLUE); T(ax, *pol(3.3, a), f'$v_{n}$\n{b}', BLUE, linespacing=.95)
    dot(ax, (0, 0)); T(ax, .62, .3, '$v_0$ 000', RED, fs=15, ha='left', bbox=dict(fc='white', ec='none', pad=1)); T(ax, .62, -.32, '$v_7$ 111', RED, fs=15, ha='left', bbox=dict(fc='white', ec='none', pad=1)); return f

@fig('EE462/A09_clarke')
def clarke():
    f, ax = cv((-3.3, 12.9), (-3.5, 3.9), .72); th, R = 50, 2.6; i = [np.cos(np.radians(th - 120 * k)) for k in range(3)]
    for k in range(3): ax.plot(*zip((0, 0), pol(3.1, 120 * k)), color=PHASE[k], lw=1.3, ls=(0, (5, 4))); T(ax, *pol(3.4, 120 * k), 'abc'[k], PHASE[k], fs=19)
    p = np.zeros(2); L = (r'$i_a$', r'$i_b$', r'$i_c$'); O = ((0, -14), (16, 0), (-20, 2))
    for k in range(3): v = R * .87 * i[k] * pol(1, 120 * k); vec(ax, p, p + v, L[k], PHASE[k], .5, O[k], lw=3.2); p = p + v
    vec(ax, (0, 0), p, '', INK, lw=3); T(ax, *(p + (.25, .32)), r'$\frac{3}{2}\,\vec{i}_s$', fs=19); T(ax, 0, -3.35, 'three axes, 120° apart') if 0 else None
    ax.annotate('', (6.0, .4), (4.7, .4), arrowprops=dict(arrowstyle='-|>', color=GREY, lw=4, mutation_scale=26)); T(ax, 5.3, .95, r'$\times\frac{2}{3}$', GREY, fs=19)
    C = np.array([7.6, -1.6]); vec(ax, C, C + (4.6, 0), r'$\alpha$', INK, 1, (12, -2), lw=1.6); vec(ax, C, C + (0, 4.8), r'$\beta$', INK, 1, (-12, -2), lw=1.6); v = 4.0 * pol(1, th); vec(ax, C, C + v, r'$\vec{i}_s$', INK, 1, (12, 10), lw=3); W(ax, C + v, C + (v[0], 0), color=GREY, lw=1.4, ls=(0, (5, 4))); W(ax, C + v, C + (0, v[1]), color=GREY, lw=1.4, ls=(0, (5, 4)))
    vec(ax, C, C + (v[0], 0), r'$i_\alpha$', GREEN, .5, (0, -17), lw=3.4); vec(ax, C, C + (0, v[1]), r'$i_\beta$', PURPLE, .5, (-17, 0), lw=3.4); return f

def tbox(ax, x, y, w, h, a, b, name, below=True, fill='white'):
    """transformation block with a diagonal: a in the upper left, b in the lower right corner"""
    bx(ax, x, y, w, h, fill=fill); W(ax, (x - w / 2, y - h / 2), (x + w / 2, y + h / 2), lw=1.4, z=4); T(ax, x - .22 * w, y + .3 * h, a); T(ax, x + .22 * w, y - .3 * h, b); T(ax, x, y - h / 2 - .35 if below else y + h / 2 + .35, name, fs=15)
@fig('EE462/A09_foc')
def foc():
    f, ax = cv((-2.6, 14.6), (-6.4, 2.9), .66); A, B = 1.5, -.5
    for y, n, c in ((A, 'd', RED), (B, 'q', BLUE)):
        T(ax, -1.75, y + .42, f'$I_{{s{n}\\_ref}}$', c); W(ax, (-2.5, y), (-.34, y), color=c, head=True); sm(ax, 0, y, down='\u2212'); W(ax, (.34, y), (1.5, y), color=c, head=True); bx(ax, 2.2, y, 1.4, .9, 'PI'); W(ax, (2.9, y), (4.5, y), color=c, head=True); T(ax, 3.65, y + .42, f'$V_{{s{n}\\_ref}}$', c, fs=15)
    tbox(ax, 5.4, .5, 1.8, 3.4, '$d,q$', r'$\alpha,\beta$', 'inverse Park', False); bx(ax, 8.7, .5, 1.6, 3.4, 'SV\nPWM', fill=SOFT); bx(ax, 11.8, .5, 2, 3.4, '3-phase\ninverter', fill=SOFT)
    for y, n, c in ((A, r'\alpha', GREEN), (B, r'\beta', PURPLE)): W(ax, (6.3, y), (7.9, y), color=c, head=True); T(ax, 7.05, y + .42, f'$V_{{s{n}\\_ref}}$', c, fs=15)
    for y in (1.4, .5, -.4): W(ax, (9.5, y), (10.8, y), head=True)
    motor(ax, 11.8, -5.1, 1.05, 'AC\nmotor')
    for k, x in enumerate((11.2, 11.8, 12.4)): W(ax, (x, -1.2), (x, -4.1 if k == 1 else -4.25), color=PHASE[k], z=1)
    tbox(ax, 8.9, -3.4, 1.8, 2.6, r'$\alpha,\beta$', '$a,b,c$', 'Clarke'); tbox(ax, 5.4, -3.4, 1.8, 2.6, '$d,q$', r'$\alpha,\beta$', 'Park')
    term(ax, (11.2, -2.75), (11.8, -3.7), r=.14); W(ax, (11.06, -2.75), (9.8, -2.75), color=PHASE[0], head=True); T(ax, 10.45, -2.35, '$I_A$', PHASE[0]); hop(ax, 11.2, -3.7, .2, PHASE[1]); W(ax, (11.66, -3.7), (11.4, -3.7), color=PHASE[1]); W(ax, (11.0, -3.7), (9.8, -3.7), color=PHASE[1], head=True); T(ax, 10.45, -3.3, '$I_B$', PHASE[1])
    for y, n, c in ((-2.75, r'\alpha', GREEN), (-4.0, r'\beta', PURPLE)): W(ax, (8, y), (6.3, y), color=c, head=True); T(ax, 7.15, y + .4, f'$I_{n}$', c)
    W(ax, (4.5, -2.75), (.0, -2.75), (0, B - .34), color=BLUE, head=True) if 0 else None
    W(ax, (4.5, -2.75), (0, -2.75), (0, B - .34), color=BLUE, head=True); T(ax, 3.4, -2.35, '$I_{sq}$', BLUE); W(ax, (4.5, -4.0), (-1.0, -4.0), (-1.0, .55), (0, .55), (0, A - .34), color=RED, head=True); ax.add_patch(Rectangle((-1.2, B - .06), .4, .12, fc='white', ec='none', zorder=2.5)); W(ax, (-1.0, B - .3), (-1.0, B + .3), color=RED, z=2.6); hop(ax, -1.0, B, .2, BLUE); T(ax, 3.4, -3.6, '$I_{sd}$', RED)
    W(ax, (5.4, -1.65), (5.4, -1.2), head=True); W(ax, (5.4, -1.65), (5.4, -2.1), head=True); W(ax, (5.4, -1.65), (6.2, -1.65)); T(ax, 6.5, -1.65, r'$\theta$')
    return f

@fig('EE462/A09_foc_pmsm')
def fpm():
    f, ax = cv((-2.1, 20.6), (-7.2, 2.6), .6); y = 1; T(ax, -1.45, y + .42, r'$\alpha_{ref}$'); W(ax, (-2, y), (-.34, y), head=True); sm(ax, 0, y, down='\u2212'); W(ax, (.34, y), (.95, y), head=True); bx(ax, 1.5, y, 1.1, .9, 'PI'); W(ax, (2.05, y), (3.36, y), head=True); T(ax, 2.65, y + .42, r'$\omega_{ref}$'); sm(ax, 3.7, y, left='', down='\u2212'); W(ax, (4.04, y), (4.65, y), head=True); bx(ax, 5.2, y, 1.1, .9, 'PI'); W(ax, (5.75, y), (7.16, y), color=BLUE, head=True); T(ax, 6.4, y + .42, '$i_{qref}$', BLUE); sm(ax, 7.5, y, left='', down='\u2212'); W(ax, (7.84, y), (8.55, y), color=BLUE, head=True); bx(ax, 9.1, y, 1.1, .9, 'PI'); W(ax, (9.65, y), (10.8, y), color=BLUE, head=True); T(ax, 10.2, y + .4, '$u_q$', BLUE)
    z = -.7; T(ax, 5.6, z, '$i_{dref}=0$', RED); W(ax, (6.5, z), (8.06 - .4, z), color=RED); W(ax, (7.7, z), (7.96, z), color=RED, head=True); sm(ax, 8.3, z, left='', down='\u2212') if 0 else None
    ax.add_patch(Rectangle((7.3, z - .1), .4, .2, fc='white', ec='none', zorder=2.2)) ; hop(ax, 7.5, z, .2, RED); W(ax, (8.64, z), (8.75, z), color=RED) if 0 else None
    sm(ax, 8.2, z, left='', down='\u2212', r=.28); W(ax, (8.48, z), (8.75, z), color=RED); bx(ax, 9.25, z, 1.0, .9, 'PI'); W(ax, (9.75, z), (10.8, z), color=RED, head=True); T(ax, 10.2, z + .4, '$u_d$', RED)
    bx(ax, 11.5, .15, 1.4, 2.9, 'Inv.\nPark\n2/2'); bx(ax, 14.1, .15, 1.5, 2.9, 'Inv.\nClarke\n2/3'); bx(ax, 16.4, .15, 1.2, 2.9, 'SV\nPWM', fill=SOFT); bx(ax, 19.2, .15, 1.9, 2.9, '3-phase\ninverter', fill=SOFT)
    for q, n, c in ((y, r'\alpha', GREEN), (z, r'\beta', PURPLE)): W(ax, (12.2, q), (13.35, q), color=c, head=True); T(ax, 12.75, q + .4, f'$u_{n}$', c)
    for k, q in enumerate((1.1, .15, -.8)): W(ax, (14.85, q), (15.8, q), color=PHASE[k], head=True); T(ax, 15.3, q + .33, f'$u_{"UVW"[k]}$', PHASE[k], fs=15); W(ax, (17, q), (18.25, q), color=PHASE[k], head=True); T(ax, 17.72, q + .33, f'${"UVW"[k]}_{{PWM}}$', PHASE[k], fs=13)
    motor(ax, 19.2, -6, 1.05, 'PMSM', fs=16); Y = (-2.6, -3.2, -3.8)
    for k, x in enumerate((18.6, 19.2, 19.8)):
        W(ax, (x, -1.3), (x, -5 if k == 1 else -5.15), color=PHASE[k], z=1); dot(ax, (x, Y[k]), color=PHASE[k]); X = [18.6, 19.2, 19.8][:k]; hw(ax, Y[k], 15.2, x, X, PHASE[k]); tip(ax, (14.85, Y[k]), (-1, 0), PHASE[k]); W(ax, (15.2, Y[k]), (15.0, Y[k]), color=PHASE[k]); T(ax, 16.6, Y[k] + .27, f'$i_{"UVW"[k]}$', PHASE[k], fs=15)
    bx(ax, 14.1, -3.2, 1.5, 1.9, 'Clarke\n3/2'); bx(ax, 11.5, -3.2, 1.4, 1.9, 'Park\n2/2')
    for q, n, c in ((-2.75, r'\alpha', GREEN), (-3.7, r'\beta', PURPLE)): W(ax, (13.35, q), (12.2, q), color=c, head=True); T(ax, 12.93, q + .36, f'$i_{n}$', c, fs=16)
    W(ax, (10.8, -2.75), (8.2, -2.75), (8.2, z - .28), color=RED, head=True); T(ax, 10, -2.4, '$i_d$', RED); W(ax, (10.8, -3.7), (7.5, -3.7), (7.5, y - .34), color=BLUE, head=True); T(ax, 10, -3.35, '$i_q$', BLUE)
    bx(ax, 15.2, -6, 2.2, 1.1, 'Absolute\nencoder'); W(ax, (18.15, -6), (16.3, -6), head=True); W(ax, (14.1, -6), (0, -6), (0, y - .34), head=True); T(ax, 12.9, -5.6, r'$\alpha$'); bx(ax, 3.7, -3.2, 1.3, .9, r'$d/dt$'); dot(ax, (3.7, -6), (9.6 + .0, -6)) if 0 else dot(ax, (3.7, -6), (9.6, -6)); W(ax, (3.7, -6), (3.7, -3.65), head=True); W(ax, (3.7, -2.75), (3.7, y - .34), head=True); T(ax, 4.1, -1.4, r'$\omega$')
    W(ax, (9.6, -6), (9.6, -4.7), (11.5, -4.7), (11.5, -4.15), head=True); dot(ax, (9.6, -4.7)) if 0 else None; W(ax, (12.45, -4.7), (12.45, -4.7)) if 0 else None; W(ax, (11.5, -4.7), (12.45, -4.7), (12.45, -4.3)) if 0 else None
    dot(ax, (11.5, -4.7)); W(ax, (11.5, -4.7), (12.42, -4.7), (12.42, -1.75), (11.5, -1.75), (11.5, -1.3), head=True, z=1); ax.add_patch(Rectangle((-1.2, -6.9), 13.9 + .0, 9.2, fc='none', ec='none')); ax.add_patch(Polygon([(-1.0, 2.1), (17.13, 2.1), (17.13, -4.45), (13.7, -4.45), (13.7, -6.8), (-1.0, -6.8)], fc='none', ec=GREY, lw=1.6, ls=(0, (6, 4)))); T(ax, -.45, -6.45, 'DSP', GREY); return f

@fig('EE462/A09_foc_im')
def fim():
    f, ax = cv((-1.9, 18.9), (-6.3, 2.9), .62); T(ax, -1.3, .42, r'$\omega_r^*$'); W(ax, (-1.8, 0), (-.34, 0), head=True); sm(ax, 0, 0, down='\u2212'); W(ax, (.34, 0), (1.1, 0), head=True); bx(ax, 2.2, 0, 2.2, 1.2, 'Speed\ncontroller'); W(ax, (3.3, 0), (4.7, 0), head=True); T(ax, 4, .4, '$T_e^*$'); bx(ax, 6.2, 0, 3, 1.2, r'$i_q^*=\dfrac{2}{3}\dfrac{1}{p}\dfrac{L_r}{L_m}\dfrac{T_e^*}{\psi_r^*}$', fs=15)
    bx(ax, 6.2, 2, 3, 1.1, r'$i_d^*=\psi_r^*/L_m$', fs=17); W(ax, (2.6, 2), (4.7, 2), head=True); T(ax, 3.6, 2.4, r'$\psi_r^*$'); dot(ax, (4.3, 2)); W(ax, (4.3, 2), (4.3, 1.0), (6.2, 1.0), (6.2, .6), head=True)
    W(ax, (7.7, 2), (9.6, 2), color=RED, head=True); T(ax, 8.9, 2.4, '$i_d^*$', RED); W(ax, (7.7, 0), (9.6, 0), color=BLUE, head=True); T(ax, 8.9, .4, '$i_q^*$', BLUE); bx(ax, 10.4, 1, 1.6, 2.9, '$dq$\nto\n$abc$'); bx(ax, 13.6, 1, 2, 2.9, 'Current\nregulator', fill=SOFT); bx(ax, 16.9, 1, 1.9, 2.9, '3-phase\ninverter', fill=SOFT)
    for k, y in enumerate((1.9, 1, .1)): W(ax, (11.2, y), (12.6, y), color=PHASE[k], head=True); T(ax, 11.85, y + .36, f'$i_{"abc"[k]}^*$', PHASE[k], fs=15); W(ax, (14.6, y), (15.95, y), head=True)
    motor(ax, 16.9, -4, 1.1, 'Induction\nmotor', fs=15)
    for k, x in enumerate((16.3, 16.9, 17.5)): W(ax, (x, -.45), (x, -2.9 if k == 1 else -3.08), color=PHASE[k], z=1)
    dot(ax, (16.3, -1.3), color=PHASE[0]); dot(ax, (16.9, -1.65), color=PHASE[1]); W(ax, (16.3, -1.3), (13.9, -1.3), (13.9, -.45), color=PHASE[0], head=True); hw(ax, -1.65, 13.3, 16.9, [16.3], PHASE[1]); W(ax, (13.3, -1.65), (13.3, -.45), color=PHASE[1], head=True); T(ax, 14.7, -1.0, '$i_a$', PHASE[0], fs=15); T(ax, 14.7, -2.0, '$i_b$', PHASE[1], fs=15)
    dot(ax, (8.2, 0), color=BLUE); W(ax, (8.2, 0), (8.2, -2.0), color=BLUE, head=True); bx(ax, 8.2, -2.65, 3.2, 1.3, r'$\omega_{sl}=\dfrac{L_m}{\psi_r^*}\dfrac{R_r}{L_r}\,i_q^*$', fs=15); W(ax, (8.2, -3.3), (8.2, -3.66), head=True); sm(ax, 8.2, -4, left='', up='') ; T(ax, 8.65, -3.5, '+', fs=15); T(ax, 7.6, -3.72, '+', fs=15); W(ax, (8.54, -4), (9.5, -4), head=True); T(ax, 9.0, -4.45, r'$\omega_e$'); bx(ax, 10.4, -4, 1.6 + .2, 1.1, r'$\int dt$'); W(ax, (10.4, -3.45), (10.4, -.45), head=True); T(ax, 10.8, -1.5, r'$\theta_e$')
    bx(ax, 13.6, -4, 1.9, 1.1, 'Speed\nsensor'); W(ax, (15.8, -4), (14.55, -4), head=True); W(ax, (13.6, -4.55), (13.6, -5.8), (0, -5.8), (0, -.34), head=True); T(ax, .5, -2.4, r'$\omega_r$'); dot(ax, (4.6, -5.8)); W(ax, (4.6, -5.8), (4.6, -4), (7.86, -4), head=True); bx(ax, 5.8, -4, 1.0, .9, '$p$'); T(ax, 13.05, -5.15, r'$\omega_r$'); return f

@fig('EE462/A09_sectors')
def sect():
    f, ax = cv((-4.6, 4.7), (-3.7, 3.9), .78); R = 3; H = [pol(R, 60 * k) for k in range(6)]; ax.plot([-3.7, 3.9], [0, 0], color=GREY, lw=1.3, ls=(0, (6, 4))); ax.plot([0, 0], [-3.2, 3.5], color=GREY, lw=1.3, ls=(0, (6, 4))); tip(ax, (4.0, 0), (1, 0)); tip(ax, (0, 3.6), (0, 1)); T(ax, 4.3, 0, r'$\alpha$'); T(ax, .35, 3.6, r'$\beta$'); ax.add_patch(Polygon(H, fc='none', ec=INK, lw=2))
    for k in range(6): vec(ax, (0, 0), H[k], '', BLUE, lw=2.2); T(ax, *pol(3.42, 60 * k + (6 if k == 0 else -6 if k == 3 else 0)), f'$U_{k + 1}$', BLUE); p = pol(1.85, 60 * k + (30 if k != 2 else 0)); p = np.array([-2.15, .38]) if k == 2 else p; ax.add_patch(Circle(p, .27, fc='white', ec=INK, lw=1.5, zorder=4)); T(ax, *p, str(k + 1), fs=15)
    a = 141; r = 1.95; y = r * np.sin(np.radians(a - 120)) / np.sin(P / 3); x = r * np.sin(np.radians(180 - a)) / np.sin(P / 3); v3, v4 = pol(x, 120), pol(y, 180); V = v3 + v4; W(ax, v3, V, v4, color=RED, lw=1.5, ls=(0, (5, 4))); vec(ax, (0, 0), v3, '', RED, lw=2, ls='-'); vec(ax, (0, 0), v4, '', RED, lw=2); vec(ax, (0, 0), V, '', RED, lw=3.6); T(ax, V[0] - .42, V[1] + .22, '$U_{ref}$', RED)
    q = np.radians(np.linspace(146, 166, 20)); ax.plot(1.5 * np.cos(q), 1.5 * np.sin(q), color=RED, lw=1.6); tip(ax, 1.5 * np.array([np.cos(q[-1]), np.sin(q[-1])]), (-np.sin(q[-1]), np.cos(q[-1])), RED, .26); T(ax, -1.75, .62, r'$\omega$', RED); note(ax, '$U_{7,8}$', (.05, -.05), (1.15, -.38) if 0 else (.75, -.75), zorder=6); T(ax, -2.6, -3.45, 'numbers in circles: sectors', GREY, fs=15); return f

@fig('EE462/A09_state_101')
def st101():
    f, ax = cv((-1.2, 15.8), (-.6, 7.6), .64); s = (1, 0, 1); X = (1.8, 4, 6.2); Y = (1.9, 3.1, 4.3); n = 'WVU'; on_ = RED
    W(ax, (0, 6.4), (X[2], 6.4)); W(ax, (0, 0), (X[2], 0)); el(ax, (0, 6.4), (0, 0), 'C', s=1.1); T(ax, -.75, 3.2, '$C$'); T(ax, -.45, 5, '+', BLUE); T(ax, -.45, 1.4, '\u2212', BLUE); ax.add_patch(Rectangle((7.7, .9), 7.4, 4.4, fc='none', ec=GREY, lw=1.5, ls=(0, (6, 4)))); T(ax, 11.4, 5.7, 'Three-phase motor')
    for k, x in enumerate(X):
        y = Y[k]; up, dn = y + .35, y - .35; c1, c0 = (on_, INK) if s[k] else (INK, on_); T(ax, x, 7.2, f'Leg {n[k]}'); T(ax, x, 6.75, f'({s[k]})', on_ if s[k] else INK); W(ax, (x, 6.4), (x, up), (x + .35, up), color=c1); W(ax, (x, 0), (x, dn), (x + .35, dn), color=c0); term(ax, (x + .35, up), (x + .35, dn), r=.08); W(ax, (x + .95, y), (x + .42, up - .03 if s[k] else dn + .03), color=on_, lw=3.2, z=4)
        hops = [q for q in X if q > x]; W(ax, (x + .95, y), (14.6, y), color=on_, z=2) if 1 else None
        for q in hops: ax.add_patch(Rectangle((q - .2, y - .06), .4, .12, fc='white', ec='none', zorder=2.3)); hop(ax, q, y, .2, on_); W(ax, (q, y - .5), (q, y + .15), color=on_ if (s[X.index(q)] == 0) else INK, z=2.4)
        term(ax, (x + .95, y), r=.08); term(ax, (7.7, y), r=.1); ax.add_patch(Rectangle((10.2, y - .05), 1.6, .1, fc='white', ec='none', zorder=2.5)); el(ax, (10.2, y), (11.8, y), 'L', s=.9); ax.add_patch(Rectangle((12.3, y - .22), 1.2, .44, fc='white', ec=INK, lw=2, zorder=4)); on(ax, 8.9, y, (1, 0) if s[k] else (-1, 0), f'$i_{n[k].lower()}$')
    W(ax, (14.6, Y[0]), (14.6, Y[2]), color=on_); dot(ax, (14.6, Y[1])); dot(ax, (1.8, 6.4), (4, 6.4), (1.8, 0), (4, 0)); on(ax, 1.8, 5.2, (0, -1), '$i_w$', off=(-.45, 0)); on(ax, 6.2, 5.6, (0, -1), '$i_u$', off=(.5, 0)); on(ax, 4, .6, (0, -1), '$i_v$', off=(.5, 0)); return f

@fig('EE462/A09_synthesis')
def synth():
    f, ax = cv((-4.3, 5.6), (-3.75, 3.9), .74); R = 3; H = [pol(R, 60 * k) for k in range(6)]; ax.add_patch(Polygon(H, fc='none', ec=INK, lw=1.6)); ax.add_patch(Circle((0, 0), R * np.cos(P / 6), fc='none', ec=GREY, lw=1.4, ls=(0, (5, 4))))
    for k, n, b in ((0, 1, '001'), (1, 3, '011'), (2, 2, '010'), (3, 6, '110'), (4, 4, '100'), (5, 5, '101')):
        vec(ax, (0, 0), H[k], '', INK, lw=2.6 if k < 2 else 1.4); T(ax, *pol(3.5 if k % 3 else 3.62, 60 * k), f'$v_{n}$\n{b}', linespacing=.95)
    a = 38.3; m = .913 * np.cos(P / 6); x, y = m * np.sin(np.radians(60 - a)) / np.sin(P / 3), m * np.sin(np.radians(a)) / np.sin(P / 3); A, B = x * H[0], y * H[1]; V = A + B; W(ax, A, V, B, color=GREY, lw=1.5, ls=(0, (5, 4))); vec(ax, (0, 0), A, '', GREEN, lw=4); vec(ax, (0, 0), B, '', PURPLE, lw=4); vec(ax, (0, 0), V, '', RED, lw=3.4); T(ax, V[0] + .95, V[1] + .12, '$v_{ref}$', RED)
    T(ax, .5, -.55, rf'$\frac{{T_1}}{{T}}v_1$', GREEN, ha='left', fs=18); T(ax, -.0, 1.55, rf'$\frac{{T_3}}{{T}}v_3$', PURPLE, ha='right', fs=18); angle(ax, (0, 0), .75, 0, a, '38.3°', RED) if 0 else None
    print('synthesis', x, y, 1 - x - y); return f

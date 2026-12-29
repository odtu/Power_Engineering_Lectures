from A09_lib import *
P = np.pi
def trap(d): return np.interp(np.mod(d, 360), [0, 120, 180, 300, 360], [1, 1, -1, -1, 1])

def bell(ax, x, y, ang, s=1.0, color=INK, n=5):
    """winding on a small core, its axis turned by ang; returns the two ends"""
    c, q = np.cos(np.radians(ang)), np.sin(np.radians(ang)); R = lambda u, v: (x + s * (u * c - v * q), y + s * (u * q + v * c))
    ax.add_patch(Polygon([R(-.9, -.4), R(.6, -.4), R(.9, -.62), R(.9, .62), R(.6, .4), R(-.9, .4)], fc=STEEL, ec=INK, lw=1.8, zorder=3))
    for k in range(n): u = -.72 + 1.1 * k / (n - 1); ax.plot(*zip(R(u, -.46), R(u + .12, .46)), color=ORANGE, lw=2.6, zorder=4)
    return R(-.72, -.46), R(.5, .46)
@fig('EE462/A09_resolver')
def resolver():
    f, ax = cv((-3.3, 13.3), (-3.6, 4), .66)
    bell(ax, 1.6, 0, 0)
    W(ax, (.88, -.46), (.88, -.8), (-.8, -.8)); W(ax, (2.1, .46), (2.1, .9), (-.8, .9))
    term(ax, (-.8, .9), (-.8, -.8)); T(ax, -1.15, .9, 'S4', ha='right'); T(ax, -1.15, -.8, 'S2', ha='right'); T(ax, -1.9, .05, r'$\cos\phi$', BLUE)
    bell(ax, 4.6, -2.3, 90); W(ax, (4.14, -1.8), (-.8, -1.8)); W(ax, (4.14, -3.0), (-.8, -3.0)); term(ax, (-.8, -1.8), (-.8, -3)); T(ax, -1.15, -1.8, 'S3', ha='right'); T(ax, -1.15, -3, 'S1', ha='right'); T(ax, -1.9, -2.4, r'$\sin\phi$', BLUE)
    a = 62; ax.add_patch(Circle((4.6, .2), 1.28, fc='none', ec=GREY, lw=1.4, ls=(0, (5, 4)))); e0, e1 = bell(ax, 4.6, .2, a); ax.plot([4.6, 4.6], [.2, 3.3], color=GREY, lw=1.3, ls=(0, (5, 4))); c, s = np.cos(np.radians(a)), np.sin(np.radians(a)); ax.plot([4.6 + 1.1 * c, 4.6 + 3.3 * c], [.2 + 1.1 * s, .2 + 3.3 * s], color=GREY, lw=1.3, ls=(0, (5, 4)))
    q = np.radians(np.linspace(90, a, 30)); ax.plot(4.6 + 2.8 * np.cos(q), .2 + 2.8 * np.sin(q), color=INK, lw=1.6); tip(ax, (4.6 + 2.8 * np.cos(q[-1]), .2 + 2.8 * np.sin(q[-1])), (np.sin(q[-1]), -np.cos(q[-1])), s=.28); T(ax, 5.45, 3.35, r'$\theta$')
    W(ax, (5.0, .75), (6.2, 1.15), (8.2, 1.15), z=2); W(ax, (4.72, -.65), (6.2, -.85), (8.2, -.85), z=2); el(ax, (8.2, 1.15), (8.2, -.85), 'L', s=.95, color=ORANGE); el(ax, (9.4, -.85), (9.4, 1.15), 'L', s=.95, color=ORANGE); W(ax, (8.72, -.6), (8.72, .9)); W(ax, (8.88, -.6), (8.88, .9)); T(ax, 8.8, -1.8, 'Rotary\ntransformer')
    W(ax, (9.4, 1.15), (10.6, 1.15)); W(ax, (9.4, -.85), (10.6, -.85)); term(ax, (10.6, 1.15), (10.6, -.85)); T(ax, 10.95, 1.15, 'R1', ha='left'); T(ax, 10.95, -.85, 'R2', ha='left'); T(ax, 11.7, .15, r'$\sin(\phi-\theta)$', RED); T(ax, 2.95, 1.6, 'Rotor', fs=16); T(ax, 6.0, -2.4, 'Stator', ha='left', fs=16); return f

@fig('EE462/A09_encoder')
def encoder():
    from matplotlib.patches import Ellipse
    f, ax = cv((-6.3, 6.4), (-3.9, 3.9), .72); cx, cy, a, b = 0, 0, 1.5, 3.4
    ax.add_patch(Rectangle((-3.2, -.22), 3.4, .44, fc=STEEL_SIDE, ec=INK, lw=1.8, zorder=1)); ax.add_patch(Ellipse((.16, 0), 2 * a, 2 * b, fc=GREY, ec=INK, lw=1.6, zorder=2)); ax.add_patch(Ellipse((0, 0), 2 * a, 2 * b, fc='#333333', ec=INK, lw=1.6, zorder=2.1))
    for q in np.radians(np.arange(0, 360, 12)): w = .055; ax.add_patch(Polygon([(r * a * np.cos(q + s), r * b * np.sin(q + s)) for r, s in ((.62, -w), (.94, -w), (.94, w), (.62, w))], fc='white', ec='none', zorder=3))
    ax.add_patch(Rectangle((0, -.22), 3.2, .44, fc=STEEL, ec=INK, lw=1.8, zorder=4)); ax.add_patch(Ellipse((0, 0), .3, .62, fc=STEEL_TOP, ec=INK, lw=1.6, zorder=3.9)); ax.add_patch(Ellipse((3.2, 0), .2, .44, fc=STEEL_TOP, ec=INK, lw=1.6, zorder=4.1))
    y = b * .78
    for x, s, n in ((-5.2, 1, 'Light\nsource'), (5.2, -1, 'Light\nsensor')):
        ax.add_patch(Rectangle((x - .5, y - .45), 1, .9, fc=INK, ec=INK, zorder=3)); ax.add_patch(Circle((x + s * .5, y), .45, fc='#ffd9a0' if s > 0 else STEEL, ec=INK, lw=1.8, zorder=2.9)); [W(ax, (x - s * .5, y + k), (x - s * 1.0, y + k)) for k in (-.2, .2)]; T(ax, x, y - 1.15, n)
    for x0, x1 in ((-4.0, -1.0), (1.2, 4.0)):
        t = np.linspace(0, 1, 200); X = x0 + (x1 - x0 - .3) * t; ax.plot(X, y + .16 * np.sin(2 * P * 5 * t), color=RED, lw=2.2, zorder=6); tip(ax, (x1, y), (1, 0), RED, .4, z=6)
    q = np.radians(np.linspace(-25, -70, 40)); ax.plot(2.35 * np.cos(q), 4.0 * np.sin(q), color=INK, lw=2.4, ls=(0, (4, 2))); tip(ax, (2.35 * np.cos(q[-1]), 4 * np.sin(q[-1])), (2.35 * np.sin(q[-1]), -4 * np.cos(q[-1])), s=.45); T(ax, -3.2, -2.9, 'Encoder wheel'); W(ax, (-1.95, -2.8), (-1.15, -2.3), lw=1.2); return f

@fig('EE462/A09_sensor_table')
def table():
    rows = [('', 'Resolver', 'Optical encoder', 'Hall effect sensors'), ('Principle', 'rotary transformer, sine and\ncosine windings on the stator', 'light through a slotted disc', 'three switches that sense\nthe field of the rotor magnets'), ('Output', 'two analogue ac voltages', 'pulses A, B, Z or a digital code', 'three digital signals'), ('Resolution', 'high', 'highest', '60° electrical'), ('Position known\nat standstill', 'yes', 'absolute type: yes\nincremental type: after index pulse', 'yes, but only the 60° sector'), ('Ruggedness', 'very good: no electronics inside', 'sensitive to dust, shock and heat', 'good'), ('Extra electronics', 'excitation and converter IC', 'counter input', 'none'), ('Cost', 'high', 'medium to high', 'low'), ('Typical use', 'traction and industrial servo', 'servo drives, robots', 'BLDC motors with\nsix-step control')]
    w = (3.0, 5.5, 6.3, 5.5); X = np.r_[0, np.cumsum(w)]; H = [.72, 1.08, .72, .72, 1.08, .72, .72, .72, 1.08]; Y = np.r_[0, -np.cumsum(H)]; f, ax = cv((-.05, X[-1] + .05), (Y[-1] - .05, .05), .76)
    ax.add_patch(Rectangle((0, Y[1]), X[-1], H[0], fc=INK, ec='none'))
    for r, row in enumerate(rows):
        if r and r % 2 == 0: ax.add_patch(Rectangle((0, Y[r + 1]), X[-1], H[r], fc='#f5f5f5', ec='none'))
        for c, s in enumerate(row): t = T(ax, X[c] + .2, (Y[r] + Y[r + 1]) / 2, s, 'white' if r == 0 else INK, ha='left', fs=17, linespacing=1.05); t.set_fontweight('bold' if r == 0 or c == 0 else 'normal')
        ax.plot([0, X[-1]], [Y[r + 1]] * 2, color=LIGHT, lw=1)
    return f

@fig('EE462/A09_bldc_pmsm')
def bp():
    f, ax = plt.subplots(2, 2, figsize=(12.6, 6), gridspec_kw=dict(hspace=.35, wspace=.12)); d = np.linspace(0, 720, 4000); u = d % 360; tz = np.interp(u, [0, 30, 150, 210, 330, 360], [0, 1, 1, -1, -1, 0]); sq = np.where((u >= 30) & (u < 150), .8, np.where((u >= 210) & (u < 330), -.8, 0))
    for c, (e, i, n) in enumerate(((tz, sq, 'BLDC: trapezoidal'), (np.sin(np.radians(d)), .8 * np.sin(np.radians(d)), 'PMSM: sinusoidal'))):
        for r, (y, k, s) in enumerate(((e, BLUE, '$e_a$'), (i, RED, '$i_a$'))): a = ax[r][c]; a.spines[:].set_visible(False); a.set_xticks([]); a.set_yticks([]); a.plot(d, y, color=k, lw=3, solid_joinstyle='miter'); axis(a, s, r'$\theta_e$', y=(-1, 1), color=k); ticks(a, {180: '180°', 360: '360°', 540: '540°', 720: '720°'} if r else {}, y=-1.05, fs=15)
        ax[0][c].text(390, 1.42, n, ha='center', va='bottom', fontsize=20)
    return f

@fig('EE462/A09_bldc_hall')
def hall():
    f, ax = waves(6, w=11.5, h=1.12, ratios=[1.5, .7] * 3); d = np.linspace(0, 419.9, 8400); [a.set_facecolor('none') for a in ax]; f.subplots_adjust(hspace=.2)
    for k in range(3):
        s = 120 * k; u = np.mod(d - s, 360); a, b = ax[2 * k], ax[2 * k + 1]; a.plot(d, trap(d - s), color=GREY, lw=2, ls=(0, (5, 3))); i = np.where(u < 120, .6, np.where((u >= 180) & (u < 300), -.6, 0)); a.plot(d, i, color=PHASE[k], solid_joinstyle='miter'); axis(a, '', r'$\theta_e$', x=(0, 420), y=(-1.05, 1.05)); a.text(-10, 0, f'Phase {"ABC"[k]}', ha='right', va='center')
        h = np.where(u < 180, 1., 0.); b.plot(d, h, color=PHASE[k], solid_joinstyle='miter', lw=2.2); b.set_ylim(-.15, 1.25); b.text(-10, .5, f'Hall {"ABC"[k]}', ha='right', va='center', fontsize=15)
    for a in ax:
        for x in range(60, 421, 60): a.axvline(x, color=LIGHT, lw=1.1, ls=(0, (4, 4)), zorder=0)
    for n, s in enumerate(('1 0 1', '1 0 0', '1 1 0', '0 1 0', '0 1 1', '0 0 1', '1 0 1')): ax[0].text(30 + 60 * n, 1.42, s, ha='center', va='bottom')
    ax[0].text(-10, 1.42, 'Hall A B C', ha='right', va='bottom', fontsize=15)
    for x in range(0, 361, 60): ax[5].text(x, -.25, f'{x}°', ha='center', va='top')
    ax[0].text(66, .95, '$E_a$', color=GREY, va='top') if 0 else None; ax[0].text(162, .72, '$e_a$', color=GREY, ha='left', va='center'); ax[0].text(60, .28, '$i_a$', color=RED, ha='center', va='center'); return f

@fig('EE462/A09_lci_commutation')
def lcic():
    f = plt.figure(figsize=(11.6, 5.2)); a = f.add_axes([.03, .5, .56, .5]); c = f.add_axes([.03, .02, .56, .42]); b = f.add_axes([.68, .12, .32, .74]); d = np.linspace(0, 270, 3000); r = np.radians(d); mu = 14
    for q in (a, c): q.spines[:].set_visible(False); q.set_xticks([]); q.set_yticks([]); q.set_facecolor('none')
    a.plot(d, np.sin(r), color=PHASE[0]); a.plot(d, np.sin(r - 2 * P / 3), color=PHASE[1]); axis(a, '', r'$\theta_e$', x=(0, 270), y=(-1.05, 1.05)); a.text(62, 1.0, '$v_{an}$', color=PHASE[0], ha='right'); a.text(213, 1.08, '$v_{bn}$', color=PHASE[1], ha='left')
    g = lambda s: np.interp(d, [0, 90, 90 + mu, 270], [1, 1, 0, 0]) if s == 0 else np.interp(d, [0, 90, 90 + mu, 210, 210 + mu, 270], [0, 0, 1, 1, 0, 0])
    c.plot(d, g(0), color=PHASE[0]); c.plot(d, g(1), color=PHASE[1]); axis(c, '', r'$\theta_e$', x=(0, 270), y=(0, 1.35)); c.text(45, 1.05, '$i_a$', color=PHASE[0], ha='center', va='bottom'); c.text(180, 1.05, '$i_b$', color=PHASE[1], ha='center', va='bottom'); ymark(c, 1, '$I_d$')
    for x in (90, 90 + mu, 150): a.plot([x, x], [-1.2, np.sin(np.radians(x))], color=GREY, lw=1.1, ls=(0, (4, 4)), zorder=0); c.plot([x, x], [0, 1.6], color=GREY, lw=1.1, ls=(0, (4, 4)), zorder=0)
    m = (d > 90) & (d < 150); a.fill_between(d[m], np.sin(r[m]), np.sin(r[m] - 2 * P / 3), color=GREEN, alpha=.16, lw=0); a.text(113, .25, '$v_{bn}<v_{an}$', color=GREEN, ha='center', va='center'); dim(a, 90, 150, -.88, ''); a.text(154, -.88, 'advance angle', va='center', fontsize=16); a.text(120, -.8, r'$\beta$', ha='center', va='bottom'); c.text(90 + mu / 2, -.1, 'overlap', ha='center', va='top', fontsize=15)
    n = np.arange(1, 32); h = np.array([1 / k if k % 6 in (1, 5) else 0 for k in n]); b.vlines(n[h > 0], 0, 100 * h[h > 0], color=[RED if k == 1 else BLUE for k in n[h > 0]], lw=7); b.spines[['top', 'right']].set_visible(False); b.set_ylim(0, 108); b.set_xlim(0, 32); b.set_xticks([1, 5, 7, 11, 13, 17, 19, 23, 25, 29, 31]); b.set_xticklabels(['1', '5', '7', '11', '13', '17', '19', '23', '25', '29', '31'], fontsize=13); b.set_title('Current harmonics, % of fundamental', loc='left', fontsize=FS); b.set_xlabel('harmonic order $n$')
    for k in (5, 7, 11, 13): b.text(k, 100 / k + 2, f'{100 / k:.0f}' if k != 7 else '14', ha='center', va='bottom', fontsize=15)
    return f

@fig('EE462/A09_cyclo_circuit')
def cyc():
    f, ax = cv((-2.2, 16.4), (-1.1, 6.6), .62)
    for x0, up, sx, xs in ((2, 1, 1, 0), (10.4, 0, -1, 14.2)):
        X = (x0, x0 + 1.8); n = 'P' if up else 'N'
        for j, x in enumerate(X):
            for y0, y1, r in ((0, 2.1, 1), (2.9, 5, 0)): el(ax, (x, y0) if up else (x, y1), (x, y1) if up else (x, y0), 'SCR', s=.95, gate=1); T(ax, x - .62, (y0 + y1) / 2, f'${n}_{((1, 3), (4, 2))[r][j]}$', fs=15)
            W(ax, (x, 2.1), (x, 2.9))
        W(ax, (X[0], 0), (X[1], 0)); W(ax, (X[0], 5), (X[1], 5)); near, far = (X if up else X[::-1]); ya, yb = 2.9, 2.1; s = 1 if up else -1; xv = xs
        el(ax, (xv, 1.7), (xv, 3.3), 'V'); W(ax, (xv, 3.3), (xv, 4.0) if 0 else (xv, 2.9 + .4)); W(ax, (xv, 3.3), (near - s * .95, 3.3), (near - s * .95, 2.85), (near, 2.85)); hw(ax, 2.15, near - s * .95, far, [near]); W(ax, (xv, 1.7), (near - s * .95, 1.7), (near - s * .95, 2.15)); dot(ax, (near, 2.85), (far, 2.15)); T(ax, xv - s * .85, 2.5, '$v_s$', BLUE); T(ax, xv - s * .35, 3.25, '+', BLUE); T(ax, xv - s * .35, 1.75, '\u2212', BLUE)
        ax.add_patch(Rectangle((x0 - .95 if up else x0 - .95, -.35), 3.45, 5.7, fc='none', ec=RED if up else BLUE, lw=1.6, ls=(0, (6, 4)))); T(ax, x0 + .8, 5.8, 'Positive converter' if up else 'Negative converter', RED if up else BLUE)
    W(ax, (3.8, 5), (10.4, 5)); W(ax, (3.8, 0), (10.4, 0)); dot(ax, (6.9, 5), (6.9, 0)); el(ax, (6.9, 5), (6.9, 2.6), 'R'); el(ax, (6.9, 2.6), (6.9, 0), 'L'); T(ax, 7.5, 1.3, 'Load', ha='left', fs=16) if 0 else None; pms(ax, (7.75, 4.5), (7.75, .5), '$v_o$'); on(ax, 6.9, 4.65, (0, -1), '$i_o$', off=(-.5, 0)); T(ax, 6.2, 2.45, 'Load', fs=16, ha='right'); on(ax, 5.3, 5, (1, 0)); on(ax, 8.8, 5, (1, 0), color=BLUE); return f

def cyvo(d, al, n=2):
    """single-phase cycloconverter, resistive load, n input cycles per output half cycle; al = firing angles (degrees) of the 2n pulses"""
    p = np.floor(d / 180).astype(int); u = np.mod(d, 180); s = np.where((p // (2 * n)) % 2 == 0, 1, -1); return s * np.where(u >= np.array(al)[p % (2 * n)], np.sin(np.radians(u)), 0), s, p
@fig('EE462/A09_cyclo_wave')
def cyw():
    f, ax = waves(2, w=11.5, h=2.9); d = np.linspace(0, 1799.9, 9000); vo, s, p = cyvo(d, [0] * 4); ax[0].plot(d, np.sin(np.radians(d)), color=BLUE); axis(ax[0], '$v_s$', x=(0, 1800), y=(-1, 1), color=BLUE); a = ax[1]; a.fill_between(d, vo, 0, color=np.array([1, 0, 0]) * 0 + [.81, .04, .17], alpha=.12, lw=0); a.plot(d, vo, color=RED); a.plot(d, np.sin(np.radians(d / 4)), color=INK, lw=2, ls=(0, (6, 4))); axis(a, '$v_o$', x=(0, 1800), y=(-1, 1), color=RED); a.set_ylim(-1.75, 1.32)
    for q in ax: [guide(q, x, -1.2, 1.25) for x in (720, 1440)]
    ax[0].text(360, 1.12, 'positive converter', ha='center', va='bottom', color=RED); ax[0].text(1080, 1.12, 'negative converter', ha='center', va='bottom', color=BLUE); dim(a, 0, 1440, -1.32, 'one output period = 4 input periods, $f_o=f_s/4$', above=False); return f

@fig('EE462/A09_cyclo_firing')
def cyf():
    f, ax = waves(4, w=10.5, h=1.75); d = np.linspace(0, 1709.9, 12000); axs = ax; axs[0].plot(d, np.sin(np.radians(d)), color=BLUE); axis(axs[0], '$V_s$', '', x=(0, 1710), y=(-1, 1), color=BLUE); axs[0].text(1740, .98, 'Input voltage', ha='right', va='bottom') if 0 else None
    for a, al, n in zip(axs[1:], ([0] * 4, [60] * 4, [60, 0, 0, 60]), ('Output, zero firing angle', 'Output, 60° firing angle', 'Output, varying firing angle')):
        vo, s, p = cyvo(d, al); a.plot(d, vo, color=RED, lw=2.4); m = s * (1 + np.cos(np.radians(np.array(al)[p % 4]))) / P; a.plot(d, m, color=INK, lw=2, ls=(0, (6, 3))); axis(a, '$V_o$', r'$\omega t$' if a is axs[3] else '', x=(0, 1710), y=(-1, 1), color=RED); a.text(1080, .55, n, ha='center', va='center')
    axs[0].text(1080, 1.15, 'Input voltage', ha='center', va='bottom'); note(axs[1], 'Average voltage\nper pulse', (640, .637), (640, 1.55), fontsize=15) if 0 else axs[1].annotate('average per pulse', (1300, -.637), (1475, -.8), ha='left', va='center', fontsize=15, arrowprops=dict(arrowstyle='-', lw=1.1))
    for a in axs: [guide(a, x, -1.25, 1.25) for x in (720, 1440)]
    return f

@fig('EE462/A09_cyclo_3ph')
def cy3():
    N, ma, lag = 3, .85, 50; t = np.linspace(-240, 360, 60001); w = N * t; ref = ma * np.sin(np.radians(t)); vk = lambda k: np.sin(np.radians(w - 60 * k)); f, ax = plt.subplots(2, 1, figsize=(11.5, 7.4), sharex=True, gridspec_kw=dict(hspace=.12, height_ratios=[1.15, 1]))
    pos = np.mod(t - lag, 360) < 180; fire = {1: [], -1: []}
    for sg in (1, -1):                       # cosine-crossing method: phase k of the positive (negative) group starts when its cosine crosses the reference
        for k in range(-22, 6 * N + 6):
            c = sg * np.cos(np.radians(w - 60 * k - 60 - (0 if sg > 0 else 180))); win = (w >= 60 * k + 60 + (0 if sg > 0 else 180)) & (w <= 60 * k + 240 + (0 if sg > 0 else 180)); q = np.where(win & (sg * (c - ref) <= 0))[0]
            if len(q): fire[sg].append((q[0], k))
    out = np.full(len(t), np.nan)
    for sg, m in ((1, pos), (-1, ~pos)):
        sel = np.full(len(t), -99); [sel.__setitem__(slice(i, None), k) for i, k in sorted(fire[sg])]; first = sel == -99; sel[first] = sorted(fire[sg])[0][1] - 1; out[m] = np.sin(np.radians(w - 60 * sel))[m]
    a, b = ax; m = t >= 0; t, w, out, ref = t[m], w[m], out[m], ref[m]; print('cyclo output fundamental', 2 * np.mean(out * np.sin(np.radians(t))), 2 * np.mean(out * np.cos(np.radians(t))))
    for k in range(6): a.plot(t, vk(k), color='#b9c3d6', lw=1.3)
    a.plot(t, out, color=BLUE, lw=2.2, solid_joinstyle='miter'); a.plot(t, .955 * ref, color=INK, lw=2.4, ls=(0, (6, 4))); b.plot(t, 1.0 * np.sin(np.radians(t - lag)), color=RED, lw=3)
    for q in ax: q.spines[:].set_visible(False); q.set_xticks([]); q.set_yticks([]); q.plot([0, 366], [0, 0], color=INK, lw=1.4); q.plot([0, 0], [-1.1, 1.1], color=INK, lw=1.4)
    a.set_ylim(-1.12, 1.2); b.set_ylim(-1.75, 2.1); a.set_xlim(-14, 372); a.text(-4, .5, 'Voltage', rotation=90, ha='right', va='center', color=BLUE); b.text(-4, 0, 'Current', rotation=90, ha='right', va='center', color=RED); E_ = (0, lag, 180, lag + 180, 360)
    for x in E_[1:-1]: b.plot([x, x], [-1.7, 2.1], color=GREY, lw=1.1, ls=(0, (4, 4)), zorder=0); a.plot([x, x], [-1.12, 1.1], color=GREY, lw=1.1, ls=(0, (4, 4)), zorder=0)
    for x0, x1, s in zip(E_[:-1], E_[1:], ('Invert', 'Rectify', 'Invert', 'Rectify')): dim(b, x0, x1, 1.5, s)
    for x0, x1, s, c in ((0, lag, '', BLUE), (lag, lag + 180, 'Converter 1', RED), (lag + 180, 360, 'Converter 2', BLUE)): b.add_patch(Rectangle((x0 + .8, -1.65), x1 - x0 - 1.6, .4, fc=c, alpha=.85, ec='none')); b.text((x0 + x1) / 2, -1.46, s or '2', color='white', ha='center', va='center')
    b.text(140, .4, 'Fundamental current', color=RED, ha='center', va='center'); return f

@fig('EE462/A09_synrm')
def synrm():
    f = plt.figure(figsize=(11, 5.3)); ax = f.add_axes([0, 0, .5, 1]); ax.set_aspect('equal'); ax.axis('off'); ax.set_xlim(-3.5, 3.9); ax.set_ylim(-3.5, 3.55); ax.add_patch(Circle((0, 0), 3.1, fc=STEEL, ec=INK, lw=2))
    for a in np.radians(np.arange(0, 360, 15) + 7.5): u, v = np.array([np.cos(a), np.sin(a)]), np.array([-np.sin(a), np.cos(a)]); ax.add_patch(Polygon([2.16 * u + .09 * v, 2.66 * u + .13 * v, 2.66 * u - .13 * v, 2.16 * u - .09 * v], fc=ORANGE, ec=INK, lw=1))
    ax.add_patch(Circle((0, 0), 2.1, fc='white', ec=INK, lw=1.8)); rot = ax.add_patch(Circle((0, 0), 2.0, fc=STEEL, ec=INK, lw=1.8)); clip = Circle((0, 0), 1.92, transform=ax.transData)
    from matplotlib.patches import Wedge
    for q0 in (45, 135, 225, 315):
        c = 2.55 * np.array([np.cos(np.radians(q0)), np.sin(np.radians(q0))])
        for r, w in ((1.98, .2), (1.55, .19), (1.13, .17)): p = Wedge(c, r, 0, 360, width=w, fc='white', ec=INK, lw=1.2); ax.add_patch(p); p.set_clip_path(clip)
    ax.add_patch(Circle((0, 0), .42, fc=STEEL_SIDE, ec=INK, lw=1.6)); vec(ax, (0, 0), (3.45, 0), '$d$', RED, 1, (12, 0)); vec(ax, (0, 0), (2.42, 2.42), '$q$', BLUE, 1, (10, 10)); T(ax, 0, 3.32, '') ; note(ax, 'flux barrier\n(air)', (-.62, 1.32), (-2.6, 3.2), fontsize=16, zorder=8)
    b = f.add_axes([.58, .1, .42, .82]); b.spines[:].set_visible(False); b.set_xticks([]); b.set_yticks([]); g = np.linspace(0, 90, 300); b.plot(g, np.sin(np.radians(2 * g)), color=RED, lw=3); axis(b, '$T$', r'$\gamma$', x=(0, 95), y=(0, 1.1), color=RED); ticks(b, {45: '45°', 90: '90°'}); guide(b, 45, 0, 1); b.text(47, 1.2, r'$T=\frac{3}{2}\,p\,(L_d-L_q)\,i_d\,i_q$', ha='center', va='center', fontsize=20); b.text(47, .5, r'$\propto\,(L_d-L_q)\,\hat{I}^2\sin 2\gamma$', ha='center', va='center', bbox=dict(fc='white', ec='none')); b.text(48, -.2, r'angle of the current vector from the $d$ axis', ha='center', va='top', fontsize=16); return f

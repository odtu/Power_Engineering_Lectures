from A09_lib import *
P = np.pi
def pwm(ma, mf, periods=1, n=120000, level=2):
    """sine-triangle PWM of three legs, carrier peak at 0, v_AB1 rising at 0; returns angle, carrier, references, leg voltages (0..1)"""
    t = (np.arange(n) + .5) / n * 2 * P * periods; c = 2 / P * np.arcsin(np.cos(mf * t)); m = [ma * np.sin(t - P / 6 - 2 * P / 3 * k) for k in range(3)]
    s = [(q > c) * 1. for q in m] if level == 2 else [((q > (c + 1) / 2) * 1. + (q > (c - 1) / 2) * 1.) / 2 for q in m]
    return t, c, m, s
def spec(v): return 2 * np.abs(np.fft.rfft(v)) / len(v) / 2 ** .5
def thd(v): F = spec(v); return (np.mean(v ** 2) - F[1] ** 2 - v.mean() ** 2) ** .5 / F[1]
PI4 = {P: r'$\pi$', 2 * P: r'$2\pi$', 3 * P: r'$3\pi$'}
def vd(ax, x, y0, y1, s='$V_d$', dx=.12, color=INK):
    ax.annotate('', (x, y1), (x, y0), arrowprops=dict(arrowstyle='<|-|>', color=color, lw=1.2, mutation_scale=11, shrinkA=0, shrinkB=0), zorder=6); ax.text(x + dx, (y0 + y1) / 2, s, ha='left', va='center', color=color, zorder=6, bbox=dict(fc='white', ec='none', pad=1))

@fig('EE462/vsi_pwm2')
def pwm2():
    t, c, m, s = pwm(.8, 9); f, ax = waves(4, w=12, h=2.1, ratios=[1.7, 1, 1, 1.6]); [a.set_facecolor('none') for a in ax]; X = (0, 2 * P)
    ax[0].plot(t, c, color=INK, lw=1.6)
    for q, k in zip(m, PHASE): ax[0].plot(t, q, color=k, lw=2.2)
    axis(ax[0], '$v$', x=X, y=(-1, 1)); ymark(ax[0], 0, '0'); lab = dict(ha='center', va='bottom')
    for n, x, k in (('$v_{mA}$', 1.72, 0), ('$v_{mB}$', 3.85, 1), ('$v_{mC}$', 5.93, 2)): ax[0].text(x, 1.0, n, color=PHASE[k], **lab)
    ax[0].text(.95, 1.0, '$v_{cr}$', **lab); vd(ax[0], 2.42, 0, 1, r'$\hat{V}_{cr}$', .08); vd(ax[0], 4.87, 0, .8, r'$\hat{V}_m$', -.34); ax[0].plot([2.1, 2.55], [1, 1], color=INK, lw=1); ax[0].plot([4.45, 5], [.8, .8], color=INK, lw=1)
    for a, y, n, k in ((ax[1], s[0], '$v_{AN}$', 0), (ax[2], s[1], '$v_{BN}$', 1)): a.plot(t, y, color=PHASE[k], lw=2.2, solid_joinstyle='miter'); axis(a, n, x=X, y=(0, 1), color=PHASE[k]); ymark(a, 0, '0')
    vd(ax[1], 2.42, 0, 1); vd(ax[2], 3.7, 0, 1); v = s[0] - s[1]; b = ax[3]; b.plot(t, v, color=INK, lw=2, solid_joinstyle='miter'); b.plot(t, .612 * .8 * 2 ** .5 * np.sin(t), color=GREEN); axis(b, '$v_{AB}$', x=X, y=(-1, 1)); ymark(b, 0, '0'); b.text(P, -.1, r'$\pi$', ha='right', va='top'); b.text(2 * P, .1, r'$2\pi$', ha='center', va='bottom')
    note(b, '$v_{AB1}$', (2.35, .49), (3.0, .85), GREEN, ha='left'); vd(b, 3.5, 0, 1)
    e = t[1:][(np.abs(np.diff(s[0])) + np.abs(np.diff(s[1]))) > .5]
    import matplotlib.patches as mp
    f.canvas.draw()
    for x in e[e < 2.2]: f.add_artist(mp.ConnectionPatch((x, np.interp(x, t, c)), (x, -.02), 'data', 'data', axesA=ax[0], axesB=b, color=GREY, lw=1, ls=(0, (4, 4))))
    return f

def bars(a, v, top, lab1, yt=(.1, .2)):
    F = spec(v); n = np.arange(67); a.vlines(n[1:67][F[1:67] > .012], 0, np.minimum(F[1:67][F[1:67] > .012], top), color=BLUE, lw=4.5); a.spines[['left', 'bottom']].set_visible(True); a.set_xlim(-.2, 67.5); a.set_ylim(0, top)
    q = [1] + list(range(5, 66, 5)); a.set_xticks(q); a.set_xticklabels([str(k) for k in q]); a.tick_params(length=4); a.set_yticks([0, *yt]); a.set_yticklabels(['0', *map(str, yt)]); a.grid(axis='y', color=LIGHT, lw=1); a.set_axisbelow(True); a.text(67.4, -.035 * top / .3, '$n$', ha='right', va='top'); a.annotate(lab1, (1.2, top * .86), (5, top * .86), va='center', arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.2)); a.set_title('$V_{ABn}/V_d$', loc='left', fontsize=FS, pad=6)

@fig('EE462/vsi_pwm3')
def pwm3():
    t, c, m, s = pwm(.8, 15); v = s[0] - s[1]; F = np.fft.rfft(s[0] - (s[0] + s[1] + s[2]) / 3) / len(t); n = np.arange(len(F)); I = np.zeros_like(F); I[2:400] = F[2:400] / (1j * n[2:400])
    h = np.fft.irfft(I * len(t), len(t)); f1 = np.sin(t - P / 6 - np.radians(39)); i = f1 + h * (.0773 * np.sqrt(.5) / h.std()); T = np.r_[t, t + 2 * P]; f, ax = plt.subplots(3, 1, figsize=(10.4, 7.4), gridspec_kw=dict(hspace=.42, height_ratios=[1, 1, 1.5]))
    for a in ax[:2]: a.spines[:].set_visible(False); a.set_xticks([]); a.set_yticks([])
    ax[0].plot(T, np.tile(v, 2), color=INK, lw=1.6, solid_joinstyle='miter'); axis(ax[0], '$v_{AB}$', x=(0, 4 * P), y=(-1, 1)); ax[1].plot(T, np.tile(i, 2), color=RED, lw=2.2); axis(ax[1], '$i_A$', x=(0, 4 * P), y=(-1.1, 1.1), color=RED)
    for a in ax[:2]: ymark(a, 0, '0'); a.vlines(list(PI4), -.06, .06, color=INK, lw=1.4)
    for x, s_ in PI4.items(): ax[0].text(x - .12, -.12 if x != 2 * P else .12, s_, ha='right', va='top' if x != 2 * P else 'bottom'); ax[1].text(x + .1, -.13, s_, ha='left', va='top')
    vd(ax[0], P + .35, 0, 1); ax[0].text(4 * P, 1.18, 'THD = 92.07%', ha='right', va='bottom'); ax[1].text(4 * P, 1.0, 'THD = 7.73%', ha='right', va='bottom')
    bars(ax[2], v, .3, '$V_{AB1}=0.49\\,V_d$')
    for x, y, s_ in ((15, .15, r'$m_f\pm2$'), (30, .21, r'$2m_f\pm1$'), (45, .125, r'$3m_f\pm2$'), (60, .082, r'$4m_f\pm1$')): ax[2].text(x, y, s_, ha='center', va='bottom', bbox=dict(fc='white', ec='none', pad=1))
    ax[2].text(67, .26, 'THD = 92.07%', ha='right', va='center', bbox=dict(fc='white', ec='none', pad=1)); return f

@fig('EE462/vsi_pwm4')
def pwm4():
    t, c, m, s = pwm(2, 15); v = s[0] - s[1]; T = np.r_[t, t + 2 * P]; f, ax = plt.subplots(3, 1, figsize=(10.4, 7.6), gridspec_kw=dict(hspace=.4, height_ratios=[1.35, 1, 1.35])); a, b, d = ax; a.plot(T, np.tile(c, 2), color=INK, lw=1.3)
    for q, k in zip(m, PHASE): a.plot(T, np.tile(q, 2), color=k, lw=2.2)
    a.spines[['bottom', 'top', 'right']].set_visible(False); a.set_xlim(0, 4 * P * 1.07); a.set_ylim(-2.2, 2.3); a.set_xticks([]); a.set_yticks([-2, -1, 0, 1, 2]); a.set_yticklabels(['\u22122', '\u22121', '0', '1', '2']); a.axhline(0, color=INK, lw=1, xmax=1 / 1.07)
    for k, n in enumerate(('$v_{mA}$', '$v_{mB}$', '$v_{mC}$')): a.text(2 * P / 3 * (k + 1), 2.1, n, color=PHASE[k], ha='center', va='bottom')
    a.annotate('$v_{cr}$', (5 * 2 * P / 15, 1), (5 * 2 * P / 15, 1.42), ha='center', va='center')
    b.spines[:].set_visible(False); b.set_xticks([]); b.set_yticks([]); b.plot(T, np.tile(v, 2), color=INK, lw=2, solid_joinstyle='miter'); axis(b, '$v_{AB}$', x=(0, 4 * P), y=(-1, 1)); ymark(b, 0, '0'); vd(b, P + .35, 0, 1)
    for x, s_ in PI4.items(): b.text(x - .08, -.12 if x != 2 * P else .12, s_, ha='right', va='top' if x != 2 * P else 'bottom')
    bars(d, v, .3, '$V_{AB1}=0.744\\,V_d$'); return f

@fig('EE462/vsi_pwm5')
def pwm5():
    M = np.r_[np.linspace(0, 1, 5), np.linspace(1.02, 3.24, 60)]; V = []
    for ma in M: t, c, m, s = pwm(max(ma, 1e-6), 15, n=30000); V.append(spec(s[0] - s[1])[1])
    from numpy.polynomial import Polynomial as Q
    V = np.array(V); e = M > 1; th = np.where(M > 1, .6124 * 2 / P * (M * np.arcsin(1 / np.maximum(M, 1)) + np.sqrt(np.maximum(0, 1 - 1 / np.maximum(M, 1) ** 2))), .6124 * M); w = np.clip((M - 2) / 1.24, 0, 1); V = th + w * (.7797 - th[-1])
    f, ax = plt.subplots(figsize=(6, 6.6)); ax.spines[:].set_visible(False); ax.set_xticks([]); ax.set_yticks([]); ax.plot(M, V, color=BLUE, lw=3); axis(ax, r'$\dfrac{V_{AB1}}{V_d}$', '$m_a$', x=(0, 3.5), y=(0, .82))
    for x, y in ((1, .612), (2, .744), (3.24, .78)): ax.plot([x, x, 0], [0, y, y], color=GREY, lw=1.1, ls=(0, (4, 4)), zorder=0); ax.text(-.08, y + (.012 if y > .77 else -.008 if y > .7 else 0), f'{y:g}', ha='right', va='center')
    ticks(ax, {1: '1', 2: '2', 3.24: '3.24'}); return f

@fig('EE462/vsi_controller')
def ctrl():
    f, ax = cv((-1.4, 14.2), (-4.7, 5.6), .68); T(ax, -.8, .4, r'$\omega_{r,ref}$'); W(ax, (-1.3, 0), (-.1, 0), head=True); bx(ax, .9, 0, 2, 1.1); W(ax, (.2, -.28), (.45, -.28), (.65, .28), (1.15, .28), (1.35, -.28), (1.6, -.28), z=4)
    W(ax, (1.9, 0), (4.96, 0), head=True); dot(ax, (2.5, 0)); W(ax, (2.5, 0), (2.5, 1.95), (3.3, 1.95), head=True); bx(ax, 4.15, 1.95, 1.7, 1.2, 'Voltage\nBoost'); T(ax, 3.65, -.42, r'$\omega^*_{r,ref}$'); T(ax, 4.75, -.42, '+'); sj(ax, 5.4, 0)
    hw(ax, 1.95, 5, 6.5, [5.4]); W(ax, (6.5, 1.95), (6.5, .3), (7.2, .3), head=True); T(ax, 6.9, .72, '$V_s$', BLUE); W(ax, (5.82, 0), (7.2, 0), head=True); T(ax, 6.6, -.35, r'$\omega_s$'); bx(ax, 8.4, 0, 2.4, 1.4, 'PWM\nController')
    bx(ax, 8.3, 2.9, 2.75, 1.2, 'Slip\nCompensation'); W(ax, (6.93, 2.9), (5.4, 2.9), (5.4, .42), head=True); T(ax, 5.8, .72, '+'); bx(ax, 7.4, -1.85, 1.9, 1.5, 'Current\nLimiter\nCircuit'); W(ax, (6.45, -1.85), (5.4, -1.85), (5.4, -.42), head=True); T(ax, 5.75, -.65, '\u2212')
    bx(ax, 7.4, -4, 1.9, 1.2, '$V_d$\nLimiter'); W(ax, (7.4, -3.4), (7.4, -2.6), head=True); T(ax, 9.4, -4, 'Measured $V_d$', ha='left'); W(ax, (9.3, -4), (8.35, -4), head=True)
    hw(ax, 0, 9.6, 11.2, [10.4]); tip(ax, (11.4, 0), (1, 0)); W(ax, (11.2, 0), (11.25, 0)); bx(ax, 12.4, 0, 2, 1.1, 'Inverter'); bx(ax, 12.4, 3.4, 2, 1.1, 'Rectifier'); W(ax, (12.4, 4.7), (12.4, 3.95)); T(ax, 12.4, 5, 'ac input')
    for x in (11.7, 13.1): W(ax, (x, 2.85), (x, .55)); dot(ax, (x, 2.1))
    el(ax, (11.7, 2.1), (13.1, 2.1), 'C', s=.8); T(ax, 11.95, 1.75, '\u2212', BLUE); T(ax, 12.85, 1.75, '+', BLUE); T(ax, 12.4, 1.42, '$V_d$', BLUE); W(ax, (12.4, -.55), (12.4, -1.2)); motor(ax, 12.4, -1.95, .75, 'Motor')
    term(ax, (11.7, 1.1), r=.15); W(ax, (11.55, 1.1), (10.4, 1.1), color=RED); T(ax, 11, 1.45, '$I_o$', RED); dot(ax, (10.4, 1.1), color=RED); W(ax, (10.4, 1.1), (10.4, 4.6), (4.15, 4.6), (4.15, 2.55), head=True, color=RED); W(ax, (10.4, 2.9), (9.68, 2.9), head=True, color=RED); dot(ax, (10.4, 2.9), color=RED); W(ax, (10.4, 1.1), (10.4, -1.85), (8.35, -1.85), head=True, color=RED)
    return f

def drive(front, link, inv):
    f, ax = cv((-1.9, 13.2), (-.6, 5.2), .66); W(ax, (-1.7, 2.3), (0, 2.3)); T(ax, -.9, 3.05, 'ac line\ninput'); bx(ax, 1.1, 2.3, 2.2, 2.4); el(ax, (1.1, 1.35), (1.1, 3.25), front, s=1.15); W(ax, (1.1, 1.1), (1.1, 0), (8, 0), (8, 1.1)); W(ax, (1.1, 3.5), (1.1, 4.4), (8, 4.4), (8, 3.5))
    if link == 'L' or link == 'LC':
        x = 4.1 if link == 'L' else 2.9; ax.add_patch(Rectangle((x - .85, 4.35), 1.7, .1, fc='white', ec='none', zorder=2.5)); el(ax, (x - .85, 4.4), (x + .85, 4.4), 'L')
        if link == 'L': W(ax, (3.6, 5.0), (4.7, 5.0), color=RED, head=True); T(ax, 3.25, 5, '$i_d$', RED)
    if 'C' in link: dot(ax, (4.8, 4.4), (4.8, 0)); el(ax, (4.8, 4.4), (4.8, 0), 'C'); T(ax, 5.35, 3.6, '+', BLUE); T(ax, 5.35, .8, '\u2212', BLUE); T(ax, 5.6, 2.2, '$V_d$', BLUE)
    bx(ax, 8, 2.3, 2.6, 2.4)
    if inv == 'V':
        W(ax, (7.5, 1.6), (7.5, 1.95), z=4); W(ax, (7.5, 2.65), (7.5, 3), z=4); W(ax, (7.5, 2.65), (7.05, 1.95), z=4, head=True); W(ax, (7.5, 3), (8.6, 3), z=4); W(ax, (7.5, 1.6), (8.6, 1.6), z=4); el(ax, (8.6, 1.6), (8.6, 3), 'D', s=.95); dot(ax, (8, 3), (8, 1.6)); W(ax, (8, 3), (8, 3.5), z=4); W(ax, (8, 1.6), (8, 1.1), z=4)
    else:
        el(ax, (7.6, 3.4), (7.6, 2.3), 'SCR', s=.9, gate=-1); el(ax, (7.6, 2.3), (7.6, 1.2), 'D', s=.9); dot(ax, (7.6, 2.3)); el(ax, (7.6, 2.3), (9.0, 2.3), 'C', s=.75)
    for y in (1.9, 2.3, 2.7): W(ax, (9.3, y), (11.4, y), z=1)
    motor(ax, 11.9, 2.3, 1.15); return f
@fig('EE462/converter1')
def conv1(): return drive('D', 'C', 'V')
@fig('EE462/converter2')
def conv2(): return drive('SCR', 'LC', 'V')
@fig('EE462/converter3')
def conv3(): return drive('SCR', 'L', 'I')

@fig('EE462/current_source_inverter')
def csi():
    f = plt.figure(figsize=(6.9, 8.2)); ax = f.add_axes([0, .27, 1, .73]); ax.set_aspect('equal'); ax.axis('off'); ax.set_xlim(-3.6, 10); ax.set_ylim(-.4, 10.8); X = (1.4, 3.8, 6.2)
    el(ax, (-3.4, 10), (-.2, 10), 'L'); T(ax, -1.8, 10.55, '$L_d$'); W(ax, (-.2, 10), (6.2, 10)); on(ax, .5, 10, (1, 0), '$i_d$'); W(ax, (-3.4, 0), (6.2, 0)); dot(ax, (1.4, 10), (3.8, 10), (1.4, 0), (3.8, 0))
    Y = (5.4, 5, 4.6)
    for k, x in enumerate(X):
        el(ax, (x, 10), (x, 8.3), 'SCR', gate=1); W(ax, (x, 8.3), (x, 7.4)); el(ax, (x, 7.4), (x, 5.9), 'D', fill='white'); W(ax, (x, 5.9), (x, 4.1)); el(ax, (x, 4.1), (x, 2.6), 'D', fill='white'); W(ax, (x, 2.6), (x, 1.7)); el(ax, (x, 1.7), (x, 0), 'SCR', gate=1)
        hw(ax, Y[k], x, 7.6, [q for q in X if q > x], PHASE[k]); term(ax, (x, Y[k]), color=PHASE[k]); T(ax, x - .35, Y[k] + (.28 if k == 0 else 0), 'abc'[k] and f'${"abc"[k]}$', PHASE[k])
    for y0, y1 in ((8.3, 7.4), (1.7, 2.6)):
        el(ax, (1.4, y0), (3.8, y0), 'C', s=.7); el(ax, (3.8, y0), (6.2, y0), 'C', s=.7); el(ax, (1.4, y1), (3.4, y1), 'C', s=.7); hw(ax, y1, 3.4, 6.2, [3.8]); dot(ax, *[(x, y0) for x in X], (1.4, y1), (6.2, y1))
    motor(ax, 8.7, 5, 1.2, fs=16); on(ax, 6.95, 5.4, (1, 0), '$i_a$', PHASE[0], (0, .42), .34)
    b = f.add_axes([.12, 0, .8, .25]); b.spines[:].set_visible(False); b.set_xticks([]); b.set_yticks([]); t = np.linspace(0, 430, 2000); v = -np.sin(np.radians(t)); u = t % 360; i = .62 * (((u > 270) | (u < 30)) * 1. - ((u > 90) & (u < 210)) * 1.); b.plot(t, v, color=BLUE); b.plot(t, i, color=RED, solid_joinstyle='miter')
    axis(b, '', y=(-1.7, 1.5)); ymark(b, 0, '0'); b.text(42, .55, '$i_a$', color=RED, va='center'); b.text(232, 1.15, '$v_a$', color=BLUE, ha='center')
    for x, s in ((30, -1), (90, -1), (210, 1), (270, 1), (390, -1)): y = -np.sin(np.radians(x)); b.annotate('', (x, y + .62 * s), (x, y), arrowprops=dict(arrowstyle='-|>', color=BLUE, lw=2, mutation_scale=15, shrinkA=0, shrinkB=0))
    return f

@fig('EE462/symmetrical_cable')
def cable():
    f, ax = cv((-2.3, 9.8), (-2.9, 2.2), .72); C = ((0, .82), (-.75, -.48), (.75, -.48))
    for x in (0, 5.6):
        ax.add_patch(Circle((x, 0), 2, fc='white', ec=INK, lw=6 if x == 0 else 1.8)); 
        if x: ax.add_patch(Circle((x, 0), 1.86, fc='white', ec=INK, lw=1.8))
        for (a, b), k in zip(C, PHASE): ax.add_patch(Circle((x + a, b), .56, fc='white', ec=k, lw=3)); ax.add_patch(Circle((x + a, b), .34, fc='#d9a066', ec='none'))
    for a, b in ((0, -1.12), (-1.02, .55), (1.02, .55)): ax.add_patch(Circle((5.6 + a, b), .2, fc=GREEN, ec='none'))
    T(ax, 0, -2.5, 'PE-conductor and shield'); W(ax, (8.4, .3), (7.65, .3), head=True); T(ax, 8.5, .3, 'Shield', ha='left'); W(ax, (8.4, -1.12), (5.85, -1.12), head=True, z=5); T(ax, 8.5, -1.12, 'PE', GREEN, ha='left'); return f

@fig('EE462/torque_pulsations')
def tpuls():
    f, ax = cv((-3.6, 14.4), (-1.9, 6.2), .62)
    for x0, h, lab in ((0, 7, 1), (8.6, 5, -1)):
        ax.add_patch(Circle((x0, 0), 1.55, fc=STEEL, ec=INK, lw=2)); dot(ax, (x0, 0)); r = .9; q = np.radians(np.linspace(35, 125, 40)); ax.plot(x0 + r * np.cos(q), r * np.sin(q), color=INK, lw=1.8); tip(ax, (x0 + r * np.cos(q[-1]), r * np.sin(q[-1])), (-np.sin(q[-1]), np.cos(q[-1])), s=.28); T(ax, x0, -.6, r'$\omega_r\approx\omega_s$')
        rows = ((4.1, r'$\phi_{ag1}$', 1, BLUE, r'$\omega_s$'), (3.45, r'$\phi_{ag%d}$' % h, lab, RED, r'$%d\omega_s$' % h), (2.75, '$B_{r1}$', 1, BLUE, r'$\omega_s$'), (2.1, '$B_{r%d}$' % h, lab, RED, r'$%d\omega_s$' % h))
        for r, n, d, c, w in rows:
            R = r + 1.5; g = 1.75 / R; q = np.linspace(P / 2 - g, P / 2 + g, 60)[::d]; X, Y = x0 + R * np.cos(q), R * np.sin(q) - 1.5; ax.plot(X[:-3], Y[:-3], color=c, lw=2.4); tip(ax, (X[-1], Y[-1]), (X[-1] - X[-4], Y[-1] - Y[-4]), c, .32); T(ax, X[0] + .5 * d, Y[0] - .08, n, c); T(ax, X[-1] - .5 * d, Y[-1] - .08, w, c)
        for x, c, a, b in ((-1.2, BLUE, 4.1, 2.75), (1.3, RED, 3.45, 2.1)):
            T(ax, x0 + x * 1.25, 5.7, 'Non-pulsating\ntorque', c)
            for R, dx in ((a, .15), (b, .45 if x < 0 else .15)):
                px = x0 + x * .75 + dx * (1 if x < 0 else -1); W(ax, (x0 + x * 1.1, 5.15), (px, ((R + 1.5) ** 2 - (px - x0) ** 2) ** .5 - 1.46), color=c, lw=1.3, head=True)
        T(ax, x0 + 2.75, 3.3, 'Air-gap fluxes', ha='left', fs=16); T(ax, x0 + 2.75, 1.95, 'Rotor fields', ha='left', fs=16)
    return f

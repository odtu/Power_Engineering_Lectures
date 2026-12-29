from A09_lib import *

@fig('EE462/SCR1')
def scr1():
    f, ax = cv((-1.2, 6.6), (-.5, 7.6))
    el(ax, (0, 0), (0, 6), 'V'); T(ax, -.75, 3, '$v$', BLUE); T(ax, -.35, 3.85, '+', BLUE); T(ax, -.35, 2.15, '\u2212', BLUE)
    W(ax, (0, 6), (1.1, 6)); W(ax, (1.1, 5.1), (1.1, 6.9)); W(ax, (3.5, 5.1), (3.5, 6.9)); el(ax, (1.1, 6.9), (3.5, 6.9), 'SCR', gate=-1); el(ax, (3.5, 5.1), (1.1, 5.1), 'SCR', gate=-1); dot(ax, (1.1, 6), (3.5, 6))
    T(ax, 2.3, 7.45, '$S_1$'); T(ax, 2.3, 4.5, '$S_2$'); W(ax, (3.5, 6), (5.2, 6)); on(ax, 4.3, 6, (1, 0), '$i_0$')
    el(ax, (5.2, 6), (5.2, 3), 'L'); el(ax, (5.2, 3), (5.2, 0), 'R'); T(ax, 4.6, 4.5, '$L$'); T(ax, 4.6, 1.5, '$R$'); W(ax, (5.2, 0), (0, 0)); pms(ax, (6, 5.7), (6, .3), '$v_0$')
    return f

@fig('EE462/SCR2')
def scr2():
    al, wLR = np.radians(62), np.tan(np.radians(24)); ph = np.arctan(wLR); x = np.linspace(0, np.pi, 4000)
    i = np.sin(al + x - ph) - np.sin(al - ph) * np.exp(-x / wLR); e = np.argmax((i <= 0) & (x > .5)); be = al + x[e]; i = i * np.cos(ph)
    t = np.linspace(0, 3 * np.pi + .75, 4000); I = np.zeros_like(t); V = np.zeros_like(t)
    for k in range(3):
        m = (t >= k * np.pi + al) & (t < k * np.pi + be); I[m] = (-1) ** k * np.interp(t[m] - k * np.pi - al, x[:e], i[:e]); V[m] = np.sin(t[m])
    f, (a, b) = waves(2, w=9.5, h=3.2); a.plot(t, np.sin(t), color=BLUE); a.plot(t, .55 * I, color=RED); axis(a, y=(-1.45, 1.05)); axis(b, '$v_0$', y=(-1.05, 1.05), color=BLUE); b.plot(t, V, color=BLUE)
    shade(b, t, V, color=BLUE, alpha=.1); a.text(2.35, .82, '$v$', color=BLUE)
    for q, y in ((1.75, .5), (4.95, -.52), (8, .5)): a.text(q, y, '$i_0$', color=RED, ha='center', va='center')
    for k, s in enumerate(('$S_1$', '$S_2$', '$S_1$')):
        q = k * np.pi + al
        a.plot([q, q], [0, .3], color=INK, lw=1.4); a.annotate('', (q, -1.1), (q, -1.5), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.8, mutation_scale=14)); guide(a, q, -1.1, -.32); a.text(q + .12, -1.38, s)
    lab = dict(ha='center', va='center')
    a.text(-.15, -.16, '0', **lab); b.text(-.15, -.18, '0', **lab); a.text(al, -.16, r'$\alpha$', **lab); a.text(np.pi - .14, -.16, r'$\pi$', **lab); a.text(be + .02, .16, r'$\beta$', **lab); a.text(np.pi + al + .5, .17, r'$\pi+\alpha$', **lab); a.text(2 * np.pi - .25, .17, r'$2\pi$', **lab); a.text(2 * np.pi + al, -.16, r'$2\pi+\alpha$', **lab); a.text(3 * np.pi - .2, -.16, r'$3\pi$', **lab)
    b.text(al, -.18, r'$\alpha$', **lab); b.text(be, .17, r'$\beta$', **lab); b.text(np.pi + al + .15, .17, r'$\pi+\alpha$', **lab); b.text(np.pi + be + .1, -.18, r'$\pi+\beta$', **lab)
    return f

def var_r(ax, x, y0, y1): el(ax, (x, y0), (x, y1), 'R')
@fig('EE462/resistance_control1')
def rc1():
    f, ax = cv((-.2, 8.9), (-1, 6.6))
    for x in (1.6, 2.4, 3.2): W(ax, (x, 4.6), (x, 5.8)); term(ax, (x, 5.9))
    T(ax, 2.4, 6.4, r'3$\phi$'); ax.add_patch(Rectangle((0, 3), 8.2, .8, fc=STEEL, ec=INK, lw=2, zorder=1)); bx(ax, 2.4, 3.4, 3.2, 2.4, 'Induction\nmotor')
    for x in (5.3, 6.3, 7.3): ax.add_patch(Rectangle((x - .15, 2.75), .3, 1.3, fc='#d9a066', ec=INK, lw=1.8, zorder=3)); el(ax, (x, 2.75), (x, .1), 'R'); 
    W(ax, (5.3, .1), (7.3, .1)); dot(ax, (6.3, .1)); W(ax, (4.5, .9), (8.1, 2.1), head=True, lw=1.8, z=4)
    T(ax, 3.7, .8, '$R^*_{ext}$', fs=21); W(ax, (8, 1.3), (8, .2), head=True, color=RED); T(ax, 8.45, .8, '$I_2$', RED, fs=20); T(ax, 7.75, 4.45, 'Slip rings', fs=15, ha='left'); W(ax, (7.7, 4.4), (7.42, 4.05), lw=1.1)
    return f

def chopper(ctrl):
    f, ax = cv((-.3 if not ctrl else -3.6, 13), (-1.2 if not ctrl else -2.6, 4.9))
    ax.add_patch(Circle((1.2, 2), 1.15, fc='white', ec=INK, lw=2.2, zorder=3)); ax.add_patch(Circle((1.2, 2), .78, fc='white', ec=INK, lw=2.2, zorder=3))
    for k, x in enumerate((.5, 1.2, 1.9)): W(ax, (x, 2.9 if k != 1 else 3.1), (x, 4.1)); term(ax, (x, 4.2))
    T(ax, 1.2, 4.7, r'3$\phi$')
    for y in (1.4, 2, 2.6): W(ax, (1.2 + (.78 ** 2 - (y - 2) ** 2) ** .5, y), (4.1, y), z=4)
    ax.add_patch(Rectangle((4.1, 0), 1.4, 4, fc='white', ec=INK, lw=2, zorder=3)); el(ax, (4.8, .9), (4.8, 3.1), 'D')
    W(ax, (5.5, 3.6), (6.9, 3.6)); on(ax, 6.2, 3.6, (1, 0), '$I_d$'); el(ax, (6.9, 3.6), (8.7, 3.6), 'L'); W(ax, (8.7, 3.6), (11.7, 3.6)); W(ax, (5.5, .4), (11.7, .4)); el(ax, (11.7, 3.6), (11.7, .4), 'R')
    pms(ax, (5.85, 3.1), (5.85, .85), '$V_d$', dx=.1); dot(ax, (10, 3.6), (10, .4)); ax.add_patch(Rectangle((9.35, .95), 1.3, 2.1, fc='white', ec=INK, lw=2, zorder=1)); sw(ax, (10, .4), (10, 3.6), side=-1)
    if not ctrl:
        T(ax, 1.2, .35, 'Induction\nmotor'); W(ax, (2.6, 3.15), (3.7, 3.15), color=RED, head=True); T(ax, 3.1, 3.65, '$I_2$', RED); T(ax, 12.1, 2, '$R_{ex}$', ha='left'); note(ax, 'Chopper', (10.5, 3.05), (11.2, 4.5), zorder=6)
    else:
        T(ax, 12.1, 2, '$R_{ext}$', ha='left'); bx(ax, -1.7, 2, 1.5, .9, 'Tach'); W(ax, (-.95, 2.18), (.09, 2.18)); W(ax, (-.95, 1.82), (.09, 1.82)); W(ax, (-1.7, 1.55), (-1.7, -.98), head=True); T(ax, -1.35, -.1, '$n$'); T(ax, -2.05, -.72, '\u2212')
        sj(ax, -1.7, -1.4); W(ax, (-3.4, -1.4), (-2.12, -1.4), head=True); T(ax, -3, -.98, '$n^*$'); T(ax, -2.35, -1.85, '+'); W(ax, (-1.28, -1.4), (6.58, -1.4), head=True); sj(ax, 7, -1.4); T(ax, 5.8, -.95, '$I_d^*$', RED); T(ax, 6.35, -1.85, '+')
        dot(ax, (7, .4)); W(ax, (7, .4), (7, -.98), head=True); T(ax, 7.45, -.35, '$I_d$', RED); T(ax, 6.65, -.7, '\u2212'); W(ax, (7.42, -1.4), (9.6, -1.4), (9.6, .95), head=True); T(ax, 9.95, -.6, r'$\alpha$')
    return f
@fig('EE462/resistance_control2')
def rc2(): return chopper(False)
@fig('EE462/resistance_control4')
def rc4(): return chopper(True)

@fig('EE462/resistance_control3')
def rc3():
    f, ax = waves(1, w=8.5, h=4.4); x = np.array([0, 30, 30, 150, 150, 210, 210, 330, 330, 360]); y = np.array([0, 0, 1, 1, 0, 0, -1, -1, 0, 0]); ax.plot(x, y, color=RED, solid_joinstyle='miter'); axis(ax, '$I_2$', y=(-1.1, 1.55), color=RED)
    ymark(ax, 1, '$I_d$', x1=30, color=RED); ticks(ax, {30: '30°', 150: '150°'}); ticks(ax, {210: '210°', 330: '330°'}, below=False); ax.text(270, 1.35, r'$I_{2(rms)}=\sqrt{\dfrac{2}{3}}\;I_d$', ha='center', va='center', fontsize=22)
    return f

@fig('EE462/slip_energy_recovery')
def slip_rec():
    f, ax = cv((-1.2, 12.9), (-2.9, 6.5))
    for k in range(3):
        y = 6.2 - .5 * k; W(ax, (-1.1, y), (12.8, y)); x = .5 + .5 * k; W(ax, (x, y), (x, 3)); dot(ax, (x, y)); X = 11.2 + .5 * k; Y = 2.7 - .5 * k; W(ax, (9.9, Y), (X, Y), (X, y)); dot(ax, (X, y))
        W(ax, (1.5, Y), (3.6, Y), z=1)
    motor(ax, 1, 2.2, 1.05, ''); T(ax, 1, 2.35, 'M', fs=26); t = np.linspace(-1, 1, 40); ax.plot(1 + .45 * t, 1.65 + .1 * np.sin(np.pi * t), color=INK, lw=2.2, zorder=6)
    bx(ax, 4.5, 2.2, 1.8, 3); el(ax, (4.5, 1.1), (4.5, 3.3), 'D', s=1.35); bx(ax, 9, 2.2, 1.8, 3); el(ax, (9, 3.3), (9, 1.1), 'SCR', s=1.35, gate=-1)
    W(ax, (5.4, 3.2), (6.1, 3.2)); el(ax, (6.1, 3.2), (7.6, 3.2), 'L', s=.85); W(ax, (7.6, 3.2), (8.1, 3.2)); on(ax, 5.85, 3.2, (1, 0), '$I_d$'); W(ax, (5.4, 1.2), (8.1, 1.2)); pms(ax, (5.75, 2.75), (5.75, 1.6), '$V_d$', dx=.08); pms(ax, (7.75, 2.75), (7.75, 1.6), '$V_i$', dx=-.05)
    bx(ax, 1, -1.2, 1.9, 1, 'Tacho', fill=SOFT); W(ax, (.93, 1.15), (.93, -.7), lw=1.6); W(ax, (1.07, 1.15), (1.07, -.7), lw=1.6)
    sj(ax, 3.9, -1.2); W(ax, (1.95, -1.2), (3.48, -1.2), head=True); T(ax, 2.5, -.8, '$n$'); T(ax, 3.25, -.75, '\u2212'); W(ax, (3.9, -2.8), (3.9, -1.62), head=True); T(ax, 4.35, -2.5, '$n^*$'); T(ax, 4.25, -1.8, '+')
    sj(ax, 6.8, -1.2); W(ax, (4.32, -1.2), (6.38, -1.2), head=True); T(ax, 5.2, -.75, '$I_d^*$', RED); T(ax, 6.2, -.75, '+'); dot(ax, (6.8, 1.2)); W(ax, (6.8, 1.2), (6.8, -.78), head=True); T(ax, 7.25, .2, '$I_d$', RED); T(ax, 7.1, -.6, '\u2212'); W(ax, (7.22, -1.2), (9, -1.2), (9, .7), head=True); T(ax, 9.4, -.2, r'$\alpha$')
    return f

@fig('EE462/Vf_torque')
def vf_torque():
    f, ax = cv((-1.4, 11), (-1.7, 6.3), .68); W(ax, (-.4, 0), (10.6, 0), head=True, lw=1.6); W(ax, (0, -.6), (0, 6), head=True, lw=1.6); T(ax, -.2, 6.1, 'Torque', ha='right', va='top'); T(ax, 10.8, .45, 'Speed (rad/s)', ha='right'); T(ax, -.25, -.3, '0')
    ax.plot([0, 9.3], [4, 4], color=GREY, lw=1.2, ls=(0, (4, 4))); T(ax, -.2, 4, r'$T_{rated}$', ha='right'); w = 1.15
    for x, c, n in ((4.1, BLUE, r'$\omega_{s,2}$'), (5.6, BLUE, r'$\omega_{s,1}$'), (8.3, RED, r'$\omega_{s,rated}$')):
        ax.plot([x - w, x], [4, 0], color=c, lw=2.8, zorder=3); T(ax, x + (.5 if x > 8 else 0), -.42, n); ang = 180 - np.degrees(np.arctan2(4, w)); angle(ax, (x, 0), .8, 180 - (180 - ang), 180, '', INK); T(ax, x - .42, .3, r'$\alpha$')
    guide(ax, 8.3 - w, -.1, 4); T(ax, 8.3 - w - .35, -.42, r'$\omega_{rated}$'); ax.annotate('', (8.3 - w, -.95), (8.3, -.95), arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=1.3, mutation_scale=12, shrinkA=0, shrinkB=0)); T(ax, 8.3 - w / 2, -1.35, r'$\omega_{slip}$')
    ax.text(4.9, 5.5, r'$T_m\approx 3K\,(B_{rated})^2\,(\omega_{s,1}-\omega_m)$', ha='center', va='center', fontsize=19, bbox=dict(boxstyle='square,pad=.35', fc='white', ec=BLUE, lw=1.4)); W(ax, (4.95, 2.9), (4.95, 4.95), color=BLUE, head=True, lw=1.4)
    return f

@fig('EE462/voltage_boost')
def boost():
    f, ax = cv((-1.8, 11.6), (-1, 6.4), .64); W(ax, (0, 0), (9.2, 0), head=True, lw=1.6); W(ax, (0, 0), (0, 6.2), head=True, lw=1.6); T(ax, -.2, 6.2, '$V_s$', BLUE, ha='right', va='top'); T(ax, 9.3, -.15, '$f$ (Hz)', va='top')
    ax.plot([0, 7], [1.2, 5.4], color=BLUE, lw=2.8); ax.plot([0, 7], [0, 5.4], color=INK, lw=2.2, ls=(0, (6, 4))); ax.plot([0, 7], [0, 4.4], color=GREEN, lw=2.2, ls=(0, (8, 3, 1.5, 3)))
    guide(ax, 7, 0, 5.4); ax.plot([0, 7], [5.4, 5.4], color=GREY, lw=1.1, ls=(0, (4, 4))); T(ax, -.2, 5.4, '$(V_s)_{rated}$', ha='right'); T(ax, 7, -.4, '$f_{rated}$')
    for x in (.55, 1.25): W(ax, (x, 5.4 / 7 * x), (x, 1.2 + .6 * x), color=RED, head=True, lw=1.8, z=4)
    T(ax, 3.5, .75, 'Voltage\nboost', RED); W(ax, (2.7, .95), (1.3, 1.45), color=RED, lw=1.1); note(ax, '$V_s$ at rated torque', (4.1, 3.66), (2.2, 4.6), BLUE); note(ax, '$V_s$ at zero $T_{em}$', (6.1, 3.83), (7.3, 2.9), GREEN, ha='left')
    note(ax, r'$\dfrac{V_s}{f}=$ constant $=\dfrac{(V_s)_{rated}}{f_{rated}}$', (6.6, 5.09), (7.5, 4.55), ha='left'); return f

@fig('EE462/vsi')
def vsi():
    f, ax = cv((-1.7, 9.8), (-.6, 8.6), .62); X = (2.3, 4.8, 7.3); W(ax, (0, 0), (X[2], 0)); W(ax, (0, 8), (X[2], 8)); W(ax, (0, 0), (0, 3.8)); W(ax, (0, 4.1), (0, 8)); ax.plot([-.55, .55], [4.1, 4.1], color=INK, lw=2.4); ax.plot([-.3, .3], [3.8, 3.8], color=INK, lw=2.4); T(ax, -.55, 4.5, '+', BLUE); T(ax, -1.15, 3.95, '$V_d$', BLUE)
    term(ax, (1.1, 8), (1.1, 0)); T(ax, 1.1, 8.45, '$P$'); T(ax, 1.1, -.45, '$N$'); Y = (4.8, 4, 3.2)
    for k, x in enumerate(X):
        W(ax, (x, 0), (x, 8), z=1); ax.add_patch(Rectangle((x - .05, 5.75), .1, 1.5, fc='white', ec='none', zorder=1.5)); ax.add_patch(Rectangle((x - .05, .75), .1, 1.5, fc='white', ec='none', zorder=1.5))
        for y, n in ((6.5, 2 * k + 1), (1.5, (4, 6, 2)[k])):
            W(ax, (x - .45, y + .75), (x + .5, y + .75)); W(ax, (x - .45, y - .75), (x + .5, y - .75)); W(ax, (x - .45, y + .75), (x - .45, y + .38)); W(ax, (x - .45, y - .75), (x - .45, y - .4)); W(ax, (x - .45, y + .38), (x - .92, y - .38), head=True); el(ax, (x + .5, y - .75), (x + .5, y + .75), 'D', s=.8); T(ax, x - 1.2, y + .55, f'$S_{n}$')
        hw(ax, Y[k], x, 9, [q for q in X if q > x], PHASE[k]); dot(ax, (x, Y[k])); on(ax, 8.35, Y[k], (1, 0), f'$i_{"ABC"[k]}$', PHASE[k], (-.0, .38)); T(ax, 9.15, Y[k], f'$v_{"ABC"[k]}$', PHASE[k], ha='left')
    return f

@fig('EE462/vsi_pwm')
def square():
    P = np.pi; t = np.linspace(0, 2 * P, 3601); d = np.degrees(t); s = [np.where((d - 30 - 120 * k) % 360 < 180, 1., 0.) for k in range(3)]; I = [np.sin(t - P / 3 - 2 * P / 3 * k) for k in range(3)]
    rows = [('$v_{AN}$', s[0], PHASE[0]), ('$v_{BN}$', s[1], PHASE[1]), ('$v_{CN}$', s[2], PHASE[2]), ('$v_{AB}$', s[0] - s[1], INK), ('$v_{BC}$', s[1] - s[2], INK), ('$i_A$', I[0], PHASE[0]), ('$i_B$', I[1], PHASE[1]), ('$i_C$', I[2], PHASE[2])]
    f, axs = waves(8, w=12, h=1.12, ratios=[1, 1, 1, 1.6, 1.6, 1.6, 2.6, 1.6]); f.subplots_adjust(hspace=.26); [a.set_facecolor('none') for a in axs]
    for r, (a, (n, y, c)) in enumerate(zip(axs, rows)):
        a.plot(t, y, color=c, solid_joinstyle='miter', lw=2.4); axis(a, n, r'$\omega t$' if r == 7 else '', x=(0, 2 * P), y=(0, 1) if r < 3 else (-1, 2.3 if r == 6 else 1), color=c)
        for k in range(1, 13): a.plot([k * P / 6] * 2, [-.08 if r < 3 else -1.1, 2.5 if r == 6 else 1.15], color=LIGHT, lw=1, ls=(0, (4, 4)), zorder=0)
        if r in (0, 5, 6, 7): ticks(a, {P / 2: r'$\pi/2$', P: r'$\pi$', 2 * P: r'$2\pi$'}, fs=15)
    for a, q in zip(axs, ((('S1 ON', 120), ('S4 ON', 275)), (('S6 ON', 75), ('S3 ON', 240)), (('S5 ON', 45), ('S2 ON', 180), ('S5 ON', 315)))):
        for n, x in q: a.text(np.radians(x), .48, n, ha='center', va='center', fontsize=15, bbox=dict(fc='white', ec='none', pad=1))
    axs[0].annotate('$V_{dc}$', (np.radians(210), 1), (8, 0), textcoords='offset points', va='center', color=BLUE)
    for k, n in enumerate(('S4\nS6\nS5', 'D1\nS6\nS5', 'S1\nS6\nS5', 'S1\nS6\nD2')): axs[6].text(np.radians(15 + 30 * k), 1.75, n, ha='center', va='center', fontsize=14, linespacing=.9)
    return f

@fig('EE462/vfd')
def vfd():
    t = np.linspace(0, 2 * np.pi, 20001); N = 16; q = (t / np.pi * N) % 1; tri = 1 - np.abs(2 * q - 1); h = t <= np.pi; f, ax = waves(1, w=11, h=5.4)
    ax.plot(t[h], tri[h], color=RED, lw=1.5); ax.plot(t, .985 * np.sin(t), color=BLUE, lw=3); o = np.where(.985 * np.sin(t) > tri, -.09, -1.08); ax.plot(t[h], o[h], color=INK, lw=1.4)
    for x in t[h][1:][np.abs(np.diff(o[h])) > .5]: ax.plot([x, x], [-.09, .985 * np.sin(x)], color=GREY, lw=1, ls=(0, (4, 3)), zorder=0)
    ax.plot([0, np.pi], [0, 0], color=INK, lw=1.4); ax.set_xlim(-.15, 6.5); ax.set_ylim(-1.3, 1.3)
    note(ax, 'Carrier frequency', (.62, .85), (1.0, 1.2), RED); note(ax, 'Frequency reference', (3.75, -.56), (4.6, -.25), BLUE); note(ax, 'DC bus output', (3.0, -.8), (3.95, -1.1)); ax.text(1.6, -1.25, 'Time', ha='center', va='center'); ax.text(-.12, 0, 'Voltage', rotation=90, ha='right', va='center'); return f

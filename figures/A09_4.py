from A09_lib import *
P = np.pi
def pol(r, deg): return np.array([r * np.cos(np.radians(deg)), r * np.sin(np.radians(deg))])
def arc2(ax, r, a, b, label='', rl=None, color=INK, both=True, c=(0, 0), la=None):
    """angle arc with arrow heads"""
    q = np.radians(np.linspace(a, b, 60)); X, Y = c[0] + r * np.cos(q), c[1] + r * np.sin(q); ax.plot(X, Y, color=color, lw=1.5, zorder=2); s = np.sign(b - a); s0 = .22
    tip(ax, (X[-1], Y[-1]), s * np.array([-np.sin(q[-1]), np.cos(q[-1])]), color, s0)
    if both: tip(ax, (X[0], Y[0]), -s * np.array([-np.sin(q[0]), np.cos(q[0])]), color, s0)
    if label: m = np.radians((a + b) / 2 if la is None else la); T(ax, c[0] + (rl or r * 1.2) * np.cos(m), c[1] + (rl or r * 1.2) * np.sin(m), label, color)

@fig('EE462/synch_phasor1')
def sp1():
    f, ax = cv((-1.2, 12.4), (-.5, 6.6), .66); W(ax, (0, 4), (1.6, 4)); el(ax, (1.6, 4), (4, 4), 'R'); el(ax, (4, 4), (6.2, 4), 'L'); W(ax, (6.2, 4), (7.2, 4)); el(ax, (7.2, 4), (9.6, 4), 'L'); W(ax, (9.6, 4), (10.3, 4)); el(ax, (10.3, 4), (10.3, 0), 'V'); W(ax, (10.3, 0), (0, 0))
    term(ax, (0, 4), (0, 0)); W(ax, (.1, 4.5), (1.3, 4.5), color=RED, head=True); T(ax, .7, 5, r'$\mathbf{I}_a$', RED); T(ax, 2.8, 4.75, '$R_s$'); T(ax, 5.1, 4.8, '$L_{ls}$'); T(ax, 8.4, 4.8, '$L_a$'); q = np.linspace(0, 1, 30)
    for s in (0, 1): ax.plot([4.4 + s * 4.9, 4.4 + s * 4.9, 6.85, 6.85], [5.25, 5.45, 5.45, 5.65], color=INK, lw=1.6)
    T(ax, 6.85, 6.05, 'Synchronous inductance $L_s$'); pms(ax, (0, 3.5), (0, .5), r'$\mathbf{V}_a$'); pms(ax, (6.7, 3.5), (6.7, .5), r'$\mathbf{E}_{ag,a}$'); T(ax, 7.45, 3.5, '+', BLUE); T(ax, 9.35, 3.5, '\u2212', BLUE); T(ax, 8.4, 3.35, r'$\mathbf{E}_{sa}$', BLUE); T(ax, 10.75, 2.85, '+', BLUE); T(ax, 10.75, 1.15, '\u2212', BLUE); T(ax, 11.45, 2, r'$\mathbf{E}_{fa}$', BLUE); return f

@fig('EE462/synch_phasor2')
def sp2():
    f, ax = cv((-1.4, 9.4), (-4.4, 3.9), .74); th = 39.5; Ef = np.array([5.8, 0]); Es = pol(1.8, th + 90); Ea = Ef + Es; k = 1.48; R = np.array([[0, 1], [-1, 0]]); pf, ps, pa = R @ Ef / k, R @ Es / k, R @ Ea / k; O = (0, 0)
    vec(ax, O, Ef, r'$\mathbf{E}_{fa}$', BLUE, .9, (0, -18)); vec(ax, O, Ea, r'$\mathbf{E}_{ag,a}$', BLUE, .92, (-12, 20)); vec(ax, Ef, Ea, '', BLUE); T(ax, 5.45, .95, r'$\mathbf{E}_{sa}=j\omega L_a\mathbf{I}_a$', BLUE, ha='left'); vec(ax, O, pol(4.6, th), r'$\mathbf{I}_a$', RED, 1, (12, 8)); ax.plot([5.9, 7.6], [0, 0], color=INK, lw=1.4, ls=(0, (6, 4))); T(ax, 7.7, 0, 'Reference', ha='left')
    vec(ax, O, pf, r'$\phi_{fa}$', GREEN, 1, (-20, 0)); vec(ax, O, pa, r'$\phi_{ag,a}$', GREEN, 1, (26, 2)); vec(ax, O, ps, r'$\phi_{sa}$', GREEN, .75, (-14, 14), lw=3.4); W(ax, pf, pa, ps, color=GREY, lw=1.4, ls=(0, (5, 4)))
    ax.plot([0, .4, .4], [-.4, -.4, 0], color=INK, lw=1.4); T(ax, -.55, -.2, '90°'); g = np.degrees(np.arctan2(*Ea[::-1])); arc2(ax, 2.95, g, th, r'$\theta_p$', 3.4); arc2(ax, 2.3, 0, th, '', la=6); T(ax, 2.95, .3, r'$(\delta-90)^\circ$', ha='left', fs=16) ; arc2(ax, 1.75, -90, th, r'$\delta$', 2.05, la=-32); return f

@fig('EE462/synch_phasor3')
def sp3():
    f, ax = cv((-.4, 10.6), (-.5, 4.3), .8); Eg = pol(5.7, 15); Ia = 40; V = Eg + pol(1.15, Ia + 72); O = (0, 0); vec(ax, O, pol(5.4, Ia), r'$\mathbf{I}_a$', RED, 1, (4, 14)); vec(ax, O, Eg, r'$\mathbf{E}_{ag,a}$', BLUE, .95, (6, -20)); vec(ax, O, V, r'$\mathbf{V}_a$', BLUE, 1, (-10, 16)); vec(ax, Eg, V, '', BLUE); T(ax, 5.7, 2.1, r'$(R_s+j\omega L_{ls})\,\mathbf{I}_a$', BLUE, ha='left')
    ax.plot([0, 6], [0, 0], color=INK, lw=2); ax.plot([6.1, 7.7], [0, 0], color=INK, lw=1.6, ls=(0, (6, 4))); T(ax, 7.85, 0, 'Reference', ha='left'); a = np.degrees(np.arctan2(V[1], V[0])); arc2(ax, 3.35, a, Ia, r'$\theta_a$', 3.7); arc2(ax, 2.35, 15, Ia, '', la=0); note(ax, r'$\theta_p$', 2.35 * np.array([np.cos(np.radians(34)), np.sin(np.radians(34))]), (1.0, 1.75)); arc2(ax, 1.9, 0, 15, both=False); return f

@fig('EE462/synch_phasor4')
def sp4():
    f, ax = cv((-1.6, 9.6), (-4.6, 3.6), .72); Ef = np.array([5.8, 0]); Ea = np.array([5.8, 3]); k = 1.52; O = (0, 0); pf = np.array([0, -5.8 / k]); ps = np.array([3 / k, 0]); vec(ax, O, Ea, r'$\mathbf{E}_{ag,a}$', BLUE, 1, (-26, 10)); vec(ax, Ef, Ea, '', BLUE); T(ax, 6, 1.5, r'$\mathbf{E}_{sa}=j\omega L_a\mathbf{I}_a$', BLUE, ha='left'); vec(ax, O, Ef, r'$\mathbf{E}_{fa}$', BLUE, 1, (6, -18))
    vec(ax, O, (4.1, 0), r'$\mathbf{I}_a$', RED, 1, (-6, -18), lw=3.4); vec(ax, O, ps, r'$\phi_{sa}$', GREEN, .85, (0, 15), lw=4); vec(ax, O, pf, r'$\phi_{fa}$', GREEN, 1, (-20, 0)); vec(ax, O, pf + ps, r'$\phi_{ag,a}$', GREEN, 1, (28, 0)); W(ax, pf, pf + ps, ps, color=GREY, lw=1.4, ls=(0, (5, 4)))
    ax.plot([0, .35, .35], [-.35, -.35, 0], color=INK, lw=1.4); arc2(ax, 3, 0, np.degrees(np.arctan2(3, 5.8)), r'$\theta_p$', 3.4); arc2(ax, 1.55, -90, 0); ax.text(1.32, -1.15, r'$\delta=90^\circ$', ha='left', va='center', bbox=dict(fc='white', ec='none', pad=1), zorder=6); return f

def shaft(ax, x0, x1, y, h=.14, c=None):
    W(ax, (x0, y + h), (x1, y + h)); W(ax, (x0, y - h), (x1, y - h)); m = (x0 + x1) / 2
    for q in (-.13, .13): ax.add_patch(Rectangle((m + q - .11, y - .5), .22, 1, fc='white', ec=INK, lw=1.8, zorder=3))
@fig('EE462/sinusoidal_PMAC_drive')
def pmac():
    f, ax = cv((-1, 17), (-4, 1.6), .62); el(ax, (0, -.48), (0, .48), 'V'); T(ax, 0, -1, 'Utility'); W(ax, (.48, 0), (1.6, 0)); bx(ax, 3, 0, 2.8, 2.3, 'Power\nprocessing\nunit'); bx(ax, 7.4, 0, 2.8, 2.3, 'Sinusoidal\nPMAC\nmotor'); bx(ax, 11.9, 0, 2.6, 1.7, 'Load'); bx(ax, 15.5, 0, 2.2, 1.3, 'Position\nsensor'); shaft(ax, 8.8, 10.6, 0); shaft(ax, 13.2, 14.4, 0)
    for k, y in enumerate((.6, 0, -.6)): W(ax, (4.4, y), (6, y), color=PHASE[k], head=True, lw=1.8); T(ax, 5.1, y + .3, f'$i_{"abc"[k]}$', PHASE[k])
    bx(ax, 3, -3.2, 3, 1.1, 'Controller'); W(ax, (3, -2.65), (3, -1.15), head=True); W(ax, (-.6, -3.2), (1.5, -3.2), head=True); T(ax, .35, -2.55, 'Control\ninput'); W(ax, (15.5, -.65), (15.5, -3.2), (4.5, -3.2), head=True); T(ax, 9.5, -2.8, r'$\theta_m(t)$'); return f

@fig('EE462/sinusoidal_PMAC_drive2')
def pmac2():
    f, ax = cv((-1.2, 21.3), (-3.4, 3.4), .58); Y = (.65, 0, -.65); T(ax, -.7, .45, r'$\omega_s^*$'); W(ax, (-1.1, 0), (-.02, 0), head=True); sj(ax, .4, 0); T(ax, -.1, -.55, '+'); T(ax, .1, -.95, '\u2212'); W(ax, (.82, 0), (1.5, 0), head=True); bx(ax, 2.6, 0, 2.2, 1.4, 'Speed\nregulator'); W(ax, (3.7, 0), (4.9, 0), head=True); T(ax, 4.25, .45, '$T_{em}^*$')
    bx(ax, 6.5, 0, 3.2, 2, 'Equations\n15-22, 15-24,\n15-25 and 15-26', fs=15); T(ax, 6.5, 1.65, 'Torque-to-current\ncomputation', fs=16)
    W(ax, (8.1, .65), (11.6, .65), color=PHASE[0], head=True); W(ax, (8.1, 0), (11.6, 0), color=PHASE[1], head=True); sj(ax, 9.7, -.95); W(ax, (10.12, -.95), (11.1, -.95), (11.1, -.65), (11.6, -.65), color=PHASE[2], head=True); hw(ax, 0, 9.5, 9.9, [9.7], PHASE[1]); ax.add_patch(Rectangle((9.5, -.04), .4, .08, fc='white', ec='none', zorder=2.5)); hop(ax, 9.7, 0, .2, PHASE[1]); dot(ax, (9.7, .65), color=PHASE[0]); W(ax, (9.7, .65), (9.7, -.53), color=PHASE[0], head=True); dot(ax, (8.7, 0), color=PHASE[1]); W(ax, (8.7, 0), (8.7, -.95), (9.28, -.95), color=PHASE[1], head=True); T(ax, 10, -.33, '\u2212'); T(ax, 9.0, -1.3, '\u2212')
    T(ax, 10.75, 1.02, '$i_a^*$', PHASE[0]); T(ax, 10.75, .32, '$i_b^*$', PHASE[1]); T(ax, 10.75, -1.32, '$i_c^*$', PHASE[2]); bx(ax, 12.6, 0, 2, 2, 'Current\ncontrol\ncircuit'); bx(ax, 15, 0, 1.4, 2); W(ax, (15.1, -.75), (15.1, -.3), z=4); W(ax, (15.1, .75), (15.1, .3), (14.75, -.45), z=4, head=True)
    for y, k in zip(Y, PHASE): W(ax, (13.6, y), (14.3, y), head=True, lw=1.8); W(ax, (15.7, y), (16.5, y), color=k)
    bx(ax, 17.3, 0, 1.6, 2, 'Motor\n+\nLoad'); W(ax, (18.1, .1), (18.7, .1)); W(ax, (18.1, -.1), (18.7, -.1)); ax.add_patch(Rectangle((18.27, -.28), .26, .56, fc=INK, zorder=4)); bx(ax, 19.95, 0, 2.5, 2, 'Position/\nspeed\ntransducer', fs=15); ax.add_patch(Rectangle((11, -1.75), 5, 4, fc='none', ec=GREY, lw=1.6, ls=(0, (6, 4)))); T(ax, 13.5, 2.75, 'Current-regulated VSI', fs=16); T(ax, 14.55, 1.6, 'Switch-mode\ninverter', fs=15)
    W(ax, (19.3, -1), (19.3, -2.4), (6.5, -2.4), (6.5, -1), head=True); T(ax, 6.85, -1.55, r'$\theta$'); T(ax, 18.95, -1.5, r'$\theta$'); W(ax, (20, -1), (20, -3.1), (.4, -3.1), (.4, -.42), head=True); T(ax, .85, -1.4, r'$\omega_s$'); return f

def hyst(h=.15, vd=2.6, L=.62, n=40000, T_=2 * P):
    t = np.linspace(0, T_, n); dt = t[1]; r = np.sin(t); i = np.zeros(n); s = np.zeros(n); u = 1
    for k in range(1, n):
        if i[k - 1] > r[k - 1] + h: u = 0
        elif i[k - 1] < r[k - 1] - h: u = 1
        s[k] = u; i[k] = i[k - 1] + dt * ((u - .5) * vd - .55 * np.sin(t[k] - .2)) / L
    s[0] = s[1]; return t, r, i, s, h
@fig('EE462/current_regulated_vsi')
def crv():
    f = plt.figure(figsize=(11.8, 6)); ax = f.add_axes([0, .12, .37, .76]); ax.set_aspect('equal'); ax.axis('off'); ax.set_xlim(-1.5, 6.6); ax.set_ylim(-.8, 7)
    for y in (0, 6): W(ax, (-1, y), (4, y)); W(ax, (4, y), (6.3, y), ls=(0, (5, 4)))
    el(ax, (0, 6), (0, 0), 'C', s=1.1); T(ax, -.95, 3, '$V_d$', BLUE); T(ax, -.8, 5.5, '+', BLUE); T(ax, -.8, .5, '\u2212', BLUE); dot(ax, (0, 6), (2.2, 6), (2.2, 0), (2.2, 3)); term(ax, (0, 0), (4, 3)); T(ax, 0, -.5, '$N$')
    for y, n in ((3, '+'), (0, '-')): W(ax, (2.2, y), (2.2, y + 1)); W(ax, (2.2, y + 3), (2.2, y + 2.2), (1.6, y + .95), head=True); T(ax, 2.3, y + 1.6, f'$T_{{A{n}}}$', ha='left', fs=16); el(ax, (4, y), (4, y + 3), 'D'); T(ax, 4.45, y + 1.5, f'$D_{{A{n}}}$', ha='left', fs=16)
    W(ax, (2.2, 3), (6.3, 3)); on(ax, 5.4, 3, (1, 0), '$i_A$'); T(ax, 4.1, 2.55, '$A$'); t, r, i, s, h = hyst(); a = f.add_axes([.45, .46, .55, .5]); b = f.add_axes([.45, .12, .55, .24])
    for q in (a, b): q.spines[:].set_visible(False); q.set_xticks([]); q.set_yticks([]); q.set_facecolor('none')
    a.plot(t, r, color=INK, lw=2); a.plot(t, r + h, color=GREY, lw=1.4, ls=(0, (5, 4))); a.plot(t, r - h, color=GREY, lw=1.4, ls=(0, (5, 4))); a.plot(t, i, color=RED, lw=2); axis(a, '', '$t$', x=(0, 2 * P), y=(-1.15, 1.15)); ymark(a, 0, '0'); note(a, 'Reference current $i_A^*$', (2.42, np.sin(2.42)), (3.5, 1.2), ha='left'); j = np.searchsorted(t, 2.72); note(a, 'Actual current $i_A$', (2.72, i[j]), (3.9, .72), RED, ha='left')
    b.plot(t, s, color=BLUE, lw=2, solid_joinstyle='miter'); axis(b, '$v_{AN}$', '$t$', x=(0, 2 * P), y=(0, 1), color=BLUE); ymark(b, 0, '0'); import matplotlib.patches as mp; e = np.where(np.abs(np.diff(s)) > .5)[0]; f.canvas.draw()
    for k in e[:3]: f.add_artist(mp.ConnectionPatch((t[k], i[k]), (t[k], 0), 'data', 'data', axesA=a, axesB=b, color=GREY, lw=1.1, ls=(0, (4, 4))))
    m1, m2 = (t[e[0]] + t[e[1]]) / 2, (t[e[1]] + t[e[2]]) / 2; note(b, '$T_{A-}$ on', (m1, .02), (.15, -.5)); note(b, '$T_{A+}$ on', (m2, .02), (1.15, -.5)); return f

def hysbox(ax, x, y, w, h, label=True):
    bx(ax, x, y, w, h); W(ax, (x - .38 * w, y), (x + .38 * w, y), lw=1.4, z=4); W(ax, (x, y - .38 * h), (x, y + .38 * h), lw=1.4, z=4); a, b = .13 * w, .25 * h; W(ax, (x - .32 * w, y - b), (x + a, y - b), (x + a, y + b), color=RED, z=5); W(ax, (x - a, y - b), (x - a, y + b), (x + .32 * w, y + b), color=RED, z=5)
@fig('EE462/current_regulated_vsi2')
def crv2():
    f, ax = cv((-1.6, 12.6), (-3.6, 3), .7); T(ax, -.9, .4, '$i_A^*$'); W(ax, (-1.5, 0), (-.42, 0), head=True); sj(ax, 0, 0); T(ax, -.6, -.4, '+'); T(ax, -.3, -.75, '\u2212'); W(ax, (.42, 0), (1.8, 0), head=True); T(ax, 1.05, .35, r'$i_\varepsilon$'); hysbox(ax, 3, 0, 2.4, 2); T(ax, 4.05, -.28, r'$i_\varepsilon$', fs=15); T(ax, 3, 1.95, 'Comparator\ntolerance band'); W(ax, (4.2, 0), (6.4, 0), head=True); bx(ax, 7.6, 0, 2.4, 1.6, 'Switch-mode\ninverter')
    W(ax, (4.4, -1.6), (5.5, -1.6), (5.5, -.3), (6.4, -.3), ls=(0, (4, 3)), head=True, lw=1.8); W(ax, (4.4, -2), (5.9, -2), (5.9, -.6), (6.4, -.6), ls=(0, (4, 3)), head=True, lw=1.8)
    for k, y in enumerate((.5, 0, -.5)): hw(ax, y, 8.8, 11.6, () if k == 0 else [10.4], PHASE[k]); T(ax, 11.95, y, 'ABC'[k], PHASE[k])
    ax.add_patch(Circle((10.4, .5), .2, fc='none', ec=INK, lw=2, zorder=5)); W(ax, (10.4, .3), (10.4, -3), (0, -3), (0, -.42), head=True); T(ax, .4, -1.5, '$i_A$', RED); return f

@fig('EE462/current_regulated_vsi3')
def crv3():
    f = plt.figure(figsize=(12.2, 5.95)); ax = f.add_axes([0, 0, 1, 1]); ax.set_aspect('equal'); ax.axis('off'); ax.set_xlim(-1.2, 19.2); ax.set_ylim(-2.6, 7.3); T(ax, -.6, .45, '$T_{em}^*$'); W(ax, (-1.1, 0), (.5, 0), head=True); bx(ax, 1.7, 0, 2.4, 1.5, r'$\dfrac{1}{k_T}$'); W(ax, (2.9, 0), (4.3, 0), head=True); T(ax, 3.55, .5, r'$\hat{I}_s^*$'); bx(ax, 5.5, 0, 2.4, 1.7); T(ax, 5.5, 0, r'$\hat{I}_s^*\angle\theta$' if 0 else ''); W(ax, (5.5, -2.1), (5.5, -.85), head=True); T(ax, 4.9, -1.9, r'$\theta_m(t)$')
    for k, y in enumerate((.5, -.05, -.6)): W(ax, (6.7, y), (8.0 if k else 10.38, y), color=PHASE[k], head=True); T(ax, 8.65 if k else 8.6, y + (.42 if not k else 0), f'$i_{"abc"[k]}^*(t)$', PHASE[k], fs=16)
    sj(ax, 10.8, .5); T(ax, 10.2, .95, '+'); T(ax, 10.5, -.2, '\u2212'); W(ax, (11.22, .5), (12.3, .5), head=True); hysbox(ax, 13.2, .5, 1.8, 1.7); W(ax, (14.1, .5), (15.5, .5), (15.5, 3.55), head=True); T(ax, 14.75, .95, '$q_A(t)$')
    W(ax, (13, 6), (15.6, 6), (15.6, 4.75)); W(ax, (13, 2.6), (15.6, 2.6), (15.6, 3.2)) if 0 else None; ax.plot([13, 15.25], [2.6, 2.6], color=INK, lw=2.2); hop(ax, 15.5, 2.6, .25); W(ax, (15.75, 2.6), (15.9, 2.6), (15.9, 3.85)); W(ax, (15.9, 4.75), (15.6, 4.75)); el(ax, (14, 6), (14, 2.6), 'C'); dot(ax, (14, 6), (14, 2.6)); T(ax, 13.1, 4.3, '$V_d$', BLUE); T(ax, 13.4, 5.2, '+', BLUE); T(ax, 13.4, 3.4, '\u2212', BLUE)
    W(ax, (15.9, 4.75), (16.4, 4.3), z=4); term(ax, (15.9, 4.75), (15.9, 3.85), r=.08); W(ax, (16.4, 4.3), (17.3, 4.3)); el(ax, (17.3, 4.3), (19, 4.3), 'L'); ax.add_patch(Circle((17.0, 4.3), .22, fc='none', ec=INK, lw=2, zorder=5)); T(ax, 17, 4.95, 'phase $a$'); W(ax, (17.0, 4.08), (17.0, -1.6), (10.8, -1.6), (10.8, .08), head=True); T(ax, 10.2, -1.0, '$i_a(t)$', RED)
    a = f.add_axes([.05, .5, .42, .47]); a.spines[:].set_visible(False); a.set_xticks([]); a.set_yticks([]); t, r, i, s, h = hyst(.17); a.plot(t, r, color=INK, lw=2); [a.plot(t, r + q, color=GREY, lw=1.3, ls=(0, (5, 4))) for q in (-h, h)]; a.plot(t, i, color=RED, lw=1.8); axis(a, '', '$t$', x=(0, 2 * P), y=(-1.2, 1.2)); ymark(a, 0, '0'); j = np.searchsorted(t, 2.1); note(a, 'actual current', (2.1, i[j]), (3.5, 1.2), RED, ha='left'); note(a, 'reference current', (2.6, np.sin(2.6)), (3.9, .68), ha='left'); return f

def machine(f, ax):
    ax.add_patch(Rectangle((-2.6, -3.75), 5.2, .42, fc='white', ec=INK, lw=1.6, hatch='////')); ax.add_patch(Polygon([(-1.5, -1.95), (1.5, -1.95), (2.6, -3.33), (-2.6, -3.33)], fc=STEEL_SIDE, ec=INK, lw=1.8, zorder=0))
@fig('EE462/brushed_dc')
def bdc():
    from matplotlib.patches import Wedge
    f, ax = cv((-3, 5.1), (-3.9, 2.8), .8); machine(f, ax); ax.add_patch(Circle((0, 0), 2.6, fc=STEEL, ec=INK, lw=2)); ax.add_patch(Circle((0, 0), 2.05, fc='white', ec=INK, lw=2))
    for a, c, n, x in ((180, RED, 'N', -1.72), (0, BLUE, 'S', 1.72)): ax.add_patch(Wedge((0, 0), 2.05, a - 42, a + 42, width=.62, fc=c, ec=INK, lw=1.6, alpha=.85)); T(ax, x, .0 if 0 else .42, n, 'white')
    ax.add_patch(Circle((0, 0), 1.33, fc=STEEL_TOP, ec=INK, lw=2)); q = np.radians(np.arange(15, 375, 30))
    for a in q:
        s = np.sign(np.cos(a)); x, y = 1.13 * np.cos(a), 1.13 * np.sin(a)           # armature flux points down: current into the page on the left, out on the right
        ax.add_patch(Circle((x, y), .13, fc='white', ec=ORANGE, lw=1.8, zorder=4)); 
        if s > 0: ax.add_patch(Circle((x, y), .045, fc=ORANGE, ec='none', zorder=5))
        else: ax.plot([x - .07, x + .07], [y - .07, y + .07], color=ORANGE, lw=1.5, zorder=5); ax.plot([x - .07, x + .07], [y + .07, y - .07], color=ORANGE, lw=1.5, zorder=5)
    vec(ax, (-1.35, 0), (3.5, 0), r'$\phi_f$', BLUE, 1, (16, 4)); T(ax, 4.15, -.5, '(stationary)', BLUE); vec(ax, (0, .9), (0, -2.85), '', RED); T(ax, .5, -2.95, r'$\phi_a$', RED); T(ax, 1.0, -3.02, '(stationary)', RED, ha='left', fs=16) if 0 else T(ax, -.2, -2.95, '(stationary)', RED, ha='right', fs=15); return f

@fig('EE462/brushless_dc')
def bldc():
    f, ax = cv((-3.2, 4.4), (-3.9, 4.1), .72); machine(f, ax); ax.add_patch(Circle((0, 0), 2.6, fc=STEEL, ec=INK, lw=2)); ax.add_patch(Circle((0, 0), 2.0, fc='white', ec=INK, lw=2)); from matplotlib.patches import Wedge
    ax.add_patch(Wedge((0, 0), 1.65, -90, 90, fc='#f3c9cf', ec='none')); ax.add_patch(Wedge((0, 0), 1.65, 90, 270, fc='#cbd7ec', ec='none')); ax.add_patch(Circle((0, 0), 1.65, fc='none', ec=INK, lw=2)); T(ax, 1.3, -.38, 'N', RED); T(ax, -1.3, .0, 'S', BLUE)
    vec(ax, (-.8, 0), (3.6, 0), r'$\vec{B}_r$', BLUE, 1, (16, 0)); vec(ax, (0, -.8), (0, 3.6), r'$\vec{i}_s$', RED, 1, (14, 4)); ax.plot([0, .3, .3], [.3, .3, 0], color=INK, lw=1.4); T(ax, .85, .62, r'$\delta=90^\circ$')
    for a0, a1, off in ((-14, 14, (3.35, .75)), (76, 104, (-1.15, 3.1))): q = np.radians(np.linspace(a0, a1, 30)); r = 2.95; ax.plot(r * np.cos(q), r * np.sin(q), color=INK, lw=1.8); tip(ax, (r * np.cos(q[-1]), r * np.sin(q[-1])), (-np.sin(q[-1]), np.cos(q[-1])), s=.28); T(ax, *off, r'$\omega_m$')
    return f

def trap(d): return np.interp(np.mod(d, 360), [0, 30, 150, 210, 330, 360], [0, 1, 1, -1, -1, 0])
@fig('EE462/BLDC_current')
def bcur():
    f, ax = waves(4, w=12, h=1.75, ratios=[1.3, 1.3, 1.3, .9]); d = np.linspace(0, 462, 9241); tot = 0
    def cur(q):
        u = np.mod(q, 360); y = np.zeros_like(u); 
        for s, a in ((1, 30), (-1, 210)): v = u - a; m = (v >= 0) & (v < 120); y[m] = s * .82 * (1 - np.exp(-v[m] / 4)) * (1 - .22 * ((v[m] >= 60) * np.exp(-(v[m] - 60) / 3)))
        return y
    for k in range(3):
        e, i = trap(d - 120 * k), cur(d - 120 * k); tot = tot + 0; a = ax[k]; a.plot(d, e, color=GREY, lw=1.8, ls=(0, (5, 3))); a.plot(d, i, color=PHASE[k], lw=2.8); axis(a, '', r'$\theta$', x=(0, 462), y=(-1.05, 1.05)); a.text(-60, .12, f'Phase {"ABC"[k]}', ha='center', va='center')
        x = (18, 138, 258)[k]; a.text(x + 64, 1.27, f'$E_{"abc"[k]}$', color=GREY, ha='center', va='center'); a.text(x + 34, .38, f'$I_{"abc"[k]}$', color=PHASE[k], ha='center', va='center')
    v = np.mod(d - 30, 60); y = 1 - .2 * np.exp(-v / 3); a = ax[3]; a.plot(d, y, color=PURPLE); axis(a, '', r'$\theta$', x=(0, 462), y=(0, 1.1)); a.text(-60, .9, 'Torque', ha='center', va='center')
    ticks(a, {x: f'{x}°' for x in range(60, 421, 60)}, fs=15); [q.set_xlim(-95, 495) for q in ax]; return f

def mos(ax, x, y, n, s=1.0):
    """n-channel MOSFET with body diode on a vertical wire at x"""
    c = x - .62; ax.add_patch(Circle((x - .42, y), 1.0, fc=SOFT, ec=GREY, lw=1.4, zorder=1)); W(ax, (x, y + .5), (c, y + .5), lw=1.8); W(ax, (x, y - .5), (c, y - .5), lw=1.8)
    for k in (.5, 0, -.5): W(ax, (c, y + k - .17), (c, y + k + .17), lw=2.4)
    W(ax, (c - .17, y - .5), (c - .17, y + .5), lw=2.4); W(ax, (c - .17, y - .5), (x - 1.65, y - .5), lw=1.8); W(ax, (x - .3, y - .5), (x - .3, y), (c + .02, y), lw=1.8, head=True); el(ax, (x, y - .5), (x, y + .5), 'D', s=.75); T(ax, x - 1.55, y + .95, f'M{n}')
def farrow(ax, x, y, d, w=.9, c=RED): ax.add_patch(Polygon([(x - d * w / 2, y - .1), (x + d * w * .1, y - .1), (x + d * w * .1, y - .24), (x + d * w / 2, y), (x + d * w * .1, y + .24), (x + d * w * .1, y + .1), (x - d * w / 2, y + .1)], fc=c, ec='none', zorder=6))
def down(ax, x, y0, y1, w, s):
    h = w * .45; ax.add_patch(Polygon([(x - w / 2, y0), (x + w / 2, y0), (x + w / 2, y1 + h), (x + w * .8, y1 + h), (x, y1), (x - w * .8, y1 + h), (x - w / 2, y1 + h)], fc='white', ec=INK, lw=1.8, zorder=2)); T(ax, x, (y0 + y1 + h) / 2 - .05, s)
@fig('EE462/BLDC_inverter')
def binv():
    f, ax = cv((-1.4, 19.2), (-3.1, 8.6), .6); X = (8, 11.3, 14.6); W(ax, (-1, 8), (14.6, 8)); W(ax, (-1, 0), (14.6, 0)); el(ax, (.3, 8), (.3, 0), 'C', s=1.5); dot(ax, (.3, 8), (.3, 0), (8, 8), (11.3, 8), (8, 0), (11.3, 0)); W(ax, (.3, 0), (.3, -.45))
    for k, w in enumerate((.45, .3, .15)): W(ax, (.3 - w, -.45 - .18 * k), (.3 + w, -.45 - .18 * k))
    Y = (4.5, 4.1, 3.7)
    for k, x in enumerate(X): W(ax, (x, 0), (x, 8), z=1); mos(ax, x, 6.3, 2 * k + 1); mos(ax, x, 1.75, 2 * k + 2); hw(ax, Y[k], x, 16.2, [q for q in X if q > x], PHASE[k]); dot(ax, (x, Y[k]), color=PHASE[k])
    motor(ax, 17.2, 4.1, 1.5, 'Motor', fc=STEEL); down(ax, 17.2, 2.72, -.9, 1.9, 'CAPT\nor\nGPIO'); ax.add_patch(Polygon([(1.6, 3), (4.0, 3), (4.0, 2.4), (5.3, 4.1), (4.0, 5.8), (4.0, 5.2), (1.6, 5.2)], fc='white', ec=INK, lw=1.8)); T(ax, 3.2, 4.1, 'Full\ncompare\nunit')
    ax.add_patch(Rectangle((3.3, -.27), 1.8, .54, fc=STEEL_SIDE, ec=INK, lw=1.8, zorder=4)); T(ax, 4.2, 1.15, 'Shunt\nresistor'); down(ax, 4.2, -.27, -2.8, 1.5, 'ADC')
    for a in ((5.8, 8, 1), (9.5, 4.5, 1), (12.9, 4.1, -1), (9.6, 0, -1)): farrow(ax, *a)
    return f

@fig('EE462/lci_drive')
def lci():
    f, ax = cv((-1.7, 20.5), (-.8, 6.6), .58); xs, xl = (2.2, 3.9, 5.6), (11.4, 13.1, 14.8); W(ax, (2.2, 5), (7.6, 5)); el(ax, (7.6, 5), (9.6, 5), 'L'); W(ax, (9.6, 5), (14.8, 5)); W(ax, (2.2, 0), (14.8, 0)); Y = (3.3, 2.5, 1.7); T(ax, 8.6, 5.75, '$L_d$'); W(ax, (8.0, 4.45), (9.2, 4.45), color=RED, head=True); T(ax, 8.6, 4.0, '$I_d$', RED)
    for k in range(3):
        for x, up in ((xs[k], 1), (xl[k], 0)):
            for y0, y1 in ((0, 1.5), (3.5, 5)): el(ax, (x, y0) if up else (x, y1), (x, y1) if up else (x, y0), 'SCR', s=.8, gate=1)
            W(ax, (x, 1.5), (x, 3.5)); dot(ax, (x, Y[k]))
        hw(ax, Y[k], -.2, xs[k], [q for q in xs if q < xs[k]], PHASE[k]); yy = (3.9, 2.5, 1.1)[k]; hw(ax, Y[k], xl[k], 15.4, [q for q in xl if q > xl[k]], PHASE[k]); W(ax, (15.4, Y[k]), (15.4, yy), (16.5, yy), color=PHASE[k]); el(ax, (16.5, yy), (17.9, yy), 'L', s=.7, color=PHASE[k]); el(ax, (17.7, yy), (19.3, yy), 'V', s=.75, color=INK); T(ax, xl[k] - .32, Y[k] + .0, f'${"abc"[k]}$', PHASE[k]); on(ax, 17.35, yy + .48, (1, 0), '', PHASE[k], s=.3); W(ax, (16.7, yy + .48), (17.3, yy + .48), color=PHASE[k], lw=1.8); T(ax, 17.9, yy + .55, f'$i_{"abc"[k]}$', PHASE[k])
    dot(ax, *[(x, y) for x in (xs[1], xs[2], xl[0], xl[1]) for y in (0, 5)]); W(ax, (19.3, 3.9), (19.3, 1.1)); dot(ax, (19.3, 2.5)); T(ax, 19.65, 2.5, '$n$'); T(ax, -1, 2.5, '3-$\\phi$\nac\ninput'); ax.add_patch(Circle((18.05, 2.5), 2.3, fc='none', ec=GREY, lw=1.6, ls=(0, (6, 4)))); T(ax, 18.05, 5.65, 'Synchronous\nmotor')
    for x0, x1, s in ((1.35, 6.3, 'Line converter'), (6.8, 10.3, 'Filter'), (10.6, 15.15, 'Load inverter')): ax.add_patch(Rectangle((x0, -.6), x1 - x0, 6.65 if s == 'Filter' else 6.2, fc='none', ec=GREY, lw=1.6, ls=(0, (6, 4)))); T(ax, (x0 + x1) / 2, 6.35 if s == 'Filter' else 5.95, s) if s != 'Filter' else T(ax, 8.55, 6.35, s)
    return f

@fig('EE462/lci_drive_waveform')
def lciw():
    f, ax = waves(3, w=12.5, h=2.3, ratios=[1.6, 1, 1]); d = np.linspace(-14, 398, 8000); q = lambda c: np.where(np.abs((d - c + 180) % 360 - 180) < 60, 1., 0.); [a.set_facecolor('none') for a in ax]
    ax[0].plot(d, 1.75 * np.sin(np.radians(d)), color=BLUE); lab = dict(ha='center', bbox=dict(fc='white', ec='none', pad=.8), zorder=6)
    for k, (a, c) in enumerate(zip(ax, (30, 150, 270))): a.plot(d, q(c) - q(c + 180), color=PHASE[k], solid_joinstyle='miter', lw=2.8); axis(a, f'$i_{"abc"[k]}$', r'$\theta_e=\frac{p}{2}\omega_s t$' if k == 0 else r'$\theta_e$', x=(-30, 400), y=(-1.8, 1.8) if k == 0 else (-1.05, 1.05), color=PHASE[k]); a.texts[-1].set_position((-8, 0)); ymark(a, 0, '0', x0=-30)
    for k, a in enumerate(ax):
        for x in (30, 90, 150, 210, 270, 330, 390): a.plot([x, x], [-1.3, 1.6] if k else [-1.9, 0], color=GREY, lw=1, ls=(0, (4, 4)), zorder=0)
    a = ax[0]; a.vlines(range(0, 391, 30), -.07, .07, color=INK, lw=1.3)
    for x in (30, 60, 90, 120, 180, 210, 240, 300, 330): a.text(x, -.16, f'{x}', va='top', fontsize=15, **lab)
    a.text(390, -.16, '30°', va='top', fontsize=15, **lab)
    for x in (150, 270, 360): a.text(x, .16, f'{x}', va='bottom', fontsize=15, **lab)
    a.text(-5, .16, '0', va='bottom', ha='right', fontsize=15); note(a, '$v_{an}$', (150, .875), (172, 1.5), BLUE); a.text(76, 1.14, '$i_a$', color=RED, va='bottom', ha='center'); vd = a.annotate('', (45, 1), (45, 0), arrowprops=dict(arrowstyle='-|>', color=RED, lw=1.4, mutation_scale=12, shrinkA=0, shrinkB=0)); a.text(50, .5, '$I_d$', color=RED, va='center'); return f

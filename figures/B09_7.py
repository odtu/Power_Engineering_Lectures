from B09_lib import *
pol = lambda r, a: np.array([r * np.cos(np.radians(a)), r * np.sin(np.radians(a))])
LMU, LRR = XM / (100 * np.pi), (XM + X2) / (100 * np.pi); TR = LRR / R2; print('rotor time constant', TR, 'slip at iq/id = 2.2: Hz', 2.2 / TR / 2 / np.pi)

@fig('EE462/B09_slip_vectors')
def slip_vectors():
    f, ax = canvas(8.6, 7.4, (-2.1, 2.6), (-.75, 3.3)); O = np.zeros(2); tr, te = 14, 38; u, v = pol(1, te), pol(1, te + 90); vec(ax, O, (2.5, 0), '', INK, lw=1.4); ax.text(2.45, -.16, 'stator axis', ha='right', va='center', fontsize=16); vec(ax, O, pol(2.45, tr), '', GREY, lw=1.6, ls='-'); ax.text(*(pol(2.4, tr) + (.02, .17)), 'rotor axis', color=GREY, ha='right', va='center', fontsize=16, rotation=tr)
    vec(ax, O, 2.75 * u, '$d$', INK, 1, (10, 8), lw=1.5); vec(ax, O, 2.5 * v, '$q$', INK, 1, (-10, 8), lw=1.5); vec(ax, O, 2.05 * u, r'$\psi_r$', GREEN, 1, (-6, 16), lw=4); iD, iQ = .9, 1.9; s = iD * u + iQ * v; vec(ax, O, s, r'$\vec{i}_s$', INK, 1, (12, 10), lw=3); vec(ax, O, iD * u, '$i_d$', RED, 1, (4, -15), lw=3.2); vec(ax, O, iQ * v, '$i_q$', BLUE, .75, (-18, -4), lw=3.2); ax.plot(*zip(iD * u, s), color=GREY, lw=1.3, ls=DASH); ax.plot(*zip(iQ * v, s), color=GREY, lw=1.3, ls=DASH)
    angle(ax, O, 1.45, 0, tr, r'$p\,\theta_r$', rl=1.72, color=GREY); angle(ax, O, 1.25, tr, te, r'$\theta_{sl}$', PURPLE, rl=1.47); vec(ax, O, -.95 * v, '$i_{rq}$', ORANGE, 1, (16, 2), lw=3) if 0 else None
    q = np.radians(np.linspace(te + 4, te + 17, 20)); ax.plot(2.9 * np.cos(q), 2.9 * np.sin(q), color=INK, lw=1.6); tip(ax, pol(2.9, te + 18), pol(1, te + 108), INK, .13); ax.text(*pol(3.12, te + 13), r'$\omega_e$', ha='center', va='center'); return f

@fig('EE462/B09_detuning')
def detuning():
    """steady state: the drive imposes current and slip; x = i_q*/i_d*, k = real / assumed rotor resistance"""
    x = 2.2; k = np.linspace(.5, 1.7, 300); g = x / k; psi = np.sqrt((1 + x * x) / (1 + g * g)); T_ = (g / (1 + g * g)) / (x / (1 + x * x)); f, a = plot(8.6, 6.4, 'Real / assumed rotor resistance', 'Relative to the reference (%)'); a.plot(k, 100 * psi, color=GREEN); a.plot(k, 100 * T_, color=RED); a.plot(1, 100, 'o', color=INK, ms=10); a.axvline(1, color=GREY, lw=1.2, ls=DASH); a.set_xlim(.5, 1.7); a.set_ylim(0, 160); ix = np.argmin(abs(k - 1.5)); print('hot rotor 1.5: flux', psi[ix], 'torque', T_[ix], 'cold .67', np.interp(.667, k, psi), np.interp(.667, k, T_), 'angle error deg', np.degrees(np.arctan(x) - np.arctan(x / 1.5)))
    a.axvspan(1, 1.5, color=ORANGE, alpha=.13, lw=0); a.text(1.25, 12, 'rotor gets hot', color=ORANGE, ha='center'); a.plot([1.5, 1.5], [100 * psi[ix], 100 * T_[ix]], 'o', color=INK, ms=7); a.annotate(f'{100 * psi[ix]:.0f} %', (1.5, 100 * psi[ix]), (-8, 10), textcoords='offset points', color=GREEN, ha='right'); a.annotate(f'{100 * T_[ix]:.0f} %', (1.5, 100 * T_[ix]), (6, -20), textcoords='offset points', color=RED); a.text(.66, 82, 'rotor flux', color=GREEN, ha='center'); a.text(.8, 66, 'torque', color=RED, ha='left'); return f

SEQ = (('001', 1), ('011', 3), ('010', 2), ('110', 6), ('100', 4), ('101', 5))
@fig('EE462/B09_state_sequence')
def state_sequence():
    f, ax = plt.subplots(3, 1, figsize=(8.8, 6.6), sharex=True, gridspec_kw=dict(hspace=.3)); t = np.linspace(0, 6, 3001)[:-1]
    for j, (a, n) in enumerate(zip(ax, 'UVW')):
        b = np.array([[int(s[2 - q]) for q in range(3)] for s, _ in SEQ]); v = b[:, j] - b.mean(1); y = v[t.astype(int)]; bare(a); a.plot([0, 6], [0, 0], color=INK, lw=1.2); a.plot(t, y, color=PHASE[j], lw=2.6); a.set_ylim(-.8, .8); a.set_xlim(-.02, 6.02); a.text(-.62, 0, f'$v_{n}$', color=PHASE[j], fontsize=21, ha='right', va='center')
        for q, s in ((2 / 3, r'$\frac{2}{3}$'), (-2 / 3, r'$-\frac{2}{3}$')): a.text(-.1, q, s, ha='right', va='center', fontsize=17); a.plot([0, 6], [q, q], color=LIGHT, lw=1, ls=DASH, zorder=0)
        for q in range(7): a.axvline(q, color=LIGHT, lw=1, zorder=0)
    for q, (s, n) in enumerate(SEQ): ax[0].text(q + .5, .92, s, ha='center', va='bottom', fontsize=18, fontweight='bold'); ax[2].text(q + .5, -.95, f'$v_{n}$: {60 * q}°', ha='center', va='top')
    return f

PHI, MM = 38.3, .791; S1, S3 = [MM * np.sin(np.radians(q)) / np.sin(np.radians(60)) for q in (60 - PHI, PHI)]; print('dwell', S1, S3, 1 - S1 - S3)
@fig('EE462/B09_dwell')
def dwell():
    f = plt.figure(figsize=(8.4, 7.4)); ax = f.add_axes([0, .24, 1, .76]); ax.set_aspect('equal'); ax.axis('off'); ax.set_xlim(-.09, 1.18); ax.set_ylim(-.12, .96); O = np.zeros(2); a, b = pol(1, 0), pol(1, 60); r = pol(MM, PHI)
    ax.plot(*zip(a, b), color=GREY, lw=1.6); vec(ax, O, a, '$v_1$ (001)', INK, 1, (0, -18), lw=2); vec(ax, O, b, '$v_3$ (011)', INK, 1, (-10, 14), lw=2); vec(ax, O, S1 * a, r'$\frac{T_1}{T}v_1$', GREEN, .55, (0, -24), lw=4); vec(ax, S1 * a, S1 * a + S3 * b, r'$\frac{T_3}{T}v_3$', PURPLE, .45, (30, -4), lw=4); vec(ax, O, r, '$v_{ref}$', RED, .62, (-16, 14), lw=4)
    angle(ax, O, .17, 0, PHI, r'$\varphi$', rl=.24); angle(ax, S1 * a, .1, 60, 180); note(ax, '120°', S1 * a + pol(.1, 85), (.62, .1)); ax.add_patch(Arc(r, .36, .36, theta1=180 + PHI, theta2=240, color=INK, lw=1.5)); ax.annotate(r'$60^\circ-\varphi$', r + .17 * np.array([np.cos(np.radians(230)), np.sin(np.radians(230))]), r + (.2, .1), ha='left', va='center', arrowprops=dict(arrowstyle='-', color=INK, lw=1))
    c = f.add_axes([.05, .05, .9, .13]); c.axis('off'); c.set_xlim(0, 1); c.set_ylim(-.35, 1); x = 0
    for w, n, col in ((S1, f'$T_1$: {100 * S1:.0f} %', GREEN), (S3, f'$T_3$: {100 * S3:.0f} %', PURPLE), (1 - S1 - S3, '$T_0$', GREY)): c.add_patch(Rectangle((x, 0), w, .8, fc=col, alpha=.25, ec=INK, lw=1.4)); c.text(x + w / 2, .4, n, ha='center', va='center', color=INK); x += w
    return f

@fig('EE462/B09_switching_sequence')
def switching_sequence():
    f, ax = plt.subplots(3, 1, figsize=(9, 6.2), sharex=True, gridspec_kw=dict(hspace=.22)); # zero time drawn longer than in the example, so that it can be read
    z, a1, a3 = .08, .17, .17; e = np.cumsum([z, a1, a3, 2 * z, a3, a1]); on_ = ((e[0], e[5]), (e[1], e[4]), (e[2], e[3]))
    for a, (x0, x1), c, n in zip(ax, on_, PHASE, 'UVW'):
        bare(a); a.set_xlim(-.01, 1.01); a.set_ylim(-.08, 1.12); a.fill_between([x0, x1], 0, 1, color=c, alpha=.18, lw=0); a.plot([0, x0, x0, x1, x1, 1], [0, 0, 1, 1, 0, 0], color=c, lw=2.8); a.text(-.03, .5, n, color=c, fontsize=21, ha='right', va='center')
        for q in e: a.axvline(q, color=GREY, lw=1.1, ls=DASH, zorder=0)
        a.axvline(.5, color=INK, lw=1, ls=(0, (1.5, 2.5)), zorder=0)
    ed = [0, *e, 1]
    for k, (s, c) in enumerate(zip(('000', '001', '011', '111', '011', '001', '000'), (GREY, GREEN, PURPLE, GREY, PURPLE, GREEN, GREY))): m = (ed[k] + ed[k + 1]) / 2; ax[0].text(m, 1.18, s, ha='center', va='bottom', fontsize=17, fontweight='bold', color=c); ax[2].text(m, -.16, (r'$\frac{T_0}{4}$', r'$\frac{T_1}{2}$', r'$\frac{T_3}{2}$', r'$\frac{T_0}{2}$', r'$\frac{T_3}{2}$', r'$\frac{T_1}{2}$', r'$\frac{T_0}{4}$')[k], ha='center', va='top', fontsize=21, color=c)
    return f

@fig('EE462/B09_voltage_circles')
def voltage_circles():
    f, ax = canvas(8.4, 7.4, (-.86, .92), (-.72, .78)); h = np.array([pol(2 / 3, 60 * k) for k in range(7)]); ax.fill(h[:, 0], h[:, 1], fc='#f6f6f6', ec=INK, lw=2.2); [vec(ax, (0, 0), h[k], '', LIGHT, lw=1.6) for k in range(6)]
    ax.add_patch(Circle((0, 0), .5, fc='none', ec=BLUE, lw=3)); ax.add_patch(Circle((0, 0), 1 / np.sqrt(3), fc='none', ec=RED, lw=3)); vec(ax, (0, 0), pol(.5, 200), r'$\frac{1}{2}V_{DC}$', BLUE, .62, (2, -20), lw=2.6); vec(ax, (0, 0), pol(1 / np.sqrt(3), 90), r'$\frac{V_{DC}}{\sqrt{3}}$', RED, .55, (30, 0), lw=2.6); vec(ax, (0, 0), h[0], r'$\frac{2}{3}V_{DC}$', INK, .4, (0, -20), lw=2.6)
    ax.text(.72, 0, '$v_1$', fontsize=20, va='center'); ax.text(.37, .65, '$v_3$', fontsize=20, ha='center', va='center'); ax.text(.56, .5, 'space vector\nPWM', color=RED, ha='left', va='center'); wire(ax, (.55, .46), pol(1 / np.sqrt(3), 38), color=RED, lw=1.1); ax.text(-.6, -.6, 'sinusoidal PWM', color=BLUE, ha='center', va='center'); wire(ax, (-.52, -.55), pol(.5, 232), color=BLUE, lw=1.1); print('rms line', .5 * np.sqrt(1.5) * 540, np.sqrt(.5) * 540, 2 / np.pi * np.sqrt(1.5) * 540); return f

def peak(k): t = np.linspace(0, np.pi, 4001); return np.max(np.abs(np.sin(t) + k * np.sin(3 * t)))
@fig('EE462/B09_third_harmonic_peak')
def third_peak():
    f, (a, b) = plt.subplots(2, 1, figsize=(8, 7.4), gridspec_kw=dict(hspace=.42)); t = np.linspace(0, 360, 1500); r = np.radians(t)
    for k, c, n in ((0, GREY, '$k=0$'), (1 / 6, RED, '$k=1/6$'), (.4, BLUE, '$k=0.4$')): a.plot(t, np.sin(r) + k * np.sin(3 * r), color=c, label=n, lw=3 if c == RED else 2)
    a.axhline(.866, color=RED, lw=1.2, ls=DASH); clean(a); a.set_xlim(0, 360); a.set_xticks(range(0, 361, 60)); a.set_yticks([-1, 0, 1]); a.legend(loc='lower left', frameon=False, fontsize=16); a.set_xlabel(r'$\theta$ (°)', labelpad=0); a.set_ylabel('$v\\,/\\,m$')
    q = np.linspace(0, .4, 300); y = np.array([peak(z) for z in q]); b.plot(q, y, color=INK); clean(b); b.set_xlim(0, .4); b.set_ylim(.8, 1.1); b.plot(1 / 6, peak(1 / 6), 'o', color=RED, ms=11); b.annotate('$k = 1/6$: 0.866', (1 / 6, .866), (0, -10), textcoords='offset points', color=RED, ha='center', va='top'); b.set_xlabel('Share $k$ of the third harmonic'); b.set_ylabel('Peak of $v\\,/\\,m$'); print('min at', q[y.argmin()], y.min()); return f

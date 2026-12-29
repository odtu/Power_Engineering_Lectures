from B09_lib import *
pol = lambda r, a: np.array([r * np.cos(np.radians(a)), r * np.sin(np.radians(a))])
def ra(ax, c, a, s=.16, color=INK): q = [c + pol(s, a), c + pol(s, a) + pol(s, a + 90), c + pol(s, a + 90)]; ax.plot(*zip(*q), color=color, lw=1.3)

@fig('EE462/B09_clarke_projection')
def clarke_projection():
    f, ax = canvas(8.2, 7.4, (-1.6, 1.75), (-1.5, 1.52)); ax.add_patch(Circle((0, 0), 1, fc='none', ec=LIGHT, lw=1.4)); vec(ax, (-1.35, 0), (1.55, 0), r'$\alpha$', INK, 1, (12, 0), lw=1.5); vec(ax, (0, -1.3), (0, 1.4), r'$\beta$', INK, 1, (14, 0), lw=1.5)
    for k, n in enumerate('abc'):
        p = pol(1, 120 * k); vec(ax, (0, 0), p, n, PHASE[k], 1, (10, 15) if k == 0 else (-14, 8 if k == 1 else -10), lw=3.4)
        if k: ax.plot([p[0], p[0]], [p[1], 0], color=PHASE[k], lw=1.6, ls=DASH); ax.plot([p[0], 0], [p[1], p[1]], color=PHASE[k], lw=1.6, ls=DASH)
    B = dict(fontsize=20, ha='center', va='center', bbox=dict(fc='white', ec='none', pad=1.5)); ax.text(.52, -.13, '$1$', color=PHASE[0], **B); ax.text(-.3, .13, r'$-\frac{1}{2}$', **B); ax.text(.2, .87, r'$\frac{\sqrt{3}}{2}$', color=PHASE[1], **B); ax.text(.26, -.87, r'$-\frac{\sqrt{3}}{2}$', color=PHASE[2], **B); angle(ax, (0, 0), .34, 0, 120, '120°', rl=.55); return f

@fig('EE462/B09_park_projection')
def park_projection():
    th, dl = 28, 40; f, ax = canvas(8.4, 7.4, (-1.35, 2.5), (-.55, 2.85)); O = np.zeros(2); I = pol(2.25, th + dl); u, v = pol(1, th), pol(1, th + 90)
    vec(ax, O, (2.4, 0), r'$\alpha$', INK, 1, (0, -14), lw=1.5); vec(ax, O, (0, 2.75), r'$\beta$', INK, 1, (-14, -4), lw=1.5); vec(ax, O, 2.5 * u, '$d$', RED, 1, (4, 12), lw=1.8); vec(ax, O, 2.0 * v, '$q$', BLUE, 1, (-12, 6), lw=1.8)
    vec(ax, O, I, r'$\vec{i}_s$', INK, 1, (12, 6), lw=3.4); A = np.array([I[0], 0]); d1 = I[0] * np.cos(np.radians(th)) * u; D_ = (I @ u) * u; Q_ = (I @ v) * v
    ax.plot(*zip(A, I), color=PURPLE, lw=3); vec(ax, O, A, r'$I_\alpha$', GREEN, .6, (0, -16), lw=3.4); ax.text(I[0] + .1, I[1] * .62, r'$I_\beta$', color=PURPLE, fontsize=19, ha='left', va='center', bbox=dict(fc='white', ec='none', pad=1)); tip(ax, I, (0, 1), PURPLE, .13)
    for a, b in ((A, d1), (I, D_), (I, Q_)): ax.plot(*zip(a, b), color=GREY, lw=1.4, ls=DASH)
    off = -.09 * v; ax.plot(*zip(O + 0 * off, d1), color=GREEN, lw=5, alpha=.45, zorder=1, solid_capstyle='butt'); ax.plot(*zip(d1, D_), color=PURPLE, lw=5, alpha=.45, zorder=1, solid_capstyle='butt'); ra(ax, d1, th - 90, .1); ra(ax, D_, th + 90, .1)
    ax.text(*(d1 * .62 + .17 * v), r'$I_\alpha\cos\theta$', color=GREEN, rotation=th, ha='center', va='center', fontsize=17); ax.text(*((d1 + D_) / 2 + .02 * u - .17 * v), r'$I_\beta\sin\theta$', color=PURPLE, rotation=th, ha='center', va='center', fontsize=17); vec(ax, O, Q_, '', BLUE, lw=3.2); ax.text(*(Q_ + (-.22, -.02)), '$I_q$', color=BLUE, fontsize=20, ha='center', va='center'); dot(ax, D_, r=.045, color=RED); ax.text(*(D_ + (.02, .17)), '$I_d$', color=RED, fontsize=20, ha='center', va='center')
    angle(ax, O, .42, 0, th, r'$\theta$', rl=.55); angle(ax, O, .75, th, th + dl, r'$\delta$', rl=.9); return f

@fig('EE462/B09_flux_torque_step')
def flux_torque_step():
    """rotor flux follows i_d with T_r = L_r/R_r = 0.2 s, torque ~ flux times i_q"""
    t = np.linspace(0, 2.2, 2201); h = t[1]; Tr = .2; iq = np.where(t < .3, .4, .8); id_ = np.where(t < 1.1, 1, .6); psi = np.ones_like(t)
    for k in range(len(t) - 1): psi[k + 1] = psi[k] + h * (id_[k] - psi[k]) / Tr
    f, ax = plt.subplots(3, 1, figsize=(8.4, 7.2), sharex=True, gridspec_kw=dict(hspace=.22)); ax[0].plot(t, id_, color=RED); ax[0].plot(t, iq, color=BLUE); ax[1].plot(t, psi, color=GREEN); ax[2].plot(t, psi * iq, color=ORANGE)
    for a, s in zip(ax, ('Currents (pu)', 'Rotor flux (pu)', 'Torque (pu)')): clean(a); a.set_ylabel(s); a.set_ylim(0, 1.2); a.set_xlim(0, 2.2); [a.axvline(q, color=GREY, lw=1.2, ls=DASH) for q in (.3, 1.1)]
    ax[0].text(.05, 1.04, '$i_d$', color=RED, fontsize=20); ax[0].text(.05, .46, '$i_q$', color=BLUE, fontsize=20); ax[2].text(.36, .5, 'at once', color=ORANGE); ax[2].text(1.45, .67, 'slowly, with $T_r$', color=ORANGE); ax[2].set_xlabel('Time (s)'); return f

@fig('EE462/B09_inverse_park')
def inverse_park():
    t = np.linspace(0, .12, 4000); iq = np.where(t < .05, 5., 10.); w = 2 * np.pi * np.interp(t, [0, .05, .09, .12], [25, 25, 60, 60]); th = np.cumsum(w) * t[1]; f, ax = plt.subplots(3, 1, figsize=(8.4, 7.2), sharex=True, gridspec_kw=dict(hspace=.24, height_ratios=[1, .8, 1.5]))
    ax[0].plot(1e3 * t, iq, color=BLUE); ax[0].plot(1e3 * t, 0 * t, color=RED); ax[1].plot(1e3 * t, np.degrees(np.mod(th, 2 * np.pi)), color=INK, lw=2); ax[2].plot(1e3 * t, -iq * np.sin(th), color=GREEN); ax[2].plot(1e3 * t, iq * np.cos(th), color=PURPLE)
    for a in ax: clean(a); a.set_xlim(0, 120)
    ax[0].set_ylim(-2, 13); ax[0].text(3, 6.2, '$I_q$', color=BLUE, fontsize=20); ax[0].text(3, .8, '$I_d = 0$', color=RED, fontsize=18); ax[0].set_ylabel('dq (A)'); ax[1].set_yticks([0, 360], ['0', '360°']); ax[1].set_ylabel(r'$\theta$', fontsize=20); ax[2].set_ylabel(r'$\alpha\beta$ (A)'); ax[2].set_ylim(-12, 12); ax[2].text(8, -8.6, r'$I_\alpha$', color=GREEN, fontsize=20); ax[2].text(1, 7, r'$I_\beta$', color=PURPLE, fontsize=20); ax[2].set_xlabel('Time (ms)'); return f

@fig('EE462/B09_dq_circuits')
def dq_circuits():
    f, ax = cv((-1.9, 12.4), (-5.9, 4.6), .62)
    for y, n, L, src, c in ((0, 'd', '$L_d$', r'$\omega L_q i_q$', RED), (-5.4, 'q', '$L_q$', r'$\omega\,(L_d i_d+\lambda)$', BLUE)):
        term(ax, (0, y + 3), (0, y)); el(ax, (.1, y + 3), (3.4, y + 3), 'R'); el(ax, (3.4, y + 3), (6.8, y + 3), 'L'); W(ax, (6.8, y + 3), (8.4, y + 3), (8.4, y + 2.2)); W(ax, (8.4, y + .8), (8.4, y), (.1, y)); ax.add_patch(Polygon([(8.4, y + 2.3), (9.1, y + 1.5), (8.4, y + .7), (7.7, y + 1.5)], fc='white', ec=PURPLE, lw=2.4, zorder=3)); g = ('−', '+') if n == 'd' else ('+', '−'); T(ax, 8.4, y + 1.83, g[0], PURPLE, fs=16); T(ax, 8.4, y + 1.17, g[1], PURPLE, fs=16)
        T(ax, 1.75, y + 3.6, '$R_s$'); T(ax, 5.1, y + 3.65, L); T(ax, 9.35, y + 1.5, src, PURPLE, ha='left', fs=19); T(ax, -.85, y + 1.5, f'$v_{n}$', c, fs=21); T(ax, 0, y + 2.45, '+', c); T(ax, 0, y + .5, '−', c); on(ax, 7.3, y + 3, (1, 0), f'$i_{n}$', c, off=(0, .55))
    return f

@fig('EE462/B09_current_loop')
def current_loop():
    f, ax = cv((-1.7, 15.4), (-2.6, 2.6), .62)
    T(ax, -1.1, .55, '$i_q^*$', BLUE, fs=20); W(ax, (-1.5, 0), (.02, 0), head=True); ax.add_patch(Circle((.4, 0), .38, fc='white', ec=INK, lw=2)); T(ax, -.25, .38, '+', fs=15); T(ax, .75, -.62, '−', fs=15); W(ax, (.78, 0), (2.0, 0), head=True); bx(ax, 3.6, 0, 3.2, 1.7, r'$K_p+\dfrac{K_i}{s}$', fs=20); T(ax, 3.6, 1.35, 'controller', GREY, fs=16); W(ax, (5.2, 0), (6.62, 0), head=True); ax.add_patch(Circle((7, 0), .38, fc='white', ec=PURPLE, lw=2)); W(ax, (7, 1.7), (7, .38), color=PURPLE, head=True); T(ax, 7, 2.15, r'$\omega(L_d i_d+\lambda)$ added', PURPLE, fs=17); W(ax, (7.38, 0), (8.8, 0), head=True); bx(ax, 10.5, 0, 3.4, 1.7, r'$\dfrac{1}{L_q s+R_s}$', fs=20); T(ax, 10.9, 1.35, 'motor', GREY, fs=16); W(ax, (12.2, 0), (14.6, 0), head=True); T(ax, 14.0, .55, '$i_q$', BLUE, fs=20); dot(ax, (13.2, 0)); W(ax, (13.2, 0), (13.2, -2.2), (.4, -2.2), (.4, -.38), head=True); return f
def loop(dec, step=50., w=1000., R=.02, Ld=.3e-3, Lq=.8e-3, lam=.08, fs=10e3, fc=500., Vm=231., T_=6e-3):
    """PI current control of the dq model, sampled at fs, voltage applied one sample later"""
    h = 1e-6; n = int(T_ / h); wc = 2 * np.pi * fc; id_, iq = 0., 0.; xd = xq = 0.; vd = vq = ud = uq = 0.; out = np.zeros((n, 2)); m = int(1 / fs / h)
    xq = R * 0 + (0 if dec else w * lam); vq = uq = w * lam
    for k in range(n):
        if k % m == 0:
            vd, vq = ud, uq; ed, eq = 0 - id_, (step if k * h >= 1e-3 else 0) - iq; ud = wc * Ld * ed + xd; uq = wc * Lq * eq + xq; xd += wc * R * ed / fs; xq += wc * R * eq / fs
            if dec: ud += -w * Lq * iq; uq += w * (Ld * id_ + lam)
            r = np.hypot(ud, uq); ud, uq = (ud * min(1, Vm / r), uq * min(1, Vm / r)) if r else (ud, uq)
        did = (vd - R * id_ + w * Lq * iq) / Ld; diq = (vq - R * iq - w * (Ld * id_ + lam)) / Lq; id_ += h * did; iq += h * diq; out[k] = id_, iq
    return np.arange(n) * h * 1e3 - 1, out
@fig('EE462/B09_current_step')
def current_step():
    f, ax = plt.subplots(1, 2, figsize=(13, 5), sharey=True, gridspec_kw=dict(wspace=.08))
    for a, d, s in zip(ax, (0, 1), ('without decoupling', 'with decoupling')):
        t, o = loop(d); a.plot(t, o[:, 1], color=BLUE); a.plot(t, o[:, 0], color=RED); a.plot([-1, 0, 0, 5], [0, 0, 50, 50], color=GREY, lw=1.6, ls=DASH); clean(a); a.set_xlim(-1, 5); a.set_title(s, fontsize=19, fontweight='bold'); a.set_xlabel('Time (ms)'); q = o[:, 1]; print(s, 'overshoot', q.max(), 'rise ms', t[np.argmax(q > 45)] - t[np.argmax(q > 5)], 'id extreme', o[:, 0].min(), o[:, 0].max(), 'end', o[-1]); 
    ax[0].set_ylabel('Current (A)'); ax[1].text(2.2, 41, '$i_q$', color=BLUE, fontsize=21); ax[1].text(2.2, 5, '$i_d$', color=RED, fontsize=21); return f

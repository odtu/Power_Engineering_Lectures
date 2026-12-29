from A03_h import *
DASH = (0, (5, 4)); MU0 = 4e-7 * np.pi

@fig('EE361/B03_pressure_gap')
def pressure_gap():
    """gap between two iron faces, one face moves by dx: the energy of the shaded volume becomes work"""
    f, ax = cv(-1.2, 9.6, -2.7, 3.9, .66); D = (1.1, .75)
    solid(ax, [(0, -2.2), (5, -2.2), (5, -.6), (0, -.6)], (), D); ax.add_patch(Polygon([(0, 1.0), (5, 1.0), (5, 1.55), (0, 1.55)], fc=GREEN, alpha=.35, ec='none', zorder=2.2)); ax.add_patch(Polygon([(5, 1.0), (6.1, 1.75), (6.1, 2.3), (5, 1.55)], fc=GREEN, alpha=.25, ec='none', zorder=2.2))
    solid(ax, [(0, 1.55), (5, 1.55), (5, 3.1), (0, 3.1)], (), D, z=3)
    for x in np.linspace(.4, 4.6, 8): ar(ax, (x, -.6), (x, 1.5), BLUE, 1.8, 2.6, 14)
    T(ax, 2.5, 2.3, r'iron, $\mu \rightarrow \infty$'); T(ax, 2.5, -1.45, r'iron, $\mu \rightarrow \infty$'); T(ax, -.55, .4, '$B$', BLUE, fontsize=20); ar(ax, (7.0, 3.2), (7.0, 1.2), RED, 3.6, 8, 24); T(ax, 7.5, 2.3, '$F$', RED, fontsize=20); T(ax, 7.2, .5, 'gap', GREY, ha='left');
    note(ax, 'volume $A\\,dx$\ndisappears', (5.6, 1.72), (8.2, -.7), GREEN, zorder=9); return f

@fig('EE361/B03_pressure_curve')
def pressure_curve():
    f, ax = plot(7.8, 5.6, 'Flux density in the gap $B$ (T)', 'Pressure (kPa)'); b = np.linspace(0, 2.2, 200); p = b ** 2 / 2 / MU0 / 1e3; ax.fill_between([1.7, 2.2], 0, 2000, color=GREY, alpha=.16, lw=0); ax.plot(b, p, color=BLUE); ax.set_xlim(0, 2.2); ax.set_ylim(0, 2000)
    for q, s in ((1, '1 T: 398 kPa'), (1.6, '1.6 T: 1019 kPa')): y = q * q / 2 / MU0 / 1e3; ax.plot(q, y, 'o', color=RED, ms=9); ax.text(q - .06, y + 45, s, color=RED, ha='right')
    ax.axhline(101.3, color=GREY, ls=DASH, lw=1.4); ax.text(2.18, 135, '1 atm', color=GREY, ha='right'); ax.text(1.95, 480, 'steel\nsaturates', ha='center', color=INK); return f

@fig('EE361/B03_acceleration')
def acceleration():
    """run-up: J = 0.01 kgm2, load 1 Nm, motor 6 Nm until 157 rad/s, then 1 Nm"""
    J, TL, wr = .01, 1., 157.08; h = 1e-4; t = np.arange(-.05, .5, h); w = np.zeros_like(t); Tm = np.zeros_like(t); on = True
    for k in range(len(t) - 1): on = on and w[k] < wr; Tm[k] = 0 if t[k] < 0 else 6 if on else 1; w[k + 1] = w[k] + (h * (Tm[k] - TL) / J if t[k] >= 0 else 0)
    Tm[-1] = 1; te = t[np.argmax(w >= wr - .3)]; print('run-up time', te); f, (a, b) = plt.subplots(2, 1, figsize=(7.4, 6), sharex=True, gridspec_kw=dict(hspace=.18))
    for x in (a, b): x.spines[['top', 'right']].set_visible(False); x.grid(color=SOFT); x.set_axisbelow(True)
    a.plot(t, Tm, color=RED); a.plot(t[t >= 0], 0 * t[t >= 0] + TL, color=GREY, ls=DASH, lw=2); a.fill_between(t, TL, Tm, where=(t > 0) & (Tm > 1.5), color=RED, alpha=.15, lw=0); a.set_ylim(0, 7.4); a.set_ylabel('Torque (N·m)'); a.text(.157, 3.5, r'$T_{motor} - T_{load}$ = 5 N·m', color=RED, ha='center', va='center'); a.text(.4, 1.35, 'motor = load', color=GREY, ha='center')
    b.plot(t, w, color=BLUE); b.set_ylabel(r'$\omega$ (rad/s)', color=BLUE); b.set_xlabel('Time (s)'); b.set_ylim(0, 190); b.set_xlim(-.05, .5); b.text(.175, 60, '500 rad/s²', color=BLUE); b.text(.41, 165, '157 rad/s = 1500 rpm', color=BLUE, ha='center', fontsize=15); return f

@fig('EE361/B03_reluctance_torque')
def reluctance_torque():
    f, (a, b) = plt.subplots(2, 1, figsize=(8, 6.4), sharex=True, gridspec_kw=dict(hspace=.24)); q = np.linspace(-90, 270, 800); r = np.radians(q); L = .3 + .2 * np.cos(2 * r); T_ = -.2 * 25 * np.sin(2 * r)
    for x in (a, b): x.spines[['top', 'right']].set_visible(False); x.grid(color=SOFT); x.set_axisbelow(True); x.set_xlim(-90, 270); x.set_xticks(range(-90, 271, 45))
    a.plot(q, L, color=PURPLE); a.set_ylim(0, .6); a.set_ylabel(r'$L(\theta)$ (H)', color=PURPLE); a.axhline(.3, color=GREY, ls=DASH, lw=1.4); a.text(266, .32, '$L_0$', color=GREY, ha='right'); a.text(0, .535, 'aligned', ha='center', fontsize=15); a.text(90, .025, 'unaligned', ha='center', fontsize=15); a.text(180, .535, 'aligned', ha='center', fontsize=15)
    b.fill_between(q, T_, 0, where=T_ > 0, color=GREEN, alpha=.2, lw=0); b.fill_between(q, T_, 0, where=T_ < 0, color=RED, alpha=.2, lw=0); b.plot(q, T_, color=INK); b.axhline(0, color=INK, lw=1.2); b.set_ylabel('$T$ (N·m), 5 A'); b.set_ylim(-6.6, 6.6); b.set_xlabel(r'Rotor angle $\theta$ (degrees)'); b.plot([0, 180], [0, 0], 'o', color=GREEN, ms=10, zorder=5); b.plot([-90, 90, 270], [0, 0, 0], 'o', mfc='white', mec=RED, mew=2.2, ms=10, zorder=5, clip_on=False)
    b.text(8, .7, 'stable', color=GREEN, fontsize=15); b.text(98, -1.6, 'unstable', color=RED, fontsize=15); return f

@fig('EE361/B03_average_torque')
def average_torque():
    """i = sqrt2 I cos wt, theta = wt - 45 deg; rotor at synchronous speed and at 60 % of it"""
    f, axs = plt.subplots(3, 1, figsize=(8, 7.4), gridspec_kw=dict(hspace=.42, height_ratios=[.8, 1, 1])); w = np.linspace(0, 10 * np.pi, 3000); d = np.pi / 4; i2 = 1 + np.cos(2 * w); axs[0].plot(w / 2 / np.pi, i2, color=RED); axs[0].set_title('$i^2$: average plus a part at $2\\omega$', loc='left', fontsize=16, color=RED)
    for ax, k, s in zip(axs[1:], (1, .6), (r'$\omega_m = \omega$, $\delta$ = 45°: the average is not zero', r'$\omega_m = 0.6\,\omega$: the average is zero')):
        y = -i2 * np.sin(2 * (k * w - d)); m = y.mean(); print('avg', k, m); ax.plot(w / 2 / np.pi, y, color=INK, lw=2.2); ax.fill_between(w / 2 / np.pi, y, 0, where=y > 0, color=GREEN, alpha=.2, lw=0); ax.fill_between(w / 2 / np.pi, y, 0, where=y < 0, color=RED, alpha=.2, lw=0); ax.set_title(s, loc='left', fontsize=16); ax.set_ylim(-2.2, 2.2)
        if k == 1: ax.plot([0, 5], [m, m], color=GREEN, ls=DASH, lw=2); ax.text(5.05, m, '$T_{avg}$', color=GREEN, va='center')
    for ax in axs: ax.spines[['top', 'right', 'bottom']].set_visible(False); ax.axhline(0, color=INK, lw=1.1); ax.set_yticks([]); ax.set_xlim(0, 5); ax.set_xticks([])
    axs[1].set_ylabel('$T$'); axs[2].set_ylabel('$T$'); axs[2].set_xticks(range(6)); axs[2].tick_params(length=0); axs[2].set_xlabel('Current periods'); return f

def srm(n, off, on=-30., V=300., R=1.0, Lmin=.01, Lmax=.08, Imax=20.):
    """one phase of a 6/4 machine: L rises linearly from -30 to 0 degrees, short flat top, then falls; current limited by chopping (hysteresis)"""
    wm = n * 2 * np.pi / 60; th = np.arange(-40, 45, .002); dt = np.radians(.002) / wm; La = np.interp(th, [-32, -2, 2, 32], [Lmin, Lmax, Lmax, Lmin]); dL = np.gradient(La, np.radians(.002)); lam = 0; i = np.zeros_like(th); chop = 1
    for k in range(len(th)):
        i[k] = lam / La[k]
        if on <= th[k] < off: chop = 1 if i[k] < Imax * .98 else 0 if i[k] > Imax * 1.02 else chop; v = V if chop else 0
        else: v = -V if lam > 0 else 0
        lam = max(0, lam + dt * (v - R * i[k]))
    T_ = .5 * i ** 2 * dL; return th, La, i, T_, T_.sum() * .002 / 90
@fig('EE361/B03_srm_current')
def srm_current():
    f, axs = plt.subplots(3, 1, figsize=(8, 7.4), sharex=True, gridspec_kw=dict(hspace=.2, height_ratios=[.75, 1, 1])); n = 1500
    for off, c, s in ((-2, GREY, ''), (-10, BLUE, '')):
        th, La, i, T_, m = srm(n, off); print('off', off, 'avg torque per phase', m, 'I peak', i.max(), 'current zero at', th[np.nonzero(i > .05)[0][-1]]); axs[1].plot(th, i, color=c); axs[2].plot(th, T_, color=c); 
        if off == -2: axs[2].fill_between(th, T_, 0, where=T_ < 0, color=RED, alpha=.3, lw=0)
    axs[1].text(9, 9.6, 'switched off at −2°', color=GREY, fontsize=15); axs[1].text(-12.5, 11.4, 'off at −10°', color=BLUE, fontsize=15, ha='right'); axs[1].set_ylim(-.5, 13); axs[2].text(17, -4.6, 'brakes', color=RED, fontsize=15)
    axs[0].plot(th, La * 1e3, color=PURPLE); axs[0].set_ylabel('$L$ (mH)', color=PURPLE); axs[1].set_ylabel('$i$ (A)'); axs[2].set_ylabel('$T$ (N·m)'); axs[2].axhline(0, color=INK, lw=1.1); axs[2].set_xlabel('Rotor angle before and after alignment (degrees)'); axs[2].set_xlim(-40, 40)
    for x in axs: x.spines[['top', 'right']].set_visible(False); x.grid(color=SOFT); x.set_axisbelow(True); x.axvline(0, color=INK, lw=1, ls=DASH)
    return f

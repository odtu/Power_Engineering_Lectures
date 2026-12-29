from B09_lib import *

@fig('EE462/B09_flux_drop')
def flux_drop():
    """air-gap flux at rated slip speed, solved from the equivalent circuit, with V/f = constant and with boost"""
    k = np.linspace(.03, 1, 300); fs = 1.67 / 50
    def e1(v, k, slip):
        zr = 1j * X2 * k + R2 * k / slip if slip else 1e9; zm = 1j * XM * k; zp = zm * zr / (zm + zr); z = R1 + 1j * X1 * k + zp; return abs(v * zp / z), v / abs(z)
    ref = e1(V1, 1, 0)[0]; load = np.array([e1(V1 * q, q, fs)[0] / q for q in k]) / ref; free = np.array([e1(V1 * q, q, 0)[0] / q for q in k]) / ref
    f, a = plot(8.6, 6.4, 'Frequency (Hz)', 'Air-gap flux (% of no-load value)'); a.plot(50 * k, 100 * free, color=GREEN); a.plot(50 * k, 100 * load, color=RED); a.set_xlim(0, 50); a.set_ylim(0, 112)
    a.axhline(100 * load[-1], color=BLUE, lw=2.2, ls=(0, (6, 4)))
    a.text(30, 103, 'no load', color=GREEN); a.text(30, 71, 'rated slip speed, $V/f$ constant', color=RED, ha='center'); a.text(30, 85.5, 'with voltage boost', color=BLUE, ha='center')
    for q in (50, 5, 2.5): i = np.argmin(abs(50 * k - q)); E, I = e1(V1 * q / 50, q / 50, fs); print('flux drop', q, load[i], 'V', V1 * q / 50, 'I', I, 'IR', I * R1, 'torque ratio', (load[i] / load[-1]) ** 2)
    i = np.argmin(abs(50 * k - 2.5)); a.plot(2.5, 100 * load[i], 'o', color=RED, ms=9); lead(a, f'2.5 Hz: {100 * load[i]:.0f} %', (2.5, 100 * load[i]), (13, 30), RED); return f

@fig('EE462/B09_shoot_through')
def shoot():
    f, ax = plt.subplots(1, 2, figsize=(9.4, 6.4)); 
    for a, bad in zip(ax, (0, 1)):
        a.set_xlim(-1.6, 5.4); a.set_ylim(-.9, 7.6); a.set_aspect('equal'); a.axis('off'); c = RED if bad else INK
        el(a, (0, 6), (0, 0), 'C'); T(a, -.95, 3, '$V_d$', BLUE); W(a, (0, 6), (3, 6)); W(a, (0, 0), (3, 0))
        for y0, y1, n, on_ in ((3, 6, '$S_1$', 1), (0, 3, '$S_4$', bad)):
            m = (y0 + y1) / 2
            if on_: W(a, (3, y1), (3, y0))
            else: sw(a, (3, y1), (3, y0))
            T(a, 3.95, m, n); dot(a, (3, m - .45), (3, m + .45), r=.09)
        dot(a, (3, 3), r=.12); W(a, (3, 3), (4.9, 3)); T(a, 5.1, 3.4, '$A$')
        if bad:
            for p in (((0, 3.4), (0, 6), (3, 6), (3, 0), (0, 0), (0, 2.6)),): W(a, *p, color=RED, lw=5, z=2.5)
            tip(a, (1.8, 6), (1, 0), RED, .6, 6); tip(a, (3, 2.2), (0, -1), RED, .6, 6); tip(a, (1.2, 0), (-1, 0), RED, .6, 6); T(a, 1.5, 3, 'short\ncircuit', RED); T(a, 1.7, 7.1, 'both closed', RED)
        else: on(a, 4.2, 3, (1, 0), '$i_A$', off=(0, -.55)); T(a, 1.7, 7.1, 'one closed', GREEN)
    f.subplots_adjust(wspace=.02); return f

@fig('EE462/B09_dead_time')
def dead_time():
    f, ax = plt.subplots(5, 1, figsize=(8.2, 7.4), sharex=True, gridspec_kw=dict(hspace=.34)); T_, d, td = 10., .5, .7; t = np.linspace(0, 2 * T_, 6000)
    c = t % T_; a0, a1 = 2.2, 7.2; ideal = (c >= a0) & (c < a1); s1 = (c >= a0 + td) & (c < a1); s4 = ~((c >= a0) & (c < a1 + td)); pos = s1; neg = ~s4
    rows = ((ideal, 'ideal', GREY), (s1, '$S_1$', INK), (s4, '$S_4$', INK), (pos, '$v_{AN}$, $i_A > 0$', BLUE), (neg, '$v_{AN}$, $i_A < 0$', BLUE))
    for a, (y, n, col) in zip(ax, rows):
        bare(a); a.plot([0, 2 * T_], [0, 0], color=INK, lw=1.2); a.plot(t, y, color=col); a.set_ylim(-.12, 1.2); a.set_xlim(-.1, 20.1); a.text(-.4, .5, n, ha='right', va='center', color=col if col != GREY else GREY)
    for a in ax[1:]:
        for q in (0, T_):
            for b in (a0, a1): a.axvspan(q + b, q + b + td, color=PURPLE, alpha=.18, lw=0)
    for q in (0, T_): ax[3].fill_between([q + a0, q + a0 + td], 0, 1, color=RED, alpha=.35, lw=0); ax[4].fill_between([q + a1, q + a1 + td], 0, 1, color=GREEN, alpha=.4, lw=0)
    ax[1].annotate('$t_d$', (a0 + td / 2, 1.08), ha='center', va='bottom', color=PURPLE, annotation_clip=False); ax[3].text((a0 + td + a1) / 2, .45, 'too short', color=RED, ha='center', va='center', fontsize=15); ax[4].text((a0 + a1) / 2, .45, 'too long', color=GREEN, ha='center', va='center', fontsize=15); return f

@fig('EE462/B09_dead_time_error')
def dead_error():
    f, (a, b) = plt.subplots(2, 1, figsize=(8.2, 7.4), sharex=True, gridspec_kw=dict(height_ratios=[1.7, 1], hspace=.16)); t = np.linspace(0, 2, 4000); ph = np.radians(35); v = 400 / np.sqrt(3) * np.sqrt(2) / 10 * np.sin(2 * np.pi * t); i = np.sin(2 * np.pi * t - ph); dv = VD * 2e-6 * 10e3; y = v - dv * np.sign(i); print('dead time: dV', dv, 'reference peak', v.max(), 'fundamental of the error', 4 / np.pi * dv)
    a.plot(t * 200, v, color=GREY, lw=2, ls=(0, (6, 4))); a.plot(t * 200, y, color=BLUE); a.plot(t * 200, -dv * np.sign(i), color=PURPLE, lw=2); b.plot(t * 200, i, color=RED); b.axhline(0, color=INK, lw=1); a.axhline(0, color=INK, lw=1)
    for q in (a, b): clean(q); q.set_xlim(0, 400)
    a.set_ylabel('Phase voltage (V)'); a.set_ylim(-40, 50); a.legend([a.lines[0], a.lines[1], a.lines[2]], ['reference, 5 Hz', 'real average', 'error'], loc='upper right', ncol=3, frameon=False, fontsize=15, handlelength=1.4, columnspacing=1.2); b.set_ylabel('$i_A$', color=RED); b.set_yticks([0]); b.set_xlabel('Time (ms)'); return f

@fig('EE462/B09_pwm_average')
def pwm_average():
    f, (a, b) = plt.subplots(2, 1, figsize=(7.6, 7), sharex=True, gridspec_kw=dict(hspace=.24)); m = .5; t = np.linspace(0, 2, 4000); tri = 1 - 4 * np.abs((t % 1) - .5) ; tri = -tri
    g = m > tri
    for q in (a, b): bare(q)
    a.plot(t, tri, color=GREY, lw=2.2); a.plot([0, 2], [m, m], color=RED); b.plot(t, g, color=BLUE); b.plot([0, 2], [.75, .75], color=ORANGE, lw=2.6, ls=(0, (6, 4)))
    axis(a, '', '$t$', x=(0, 2), y=(-1, 1)); axis(b, '', '$t$', x=(0, 2), y=(0, 1), color=BLUE); b.text(.04, 1.1, '$v_{AN}$', color=BLUE, va='center'); ymark(a, 1, r'$\hat{V}_{cr}$', color=GREY); ymark(a, -1, r'$-\hat{V}_{cr}$', color=GREY); ymark(a, m, '$v_m$', color=RED); ymark(b, 1, '$V_d$', color=BLUE)
    e = np.where(np.diff(g.astype(int)))[0]
    for j in e: [q.plot([t[j]] * 2, [-1 if q is a else 0, m if q is a else 1], color=GREY, lw=1.1, ls=(0, (4, 4)), zorder=0) for q in (a, b)]
    shade(b, t, g, color=BLUE, alpha=.13); x0, x1 = t[e[0]], t[e[1]]; dim(b, x0, x1, .3, '$d\\,T_s$'); b.text(2.03, .75, 'average', color=ORANGE, va='center'); b.set_xlim(b.get_xlim()[0], 2.3); dim(b, x0, x0 + 1, -.17, '$T_s$', above=False); b.set_ylim(-.4, 1.16); return f

@fig('EE462/B09_challenges')
def challenges():
    f, ax = cv((-.6, 22.6), (-4.6, 5.0), .62)
    bx(ax, 2.2, 1.6, 3.6, 3.2, 'Inverter'); 
    for y, c in zip((2.3, 1.6, .9), PHASE): W(ax, (4, y), (11.2, y), color=c, lw=3)
    ax.add_patch(Rectangle((5.6, .35), 4, 2.5, fc='#f4f4f4', ec=GREY, lw=1.6, zorder=1)); T(ax, 7.6, 3.3, 'Cable', GREY)
    cylinder(ax, 11.6, 16.2, 1.6, 1.9, squash=.28); T(ax, 13.6, 1.6, 'Motor'); cylinder(ax, 16.4, 18.9, 1.6, .3, z=3); bx(ax, 20.4, 1.6, 2.6, 2.6, 'Load')
    for k in np.linspace(12.1, 15.4, 8): ax.plot([k, k], [3.5, 3.72], color=INK, lw=1.4)
    I = [(2.2, 0, 'Fast edges\nhigh $dv/dt$', RED), (7.6, .35, 'Reflected waves\novervoltage', BLUE), (11.9, -.2, 'Insulation\nstress', RED), (15.1, -.3, 'Extra losses\nweak cooling', ORANGE), (18.0, 1.3, 'Bearing\ncurrents', PURPLE), (20.9, .3, 'Torque\npulsation', GREEN)]
    for j, (x, y, s, c) in enumerate(I):
        yy = -2.1 if j % 2 == 0 else -3.9; W(ax, (x, y), (x, yy + .75), color=c, lw=1.5); T(ax, x, yy, s, c, linespacing=1.05, fs=18)
    T(ax, 13.6, 4.5, 'Noise', GREY, fs=18); return f

@fig('EE462/B09_thermal_derating')
def thermal():
    """steady heat balance: 65 % of the rated losses are copper losses (T^2), the rest iron and friction (f^1.5); cooling 20 % still air + 80 % n^0.8"""
    x = np.linspace(0, 2, 600); own = .2 + .8 * x ** .8; core = .35 * np.minimum(x, 1) ** 1.5; self_ = np.sqrt(np.maximum((own - core) / .65, 0)); ext = np.sqrt((1 - core) / .65); rated = np.where(x < 1, 1, 1 / np.maximum(x, .01)); s_ = np.minimum(self_, rated)
    f, a = plot(8.8, 6.3, 'Frequency (Hz)', 'Permissible continuous torque (%)'); h = 50 * x; a.plot(h, 100 * rated, color=GREEN, lw=2.6); a.plot(h, 100 * s_, color=RED, lw=3); a.fill_between(h, 100 * s_, 100 * rated, color=RED, alpha=.12, lw=0); a.plot(h[x <= 1], 100 * x[x <= 1] ** 2, color=BLUE, lw=2.2, ls=(0, (6, 4))); a.set_xlim(0, 100); a.set_ylim(0, 118)
    a.text(27, 104, 'with external fan', color=GREEN, ha='center'); a.text(12, 66, 'own fan', color=RED); a.text(31, 24, 'pump or fan load', color=BLUE); a.text(80, 77, 'field weakening', ha='center'); print('derating own fan', [(q, round(float(np.interp(q / 50, x, s_)), 2)) for q in (0, 5, 10, 25, 40, 50)]); return f

def _ihd(kind, X=.2):
    if kind == 'six': h = [(k, 1 / k) for k in range(5, 200, 2) if k % 3]
    else:
        t, l, c = cm_legs(kind, .8, 400000); F = np.abs(np.fft.rfft(l[0] - l[1])); h = [(k, F[k] / F[1]) for k in range(2, 12 * kind)]
    return [(k, v / k / X) for k, v in h if v > 2e-3]

@fig('EE462/B09_harmonic_losses')
def harmonic_losses():
    f = plt.figure(figsize=(9, 7.6)); ax = f.add_axes([.06, .56, .9, .44]); ax.set_xlim(-2, 10.4); ax.set_ylim(-1, 4.3); ax.set_aspect('equal'); ax.axis('off')
    el(ax, (0, 0), (0, 3), 'V'); T(ax, -.95, 1.5, '$V_k$', BLUE); el(ax, (0, 3), (4, 3), 'R', color=RED); el(ax, (4, 3), (8, 3), 'L'); W(ax, (8, 3), (8, 0), (0, 0)); T(ax, 2, 3.75, "$R_s + R_r'$", RED); T(ax, 6, 3.75, r'$k\,\omega_1 (L_{ls} + L_{lr}\!\!^{\prime})$'); on(ax, 7.5, 3, (1, 0), '$I_k$', off=(1.05, .1)); T(ax, 4, 1.3, 'order $k$: slip $\\approx 1$', GREY)
    a = f.add_axes([.12, .1, .84, .4]); w = _ihd('six'); p = _ihd(21); clean(a); print('current THD six-step', np.sqrt(sum(i * i for _, i in w)), 'mf 21', np.sqrt(sum(i * i for _, i in p)), 'mf 99', np.sqrt(sum(i * i for _, i in _ihd(99))), [round(i, 4) for _, i in w[:4]])
    a.bar([k for k, _ in w if k < 50], [100 * i for k, i in w if k < 50], width=.75, color=RED); a.bar([k for k, _ in p if k < 50], [100 * i for k, i in p if k < 50], width=.75, color=BLUE); a.set_xlim(2, 47); a.set_xticks([5, 7, 11, 13, 19, 23, 41, 43]); a.set_xlabel('Harmonic order $k$'); a.set_ylabel('$I_k$ (% of $I_1$)')
    a.text(8.3, 13.5, 'square wave', color=RED); a.text(31, 6.5, 'PWM, $m_f = 21$', color=BLUE, ha='center'); return f

MU, SG = 4e-7 * np.pi, 25e6
delta = lambda f: 1 / np.sqrt(np.pi * f * MU * SG)
def kr(f, h=.02): x = h / delta(f); return x * (np.sinh(2 * x) + np.sin(2 * x)) / (np.cosh(2 * x) - np.cos(2 * x))
@fig('EE462/B09_rotor_bar')
def rotor_bar():
    f = plt.figure(figsize=(9, 6.6)); h = 20.
    from matplotlib.colors import LinearSegmentedColormap
    cm = LinearSegmentedColormap.from_list('r', ['#ffffff', '#f3b3bf', RED, '#7d061b'])
    for x0, fr, s in ((.02, 1.5, 'slip frequency\n1.5 Hz'), (.24, 300, '5th and 7th\n300 Hz')):
        a = f.add_axes([x0, .06, .2, .8]); a.set_xlim(-5, 5); a.set_ylim(-3, 26); a.axis('off'); a.add_patch(Rectangle((-4.6, -2.5), 9.2, 25.2, fc=STEEL, ec=INK, lw=1.5)); a.add_patch(Rectangle((-.6, h), 1.2, 2.8, fc='white', ec='none')); y = np.linspace(0, h, 300) / 1000; J = np.abs(np.cosh((1 + 1j) * y / delta(fr))); J /= np.sqrt(np.mean(J ** 2)) * 2.6
        a.imshow(J[::-1, None], extent=(-2.2, 2.2, 0, h), cmap=cm, vmin=0, vmax=1, aspect='auto', zorder=3); a.add_patch(Rectangle((-2.2, 0), 4.4, h, fc='none', ec=INK, lw=1.8, zorder=4)); a.set_title(s, fontsize=17, color=RED if fr > 5 else INK); print('skin', fr, delta(fr) * 1000, kr(fr))
    a = f.add_axes([.58, .13, .4, .73]); q = np.logspace(0, 4, 300); a.semilogx(q, kr(q), color=RED); clean(a); a.set_xlabel('Rotor frequency (Hz)'); a.set_title('$R_{ac}\\,/\\,R_{dc}$', fontsize=19); a.set_ylim(0, 22); a.set_xlim(1, 1e4); a.set_yticks([0, 5, 10, 15, 20]); a.set_xticks([1, 10, 100, 1000, 1e4], ['1', '10', '100', '1k', '10k'])
    for v, o in ((300, (-52, 14)), (5000, (-48, 8))): a.plot(v, kr(v), 'o', color=RED, ms=9); a.annotate(f'{kr(v):.1f}×' if v < 1000 else f'{kr(v):.0f}×', (v, kr(v)), o, textcoords='offset points', color=RED); print('kr', v, kr(v))
    return f

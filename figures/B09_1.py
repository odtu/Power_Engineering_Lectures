from B09_lib import *
n = np.linspace(0, 1499.9, 1500); S = 1 - n / NS

@fig('EE462/B09_three_handles')
def handles():
    """what voltage, rotor resistance and frequency do to the torque-speed curve"""
    f, ax = plt.subplots(1, 3, figsize=(14.5, 5.2), gridspec_kw=dict(wspace=.12)); TR = 35
    sets = [('Voltage $V$', [(torque(S, V1 * u), n, c) for u, c in ((1, BLUE), (.8, '#5f86c4'), (.6, '#a3bbdf'))]),
            ('Rotor resistance $r_2$', [(torque(S, r2=R2 * u), n, c) for u, c in ((1, BLUE), (3, '#5f86c4'), (6, '#a3bbdf'))]),
            ('Frequency $f$ (with $V/f$ constant)', [(torque(S, V1 * k, k), n * k, c) for k, c in ((1, BLUE), (.7, '#5f86c4'), (.4, '#a3bbdf'))])]
    for a, (name, cs) in zip(ax, sets):
        bare(a); a.set_xlim(0, 1560); a.set_ylim(0, 140)
        for T_, m, c in cs: a.plot(m, T_, color=c); j = np.where((T_[:-1] > TR) & (T_[1:] <= TR))[0][-1]; a.plot(m[j], TR, 'o', color=RED, ms=9, zorder=5)
        a.plot([0, 1520], [TR, TR], color=RED, lw=1.6, ls=DASH); axis(a, '$T$', '$n$', x=(0, 1530), y=(0, 135)); a.set_title(name, fontsize=20, fontweight='bold', pad=10)
        a.annotate('$n_s$', (1500, 0), (0, -6), textcoords='offset points', ha='center', va='top')
    ax[1].text(60, TR - 14, 'load torque', color=RED); ax[0].text(1010, 121, '100 %', color=BLUE, ha='right'); ax[0].text(1100, 83, '80 %', color='#5f86c4', ha='right'); ax[0].text(1130, 50, '60 %', color='#7f9dcb', ha='right')
    ax[1].text(1200, 126, '1×', color=BLUE, ha='center'); ax[1].text(540, 126, '3×', color='#5f86c4', ha='center'); ax[1].text(150, 126, '6×', color='#7f9dcb', ha='center')
    ax[2].text(1330, 128, '50 Hz', color=BLUE, ha='right'); ax[2].text(840, 122, '35 Hz', color='#5f86c4', ha='right'); ax[2].text(355, 108, '20 Hz', color='#7f9dcb', ha='right')
    return f

@fig('EE462/B09_voltage_control')
def voltage_control():
    """voltage control with a constant torque and with a fan; fan curve through the rated point"""
    f, a = plt.subplots(figsize=(8.6, 6.4)); bare(a); r2 = R2 * 4; TR = 45; cols = (BLUE, '#5f86c4', '#a3bbdf')
    fan = lambda m: TR * (m / 1330.) ** 2; pts = []
    for u, c in zip((1, .7, .5), cols):
        T_ = torque(S, V1 * u, r2=r2); a.plot(n, T_, color=c); j = np.where((T_[:-1] > fan(n[:-1])) & (T_[1:] <= fan(n[1:])))[0][-1]; a.plot(n[j], T_[j], 'o', color=GREEN, ms=10, zorder=6); q = np.where((T_[:-1] > TR) & (T_[1:] <= TR))[0]; pts.append((u, round(n[j]), T_.max(), round(n[q[-1]]) if len(q) else None))
        if len(q): a.plot(n[q[-1]], TR, 'o', color=RED, ms=10, zorder=6)
        i = 420; a.annotate(f'{int(100 * u)} % V', (n[i], T_[i]), (0, 11), textcoords='offset points', color=c if u == 1 else '#48699f', ha='center')
    a.plot(n, fan(n), color=GREEN, lw=2.2); a.plot([0, 1500], [TR, TR], color=RED, lw=1.8); print('voltage control (V, fan n, Tmax, const n)', pts)
    axis(a, '$T$', '$n$', x=(0, 1530), y=(0, 125)); a.text(20, TR + 2.5, 'constant torque', color=RED); a.text(330, 6.5, 'fan', color=GREEN); a.annotate('$n_s$', (1500, 0), (0, -6), textcoords='offset points', ha='center', va='top'); return f

@fig('EE462/B09_thevenin')
def thevenin():
    f, ax = cv((-1.6, 11.2), (-1.2, 5.2), .66)
    el(ax, (0, 0), (0, 4), 'V'); T(ax, -.95, 2, '$V_{th}$', BLUE); el(ax, (0, 4), (2.6, 4), 'R'); el(ax, (2.6, 4), (5.2, 4), 'L'); el(ax, (5.2, 4), (8.2, 4), 'L'); W(ax, (8.2, 4), (9, 4), (9, 3.4)); el(ax, (9, 3.6), (9, .4), 'R', color=RED); W(ax, (9, .5), (9, 0), (0, 0))
    T(ax, 1.3, 4.75, '$R_{th}$'); T(ax, 3.9, 4.75, '$X_{th}$'); T(ax, 6.7, 4.75, "$X_2'$"); T(ax, 9.95, 2, r"$\dfrac{r_2'}{s}$", RED, fs=20); on(ax, 7.95, 4, (1, 0), "$I_2'$", off=(.1, .62)); T(ax, 4.6, 2, r"$P_{ag} = 3\,I_2'^{\,2}\,\dfrac{r_2'}{s}$", ORANGE, fs=20)
    T(ax, 4.6, .75, r'$T_e = P_{ag}\,/\,\omega_s$', fs=19); return f

@fig('EE462/B09_linear_full')
def lin_full():
    f, a = plot(8.6, 6.2, 'Slip $s$', 'Torque (Nm)'); s = np.linspace(1e-4, 1, 3000); T_ = torque(s); vt, _ = thev(); lin = 3 * vt ** 2 * s / R2 / (2 * np.pi * 25)
    a.axvspan(0, .05, color=GREEN, alpha=.16, lw=0); a.plot(s, T_, color=BLUE); m = lin < 150; a.plot(s[m], lin[m], color=RED, lw=2.2, ls=(0, (6, 4))); a.set_xlim(1, 0); a.set_ylim(0, 150); a.set_xticks([1, .8, .6, .4, .2, 0])
    a.text(.66, 97, 'accurate expression', color=BLUE, ha='center'); lead(a, 'normal\noperation\n$s < 0.05$', (.045, 18), (.27, 25), GREEN); lead(a, 'linear', (.087, 138), (.25, 141), RED); print('Tmax', T_.max(), 's', s[T_.argmax()], 'Trated .033', torque(.0333)); return f

@fig('EE462/B09_linear_zoom')
def lin_zoom():
    f, a = plot(8.6, 6.2, 'Slip $s$ (%)', 'Torque (Nm)'); s = np.linspace(1e-5, .1, 2000); T_ = torque(s); vt, _ = thev(); lin = 3 * vt ** 2 * s / R2 / (2 * np.pi * 25)
    a.axvspan(0, 5, color=GREEN, alpha=.12, lw=0); a.plot(100 * s, T_, color=BLUE); a.plot(100 * s, lin, color=RED, lw=2.2, ls=(0, (6, 4))); a.set_xlim(10, 0); a.set_ylim(0, 145)
    for x in (.01, .03, .05): e = 100 * (3 * vt ** 2 * x / R2 / (2 * np.pi * 25) / torque(x) - 1); print('error', x, e, torque(x)); a.plot(100 * x, torque(x), 'o', color=BLUE, ms=8); a.annotate(f'+{e:.0f} %', (100 * x, 3 * vt ** 2 * x / R2 / (2 * np.pi * 25)), (10, 6), textcoords='offset points', color=RED)
    a.text(7.2, 112, r'$T_e \approx k\,s$', color=RED, ha='right' if 0 else 'left', va='bottom'); a.text(8.4, 74, 'accurate', color=BLUE, ha='center', va='top'); return f

# magnetising curve of a core with its knee at rated flux: i(phi) = a phi + b phi^9, i = 1 at phi = 1
mag = lambda p: .55 * p + .45 * p ** 9
@fig('EE462/B09_saturation')
def saturation():
    f, (a, b) = plt.subplots(1, 2, figsize=(9.6, 5.6), gridspec_kw=dict(wspace=.3, width_ratios=[1, 1.05])); p = np.linspace(0, 1.42, 400)
    bare(a); a.plot(mag(p), p, color=INK); a.set_xlim(0, 12); axis(a, r'$\Phi$', '$i_m$', x=(0, 11.5), y=(0, 1.45))
    for q, c, s in ((1, BLUE, '$V$, 50 Hz'), (1.4, RED, '$V$, 36 Hz')): a.plot([0, mag(q), mag(q)], [q, q, 0], color=c, lw=1.5, ls=DASH); a.plot(mag(q), q, 'o', color=c, ms=9); ymark(a, q, f'{q:g}', color=c)
    a.text(2.0, .93, 'rated flux', color=BLUE, va='center'); a.text(4.3, 1.13, 'saturated', color=RED, va='center')
    bare(b); t = np.linspace(0, 2, 1500)
    for q, k, c in ((1, 1, BLUE), (1.4, 1 / 1.4, RED)): u = q * np.sin(2 * np.pi * t * k); b.plot(t, np.sign(u) * mag(np.abs(u)), color=c); print('im peak', q, mag(q))
    axis(b, '$i_m$', '$t$', x=(0, 2), y=(-10.5, 10.5)); lead(b, 'constant $V$,\nreduced $f$', (.40, 7.6), (.95, 8.6), RED); lead(b, 'rated', (.25, 1.0), (.95, 3.2), BLUE); return f

@fig('EE462/B09_volt_seconds')
def volt_seconds():
    f, ax = plt.subplots(3, 1, figsize=(8.2, 7.2), sharex=True, gridspec_kw=dict(hspace=.3)); t = np.linspace(0, 40, 2000)
    for a, (V, h, c, s) in zip(ax, ((1, 50, BLUE, '$V$, 50 Hz: rated flux'), (1, 25, RED, '$V$, 25 Hz: twice the area, twice the flux'), (.5, 25, GREEN, '$V/2$, 25 Hz: same area, same flux'))):
        bare(a); v = V * np.sin(2 * np.pi * h * t / 1000); a.plot(t, v, color=c); m = t <= 500 / h; shade(a, t[m], v[m], color=c, alpha=.25); axis(a, '$e$', '$t$', x=(0, 40), y=(-1, 1)); a.text(41, 1.12, s, color=c, ha='right', va='center')
    return f

@fig('EE462/B09_example_solution')
def ex_sol():
    f, a = plot(9, 6.2, 'Speed (rpm)', 'Torque (Nm)'); Tr = 7460 / (1746 * np.pi / 30); m = np.linspace(1000, 1900, 500); fan = Tr * (m / 1746) ** 2
    for ns, c in ((1800, BLUE), (1350, PURPLE)): a.plot([ns, ns - 70], [0, Tr * 70 / 54], color=c); a.annotate(f'{ns}', (ns, 0), (0, 8), textcoords='offset points', ha='left', color=c)
    k = Tr / 1746 ** 2; n2 = (-1 / 54 + np.sqrt((1 / 54) ** 2 + 4 / 1746 ** 2 * 1350 / 54)) / (2 / 1746 ** 2); print('example', Tr, n2, k * n2 ** 2, k * n2 ** 2 * n2 * np.pi / 30)
    a.plot(m, fan, color=GREEN, lw=2.2); a.plot([1746, n2], [Tr, k * n2 ** 2], 'o', color=RED, ms=10, zorder=5); a.set_xlim(1050, 1860); a.set_ylim(0, 56); lead(a, '1746 rpm\n40.8 Nm', (1746, Tr), (1640, 48), RED); lead(a, f'{n2:.0f} rpm\n{k * n2 ** 2:.1f} Nm', (n2, k * n2 ** 2), (1420, 33), RED)
    a.text(1085, 21.5, r'load $\propto n^2$', color=GREEN); a.text(1758, 24, '60 Hz', color=BLUE, ha='right'); a.text(1300, 8, '45 Hz', color=PURPLE, ha='right'); return f

@fig('EE462/B09_weakening_limits')
def weakening():
    f, a = plot(9, 6.4, 'Frequency / rated frequency', 'Torque / rated torque'); x = np.linspace(.02, 4, 800); tm = np.where(x < 1, 2.5, 2.5 / x ** 2); tr = np.where(x < 1, 1, 1 / x); lim = np.minimum(tr, tm)
    a.plot(x, tm, color=BLUE); a.plot(x[x < 2.6], tr[x < 2.6], color=INK, lw=1.6, ls=DASH); a.plot(x, lim, color=RED, lw=3.4); a.fill_between(x, 0, lim, color=RED, alpha=.08, lw=0); a.set_xlim(0, 4); a.set_ylim(0, 2.9)
    for q in (1, 2.5): a.axvline(q, color=GREY, lw=1.2, ls=DASH)
    a.text(1.62, 1.55, r'$T_{max} \propto 1/f^2$', color=BLUE); a.text(1.18, .42, r'$T \propto 1/f$', color=RED); a.text(.5, .5, 'constant\ntorque', ha='center', va='center'); a.text(1.75, .18, 'constant power', ha='center', va='center'); a.text(3.25, .62, 'pull-out\nlimit', ha='center', va='center'); a.text(.5, 1.06, 'rated current', color=RED, ha='center'); return f

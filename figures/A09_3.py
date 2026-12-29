from A09_lib import *
P = np.pi
def pwm(ma, mf, level=2, n=120000):
    t = (np.arange(n) + .5) / n * 2 * P; c = 2 / P * np.arcsin(np.cos(mf * t)); m = [ma * np.sin(t - P / 6 - 2 * P / 3 * k) for k in range(3)]
    return t, [(q > c) * 1. for q in m] if level == 2 else [((q > (c + 1) / 2) * 1. + (q > (c - 1) / 2) * 1.) / 2 for q in m]
def spec(v): return 2 * np.abs(np.fft.rfft(v)) / len(v) / 2 ** .5
def kloss(s, sm): return 2 / (s / sm + sm / s)

@fig('EE462/A09_ac_controller')
def ac_ctrl():
    f, ax = cv((-2.7, 12.4), (-4.6, 5.3), .66); T(ax, -1.7, 2.4, '3-phase\nac supply'); Y = (4.2, 2.4, .6); y0 = (3.2, 2.4, 1.6)
    ax.add_patch(Circle((9.5, 2.4), 2.1, fc='white', ec=INK, lw=2.2, zorder=1)); T(ax, 9.5, 4.95, 'Induction motor'); W(ax, (10.7, 3.2), (10.7, 1.6)); dot(ax, (10.7, 2.4)); T(ax, 11.05, 2.75, '$N$')
    for k, y in enumerate(Y):
        c = PHASE[k]; term(ax, (0, y)); W(ax, (0, y), (1, y)); W(ax, (1, y - .5), (1, y + .5)); W(ax, (3.9, y - .5), (3.9, y + .5)); el(ax, (1, y + .5), (3.9, y + .5), 'SCR', s=.8, gate=1); el(ax, (3.9, y - .5), (1, y - .5), 'SCR', s=.8, gate=1); dot(ax, (1, y), (3.9, y))
        T(ax, 1.5, y + .77, f'$T_{2 * k + 1}$', fs=15); T(ax, 3.3, y - .77, f'$T_{2 * k + 2}$', fs=15); W(ax, (3.9, y), (5.2, y), (6.4, y0[k]), color=c); dot(ax, (6.4, y0[k]), color=c); T(ax, 6.3, y0[k] + .33, 'RYB'[k], c); W(ax, (6.4, y0[k]), (8.2, y0[k]), color=c); el(ax, (8.2, y0[k]), (10.7, y0[k]), 'L', color=c)
    bx(ax, 3.4, -3, 4.6, 1.5, 'Gate triggering\nprocessor'); ax.add_patch(Polygon([(2.95, -2.25), (2.95, -1.35), (2.6, -1.35), (3.4, -.65), (4.2, -1.35), (3.85, -1.35), (3.85, -2.25)], fc=SOFT, ec=INK, lw=1.8)); T(ax, 4.45, -1.4, 'Triggering pulses', ha='left')
    for y in (-2.65, -3.35): W(ax, (-.2, y), (1.1, y), head=True)
    W(ax, (7, -2.65), (5.7, -2.65), head=True); W(ax, (7, -3.35), (5.7, -3.35), head=True); T(ax, -.35, -3, 'External\ninput', ha='right'); T(ax, 7.15, -2.65, 'Control setting', ha='left'); T(ax, 7.15, -3.35, 'Limit setting', ha='left'); return f

@fig('EE462/A09_vf_source')
def vf_source():
    f, ax = cv((-3.4, 14.6), (-5.9, 3), .62)
    for y in (-.4, 0, .4): W(ax, (-1.2, y), (0, y)); W(ax, (9.1, y), (11.3, y), color=PHASE[int(1 - y / .4)] if y else ORANGE)
    T(ax, -1.75, 1.3, '3-phase mains\n$V$, $f$ fixed', BLUE); bx(ax, 1.2, 0, 2.4, 2.6); el(ax, (1.2, -1), (1.2, 1), 'D', s=1.2); T(ax, 1.2, 2.1, 'Rectifier'); bx(ax, 7.9, 0, 2.4, 2.6); T(ax, 7.9, 2.1, 'Inverter'); T(ax, 4.6, 2.1, 'dc link')
    W(ax, (7.7, -1), (7.7, -.4), z=4); W(ax, (7.7, 1), (7.7, .4), z=4); W(ax, (7.7, .4), (7.25, -.3), z=4, head=True); W(ax, (7.7, .85), (8.5, .85), (8.5, .7), z=4); W(ax, (7.7, -.85), (8.5, -.85), (8.5, -.7), z=4); el(ax, (8.5, -.75), (8.5, .75), 'D', s=.85); dot(ax, (7.7, .85), (7.7, -.85))
    for y in (1, -1): W(ax, (2.4, y), (6.7, y)); dot(ax, (4.6, y))
    el(ax, (4.6, 1), (4.6, -1), 'C', s=1.1); T(ax, 5.55, 0, '$V_d$', BLUE); T(ax, 5.55, .6, '+', BLUE); T(ax, 5.55, -.6, '\u2212', BLUE); motor(ax, 12.4, 0, 1.15); T(ax, 10.2, 1.05, 'variable\n$V$, $f$', BLUE)
    t = np.linspace(0, 1, 600)
    for x0, w, a, n, s in ((-1.2, 4.6, 1, 2, 'mains'), (4.2, 4.6, .95, 2, 'full speed: $V$, $f$'), (9.6, 4.6, .475, 1, 'half speed: $V/2$, $f/2$')):
        W(ax, (x0, -3.7), (x0 + w, -3.7), lw=1.4, head=True); W(ax, (x0, -4.9), (x0, -2.4), lw=1.4, head=True); T(ax, x0 + w / 2, -5.4, s)
        ax.plot(x0 + t * w * .93, -3.7 + a * np.sin(2 * P * n * t), color=BLUE, lw=2.4)
    return f

@fig('EE462/A09_constant_flux')
def cflux():
    f, ax = waves(1, w=9, h=5.4); sm = .16
    for w in (.16, .41, .56, .72, .87, 1): n = np.linspace(0, w, 400); ax.plot(n, kloss(np.maximum(w - n, 1e-9), sm), color=BLUE, lw=2.4)
    ax.plot([0, .85], [1, 1], color=GREY, lw=1.2, ls=(0, (4, 4))); axis(ax, 'Torque, $M_d$', '', x=(0, 1.08), y=(0, 1.02)); ymark(ax, 1, '$M_{d-max}$'); ticks(ax, {0: '0', 1: '1'}); ax.text(.55, -.09, 'Stator frequency, $\\omega_s$ (p.u.)', ha='center', va='top'); return f

@fig('EE462/A09_vf_pattern')
def vfp():
    f, ax = cv((-1.3, 11.4), (-1.1, 6.6), .66); W(ax, (0, 0), (10.8, 0), head=True, lw=1.6); W(ax, (0, 0), (0, 6.3), head=True, lw=1.6); T(ax, -.75, 4.2, 'Voltage (V)', BLUE, fs=FS).set_rotation(90); T(ax, -.75, 1.4, 'Torque (T)', RED).set_rotation(90); T(ax, 10.6, -.5, 'Frequency (F)', ha='right')
    x = np.linspace(5, 9.8, 100); ax.plot([.3, 5], [5, 5], color=RED, lw=3); ax.plot(x, 25 / x, color=RED, lw=3); ax.plot([.3, 5, 9.8], [.2, 3.3, 3.3], color=BLUE, lw=3, ls=(0, (6, 3))); guide(ax, 5, 0, 5); T(ax, 5, -.5, '$f_{rated}$')
    T(ax, 2.6, 5.5, 'Constant torque', RED); note(ax, 'Decreasing torque\n(constant output)', (6.3, 25 / 6.3), (7.9, 5.3), RED); T(ax, 6.6, 2.65, 'Constant voltage', BLUE); T(ax, .45, 3.35, 'Voltage proportional\nto frequency', BLUE, ha='left'); return f

@fig('EE462/A09_harmonics')
def harm():
    f, ax = plt.subplots(2, 2, figsize=(13, 7), gridspec_kw=dict(width_ratios=[1.15, 1], hspace=.5, wspace=.16))
    for r, L in enumerate((2, 3)):
        t, s = pwm(.9, 21, L); v = s[0] - s[1]; F = spec(v); a, b = ax[r]; h = (np.mean(v ** 2) - F[1] ** 2) ** .5 / F[1]
        a.spines[:].set_visible(False); a.set_xticks([]); a.set_yticks([]); a.plot(t, v, color=INK, lw=1.8, solid_joinstyle='miter'); a.plot(t, F[1] * 2 ** .5 * np.sin(t), color=RED); axis(a, '$v_{AB}$', x=(0, 2 * P), y=(-1.05, 1.35)); ymark(a, 1, '$V_d$'); ymark(a, -1, '$-V_d$'); a.text(3.6, 1.0, ('Two', 'Three')[r] + '-level inverter', ha='left', va='center')
        if L == 3: ymark(a, .5, '$V_d/2$')
        n = np.arange(91); m = F[:91] > .008; b.vlines(n[m], 0, F[:91][m], color=BLUE, lw=4); b.vlines([1], 0, F[1], color=RED, lw=4.5); b.spines[['top', 'right']].set_visible(False); b.set_ylim(0, .62); b.set_xlim(-1, 91); b.set_xticks([1, 21, 42, 63, 84]); b.set_xticklabels(['1', '$m_f$', '$2m_f$', '$3m_f$', '$4m_f$']); b.set_yticks([0, .2, .4, .6]); b.set_yticklabels(['0', '0.2', '0.4', '0.6']); b.grid(axis='y', color=LIGHT, lw=1); b.set_axisbelow(True)
        b.set_title('$V_{ABn}/V_d$', loc='left', fontsize=FS, pad=6); b.text(90, .52, f'THD = {100 * h:.0f}%', ha='right'); b.text(3, .52, 'fundamental', color=RED); b.set_xlabel('harmonic order $n$')
    return f

@fig('EE462/A09_harmonic_torques')
def htorque():
    f, ax = waves(1, w=11.5, h=5.4); x = np.linspace(-6.2, 1, 3000); c = lambda s, sm: np.abs(s) / np.hypot(s, sm); k = 1 / c(8, 1.6)
    ax.plot(x, kloss(np.maximum(1 - x, 1e-9), .32) * 1.9 , color=RED); y = np.linspace(-5, 8, 4000); ax.plot(y, -.55 * kloss(np.maximum(5 + y, 1e-9), .55), color=GREEN); z = np.linspace(-6.2, 7, 4000); ax.plot(z, .55 * kloss(np.maximum(7 - z, 1e-9), .55), color=PURPLE)
    d = dict(ls=(0, (6, 4)), lw=2); ax.plot(x, 2.35 * c(1 - x, 2.2), color=RED, **d); ax.plot(y[y < 7.6], 1.05 * c(5 + y[y < 7.6], 2), color=GREEN, **d); ax.plot(z, .8 * c(7 - z, 2), color=PURPLE, **d)
    axis(ax, '', '', x=(-6.2, 8.1), y=(-.75, 2.3)); ax.text(-.12, 2.62, 'Torque and\ncurrent', ha='right', va='top'); ax.text(8.75, -.14, 'Rotor\nspeed, $\\omega_r$', ha='right', va='top')
    for q in range(-5, 8):
        if q in (-4, -2, 0): continue
        ax.plot([q, q], [-.04, .04], color=INK, lw=1.4)
        if q != 7: ax.text(q - (.05 if q == -5 else 0), -.07, ('\u2212' if q < 0 else '') + f'{abs(q)}' + r'$\omega_1$', ha='center' if q > -5 else 'right', va='top', fontsize=15)
    ax.text(7, -.07, r'7$\omega_1$', ha='center', va='top', fontsize=15); ax.text(1.0, 1.75, '$T_1$', color=RED, ha='left'); ax.text(-3.6, -.5, '$T_5$', color=GREEN); ax.text(6.85, .55, '$T_7$', color=PURPLE)
    ax.text(-5.6, 2.4, r'$I_{\omega 1}$', color=RED, ha='center'); ax.text(5.5, 1.12, r'$I_{\omega 5}$', color=GREEN, ha='center'); ax.text(3, .56, r'$I_{\omega 7}$', color=PURPLE, ha='center', va='center'); note(ax, 'Rotor operating\nspeed', (.97, -.02), (1.9, -.62)); return f

@fig('EE462/A09_crawling')
def crawl():
    f, ax = waves(1, w=11, h=6); x = np.linspace(0, 1, 4000); e = 1e-9; S = lambda s: np.where(np.abs(s) < e, e, s); T1 = 2.5 * kloss(S(1 - x), .2); T7 = .9 * kloss(S(1 - 7 * x), .25); T5 = -.45 * kloss(1 + 5 * x, .25); Tt = T1 + T5 + T7
    ax.plot(x, T1, color=BLUE, lw=2, ls=(0, (6, 4))); ax.plot(x, T5, color=GREEN, lw=2); ax.plot(x, T7, color=PURPLE, lw=2); ax.plot(x, Tt, color=RED, lw=3.4); ax.plot([0, 1.02], [.75, .75], color=INK, lw=1.8)
    i = np.where(np.diff(np.sign(Tt - .75)))[0]; axis(ax, 'Torque', '', x=(0, 1.04), y=(-1, 2.6)); [ax.plot(x[k], .75, 'o', color=RED if n != 1 else 'white', mec=RED, mew=2, ms=9, zorder=5) for n, k in enumerate(i)]
    ticks(ax, {1: '$n_s$'}); ax.annotate('$n_s/7$', (1 / 7, 0), (1 / 7 + .012, -.06), ha='left', va='top'); guide(ax, 1 / 7, 0, 1); ax.text(1.125, .1, 'Speed', ha='right', va='bottom'); ax.text(.5, 1.05, 'total torque', color=RED, ha='left'); ax.text(.52, 1.0, 'fundamental $T_1$', color=BLUE, ha='left') if 0 else None
    note(ax, 'fundamental $T_1$', (.36, T1[1440]), (.27, 1.95), BLUE); ax.text(.3, -.93, '7th harmonic $T_7$', color=PURPLE, ha='left'); ax.text(.6, -.27, '5th harmonic $T_5$', color=GREEN, ha='left', va='top'); ax.text(.72, .7, 'load torque', ha='center', va='top'); note(ax, 'crawling', (x[i[0]], .77), (.215, 1.5), RED); note(ax, 'normal running', (x[i[-1]], .77), (.78, 1.35), RED); return f

@fig('EE462/A09_dunning_kruger')
def dk():
    from scipy.interpolate import PchipInterpolator
    TEAL = '#0f8a8a'; f, ax = cv((-1.6, 13), (-1.3, 6.3), .66); W(ax, (0, 0), (12.8, 0), head=True, color=TEAL, lw=2.6); W(ax, (0, 0), (0, 5.9), head=True, color=TEAL, lw=2.6)
    q = PchipInterpolator([.2, 1.2, 2.4, 4.4, 8.4, 12.3], [.3, 3.7, 5, .75, 2.7, 4.5]); x = np.linspace(.2, 12.3, 400); from scipy.ndimage import gaussian_filter1d; y = gaussian_filter1d(q(x), 7, mode='nearest'); ax.plot(x, y, color=TEAL, lw=5)
    for px, s, tx, ty in ((x[np.argmax(y)], 'peak of\n\u201cMt. Stupid\u201d', 4.7, 4.5), (4.4, 'valley of\ndespair', 5.4, 2.6), (8.4, 'slope of\nenlightenment', 10.2, 1.25), (11.2, 'plateau of\nsustainability', 9.2, 5.2)):
        k = np.interp(px, x, y); ax.plot(px, k, 'o', color='#a01818', ms=10, zorder=5); ax.annotate(s, (px, k), (tx, ty), color='#a01818', ha='center', va='center', bbox=dict(boxstyle='round,pad=.35', fc='white', ec='#a01818', lw=1.8), arrowprops=dict(arrowstyle='-', color='#a01818', lw=1.4))
    T(ax, 6.4, -.45, 'wisdom', TEAL); T(ax, .1, -.45, '\u201cknow-nothing\u201d', '#a01818', ha='left', fs=15); T(ax, 12.6, -.45, '\u201cguru\u201d', '#a01818', ha='right', fs=15); T(ax, -.45, 2.9, 'confidence', TEAL).set_rotation(90); T(ax, -.45, .4, '\u201clow\u201d', '#a01818', fs=15).set_rotation(90); T(ax, -.45, 5.4, '\u201chigh\u201d', '#a01818', fs=15).set_rotation(90); return f

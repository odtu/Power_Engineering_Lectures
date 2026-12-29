"""EE462/04: dc choppers, waveforms, ripple, discontinuous mode, braking, control"""
from B08_h import *
VS, LA = 100., 5e-3

def bare(a): a.spines[:].set_visible(False); a.set_xticks([]); a.set_yticks([])
@fig('EE462/B08_supplies')
def supplies():
    f, axs = plt.subplots(3, 1, figsize=(8, 7.6), gridspec_kw=dict(hspace=.55)); t = np.linspace(0, 40, 6000); w = 2 * np.pi * t / 20
    v1 = np.where((t * .1) % 1 < .6, 1, 0); al = np.pi / 4; q = (w - al) % np.pi + al; v2 = np.sin(q); q = (w - al) % (np.pi / 3) + al; v3 = np.cos(q - np.pi / 6)
    for a, v, m, c in zip(axs, (v1, v2, v3), ('chopper: 1 kHz and more', 'thyristor bridge, 1 phase: 100 Hz', 'thyristor bridge, 3 phases: 300 Hz'), ('$V_s$', '', '')):
        bare(a); a.plot(t, v, color=BLUE, lw=2.2); a.plot([0, 40], [v.mean()] * 2, color=RED, lw=2, ls=DASH); axis(a, '$v_a$', '$t$', x=(0, 40), y=(min(v.min(), 0), 1), color=BLUE); a.set_title(m, fontsize=FS, loc='left', x=.06, y=1.0)
    axs[0].texts[-1]; tx(axs[0], 40.3, .6, 'average', RED, ha='left', fontsize=14); return f

@fig('EE462/B08_two_states')
def two_states():
    f, axs = plt.subplots(2, 1, figsize=(8, 7), gridspec_kw=dict(hspace=.12))
    for k, a in enumerate(axs):
        a.set_xlim(-1.3, 11.6); a.set_ylim(-.3, 5.6); a.set_aspect('equal'); a.axis('off'); G = '#c9c9c9'; on = k == 0; c1, c2 = (RED, G) if on else (G, RED); T, B = 4, .4
        src(a, 0, 2.2, .5, '', G if not on else INK); a.plot([-.0, -.0], [2.0, 2.4], alpha=0); tx(a, 0, 2.2, '+\n\u2212', INK if on else G, fontsize=14, zorder=6, linespacing=.8); tx(a, -.95, 2.2, '$V_s$', BLUE if on else G); wire(a, (0, 2.7), (0, T), (1, T), color=c1); wire(a, (0, 1.7), (0, B), (3.6, B), color=c1); a.plot([1, 2.2], [T, T], 'o', color=c1, ms=7)
        wire(a, (1, T), (2.2, T) if on else (2.05, T + .75), color=c1 if on else INK); wire(a, (2.2, T), (3.6, T), color=c1); wire(a, (3.6, B), (3.6, 1.8), color=c2); wire(a, (3.6, 2.6), (3.6, T), color=c2); a.add_patch(Polygon([(3.25, 1.85), (3.95, 1.85), (3.6, 2.5)], fc='white', ec=c2, lw=2.2)); a.plot([3.25, 3.95], [2.52, 2.52], color=c2, lw=2.4)
        wire(a, (3.6, T), (4.4, T), color=RED); res(a, (4.4, T), (6.2, T)); lc(a, (6.2, T), (8.2, T)); wire(a, (8.2, T), (9, T), (9, 2.85), color=RED); src(a, 9, 2.2, .65, 'M'); wire(a, (9, 1.55), (9, B), (3.6, B), color=RED); tx(a, 5.3, 4.65, '$R_a$'); tx(a, 7.2, 4.65, '$L_a$'); tx(a, 9.85, 2.2, '$E_a$', BLUE, ha='left'); vec(a, (4.6, 3.2), (6, 3.2), '$i_a$', RED, at=.5, off=(0, -15), lw=2); tx(a, 6.2, 1.5, ('$v_a=V_s$: current rises', '$v_a=0$: current falls')[k], RED); a.set_title(('Switch on', 'Switch off: freewheeling')[k], fontsize=FS, fontweight='bold', loc='left', y=.97)
    return f

@fig('EE462/B08_exp_linear')
def exp_linear():
    Ra, Ea, I1 = 1., 50., 8.; ta = LA / Ra; g = lambda t: I1 * np.exp(-t / ta) + (VS - Ea) / Ra * (1 - np.exp(-t / ta)); l = lambda t: I1 * (1 - t / ta) + (VS - Ea) / LA * t; f, (a, b) = plt.subplots(2, 1, figsize=(7.4, 7), gridspec_kw=dict(hspace=.4)); t = np.linspace(0, 4 * ta, 400); a.plot(t * 1e3, g(t), color=RED); m = l(t) < 56; a.plot(t[m] * 1e3, l(t)[m], color=BLUE, ls=DASH, lw=2); a.axhline(50, color=GREY, lw=1.3, ls=DASH); style(a, '', '$i_a$ (A)', RED); a.set_xlim(0, 20); a.set_ylim(0, 58); tx(a, 19.8, 37, '$(V_s-E_a)/R_a$ = 50 A', GREY, ha='right'); tx(a, 5.3, 20, '$\\tau_a$ = 5 ms', ha='left'); a.plot([5, 5], [0, g(ta)], color=GREY, lw=1.2, ls=DASH); tx(a, 6.4, 54, 'tangent', BLUE, ha='left', fontsize=15)
    t = np.linspace(0, .12e-3, 50); b.plot(t * 1e6, g(t), color=RED); b.plot(t * 1e6, l(t), color=BLUE, ls=DASH, lw=2); style(b, 'Time (µs)', '$i_a$ (A)', RED); b.set_xlim(0, 120); b.set_ylim(7.8, 9.3); tx(b, 80, 8.03, 'one on-time, 120 µs: a straight line', ha='left' if False else 'center'); print('err', l(.12e-3) - g(.12e-3), g(.12e-3)); return f

@fig('EE462/B08_freewheel')
def freewheel():
    Ra, Ea, I2 = 1., 50., 20.; ta = LA / Ra; t = np.linspace(0, 20e-3, 600); y = I2 * np.exp(-t / ta) - Ea / Ra * (1 - np.exp(-t / ta)); f, ax = plot(7.4, 6, 'Time (ms)', '$i_a$ (A)'); z = ta * np.log(1 + I2 * Ra / Ea); print('zero at', z); ax.plot(t * 1e3, y, color=RED, lw=1.8, ls=DASH); m = t <= z; ax.plot(np.r_[t[m], z, 20e-3] * 1e3, np.r_[y[m], 0, 0], color=RED, lw=3.4); ax.axhline(-50, color=GREY, lw=1.3, ls=DASH); ax.axhline(0, color=INK, lw=1.1); ax.set_xlim(0, 20); ax.set_ylim(-56, 26); tx(ax, .3, -46.5, '$-E_a/R_a$ = \u221250 A', GREY, ha='left'); note(ax, 'diode blocks at zero', (z * 1e3, 0), (8, 13)); tx(ax, .5, 21.8, '$I_2$', RED, ha='left'); tx(ax, 6.3, -17, 'without the diode effect', RED, ha='left', fontsize=15); return f

def ripple(d, fs, Ra=1.): T = 1 / fs; ta = LA / Ra; e = lambda x: np.exp(-x * T / ta); return VS / Ra * (1 - e(d) + e(1) - e(1 - d)) / (1 - e(1))
@fig('EE462/B08_ripple')
def ripple_fig():
    f, (a, b) = plt.subplots(2, 1, figsize=(7.4, 7.2), gridspec_kw=dict(hspace=.42)); x = np.linspace(0, 3, 1500); q = x % 1
    for d, c, y in ((.25, BLUE, 3), (.5, RED, 1.5), (.75, GREEN, 0)): r = 4 * d * (1 - d); a.plot(x * 200, y + r * np.where(q < d, q / d - .5, .5 - (q - d) / (1 - d)), color=c); tx(a, 612, y, f'$d={d}$\n{ripple(d, 5e3):.2f} A', c, ha='left', fontsize=15); print(d, ripple(d, 5e3), VS * d * (1 - d) / (LA * 5e3))
    style(a, 'Time (µs)', '$i_a$ (1 A per division)', grid=True); a.set_yticks(np.arange(-1, 5)); a.set_yticklabels([]); a.set_xlim(0, 600); a.yaxis.label.set_fontsize(15); d = np.linspace(0, 1, 200); b.plot(d, VS * d * (1 - d) / (LA * 5e3), color=INK); [b.plot(z, VS * z * (1 - z) / (LA * 5e3), 'o', color=c, ms=10, zorder=5) for z, c in ((.25, BLUE), (.5, RED), (.75, GREEN))]; b.plot(d, VS * d * (1 - d) / (LA * 1e4), color=GREY, ls=DASH); style(b, 'Duty cycle $d$', '$\\Delta I$ (A)'); b.set_xlim(0, 1); b.set_ylim(0, 1.2); tx(b, .77, .92, '5 kHz', ha='left'); tx(b, .5, .39, '10 kHz', GREY); return f

@fig('EE462/B08_dcm_waves')
def dcm_waves():
    Ea, d, fs = 60., .4, 1e3; x = np.linspace(0, 3, 6000); q = x % 1; pk = (VS - Ea) * d / fs / LA; tf = pk * LA / Ea * fs; i = np.where(q < d, pk * q / d, np.clip(pk * (1 - (q - d) / tf), 0, None)); v = np.where(q < d, VS, np.where(q < d + tf, 0, Ea)); print('pk', pk, 'end', d + tf, 'Iav', i[x < 1].mean(), 'Vav', v[x < 1].mean()); f, (a, b) = plt.subplots(2, 1, figsize=(7.6, 6.8), sharex=True, gridspec_kw=dict(hspace=.25)); a.plot(x, v, color=BLUE); a.axhline(d * VS, color=GREY, lw=1.6, ls=DASH); style(a, '', '$v_a$ (V)', BLUE); a.set_ylim(0, 115); [a.axvspan(k + d + tf, k + 1, color=PURPLE, alpha=.13, lw=0) or b.axvspan(k + d + tf, k + 1, color=PURPLE, alpha=.13, lw=0) for k in range(3)]; tx(a, .835, 69, '$E_a$', BLUE); tx(a, 1.2, 33, '$dV_s$', GREY, fontsize=15)
    b.plot(x, i, color=RED); style(b, 'Time (ms)', '$i_a$ (A)', RED); b.set_xlim(0, 3); b.set_ylim(0, 4.2); tx(b, 1.835, 2.4, 'no\ncurrent', PURPLE); return f

@fig('EE462/B08_dcm_speed')
def dcm_speed():
    fs = 1e3; I = np.linspace(1e-3, 6, 800); f, ax = plot(7.6, 6.2, 'Average armature current (A)', '$E_a/V_s$ (proportional to speed)')
    for d in (.2, .4, .6, .8): ic = VS * d * (1 - d) / (2 * LA * fs); y = np.where(I < ic, d ** 2 / (d ** 2 + 2 * LA * I * fs / VS), d); ax.plot(I, y, color=BLUE); ax.plot([0, 6], [d, d], color=GREY, lw=1.1, ls=DASH); tx(ax, 6.05, d, f'$d$ = {d}', ha='left', fontsize=15); print(d, ic, np.interp(.5, I, y))
    d = np.linspace(0, 1, 200); ax.plot(VS * d * (1 - d) / (2 * LA * fs) if True else 0, d, color=PURPLE, lw=2, ls=DASH); ax.fill_betweenx(d, 0, VS * d * (1 - d) / (2 * LA * fs), color=PURPLE, alpha=.1, lw=0); ax.set_xlim(0, 6); ax.set_ylim(0, 1.02); tx(ax, 1.3, .5, 'discontinuous', PURPLE, bbox=dict(fc='#f1eaf5', ec='none', pad=2)); tx(ax, 4.3, .5, 'continuous'); note(ax, 'boundary $\\Delta I/2$', (2.05, .29), (3.4, .1), PURPLE); return f

@fig('EE462/B08_average')
def average():
    f, ax = canvas(7.8, 5, (-1.9, 10.6), (-.6, 5.6)); T, B = 4, .4; src(ax, 0, 2.2, .6, ''); tx(ax, 0, 2.2, '+\n\u2212', fontsize=15, zorder=6, linespacing=.8); wire(ax, (0, 2.8), (0, T), (2, T)); wire(ax, (0, 1.6), (0, B), (7.6, B), (7.6, 1.5)); res(ax, (2, T), (5, T)); wire(ax, (5, T), (7.6, T), (7.6, 2.9)); src(ax, 7.6, 2.2, .7, 'M'); tx(ax, -1.2, 2.2, '$dV_s$\n60 V', BLUE); tx(ax, 3.5, 4.75, '$R_a$ = 1 Ω'); tx(ax, 8.55, 2.2, '$E_a$\n50 V', BLUE, ha='left'); vec(ax, (5.2, 3.45), (6.8, 3.45), '$I_{av}$ = 10 A', RED, at=.5, off=(-6, -17), lw=2); tx(ax, 3.4, 1.6, '$L_a$: no average voltage', GREY); return f

@fig('EE462/B08_regen')
def regen():
    E, d, I = 40., .6, 10.; fs = 1e3; x = np.linspace(0, 3, 6000); q = x % 1; r = E * d / fs / LA; i = -I + r * np.where(q < d, .5 - q / d, -.5 + (q - d) / (1 - d)); on = q < d; f, axs = plt.subplots(3, 1, figsize=(7.6, 7.4), sharex=True, gridspec_kw=dict(hspace=.25)); print('ripple', r, 'mean supply', np.where(on, 0, i).mean())
    axs[0].plot(x, np.where(on, 0, VS), color=BLUE); axs[0].plot([0, 3], [E, E], color=INK, ls=DASH, lw=1.6); style(axs[0], '', '$V_o$ (V)', BLUE); tx(axs[0], .3, 53, '$E$ = 40 V'); axs[1].plot(x, i, color=RED); style(axs[1], '', '$i_o$ (A)', RED); axs[1].set_ylim(-16, 2); axs[1].axhline(0, color=INK, lw=1.1); axs[2].plot(x, np.where(on, 0, i), color=ORANGE); axs[2].fill_between(x, 0, np.where(on, 0, i), color=ORANGE, alpha=.25, lw=0); axs[2].axhline(0, color=INK, lw=1.1); axs[2].set_ylim(-19.5, 2); style(axs[2], 'Time (ms)', 'supply (A)', '#a85a00'); axs[2].set_xlim(0, 3); tx(axs[2], .3, -9, 'chopper on', fontsize=15); tx(axs[2], 1.3, -9, 'energy back\nto $V_s$', '#a85a00', fontsize=15) if False else note(axs[2], 'energy back to $V_s$', (1.75, -5), (1.4, -17), '#a85a00'); return f

@fig('EE462/B08_dead_time')
def dead_time():
    x = np.linspace(0, 2, 4000); q = x % 1; d, td = .55, .07; f, axs = plt.subplots(4, 1, figsize=(7.8, 7.4), sharex=True, gridspec_kw=dict(hspace=.35)); g1 = (q > td) & (q < d); g4 = (q > d + td)
    for a, y, c, s in zip(axs, (g1, g4, g1, ~g4), (INK, INK, BLUE, BLUE), ('gate $T_1$', 'gate $T_4$', '$V_o$, $i_a>0$', '$V_o$, $i_a<0$')):
        bare(a); a.plot(x, y * 1., color=c, lw=2.6); a.plot([0, 2.02], [0, 0], color=INK, lw=1.1); a.set_ylim(-.12, 1.25); a.set_xlim(-.02, 2.05); tx(a, -.04, .5, s, c, ha='right'); [a.axvspan(k + z, k + z + td, color=PURPLE, alpha=.22, lw=0) for k in (0, 1) for z in (0, d)]
    for a in axs[2:]: a.plot(x, (q < d) * 1., color=GREY, lw=1.5, ls=DASH, zorder=1)
    tx(axs[2], .33, .5, 'pulse too short', RED, fontsize=13); tx(axs[3], .33, .5, 'pulse too long', RED, fontsize=13); tx(axs[0], .62, 1.42, 'dead time $t_d$', PURPLE, fontsize=15); return f

def spectrum(t, i): n = len(t); A = 2 * np.abs(np.fft.rfft((i - i.mean()) * np.hanning(n))) / n * 2; return np.fft.rfftfreq(n, t[1] - t[0]) / 1e3, A
@fig('EE462/B08_pwm_current')
def pwm_current():
    fs, E = 5e3, 40.; h = 1e-6; t = np.arange(0, .1, h); d = (E + 10 * .5) / VS / 2 + .5; q = (t * fs) % 1; on = np.abs(2 * q - 1) < d; i = np.zeros_like(t); x = 10.
    for k in range(len(t)): i[k] = x; x += h / LA * ((VS if on[k] else -VS) - E - .5 * x)
    return twoplot(t, i, 'Fixed frequency: 5 kHz and multiples', 10)
@fig('EE462/B08_hyst_current')
def hyst_current():
    h = 1e-6; t = np.arange(0, .1, h); i = np.zeros_like(t); x, s = 10., 1; E = 5 + 80 * t / .1
    for k in range(len(t)):
        i[k] = x; x += h / LA * (s * VS - E[k] - .5 * x); s = -1 if x > 10.5 else 1 if x < 9.5 else s
    return twoplot(t, i, 'The motor speeds up: the frequency falls', 10, True)
def twoplot(t, i, s, I, var=False):
    f, (a, b) = plt.subplots(2, 1, figsize=(7.4, 7), gridspec_kw=dict(hspace=.42))
    if var:
        m = t < .8e-3; a.plot(t[m] * 1e3, i[m], color=RED); m = (t > .0992); a.plot(1.0 + (t[m] - .0992) * 1e3, i[m], color=RED); a.set_xticks([]); style(a, '', '$i_a$ (A)', RED); tx(a, .4, 11.25, 'low speed', fontsize=15); tx(a, 1.4, 11.25, 'high speed', fontsize=15); [a.axhline(z, color=GREEN, lw=1.4, ls=DASH) for z in (9.5, 10.5)]; a.axvline(.9, color=GREY, lw=1.2); a.set_xlim(0, 1.8)
    else: m = (t > .05) & (t < .0516); a.plot((t[m] - .05) * 1e3, i[m], color=RED); style(a, 'Time (ms)', '$i_a$ (A)', RED); a.set_xlim(0, 1.6)
    a.set_ylim(8.4, 11.6); n = t > .02 if not var else t >= 0; F, A = spectrum(t[n], i[n]); print(s, 'max', F[A.argmax()], A.max(), 'ripple', np.ptp(i[t > .05])); k = F < 21; b.plot(F[k], A[k], color=BLUE, lw=2 if not var else 1.2); style(b, 'Frequency (kHz)', 'Harmonic of $i_a$ (A)', BLUE); b.set_xlim(0, 20); b.set_ylim(0, max(.45, A.max() * 1.1) if not var else .12); b.set_title(s, fontsize=FS, loc='left'); return f

@fig('EE462/B08_hyst_freq')
def hyst_freq():
    e = np.linspace(0, .98, 200); f, ax = plot(7.4, 6, '$E/V_s$ (proportional to speed)', 'Switching frequency (kHz)')
    for dI, c in ((.5, RED), (1, BLUE), (2, GREEN)): ax.plot(e, VS * (1 - e ** 2) / (2 * LA * dI) / 1e3, color=c); tx(ax, .03, VS / (2 * LA * dI) / 1e3 + .7, f'$\\Delta I$ = {dI} A', c, ha='left')
    ax.set_xlim(0, 1); ax.set_ylim(0, 22.5); return f

@fig('EE462/B08_rect_input')
def rect_input():
    V = 400 * np.sqrt(2); w = 100 * np.pi; h = 2e-6; Ls = .15e-3; C = 3e-3; P = 15e3; t = np.arange(0, .1, h); th = w * t; ph = [np.sin(th - 2 * np.pi * k / 3) * V / np.sqrt(3) for k in range(3)]; hi = np.argmax(ph, 0); lo = np.argmin(ph, 0); vd = np.max(ph, 0) - np.min(ph, 0); vc = 550.; i = 0.; ia = np.zeros_like(t); vv = np.zeros_like(t)
    for k in range(len(t)):
        if k and (hi[k] != hi[k - 1] or lo[k] != lo[k - 1]) and i > .5: ia[0] += 0; ov = i
        i = max(0, i + h * (vd[k] - vc) / (2 * Ls)); vc += h * (i - P / vc) / C; ia[k] = i * ((hi[k] == 0) * 1. - (lo[k] == 0) * 1.); vv[k] = i
    n = t >= .08; s = np.where(hi == 0, 1., 0) - np.where(lo == 0, 1., 0); I0 = P / (1.35 * 400); f, axs = plt.subplots(2, 1, figsize=(7.6, 7.2), sharex=True, gridspec_kw=dict(hspace=.35)); print('idc min', vv[n].min(), 'vd', vc)
    for a, y, m in ((axs[0], s * I0, 'large dc inductor $L_f$'), (axs[1], ia, 'capacitor only')):
        y = y[n]; u = ph[0][n]; T = t[n]; rms = np.sqrt(np.mean(y ** 2)); c1 = 2 * np.mean(y * np.exp(-1j * w * T)); u1 = 2 * np.mean(u * np.exp(-1j * w * T)); I1 = abs(c1) / np.sqrt(2); dpf = np.cos(np.angle(c1) - np.angle(u1)); pf = np.mean(u * y) / (rms * np.sqrt(np.mean(u ** 2))); print(m, 'rms', rms, 'DPF', dpf, 'PF', pf, 'THD', np.sqrt(rms ** 2 / I1 ** 2 - 1), 'peak', y.max(), 'P', 3 * np.mean(u * y)); a.plot((T - .08) * 1e3, u / 327 * 60, color=BLUE, lw=1.6, ls=DASH); a.plot((T - .08) * 1e3, y, color=RED); a.axhline(0, color=INK, lw=1.1); style(a, '', '$i_{phase}$ (A)', RED); a.set_title(f'{m}:  PF = {pf:.3f}', loc='left', fontsize=FS); a.set_xlim(0, 20)
    axs[1].set_xlabel('Time (ms)'); tx(axs[0], 6.7, 62, 'phase voltage', BLUE, ha='left', fontsize=15); axs[0].set_ylim(-75, 75); return f

@fig('EE462/B08_dc_link')
def dc_link():
    J, w0, T, C = .5, 157., 100., 1e-3; h = 1e-5; f, (a, b) = plt.subplots(2, 1, figsize=(7.6, 7), sharex=True, gridspec_kw=dict(hspace=.2)); E = .5 * J * w0 ** 2; print('E', E, 'cap', .5 * C * (750 ** 2 - 540 ** 2), 'V end', np.sqrt(540 ** 2 + 2 * E / C), 'Ppk', T * w0, 'R', 750 ** 2 / (T * w0))
    for R, c in ((None, RED), (30., BLUE)):
        v, w, on, V, W, Q = 540., w0, 0, [], [], []; t = np.arange(0, 1, h)
        for x in t:
            p = T * w if w > 0 else 0; on = 1 if v > 750 else 0 if v < 720 else on; pr = v * v / R * on if R else 0; v = np.sqrt(max(1, v * v + 2 * h * (p - pr) / C)); w = max(0, w - h * T / J); V.append(v); W.append(w); Q.append(pr)
        V = np.array(V); a.plot(t, V, color=c, lw=2.6 if R is None else 1.4); print(R, V.max(), t[np.argmax(V > 750)])
    a.set_ylim(500, 1600); a.axhline(800, color=GREY, lw=1.6, ls=DASH); tx(a, .99, 850, 'limit 800 V', GREY, ha='right', fontsize=15); style(a, '', '$V_s$ (V)'); tx(a, .21, 1430, 'without resistor', RED, ha='left'); tx(a, .4, 640, 'with $T_7$ and $R_{ex}$', BLUE); b.plot(t, W, color=GREEN); style(b, 'Time (s)', 'Speed (rad/s)', GREEN); b.set_xlim(0, 1); return f

@fig('EE462/B08_regen_limit')
def regen_limit():
    al = np.linspace(90, 180, 200); y = -1.35 * 400 * np.cos(np.radians(al)); f, ax = plot(7.4, 6, 'Firing angle $\\alpha$ (°)', 'DC link voltage (V)'); ax.plot(al, y, color=INK); ax.fill_between(al, y, 800, color=GREEN, alpha=.15, lw=0); ax.axhline(540, color=BLUE, lw=2, ls=DASH); ax.axvspan(165, 180, color=RED, alpha=.13, lw=0); ax.set_xlim(90, 180); ax.set_ylim(0, 800); ax.set_xticks([90, 120, 150, 180]); tx(ax, 92, 566, 'diode rectifier: 540 V', BLUE, ha='left'); tx(ax, 120, 690, 'current flows into the grid', GREEN); tx(ax, 148, 230, '$1.35\\,V_{ll}\\,|\\cos\\alpha|$'); tx(ax, 172.5, 230, 'no\ncommu-\ntation', RED, fontsize=13); print(1.35 * 400 * np.cos(np.radians(30)), 1.35 * 400 * np.cos(np.radians(15))); return f

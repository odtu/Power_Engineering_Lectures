from B09_lib import *
import scipy.signal as sg

@fig('EE462/B09_first_turns')
def first_turns():
    f = plt.figure(figsize=(8.6, 7.6)); ax = f.add_axes([.02, .6, .96, .4]); ax.set_xlim(-1.4, 13); ax.set_ylim(-1.0, 4.6); ax.set_aspect('equal'); ax.axis('off')
    for k in range(5):
        x = .6 + 2.3 * k; el(ax, (x, 2.2), (x + 2.3, 2.2), 'L'); W(ax, (x + .1, 2.2), (x + .1, 3.5), color=PURPLE, lw=1.7); W(ax, (x + 2.2, 2.2), (x + 2.2, 3.5), color=PURPLE, lw=1.7); el(ax, (x + .1, 3.5), (x + 2.2, 3.5), 'C', s=.8, color=PURPLE); el(ax, (x + 2.3, 2.2), (x + 2.3, 0), 'C', s=.8, color=PURPLE)
    W(ax, (-.6, 2.2), (.7, 2.2)); W(ax, (.4, 0), (12.6, 0)); term(ax, (-.6, 2.2)); T(ax, 1.75, 1.45, 'coil 1', RED); T(ax, 4.05, 1.45, 'coil 2'); T(ax, 1.75, 4.35, '$C_s$', PURPLE); T(ax, 2.35, .75, '$C_g$', PURPLE); T(ax, 12.0, -.55, 'core', GREY, ha='right')
    a = f.add_axes([.13, .11, .82, .42]); clean(a); x = np.linspace(0, 1, 300); al = 4; y = np.sinh(al * (1 - x)) / np.sinh(al); a.plot(5 * x, 100 * y, color=RED); a.plot(5 * x, 100 * (1 - x), color=GREEN); y1 = np.sinh(al * .8) / np.sinh(al); print('first coil', 1 - y1)
    a.set_xlim(0, 5); a.set_ylim(0, 105); a.set_xlabel('Coil number'); a.set_ylabel('Voltage to core (%)'); a.set_xticks(np.arange(.5, 5), ['1', '2', '3', '4', '5']); [a.axvline(k, color=LIGHT, lw=1) for k in range(1, 5)]; a.grid(False)
    a.text(2.75, 52, 'slow edge: even', color=GREEN); a.text(1.15, 13, 'fast edge', color=RED, ha='left'); a.annotate('', (1.0, 100 * y1), (1.0, 100), arrowprops=dict(arrowstyle='<|-|>', color=RED, lw=1.4, mutation_scale=13, shrinkA=0, shrinkB=0)); a.text(1.08, 88, f'{100 * (1 - y1):.0f} % on coil 1', color=RED, va='center'); return f

def cable(l, tr=.2, v=150., Zm=1000., Z0=80., T_=4., Vs=VD):
    """bounce diagram: ideal inverter (reflection -1), motor (Zm - Z0)/(Zm + Z0), 0.0015 neper/m; times in us"""
    t = np.linspace(-.3, T_, 8000); tau = l / v; g = (Zm - Z0) / (Zm + Z0); a = np.exp(-.0015 * l); src = lambda q: Vs * np.clip(q / tr, 0, 1); y = np.zeros_like(t)
    for n_ in range(400): y += (1 + g) * (-g) ** n_ * a ** (2 * n_ + 1) * src(t - (2 * n_ + 1) * tau)
    return t, src(t), y
@fig('EE462/B09_cable_model')
def cable_model():
    f, ax = cv((-1.9, 12.6), (-3.6, 5.3), .6)
    el(ax, (0, 0), (0, 4), 'V'); T(ax, -1.0, 2, '$v_{inv}$', BLUE); W(ax, (0, 4), (1.4, 4)); W(ax, (0, 0), (10.6, 0))
    for k in range(3): x = 1.4 + 2.5 * k; el(ax, (x, 4), (x + 2.5, 4), 'L', color=PURPLE); el(ax, (x + 2.5, 4), (x + 2.5, 0), 'C', color=PURPLE)
    W(ax, (8.9, 4), (10.6, 4)); bx(ax, 10.6, 2, 1.7, 1.7, '$Z_m$'); W(ax, (10.6, 4), (10.6, 2.85), z=2); W(ax, (10.6, 1.15), (10.6, 0)); T(ax, 5.1, 4.95, '$L$, $C$ per metre of cable', PURPLE); T(ax, 10.9, 4.6, 'motor')
    for y, d, s, c in ((-1.1, 1, 'incident wave $V$', BLUE), (-2.6, -1, r'reflected wave $\Gamma V$', RED)): W(ax, *(((1.4, y), (9.2, y)) if d > 0 else ((9.2, y), (1.4, y))), color=c, head=True); T(ax, 5.3, y + .5, s, c)
    return f
@fig('EE462/B09_reflected_wave')
def reflected():
    f, (a, b) = plt.subplots(2, 1, figsize=(8.2, 6.8), sharex=True, gridspec_kw=dict(hspace=.24))
    for q, l in ((a, 5), (b, 50)):
        t, s, y = cable(l); q.plot(t, s, color=GREY, lw=2.2); q.plot(t, y, color=BLUE); clean(q); q.set_ylim(-60, 1130); q.set_xlim(-.3, 4); q.set_ylabel('Voltage (V)'); q.set_yticks([0, 540, 1080], ['0', '$V_d$', '$2V_d$']); print('cable', l, 'm peak', y.max(), 'tau', l / 150, 'ring MHz', 150 / 4 / l); q.text(3.95, 930, f'{l} m cable', ha='right', fontsize=19, fontweight='bold')
    t, s, y = cable(50); m = y.argmax(); lead(b, f'{y.max():.0f} V', (t[m] + .1, y.max()), (t[m] + 1.0, 1040), RED); lead(b, 'inverter', (.1, 270), (-.02 + .0, 720), GREY) if 0 else None; b.text(.0, 590, 'inverter', color=GREY, ha='center', va='bottom', fontsize=15); b.text(2.62, 160, 'motor terminals', color=BLUE, ha='center'); b.set_xlabel('Time (µs)'); return f
print('reflected peak without loss', (1 + 920 / 1080) * 540, 920 / 1080)

@fig('EE462/B09_filters')
def filters():
    """line voltage behind the filters: two-level PWM, 540 V, 8 kHz; dv/dt filter 100 kHz with damping .6; sine filter 3 mH, 6.8 uF, load damping"""
    mf = 159; t, l, _ = cm_legs(mf, .9, 1600000); u = VD * (l[0] - l[1]); T1 = .02; t = t * T1; h = t[1]
    def flt(f0, z): w = 2 * np.pi * f0; b, a = sg.bilinear([w * w], [1, 2 * z * w, w * w], 1 / h); return sg.lfilter(b, a, np.tile(u, 3))[2 * len(u):]
    f0 = 1 / (2 * np.pi * np.sqrt(3e-3 * 6.8e-6)); y1 = flt(1e5, .6); y2 = flt(f0, .15); print('sine filter f0', f0, 'dv/dt filter max slope V/us', np.max(np.diff(y1)) / h * 1e-6)
    f, ax = plt.subplots(3, 2, figsize=(13.6, 7.6), gridspec_kw=dict(width_ratios=[1.7, 1], hspace=.32, wspace=.16)); j = np.where(np.diff(u) > 1)[0]; j = j[(t[j] > .0044)][0]
    tz = np.linspace(-3, 12, 1500); uz = VD * np.clip(tz / .2, 0, 1); w = 2 * np.pi * .1; zz = .6; wd = w * np.sqrt(1 - zz * zz); q = np.maximum(tz, 0); step = VD * (1 - np.exp(-zz * w * q) * (np.cos(wd * q) + zz / np.sqrt(1 - zz * zz) * np.sin(wd * q)))
    k0 = np.arange(j - int(3e-6 / h), j + int(12e-6 / h)); sl = np.max(np.diff(step)) / (tz[1] - tz[0]); print('step slope', sl)
    for i, (y, z, c, s) in enumerate(((u, uz, GREY, 'no filter'), (y1, step, BLUE, '$dv/dt$ filter'), (y2, None, GREEN, 'sine wave filter'))):
        a, b = ax[i]; a.plot(t * 1e3, y, color=c, lw=1.1 if i < 2 else 2.6); clean(a, 0); a.set_xlim(0, 20); a.set_ylim(-720, 720); a.set_yticks([-540, 0, 540]); a.set_title(s, loc='left', fontsize=19, fontweight='bold', color=c if i else INK, pad=4)
        z = z if z is not None else (y2[k0] - y2[k0][0]); b.plot(tz if i < 2 else (k0 - j) * h * 1e6, z, color=c); clean(b); b.set_xlim(-3, 12); b.set_ylim(-60, 660); b.set_yticks([0, 540])
        if i < 2: a.set_xticklabels([]); b.set_xticklabels([])
    ax[0, 1].set_title('one edge, enlarged', fontsize=17, pad=4); ax[0, 1].text(1.4, 270, '2700 V/µs', color=GREY); ax[1, 1].text(3.3, 230, f'{sl:.0f} V/µs', color=BLUE); ax[2, 1].text(4.5, 230, 'no edge left', color=GREEN, ha='center'); ax[2, 0].set_xlabel('Time (ms)'); ax[2, 1].set_xlabel('Time (µs)'); ax[1, 0].set_ylabel('Line voltage (V)'); return f

@fig('EE462/B09_common_mode')
def common_mode():
    t, l, c = cm_legs(9, .8); f, ax = plt.subplots(4, 1, figsize=(8.4, 7.4), sharex=True, gridspec_kw=dict(hspace=.22, height_ratios=[1, 1, 1, 2])); cm = l.sum(0) / 3
    for a, y, col, n in zip(ax, (*l, cm), (*PHASE, PURPLE), ('$v_{AN}$', '$v_{BN}$', '$v_{CN}$', '$v_{cm}$')): bare(a); a.plot([0, 1], [0, 0], color=INK, lw=1.2); a.plot(t, y, color=col, lw=2.2); a.text(-.075, .5, n, color=col, ha='right', va='center', fontsize=20); a.set_xlim(-.01, 1.01); a.set_ylim(-.06, 1.1)
    for y, s in ((0, '0'), (1 / 3, r'$\frac{1}{3}V_d$'), (2 / 3, r'$\frac{2}{3}V_d$'), (1, '$V_d$')): ax[3].text(1.015, y, s, va='center'); ax[3].plot([0, 1], [y, y], color=LIGHT, lw=1, ls=DASH, zorder=0)
    ax[3].text(.5, -.13, 'one period of the output', ha='center', va='top', color=GREY); return f

CWR, CRF, CB2, CWF = 60e-12, 1000e-12, 200e-12, 5e-9; BVR = CWR / (CWR + CRF + CB2)
@fig('EE462/B09_bearing_model')
def bearing_model():
    f, ax = cv((-2.0, 11.6), (-1.6, 7.2), .62); P_ = PURPLE; T(ax, .2, 6.6, 'stator winding', ha='left'); el(ax, (-.9, 0), (-.9, 6), 'V'); T(ax, -1.75, 3.7, '$v_{cm}$', BLUE); W(ax, (-.9, 6), (4.6, 6)); W(ax, (-.9, 0), (10.2, 0)); T(ax, 9.9, -.6, 'frame (ground)', ha='right')
    el(ax, (1.7, 6), (1.7, 0), 'C', color=P_); T(ax, 2.05, 2.35, '$C_{wf}$', P_, ha='left'); el(ax, (4.6, 6), (4.6, 3.6), 'C', color=P_); T(ax, 5.3, 4.8, '$C_{wr}$', P_, ha='left'); W(ax, (4.6, 3.4), (9.2, 3.4), lw=5, color=INK); T(ax, 9.5, 3.4, 'rotor\nshaft', ha='left'); W(ax, (4.6, 3.7), (4.6, 3.4), color=P_)
    el(ax, (5.2, 3.4), (5.2, 0), 'C', color=P_); T(ax, 5.8, 1.2, '$C_{rf}$', P_, ha='left'); el(ax, (7.6, 3.4), (7.6, 0), 'C', color=P_); T(ax, 7.3, 2.55, '$C_b$', P_, ha='right')
    W(ax, (8.9, 3.4), (8.9, 2.3)); W(ax, (8.9, 1.1), (8.9, 0)); z = np.array([(8.9, 2.2), (8.72, 1.75), (9.05, 1.72), (8.86, 1.2)]); ax.plot(z[:, 0], z[:, 1], color=RED, lw=3, zorder=5); T(ax, 9.25, 1.7, 'spark', RED, ha='left'); T(ax, 8.2, 3.95, 'bearing', GREY, fs=16); return f
@fig('EE462/B09_bearing_voltage')
def bearing_voltage():
    t, l, _ = cm_legs(15, .8, 60000); cm = VD * (l.sum(0) / 3 - .5); off = 0; vs = np.zeros_like(cm); hit = []; lim = 10.
    for k in range(len(t)):
        vs[k] = BVR * cm[k] - off
        if abs(vs[k]) > lim: hit.append((t[k], vs[k])) if k > 60 else None; off = BVR * cm[k]; vs[k] = 0
    m = t < .4; f, (a, b) = plt.subplots(2, 1, figsize=(8.2, 6.6), sharex=True, gridspec_kw=dict(hspace=.2)); T0 = 20 * t[m]; a.plot(T0, cm[m], color=BLUE, lw=2.2); 
    for tt, v in hit:
        if tt < .4: v = lim * np.sign(v); b.plot([20 * tt] * 2, [0, v], color=BLUE, lw=2); b.plot(20 * tt, v, marker=(8, 1, 0), color=RED, ms=17, zorder=6, mec='white', mew=.6)
    b.plot(T0, vs[m], color=BLUE, lw=2.2); clean(a); clean(b); a.set_ylabel('$v_{cm}$ (V)'); b.set_ylabel('Shaft voltage (V)'); b.set_xlabel('Time (ms)'); a.set_yticks([-270, -90, 90, 270]); b.set_ylim(-16, 16); [b.axhline(q, color=GREY, lw=1.4, ls=DASH) for q in (-lim, lim)]; b.text(3.9, lim + 1.8, 'oil film limit', color=GREY, ha='center', va='bottom', fontsize=15); a.set_xlim(0, 8)
    print('BVR', BVR, 'shaft peak', BVR * 270, 'sparks per period', len(hit), 'energy uJ', .5 * (CWR + CRF + CB2) * 100 * 1e6, 'i ground', CWF * VD / 3 / .2e-6); return f

@fig('EE462/B09_torque_ripple')
def torque_ripple():
    """six-step inverter, harmonic reactance .2 pu at the fundamental, unity power factor of the fundamental"""
    th = np.linspace(0, 4 * np.pi, 6000); X = .2; i = []; e = []
    for k in range(3):
        q = th - 2 * np.pi / 3 * k; y = np.cos(q); s = np.sin(q); e.append(np.cos(q))
        for h in range(5, 200):
            if h % 2 and h % 3: sh = np.sin(h * np.pi / 2); y = y + sh / h * np.sin(h * q) / (h * X)
        i.append(y)
    T_ = 2 / 3 * sum(a * b for a, b in zip(e, i)); c6 = 2 * np.mean(T_ * np.sin(6 * th)); print('mean', T_.mean(), '6th', c6, 'theory', (1 / 25 - 1 / 49) / X, 'range', T_.min(), T_.max())
    f, (a, b) = plt.subplots(2, 1, figsize=(8.2, 6.8), sharex=True, gridspec_kw=dict(hspace=.22)); d = np.degrees(th); a.plot(d, i[0], color=RED); a.plot(d, np.cos(th), color=GREY, lw=1.6, ls=DASH); a.axhline(0, color=INK, lw=1); b.plot(d, 100 * T_, color=GREEN); b.axhline(100, color=GREY, lw=1.4, ls=DASH); clean(a); clean(b); a.set_yticks([-1, 0, 1]); a.set_ylabel('$i_a$', color=RED); b.set_ylabel('Torque (%)', color=GREEN); b.set_ylim(0, 125); b.set_xlim(0, 720); b.set_xticks(range(0, 721, 120)); b.set_xlabel('Electrical angle (°)'); b.text(360, 45, 'six ripples per period', color=GREEN, ha='center'); return f

from A03_h import *
from scipy.optimize import fsolve
DASH = (0, (5, 4))
P2 = lambda r, t: (r * np.cos(np.radians(t)), r * np.sin(np.radians(t)))

@fig('EE361/B03_power_constant')
def power_constant():
    f, (a, b) = plt.subplots(2, 1, figsize=(8, 6.4), sharex=True, gridspec_kw=dict(hspace=.35)); t = np.linspace(0, 40, 900); w = 2 * np.pi / 20; p = [2 * np.cos(w * t - k * 2 * np.pi / 3) ** 2 for k in range(3)]
    for x in (a, b): x.spines[['top', 'right']].set_visible(False); x.set_yticks([]); x.set_xlim(0, 40); x.set_ylim(0, 3.7)
    a.plot(t, p[0], color=ORANGE); shade(a, t, p[0], color=ORANGE, alpha=.25); a.set_title('One phase: pulsates at 100 Hz', loc='left'); a.plot([0, 40], [1, 1], color=GREY, ls=DASH, lw=1.4); a.text(40, 1.05, 'average', color=GREY, ha='right', va='bottom', bbox=dict(fc='white', ec='none', pad=1, alpha=.75)); a.set_ylim(0, 2.3)
    for q, c in zip(p, PHASE): b.plot(t, q, color=c, lw=2)
    b.plot(t, sum(p), color=INK, lw=3); b.set_title('Three phases: the sum is constant', loc='left'); b.text(20, 3.08, r'$p_a + p_b + p_c = 3\,V I\cos\varphi$', ha='center', va='bottom'); b.set_ylim(0, 3.9); b.set_xlabel('Time (ms)'); a.set_ylabel('$p$'); b.set_ylabel('$p$'); return f

def _wdg(ax, c, kind, names, dirs, r=1.05):
    """three windings in star or delta; dirs = direction (degrees) of the voltage of each winding"""
    c = np.array(c, float)
    if kind == 'Y':
        for t, q, n in zip(dirs, PHASE, names): e = np.array(P2(1.75, t)); ind(ax, c, c + e, L=1.15, color=q, lw=2.6); term(ax, c + e); T(ax, *(c + 1.24 * e), n)
        dot(ax, c)
    else:                                               # winding a lies between A and B, b between B and C, c between C and A; drawn nose to tail
        L = 2.6; p = [np.zeros(2)]; names = names[0] + names[2] + names[1]; t0 = dirs[0]
        for t in (t0, t0 + 120, t0 + 240): p.append(p[-1] + np.array(P2(L, t)))
        o = sum(p[:3]) / 3; p = [q - o + c for q in p]
        for k, q in enumerate((PHASE[0], PHASE[2], PHASE[1])): ind(ax, p[k], p[k + 1], L=1.3, color=q, lw=2.6)
        for k, n in enumerate(names): term(ax, p[k + 1]); T(ax, *(c + 1.27 * (p[k + 1] - c)), n)
def _pair(a, b, t0):
    f, ax = cv(-2.5, 8.0, -2.4, 2.5, .4); d = [t0, t0 - 120, t0 - 240]; _wdg(ax, (0, 0), a, 'ABC', d); _wdg(ax, (5.5, 0), b, 'abc', d); ar(ax, (2.4, 0), (3.2, 0), GREY, 2.2); return f
@fig('EE361/B03_conn_yy')
def c1(): return _pair('Y', 'Y', 90)
@fig('EE361/B03_conn_dd')
def c2(): return _pair('D', 'D', 120)
@fig('EE361/B03_conn_yd')
def c3(): return _pair('Y', 'D', 90)
@fig('EE361/B03_conn_dy')
def c4(): return _pair('D', 'Y', 120)

@fig('EE361/B03_shift_dy')
def shift_dy():
    """delta-wye: V_an is parallel to V_AB (same limb), V_ab = V_an - V_bn leads it by 30 degrees"""
    f, ax = cv(-.6, 11.9, -3.2, 2.9, .5); L = 4.2; A = np.array((L, -2.4)); B = np.array((0, -2.4)); C = np.array((L / 2, -2.4 + L * np.sqrt(3) / 2))
    vec(ax, B, A, '$V_{AB}$', RED, at=.5, off=(0, -17), lw=3.2); vec(ax, C, B, '$V_{BC}$', ORANGE, at=.5, off=(-26, 6), lw=2); vec(ax, A, C, '$V_{CA}$', BLUE, at=.5, off=(26, 6), lw=2); T(ax, 2.1, 2.5, r'Primary, $\Delta$', fontweight='bold')
    o = np.array((8.2, -.55)); r = 2.4; e = [o + np.array(P2(r, t)) for t in (0, -120, 120)]
    for q, c, n, off in zip(e, PHASE, ('$V_{an}$', '$V_{bn}$', '$V_{cn}$'), ((-22, 14), (-24, 4), (-22, -4))): vec(ax, o, q, n, c, at=.72, off=off, lw=3.2 if c == RED else 2)
    vec(ax, e[1], e[0], '$V_{ab}$', INK, at=.68, off=(22, -13), lw=3.2); T(ax, 8.6, 2.5, 'Secondary, Y', fontweight='bold')
    q = np.array(P2(1, 30)); s = e[1]; ax.plot([s[0], s[0] + 2.5], [s[1]] * 2, color=GREY, ls=DASH, lw=1.4); angle(ax, s, 1.5, 0, 30, '30°', rl=2.0); note(ax, 'same limb:\nparallel', (9.9, -.42), (10.6, 1.0), GREY, ha='center'); return f

@fig('EE361/B03_parallel_shift')
def parallel_shift():
    f, ax = cv(-.8, 9.4, -3.9, 4.2, .6); r = 4.6; a, b = P2(r, 15), P2(r, -15); O = (1.2, 1.9)
    p = lambda q: (q[0] + O[0], q[1] + O[1]); vec(ax, O, p(a), '$V_1$ (Dyn11)', BLUE, at=.5, off=(-14, 22)); vec(ax, O, p(b), '$V_2$ (Yy0)', BLUE, at=.5, off=(-14, -22)); vec(ax, p(b), p(a), r'$\Delta V = 0.52\,V$', RED, at=.5, off=(66, 0), lw=3.2); angle(ax, O, 1.7, -15, 15, '30°', rl=2.2)
    y0, y1 = -3.4, -1.1; wire(ax, (1.2, y0), (7.4, y0)); 
    for x, s, k in ((1.2, '$V_1$', -1), (7.4, '$V_2$', 1)): source(ax, x, (y0 + y1) / 2, .5, 'ac'); wire(ax, (x, y0), (x, (y0 + y1) / 2 - .5)); wire(ax, (x, (y0 + y1) / 2 + .5), (x, y1)); T(ax, x + k * 1.05, (y0 + y1) / 2, s, BLUE)
    wire(ax, (1.2, y1), (2.0, y1)); wire(ax, (6.6, y1), (7.4, y1)); wire(ax, (4.0, y1), (4.6, y1)); ind(ax, (2, y1), (4, y1), color=PURPLE); ind(ax, (4.6, y1), (6.6, y1), color=PURPLE); T(ax, 3, y1 + .6, '$Z$', PURPLE); T(ax, 5.6, y1 + .6, '$Z$', PURPLE); ax.add_patch(Arc((4.3, -2.3), 1.7, 1.2, theta1=-60, theta2=240, color=RED, lw=2.4)); tip(ax, (4.62, -2.83), (4.36, -2.93), RED); T(ax, 4.3, -2.3, '$I_c$', RED); return f

@fig('EE361/B03_third_harmonic')
def third_harmonic():
    """magnetizing current of a saturated core, i = 0.4 psi + 0.6 psi^9; sinusoidal flux above, no triplen currents below"""
    N = 3600; w = np.linspace(0, 4 * np.pi, 2 * N, endpoint=False); g = lambda s: .4 * s + .6 * s ** 9; i = [g(np.sin(w - k * 2 * np.pi / 3)) for k in range(3)]; s3 = sum(i); H = np.array([2 * np.mean(i[0] * np.sin(n * w)) for n in (1, 3, 5, 9)]); print('i1 i3 i5 i9', H, 'I3/I1', H[1] / H[0], 'neutral peak / peak phase', s3.max() / i[0].max())
    psi = lambda c: np.sin(w) + sum(q * np.sin(n * w) for q, n in zip(c, (3, 9, 15))); c = fsolve(lambda c: [np.mean(g(psi(c)) * np.sin(n * w)) for n in (3, 9, 15)], [.1, 0, 0]); e = np.cos(w) + sum(n * q * np.cos(n * w) for q, n in zip(c, (3, 9, 15))); print('flux 3rd', c, 'phase voltage peak', np.abs(e).max(), 'rms', np.sqrt(np.mean(e ** 2)) * np.sqrt(2))
    f, axs = plt.subplots(3, 1, figsize=(8, 7.6), sharex=True, gridspec_kw=dict(hspace=.5, height_ratios=[1.1, .9, 1.1])); d = np.degrees(w)
    for x in axs: x.spines[['top', 'right', 'bottom']].set_visible(False); x.axhline(0, color=INK, lw=1.2); x.set_yticks([]); x.tick_params(bottom=False)
    for q, c1 in zip(i, PHASE): axs[0].plot(d, q, color=c1, lw=2.2)
    axs[1].plot(d, s3, color=PURPLE); axs[2].plot(d, np.cos(w), color=GREY, ls=DASH, lw=1.8); axs[2].plot(d, e, color=BLUE); axs[0].set_title('Magnetizing currents for a sinusoidal flux', loc='left', fontsize=16); axs[1].set_title(r'Their sum is not zero: $i_N = i_a + i_b + i_c$', loc='left', color=PURPLE, fontsize=16); axs[2].set_title('No path for the sum: the phase voltage is distorted', loc='left', color=BLUE, fontsize=16); axs[2].set_xlim(0, 720); axs[2].set_xticks([0, 180, 360, 540, 720]); axs[2].set_xticklabels(['0', '180°', '360°', '540°', '720°']); return f

def _vs(ax, x, y0, h, s, col=BLUE, dx=-.95): wire(ax, (x, y0), (x, y0 + h / 2 - .45)); wire(ax, (x, y0 + h / 2 + .45), (x, y0 + h)); source(ax, x, y0 + h / 2, .45, 'ac'); T(ax, x + dx, y0 + h / 2, s, col)
def _z(ax, a, b, s, dy=.55, color=INK, side=1): ind(ax, a, b, L=1.3, color=color, side=side); a, b = np.array(a), np.array(b); T(ax, *((a + b) / 2 + (0, dy)), s, color)
@fig('EE361/B03_per_phase')
def per_phase():
    f, axs = cvs([(-1.6, 11, -.6, 3.6)] * 3, False, .25, .56); a, b, c = axs
    for x0, k in ((1.2, 'D'), (6.6, 'Y')):
        q = [np.array(P2(1.5, t)) + (x0 + .3, 1.25) for t in (90, -30, -150)]; o = np.array((x0 + .3, 1.25))
        for i in range(3): (res(a, q[i], q[(i + 1) % 3], L=1.1) if k == 'D' else res(a, o, q[i], L=.85)); term(a, q[i])
        T(a, x0 + (1.95 if k == 'D' else 2.0), 2.2, r'$Z_\Delta$' if k == 'D' else r'$Z_\Delta/3$', RED)
    ar(a, (4.2, 1.3), (5.0, 1.3), GREY, 2.4)
    _vs(b, 0, 0, 2.6, r'$E_s$'); wire(b, (0, 2.6), (1, 2.6)); _z(b, (1, 2.6), (3, 2.6), '$Z_1$'); wire(b, (3, 2.6), (4.2, 2.6)); wire(b, (0, 0), (4.2, 0)); ind(b, (4.2, 2.6), (4.2, 0), L=1.7); ind(b, (5.0, 2.6), (5.0, 0), L=1.7, side=-1); [wire(b, (x, .4), (x, 2.2), lw=1.8) for x in (4.53, 4.67)]; T(b, 4.6, 3.15, '$V_{1,LL} : V_{2,LL}$', fontsize=15); wire(b, (5, 2.6), (6, 2.6)); _z(b, (6, 2.6), (8, 2.6), '$Z_2$'); wire(b, (8, 2.6), (9.3, 2.6), (9.3, 2)); res(b, (9.3, 2.4), (9.3, .2)); wire(b, (9.3, .3), (9.3, 0), (5, 0)); T(b, 10.2, 1.3, r'$Z_\Delta/3$', RED)
    _vs(c, 0, 0, 2.6, r"$E_s'$"); wire(c, (0, 2.6), (1.6, 2.6)); _z(c, (1.6, 2.6), (3.8, 2.6), "$Z_1'$", color=ORANGE); wire(c, (3.8, 2.6), (5.8, 2.6)); _z(c, (5.8, 2.6), (8, 2.6), '$Z_2$'); wire(c, (8, 2.6), (9.3, 2.6), (9.3, 2)); res(c, (9.3, 2.4), (9.3, .2)); wire(c, (9.3, .3), (9.3, 0), (0, 0)); T(c, 10.2, 1.3, r'$Z_\Delta/3$', RED)
    for x, s in zip(axs, ('1', '2', '3')): meter(x, -1.3, 3.2, s, .3, RED)
    return f

@fig('EE361/B03_example_circuit')
def example_circuit():
    f, ax = cv(-1.5, 10.6, -.7, 3.9, .52); h = 2.6; _vs(ax, 0, 0, h, "$V_s'$"); wire(ax, (0, h), (.4, h)); wire(ax, (0, 0), (8.6, 0))
    for k, (s, c, n) in enumerate((('j0.5', ORANGE, "source $X_s'$"), ('j8', INK, 'transformer'), ('j1.5', INK, 'feeder'))): x = .4 + 2.4 * k; ind(ax, (x, h), (x + 2.4, h), L=1.4, color=c); T(ax, x + 1.2, h + .75, f'${s}$ mΩ', c); T(ax, x + 1.2, h - .65, n, c, fontsize=15)
    wire(ax, (7.6, h), (8.6, h), (8.6, 2)); res(ax, (8.6, 2.3), (8.6, .3)); wire(ax, (8.6, .4), (8.6, 0)); T(ax, 9.0, 1.3, '230 V\n8.70 kA', BLUE, ha='left'); term(ax, (8, h), (8, 0)); return f
@fig('EE361/B03_example_phasor')
def example_phasor():
    I = 2e6 / 230; d = I * .01; V = np.hypot(230, d); print('I', I, 'jXI', d, 'Vs', V, np.degrees(np.arctan2(d, 230)), 'LL kV', V * 1e4 / 230 / 1e3 )
    f, ax = cv(-.4, 9.6, -1.1, 3.6, .58); k = 7 / 230; vec(ax, (0, 0), (7, 0), '$V_{load}$ = 230 V', BLUE, at=.68, off=(0, -17)); vec(ax, (7, 0), (7, d * k), '$jXI$ = 87 V', GREEN, at=.5, off=(58, 0)); vec(ax, (0, 0), (7, d * k), "$V_s'$ = 246 V", BLUE, at=.52, off=(-14, 20)); vec(ax, (0, 0), (2.7, 0), '$I$', RED, at=.9, off=(0, -17), lw=3.4); angle(ax, (0, 0), 3.4, 0, np.degrees(np.arctan2(d, 230)), '20.7°', rl=4.15); return f

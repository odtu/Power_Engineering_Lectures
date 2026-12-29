"""EE361/02 AC power: sinusoids, phasors, impedance, rms"""
from kit import *
def _t(ax, x, y, s, color=INK, **kw): return ax.text(x, y, s, color=color, ha=kw.pop('ha', 'center'), va=kw.pop('va', 'center'), **kw)
def _bare(*axs):
    for a in axs: a.spines[:].set_visible(False); a.set_xticks([]); a.set_yticks([])
def _plane(ax, x, y, re='Re', im='Im'):
    wire(ax, (x[0], 0), (x[1], 0), lw=1.4, head=True); wire(ax, (0, y[0]), (0, y[1]), lw=1.4, head=True); _t(ax, x[1], -.05 * (x[1] - x[0]), re); _t(ax, -.055 * (x[1] - x[0]), y[1], im)

@fig('EE361/B01_fourier')
def fourier():
    """a square wave is a sum of sinusoids"""
    f, axs = waves(3, 7.6, 2.3); t = np.linspace(0, 4 * np.pi, 3000); h = [4 / np.pi * np.sin(n * t) / n for n in (1, 3, 5)]; sq = np.sign(np.sin(t))
    for c, y, n in zip((BLUE, RED, GREEN), h, ('$f$', '$3f$', '$5f$')): axs[0].plot(t, y, color=c, lw=2.2)
    axis(axs[0], '', '$t$', y=(-1.3, 1.3)); _t(axs[0], 1.57, 1.52, '$f$', BLUE); _t(axs[0], 3.65, .62, '$3f$', RED); _t(axs[0], 5.35, .5, '$5f$', GREEN)
    axs[1].plot(t, sq, color=LIGHT); axs[1].plot(t, sum(h), color=INK); axis(axs[1], '', '$t$', y=(-1.3, 1.3)); axs[1].text(6.6, 1.55, 'sum of the three', ha='left')
    axs[2].plot(t, sq, color=LIGHT); axs[2].plot(t, sum(4 / np.pi * np.sin(n * t) / n for n in range(1, 40, 2)), color=INK, lw=2); axis(axs[2], '', '$t$', y=(-1.3, 1.3)); axs[2].text(6.6, 1.55, 'sum of 20', ha='left'); return f

@fig('EE361/B01_sin_cos')
def sin_cos():
    f, a = waves(1, 8.4, 4.4); x = np.linspace(-.5 * np.pi, 3 * np.pi, 900); a.plot(x, np.cos(x), color=BLUE); a.plot(x, np.sin(x), color=RED); axis(a, '$V$', r'$\omega t$', y=(-1, 1)); a.set_ylim(-1.5, 1.35)
    _t(a, 2 * np.pi, 1.17, 'cos', BLUE); _t(a, 2.5 * np.pi, 1.17, 'sin', RED)
    for q in (2 * np.pi, 2.5 * np.pi): a.plot([q, q], [1, -1.2], color=GREY, lw=1.1, ls=(0, (4, 4)), zorder=0)
    dim(a, 2 * np.pi, 2.5 * np.pi, -1.2, r'$\pi/2$', above=False); return f

@fig('EE361/B01_sinusoid')
def sinusoid():
    """amplitude, period and angle on one curve, 230 V, 50 Hz"""
    f, a = waves(1, 8.8, 5.2); t = np.linspace(0, 45, 1200); a.plot(t, np.sin(2 * np.pi * t / 20), color=BLUE); axis(a, '', '', x=(0, 45), y=(-1.05, 1.05)); a.set_ylim(-1.75, 1.35)
    ymark(a, .97, '$V_{max}$'); a.plot([0, 25], [1, 1], color=GREY, lw=1.1, ls=(0, (4, 4)), zorder=0)
    a.text(1, 1.26, '$V(t)$', color=BLUE, ha='left'); dim(a, 5, 25, 1.13, '$T = 1/f = 20$ ms')
    for q, s, u in ((10, '10', r'$\pi$'), (20, '20', r'$2\pi$'), (30, '30', r'$3\pi$'), (40, '40', r'$4\pi$')):
        a.plot([q, q], [0, -1.18], color=GREY, lw=1.1, ls=(0, (4, 4)), zorder=0); _t(a, q, -1.32, s, fontsize=16); _t(a, q, -1.6, u, fontsize=17)
    _t(a, 47, -1.32, '$t$ (ms)', fontsize=16); _t(a, 47, -1.6, r'$\omega t$', fontsize=17); return f

def _rect(polar):
    f, ax = canvas(7, 6, (-1.3, 10.6), (-1.7, 8)); _plane(ax, (-.6, 10), (-.6, 7.6)); vec(ax, (0, 0), (8, 6), color=RED, lw=3.4)
    ax.plot([8, 8, 0], [0, 6, 6], color=GREY, lw=1.2, ls=(0, (4, 4))); angle(ax, (0, 0), 1.9, 0, np.degrees(np.arctan2(6, 8)), r'$\phi$', rl=2.4)
    _t(ax, 3.5, 3.45, '$r$', RED, fontsize=22); _t(ax, 8.35, 6.55, '$z = 8 + j6$' if not polar else r'$z = 10\angle 36.9^\circ$', RED, fontsize=20)
    if polar: dim(ax, 0, 8, -.42, r'$r\cos\phi = 8$', above=False); ax.annotate('', (8.45, 6), (8.45, 0), arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=1.2, mutation_scale=12, shrinkA=0, shrinkB=0)); _t(ax, 8.75, 3, '$r\\sin\\phi$\n$= 6$', ha='left')
    else: _t(ax, 8, -.5, '$x = 8$'); _t(ax, -.25, 6, '$y = 6$', ha='right')
    return f
@fig('EE361/B01_rectangular')
def rectangular(): return _rect(False)
@fig('EE361/B01_polar')
def polar(): return _rect(True)

@fig('EE361/B01_derivative')
def derivative():
    """differentiation in time and in the phasor plane (phi = 30 degrees)"""
    f, (a, b) = plt.subplots(2, 1, figsize=(7.4, 8), gridspec_kw=dict(height_ratios=[1, 1.25], hspace=.12)); _bare(a, b); x = np.linspace(0, 3.4 * np.pi, 900); p = np.pi / 6
    a.plot(x, np.sin(x + p), color=RED); a.plot(x, np.cos(x + p) * 1.0, color=BLUE); axis(a, '', r'$\omega t$', y=(-1, 1)); q = 2.5 * np.pi - p; a.plot([q, q], [0, 1], color=GREY, lw=1.1, ls=(0, (4, 4))); a.plot([q - .8, q + .8], [1, 1], color=GREY, lw=1.6); _t(a, q + .15, 1.2, '$i$', RED, fontsize=21); _t(a, 2 * np.pi - p, 1.36, r'$\dfrac{1}{\omega}\dfrac{di}{dt}$', BLUE, fontsize=19); a.set_ylim(-1.1, 1.65)
    b.set_aspect('equal'); b.set_xlim(-2.6, 3.4); b.set_ylim(-.5, 2.9); _plane(b, (-2, 2.9), (-.35, 2.7)); c, s = np.cos(p), np.sin(p); vec(b, (0, 0), (2 * c, 2 * s), r'$\mathbf{I}$', RED, off=(14, 6)); vec(b, (0, 0), (-2 * s, 2 * c), r'$j\omega\,\mathbf{I}$', BLUE, off=(-8, 16)); angle(b, (0, 0), .75, 30, 120, '90°', rl=1.12); angle(b, (0, 0), 1.0, 0, 30, r'$\phi$', rl=1.25); return f

@fig('EE361/B01_inductor_wave')
def inductor_wave():
    f, (a, b) = waves(2, 7.6, 3.0); x = np.linspace(0, 3.2 * np.pi, 900); i, v = np.sin(x), np.cos(x)
    a.plot(x, i, color=RED); axis(a, '$i$', r'$\omega t$', y=(-1, 1), color=RED); b.plot(x, v, color=BLUE); axis(b, '$v$', r'$\omega t$', y=(-1, 1), color=BLUE)
    for q in (.5 * np.pi, np.pi, 2 * np.pi): [y.plot([q, q], [-1.1, 1.1], color=GREY, lw=1.1, ls=(0, (4, 4)), zorder=0) for y in (a, b)]
    a.plot([.5 * np.pi - .75, .5 * np.pi + .75], [1, 1], color=INK, lw=2); a.plot([2 * np.pi - .7, 2 * np.pi + .7], [-.7, .7], color=INK, lw=2); a.annotate('flat: $di/dt = 0$', (.5 * np.pi, 1), (0, 9), textcoords='offset points', ha='left'); a.annotate('steepest', (2 * np.pi + .5, .5), (2 * np.pi - .5, .85), ha='right', va='center')
    b.plot(.5 * np.pi, 0, 'o', color=BLUE, ms=9); b.plot(2 * np.pi, 1, 'o', color=BLUE, ms=9); b.annotate('$v = 0$', (.5 * np.pi, 0), (9, 14), textcoords='offset points', color=BLUE); b.annotate('$v$ maximum', (2 * np.pi, 1), (0, 10), textcoords='offset points', color=BLUE, ha='center'); return f

@fig('EE361/B01_impedance_frequency')
def impedance_frequency():
    f, a = plot(8, 6, 'Frequency (Hz)', '$|Z|$ (Ω)'); w0 = 2 * np.pi * 50; q = np.logspace(0, 3.4, 200); L, C = 10 / w0, 1 / (10 * w0); print('L mH', L * 1e3, 'C uF', C * 1e6)
    a.loglog(q, 0 * q + 10, color=INK); a.loglog(q, 2 * np.pi * q * L, color=RED); a.loglog(q, 1 / (2 * np.pi * q * C), color=BLUE); a.axvline(50, color=GREY, lw=1.2, ls=(0, (4, 4)))
    a.set_ylim(.15, 700); a.set_xlim(1, 2500); a.set_xticks([1, 10, 50, 1000], ['1', '10', '50', '1000']); a.set_yticks([1, 10, 100], ['1', '10', '100']); a.minorticks_off()
    a.text(1.4, 12, '$R = 10$ Ω', va='bottom'); a.text(330, 95, r'$\omega L$', color=RED, ha='right', fontsize=21); a.text(330, .9, r'$\dfrac{1}{\omega C}$', color=BLUE, ha='right', va='center', fontsize=21); return f

@fig('EE361/B01_impedance_triangle')
def impedance_triangle():
    f, ax = canvas(8, 7, (-1.2, 11), (-1.7, 9)); wire(ax, (0, 7.6), (1, 7.6)); wire(ax, (9.2, 7.6), (10, 7.6))
    ax.add_patch(Rectangle((1.4, 7.2), 2.6, .8, fc='white', ec=INK, lw=2.2)); wire(ax, (1, 7.6), (1.4, 7.6)); wire(ax, (4, 7.6), (5.6, 7.6)); x = np.linspace(0, 4, 400); ax.plot(5.6 + .7 * x, 7.6 + .45 * np.abs(np.sin(np.pi * x)), color=INK, lw=2.2); wire(ax, (8.4, 7.6), (9.2, 7.6))
    _t(ax, 2.7, 8.5, '$R = 8$ Ω'); _t(ax, 7, 8.5, r'$j\omega L = j6$ Ω', RED); [ax.plot(q, 7.6, 'o', mfc='white', mec=INK, ms=9, mew=2) for q in (0, 10)]
    ax.add_patch(Polygon([(1, 0), (8.2, 0), (8.2, 5.4)], fc='#f4f6fa', ec='none')); vec(ax, (1, 0), (8.2, 0), lw=3.4); vec(ax, (8.2, 0), (8.2, 5.4), color=RED, lw=3.4); vec(ax, (1, 0), (8.2, 5.4), color=BLUE, lw=3.4)
    ax.plot([7.8, 7.8, 8.2], [0, .4, .4], color=INK, lw=1.3); angle(ax, (1, 0), 1.7, 0, 36.87, r'$\theta$', rl=2.15); _t(ax, 4.6, -.55, '$R = 8$'); _t(ax, 8.5, 2.7, '$X = 6$', RED, ha='left'); _t(ax, 3.9, 3.35, '$|Z| = 10$', BLUE); _t(ax, 4.6, -1.35, r'$\theta = \tan^{-1}(6/8) = 36.9^\circ$'); return f

@fig('EE361/B01_rms_shapes')
def rms_shapes():
    """peak and rms of four waveforms"""
    f, axs = plt.subplots(2, 2, figsize=(9.4, 6.6), gridspec_kw=dict(hspace=.62, wspace=.2)); x = np.linspace(0, 2, 4001); D = .4
    S = (('Sinusoid', np.sin(2 * np.pi * x)), ('Square', np.where((x % 1 < .5) & (x < 2), 1., -1)), ('Triangle', 1 - 4 * np.abs((x + .25) % 1 - .5)), ('PWM, $D = 0.4$', np.where((x % 1 < D) & (x < 2), 1., 0)))
    for a, (n, y) in zip(axs.flat, S):
        r = np.sqrt(np.mean(y[:-1] ** 2)); print(n, r); a.plot(x, y, color=BLUE); a.plot([0, 2], [r, r], color=RED, lw=2, ls=(0, (6, 3))); _bare(a); axis(a, '', '$t$', x=(0, 2), y=(-1 if y.min() < 0 else 0, 1)); a.text(.1, 1.1, n, fontsize=18, fontweight='bold', transform=a.transAxes)
        a.text(1, 1.1, f'rms = {r:.2f} $V_p$', color=RED, ha='right', transform=a.transAxes)
    return f

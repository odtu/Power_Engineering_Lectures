from A03_h import *
from scipy.special import iv
from scipy.interpolate import PchipInterpolator
MU0 = 4e-7 * np.pi; HALO = dict(fc='white', ec='none', pad=1.2)

@fig('EE361/C2_skin_reason')
def skin_reason():
    """half of a round conductor, cut along its axis: current up, field into the page on the right, eddy loops, and the sum below"""
    f, ax = cv(-6.6, 8.2, -4.3, 7.6, .62); R = 3.6; cop = '#fbe3c8'; t = np.linspace(0, np.pi, 80)
    ax.add_patch(Polygon(np.c_[R * np.cos(t), 6 + .95 * np.sin(t)], fc='#fdf1e2', ec=INK, lw=1.8, zorder=1)); ax.add_patch(Rectangle((-R, 0), 2 * R, 6, fc=cop, ec=INK, lw=1.8, zorder=2)); ax.plot([0, 0], [-3.95, 6], color=GREY, lw=1.3, ls=(0, (9, 4, 2, 4)), zorder=3)
    for x in (-2.7, -.9, .9, 2.7): ar(ax, (x, .15), (x, 1.35), RED, 3.4, ms=22)
    T(ax, 4.1, .8, 'main current $I$, rising', RED, ha='left')
    for m in (1, -1):
        for y in (2.55, 4.7):
            q = np.linspace(0, 2 * np.pi, 120); ax.plot(m * 1.8 + 1.2 * np.cos(q), y + .82 * np.sin(q), color=PURPLE, lw=2.8, zorder=5)
            tip(ax, (m * 3.0, y - .3), (m * 3.0, y + .3), PURPLE, ms=22); tip(ax, (m * .6, y + .3), (m * .6, y - .3), PURPLE, ms=22)
            c = (m * 1.8, y); ax.add_patch(Circle(c, .27, fc='white', ec=GREEN, lw=2.4, zorder=6)); u = .19
            if m > 0: [ax.plot([c[0] - u, c[0] + u], [y - s * u, y + s * u], color=GREEN, lw=2.4, zorder=7) for s in (1, -1)]
            else: ax.add_patch(Circle(c, .09, fc=GREEN, ec='none', zorder=7))
    T(ax, 4.1, 4.95, 'field $H$ around the axis', GREEN, ha='left'); T(ax, 4.1, 4.3, r'$\odot$ out,  $\otimes$ into the page', GREEN, ha='left', fontsize=15); T(ax, 4.1, 2.75, 'eddy current $I_w$', PURPLE, ha='left'); T(ax, 4.1, 2.15, 'against the change of $H$', PURPLE, ha='left', fontsize=15)
    x = np.linspace(-1, 1, 400); k = (1 + 1j) * 3.2; J = np.abs(k / 2 * iv(0, k * np.abs(x)) / iv(1, k)); y0, s = -3.9, 1.15
    ax.fill_between(R * x, y0, y0 + s * J, color=RED, alpha=.16, lw=0); ax.plot(R * x, y0 + s * J, color=RED, lw=3); ax.plot([-R, R], [y0 + s] * 2, color=GREY, lw=1.8, ls=(0, (5, 4))); ar(ax, (-R - .5, y0), (R + .7, y0), INK, 1.5)
    for m in (1, -1): ax.plot([m * R] * 2, [y0, 0], color=GREY, lw=1.1, ls=(0, (3, 4)), zorder=1)
    T(ax, 4.6, y0 + s + .06, 'with direct current', GREY, ha='left', fontsize=15); T(ax, 4.6, y0 + s * J[-1] - .15, 'current density $J$', RED, ha='left'); T(ax, -4.0, -1.35, '$I_w$ adds', PURPLE, ha='right'); T(ax, -4.0, -3.0, 'in the middle\nit subtracts', PURPLE, ha='right'); ax.plot([-3.95, -.6], [-3.0, y0 + .55], color=PURPLE, lw=1.1); return f

def _coilcore(ax, ox, n, lines, z=2):
    """square core with a winding of n turns on the left limb and some flux lines"""
    W, H, q, D = 4.7, 4.9, 1.15, (.95, .65); solid(ax, [(ox, 0), (ox + W, 0), (ox + W, H), (ox, H)], [[(ox + q, q), (ox + W - q, q), (ox + W - q, H - q), (ox + q, H - q)]], D, z=z)
    for k in range(lines):
        o = q * (k + 1) / (lines + 1); a, b, c, d = ox + o, ox + W - o, o, H - o; ax.plot([a, b, b, a, a], [c, c, d, d, c], color=GREEN, lw=2.3, zorder=z + .15)
        ar(ax, (ox + W / 2 - .1, d), (ox + W / 2 + .25, d), GREEN, 2.3, z + .16, 16); ar(ax, (ox + W / 2 + .1, c), (ox + W / 2 - .25, c), GREEN, 2.3, z + .16, 16)
    e = coil3d(ax, ox, q, q + .12, H - q - .12, n, D, lw=4.4, lead=1.25, z=z); term(ax, *e); ar(ax, (e[1][0] + .15, e[1][1] + .35), (e[1][0] + 1.0, e[1][1] + .35), RED, 2.6); T(ax, e[1][0] + .5, e[1][1] + .8, '$i$', RED, fontsize=21); return e
@fig('EE361/C2_turns_question')
def turns_question():
    f, ax = cv(-1.7, 14.4, -1.7, 5.8, .62); _coilcore(ax, 0, 4, 0); _coilcore(ax, 8.3, 8, 0)
    for x, n, l in ((2.8, '$N$ turns', '$L$'), (11.1, '$2N$ turns, same core, same $i$', '?')): T(ax, x, -.5, n, fontsize=20)
    T(ax, 2.8, -1.25, 'inductance $L$', PURPLE, fontsize=21); T(ax, 11.1, -1.25, 'inductance ?', PURPLE, fontsize=21); return f
@fig('EE361/C2_turns_answer')
def turns_answer():
    f, ax = cv(-1.7, 14.4, -2.4, 5.8, .62); _coilcore(ax, 0, 4, 2); _coilcore(ax, 8.3, 8, 4)
    for x, a, b, c in ((2.8, r'$N$ turns: MMF $Ni$, flux $\Phi$', r'$\lambda = N\cdot\Phi$', '$L$'), (11.1, r'$2N$ turns: MMF $2Ni$, flux $2\Phi$', r'$\lambda = 2N\cdot 2\Phi = 4N\Phi$', '$4L$')): T(ax, x, -.45, a); T(ax, x, -1.15, b, GREEN, fontsize=20); T(ax, x, -1.95, c, PURPLE, fontsize=25)
    return f

def H_of(B): return B / (MU0 * 4000) + 400 * (B / 1.5) ** 15                                    # iron of the live page ac_excitation_explorer
@fig('EE361/C2_over_excitation')
def over_excitation():
    """flux (time to the right), B-H curve, current (time downwards): the current is read from the curve point by point"""
    f = plt.figure(figsize=(13, 7.6)); G = f.add_gridspec(2, 2, width_ratios=[1, 1.15], height_ratios=[1, 1.05], wspace=0, hspace=0); a, b, c, n = (f.add_subplot(G[k]) for k in ((0, 0), (0, 1), (1, 1), (1, 0)))
    t = np.linspace(0, 1.5, 1500); s = np.sin(2 * np.pi * t); Hm = 2150; cases = ((1.3, '#9aa0a8', '#9aa0a8', '100 % voltage'), (1.625, GREEN, RED, '125 % voltage'))
    for x in (a, b, c, n): x.spines[:].set_visible(False); x.set_xticks([]); x.set_yticks([])
    for x in (a, b): x.set_ylim(-1.95, 2.05)
    a.set_xlim(0, 1.62); b.set_xlim(-Hm * 1.1, Hm * 1.16); c.set_xlim(-Hm * 1.1, Hm * 1.16); c.set_ylim(1.62, -.02)
    B = np.linspace(-1.68, 1.68, 800); b.plot(H_of(B), B, color=INK, lw=3.2, zorder=4)
    for Bm, g, i, name in cases: a.plot(t, Bm * s, color=g, lw=3); c.plot(H_of(Bm * s), t, color=i, lw=3)
    ar(a, (0, 0), (1.6, 0), lw=1.4); ar(a, (0, -1.8), (0, 1.95), lw=1.4); ar(b, (-Hm * 1.05, 0), (Hm * 1.13, 0), lw=1.4); ar(b, (0, -1.8), (0, 1.95), lw=1.4); ar(c, (0, 0), (0, 1.58), lw=1.4); c.plot([-Hm, Hm], [0, 0], color=INK, lw=1.4)
    a.text(.05, 1.88, r'flux $\Phi$', color=GREEN, fontsize=21, va='center'); a.text(1.57, -.3, '$t$', ha='center', fontsize=19); b.text(90, 1.9, r'$\Phi$', color=GREEN, fontsize=21, va='center'); b.text(Hm * 1.08, -.33, '$i$', color=RED, ha='center', fontsize=21); c.text(-150, 1.55, '$t$', va='center', ha='right', fontsize=19)
    b.text(-Hm * 1.02, .52, 'characteristic\nof the core', va='center', ha='left', fontsize=18)
    from matplotlib.patches import ConnectionPatch
    for tm, col in ((.25, BLUE), (.12, PURPLE)):
        v = 1.625 * np.sin(2 * np.pi * tm); h = H_of(v); d = dict(color=col, lw=1.9, ls=(0, (5, 4)), zorder=6)
        a.plot([tm, 1.62], [v, v], **d); b.plot([-Hm * 1.1, h], [v, v], **d); b.plot([h, h], [v, -1.95], **d); c.plot([h, h], [-.02, tm], **d)
        for x, p in ((a, (tm, v)), (b, (h, v)), (c, (h, tm))): x.plot(*p, 'o', color=col, ms=10, zorder=8)
    a.text(.36, 1.79, '1', color=BLUE, fontsize=19, bbox=HALO, va='center'); b.text(H_of(1.625) - 40, 1.84, '2', color=BLUE, fontsize=19, va='center'); c.text(H_of(1.625) + 60, .33, '3', color=BLUE, fontsize=19, va='center')
    p1, p2 = H_of(1.3), H_of(1.625); c.text(1290, 1.12, 'current $i$', color=RED, fontsize=21, ha='center'); c.text(420, .47, f'peak {p2 / p1:.0f} times higher', color=RED, ha='left', va='center', bbox=HALO)
    n.set_xlim(0, 10); n.set_ylim(0, 10); n.plot([.6, 1.7], [7.2, 7.2], color='#9aa0a8', lw=4); n.text(2.1, 7.2, 'rated voltage: peak below the knee', va='center', fontsize=19); n.plot([.6, 1.7], [5.9, 5.9], color=GREEN, lw=4); n.plot([.6, 1.7], [5.6, 5.6], color=RED, lw=4); n.text(2.1, 5.75, '25 % more voltage: 25 % more flux', va='center', fontsize=19)
    n.text(.6, 3.9, 'Take the flux (1), go across to the curve (2),\ngo down and read the current (3).', va='center', fontsize=19, color=BLUE, linespacing=1.4); return f

@fig('EE361/C2_inductance_bias')
def inductance_bias():
    """L = N²A / (l/mu_d + g/mu0): slope of the B-H curve of the left picture, with a small air gap; scaled to 47 uH and to -30 % at 10 A"""
    q = np.array([(0, 0), (8, .04), (20, .17), (35, .5), (50, .85), (68, 1.11), (80, 1.25), (100, 1.36), (115, 1.43), (160, 1.53), (200, 1.59), (300, 1.665), (400, 1.7), (1000, 1.8), (3000, 1.93), (10000, 2.1), (30000, 2.19)]); P = PchipInterpolator(*q.T); H = np.linspace(20, 20000, 60000); B = P(H); gr = .002
    mu = np.maximum(P.derivative()(H) / MU0, 1); L = 1 / (1 / mu + gr); I = H + B * gr / MU0; w = 401; k = np.ones(w) / w; L0 = L[:200].max(); L = np.minimum.accumulate(L) / L0; j = np.argmin(abs(L - .7)); I = I / I[j] * 10; m = I < 22
    xs = np.linspace(0, 22, 500); y = np.interp(xs, I[m], L[m]); y = np.convolve(np.pad(y, 18, 'edge'), np.ones(37) / 37, 'valid'); y = y / y[0]; j = np.argmin(abs(y - .7)); xs = xs / xs[j] * 10; m = xs <= 20
    f, ax = plot(7.6, 6, 'DC bias current (A)', 'Inductance (µH)'); ax.plot(xs[m], 47 * y[m], color=PURPLE, lw=3.4); ax.set_xlim(0, 20); ax.set_ylim(0, 56); ax.set_xticks([0, 5, 10, 15, 20]); ax.set_yticks([0, 10, 20, 30, 40, 47])
    ax.plot([10, 10], [0, 51], color=INK, lw=1.8, ls=(0, (5, 4))); ax.plot([0, 10], [32.9, 32.9], color=GREY, lw=1.6, ls=(0, (5, 4))); ax.plot(10, 32.9, 'o', color=PURPLE, ms=11); ax.text(9.8, 53.2, 'Maximum value of allowable current', ha='center', va='center'); ax.text(.4, 30.6, '30 % less', color=GREY, va='center'); ax.text(13.6, 30, 'Inductance\ndecreases', color=PURPLE, va='center'); return f

@fig('EE361/C2_three_phase_magnetic_circuit')
def three_phase_magnetic_circuit():
    f, ax = cv(-1.6, 10.6, -1.35, 7.0, .66); X = (1.2, 4.7, 8.2); col = PHASE
    for y, s in ((0, 'lower yoke'), (6, 'upper yoke')): wire(ax, (X[0], y), (X[2], y), lw=5, color='#8a94a3'); T(ax, 2.95, y + (.45 if y else -.45), s, GREY)
    for x, k, c in zip(X, 'abc', col):
        wire(ax, (x, 0), (x, 1.1)); ax.add_patch(Circle((x, 1.75), .65, fc='white', ec=c, lw=3, zorder=5)); ar(ax, (x, 1.35), (x, 2.2), c, 3, ms=20); T(ax, x + .85, 1.75, f'$N i_{k}$', c, ha='left', fontsize=21)
        res(ax, (x, 2.4), (x, 4.6), L=1.3, h=.24, lw=2.6); T(ax, x + .45, 3.5, r'$\mathcal{R}_g$', ha='left', fontsize=21); wire(ax, (x, 4.6), (x, 6)); ar(ax, (x, 4.75), (x, 5.45), GREEN, 3.4, ms=24); T(ax, x + .35, 5.15, rf'$\Phi_{k}$', GREEN, ha='left', fontsize=22); dot(ax, (x, 0), (x, 6), color='#5d6673')
    ar(ax, (-.35, .15), (-.35, 5.85), PURPLE, 2.2); T(ax, -.95, 3, r'$\mathcal{F}$', PURPLE, fontsize=24); return f

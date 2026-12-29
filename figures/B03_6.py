from A03_h import *
DASH = (0, (5, 4)); MU0 = 4e-7 * np.pi

@fig('EE361/B03_two_coil_energy')
def two_coil_energy():
    """L11 = 2 H, L22 = 1 H, M = 0.8 H: raise i1 to 4 A in 1 s, then i2 to 3 A in 1 s"""
    L1, L2, M_ = 2., 1., .8; t = np.linspace(0, 2, 2001); i1 = np.clip(t, 0, 1) * 4; i2 = np.clip(t - 1, 0, 1) * 3; d1 = np.where(t < 1, 4., 0); d2 = np.where(t >= 1, 3., 0); p1 = i1 * (L1 * d1 + M_ * d2); p2 = i2 * (L2 * d2 + M_ * d1)
    print('energies', np.trapezoid(np.where(t < 1, p1, 0), t), np.trapezoid(np.where(t >= 1, p1, 0), t), np.trapezoid(p2, t), .5 * L1 * 16 + .5 * L2 * 9 + M_ * 12); f, axs = plt.subplots(3, 1, figsize=(7.6, 7.2), sharex=True, gridspec_kw=dict(hspace=.22))
    a, b, c = axs; a.plot(t, i1, color=RED); a.plot(t, i2, color=ORANGE); a.text(.45, 2.6, '$i_1$', color=RED, ha='right'); a.text(1.55, 2.3, '$i_2$', color=ORANGE, ha='right'); a.set_ylabel('Current (A)'); a.set_ylim(0, 4.6)
    k = t < 1; b.fill_between(t[k], p1[k], color=RED, alpha=.22, lw=0); b.fill_between(t[~k], p1[~k], color=PURPLE, alpha=.3, lw=0); b.plot(t[k], p1[k], color=RED); b.plot(t[~k], p1[~k], color=PURPLE); b.set_ylabel('$p_1$ (W)'); b.set_ylim(0, 36); b.text(.62, 4, r'$\frac{1}{2}L_{11}i_1^2$ = 16 J', ha='center', fontsize=16); b.text(1.5, 13, r'$M\,i_1 i_2$ = 9.6 J', ha='center', color=PURPLE)
    c.fill_between(t, p2, color=ORANGE, alpha=.25, lw=0); c.plot(t, p2, color=ORANGE); c.set_ylabel('$p_2$ (W)'); c.set_ylim(0, 12); c.text(1.44, 6.2, r'$\frac{1}{2}L_{22}i_2^2$ = 4.5 J', ha='right', fontsize=16); c.set_xlabel('Time (s)'); c.set_xlim(0, 2)
    for x in axs: x.spines[['top', 'right']].set_visible(False); x.axvline(1, color=GREY, ls=DASH, lw=1.2)
    return f

@fig('EE361/B03_mechanical_side')
def mechanical_side():
    f, ax = cv(-1.6, 11.4, -1.6, 4.3, .58); D = (.9, .62); solid(ax, [(4, 0), (6.8, 0), (6.8, 2.6), (4, 2.6)], (), D); T(ax, 5.4, 1.3, 'mass $m$')
    wire(ax, (0, -.3), (0, 3.4)); [wire(ax, (-.35, y), (0, y + .35), lw=1.4) for y in np.arange(-.3, 3.1, .42)]; wire(ax, (-.4, -.02), (10.6, -.02), lw=1.8)
    x = np.linspace(.6, 3.4, 13); y = 2 + .3 * np.array([0] + [1, -1] * 5 + [1, 0]); y[-2] = 2.3; wire(ax, (0, 2), (.6, 2), color=BLUE); ax.plot(x, y, color=BLUE, lw=2.4, solid_joinstyle='round', zorder=3); wire(ax, (3.4, 2), (4, 2), color=BLUE); T(ax, 2, 2.85, 'spring $k$', BLUE)
    P = PURPLE; wire(ax, (0, .8), (1.6, .8), color=P); wire(ax, (1.6, .5), (1.6, 1.1), color=P); wire(ax, (1.3, .4), (2.5, .4), (2.5, 1.2), (1.3, 1.2), color=P); wire(ax, (2.5, .8), (4, .8), color=P); T(ax, 3.2, .4, '$B$', P)
    ar(ax, (7.75, 1.8), (10.1, 1.8), GREEN, 3.6, 8, 24); T(ax, 9.0, 2.35, '$f_{mech}$', GREEN, fontsize=20); ar(ax, (9.9, .8), (7.75, .8), RED, 3, 8, 22); T(ax, 9.0, .35, '$f_{external}$', RED); ar(ax, (4.4, -.75), (6.6, -.75), lw=2); T(ax, 7.0, -.75, '$x$', fontsize=20); return f

@fig('EE361/B03_salient_torque')
def salient_torque():
    """L11 = 2 + 0.5 cos 2q, L22 = 1, M = 1.2 cos q (H); i1 = 4 A, i2 = 3 A"""
    q = np.linspace(-180, 180, 1441); r = np.radians(q); i1, i2 = 4, 3; Tr = -.5 * i1 ** 2 * np.sin(2 * r); Tm = -1.2 * i1 * i2 * np.sin(r); T_ = Tr + Tm; k = np.argmax(T_); print('max', T_[k], 'at', q[k], 'reluctance amp', .5 * i1 ** 2, 'mutual amp', 1.2 * i1 * i2); f, (a, b) = plt.subplots(2, 1, figsize=(7.8, 7), sharex=True, gridspec_kw=dict(hspace=.14, height_ratios=[1, 1.5]))
    for x in (a, b): x.spines[['top', 'right']].set_visible(False); x.grid(color=SOFT); x.set_axisbelow(True); x.axhline(0, color=INK, lw=1.1); x.set_xlim(-180, 180); x.set_xticks(range(-180, 181, 90))
    a.plot(q, 2 + .5 * np.cos(2 * r), color=PURPLE); a.plot(q, 0 * r + 1, color=GREY); a.plot(q, 1.2 * np.cos(r), color=GREEN); a.set_ylabel('Inductance (H)'); a.set_ylim(-1.5, 3); a.text(90, 1.68, '$L_{11}$', color=PURPLE, ha='center'); a.text(172, 1.18, '$L_{22}$', color=GREY, ha='right'); a.text(112, -.95, '$M$', color=GREEN, ha='right')
    b.plot(q, Tr, color=PURPLE, lw=2, ls=(0, (6, 3))); b.plot(q, Tm, color=GREEN, lw=2, ls=(0, (6, 3))); b.plot(q, T_, color=INK, lw=3); b.plot(q[k], T_[k], 'o', color=RED, ms=9); b.set_ylabel('Torque (N·m)'); b.set_xlabel(r'Rotor angle $\theta$ (degrees)'); b.set_ylim(-23, 23); b.text(q[k] + 14, T_[k], f'{T_[k]:.1f} N·m', color=RED, va='center'); b.text(150, 9.8, 'reluctance', color=PURPLE, ha='right'); b.text(-176, 14.5, 'mutual', color=GREEN) ; b.text(84, -18.5, 'sum', color=INK); return f

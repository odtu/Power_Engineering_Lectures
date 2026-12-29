from A03_h import *
DASH = (0, (5, 4))
@fig('EE361/B03_switch_control')
def switch_control():
    """L = Lmax cos 2 theta, S closed while dL/dtheta > 0"""
    q = np.linspace(-90, 270, 1441); r = np.radians(q); on = ((q % 180) >= 90) & (q < 269.9); f, axs = plt.subplots(3, 1, figsize=(8.6, 6.6), sharex=True, gridspec_kw=dict(hspace=.3, height_ratios=[1, .55, 1])); a, b, c = axs; T_ = -np.sin(2 * r)
    a.plot(q, np.cos(2 * r), color=PURPLE); a.set_ylabel(r'$L(\theta)$', color=PURPLE); b.fill_between(q, on * 1., step='mid', color=RED, alpha=.25, lw=0); b.step(q, on * 1., where='mid', color=RED); b.set_ylabel('$i$', color=RED); b.set_ylim(-.1, 1.3); c.plot(q, T_, color=GREY, ls=DASH, lw=1.6); c.fill_between(q, np.where(on, T_, 0), color=GREEN, alpha=.3, lw=0); c.plot(q, np.where(on, T_, 0), color=GREEN); c.set_ylabel('$T$', color=GREEN); c.set_xlabel(r'Rotor angle $\theta$'); 
    for x in (-45, 135): b.text(x, .5, 'S closed', ha='center', va='center')
    for x in (45, 225): b.text(x, .5, 'S open', ha='center', va='center', color=GREY)
    for x in axs: x.spines[['top', 'right', 'bottom']].set_visible(False); x.set_yticks([]); x.axhline(0, color=INK, lw=1.1); x.set_xlim(-90, 270); x.set_xticks([-90, 0, 90, 180, 270]); x.set_xticklabels(['-90°', '0', '90°', '180°', '270°']); x.tick_params(length=0); [x.axvline(k, color=GREY, lw=1, ls=(0, (2, 3))) for k in (0, 90, 180)]
    c.text(47, -.45, 'constant\ncurrent', color=GREY, ha='center', va='center', fontsize=15); return f

@fig('EE361/B03_mt2_flux_mmf')
def mt2_flux_mmf():
    F = 1910; p0, p1 = F / 475e3 * 1e3, F / 95e3 * 1e3; print('mWb', p0, p1, 'J', .5 * F * (p1 - p0) * 1e-3); f, ax = plot(8.4, 5.6, r'$\mathcal{F}$ (A)', r'$\Phi$ (mWb)'); x = np.array([0, 2250]); ax.fill([0, F, F], [0, p0, p1], color=GREEN, alpha=.3, lw=0); ax.plot(x, x / 475, color=GREY); ax.plot(x, x / 95, color=INK); ax.plot([F, F], [0, p1], color=RED, ls=DASH, lw=1.6); ax.plot([F, F], [p0, p1], 'o', color=INK, zorder=5)
    ar(ax, (F, p0), (F, p1 - .3), INK, 2.6); ax.plot([0, F], [p1, p1], color=GREY, ls=(0, (2, 3)), lw=1.2); ax.plot([0, F], [p0, p0], color=GREY, ls=(0, (2, 3)), lw=1.2); ax.text(1230, 7.6, r'$\Delta W_{mech}$ = 15.4 J', color=GREEN, ha='center', fontsize=18); ax.text(760, 11.2, 'final, gap 1.2 mm', color=INK, ha='right'); ax.text(1040, .55, 'initial, gap 6 mm', color=GREY, ha='left'); ax.set_xlim(0, 2250); ax.set_ylim(0, 24); ax.set_xticks([0, 500, 1000, 1500, 1910]); ax.set_yticks([0, 4.02, 10, 15, 20.1]); ax.set_yticklabels(['0', '4.02', '10', '15', '20.1']); return f

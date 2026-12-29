"""Package B02, part 6: EE361/23 permanent magnets. Magnet of the example: Br = 1.2 T, mu_rec = 1.05, 10 mm long."""
from B02_lib import *
BR, MR, LM = 1.2, 1.05, 10e-3
minus = lambda v, _=None: f'{v:g}'.replace('-', '\u2212')
def bh(ax):
    H = np.linspace(-BR / (MU0 * MR), 0, 50); ax.plot(H / 1e3, BR + MU0 * MR * H, color=BLUE, lw=3.4); ax.spines[['top', 'left']].set_visible(False); ax.spines['right'].set_visible(True); ax.yaxis.tick_right(); ax.yaxis.set_label_position('right'); ax.grid(color=SOFT); ax.set_axisbelow(True); ax.set_xlim(-960, 0); ax.set_ylim(0, 1.35); ax.xaxis.set_major_formatter(minus); ax.set_xlabel('$H_m$ (kA/m)'); ax.set_ylabel('$B_m$ (T)')

@fig('EE361/B02_magnet_circuit')
def magnet_circuit():
    f, ax = canvas(8.6, 6.6, (-3, 8.6), (-1.0, 7.4)); D = (1.1, .75); W, H, t = 6, 6, 1.4; g = .55; y0 = 2.7
    solid(ax, [(0, 0), (W, 0), (W, y0), (W - t, y0), (W - t, t), (0, t)], depth=D); solid(ax, [(0, t), (t, t), (t, H - t), (0, H - t)], depth=D, fc='#d9465c', top='#eb8b99', side='#b63a4c', z=2.3); solid(ax, [(0, H - t), (W - t, H - t), (W - t, y0 + g), (W, y0 + g), (W, H), (0, H)], depth=D, z=2.5)
    ax.add_patch(Polygon([(0, t), (t, t), (t, H / 2), (0, H / 2)], fc='#4f78bd', ec=INK, lw=1.6, zorder=2.45)); ax.add_patch(Polygon([(t, t), (t + D[0], t + D[1]), (t + D[0], H / 2 + D[1]), (t, H / 2)], fc='#3b5c94', ec=INK, lw=1.4, zorder=2.45)); ax.text(t / 2, 3.9, 'N', color='white', fontsize=24, fontweight='bold', ha='center', va='center', zorder=5); ax.text(t / 2, 2.1, 'S', color='white', fontsize=24, fontweight='bold', ha='center', va='center', zorder=5)
    m = t / 2; ax.plot([m, m, W - m, W - m], [H - t + .1, H - m, H - m, y0 + g], color=BLUE, lw=2.4, ls=(0, (6, 4)), zorder=4); ax.plot([W - m, W - m, m, m], [y0, m, m, t], color=BLUE, lw=2.4, ls=(0, (6, 4)), zorder=4); tip(ax, (3.2, H - m), (1, 0), BLUE, 20, 5); tip(ax, (2.8, m), (-1, 0), BLUE, 20, 5); ax.annotate('', (W - m, y0 - .05), (W - m, y0 + g + .05), arrowprops=dict(arrowstyle='-|>', color=BLUE, lw=2.4, mutation_scale=16, shrinkA=0, shrinkB=0), zorder=5)
    s = dict(arrowstyle='<|-|>', color=INK, lw=1.3, mutation_scale=12, shrinkA=0, shrinkB=0); ax.annotate('', (-.35, H - t), (-.35, t), arrowprops=s); ax.text(-.6, 3, '$l_m$ = 10 mm', ha='right', va='center'); note(ax, 'gap $g$', (W + .5, y0 + g / 2 + .3), (W + 1.9, y0 - .9), fontsize=20); ax.text(3.2, H + .33, 'ideal iron', ha='center', va='center', zorder=6); return f

@fig('EE361/B02_load_line')
def load_line():
    f, ax = plt.subplots(figsize=(8.4, 6)); bh(ax)
    for g, c, q in ((2, GREEN, (-265, 1.27)), (5, ORANGE, (-620, 1.27)), (10, RED, (-900, .98))):
        B = BR / (1 + MR * g / 10); Hm = -(BR - B) / (MU0 * MR); s = -MU0 * 10 / g; x = np.array([max(-960e3, 1.33 / s), 0]); ax.plot(x / 1e3, s * x, color=c, lw=2.4); ax.plot(Hm / 1e3, B, 'o', color=c, ms=11, zorder=5); print(g, B, Hm / 1e3); ax.annotate(f'{B:.2f} T', (Hm / 1e3, B), (0, 13), textcoords='offset points', color=c, va='bottom', ha='center', bbox=dict(fc='white', ec='none', pad=1)); ax.text(*q, f'$g$ = {g} mm', color=c, ha='center', va='center', bbox=dict(fc='white', ec='none', pad=1), fontsize=16)
    ax.text(-740, .13, 'magnet', color=BLUE, ha='center', va='center'); ax.text(-15, 1.24, '$B_r$', color=BLUE, ha='right', va='center', fontsize=20); return f

@fig('EE361/B02_magnet_source')
def magnet_source():
    d = circuit(fontsize=21); d.add(elm.SourceV().endpoints((0, 0), (0, 2.6)).label(r'$\mathcal{F}_m$', loc='top', color=RED)); d += elm.Resistor().endpoints((0, 2.6), (0, 5.2)).label(r'$\mathcal{R}_m$', loc='top'); d += (a := elm.Line().at((0, 5.2)).to((3.4, 5.2))); d += current(a, r'$\Phi$', BLUE, start=False); d += elm.Line().at((3.4, 5.2)).to((6, 5.2)); d += elm.Resistor().endpoints((6, 5.2), (6, 0)).label(r'$\mathcal{R}_g$', loc='bottom'); d += elm.Line().at((6, 0)).to((0, 0)); q = [(-1.6, -.5), (1.1, -.5), (1.1, 5.7), (-1.6, 5.7), (-1.6, -.5)]; [d.add(elm.Line().at(u).to(v).color('#d9465c').linestyle('--')) for u, v in zip(q[:-1], q[1:])]; d += elm.Label().at((-.25, 6.1)).label('magnet', color='#d9465c', halign='center'); return d
@fig('EE361/B02_magnet_coil')
def magnet_coil():
    """a 10 mm magnet and the winding with the same MMF, to scale"""
    F = BR * LM / (MU0 * MR); A = F / (5 * .5); a = np.sqrt(A); print('F', F, 'window mm2', A, 'side', a, 'loss density W/dm3', 2.1e-8 * (5e6) ** 2 * .5 / 1e3); f, ax = canvas(8.4, 5, (-8, 122), (-20, 74)); h = 36
    ax.add_patch(Rectangle((0, 12), h, 10, fc='#d9465c', ec=INK, lw=1.8)); ax.text(h / 2, 34, 'magnet', ha='center', va='center'); ax.text(h / 2, 2, '10 mm thick', ha='center', va='center'); x0 = 60; ax.add_patch(Rectangle((x0, 0), a, a, fc='#f6d9b0', ec=INK, lw=1.8)); n = 11; p = a / n; [ax.add_patch(Circle((x0 + p * (i + .5), p * (j + .5)), p * .42, fc=ORANGE, ec=INK, lw=.7)) for i in range(n) for j in range(n)]; ax.text(x0 + a / 2, a + 6, 'copper of a coil', ha='center', va='center'); ax.text(x0 + a / 2, -7, f'{a:.0f} mm $\\times$ {a:.0f} mm', ha='center', va='center'); ax.text(47, 16, '=', fontsize=30, ha='center', va='center'); return f

@fig('EE361/B02_energy_product')
def energy_product():
    f, (a, b) = plt.subplots(1, 2, figsize=(10.4, 5.6), sharey=True, gridspec_kw=dict(wspace=.3, width_ratios=[1.6, 1])); bh(a); Hc = BR / (MU0 * MR) / 1e3; a.add_patch(Rectangle((-Hc / 2, 0), Hc / 2, BR / 2, fc=ORANGE, alpha=.3, ec=ORANGE, lw=2)); a.plot(-Hc / 2, BR / 2, 'o', color=ORANGE, ms=11, zorder=5); a.annotate('$B_r/2$', (-Hc / 2, BR / 2), (-10, 8), textcoords='offset points', ha='right', color='#a85a00', fontsize=20); a.text(-Hc / 4, .3, 'area:\n273 kJ/m\u00b3', ha='center', va='center')
    B = np.linspace(0, BR, 200); P = B * (BR - B) / (MU0 * MR) / 1e3; b.plot(P, B, color=ORANGE, lw=3.2); b.plot(P.max(), BR / 2, 'o', color=ORANGE, ms=11); print('BHmax', P.max()); nocap(b); b.set_xlim(0, 310); b.set_xticks([0, 100, 200, 300]); b.set_xlabel('$|B_mH_m|$ (kJ/m\u00b3)'); [q.axhline(BR / 2, color=GREY, lw=1.1, ls=(0, (4, 4)), zorder=0) for q in (a, b)]; b.tick_params(labelleft=False); return f

@fig('EE361/B02_magnet_temperature')
def magnet_temperature():
    f, (a, b) = plt.subplots(2, 1, figsize=(8, 7), sharex=True, gridspec_kw=dict(hspace=.2))
    for n, c, al, be, T1 in (('NdFeB', BLUE, .11, .6, 150), ('Sm$_2$Co$_{17}$', RED, .03, .25, 300)):
        T = np.array([20, T1]); [q.plot(T, 100 - k * (T - 20), color=c, lw=3.2) for q, k in ((a, al), (b, be))]; print(n, [100 - k * 100 for k in (al, be)])
        for q, k in ((a, al), (b, be)): q.plot(120, 100 - k * 100, 'o', color=c, ms=9); q.annotate(f'{100 - k * 100:.0f} %', (120, 100 - k * 100), (8, 8), textcoords='offset points', color=c, va='bottom')
    [nocap(q) for q in (a, b)]; a.set_ylim(75, 107); b.set_ylim(0, 118); a.set_ylabel('$B_r$ (% of 20 \u00b0C)'); b.set_ylabel('$H_{ci}$ (% of 20 \u00b0C)'); b.set_xlabel('Magnet temperature (\u00b0C)'); a.set_xlim(20, 300); b.set_xticks([20, 60, 120, 180, 240, 300]); a.text(155, 84, 'NdFeB', color=BLUE, va='center'); a.text(240, 97, 'Sm$_2$Co$_{17}$', color=RED, va='center'); return f

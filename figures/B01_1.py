"""EE361/01 Introduction: energy conversion, power and energy, why the grid is AC"""
from kit import *
def _t(ax, x, y, s, color=INK, **kw): return ax.text(x, y, s, color=color, ha=kw.pop('ha', 'center'), va=kw.pop('va', 'center'), **kw)

@fig('EE361/B01_turkey_power')
def turkey_power():
    """installed, peak and average power; the average comes from the energy of one year"""
    f, ax = plt.subplots(figsize=(8.6, 6)); avg = 363e3 / 8760; V = [127, 55, avg]; ax.spines[:].set_visible(False); ax.set_yticks([]); ax.set_xticks([])
    for k, (v, n, c) in enumerate(zip(V, ('Installed capacity', 'Maximum demand', 'Average over the year'), (LIGHT, RED, ORANGE))):
        y = 2 - k; ax.barh(y, v, .46, color=c); ax.text(0, y + .33, n, va='bottom', fontsize=19); ax.text(v + 2, y, f'{v:.0f} GW', va='center', fontsize=21, fontweight='bold')
    ax.text(0, -.62, r'$\dfrac{363\ \mathrm{TWh}}{8760\ \mathrm{h}} = 41\ \mathrm{GW}$', fontsize=21, color=ORANGE, va='center'); ax.set_xlim(0, 158); ax.set_ylim(-.95, 2.75); print('average GW', avg, avg / 127); return f

@fig('EE361/B01_power_energy')
def power_energy():
    """power of a kitchen in one hour, and the energy that has flowed"""
    t = np.linspace(0, 60, 60001); p = .15 + 2.0 * ((t > 6) & (t < 10)) + 1.5 * ((t > 22) & (t < 46)); w = np.concatenate([[0], np.cumsum((p[1:] + p[:-1]) / 2 * np.diff(t))]) / 60
    f, (a, b) = plt.subplots(2, 1, figsize=(8.4, 6.8), sharex=True, gridspec_kw=dict(hspace=.22))
    a.plot(t, p, color=ORANGE); shade(a, t, p, color=ORANGE, alpha=.28); a.set_ylabel('Power (kW)', color=ORANGE); a.set_ylim(0, 2.7); a.set_yticks([0, 1, 2])
    a.text(8, 2.28, 'kettle', ha='center', color=ORANGE); a.text(34, 1.78, 'oven', ha='center', color=ORANGE); a.text(34, .8, 'area = energy', ha='center'); a.text(53, .3, 'fridge, lamps', ha='center', fontsize=15, color=GREY)
    b.plot(t, w, color=GREEN); b.set_ylabel('Energy (kWh)', color=GREEN); b.set_xlabel('Time (min)'); b.set_ylim(0, 1.05); b.set_xlim(0, 60.5); b.set_xticks(range(0, 61, 10)); b.set_yticks([0, .5, 1]); b.annotate(f'{w[-1]:.2f} kWh', (60, w[-1]), (-6, 8), textcoords='offset points', ha='right', color=GREEN, fontweight='bold')
    b.text(30, .62, 'slope = power', ha='center')
    for q in (a, b): q.spines[['top', 'right']].set_visible(False); q.grid(color=SOFT); q.set_axisbelow(True)
    print('kWh', w[-1]); return f


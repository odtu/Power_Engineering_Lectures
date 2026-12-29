"""EE361/01 Introduction: energy conversion, power and energy, why the grid is AC"""
from kit import *
def _t(ax, x, y, s, color=INK, **kw): return ax.text(x, y, s, color=color, ha=kw.pop('ha', 'center'), va=kw.pop('va', 'center'), **kw)

@fig('EE361/B01_energy_scope')
def energy_scope():
    """what each device converts: machine, transformer, converter"""
    f, ax = canvas(10.6, 8, (0, 13.2), (0, 10)); E, M = '#e9eff8', '#fbeadb'
    def row(y, l, r, cl=E, cr=E): box(ax, 0, y - .85, 3.2, 1.7, l, fill=cl); box(ax, 10, y - .85, 3.2, 1.7, r, fill=cr)
    row(8.1, 'Electrical\nenergy', 'Mechanical\nenergy', E, M); cylinder(ax, 7.5, 8.35, 8.1, .13, fc=STEEL_SIDE); cylinder(ax, 5.2, 7.4, 8.1, .95)
    vec(ax, (3.5, 9.35), (9.7, 9.35), 'Motor', RED, at=.5, off=(0, 14)); vec(ax, (9.7, 6.85), (3.5, 6.85), 'Generator', BLUE, at=.5, off=(0, -14)); _t(ax, 6.2, 8.1, 'machine', fontsize=16, zorder=9)
    row(4.6, 'Electrical\n$V_1$, 50 Hz', 'Electrical\n$V_2$, 50 Hz')
    for x, c in ((6.2, INK), (7.1, INK)): ax.add_patch(Circle((x, 4.6), .72, fc='none', ec=c, lw=2.4))
    wire(ax, (3.35, 4.6), (5.48, 4.6)); wire(ax, (7.82, 4.6), (9.85, 4.6), head=True); _t(ax, 6.65, 5.65, 'Transformer')
    row(1.7, 'Electrical\n$V_1$, $f_1$', 'Electrical\n$V_2$, $f_2$ or DC'); box(ax, 5.75, .85, 1.8, 1.7); wire(ax, (3.35, 1.7), (5.75, 1.7)); wire(ax, (7.55, 1.7), (9.85, 1.7), head=True)
    wire(ax, (5.95, 1.7), (6.3, 1.7)); wire(ax, (6.3, 1.7), (6.95, 2.15)); wire(ax, (7.0, 1.7), (7.35, 1.7)); _t(ax, 6.65, 2.98, 'Power electronics'); return f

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

@fig('EE361/B01_dc_transformer')
def dc_transformer():
    """voltage, flux and secondary voltage of a 1:1 transformer connected to DC and to AC at t = 0 (linear core, time constant L/R = 12 ms)"""
    f, axs = plt.subplots(3, 2, figsize=(9.6, 7.2), sharex=True, gridspec_kw=dict(hspace=.5, wspace=.24)); t = np.linspace(-12, 80, 4000); T = 12.; w = 2 * np.pi / 20
    on = t >= 0; D = (on * 1., on * (1 - np.exp(-np.maximum(t, 0) / T)), on * np.exp(-np.maximum(t, 0) / T))       # v1 = R i + dF/dt, F ~ i
    z = 60.; g = 1 / np.hypot(1, w * z); ph = np.arctan(w * z); F = g * np.sin(w * t - ph); v2 = z * w * g * np.cos(w * t - ph); A = (np.sin(w * t), F / g, v2)       # steady state, L/R = 60 ms
    for c, (S, name) in enumerate(((D, 'DC'), (A, 'AC'))):
        for r, (s, col, n) in enumerate(zip(S, (BLUE, GREEN, BLUE), ('$v_1$', r'$\Phi$', '$v_2$'))):
            a = axs[r, c]; a.spines[:].set_visible(False); a.set_xticks([]); a.set_yticks([]); a.plot(t[t >= 0] if c else t, s[t >= 0] if c else s, color=col); axis(a, n, '$t$', x=(0 if c else -12, 80), y=(0 if c == 0 else -1, 1), color=col)
        axs[0, c].set_title(name, fontsize=20, fontweight='bold', color=RED if not c else INK, pad=12)
    axs[1, 0].text(48, .5, 'flux constant', ha='center', color=GREEN); axs[2, 0].text(48, .32, 'no voltage', ha='center', color=BLUE); return f

@fig('EE361/B01_line_voltage')
def line_voltage():
    """the same 10 MW over the same line at two voltages; band widths to scale with the power"""
    f, ax = canvas(10, 7.4, (-.2, 13.4), (-.2, 9.6)); P, R = 10e6, 5.0
    for y, V in ((7.0, 15.4e3), (2.1, 154e3)):
        I = P / (np.sqrt(3) * V); L = 3 * I * I * R; k = .16; h, l = k * 10, k * L / 1e6; print(V, 'I', I, 'loss MW', L / 1e6, 'share', L / P)
        top = y + h / 2; ax.add_patch(Polygon([(3, top + l), (10.4, top), (10.4, top - h), (3, top - h)], fc='#dfe8f5', ec='none')); ax.add_patch(Polygon([(3, top + l), (10.4, top), (3, top)], fc=ORANGE, alpha=.55, ec='none'))
        box(ax, .3, y - 1.05, 2.7, 2.1 + (l if l > .1 else 0), 'Power\nplant', fill='white'); box(ax, 10.4, y - 1.05, 2.7, 2.1, 'City\n10 MW', fill='white')
        _t(ax, 6.7, y - .1, f'{V / 1e3:g} kV,  {I:.0f} A' if I > 100 else f'{V / 1e3:g} kV,  {I:.1f} A', BLUE, fontsize=22)
        _t(ax, 6.7, y + 1.75, 'loss 2.1 MW  (21 %)' if L > 1e6 else 'loss 0.021 MW  (0.21 %)', ORANGE, fontsize=20, fontweight='bold')
    _t(ax, 6.7, 5.05, 'same line, 5 Ω per phase', GREY); return f

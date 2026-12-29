from kit import *
# EE361/19: introduction to power electronics
def _clean(a): a.spines[:].set_visible(False); a.set_xticks([]); a.set_yticks([])
def _grid(n, w, h, **k):
    f, axs = plt.subplots(n, 1, figsize=(w, h), gridspec_kw=dict(hspace=.35, **k)); [_clean(a) for a in axs]; return f, axs

@fig('EE361/B05_sources')
def sources():
    """DC, single-phase and three-phase supply on the same scale"""
    f, axs = _grid(3, 8.4, 8.8); f.subplots_adjust(hspace=.5); t = np.linspace(0, 40, 1200); w = 2 * np.pi / 20
    axs[0].plot(t, 48 - 6 * (t / 40), color=BLUE); axs[0].set_ylim(0, 60)
    axs[1].plot(t, np.sqrt(2) * 230 * np.sin(w * t), color=BLUE); axs[1].plot(t, 0 * t + 230, color=GREY, lw=1.3, ls=(0, (5, 4)))
    for k, c in enumerate(PHASE): axs[2].plot(t, np.sqrt(2) * 230 * np.sin(w * t - k * 2 * np.pi / 3), color=c)
    for a, n, y in zip(axs, ('DC: battery, falls while it discharges', 'Single-phase AC: 230 V, 50 Hz', 'Three-phase AC: 3 × 230 V, shifted by 120°'), ((0, 60), (-340, 340), (-340, 340))):
        axis(a, '$v$', '$t$' if a is not axs[0] else 'hours', x=(0, 40), y=y); a.set_title(n, loc='left', fontsize=18, fontweight='bold', pad=10, x=.03)
    axs[1].text(40.4, 236, 'rms', color=GREY, va='bottom', ha='right', fontsize=15)
    axs[1].annotate('325 V', (5, 325), (7.6, 345), color=BLUE, fontsize=15, va='center')
    for a in axs[1:]: a.annotate('', (25, -395), (5, -395), arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=1.2, mutation_scale=11, shrinkA=0, shrinkB=0), annotation_clip=False); a.text(15, -420, '20 ms', ha='center', va='top', fontsize=15)
    return f

@fig('EE361/B05_outputs')
def outputs():
    """the four kinds of output voltage"""
    f, axs = _grid(4, 8.4, 9.2); t = np.linspace(0, 40, 3000); w = 2 * np.pi / 20
    a = axs[0]; a.plot(t, 0 * t + 1, color=BLUE); a.plot(t, 1.55 - .25 * np.sin(2 * np.pi * t / 33), color=GREY, lw=1.6, ls=(0, (5, 4))); a.text(39.8, 1.72, 'input', color=GREY, ha='right', fontsize=15); a.text(39.8, .92, 'output', color=BLUE, ha='right', va='top', fontsize=15)
    axs[1].plot(t, np.interp(t, [0, 6, 14, 22, 30, 34, 40], [.4, .4, 1, 1, .6, .6, .6]), color=BLUE)
    axs[2].plot(t, np.where(t < 20, 1, .5) * np.sin(w * t), color=BLUE)
    fr = np.interp(t, [0, 40], [25, 100]); ph = 2 * np.pi * np.cumsum(fr) * (t[1] - t[0]) * 1e-3; axs[3].plot(t, fr / 100 * np.sin(ph), color=BLUE)
    for q, n, y in zip(axs, ('Regulated DC: processor', 'Adjustable DC: DC motor, battery charger', 'AC, 50 Hz, variable magnitude: dimmer, heater', 'AC, variable frequency and magnitude: AC motor'), ((0, 1.8), (0, 1.1), (-1, 1), (-1, 1))):
        axis(q, '$v_o$', '$t$', x=(0, 40), y=y); q.set_title(n, loc='left', fontsize=18, fontweight='bold', pad=8, x=.03)
    return f

@fig('EE361/B05_blocks')
def blocks():
    """the four converters with their input and output"""
    f, axs = plt.subplots(4, 3, figsize=(9.6, 9), gridspec_kw=dict(hspace=.5, wspace=.12, width_ratios=[1, .8, 1])); t = np.linspace(0, 40, 2000); w = 2 * np.pi / 20
    ac, dc = np.sin(w * t), 0 * t + .75; hi = np.sin(6 * np.pi * t / 20); lo = np.sin(2 * np.pi * t / 40)
    rows = (('Rectifier', 'AC', 'DC', ac, dc), ('Inverter', 'DC', 'AC', dc, .8 * np.sin(2 * np.pi * t / 27)), ('DC/DC', 'DC', 'DC', dc, 0 * t + .35), ('AC/AC', 'AC', 'AC', hi, .75 * lo))
    for r, (n, i, o, a, b) in enumerate(rows):
        for c, y in ((0, a), (2, b)): q = axs[r, c]; _clean(q); q.plot(t, y, color=BLUE); axis(q, '', '', x=(0, 40), y=(-1, 1))
        q = axs[r, 1]; q.axis('off'); q.set_xlim(0, 4); q.set_ylim(0, 3); q.add_patch(Rectangle((1, .55), 2, 1.9, fc='white', ec=INK, lw=2)); q.plot([1, 3], [.55, 2.45], color=INK, lw=1.8)
        q.text(1.45, 1.95, i, ha='center', va='center', fontsize=18, fontweight='bold'); q.text(2.52, 1.02, o, ha='center', va='center', fontsize=18, fontweight='bold'); q.text(2, 2.62, n, ha='center', va='bottom', color=RED, fontsize=17)
        for x0, x1 in ((.1, 1), (3, 3.95)): q.annotate('', (x1, 1.5), (x0, 1.5), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.8, mutation_scale=16, shrinkA=0, shrinkB=0))
    return f

@fig('EE361/B05_efficiency')
def efficiency():
    """heat of a 100 kW converter against its efficiency"""
    f, ax = plot(7.6, 6, 'Efficiency (%)', 'Heat in the converter (kW)'); e = np.linspace(.88, .998, 300); ax.plot(100 * e, 100 * (1 / e - 1), color=ORANGE)
    for x, dx, dy, ha in ((.90, .35, .5, 'left'), (.95, .35, .5, 'left'), (.98, .35, .5, 'left'), (.99, -.35, -.55, 'right')):
        y = 100 * (1 / x - 1); ax.plot([100 * x], [y], 'o', color=RED, ms=9); ax.text(100 * x + dx, y + dy, f'{100*x:.0f} %: {y:.1f} kW', color=RED, ha=ha, va='center'); print(x, y)
    ax.set_xlim(88, 102); ax.set_ylim(0, 14); ax.set_xticks([88, 90, 92, 94, 96, 98, 100]); return f

@fig('EE361/B05_pv_circuit')
def pv_circuit():
    """one-diode model of a solar cell"""
    d = circuit(fontsize=20); S = PURPLE
    d += source_i((0, 0), (0, 3.4), '$I_{ph}$', loc='top', color=RED); d += elm.Line().at((0, 3.4)).to((2.6, 3.4)); d += elm.Dot().at((2.6, 3.4)); d += elm.Diode().endpoints((2.6, 3.4), (2.6, 0)); d += elm.Label().at((2.0, 1.7)).label('$D$', halign='right')
    d += elm.Arrow().at((3.05, 3.0)).to((3.05, 2.2)).color(RED); d += elm.Label().at((3.2, 2.6)).label('$I_D$', color=RED, halign='left', valign='center')
    d += elm.Line().at((2.6, 3.4)).to((4.8, 3.4)); d += elm.Dot().at((4.8, 3.4)); d += elm.Resistor().endpoints((4.8, 3.4), (4.8, 0)).color(S).label('$R_p$', loc='bottom', color=S)
    r = elm.Resistor().endpoints((4.8, 3.4), (7.9, 3.4)).color(S).label('$R_s$', color=S); d += r
    arrow(d, (7.9, 3.4), (8.8, 3.4), color=RED, label='$I$'); d += elm.Dot(open=True).at((9, 3.4)); d += elm.Dot(open=True).at((9, 0)); d += elm.Line().at((8.9, 0)).to((0, 0)); d += elm.Dot().at((2.6, 0)); d += elm.Dot().at((4.8, 0)); pm(d, (9, 2.9), (9, .5), '$V$'); return d

@fig('EE361/B05_pv_curves')
def pv_curves():
    """V-I and P-V curve of one cell, solved from the one-diode model with and without the parasitic resistors"""
    from scipy.optimize import brentq
    VT, n, Iph, Voc = .02569, 1.1, 9., .65; I0 = Iph / (np.exp(Voc / n / VT) - 1); v = np.linspace(0, Voc, 260)
    def cur(V, Rs, Rp): return brentq(lambda I: Iph - I0 * (np.exp(min((V + I * Rs) / n / VT, 60)) - 1) - (V + I * Rs) / Rp - I, -30, 10)
    f, (a, b) = plt.subplots(2, 1, figsize=(7.4, 7), sharex=True, gridspec_kw=dict(hspace=.16))
    for Rs, Rp, c, ls, lab in ((0, 1e9, GREY, (0, (5, 3)), 'ideal'), (6e-3, 5., None, '-', 'with $R_s$, $R_p$')):
        i = np.array([cur(x, Rs, Rp) for x in v]); a.plot(v, i, color=c or RED, ls=ls); b.plot(v, v * i, color=c or ORANGE, ls=ls); m = np.argmax(v * i); b.plot(v[m], v[m] * i[m], 'o', color=c or ORANGE, ms=8); a.plot(v[m], i[m], 'o', color=c or RED, ms=8); print(lab, 'Vmp %.3f Imp %.2f Pmp %.2f FF %.3f' % (v[m], i[m], v[m] * i[m], v[m] * i[m] / Voc / Iph)); M = v[m], i[m]
    for q in (a, b): q.spines[['top', 'right']].set_visible(False); q.grid(color=SOFT); q.set_ylim(0, None)
    a.set_ylabel('$I$ (A)', color=RED); b.set_ylabel('$P=V\\,I$ (W)', color=ORANGE); b.set_xlabel('$V$ (V)'); a.set_ylim(0, 10.6); a.set_xlim(0, .7); b.set_ylim(0, 5.9)
    a.text(.2, 9.35, 'ideal cell', color=GREY, ha='center'); a.text(.33, 6.6, 'with $R_s$ and $R_p$', color=RED, ha='center'); note(b, 'MPP', (M[0], M[0] * M[1]), (.4, 2.9), color=ORANGE); return f

@fig('EE361/B05_cable')
def cable():
    """current that is left for the load in a 400 kV cable, fed from one end"""
    C, V, I = .2e-6, 400e3 / np.sqrt(3), 1000; ic = 2 * np.pi * 50 * C * V; l0 = I / ic; print('Ic A/km', ic, 'l0', l0)
    f, ax = plot(7.8, 6, 'Cable length (km)', 'Current (A)'); l = np.linspace(0, l0, 400); ax.plot(l, np.sqrt(I**2 - (ic * l)**2), color=RED); ax.plot(l, ic * l, color=PURPLE, ls=(0, (6, 3))); ax.axhline(1000, color=BLUE)
    ax.set_xlim(0, 90); ax.set_ylim(0, 1150); ax.text(88, 1015, 'DC: always the full 1000 A', color=BLUE, ha='right', va='bottom'); ax.text(20, 780, 'AC: load current', color=RED, ha='center', va='center'); ax.text(33, 400, 'charging current', color=PURPLE, ha='left', va='center'); note(ax, f'{l0:.0f} km', (l0, 0), (79, 130), color=RED); return f

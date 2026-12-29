"""EE463/14 Other Converter Topologies"""
from kit import *
DASH = (0, (5, 4))
def _clean(*axs):
    for a in axs: a.spines[['top', 'right']].set_visible(False); a.grid(color=SOFT); a.set_axisbelow(True)

@fig('EE463/B11_12pulse_sum')
def pulse12_sum():
    """both bridge voltages and their sum, in units of V_LL (rms)"""
    w = np.linspace(0, 2 * np.pi, 7201); env = lambda s: np.max([np.sqrt(2) * np.cos(w - s - k * np.pi / 3) for k in range(6)], axis=0); a1, a2 = env(0), env(np.pi / 6); s = a1 + a2
    print('avg', a1.mean(), s.mean(), 'peak', s.max(), 'ripple 6', np.ptp(a1) / a1.mean(), '12', np.ptp(s) / s.mean()); f, a = plot(8.4, 6, '$\\omega t$', 'Voltage / $V_{LL}$'); x = np.degrees(w); a.plot(x, a1, color=RED); a.plot(x, a2, color=BLUE); a.plot(x, s, color=INK, lw=3.2)
    a.set_xlim(0, 360); a.set_ylim(0, 3.2); a.set_xticks(range(0, 361, 60)); a.set_xticklabels(['%d°' % k for k in range(0, 361, 60)]); a.axhline(s.mean(), color=GREY, lw=1.3, ls=DASH); a.text(180, 2.88, 'sum: average 2.70, ripple 3.4 %', ha='center', color=INK); a.text(180, 1.55, 'one bridge: average 1.35, ripple 14 %', ha='center', color=GREY); a.text(8, 1.0, 'star bridge', color=RED); a.text(130, 1.0, 'delta bridge', color=BLUE); return f

@fig('EE463/B11_harmonic_phasors')
def harmonic_phasors():
    """harmonic phasors of both bridge currents on the primary side"""
    f, ax = canvas(11.4, 3.6, (0, 16), (-1.75, 3.3))
    for k, (h, d) in enumerate(((1, 1), (5, -1), (7, -1), (11, 1), (13, 1))):
        x = 1.6 + 3.2 * k; ax.text(x, 2.85, '$h$ = %d' % h, ha='center', va='center', fontsize=20, fontweight='bold'); L = 1.3
        if d > 0: vec(ax, (x, -.6), (x, -.6 + L), color=RED); vec(ax, (x, -.6 + L), (x, -.6 + 2 * L), color=BLUE)
        else: vec(ax, (x - .16, .65), (x - .16, .65 + L), color=RED); vec(ax, (x + .16, .65), (x + .16, .65 - L), color=BLUE)
        ax.text(x, -1.3, 'add' if d > 0 else 'cancel', ha='center', va='center', color=INK if d > 0 else GREEN, fontweight='bold')
    return f

@fig('EE463/B11_pulse_spectra')
def pulse_spectra():
    """ideal line current spectra, amplitude 1/h"""
    f, axs = plt.subplots(4, 1, figsize=(8.4, 7.4), sharex=True, sharey=True, gridspec_kw=dict(hspace=.28))
    for a, p, c in zip(axs, (6, 12, 18, 24), (RED, ORANGE, BLUE, GREEN)):
        hs = [h for n in range(1, 400) for h in (n * p - 1, n * p + 1)]; thd = np.sqrt(sum(1 / h ** 2 for h in hs)); print(p, 'THD', thd); s = [h for h in hs if h < 51]; miss = [h for h in range(5, 50, 2) if h % 3 and h not in s]
        a.bar(miss, [100 / h for h in miss], width=.9, color='none', edgecolor=LIGHT, lw=1, ls=(0, (2, 2))); a.bar(s, [100 / h for h in s], width=.9, color=c); a.text(49.8, 17, '%d pulse: THD %.0f %%' % (p, thd * 100), ha='right', color=c, fontsize=19, fontweight='bold'); a.set_ylim(0, 24); a.set_yticks([0, 10, 20]); _clean(a); a.set_xticks([5, 7, 11, 13, 17, 19, 23, 25, 29, 31, 35, 37, 41, 43, 47, 49]); a.set_xlim(2, 50.5)
        for h in s[:2]: a.text(h, 100 / h + .8, str(h), ha='center', va='bottom', fontsize=14, color=c)
    axs[-1].set_xlabel('Harmonic order $h$'); f.text(.045, .5, 'Percent of the fundamental', rotation=90, va='center'); axs[-1].tick_params(axis='x', labelsize=12.5); return f

@fig('EE463/B11_hvdc_link')
def hvdc_link():
    d = circuit(fontsize=19); ln = lambda *p: [d.add(elm.Line().at(a).to(b)) for a, b in zip(p[:-1], p[1:])]
    for x, n in ((2.2, 'Rectifier'), (12.8, 'Inverter')): block(d, (x, 1.6), 2.6, 3.6, n)
    for x, s in ((2.2, 1), (12.8, -1)):
        X = x - s * 1.3; ln((X, 1.6), (X - s * .7, 1.6)); d += elm.Label().at((X - s * 1.25, 1.6)).label('ac', halign='center', valign='center')
        for k in (-1, 0, 1): ln((X - s * .42 + .05 * k * 2 - .08, 1.4), (X - s * .42 + .05 * k * 2 + .08, 1.8))
    w = elm.Line().at((3.5, 3)).to((5.1, 3)); d += w; d += elm.CurrentLabelInline(direction='in', start=True, ofst=-.7).at(w).label('$I_d$', color=RED).color(RED); d += elm.Inductor2(loops=4).endpoints((5.1, 3), (7.3, 3)).label('$L_d$'); d += elm.Resistor().endpoints((7.3, 3), (9.9, 3)).color(PURPLE).label('$R_{line}$', color=PURPLE); ln((9.9, 3), (11.5, 3)); ln((3.5, .2), (11.5, .2)); pm(d, (4.3, 2.4), (4.3, .8), '$V_{dr}$'); pm(d, (10.7, 2.4), (10.7, .8), '$V_{di}$'); d += elm.Label().at((7.5, 1.3)).label('dc line or cable', color=GREY, halign='center', valign='center'); return d

@fig('EE463/B11_hvdc_cost')
def hvdc_cost():
    x = np.linspace(0, 1200, 10); f, a = plot(8, 5.2, 'Length of an overhead line (km)', 'Total cost'); a.plot(x, 1 + x / 350, color=RED); a.plot(x, 2 + x / 700, color=BLUE); a.set_yticks([]); a.set_xlim(0, 1200); a.set_ylim(0, 4.8); a.plot(700, 3, 'o', color=INK, ms=9); a.plot([700, 700], [0, 3], color=GREY, lw=1.3, ls=DASH); a.text(720, .25, 'break-even at\n600 to 800 km', va='bottom'); a.text(860, 3.9, 'ac', color=RED, ha='right', fontsize=21); a.text(1080, 3.05, 'dc', color=BLUE, fontsize=21); a.text(25, 2.75, 'converter stations', color=BLUE, rotation=0); a.text(25, .55, 'substations', color=RED); return f

@fig('EE463/B11_series_string')
def series_string():
    d = circuit(fontsize=19); S = PURPLE; ln = lambda *p, c=INK: [d.add(elm.Line().at(a).to(b).color(c)) for a, b in zip(p[:-1], p[1:])]; h = 2.9
    for k, n in enumerate(('$V_1$', '$V_2$', '$V_n$')):
        y = -k * (h + (.0)) - (1.0 if k == 2 else 0); ln((0, y), (0, y - .5)); d += elm.SCR().endpoints((0, y - .5), (0, y - 2.4)); ln((0, y - 2.4), (0, y - h)); ln((0, y - .25), (2.2, y - .25), c=S); d += elm.Resistor().endpoints((2.2, y - .25), (2.2, y - 2.65)).color(S).label('$R$', loc='bottom', color=S); ln((2.2, y - 2.65), (0, y - 2.65), c=S); ln((2.2, y - .25), (4.4, y - .25), c=S); d += elm.Resistor().endpoints((4.4, y - .25), (4.4, y - 1.5)).color(S); d += elm.Capacitor().endpoints((4.4, y - 1.5), (4.4, y - 2.65)).color(S); ln((4.4, y - 2.65), (2.2, y - 2.65), c=S)
        for x in (0, 2.2): [d.add(elm.Dot().at((x, y - q)).color(S)) for q in (.25, 2.65)]
        pm(d, (-1.7, y - .5), (-1.7, y - 2.4), n)
    y = -2 * h; [d.add(elm.Dot(radius=.05).at((0, y - q))) for q in (.25, .5, .75)]; d += elm.Dot(open=True).at((0, .1)); d += elm.Dot(open=True).at((0, -3 * h - 1.1)); d += elm.Label().at((2.2, .35)).label('dc sharing', color=S, halign='center', fontsize=17); d += elm.Label().at((4.9, .35)).label('switching', color=S, halign='center', fontsize=17); return d

@fig('EE463/B11_frequency_conversion')
def frequency_conversion():
    """two ways from 50 Hz to a low frequency"""
    f, ax = canvas(10.4, 6.4, (0, 13), (0, 8)); t = np.linspace(0, 1, 300)
    def s(x, y, n, c): ax.plot(x + 1.5 * t, y + .55 * np.sin(2 * np.pi * n * t), color=c, lw=2.2)
    ax.text(0, 7.6, 'With a dc link', fontweight='bold', fontsize=19, va='center'); s(.1, 5.6, 4, BLUE); wire(ax, (1.8, 5.6), (2.6, 5.6), head=True); box(ax, 2.6, 4.8, 2.1, 1.6, 'rectifier'); wire(ax, (4.7, 6.1), (7.9, 6.1)); wire(ax, (4.7, 5.1), (7.9, 5.1)); wire(ax, (6.3, 6.1), (6.3, 5.7)); wire(ax, (6.3, 5.5), (6.3, 5.1)); wire(ax, (5.95, 5.7), (6.65, 5.7), lw=3.4); wire(ax, (5.95, 5.5), (6.65, 5.5), lw=3.4); ax.text(6.3, 6.35, 'dc link', ha='center', va='bottom', color=PURPLE); box(ax, 7.9, 4.8, 2.1, 1.6, 'inverter'); wire(ax, (10, 5.6), (10.8, 5.6), head=True); s(11.1, 5.6, 1, RED)
    ax.text(0, 3.3, 'Cycloconverter', fontweight='bold', fontsize=19, va='center'); s(.1, 1.4, 4, BLUE); wire(ax, (1.8, 1.4), (2.6, 1.4), head=True); box(ax, 2.6, .35, 7.4, 2.1); box(ax, 3.0, .75, 2.9, 1.3, 'converter P', color=RED, lw=1.5); box(ax, 6.7, .75, 2.9, 1.3, 'converter N', color=BLUE, lw=1.5); wire(ax, (10, 1.4), (10.8, 1.4), head=True); s(11.1, 1.4, 1, RED); return f

@fig('EE463/B11_cyclo_alpha')
def cyclo_alpha():
    """firing angle of converter P for full and half output voltage"""
    w = np.linspace(0, 360, 1000); f, (a, b) = plt.subplots(2, 1, figsize=(8, 6.8), sharex=True, gridspec_kw=dict(hspace=.16, height_ratios=[1, 1.35]))
    for r, c in ((.9, RED), (.5, BLUE)): y = r * np.sin(np.radians(w)); a.plot(w, y, color=c); al = np.degrees(np.arccos(y)); b.plot(w, al, color=c); print(r, al.min(), al.max()); b.text(90, al.min() - 4, '%.0f°' % al.min(), ha='center', va='top', color=c); b.text(270, al.max() + 3, '%.0f°' % al.max(), ha='center', va='bottom', color=c)
    a.set_ylabel('$v_o\\,/\\,V_{d0}$'); b.set_ylabel('Firing angle $\\alpha_P$'); b.set_xlabel('Output phase $\\omega_o t$'); b.set_ylim(0, 180); b.set_yticks([0, 45, 90, 135, 180]); b.set_yticklabels(['0°', '45°', '90°', '135°', '180°']); b.set_xticks([0, 90, 180, 270, 360]); b.set_xticklabels(['0°', '90°', '180°', '270°', '360°']); b.set_xlim(0, 360); a.set_ylim(-1.1, 1.1); _clean(a, b); b.axhline(90, color=GREY, lw=1.2, ls=DASH); a.text(195, .8, '$r$ = 0.9', color=RED, va='center'); a.text(195, .42, '$r$ = 0.5', color=BLUE, va='center'); return f

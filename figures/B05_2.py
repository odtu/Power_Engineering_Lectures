from kit import *
# EE361/20: introduction to rectifiers
def _ax(w=8, h=5):
    f, a = plt.subplots(figsize=(w, h)); a.spines[:].set_visible(False); a.set_xticks([]); a.set_yticks([]); return f, a
GR = GREEN

@fig('EE361/B05_half_average')
def half_average():
    """half-wave rectifier: the area of one half wave spread over the whole period"""
    f, a = _ax(8.4, 5.4); t = np.linspace(0, 4 * np.pi, 1600); v = np.sin(t); a.plot(t, v, color=GREY, lw=1.6, ls=(0, (5, 4))); a.plot(t, np.maximum(v, 0), color=BLUE); m = 1 / np.pi
    k = t <= np.pi; shade(a, t[k], v[k], color=BLUE); a.add_patch(Rectangle((0, 0), 2 * np.pi, m, fc=GR, alpha=.18, ec='none')); a.plot([0, 4 * np.pi], [m, m], color=GR, ls=(0, (7, 4)))
    axis(a, '', '', x=(0, 4 * np.pi), y=(-1, 1)); a.text(4.2 * np.pi, .06, '$\\theta$', ha='center'); [a.annotate(n, (k * np.pi, 0), ((-4, -5) if k % 2 else (5, -5)), textcoords='offset points', ha='right' if k % 2 else 'left', va='top') for k, n in ((1, '$\\pi$'), (2, '$2\\pi$'), (3, '$3\\pi$'), (4, '$4\\pi$'))]; ymark(a, 1, '$\\sqrt{2}\\,V_s$'); ymark(a, m, '$V_o$', color=GR); a.text(1.57, 1.06, '$v_o$', color=BLUE, ha='center'); a.text(4.71, -.9, '$v_s$', color=GREY, ha='center')
    a.text(1.57, .6, 'area\n$2\\sqrt{2}\\,V_s$', color=BLUE, ha='center', va='center'); a.text(4.71, .15, 'same area', color=GR, ha='center', va='center'); return f

@fig('EE361/B05_three_values')
def three_values():
    """peak, rms and average of the rectified 230 V"""
    f, a = _ax(8.4, 5.4); t = np.linspace(0, 2 * np.pi, 1000); V = 230 * np.sqrt(2); v = V * abs(np.sin(t)); a.plot(t, v, color=BLUE); k = t <= np.pi; shade(a, t[k], v[k], color=BLUE)
    axis(a, '$v_o$ (V)', '$\\theta$', x=(0, 2 * np.pi), y=(0, V)); xmarks(a, {np.pi: '$\\pi$', 2 * np.pi: '$2\\pi$'})
    for y, n, c in ((V, 'peak 325 V', BLUE), (230, 'rms 230 V', INK), (.9 * 230, 'average 207 V', GR)): a.plot([0, 2 * np.pi * 1.0], [y, y], color=c, lw=1.8, ls=(0, (6, 4))); a.text(2 * np.pi + .12, y + (0 if y > 300 else 9 if y > 220 else -9), n, color=c, ha='left', va='center')
    a.text(1.57, 100, 'area $2\\sqrt{2}\\,V_{ph}$', ha='center', color=BLUE); a.set_xlim(-.1, 8.4); return f

@fig('EE361/B05_real_bridge')
def real_bridge():
    """12 V bridge with real diodes, resistive load"""
    f, a = _ax(8, 5.4); t = np.linspace(0, 2 * np.pi, 3000); Vm = 12 * np.sqrt(2); v = Vm * abs(np.sin(t)); o = np.maximum(v - 2, 0); a.plot(t, v, color=GREY, ls=(0, (5, 4)), lw=1.8); a.plot(t, o, color=BLUE); a.fill_between(t, o, v, color=PURPLE, alpha=.2, lw=0)
    mi, mr = v[:-1].mean(), o[:-1].mean(); print('ideal', mi, 'real', mr); axis(a, '$v_o$ (V)', '$\\theta$', x=(0, 2 * np.pi), y=(0, Vm)); xmarks(a, {np.pi: '$\\pi$', 2 * np.pi: '$2\\pi$'})
    for y, n, c in ((mi, f'ideal: {mi:.1f} V', GREY), (mr, f'real: {mr:.1f} V', GR)): a.plot([0, 2 * np.pi], [y, y], color=c, lw=1.8, ls=(0, (7, 4))); a.text(2 * np.pi + .12, y, n, color=c, va='center')
    a.annotate('$2V_F$', (1.57, Vm - 1), (2.75, Vm - .2), color=PURPLE, va='center', ha='center', arrowprops=dict(arrowstyle='-', color=PURPLE, lw=1.2)); a.set_xlim(-.1, 8.3); return f

@fig('EE361/B05_bridge_path')
def bridge_path():
    """conducting path of the bridge, each diode with its forward voltage"""
    d = circuit(fontsize=19); S = PURPLE
    d += elm.SourceSin().endpoints((0, 0), (0, 4)).label('$v_s$', loc='top', color=BLUE)
    for y, n, r in ((4, '$D_1$', 0), (0, '$D_4$', 1)):
        a, b, c = (0, 3.0, 5.2) if not r else (5.2, 2.2, 0); g = 1 if not r else -1; q = (b + c) / 2; d += elm.Diode().endpoints((a, y), (b, y)).label(n, loc='top' if not r else 'bottom')
        d += elm.Line().at((b, y)).to((q - .1 * g, y)).color(S); d += elm.Line().at((q + .1 * g, y)).to((c, y)).color(S)
        d += elm.Line().at((q - .1 * g, y - .5)).to((q - .1 * g, y + .5)).color(S); d += elm.Line().at((q + .1 * g, y - .25)).to((q + .1 * g, y + .25)).color(S).linewidth(4)
        d += elm.Label().at((q, y + .95 * g)).label('$V_F$', color=S, halign='center', valign='center'); d += elm.Label().at((q - .5 * g, y + .4 * g)).label('+', color=S, halign='center', valign='center')
    d += elm.Line().at((5.2, 4)).to((6.4, 4)); d += elm.Resistor().endpoints((6.4, 4), (6.4, 0)); d += elm.Line().at((6.4, 0)).to((5.2, 0)); pm(d, (7.2, 3.3), (7.2, .7), '$v_o$'); d += elm.Label().at((5.75, 2)).label('$R$', halign='right'); arrow(d, (5.4, 4.45), (6.5, 4.45), color=RED, label='$i$'); return d

@fig('EE361/B05_capacitor')
def capacitor():
    """bridge with capacitor and resistive load on 230 V, solved in time (source resistance 0.5 ohm)"""
    V, w, C, R, Rs = 230 * np.sqrt(2), 100 * np.pi, 470e-6, 200., .5; h = 2e-6; t = np.arange(0, .2, h); vs = V * abs(np.sin(w * t)); vo = np.zeros_like(t); i = np.zeros_like(t); vo[0] = 300
    for k in range(len(t) - 1): i[k] = max(0, (vs[k] - vo[k]) / Rs); vo[k + 1] = vo[k] + h * (i[k] - vo[k] / R) / C
    m = t >= .16; t, vs, vo, i = (t[m] - .16) * 1e3, vs[m], vo[m], i[m]; print('avg', vo.mean(), 'pp', np.ptp(vo), 'peak i', i.max(), 'avg i', i[:-1].mean(), 'load', (vo / R).mean(), 'rms i', np.sqrt((i**2).mean()), 'cond deg', (i[:-1] > 0).mean() * 180, 'estimate', (vo / R).mean() / (100 * C), 'pf', (vs * i).mean() / 230 / np.sqrt((i**2).mean()))
    f, (a, b) = plt.subplots(2, 1, figsize=(8, 6.6), sharex=True, gridspec_kw=dict(hspace=.2, height_ratios=[1.35, 1]))
    a.plot(t, vs, color=GREY, lw=1.6, ls=(0, (5, 4))); a.plot(t, vo, color=BLUE); b.plot(t, i, color=RED); shade(b, t, i); b.axhline((vo / R).mean(), color=INK, lw=1.6, ls=(0, (7, 4)))
    for q in (a, b): q.spines[['top', 'right']].set_visible(False); q.grid(color=SOFT); q.set_axisbelow(True); q.set_xlim(0, 40)
    a.set_ylim(0, 390); a.set_ylabel('$v_o$ (V)', color=BLUE); b.set_ylabel('diode current (A)', color=RED); b.set_xlabel('Time (ms)'); a.text(20, 345, '$v_o$', color=BLUE, ha='center'); a.text(25, 90, '$|v_s|$', color=GREY, ha='center'); b.text(9.4, (vo / R).mean() + .4, f'load {(vo/R).mean():.2f} A', ha='center', va='bottom'); return f

@fig('EE361/B05_sixty')
def sixty():
    """one of the six equal pieces of the three-phase bridge output"""
    f, a = _ax(8.4, 5.6); t = np.radians(np.linspace(-100, 100, 1600)); env = np.max([np.cos(t - k * np.pi / 3) for k in range(-3, 4)], 0)
    for k in (-1, 0, 1): y = np.cos(t - k * np.pi / 3); a.plot(np.degrees(t), np.where(y > 0, y, np.nan), color=LIGHT, lw=1.6)
    a.plot(np.degrees(t), env, color=BLUE); g = np.linspace(-30, 30, 200); shade(a, g, np.cos(np.radians(g)), color=BLUE, alpha=.22); m = 3 / np.pi; a.plot([-100, 100], [m, m], color=GR, lw=1.8, ls=(0, (7, 4)))
    s = dict(arrowstyle='-|>', color=INK, lw=1.4, mutation_scale=15, shrinkA=0, shrinkB=0); a.annotate('', (110, 0), (-104, 0), arrowprops=s); a.annotate('', (0, 1.22), (0, 0), arrowprops=s); a.text(108, -.03, '$\\theta$', va='top', ha='center'); a.text(-4, 1.21, '$v_o$', ha='right', va='top')
    for x, n in ((-30, '$-\\pi/6$'), (30, '$\\pi/6$')): a.plot([x, x], [0, .866], color=GREY, lw=1.2, ls=(0, (4, 4))); a.text(x, -.03, n, ha='center', va='top')
    note(a, '$\\sqrt{2}\\,V_{l-l}$', (1, 1), (33, 1.15)); a.text(103, m, '$V_{DC}$', color=GR, va='center'); a.text(0, .45, 'one piece:\n$\\sqrt{2}\\,V_{l-l}\\cos\\theta$', color=BLUE, ha='center', va='center', bbox=dict(fc='white', ec='none', alpha=.75, pad=2)); a.set_xlim(-106, 122); a.set_ylim(-.14, 1.25); return f

@fig('EE361/B05_three_rectifiers')
def three_rectifiers():
    """output of the three rectifiers on 230 V phase voltage, over one grid period"""
    f, axs = plt.subplots(1, 3, figsize=(15, 4), sharey=True, gridspec_kw=dict(wspace=.12)); t = np.linspace(0, 20, 2001); w = 2 * np.pi / 20; V = 230 * np.sqrt(2)
    y = [V * np.maximum(np.sin(w * t), 0), V * abs(np.sin(w * t)), 400 * np.sqrt(2) * np.max([np.cos(w * t - k * np.pi / 3) for k in range(6)], 0)]
    for a, v, n in zip(axs, y, ('Half-wave', 'Bridge', 'Three-phase bridge')):
        a.spines[:].set_visible(False); a.set_xticks([]); a.set_yticks([]); m = v[:-1].mean(); print(n, m, 'ripple rms/avg', np.sqrt((v[:-1]**2).mean() - m * m) / m); a.plot(t, v, color=BLUE); shade(a, t, v, color=BLUE, alpha=.13); a.plot([0, 20], [m, m], color=GR, ls=(0, (7, 4)))
        axis(a, '$v_o$' if a is axs[0] else '', '', x=(0, 20), y=(0, 566)); a.set_title(n, fontsize=21, fontweight='bold', pad=4); xmarks(a, {20: '20 ms'}); a.text(15 if m < 150 else 10, m - 50 if m > 300 else m + 10, f'{m:.0f} V', color=GR, ha='center', va='top' if m > 300 else 'bottom', fontsize=20, bbox=dict(fc='white', ec='none', alpha=.7, pad=1.5))
    return f

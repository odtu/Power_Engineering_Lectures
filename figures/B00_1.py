from kit import *

def _edges(tr, tf, T=(0, 1, 3, 4.6)):
    """switch current and voltage of a clamped inductive load: i rises, then v falls; at turn-off v rises, then i falls"""
    t0, a, b, e = T
    ti = [t0, a, a + tr, b + tf, b + 2 * tf, e]; i = [0, 0, 1, 1, 0, 0]
    tv = [t0, a + tr, a + 2 * tr, b, b + tf, e]; v = [1, 1, .07, .07, 1, 1]
    t = np.linspace(t0, e, 6000); return t, np.interp(t, ti, i), np.interp(t, tv, v)

@fig('EE463/B00_practical_switch')
def practical_switch():
    """ideal against real switching waveforms, with the losses"""
    f, axs = plt.subplots(3, 2, figsize=(10.4, 7.4), sharex=True, gridspec_kw=dict(hspace=.42, wspace=.16, height_ratios=[1, 1, 1.15]))
    for c, (tr, name) in enumerate(((.0005, 'Ideal'), (.34, 'Practical'))):
        t, i, v = _edges(tr, tr)
        if not c: v = np.where(v < .5, 0, 1.); i = np.where(i < .5, 0, 1.)
        p = v * i if c else 0 * t
        for a in axs[:, c]: a.spines[:].set_visible(False); a.set_xticks([]); a.set_yticks([])
        a, b, q = axs[:, c]
        a.plot(t, v, color=BLUE); axis(a, '$v$', '$t$', y=(0, 1)); b.plot(t, i, color=RED); axis(b, '$i$', '$t$', y=(0, 1)); q.plot(t, p, color=ORANGE); axis(q, '$p=v\\,i$', '$t$', y=(0, 1))
        a.set_title(name, fontsize=20, fontweight='bold', color=INK if not c else RED, pad=16)
        if c:
            shade(q, t, p, color=ORANGE, alpha=.3); s = 15
            a.annotate('$V_{on}$', (2.34, .07), (2.34, .5), ha='center', arrowprops=dict(arrowstyle='-', color=BLUE, lw=1.1), color=BLUE, fontsize=s + 2)
            b.annotate('leakage', (.35, .0), (.5, .42), ha='center', arrowprops=dict(arrowstyle='-', color=RED, lw=1.1), color=RED, fontsize=s)
            for x, n, y in ((1.34, '$E_{on}$', .95), (3.34, '$E_{off}$', .95)): q.text(x + .1, y, n, color=ORANGE, fontsize=s + 3, ha='left', va='center')
            q.annotate('$V_{on}I$', (2.34, .07), (2.34, .4), ha='center', arrowprops=dict(arrowstyle='-', color=ORANGE, lw=1.1), color=ORANGE, fontsize=s)
            for x0 in (1, 3): [r.axvspan(x0, x0 + .68, color=GREY, alpha=.13, lw=0) for r in (a, b, q)]
            q.annotate('$t_{on}$', (1.34, 0), (0, -6), textcoords='offset points', ha='center', va='top', fontsize=s + 1); q.annotate('$t_{off}$', (3.34, 0), (0, -6), textcoords='offset points', ha='center', va='top', fontsize=s + 1)
        else: q.text(2.3, .42, 'no loss', color=GREY, ha='center', fontsize=16)
    return f

@fig('EE463/B00_switch_parasitics')
def switch_parasitics():
    """the switching cell with its parasitic elements"""
    d = circuit(fontsize=18); S = PURPLE
    d += elm.Capacitor().endpoints((0, 7.6), (0, 0)).label('$V_d$', loc='top', color=BLUE)
    d += elm.Line().at((0, 7.6)).to((1, 7.6)); d += elm.Inductor2(loops=4).endpoints((1, 7.6), (3.6, 7.6)).color(S).label('$L_{stray}$', color=S); d += elm.Line().at((3.6, 7.6)).to((7.6, 7.6))
    d += elm.Diode().endpoints((5, 5), (5, 7.6)).label('$D$', loc='bottom'); d += elm.Dot().at((5, 7.6)); d += elm.Dot().at((5, 5))
    d += source_i((7.6, 7.6), (7.6, 5), '$I_L$', color=RED); d += elm.Line().at((7.6, 5)).to((5, 5))
    q = switch(d, (5, 3.4), 'mosfet', h=3.2, diode=False); d += elm.Line().at(q['b']).to((5, 1.6))
    d += elm.Inductor2(loops=3).endpoints((5, 1.8), (5, .1)).color(S).label('$L_s$', loc='bottom', color=S); d += elm.Line().at((5, .1)).to((5, 0)); d += elm.Line().at((5, 0)).to((0, 0))
    d += elm.Line().at((5, 4.6)).to((6.9, 4.6)).color(S); d += elm.Capacitor().endpoints((6.9, 4.6), (6.9, 2.1)).color(S).label('$C_{oss}$', loc='bottom', color=S); d += elm.Line().at((6.9, 2.1)).to((5, 2.1)).color(S); d += elm.Dot().at((5, 4.6)); d += elm.Dot().at((5, 2.1))
    g = q['g']; d += elm.Resistor().endpoints((1.6, g[1]), (g[0], g[1])).color(S).label('$R_g$', color=S); d += elm.Label().at((1.35, g[1])).label('$v_g$', halign='right', valign='center')
    return d

@fig('EE463/B00_switch_ringing')
def switch_ringing():
    """turn-off of the cell, solved from the circuit: the channel current falls linearly, L_stray rings with C_oss"""
    Vd, I, L, C, R, tf = 400, 20, 40e-9, 200e-12, 2.2, 20e-9; h = 5e-12; t = np.arange(-50e-9, 170e-9, h); v = np.zeros_like(t); il = np.full_like(t, I, dtype=float)
    ch = np.interp(t, [-1, -25e-9, -25e-9 + 1e-12, 0, tf, 1], [I, I, I * .84, I * .84, 0, 0])
    for k in range(len(t) - 1):                        # below V_d the load current is constant; above it the diode conducts and the loop is free
        v[k + 1] = max(0, v[k] + h * (il[k] - ch[k]) / C)
        il[k + 1] = I if v[k + 1] < Vd and il[k] >= I and t[k] < 0 else il[k] + h * (Vd - v[k + 1] - R * (il[k] - 0)) / L
    f, (a, b) = plt.subplots(2, 1, figsize=(8, 6.2), sharex=True, gridspec_kw=dict(height_ratios=[1.6, 1], hspace=.16)); n = t * 1e9
    a.plot(n, v, color=BLUE); a.axhline(Vd, color=GREY, lw=1.2, ls=(0, (5, 4))); a.set_ylabel('$v_{DS}$ (V)', color=BLUE); b.plot(n, il, color=RED); b.set_ylabel('$i_D$ (A)', color=RED); b.set_xlabel('Time (ns)')
    for q in (a, b): q.spines[['top', 'right']].set_visible(False); q.grid(color=SOFT); q.set_axisbelow(True)
    m = np.argmax(v); a.set_ylim(-20, v.max() * 1.12); a.set_xlim(-50, 170); a.annotate('overshoot $L_{stray}\\,di/dt$', (n[m], v[m]), (n[m] + 28, v[m] + 8), va='center', color=PURPLE, arrowprops=dict(arrowstyle='-', color=PURPLE, lw=1.2)); a.text(-48, Vd + 8, '$V_d$', color=GREY, va='bottom')
    a.text(105, 200, 'ringing: $L_{stray}$ with $C_{oss}$', ha='center', color=PURPLE); print('peak', v.max(), 'f0 MHz', 1e-6 / (2 * np.pi * np.sqrt(L * C))); return f

@fig('EE463/B00_switch_transition')
def switch_transition():
    """turn-on with inductive load, enlarged: the lost energy is a triangle"""
    t = np.linspace(0, 5, 3000); i = np.interp(t, [0, 1.2, 2.5, 5], [0, 0, 1, 1]); v = np.interp(t, [0, 2.5, 3.8, 5], [1, 1, .04, .04]); f, (a, b) = plt.subplots(2, 1, figsize=(7.4, 7), sharex=True, gridspec_kw=dict(hspace=.3))
    for x in (a, b): x.spines[:].set_visible(False); x.set_xticks([]); x.set_yticks([])
    a.plot(t, v, color=BLUE); a.plot(t, i, color=RED); axis(a, '', '$t$', y=(0, 1)); a.text(.35, 1.06, '$v = V_d$', color=BLUE); a.text(4.3, 1.06, '$i = I$', color=RED)
    b.plot(t, v * i, color=ORANGE); shade(b, t, v * i, color=ORANGE, alpha=.28); axis(b, '', '$t$', y=(0, 1), color=ORANGE); b.text(.12, 1.1, '$p = v\\,i$', color=ORANGE); ymark(b, 1, '$V_dI$', x1=2.5, color=ORANGE); b.text(2.5, .36, '$E_{on}$', color=ORANGE, ha='center', fontsize=22)
    for x in (1.2, 2.5, 3.8): [q.plot([x, x], [0, 1.0], color=GREY, lw=1.1, ls=(0, (4, 4)), zorder=0) for q in (a, b)]
    b.annotate('', (3.8, -.12), (1.2, -.12), arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=1.2, mutation_scale=12, shrinkA=0, shrinkB=0), annotation_clip=False); b.text(2.5, -.17, '$t_{on}$', ha='center', va='top'); b.set_ylim(-.35, 1.16)
    a.text(1.85, -.1, '$i$ rises', ha='center', va='top', fontsize=15, color=RED); a.text(3.15, -.1, '$v$ falls', ha='center', va='top', fontsize=15, color=BLUE); a.set_ylim(-.22, 1.16); return f

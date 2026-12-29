"""EE463/06 Power Semiconductor Devices: thyristor family, MOSFET, IGBT, wide-bandgap"""
from kit import *
DASH = (0, (5, 4))
def _clean(*axs):
    for a in axs: a.spines[['top', 'right']].set_visible(False); a.grid(color=SOFT); a.set_axisbelow(True)

@fig('EE463/B11_thyristor_family')
def thyristor_family():
    """symbols and V-I characteristics of SCR, GTO, TRIAC, DIAC"""
    f, axs = plt.subplots(2, 4, figsize=(12.4, 6.2), gridspec_kw=dict(height_ratios=[1, 1.15], hspace=.12, wspace=.12))
    def tri(a, x, s):                                    # s=1: conducts downwards
        a.add_patch(Polygon([(x - .5, .45 * s), (x + .5, .45 * s), (x, -.45 * s)], fc='white', ec=INK, lw=2.2, closed=True))
    for k, n in enumerate(('SCR', 'GTO', 'TRIAC', 'DIAC')):
        a, b = axs[0, k], axs[1, k]; a.set_xlim(-2, 2); a.set_ylim(-1.7, 1.75); a.set_aspect('equal'); a.axis('off'); a.set_title(n, fontsize=20, fontweight='bold', pad=6); L = lambda *p, h=False: wire(a, *p, lw=2.2, head=h)
        L((0, 1.5), (0, .45)); L((0, -.45), (0, -1.5))
        if k < 2:
            tri(a, 0, 1); L((-.55, -.45), (.55, -.45)); L((0, -.45), (.55, -1), (1.25, -1)); a.text(.18, 1.35, 'A', va='center'); a.text(-.2, -1.35, 'K', va='center', ha='right'); a.text(1.32, -1, 'G', va='center')
            if k == 1: L((.8, -1.2), (.8, -.8))
        else:
            tri(a, -.5, 1); tri(a, .5, -1); L((-1.05, .45), (1.05, .45)); L((-1.05, -.45), (1.05, -.45)); a.text(.18, 1.35, '$MT_2$' if k == 2 else '$T_2$', va='center'); a.text(-.18, -1.35, '$MT_1$' if k == 2 else '$T_1$', va='center', ha='right')
            if k == 2: L((.5, -.45), (.95, -1), (1.45, -1)); a.text(1.5, -1, 'G', va='center')
        on = lambda s: b.plot(s * np.array([.28, .4]), s * np.array([.1, 1.5]), color=GREEN); bk = 1.45
        b.set_xticks([]); b.set_yticks([]); b.spines[:].set_visible(False)
        def fwd(s, trig=True):
            v = np.linspace(0, bk, 50); b.plot(s * v, s * .05 * v / bk, color=BLUE)
            if trig: on(s); b.plot(s * np.array([bk, .3]), s * np.array([.05, .3]), color=GREY, lw=1.5, ls=(0, (4, 3)))
        if k < 3: fwd(1)
        if k == 2: fwd(-1)
        if k < 2: v = np.linspace(0, bk, 50); b.plot(-v, -.05 * v / bk, color=BLUE); b.plot([-bk, -bk - .03], [-.05, -1.3], color=BLUE)
        if k == 3:
            for s in (1, -1): v = np.linspace(0, 1.05, 50); b.plot(s * v, s * .05 * v, color=BLUE); b.plot(s * np.array([1.05, .75, .68]), s * np.array([.05, .35, 1.4]), color=GREEN)
        axis(b, '$i$', '$v$', x=(-1.6, 1.6), y=(-1.6, 1.5)); b.text(0, -2.1, ('gate turns on only', 'gate turns on and off', 'both directions, one gate', 'no gate: fires at $V_{BO}$')[k], ha='center', va='top', fontsize=17, color=RED); b.set_ylim(-2.4, 1.95)
    return f

@fig('EE463/B11_gto_waveforms')
def gto_waveforms():
    """gate and anode current of a GTO; turn-off gain 4"""
    f, (a, b) = plt.subplots(2, 1, figsize=(8.4, 6.6), sharex=True, gridspec_kw=dict(hspace=.12)); t = np.linspace(0, 10, 8000)
    g = np.interp(t, [0, 1, 1.05, 1.9, 2.1, 5.5, 6.15, 6.45, 7.2, 10], [0, 0, .11, .11, .035, .035, -.25, -.25, -.02, -.02]); i = np.interp(t, [0, 1.25, 2.0, 6.15, 6.45, 10], [0, 0, 1, 1, .12, .12]); j = t > 6.45; i[j] = .12 * np.exp(-(t[j] - 6.45) / .7)
    a.plot(t, g, color=GREEN); b.plot(t, i, color=RED); axis(a, '$i_G$', '$t$', x=(0, 10), y=(-.3, .16)); axis(b, '$i_A$', '$t$', x=(0, 10), y=(0, 1.05))
    for q in (a, b): q.spines[:].set_visible(False); q.set_xticks([]); q.set_yticks([])
    a.text(1.45, .125, 'turn-on pulse', ha='center', va='bottom', color=GREEN); a.text(3.8, .05, 'small holding current', ha='center', va='bottom', color=GREY, fontsize=15); ymark(a, -.25, '$-I_A/\\beta_{off}$', x1=6.2); a.text(6.9, -.21, 'turn-off pulse', color=GREEN, va='center'); ymark(b, 1, '$I_A$', x1=2)
    note(b, 'tail current', (6.9, .07), (7.6, .38), color=RED, ha='left'); [q.axvline(x, color=GREY, lw=1, ls=(0, (4, 4))) for q in (a, b) for x in (5.5, 6.15)]; dim(b, 5.5, 6.15, .55, ''); b.text(5.42, .55, 'storage time', ha='right', va='center'); return f

@fig('EE463/B11_triac_dimmer')
def triac_dimmer():
    """phase control of 230 V with a firing angle of 60 degrees, resistive load"""
    al = np.pi / 3; w = np.linspace(0, 4 * np.pi, 8000); s = np.sin(w); on = (w % np.pi) > al; r = np.sqrt(1 - al / np.pi + np.sin(2 * al) / (2 * np.pi)); print('Vrms ratio', r, 230 * r, 'power', r * r)
    f, (a, b) = plt.subplots(2, 1, figsize=(8.4, 6.2), sharex=True, gridspec_kw=dict(height_ratios=[2.2, 1], hspace=.1)); a.plot(w, s, color=LIGHT, lw=2); a.plot(w, np.where(on, s, 0), color=RED); shade(a, w, np.where(on, s, 0)); axis(a, '$v,\\ i$', x=(0, 4 * np.pi), y=(-1, 1)); g = np.zeros_like(w)
    for k in range(4): m = (w > k * np.pi + al) & (w < k * np.pi + al + .22); g[m] = 1 if k % 2 == 0 else -1
    b.plot(w, g, color=GREEN); axis(b, '$i_G$', x=(0, 4 * np.pi), y=(-1, 1))
    for q in (a, b): q.spines[:].set_visible(False); q.set_xticks([]); q.set_yticks([])
    a.annotate('', (al, -.16), (0, -.16), arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=1.2, mutation_scale=11, shrinkA=0, shrinkB=0)); a.text(al / 2, -.22, '$\\alpha$', ha='center', va='top'); a.text(np.pi * .55, .4, 'load', color=RED, ha='center'); note(a, 'mains', (np.pi * 2 + .75, np.sin(.75)), (np.pi * 2 - .5, .95), color=GREY); return f

@fig('EE463/B11_mosfet_temperature')
def mosfet_temperature():
    """on-resistance over temperature, mobility falls with T^-2.4; and the forward voltage of a diode"""
    T = np.linspace(-25, 150, 200); r = ((T + 273) / 298) ** 2.4; print('R(125)/R(25)', (398 / 298) ** 2.4, 'R(150)', (423 / 298) ** 2.4); f, a = plot(7.6, 5.6, 'Junction temperature (°C)', '$R_{DS(on)}\\ /\\ R_{DS(on)}$ at 25 °C'); a.plot(T, r, color=RED); a.set_ylim(0, 2.6); a.set_xlim(-25, 150)
    for x in (25, 125): y = ((x + 273) / 298) ** 2.4; a.plot([x, x, -25], [0, y, y], color=GREY, lw=1.2, ls=DASH); a.plot(x, y, 'o', color=RED, ms=9)
    a.text(118, 2.12, 'twice the resistance\nat 125 °C', ha='right', va='bottom', color=RED); a.text(62, .45, 'hotter device: more resistance,\nless current', color=GREY, ha='center'); return f

@fig('EE463/B11_drift_region')
def drift_region():
    """vertical MOSFET and the field in its drift region"""
    f = plt.figure(figsize=(9.6, 6)); a = f.add_axes([0, 0, .6, 1]); b = f.add_axes([.66, 0, .34, 1]); a.set_xlim(-.4, 6.9); a.set_ylim(-1.2, 6.4); a.axis('off'); b.set_ylim(-1.2, 6.4); b.axis('off'); W = 4.2; x1 = 5.0; D = (1.1, .7)
    solid(a, [(0, -.1), (x1, -.1), (x1, .5), (0, .5)], depth=D, fc='#b7c9e6', top='#cfdcf2', side='#9db4d8'); solid(a, [(0, .5), (x1, .5), (x1, 4.5), (0, 4.5)], depth=D, fc='#eef3fb', top='#eef3fb', side='#d5e0f1')
    for x in (0, 3.5):
        a.add_patch(Rectangle((x, 3.7), 1.5, .8, fc='#f6c9cf', ec=INK, lw=1.4, zorder=3)); a.add_patch(Rectangle((x + (.75 if x == 0 else .1), 4.15), .65, .35, fc='#9db4d8', ec=INK, lw=1.2, zorder=4)); a.text(x + (.36 if x == 0 else 1.13), 4.08, 'p', ha='center', va='center', zorder=5, fontsize=16)
    solid(a, [(1.25, 4.5), (3.75, 4.5), (3.75, 4.85), (1.25, 4.85)], depth=D, fc='#c9ccd2', top='#dfe2e7', side='#a9aeb8'); a.text(2.5, 4.66, 'gate', ha='center', va='center', zorder=9, fontsize=15); a.text(.72, 4.68, 'S', ha='center', va='center', zorder=9); a.text(4.55, 4.68, 'S', ha='center', va='center', zorder=9); a.text(2.5, .2, 'drain  $n^+$', ha='center', va='center', zorder=9)
    for s in (-1, 1): a.annotate('', (2.5 + s * .95, .62), (2.5 + s * .35, 4.1), arrowprops=dict(arrowstyle='-|>', color=RED, lw=2.4, mutation_scale=17, shrinkA=0, shrinkB=0), zorder=8); a.plot([2.5 + s * 1.15, 2.5 + s * .5, 2.5 + s * .35], [4.33, 4.33, 4.1], color=RED, lw=2.4, zorder=8)
    a.text(1.05, 2.6, '$n^-$', ha='center', va='center', zorder=9, fontsize=21); a.annotate('', (-.22, .5), (-.22, 3.7), arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=1.3, mutation_scale=13, shrinkA=0, shrinkB=0)); a.text(-.45, 2.1, '$W$', ha='right', va='center', fontsize=21); a.set_xlim(-1.1, 6.9)
    b.set_xlim(-.5, 4.2); b.fill([0, 0, 3], [.5, 3.7, 3.7], color=BLUE, alpha=.18, lw=0); b.plot([0, 3, 0], [.5, 3.7, 3.7], color=BLUE); b.plot([0, 0], [.2, 4.1], color=INK, lw=1.4); b.annotate('', (3.9, 3.7), (0, 3.7), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.4, mutation_scale=15, shrinkA=0, shrinkB=0)); b.text(3, 3.9, '$E_c$', ha='center', va='bottom', color=BLUE, fontsize=21); b.text(3.9, 3.4, '$E$', va='top'); b.text(1.0, 2.75, 'area $= V$', color=BLUE, ha='center', va='center')
    b.text(1.6, 5.1, 'field when it blocks', ha='center', fontsize=17); return f

@fig('EE463/B11_material_limits')
def material_limits():
    """ideal specific on-resistance 4 V^2 / (eps mu Ec^3)"""
    V = np.logspace(2, 4, 100); f, a = plot(8.2, 6, 'Blocking voltage (V)', 'Ideal $R_{on}\\cdot A$ (mΩ·cm²)'); a.set_xscale('log'); a.set_yscale('log')
    for n, er, mu, Ec, c, xy in (('Si', 11.7, 1350, 3e5, INK, (330, 21)), ('SiC', 9.7, 950, 2.5e6, RED, (480, .16)), ('GaN', 9.0, 1000, 3.3e6, GREEN, (3300, .55))):
        r = 4e3 * V ** 2 / (er * 8.854e-14 * mu * Ec ** 3); a.plot(V, r, color=c); a.text(*xy, n, color=c, fontsize=21, ha='right' if n != 'GaN' else 'left', fontweight='bold'); r6 = 4e3 * 1200 ** 2 / (er * 8.854e-14 * mu * Ec ** 3); print(n, '600 V', r6 / 4, '1200 V', r6)
        a.plot(1200, r6, 'o', color=c, ms=8)
    a.axvline(1200, color=GREY, lw=1.2, ls=DASH); a.annotate('', (1200, .5), (1200, 135), arrowprops=dict(arrowstyle='-|>', color=PURPLE, lw=2, mutation_scale=16)); a.text(1290, 9, '330 times', color=PURPLE); a.set_xlim(100, 1e4); a.set_ylim(1e-3, 1e4); return f

@fig('EE463/B11_soa')
def soa():
    """safe operating area computed for a 650 V MOSFET: 120 mOhm (hot), 100 A pulse, Rth 0.5 K/W, 125 K rise"""
    V = np.logspace(0, np.log10(650), 400); R, IM, dT = .12, 100, 125; Ri, tau = np.array([.05, .15, .30]), np.array([2e-4, 2e-3, 2e-2]); Z = lambda t: np.sum(Ri * (1 - np.exp(-t / tau)))
    f, a = plot(8.4, 6.2, 'Drain-source voltage (V)', 'Drain current (A)'); a.set_xscale('log'); a.set_yscale('log')
    for tp, n, c in ((1e-5, '10 µs', GREEN), (1e-4, '100 µs', BLUE), (1e-3, '1 ms', PURPLE), (1e3, 'dc', RED)):
        P = dT / Z(tp); print(n, 'Zth', Z(tp), 'P', P); i = np.minimum(np.minimum(V / R, IM if tp < 1 else 40), P / V); a.plot(np.r_[V, 650], np.r_[i, .1], color=c); x = min(P / 1.2, 430) if tp < 1e-4 else 300; a.text(x if tp > 1e-5 else 470, P / (x if tp > 1e-5 else 470) * 1.22, n, color=c, ha='left' if tp > 1e-5 else 'center', va='bottom')
    a.set_xlim(1, 1000); a.set_ylim(.1, 250); a.text(1.9, 30, '$R_{DS(on)}$ limit', rotation=43, ha='center', va='center', color=GREY); a.text(20, 118, 'pulse current limit', color=GREY, ha='center'); a.text(730, 1.0, 'breakdown', rotation=90, color=GREY, va='center'); a.text(4.2, 1.6, 'power limit:\n$V I = \\Delta T / Z_{th}$', color=GREY, ha='center', va='center')
    a.set_xticks([1, 10, 100, 1000]); a.set_xticklabels(['1', '10', '100', '1000']); a.set_yticks([.1, 1, 10, 100]); a.set_yticklabels(['0.1', '1', '10', '100']); return f

@fig('EE463/B11_igbt_vs_mosfet')
def igbt_vs_mosfet():
    """on-state voltage of a MOSFET (120 mOhm hot) and an IGBT (1 V + 25 mOhm)"""
    I = np.linspace(0, 40, 300); Vm = .12 * I; Vi = np.where(I < .15, I / .15 * .86, 1 + .025 * I - .14 * np.exp(-I / 1.2)); x = 1 / (.12 - .025); print('crossover A', x)
    f, a = plot(7.8, 5.8, 'Current (A)', 'On-state voltage (V)'); a.plot(I, Vm, color=RED); a.plot(I, Vi, color=BLUE); a.set_xlim(0, 40); a.set_ylim(0, 5); a.plot([x, x], [0, .12 * x], color=GREY, lw=1.2, ls=DASH); a.text(29.5, 4.05, 'MOSFET\n$V = R_{DS(on)}\\,I$', color=RED, ha='right'); a.text(39, 1.3, 'IGBT: $V = V_0 + r\\,I$', color=BLUE, ha='right'); a.fill_between(I[I > x], Vi[I > x], Vm[I > x], color=BLUE, alpha=.1, lw=0); a.text(10.9, .3, 'IGBT is better', color=BLUE); a.text(9.9, .3, 'MOSFET', color=RED, ha='right'); return f

@fig('EE463/B11_igbt_tail')
def igbt_tail():
    """IGBT turn-off with 600 V, 40 A: voltage rise, current fall, tail 4 A with 250 ns"""
    V, I, It, tau, tr, tf = 600, 40, 4, .25, .06, .04; t = np.linspace(-.1, 1.0, 9000); v = np.interp(t, [0, tr], [2, V]); i = np.interp(t, [tr, tr + tf], [I, It]); j = t > tr + tf; i[j] = It * np.exp(-(t[j] - tr - tf) / tau); p = v * i / 1e3; E = V * It * tau; Et = .5 * V * I * (tr + tf) + .5 * V * It * tf; print('Etail uJ', E, 'Emain', Et, '20k', E * .02, Et * .02)
    f, (a, b, c) = plt.subplots(3, 1, figsize=(8, 7.2), sharex=True, gridspec_kw=dict(hspace=.24)); a.plot(t, v, color=BLUE); b.plot(t, i, color=RED); c.plot(t, p, color=ORANGE); shade(c, t[~j], p[~j], color=ORANGE, alpha=.15); shade(c, t[j], p[j], color=ORANGE, alpha=.5); a.set_ylabel('$v_{CE}$ (V)', color=BLUE); b.set_ylabel('$i_C$ (A)', color=RED); c.set_ylabel('$p$ (kW)', color=ORANGE); c.set_xlabel('Time (µs)'); _clean(a, b, c)
    a.set_ylim(0, 700); b.set_ylim(0, 46); c.set_ylim(0, 26); c.set_xlim(-.1, 1); note(b, 'tail current: the channel is off,\nstored holes recombine', (.2, 2.8), (.3, 22), color=RED, ha='left'); note(c, '$E_{tail} = V_d\\,I_{tail}\\,\\tau$', (.22, 1.0), (.36, 11), color=ORANGE, ha='left'); return f

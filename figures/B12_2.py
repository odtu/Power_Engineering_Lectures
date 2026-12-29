"""EE463/08 Thermal design, part 2: radiation, scaling, thermal networks, transients, choice of the heat sink."""
from kit import *
from scipy.linalg import eigh
import A12_lib as A
SB = 5.67e-8

def zig(ax, a, b, color=INK, w=.17, lw=2.2):
    """resistor between two points of a canvas"""
    a, b = np.array(a, float), np.array(b, float); u = b - a; n = np.array([-u[1], u[0]]) / np.hypot(*u); k = np.linspace(0, 1, 15); z = np.where(np.arange(15) % 2, w, -w); z[[0, 1, -2, -1]] = 0
    wire(ax, a, *[a + u * (.15 + .7 * q) + n * y for q, y in zip(k, z)], b, color=color, lw=lw)

# ---------- radiation ----------
@fig('EE463/B12_radiation_exchange')
def radiation_exchange():
    a, b = SB * 353 ** 4, SB * 298 ** 4; print('radiation', a, b, a - b); f, ax = canvas(8, 5.8, (0, 10), (0, 7.25)); ax.add_patch(Rectangle((.3, 1.2), 1.3, 5.2, fc='#3a3a3a', ec=INK, lw=1.8)); ax.text(.95, 3.8, '$T_1$\n80 °C\n353 K', color='white', ha='center', va='center')
    ax.add_patch(Rectangle((8.4, 1.2), 1.3, 5.2, fc='#dbe7f6', ec=INK, lw=1.8)); ax.text(9.05, 3.8, '$T_2$\n25 °C\n298 K', color=BLUE, ha='center', va='center')
    def big(y, x0, x1, w, c): s = np.sign(x1 - x0); h = 1.0; ax.add_patch(Polygon([(x0, y - w / 2), (x1 - s * h, y - w / 2), (x1 - s * h, y - w), (x1, y), (x1 - s * h, y + w), (x1 - s * h, y + w / 2), (x0, y + w / 2)], fc=c, ec='none', alpha=.9))
    q = 1.05 / a; big(5.1, 1.9, 8.1, a * q, RED); big(2.7, 8.1, 1.9, b * q, BLUE); ax.text(4.6, 5.1, '$\\sigma\\, T_1^4$ = 880 W/m²', color='white', ha='center', va='center', fontsize=19); ax.text(5.0, 2.7, '$\\sigma\\, T_2^4$ = 447 W/m²', color='white', ha='center', va='center', fontsize=16)
    ax.text(5, .75, 'net, black surface: 433 W/m²', ha='center', va='center', fontweight='bold'); ax.text(5, 6.75, 'both surfaces radiate', ha='center', va='center', color=GREY); return f

def qr(T1, T2=298., e=.86): return e * SB * (T1 ** 4 - T2 ** 4)
@fig('EE463/B12_radiation_linear')
def radiation_linear():
    f, ax = plot(7.8, 5.8, 'Surface above ambient $T_1 - T_2$ (K)', 'Heat flow (W/m²)'); d = np.linspace(0, 120, 300); ax.plot(d, qr(298 + d), color=RED); h = qr(353.) / 55; print('hR', h, 'approx 4 s e Tm^3', 4 * SB * .86 * 325.5 ** 3, 'at 20 K', qr(318.) / 20, 'at 100 K', qr(398.) / 100)
    ax.plot([0, 75], [0, 75 * h], color=INK, lw=1.8, ls=(0, (6, 4))); ax.plot(55, 55 * h, 'o', color=RED, ms=10); ax.plot([55, 55, 0], [0, 55 * h, 55 * h], color=GREY, lw=1.1, ls=(0, (3, 4))); ax.set_xlim(0, 120); ax.set_ylim(0, 1150)
    note(ax, 'radiation, $\\epsilon$ = 0.86', (100, qr(398.)), (66, 960), RED); ax.annotate('slope $h_R$ = 6.8 W/(m²·K)', (70, 70 * h), (14, -26), textcoords='offset points'); ax.annotate('80 °C', (55, 0), (5, 7), textcoords='offset points', color=GREY); ax.annotate('373 W/m²', (0, 55 * h), (6, 6), textcoords='offset points', color=GREY); return f

@fig('EE463/B12_radiation_share')
def radiation_share():
    f, ax = plt.subplots(figsize=(8, 5.6)); ax.spines[['top', 'right', 'left']].set_visible(False); ax.set_yticks([]); hb, hp = qr(353.) / 55, qr(353., e=.05) / 55; print('hR', hb, hp)
    for y, (hc, hr, n) in zip((3.6, 2.6, 1.2, .2), ((5, hb, 'black'), (5, hp, 'polished'), (10, hb, 'black'), (10, hp, 'polished'))):
        ax.barh(y, hc, .72, color=BLUE); ax.barh(y, hr, .72, left=hc, color=RED); ax.text(-.25, y, n, ha='right', va='center'); ax.text(hc + hr + .25, y, f'{100 * hr / (hc + hr):.0f} %', va='center', color=RED, fontweight='bold')
    ax.text(0, 4.35, '$h_c$ = 5', color=BLUE, va='center'); ax.text(0, 1.93, '$h_c$ = 10', color=BLUE, va='center'); ax.text(2.5, 3.6, 'convection', color='white', ha='center', va='center'); ax.text(5 + hb / 2, 3.6, 'radiation', color='white', ha='center', va='center')
    ax.set_xlim(-3, 19); ax.set_ylim(-.35, 4.7); ax.set_xticks([0, 5, 10, 15]); ax.set_xlabel('$h_c + h_R$ (W/(m²·K))'); return f

# ---------- size ----------
@fig('EE463/B12_scaling')
def scaling():
    f, ax = plot(7.8, 5.8, 'Size $k$ (all edges)', 'Temperature rise $\\Delta T$ (relative)'); k = np.linspace(.4, 2.2, 300); ax.plot(k, k, color=BLUE); ax.plot(k, k ** -2., color=RED); ax.set_xlim(.4, 2.2); ax.set_ylim(0, 5); ax.plot(1, 1, 'o', color=INK, ms=9)
    ax.plot(.5, 4, 'o', color=RED, ms=9); ax.annotate('half the size:\n4 times as hot', (.5, 4), (14, 2), textcoords='offset points', color=RED, va='center'); note(ax, 'same loss in watts:  $\\Delta T \\propto 1/k^2$', (.8, 1 / .64), (1.45, 2.55), RED); note(ax, 'same loss density:  $\\Delta T \\propto k$', (1.7, 1.7), (1.45, .75) if 0 else (1.75, .8), BLUE); return f

# ---------- procedure ----------
@fig('EE463/B12_design_loop')
def design_loop():
    f, ax = canvas(7.4, 7.4, (0, 10), (0, 10.2)); S = [('Devices', 9.2), ('Losses at $T_j$', 7.5), ('$R_{jc}$, $R_{cs}$ from datasheets', 5.8), ('$R_{sa,max}$', 4.1), ('Heat sink, cooling', 2.4), ('New $T_j$', .7)]
    for (t, y), c in zip(S, (INK, ORANGE, INK, INK, BLUE, RED)): box(ax, 1.4, y - .5, 6.2, 1, t, color=c, fontsize=19)
    for (a, y0), (b, y1) in zip(S[:-1], S[1:]): wire(ax, (4.5, y0 - .5), (4.5, y1 + .52), head=True, lw=2)
    wire(ax, (7.6, .7), (9.1, .7), (9.1, 7.5), (7.65, 7.5), color=RED, head=True); ax.text(9.6, 4.1, 'again, until $T_j$ settles', color=RED, rotation=90, ha='center', va='center'); return f

def stairs(ax, T, names, res, colors, top, unit=' °C', w=1.0):
    """temperature staircase: level k (a node) and the step to the next one (P times R)"""
    for k, (t, n, c) in enumerate(zip(T, names, colors)):
        ax.plot([k * w, k * w + .62 * w], [t, t], color=c, lw=4); ax.text((k + .31) * w, t + top * .018, n, ha='center', va='bottom', color=c)
        if k < len(res): ax.plot([k * w + .62 * w, (k + 1) * w], [t, T[k + 1]], color=ORANGE, lw=2.2); ax.text((k + .9) * w, (t + T[k + 1]) / 2, res[k], ha='left', va='center', color=ORANGE) if t - T[k + 1] > .2 * top else ax.text((k + .8) * w, T[k + 1] - .025 * top, res[k], ha='center', va='top', color=ORANGE)
@fig('EE463/B12_staircase')
def staircase():
    f, ax = plot(7.8, 5.8, '', 'Temperature (°C)'); T = [140, 125, 115, 40]; stairs(ax, T, ['$T_j$ = 140', '$T_c$ = 125', '$T_s$ = 115', '$T_a$ = 40'], ['$P R_{jc}$ = 15 K', '$P R_{cs}$ = 10 K', '$P R_{sa}$ = 75 K'], [RED, INK, INK, BLUE], 165)
    ax.set_ylim(0, 165); ax.set_xlim(-.1, 3.75); ax.set_xticks([]); ax.text(0, 13, '$P$ = 50 W:  0.3 + 0.2 + 1.5 K/W', color=GREY); return f

def two_chips(values):
    f, ax = canvas(7.8, 7.0, (-1.1, 10.6), (.2, 10.6)); Y = dict(j=8.4, c=5.8, s=3.6, a=1.2); x1, x2, xm = 2.3, 7.3, 4.8
    for x, n, p, r, tj in ((x1, 'IGBT', '40 W', '0.32 K/W', 143), (x2, 'diode', '15 W', '1.3 K/W', 150)):
        ax.text(x, 10.25, n, ha='center', va='center', fontweight='bold'); ax.annotate('', (x, Y['j'] + .1), (x, 9.85), arrowprops=dict(arrowstyle='simple,head_width=1.2,head_length=.7,tail_width=.55', color=ORANGE)); ax.text(x + .35, 9.3, p, color=ORANGE, va='center')
        zig(ax, (x, Y['j']), (x, Y['c'])); ax.plot(x, Y['j'], 'o', color=INK, ms=7); ax.text(x + .4, 7.1, r, va='center')
        if values: hot = tj == 150; ax.text(x - .35, Y['j'], f'{tj} °C', ha='right', va='center', color=RED, fontweight='bold' if hot else 'normal')
        else: ax.text(x - .35, Y['j'], '$\\leq$ 150 °C', ha='right', va='center', color=RED)
    wire(ax, (x1, Y['c']), (x2, Y['c'])); zig(ax, (xm, Y['c']), (xm, Y['s'])); zig(ax, (xm, Y['s']), (xm, Y['a'])); [ax.plot(xm, Y[k], 'o', color=INK, ms=7) for k in 'cs']; ax.text(xm + .4, (Y['c'] + Y['s']) / 2, '$R_{cs}$ = 0.2 K/W', va='center'); ax.text(xm + .4, (Y['s'] + Y['a']) / 2, '$R_{sa}$ = 1.45 K/W' if values else '$R_{sa}$ = ?', va='center', color=INK if values else RED, fontweight='normal')
    for k, w in enumerate((.42, .26, .1)): wire(ax, (xm - w, Y['a'] - .16 * k), (xm + w, Y['a'] - .16 * k))
    ax.annotate('', (xm - .75, 4.05), (xm - .75, 5.35), arrowprops=dict(arrowstyle='simple,head_width=1.2,head_length=.7,tail_width=.55', color=ORANGE)); ax.text(xm - 1.1, 4.7, '55 W', color=ORANGE, ha='right', va='center')
    ax.text(xm - .65, Y['a'] + .05, '$T_a$ = 40 °C', color=BLUE, ha='right', va='center'); ax.text(xm + .3, Y['c'] + .42, '$T_c$' + (' = 130.5 °C' if values else ', one case'), ha='center' if not values else 'center', va='center'); ax.text(xm - .35, Y['s'], '$T_s$' + (' = 119.5 °C' if values else ''), ha='right', va='center'); return f
@fig('EE463/B12_two_chips')
def tc1(): return two_chips(False)
@fig('EE463/B12_two_chips_result')
def tc2(): return two_chips(True)

# ---------- transients: the network of shared/animations/a12_thermal_pulse.html ----------
RJ, CJ = [.08, .14, .10], [.015, .15, 1.4]
def foster(R, C):
    """Cauer ladder to a fixed temperature -> step response of every node: T_k(t) = sum_i A[k, i] (1 - exp(-t/tau_i)) for 1 W into node 0"""
    n = len(R); G = np.zeros((n, n))
    for k, r in enumerate(R): G[k, k] += 1 / r; (k + 1 < n) and G.__setitem__((k + 1, k + 1), G[k + 1, k + 1] + 1 / r); (k + 1 < n) and [G.__setitem__(q, -1 / r) for q in ((k, k + 1), (k + 1, k))]
    w, V = eigh(G, np.diag(C)); return V * V[0] / w, 1 / w
def zth(t, R=RJ, C=CJ, node=0): a, tau = foster(R, C); return sum(x * (1 - np.exp(-np.asarray(t, float) / u)) for x, u in zip(a[node], tau))
def zrep(tp, D): a, tau = foster(RJ, CJ); return sum(x * (1 - np.exp(-tp / u)) / (1 - np.exp(-tp / D / u)) for x, u in zip(a[0], tau))
@fig('EE463/B12_time_constants')
def time_constants():
    """50 W step into chip, copper, lead frame, interface and heat sink"""
    R, C = RJ + [.2, 1.45], CJ + [1e-3, 180.]; R = RJ[:2] + [.10 + .2, 1.45]; C = CJ + [180.]; t = np.logspace(-4, 3.5, 600); P = 50; f, ax = plot(8, 5.9, 'Time after switch-on (s), logarithmic scale', 'Above ambient (K)'); ax.set_xscale('log')
    a, tau = foster(R, C); print('tau', np.sort(tau), 'sum', sum(a[0])); Tj, Tc, Ts = (P * zth(t, R, C, k) for k in (0, 2, 3)); Tcase = Ts + (Tc - Ts) * .2 / .3
    ax.plot(t, Tj, color=RED); ax.plot(t, Tcase, color=INK); ax.plot(t, Ts, color=BLUE); print('at 10 ms', P * zth(.01, R, C, 0), P * zth(.01, R, C, 3), 'at 1 s', P * zth(1., R, C, 0), P * zth(1., R, C, 3), 'heat sink 63 %', .632 * 72.5)
    ax.set_xlim(1e-4, 3e3); ax.set_ylim(0, 108); ax.text(.0025, 11, 'junction', color=RED); ax.text(4, 34, 'junction', color=RED, ha='right') if 0 else None; note(ax, 'case', (12, np.interp(12, t, Tcase)), (4, 34), INK); note(ax, 'heat sink', (60, np.interp(60, t, Ts)), (320, 9), BLUE)
    for x, n in ((1.2e-3, '$\\tau$ of the chip:\n1.2 ms'), (261, '$\\tau$ of the\nheat sink: 260 s')): ax.axvline(x, color=GREY, lw=1.2, ls=(0, (4, 4)), zorder=1); ax.text(x * (.86 if x > 1 else 1.15), 96, n, color=GREY, va='center', ha='right' if x > 1 else 'left')
    return f
@fig('EE463/B12_zth')
def zth_curves():
    f, ax = plot(8, 6.1, 'Pulse length $t_p$ (s)', '$Z_{th,jc}$ (K/W)'); ax.set_xscale('log'); ax.set_yscale('log'); t = np.logspace(-5, 1, 500)
    print('Zth 1 ms', zth(1e-3), '10ms', zth(.01), '100us', zth(1e-4), 'rep D .25 T .1:', zrep(.025, .25), 80 + 400 * zrep(.025, .25), 'approx', .25 * .32 + .75 * zth(.025), '1ms/25%:', zrep(1e-3, .25), .08 + .75 * zth(1e-3), zth(.025))
    for D, c in ((.5, GREY), (.25, BLUE), (.1, GREEN)): ax.plot(t, zrep(t, D), color=c, lw=2.2); ax.text(1.15e-5, zrep(1e-5, D) * 1.05, f'$D$ = {D:g}', color=c, va='bottom')
    ax.plot(t, zth(t), color=RED, lw=3); ax.text(1.3e-4, .0065, 'single pulse', color=RED, va='center'); ax.axhline(.32, color=INK, lw=1.2, ls=(0, (5, 4))); ax.text(9, .335, '$R_{th,jc}$ = 0.32', ha='right', va='bottom'); ax.set_ylim(.002, .5); ax.set_xlim(1e-5, 10)
    y = zth(1e-3); ax.plot(1e-3, y, 'o', color=RED, ms=10); ax.annotate(f'1 ms: {y:.3f}', (1e-3, y), (10, -10), textcoords='offset points', color=RED, va='center'); ax.set_yticks([.01, .1], ['0.01', '0.1']); return f

# ---------- a model heat sink ----------
AIR = dict(k=.028, nu=1.8e-5, Pr=.71)
def heatsink(Wd, L, H, n, t=1.5e-3, base=6e-3, e=.86, Ta=40.):
    """plate-fin heat sink, fins vertical: R(P) in natural convection (Elenbaas) with radiation of the envelope, R(v) for air pushed between the fins (Teertstra)"""
    b = (Wd - n * t) / (n - 1); Hf = H - base; Af = (n - 1) * (2 * Hf + b) * L; k, nu, Pr = AIR['k'], AIR['nu'], AIR['Pr']; Ao = Wd * L + 2 * H * L + 2 * H * Wd
    def natural(P):
        dT = 40.
        for _ in range(200): Tf = Ta + 273 + dT / 2; Ra = 9.81 / Tf * dT * b ** 4 / (nu * nu / Pr * L); Nu = (576 / Ra ** 2 + 2.87 / np.sqrt(Ra)) ** -.5; h = Nu * k / b; m = np.sqrt(2 * h / (200 * t)); G = h * Af * np.tanh(m * Hf) / (m * Hf) + 5 * (Wd * L + 2 * H * L) * 0 + e * SB * ((Ta + dT + 273) ** 4 - (Ta + 273) ** 4) / dT * Ao; dT = .7 * dT + .3 * P / G
        return dT
    def forced(v): Re = v * b / nu * b / L; Nu = ((Re * Pr / 2) ** -3 + (.664 * np.sqrt(Re) * Pr ** (1 / 3) * np.sqrt(1 + 3.65 / np.sqrt(Re))) ** -3) ** (-1 / 3); h = Nu * k / b; m = np.sqrt(2 * h / (200 * t)); return 1 / (h * Af * np.tanh(m * Hf) / (m * Hf))
    return natural, np.vectorize(forced), b
@fig('EE463/B12_heatsink_choice')
def heatsink_choice():
    f, (a, b) = plt.subplots(1, 2, figsize=(14, 5.6), gridspec_kw=dict(wspace=.24)); P = np.linspace(1, 80, 80)
    for q in (a, b): q.spines[['top', 'right']].set_visible(False); q.grid(color=SOFT); q.set_axisbelow(True)
    for (Wd, L, H, n), c, m in (((.05, .05, .03, 7), RED, 'A'), ((.10, .10, .04, 11), BLUE, 'B')):
        nat, frc, gap = heatsink(Wd, L, H, n); dT = [nat(p) for p in P]; a.plot(P, dT, color=c); v = np.linspace(.4, 6, 200); b.plot(v, frc(v), color=c); vr = np.interp(-1.45, -frc(v), v); print(m, 'gap', gap, 'natural 55 W', nat(55), nat(55) / 55, '20 W', nat(20) / 20, 'forced', frc([.5, 1, 2, 3, 5]), 'v for 1.45', vr)
        if m == 'A': a.text(np.interp(118, dT, P) + 1.5, 113, 'A', color=c, fontsize=23, fontweight='bold'); b.text(1.0, frc(1.0) + .12, 'A', color=c, fontsize=23, fontweight='bold'); b.plot(vr, 1.45, 'o', color=c, ms=10); b.annotate(f'{vr:.1f} m/s', (vr, 1.45), (8, 12), textcoords='offset points', color=c)
        else: a.text(77, nat(77) + 5, 'B', color=c, fontsize=23, fontweight='bold'); b.text(1.0, frc(1.0) + .1, 'B', color=c, fontsize=23, fontweight='bold'); a.plot(55, nat(55), 'o', color=c, ms=10); a.annotate(f'{nat(55):.0f} K', (55, nat(55)), (4, -24), textcoords='offset points', color=c)
    a.plot(55, 79.5, 'o', color=INK, ms=10); a.annotate('allowed: 79.5 K', (55, 79.5), (-10, 10), textcoords='offset points', ha='right') ; a.plot([55, 55, 0], [0, 79.5, 79.5], color=GREY, lw=1.1, ls=(0, (4, 4))); b.axhline(1.45, color=INK, lw=1.4, ls=(0, (5, 4))); b.text(4.6, 1.4, 'needed: 1.45 K/W', ha='right', va='top')
    a.set_xlim(0, 80); a.set_ylim(0, 125); b.set_xlim(0, 6); b.set_ylim(0, 4); a.set_xlabel('Loss (W)'); a.set_ylabel('$T_s - T_a$ (K)'); b.set_xlabel('Air speed between the fins (m/s)'); b.set_ylabel('$R_{sa}$ (K/W)'); a.set_title('Natural convection', fontweight='bold', fontsize=18); b.set_title('With a fan', fontweight='bold', fontsize=18); return f

@fig('EE463/B12_derating')
def derating():
    f, ax = plot(7.8, 5.8, 'Ambient temperature $T_a$ (°C)', 'Allowed loss (W)'); T = np.linspace(0, 125, 50); ax.plot(T, (125 - T) / 2, color=ORANGE); ax.set_xlim(0, 135); ax.set_ylim(0, 68)
    for t, n, c, dx, dy in ((25, 'datasheet', GREY, 10, 10), (70, 'commercial', BLUE, 10, 10), (85, 'industrial', GREEN, 10, 10), (125, 'military', RED, -8, 52)):
        p = (125 - t) / 2; ax.plot(t, p, 'o', color=c, ms=10, zorder=5, clip_on=False); ax.plot([t, t], [0, p], color=c, lw=1.3, ls=(0, (4, 4))); ax.annotate(f'{n}: {p:g} W', (t, p), (dx, dy), textcoords='offset points', color=c, ha='left' if t < 100 else 'center')
    ax.text(133, 63, '$T_j$ = 125 °C, 2 K/W in total', color=GREY, ha='right'); return f

@fig('EE463/B12_tim')
def tim():
    """TO-247, 2.5 cm2: t/(kA) per layer"""
    Ar = 2.5e-4; R = lambda t, k: t * 1e-3 / k / Ar; g = R(.05, 2.); D = [('air gap, 0.05 mm', R(.05, .026), 0), ('grease, 0.05 mm', g, 0), ('silicone pad, 0.25 mm', R(.25, 1.5), 1), ('mica, 0.1 mm', R(.1, .5), 1), ('alumina 1 mm + grease', R(1, 25) + 2 * g, 1), ('adhesive epoxy, 0.1 mm', R(.1, 1.), 1)]
    print([(n, round(r, 2)) for n, r, _ in D]); f, ax = plt.subplots(figsize=(6, 5.6)); ax.spines[['top', 'right', 'left']].set_visible(False); ax.set_yticks([]); ax.set_xlim(0, 1.12); ax.set_ylim(-.6, 6.4)
    for y, (n, r, ins) in zip(range(5, -1, -1), D):
        c = GREEN if ins else ORANGE if r < 1 else RED; ax.barh(y, min(r, 1.0), .6, color=c); ax.text(-.02, y, n, ha='right', va='center'); ax.text(min(r, 1.0) + .015, y, f'{r:.1f}' if r > 1 else f'{r:.2f}', va='center', color=c, fontweight='bold')
        if r > 1: ax.plot([.9, .92], [y - .4, y + .4], color='white', lw=6)
    ax.text(.0, 6.1, 'conducts', color=ORANGE, va='center'); ax.text(.36, 6.1, 'insulates electrically', color=GREEN, va='center'); ax.set_xlabel('$R_{cs}$ of a TO-247 (K/W)'); ax.set_xticks([0, .2, .4, .6, .8]); return f

"""Package C9 (EE463/08 to 15): pictures instead of tables and text slides"""
from A12_lib import *

# ---------- small drawings straight on matplotlib axes ----------
def valve(ax, x, y, s=.34, up=True, gate=False, color=INK, fill='white', lw=2):
    k = 1 if up else -1; ax.add_patch(Polygon([(x - s, y - .8 * k * s), (x + s, y - .8 * k * s), (x, y + .8 * k * s)], fc=fill, ec=color, lw=lw, zorder=4)); ax.plot([x - s, x + s], [y + .8 * k * s] * 2, color=color, lw=lw + .6, zorder=4)
    if gate: ax.plot([x + .2 * s, x + 1.5 * s], [y + .8 * k * s, y + 1.75 * k * s], color=color, lw=lw, zorder=4)
def igbt(ax, x, y, s=.34, color=INK, lw=2):
    """IGBT with collector on top and its diode on the right"""
    ax.plot([x, x, x - s], [y + 1.7 * s, y + s, y + .35 * s], color=color, lw=lw); ax.annotate('', (x, y - s), (x - s, y - .35 * s), arrowprops=dict(arrowstyle='-|>', color=color, lw=lw, mutation_scale=11, shrinkA=0, shrinkB=0)); ax.plot([x, x], [y - s, y - 1.7 * s], color=color, lw=lw)
    ax.plot([x - s] * 2, [y - .8 * s, y + .8 * s], color=color, lw=lw + 1); ax.plot([x - 1.35 * s] * 2, [y - .7 * s, y + .7 * s], color=color, lw=lw); ax.plot([x - 1.35 * s, x - 2.1 * s], [y, y], color=color, lw=lw)
    q = x + 1.15 * s; ax.plot([x, q, q], [y + 1.35 * s, y + 1.35 * s, y + .5 * s], color=color, lw=lw); ax.plot([x, q, q], [y - 1.35 * s, y - 1.35 * s, y - .5 * s], color=color, lw=lw); valve(ax, q, y, .55 * s, True, color=color, lw=lw - .3)
def ln(ax, *p, color=INK, lw=2, z=3): q = np.array(p, float); ax.plot(q[:, 0], q[:, 1], color=color, lw=lw, zorder=z, solid_joinstyle='round')
def bl(ax, x, y, r=.09): ax.add_patch(Circle((x, y), r, fc=INK, ec='none', zorder=6))
def bare(ax): ax.spines[:].set_visible(False); ax.set_xticks([]); ax.set_yticks([])

# ---------- EE463/14: dc link and cycloconverter ----------
def cyclo_wave(ratio, m=.85, phi=np.radians(35), n=20000):
    x = np.linspace(0, 2 * np.pi, n); V = [np.sin(ratio * x + 2 * np.pi * k / 6) for k in range(6)]; ref = m * 3 / np.pi * np.sin(x); cur = np.sin(x - phi); out = np.zeros(n); q = np.pi / 6
    for b in (1, -1):
        al = np.arccos(np.clip(b * ref / np.cos(q), -1, 1))
        for k in range(6):
            de = ratio * x + 2 * np.pi * k / 6 - b * np.pi / 2; on = np.mod(de - al + q, 2 * np.pi) < 2 * q; out = np.where((b * cur >= 0) & on, V[k], out)
    return x, ref, out
@fig('EE463/C9_ac_ac')
def ac_ac():
    """the real circuits of both ways from 50 Hz to 10 Hz with their computed voltages"""
    f = plt.figure(figsize=(11.6, 8)); c1 = f.add_axes([0, .655, 1, .295]); c2 = f.add_axes([0, .16, 1, .295]); t = np.linspace(0, 1, 6000); W = 2 * np.pi
    for c in (c1, c2): c.set_xlim(0, 23.2); c.set_ylim(-.75, 4); bare(c); [ln(c, (.4, y), (1.2, y), color=k) for y, k in zip((2.8, 2, 1.2), PHASE)]
    f.text(.012, .965, 'With a dc link: ac to dc, then dc to ac', fontsize=20, fontweight='bold', va='center'); f.text(.012, .465, 'Cycloconverter: thyristors connect the load directly to the grid', fontsize=20, fontweight='bold', va='center')
    # rectifier, dc link, inverter
    ln(c1, (2.3, 3.7), (18.6, 3.7)); ln(c1, (2.3, .3), (18.6, .3))
    for k, (x, y, col) in enumerate(zip((2.3, 3.7, 5.1), (2.8, 2, 1.2), PHASE)): ln(c1, (1.2, y), (x, y), color=col); ln(c1, (x, .3), (x, 3.7)); valve(c1, x, 3.25, .26); valve(c1, x, .75, .26); bl(c1, x, y)
    ln(c1, (9.3, 3.7), (9.3, 2.16)); ln(c1, (9.3, 1.84), (9.3, .3)); [ln(c1, (8.7, y), (9.9, y), lw=3.6, color=PURPLE) for y in (2.16, 1.84)]; c1.text(8.35, 2, 'dc link', color=PURPLE, ha='right', va='center', fontsize=18)
    for x, y, col in zip((13.6, 16.1, 18.6), (2.25, 2, 1.75), PHASE):
        ln(c1, (x, y), (21, y), color=col); bl(c1, x, y)
        for m in (3.0, 1.0): ln(c1, (x, m + .53), (x, m + .7)); igbt(c1, x, m, .31); ln(c1, (x, m - .53), (x, m - .7))
        ln(c1, (x, 2.3), (x, 1.7))
    c1.add_patch(Circle((21.7, 2), 1.1, fc='white', ec=INK, lw=2.2, zorder=5)); c1.text(21.7, 2, 'M', ha='center', va='center', fontsize=22, zorder=6)
    # cycloconverter, one load phase
    for q0, up, col, nm in ((3.2, True, RED, 'P: positive current'), (11.4, False, BLUE, 'N: negative current')):
        for k, (y, cl) in enumerate(zip((2.8, 2, 1.2), PHASE)):
            x = q0 + 1.5 * k; ln(c2, (1.2, y), (x, y), color=cl, z=2); ln(c2, (x, .3), (x, 3.7), color=INK); valve(c2, x, 3.25, .26, up, True, col, col); valve(c2, x, .72, .26, up, True, col, col); bl(c2, x, y)
        ln(c2, (q0, 3.7), (q0 + 3, 3.7)); ln(c2, (q0, .3), (q0 + 3, .3)); c2.text(q0 + 1.5, -.12, nm, color=col, ha='center', va='top', fontsize=17)
    ln(c2, (6.2, 3.7), (19.9, 3.7)); ln(c2, (6.2, .3), (19.9, .3)); ln(c2, (19.9, 3.7), (19.9, 2.6)); ln(c2, (19.9, 1.4), (19.9, .3)); box(c2, 18.3, 1.4, 3.2, 1.2, 'one phase\nof the motor', fontsize=16)
    # voltages under the parts
    def wv(p, xl, yl, cur, name, col):
        a = f.add_axes(p); bare(a); a.axhline(0, color=INK, lw=1.2); [a.plot(t, y, color=c, lw=w) for y, c, w in cur]; a.set_xlim(0, 1); a.set_ylim(*yl); a.set_title(name, fontsize=17, color=col, pad=3); return a
    ph = [(np.sin(W * (5 * t - k / 3)), c, 2) for k, c in enumerate(PHASE)]; vd = np.max([np.sin(W * (5 * t - k / 3)) for k in range(3)], 0) - np.min([np.sin(W * (5 * t - k / 3)) for k in range(3)], 0)
    fc = 27; tri = lambda s: 1 - 4 * np.abs(np.mod(s, 1) - .5); m = .8; T = np.linspace(0, 1, 24000); s = [m * np.sin(W * (T - k / 3)) > tri(fc * T) for k in range(2)]; vab = s[0].astype(float) - s[1]
    wv([.02, .54, .25, .115], None, (-1.15, 1.15), ph, 'grid, 50 Hz', INK); wv([.33, .54, .19, .115], None, (0, 1.95), [(vd, PURPLE, 2.6)], 'almost constant', PURPLE)
    a = wv([.58, .54, .4, .115], None, (-1.15, 1.15), [], 'line voltage of the motor: pulses, any frequency', RED); a.plot(T, vab, color='#e58a98', lw=1); a.plot(t, m * np.sqrt(3) / 2 * np.sin(W * t + np.pi / 6), color=RED, lw=3)
    wv([.02, .012, .25, .108], None, (-1.15, 1.15), ph, 'grid, 50 Hz', INK); x, ref, out = cyclo_wave(5); a = wv([.33, .012, .65, .108], None, (-1.1, 1.1), [], 'motor voltage: cut out of the grid voltages, 10 Hz', RED); [a.plot(x / W, np.sin(5 * x + 2 * np.pi * k / 6), color=LIGHT, lw=1) for k in range(6)]; a.plot(x / W, out, color=INK, lw=2.2); a.plot(x / W, ref, color=RED, lw=3); return f

# ---------- EE463/14: front ends ----------
@fig('EE463/C9_front_ends')
def front_ends():
    """typical harmonic currents of rectifier front ends (values of the Yaskawa table on the original slide)"""
    H = [5, 7, 11, 13, 17, 19, 23, 25]; D = [('6-pulse, no reactor', [80, 58, 18, 10, 7, 6, 5, 2.5], 101.5), ('6-pulse, 2–3 % reactor', [40, 15, 5, 4, 4, 3, 2, 2], 43.6), ('6-pulse, 5 % reactor', [32, 9, 4, 3, 3, 2, 1.5, 1], 33.9), ('6-pulse, harmonic filter', [2.5, 2.5, 2, 2, 1.5, 1, .5, .5], 4.9), ('12-pulse', [3.7, 1.2, 6.9, 3.2, .3, .2, 1.4, 1.3], 8.8), ('18-pulse', [.6, .8, .5, .4, 3, 2.2, .5, .3], 3.9)]
    f, ax = canvas(14.6, 7.1, (-5.1, 15.6), (-6.5, 1.45))
    ax.text(3.85, 1.15, 'Harmonic current, area = % of the fundamental', ha='center', fontsize=19, fontweight='bold'); ax.text(12.2, 1.15, 'THD of the line current', ha='center', fontsize=19, fontweight='bold')
    for i, h in enumerate(H): ax.text(i * 1.1, .55, f'{h}th', ha='center', va='center', color=GREY)
    for j, (n, v, thd) in enumerate(D):
        y = -j * 1.12 - .3; c = RED if thd > 20 else GREEN if thd < 5 else ORANGE; ax.plot([-5, 15.5], [y - .56] * 2, color=SOFT, lw=1.2); ax.text(-.95, y, n, ha='right', va='center', fontsize=19)
        for i, a in enumerate(v): r = .56 * np.sqrt(a / 80); ax.add_patch(Circle((i * 1.1, y), r, fc=c, ec='none', alpha=.85)); r > .27 and ax.text(i * 1.1, y, f'{a:g}', ha='center', va='center', color='white', fontsize=15, fontweight='bold'); .1 < r <= .27 and ax.text(i * 1.1 + r + .07, y, f'{a:g}', ha='left', va='center', fontsize=14, color=GREY)
        ax.add_patch(Rectangle((9.4, y - .3), thd / 101.5 * 4.4, .6, fc=c)); ax.text(9.55 + thd / 101.5 * 4.4, y, f'{thd:g} %', va='center', color=c, fontweight='bold', fontsize=20)
    return f

# ---------- EE463/13: thyristor bridge with overlap ----------
def bridge(al, u):
    """alpha and overlap u in degrees. Upper group: V1 V3 V5, lower group: V2 V4 V6."""
    w = np.linspace(0, 720, 7201); r = np.radians; v = [np.sin(r(w - 120 * k)) for k in range(3)]
    def group(sg):                                                                             # voltage of the terminal and the current of the three valves
        out = np.zeros_like(w); cur = [np.zeros_like(w) for _ in range(3)]; lost = np.zeros(w.size, bool); full = np.zeros_like(w); off = 30 if sg > 0 else 210
        for k in range(3):
            q = np.mod(w - off - 120 * k - al, 360); on = q < 120; ov = q < u; p = (k - 1) % 3; mean = (v[k] + v[p]) / 2; out = np.where(on, np.where(ov, mean, v[k]), out); full = np.where(on, v[k], full); lost |= on & ov
            g = (np.cos(r(al)) - np.cos(r(al + np.minimum(q, u)))) / (np.cos(r(al)) - np.cos(r(al + u))) if u else np.ones_like(w); cur[k] = np.where(on, g, cur[k]); cur[p] = np.where(ov, 1 - g, cur[p])
        return out, cur, lost, full
    P, N = group(1), group(-1); f = plt.figure(figsize=(14.6, 7.1)); X = [.075, .885]; A = [f.add_axes([X[0], y, X[1], h]) for y, h in ((.895, .085), (.795, .085), (.40, .355), (.045, .315))]
    for a in A: bare(a); a.set_xlim(0, 720)
    for a, (_, cur, _, _), nm, lab in ((A[0], P, ('V1', 'V3', 'V5'), 'upper'), (A[1], N, ('V4', 'V6', 'V2'), 'lower')):
        a.set_ylim(-.02, 1.08); a.axhline(0, color=INK, lw=1.2); a.text(-8, .5, lab, ha='right', va='center', color=GREY)
        for k in range(3):
            a.fill_between(w, 0, cur[k], color=PHASE[k], alpha=.28, lw=0); a.plot(np.where(cur[k] > 0, w, np.nan), np.where(cur[k] > 0, cur[k], np.nan), color=PHASE[k], lw=2.4); start = (30 if a is A[0] else 210) + 120 * k + al
            for m in (start - 360, start, start + 360):
                c = m + 60 + u / 2
                if 22 < c < 700: a.text(c, .45, nm[k], ha='center', va='center', color=PHASE[k], fontweight='bold', fontsize=17)
    a = A[2]; a.set_ylim(-1.1, 1.1); a.axhline(0, color=INK, lw=1.2); [a.plot(w, v[k], color=PHASE[k], lw=1.5) for k in range(3)]; a.plot(w, P[0], color=INK, lw=3.2); a.plot(w, N[0], color=INK, lw=3.2)
    for o, _, l, full in (P, N): u and a.fill_between(w, o, full, where=l, color=GREEN, alpha=.45, lw=0)
    a.text(-8, .72, '$v_P$', ha='right', va='center', fontsize=21); a.text(-8, -.72, '$v_N$', ha='right', va='center', fontsize=21); a.text(-8, 0, 'to neutral', ha='right', va='center', color=GREY, fontsize=16)
    b = A[3]; vd = P[0] - N[0]; ll = [v[i] - v[j] for i in range(3) for j in range(3) if i != j]; lo = min(0, vd.min()); b.set_ylim(min(-.02, lo - .05), 1.95); b.axhline(0, color=INK, lw=1.2); [b.plot(w, np.where(q > min(0, lo), q, np.nan), color=LIGHT, lw=1.2) for q in ll]; b.plot(w, vd, color=BLUE, lw=3.2); V = vd[:3600].mean(); b.plot([0, 720], [V, V], color=BLUE, lw=1.8, ls=(0, (6, 4)))
    if u: b.fill_between(w, vd, P[3] - N[3], where=P[2] | N[2], color=GREEN, alpha=.45, lw=0)
    b.text(-8, 1.2, '$v_d$', ha='right', va='center', fontsize=21, color=BLUE); b.text(727, V, f'$V_d$\n{V / np.sqrt(2) * np.sqrt(2) / np.sqrt(3):.2f} $\\hat V_{{LL}}$', color=BLUE, ha='left', va='center', fontsize=16)
    for a in (A[2], b):
        for k in range(12):
            x = 30 + 60 * k + al
            if x < 720: a.axvline(x, color=GREY, lw=.9, ls=(0, (3, 4)), zorder=0)
    if al: a = A[2]; a.annotate('', (150 + al, 1.17), (150, 1.17), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.8, mutation_scale=15, shrinkA=0, shrinkB=0), annotation_clip=False); a.plot([150, 150], [.5, 1.22], color=INK, lw=1.2, clip_on=False); a.text(145, 1.17, f'α = {al}°', ha='right', va='center', fontsize=17)
    if u: f.text(.96, .772, f'green: voltage lost during the overlap, $u$ = {u}°', color=GREEN, ha='right', va='center', fontsize=17)
    print(al, u, 'Vd/VLL peak', V / np.sqrt(3), 'formula', 3 / np.pi * (np.cos(r(al)) + np.cos(r(al + u))) / 2); return f
@fig('EE463/C9_bridge_0_0')
def b1(): return bridge(0, 0)
@fig('EE463/C9_bridge_0_20')
def b2(): return bridge(0, 20)
@fig('EE463/C9_bridge_20_20')
def b3(): return bridge(20, 20)
@fig('EE463/C9_bridge_40_20')
def b4(): return bridge(40, 20)
@fig('EE463/C9_rectification')
def rectification():
    """three phase voltages, half-wave and full-wave rectified"""
    w = np.linspace(0, 720, 4000); v = [np.sin(np.radians(w - 120 * k)) for k in range(3)]; hi, lo = np.max(v, 0), np.min(v, 0); f, A = plt.subplots(3, 1, figsize=(14.6, 7.1), sharex=True, gridspec_kw=dict(hspace=.12, height_ratios=[1.6, 1, 1.35])); f.subplots_adjust(left=.2, right=.9, top=.98, bottom=.06)
    for a in A: bare(a); a.set_xlim(0, 720); a.axhline(0, color=INK, lw=1.2); [a.axvline(30 + 60 * k, color=LIGHT, lw=1, ls=(0, (3, 4)), zorder=0) for k in range(12)]
    a, b, c = A; [a.plot(w, v[k], color=PHASE[k], lw=2.6) for k in range(3)]; [a.text(90 + 120 * k, 1.05, f'$v_{"abc"[k]}$', color=PHASE[k], ha='center', va='bottom', fontsize=21) for k in range(3)]; a.fill_between(w, lo, hi, color=SOFT, zorder=0); a.plot(w, hi, color=INK, lw=3.4); a.plot(w, lo, color=INK, lw=3.4); a.set_ylim(-1.1, 1.3)
    [b.plot(w, np.where(q > 0, q, np.nan), color=PHASE[k], lw=1.4) for k, q in enumerate(v)]; b.plot(w, hi, color=INK, lw=3.4); b.set_ylim(0, 1.1); b.axhline(hi.mean(), color=GREEN, lw=1.8, ls=(0, (6, 4)))
    [c.plot(w, np.where(v[i] - v[j] > 0, v[i] - v[j], np.nan), color=LIGHT, lw=1.3) for i in range(3) for j in range(3) if i != j]; c.plot(w, hi - lo, color=BLUE, lw=3.4); c.set_ylim(0, 1.85); c.axhline((hi - lo).mean(), color=GREEN, lw=1.8, ls=(0, (6, 4)))
    for a, n, s, m in ((A[0], 'Three phases', 'black: highest and\nlowest phase', None), (A[1], 'Half-wave, 3 diodes', 'highest phase\nto neutral', f'{hi.mean():.2f} $\\hat V_{{ph}}$'), (A[2], 'Full-wave, 6 diodes', 'distance between the\ntwo black curves', f'{(hi - lo).mean():.2f} $\\hat V_{{ph}}$')):
        y = np.mean(a.get_ylim()); a.text(-14, y + .12 * np.ptp(a.get_ylim()), n, ha='right', va='center', fontsize=20, fontweight='bold'); a.text(-14, y - .17 * np.ptp(a.get_ylim()), s, ha='right', va='center', fontsize=17, color=GREY); m and a.text(728, float(m.split()[0]), m, color=GREEN, va='center', fontsize=18)
    for k in range(0, 9, 2): A[2].text(90 * k, -.06, f'{90 * k}°', ha='center', va='top')
    return f

# ---------- EE463/10: filters ----------
@fig('EE463/C9_filter_positions')
def positions():
    """where a filter sits, what it removes: before and after, computed"""
    f = plt.figure(figsize=(14.6, 7.3)); t = np.linspace(0, 2, 3000); FIL = '#efe6f6'
    def row(y, name, sub):
        f.text(.004, y + .255, name, fontsize=20, fontweight='bold', va='center'); f.text(.004, y + .212, sub, fontsize=16, color=GREY, va='center'); c = f.add_axes([0, y, .47, .2]); a, b = f.add_axes([.44, y + .015, .24, .21]), f.add_axes([.75, y + .015, .24, .21]); [bare(q) for q in (a, b)]; f.text(.715, y + .115, '→', fontsize=30, ha='center', va='center', color=PURPLE); return c, a, b
    def show(a, x, y, col, lim, txt, ref=None):
        a.axhline(0, color=INK, lw=1.2); ref is not None and a.plot(x, ref, color=LIGHT, lw=1.6); a.plot(x, y, color=col, lw=3); a.set_xlim(x[0], x[-1]); a.set_ylim(*lim); a.set_title(txt, fontsize=17, color=col, pad=4)
    W = 2 * np.pi; par = lambda *z: 1 / sum(1 / np.array(z)); L_ = .1
    # 1 rectifier output, 100 Hz
    c, a, b = row(.70, 'Rectifier output', '100 Hz ripple on the load'); d = circuit(); area(d, [(3.0, -.35), (7.4, -.35), (7.4, 2.9), (3.0, 2.9)], FIL); blk(d, (1.2, 1.2), 1.5, 2.9, ''); two(d, 'D', (1.2, .5), (1.2, 1.9)); poly(d, (-.6, 1.8), (.45, 1.8)); poly(d, (-.6, .6), (.45, .6)); T(d, -.9, 1.2, '~', size=26); poly(d, (1.95, 2.4), (3.3, 2.4)); two(d, 'L', (3.3, 2.4), (5.8, 2.4), color=PURPLE); two(d, 'C', (6.3, 2.4), (6.3, 0), color=PURPLE); poly(d, (5.8, 2.4), (9.4, 2.4)); poly(d, (1.95, 0), (9.4, 0)); two(d, 'Z', (9.4, 2.4), (9.4, 0), 'load', (.45, 0)); T(d, 4.6, .75, 'L, C or LC', color=PURPLE); panel(c, d, (-1.6, 14.4), (-.55, 3.1))
    s = np.abs(np.sin(np.pi * t)); k = np.arange(1, 30); y = 2 / np.pi * np.ones_like(t)
    for n in k: w = W * 100 * n; Z = par(1 / (1j * w * 2200e-6), 50); y = y + np.real(-4 / np.pi / (4 * n * n - 1) * Z / (Z + 1j * w * 20e-3) * np.exp(1j * W * n * t))
    show(a, t, s, BLUE, (0, 1.1), 'rectified voltage'); show(b, t, y, GREEN, (0, 1.1), 'load voltage', s); print('ripple', np.ptp(y) / y.mean())
    # 2 ac side
    c, a, b = row(.375, 'AC side', '5th, 7th, 11th … harmonics'); d = circuit(); area(d, [(3.2, -.95), (8.1, -.95), (8.1, 2.9), (3.2, 2.9)], FIL); d.add(elm.SourceSin().endpoints((-.4, 0), (-.4, 2.4))); two(d, 'L', (.3, 2.4), (2.8, 2.4)); poly(d, (-.4, 2.4), (.3, 2.4)); T(d, 1.55, 1.75, 'grid $L_g$', size=16); poly(d, (2.8, 2.4), (9.0, 2.4)); gnd(d, -.4, 0)
    for x, h in ((4.0, '5'), (5.5, '7'), (7.0, '11')): two(d, 'L', (x, 2.4), (x, 1.1), color=PURPLE, scale=1); two(d, 'C', (x, 1.1), (x, -.2), color=PURPLE, scale=.95); gnd(d, x, -.25, s=.32, color=PURPLE); dot(d, (x, 2.4)); T(d, x + .3, .95, h, 'left', color=PURPLE, size=16)
    T(d, 8.3, .2, 'tuned traps', 'left', color=PURPLE); blk(d, (9.9, 2.4), 1.8, 1.5, ''); two(d, 'D', (9.4, 2.4), (10.4, 2.4), scale=.9); T(d, 9.9, 1.12, 'rectifier', size=16); panel(c, d, (-1.6, 14.4), (-1.05, 3.25))
    hh = [h for h in range(1, 200, 2) if h % 3]; Lg = 1e-3; tr = [(5, 100e-6), (7, 60e-6), (11, 40e-6), (13, 30e-6)]; i0 = np.zeros_like(t); i1 = np.zeros_like(t)
    for h in hh:
        w = W * 50 * h; zt = [1 / (1j * w * C) + 1j * w / ((W * 50 * n) ** 2 * C) + 1 / (W * 50 * n * C) / 60 for n, C in tr]; zt.append(25); H = 1 if h == 1 else par(*zt) / (par(*zt) + 1j * w * Lg); g = 4 / (np.pi * h) * np.cos(h * np.pi / 6); i0 = i0 + g * np.sin(W * h * t); i1 = i1 + np.abs(H) * g * np.sin(W * h * t + np.angle(H))
    show(a, t, i0, RED, (-1.35, 1.35), 'current of the rectifier'); show(b, t, i1, GREEN, (-1.35, 1.35), 'current from the grid', i0)
    # 3 dc/dc input
    c, a, b = row(.05, 'DC/DC input', 'switching-frequency pulses'); d = circuit(); area(d, [(1.6, -.35), (8.1, -.35), (8.1, 2.9), (1.6, 2.9)], FIL); d.add(elm.SourceV().endpoints((-.4, 0), (-.4, 2.4))); poly(d, (-.4, 2.4), (1.9, 2.4)); two(d, 'L', (1.9, 2.4), (4.4, 2.4), color=PURPLE); two(d, 'C', (4.9, 2.4), (4.9, 0), color=PURPLE); two(d, 'R', (6.7, 2.4), (6.7, 1.15), color=PURPLE, scale=.8); two(d, 'C', (6.7, 1.15), (6.7, 0), color=PURPLE, scale=.95); dot(d, (4.9, 2.4), (6.7, 2.4), (4.9, 0), (6.7, 0)); poly(d, (4.4, 2.4), (9.0, 2.4)); poly(d, (-.4, 0), (9.0, 0)); blk(d, (9.9, 1.2), 1.8, 2.9, 'buck'); T(d, 2.98, .85, 'damped LC', color=PURPLE); panel(c, d, (-1.6, 14.4), (-.55, 3.1))
    q = (np.mod(t, 1) < .5) * 1.; y = .5 * np.ones_like(t)
    for n in range(1, 80, 2): w = W * 1e5 * n; Z = par(1 / (1j * w * 22e-6), .3 + 1 / (1j * w * 100e-6)); H = Z / (Z + 1j * w * 4.7e-6); y = y + np.abs(H) * 2 / (np.pi * n) * np.sin(W * n * t + np.angle(H))
    show(a, t, q, RED, (0, 1.15), 'current of the buck'); show(b, t, y, GREEN, (0, 1.15), 'current from the supply', q); return f

def inwaves(C, el=(100e-6, .3), L=1e-6, Io=5, D=.5, fs=1e5):
    """rms current of the electrolytic and p-p input ripple: ceramic C, electrolytic (C, ESR), cable L"""
    t = np.linspace(0, 1, 2000, endpoint=False); v = np.zeros_like(t); ie = 0
    for h in range(1, 120):
        w = 2 * np.pi * h * fs; am = 2 * Io / (h * np.pi) * np.sin(h * np.pi * D); Y = 1 / (.03 + 1j * w * L) + (1 / (.003 + 1 / (1j * w * C)) if C else 0); Ye = 1 / (el[1] + 1 / (1j * w * el[0])); Z = 1 / (Y + Ye); v = v - np.real(am * Z * np.exp(2j * np.pi * h * (t - D / 2))); ie += (am * abs(Z * Ye)) ** 2 / 2
    return np.sqrt(ie), np.ptp(v)
@fig('EE463/C9_how_much_ceramic')
def how_much():
    """electrolytic current and input ripple against the ceramic capacitance, same model as the filter explorer"""
    x = np.geomspace(.8, 60, 90); Y = np.array([inwaves(c * 1e-6) for c in x]); P = {c: inwaves(c * 1e-6) for c in (4.7, 10, 22, 47)}; print('none', inwaves(0), P); f, A = plt.subplots(1, 2, figsize=(14.6, 5.3)); f.subplots_adjust(wspace=.2)
    for a, k, col, n in ((A[0], 0, RED, 'Current in the electrolytic (A rms)'), (A[1], 1, BLUE, 'Input ripple (V p-p)')):
        a.spines[['top', 'right']].set_visible(False); a.grid(color=SOFT, lw=1.2); a.set_axisbelow(True); a.set_xscale('log'); a.set_xlim(.8, 62); a.set_ylim(0, 2.9); a.set_xticks([1, 2.2, 4.7, 10, 22, 47]); a.set_xticklabels(['1', '2.2', '4.7', '10', '22', '47']); a.minorticks_off(); a.set_xlabel('Ceramic capacitance, real value (µF)'); a.set_title(n, color=col, fontsize=20, fontweight='bold', loc='left', pad=12); a.plot(x, Y[:, k], color=col, lw=3.4)
        for c, v in P.items(): best = c == 22; a.plot(c, v[k], 'o', ms=15 if best else 10, color=GREEN if best else INK, zorder=5); a.annotate(f'{v[k]:.1f}', (c, v[k]), (15, -5) if best else (6, 12), textcoords='offset points', fontsize=21 if best else 18, fontweight='bold' if best else None, color=GREEN if best else INK)
        z = inwaves(0)[k]; a.plot([.8, 1.7], [z, z], color=GREY, lw=1.8, ls=(0, (5, 4))); a.text(.86, z + .06, f'no ceramic: {z:.1f}', color=GREY, va='bottom')
    A[0].axhspan(0, .8, color=GREEN, alpha=.12, lw=0); A[0].axhline(.8, color=GREEN, lw=2); A[0].text(.86, .7, 'rated for 0.8 A', color=GREEN, va='top', fontsize=18); return f

# question slides: the bridge of slide 5 with the filter that is asked for
def question(kind):
    d = circuit(); xa, xb, t = 4.4, 6.8, 5; two(d, 'AC', (0, 1), (0, 4), '$v_s$', (-.75, 0)); poly(d, (0, 4), (0, 4.3), (1.9, 4.3), (1.9, 3.1), (xa, 3.1)); head(d, (2, 3.1), (3.4, 3.1), .34, RED); T(d, 3.1, 3.65, '$i_s$', color=RED)
    poly(d, (0, 1), (0, .7), (1.9, .7), (1.9, 1.9), (xa - .25, 1.9)); d.add(elm.Arc2(arrow=None, k=-.9).at((xa - .25, 1.9)).to((xa + .25, 1.9))); poly(d, (xa + .25, 1.9), (xb, 1.9))
    for x, m in ((xa, 3.1), (xb, 1.9)): two(d, 'D', (x, 0), (x, 2.1)); two(d, 'D', (x, 2.9), (x, t)); poly(d, (x, 2.1), (x, 2.9)); dot(d, (x, m), (x, t), (x, 0))
    T(d, xa - .45, 4.45, '$i_1$', 'right', color=RED); head(d, (xa, 4.4), (xa, 4.9), .34, RED); area(d, [(8.6, -.7), (12.8, -.7), (12.8, 6.2), (8.6, 6.2)], '#efe6f6')
    if 'L' in kind: poly(d, (xa, t), (9, t)); two(d, 'L', (9, t), (11.4, t), '$L$', (0, .75), PURPLE, size=21); poly(d, (11.4, t), (14.8, t))
    else: poly(d, (xa, t), (14.8, t))
    if 'C' in kind: two(d, 'C', (12, t), (12, 0), '$C$', (-.55, 0), PURPLE, size=21); dot(d, (12, t), (12, 0))
    poly(d, (xa, 0), (14.8, 0)); two(d, 'Z', (14.8, t), (14.8, 0), '$R$', (-.5, 0)); pm(d, (15.7, 4.2), (15.7, .8), '$v_L$'); f0 = S(d); plt.close(f0)
    f = plt.figure(figsize=(14.6, 5.6)); a = f.add_axes([0, .02, .57, .96]); d2 = d; panel(a, d2, (-1.6, 16.6), (-.9, 6.3)); w = np.linspace(0, 2 * np.pi, 500)
    for k, (y, n, c) in enumerate((('v', '$v_L$', BLUE), ('i', '$i_1$', RED), ('s', '$i_s$', RED))):
        b = f.add_axes([.64, .70 - .32 * k, .35, .24]); bare(b); y == 'v' and b.plot(w, np.abs(np.sin(w)), color=LIGHT, lw=2.4); axis(b, n, r'$\omega t$', x=(0, 2 * np.pi), y=(0, 1) if y != 's' else (-.5, .5)); b.text(np.pi, .5 if y != 's' else .3, '?', color=c, fontsize=34, ha='center', va='center', fontweight='bold'); xmarks(b, {np.pi: r'$\pi$', 2 * np.pi: r'$2\pi$'})
    return f
@fig('EE463/C9_question_L')
def ql(): return question('L')
@fig('EE463/C9_question_C')
def qc(): return question('C')
@fig('EE463/C9_question_LC')
def qlc(): return question('LC')

# ---------- EE463/09: what a snubber does ----------
def turn_off(Rs=0, Cs=0, Ls=20e-9, Cp=500e-12, I=6., tf=10e-9, V=48., Rl=.4, T=400e-9, dt=1e-11):
    n = int(T / dt); i, v, u, on = I, 0., 0., False; out = np.zeros(n)
    for k in range(n):
        isw = max(0., I * (1 - k * dt / tf)); ic = (v - u) / Rs if Cs else 0.; on = on or v >= V
        if on: i += (V - v - Rl * i) / Ls * dt
        v += (i - isw - ic) / Cp * dt; u += ic / Cs * dt if Cs else 0; out[k] = v
    return np.arange(n) * dt * 1e9, out
@fig('EE463/C9_why_snubber')
def why_snubber():
    """48 V, 6 A turn-off of the project buck without and with 6.8 ohm + 2 nF"""
    t, a = turn_off(); _, b = turn_off(6.8, 2e-9); f, (p, q) = plt.subplots(2, 1, figsize=(9.2, 7.6), gridspec_kw=dict(hspace=.5, height_ratios=[1.5, 1])); print(a.max(), b.max(), 'slope', np.gradient(a, t).max(), np.gradient(b, t).max())
    for x in (p, q): x.spines[['top', 'right']].set_visible(False); x.grid(color=SOFT, lw=1.2); x.set_axisbelow(True)
    p.plot(np.r_[-10, t], np.r_[0, a], color=GREY, lw=2.4); p.plot(np.r_[-10, t], np.r_[0, b], color=BLUE, lw=3.6); p.set_xlim(-10, 150); p.set_ylim(0, 100); p.set_xlabel('Time after turn-off (ns)'); p.set_ylabel('Voltage of the switch (V)'); p.axhline(48, color=INK, lw=1.2, ls=(0, (5, 4)))
    p.text(150, 88, 'without snubber: %.0f V' % a.max(), color=GREY, ha='right', fontsize=19, fontweight='bold'); p.text(150, 20, 'with RC snubber: %.0f V' % b.max(), color=BLUE, ha='right', fontsize=19, fontweight='bold'); p.text(149, 49.5, '48 V', ha='right', va='bottom', bbox=dict(fc='white', ec='none', pad=.6))
    dB = lambda y: 20 * np.log10(np.abs(np.fft.rfft((y - 48) * np.r_[np.ones(len(y) * 3 // 4), .5 + .5 * np.cos(np.linspace(0, np.pi, len(y) - len(y) * 3 // 4))], 8 * len(y)))); fr = np.fft.rfftfreq(8 * len(a), 1e-11) / 1e6; A, B = dB(a), dB(b); m = (fr > 8) & (fr < 200); z = A[m].max(); q.semilogx(fr[m], A[m] - z, color=GREY, lw=2.4); q.semilogx(fr[m], B[m] - z, color=BLUE, lw=3.4); q.set_xlim(10, 200); q.set_ylim(-45, 6); q.set_xticks([10, 20, 50, 100, 200]); q.set_xticklabels(['10', '20', '50', '100', '200']); q.minorticks_off(); q.set_xlabel('Frequency (MHz)'); q.set_ylabel('Noise (dB)'); k = np.argmax(np.where(m, A, -1e9)); d = A[k] - B[k]; q.annotate('', (fr[k], B[k] - z), (fr[k], 0), arrowprops=dict(arrowstyle='<|-|>', color=GREEN, lw=2, mutation_scale=14, shrinkA=0, shrinkB=0)); q.text(72, -8, f'−{d:.0f} dB\nat {fr[k]:.0f} MHz', color=GREEN, fontweight='bold', va='center', fontsize=18); return f

# ---------- EE463/08 ----------
@fig('EE463/C9_black_or_polished')
def black_or_polished():
    """the same heat sink at 80 C in two finishes; radiation to a 25 C room"""
    q = lambda e: e * 5.67e-8 * (353.15 ** 4 - 298.15 ** 4); f, ax = canvas(10.4, 6.6, (0, 15.2), (0, 9.6)); print(q(.86), q(.05))
    def wave(x, y, L, ang, c, lw): s = np.linspace(0, L, 200); u = np.array([np.cos(ang), np.sin(ang)]); n = np.array([-u[1], u[0]]); p = np.array([x, y]) + s[:, None] * u + .16 * np.sin(2 * np.pi * s / .62)[:, None] * n; ax.plot(p[:, 0], p[:, 1], color=c, lw=lw, zorder=8); e = np.array([x, y]) + L * u; ax.annotate('', e + .3 * u, e - .02 * u, arrowprops=dict(arrowstyle='-|>', color=c, lw=lw, mutation_scale=18, shrinkA=0, shrinkB=0), zorder=8)
    for x0, e, n, cols, L, lw in ((1.0, .86, 'Black anodized', ('#3a3d42', '#5a5e66', '#222428'), 1.9, 3.4), (8.8, .05, 'Polished', ('#d5dae1', '#f6f8fa', '#aab2bd'), .55, 1.5)):
        o = (x0, 4.1); cuboid(ax, 0, 0, 0, 3, 3, .35, o, *cols)
        for k in range(9): cuboid(ax, 0, k * 2.9 / 8, .35, 3, .1, 1.35, o, *cols, zo=3 + .1 * k, lw=1)
        for (u, v, z), a in (((1.5, 3, 1.0), -.55), ((2.6, 3, 1.0), -.30), ((.4, 3, 1.0), -.8), ((1.5, 1.5, 1.75), 1.57), ((.5, .5, 1.75), 1.95), ((2.4, 2.4, 1.75), 1.15)): x, y = iso(u, v, z, o); wave(x, y, L * (1 if a > 0 else .8), a, RED, lw)
        c = x0 + 2.6; ax.text(c, 9.1, n, ha='center', fontsize=22, fontweight='bold'); ax.text(c, 1.35, f'$\\epsilon$ = {e:g}', ha='center', fontsize=22); ax.text(c, .35, f'{q(e):.0f} W/m²', ha='center', fontsize=25, color=RED, fontweight='bold')
    ax.text(7.45, .42, 'both at 80 °C,\nroom 25 °C', ha='center', va='center', color=GREY, fontsize=17); return f
@fig('EE463/C9_to247')
def to247():
    """TO-247 with the thermal resistances that have to be found in the datasheet"""
    f, ax = canvas(10.4, 6.8, (0, 15.2), (0, 10.4)); o = (2.2, 5.0)
    cuboid(ax, 0, 0, 0, 5.2, 4, .35, o, '#c98a4a', '#eab676', '#a86f34')                                # copper base = case
    for k in range(3): cuboid(ax, -2.6, .55 + 1.2 * k, .5, 2.7, .42, .16, o, '#b9bfc8', '#e4e7ec', '#9aa1ad', zo=1.8)
    cuboid(ax, .15, .15, .35, 4.9, 3.7, .12, o, '#4a4e55', '#6a6f78', '#33363c', zo=3); cuboid(ax, 1.9, .55, .47, 1.9, 1.35, .16, o, '#d5a5ad', '#f2c5cc', '#b98790', zo=4); cuboid(ax, 1.9, 2.35, .47, 1.1, 1.05, .16, o, '#d5a5ad', '#f2c5cc', '#b98790', zo=4)
    p = iso(2.85, 1.2, .63, o); q = iso(2.45, 2.87, .63, o); note(ax, 'IGBT chip', p, (6.4, 9.6), INK, fontsize=20, zorder=9); note(ax, 'diode chip', q, (11.6, 8.7), INK, fontsize=20, zorder=9); note(ax, 'case (copper)', iso(4.9, 4, .18, o), (12.9, 6.2), INK, fontsize=20, zorder=9)
    ax.add_patch(FancyBboxPatch((.5, .3), 14.2, 2.0, boxstyle='round,pad=0,rounding_size=.2', fc='#f7f7f8', ec='none'))
    for x, n, s, c in ((2.9, '$R_{jc}$ = ?', 'IGBT chip to case', ORANGE), (7.6, '$R_{jc}$ = ?', 'diode chip to case', ORANGE), (12.3, '$R_{ja}$ = ?', 'to the air, no heat sink', BLUE)): ax.text(x, 1.65, n, ha='center', va='center', fontsize=25, color=c); ax.text(x, .8, s, ha='center', va='center', fontsize=18)
    for a, b in ((p, (3.6, 2.45)), (q, (7.9, 2.45))): ax.annotate('', b, (a[0], a[1] - .2), arrowprops=dict(arrowstyle='-|>', color=ORANGE, lw=3.4, mutation_scale=22, shrinkA=4, shrinkB=0), zorder=10)
    for k in range(3): s = np.linspace(0, 1.5, 100); xx = 11.4 + .7 * k; ax.plot(xx + .13 * np.sin(5 * s * 1.3), 4.2 - s + 0, color=BLUE, lw=2.6); ax.annotate('', (xx, 2.4), (xx + .13 * np.sin(5 * 1.5 * 1.3), 2.72), arrowprops=dict(arrowstyle='-|>', color=BLUE, lw=2.6, mutation_scale=16, shrinkA=0, shrinkB=0))
    return f

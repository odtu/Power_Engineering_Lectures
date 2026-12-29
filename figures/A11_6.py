"""EE463/14 Other converter topologies: multi-pulse rectifiers and cycloconverters"""
from A11_lib import *
A = PHASE

@fig('EE463/phase_shift')
def phase_shift():
    f, ax = canvas(7.6, 5.6, (-4.6, 6), (-4.1, 4)); L, k = 3.6, 1.0; u = lambda a: np.array([np.cos(np.radians(a)), np.sin(np.radians(a))]); c = {90: RED, 210: ORANGE, 330: BLUE}; tip = {}
    for a in (90, 210, 330):
        p = L * u(a); s = (a - 120) % 360; q = p + k * 1.35 * u(s); tip[a] = q; vec(ax, (0, 0), p, color=c[a]); vec(ax, p, q, color=c[s], lw=2.2); vec(ax, (0, 0), q, color=c[a], ls=(0, (5, 3)), lw=2.2)
    d = np.degrees(np.arctan2(tip[90][1], tip[90][0])); angle(ax, (0, 0), 1.9, d, 90, color=RED); m = np.radians((90 + d) / 2); note(ax, 'Phase shift', (1.9 * np.cos(m), 1.9 * np.sin(m)), (3.7, 1.0)); return f

@fig('EE463/12_pulse')
def pulse12():
    f, ax = waves(1, w=11.5, h=5.6); t = np.linspace(0, 360, 4000); V = [abs(np.sin(np.radians(t + 30 * k))) for k in range(6)]
    for k in range(6): ax.plot(t, V[k], color=(RED, BLUE)[k % 2], lw=2, alpha=.75)
    ax.plot(t, np.max(V, axis=0), color=INK, lw=4.5); axis(ax, '', r'$\omega t$', x=(0, 372), y=(0, 1.15)); xmarks(ax, {90: '90°', 180: '180°', 270: '270°', 360: '360°'}); ax.annotate('output voltage', (225, 1.0), (285, 1.24), ha='center', va='center', arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.4, mutation_scale=15), bbox=dict(fc='white', ec=INK, lw=1.3, pad=5))
    ax.text(20, 1.24, 'star bridge', color=RED, va='center'); ax.text(90, 1.24, 'delta bridge, shifted by 30°', color=BLUE, va='center'); ax.set_ylim(-.1, 1.36); return f

def six(t):
    """phase current of a six-pulse bridge with smooth dc current 1, conduction 120°, in phase with sin(t)"""
    s = np.sin(t); return np.where(abs(s) > .5, np.sign(s), 0.)
def through_delta(t): return (six(t + np.pi / 6) - six(t + np.pi / 6 - 2 * np.pi / 3) * 1) / np.sqrt(3)
@fig('EE463/A11_12pulse_line_currents')
def line12():
    f, axs = waves(3, w=10.5, ratios=[1, 1, 1.75], h=2.3); t = np.linspace(0, 4 * np.pi, 8000); i1 = six(t); i2 = (six(t + np.pi / 6) + six(t - np.pi / 6)) / np.sqrt(3); s = i1 + i2; R = np.sqrt(3)
    for ax, y, n, c in ((axs[0], i1, '$i_{a1}$', RED), (axs[1], i2, '$i_{a2}$', BLUE), (axs[2], s, '$i_a=i_{a1}+i_{a2}$', INK)):
        ax.plot(t, y, color=c)
        if c == INK: ax.plot(t, 4 * R / np.pi * np.sin(t), color=GREY, lw=1.6, ls=(0, (5, 4)))
        axis(ax, '', r'$\omega t$', x=(0, 4 * np.pi), y=(-1.1 * y.max(), 1.1 * y.max())); ax.text(-.35, 0, n, color=c, ha='right', va='center'); [ax.text(q * np.pi, -1.18 * y.max(), {1: r'$\pi$', 2: r'$2\pi$', 3: r'$3\pi$'}[q], ha='center', va='top') for q in (1, 2, 3) if c == INK]; [ax.plot([q * np.pi] * 2, [-1.12 * y.max(), 1.12 * y.max()], color=LIGHT, lw=1.2, ls=(0, (4, 4)), zorder=0) for q in (1, 2, 3)]
    axs[0].text(4 * np.pi, 1.35, 'star secondary', ha='right', color=RED); axs[1].text(4 * np.pi, 1.35, 'delta secondary', ha='right', color=BLUE); axs[2].text(4 * np.pi, 2.35, 'line current and its fundamental', ha='right'); return f

def bridge(ax, x, y, name=None, w=2.3, h=2):
    ax.add_patch(Rectangle((x, y - h / 2), w, h, fc='white', ec=INK, lw=2, zorder=2)); ln(ax, (x, y - h / 2), (x + w, y + h / 2), lw=1.2, z=3); valve(ax, (x + .32 * w, y + .08 * h), (x + .32 * w, y + .46 * h), z=.17, gate=False)
    if name: tx(ax, x + .7 * w, y - .25 * h, name, fs=15)
def slashes(ax, x, y):
    for k in (-.12, 0, .12): ln(ax, (x + k - .08, y - .2), (x + k + .08, y + .2), lw=1.4)
@fig('EE463/A11_24pulse_connection')
def p24():
    f, ax = canvas(11.5, 7.2, (-.6, 14.8), (-.5, 9.3)); ys = (8, 5.8, 3.1, .9); xb = 9
    ln(ax, (0, 4.45), (2, 4.45)); slashes(ax, 1, 4.45); tx(ax, .1, 5.1, '3-phase\nsupply'); ln(ax, (2, 1.98), (2, 6.9)); dot(ax, (2, 4.45))
    for (y, sh), pair in zip(((6.9, '+7.5°'), (2, '\u22127.5°')), ((0, 1), (2, 3))):
        ln(ax, (2, y), (3.95, y)); slashes(ax, 3, y); star(ax, (4.75, y), .8, 'Y'); tx(ax, 4.6, y + 1.2, sh, RED); tx(ax, 3.55, y - 1.35, 'phase-shifting\nprimary', fs=15)
        for k, kind, a in zip(pair, 'YD', (0, 30)): c = (5.75, y + (.62 if k == pair[0] else -.62)); star(ax, c, .8, kind); ln(ax, (c[0] + .78, c[1] + (.1 if k == pair[0] else -.1)), (7.4, c[1] + (.1 if k == pair[0] else -.1)), (7.4, ys[k]), (xb, ys[k])); slashes(ax, 8, ys[k]); total = {0: 0, 1: 30, 2: 15, 3: 45}[k]; bridge(ax, xb, ys[k], f'6-pulse'); tx(ax, 8.1, ys[k] + .5, f'{total}°', BLUE)
    for k, y in enumerate(ys):
        ln(ax, (xb + 2.3, y + .6), (12.6, y + .6), (12.6, (ys[k - 1] - .6) if k else 9)); 
        if k == 3: ln(ax, (xb + 2.3, y - .6), (13.6, y - .6))
        else: ln(ax, (xb + 2.3, y - .6), (12.6, y - .6))
    ln(ax, (12.6, 9), (13.6, 9)); [ax.plot(13.7, y, 'o', mfc='white', mec=INK, ms=8, mew=1.8, zorder=5) for y in (9, .3)]; tx(ax, 13.7, 8.5, '+', BLUE); tx(ax, 13.7, .8, '\u2212', BLUE); tx(ax, 13.7, 4.6, '$V_d$', BLUE); return f

@fig('EE463/A11_24pulse_waveforms')
def w24():
    f, axs = plt.subplots(3, 2, figsize=(12.5, 6.6), gridspec_kw=dict(hspace=.35, wspace=.2, width_ratios=[1, 1])); t = np.linspace(0, 2 * np.pi, 2400)
    for r, n in enumerate((6, 12, 24)):
        m = n // 6; al = [np.radians(60 / m * (k - (m - 1) / 2)) for k in range(m)]; v = np.mean([np.max([np.cos(t - a - k * np.pi / 3) for k in range(6)], axis=0) for a in al], axis=0); i = 0
        for a in al: i = i + sum(4 / np.pi / h * np.cos(h * np.pi / 6) * np.sin(h * t - (h - (1 if h % 6 == 1 else -1)) * a) for h in range(1, 6000, 2) if h % 3) / m
        x, y = axs[r]; x.plot(t, v / v.mean(), color=BLUE); x.set_ylim(.84, 1.08); x.set_yticks([.9, 1]); y.plot(t, i / 1.103, color=RED); y.set_ylim(-1.35, 1.35); y.set_yticks([-1, 0, 1]); y.axhline(0, color=GREY, lw=1)
        for q in (x, y): q.spines[['top', 'right']].set_visible(False); q.set_xticks(np.arange(5) * np.pi / 2, ['0', '90°', '180°', '270°', '360°'] if r == 2 else [''] * 5); q.set_xlim(0, 2 * np.pi); q.grid(color=SOFT)
        x.set_ylabel(f'{n} pulse', rotation=0, labelpad=42, va='center', weight='bold'); x.text(6.2, .85, f'ripple {100 * np.ptp(v) / v.mean():.1f} %', ha='right', va='bottom')
    axs[0, 0].set_title('dc output voltage / mean', fontsize=FS); axs[0, 1].set_title('ac line current / its fundamental peak', fontsize=FS); return f

@fig('EE463/48_pulse')
def p48():
    f, ax = canvas(10, 10.4, (-1.2, 21.2), (-23.4, .8)); lw = 1.5
    tx(ax, 7.3, .35, 'Three-level\nGTO converter', fs=13); tx(ax, 12.7, .35, 'Three-level\nGTO converter', fs=13)
    ys = [-1.6 - 2.75 * k - (.5 if k > 3 else 0) for k in range(8)]
    for m in (0, 1):
        X = (lambda x: x) if m == 0 else (lambda x: 20 - x); R = lambda x0, y0, w, h, **k: ax.add_patch(Rectangle((min(X(x0), X(x0 + w)), y0), w, h, ec=INK, lw=lw, **k)); R(2.9, -23.2, 2.9, 23, fc='none')
        ax.add_patch(Circle((X(-.2), -11.6), .75, fc='white', ec=INK, lw=2)); q = np.linspace(-np.pi, np.pi, 40); ax.plot(X(-.2) + .42 * q / np.pi, -11.6 + .32 * np.sin(q), color=INK, lw=1.8); tx(ax, X(.1), -10.35, f'$V_{{s{m + 1}}}$', BLUE, fs=16); tx(ax, X(.1), -9.55, '33 kV, 60 Hz', fs=13); tx(ax, X(1.75), -10.7, '$X_L$', fs=16)
        for dy in (-.4, 0, .4): u = np.linspace(0, 1, 100); ln(ax, (X(np.sqrt(.75 ** 2 - dy ** 2) - .2), -11.6 + dy), *[(X(1.25 + .9 * z), -11.6 + dy + .2 * abs(np.sin(3 * np.pi * z))) for z in u], (X(2.9), -11.6 + dy), lw=lw)
        for k, y in enumerate(ys):
            star(ax, (X(3.62), y), .68, 'Y' if k < 4 else 'D', lw=lw); star(ax, (X(5.05), y), .68, 'D', lw=lw); R(6.3, y - 1.12, 2, 2.24, fc='white')
            tx(ax, X(6.02), y + .95, str(k + 1), RED, fs=14)
            for dy, s in ((.6, 'a_1'), (0, 'b_1'), (-.6, 'c_1')): ln(ax, (X(5.8), y + dy), (X(6.3), y + dy), lw=lw); tx(ax, X(6.55), y + dy, f'${s}$', fs=11)
            for x, up, g in ((7.05, -1, 1), (7.6, 1, 0)): valve(ax, (X(x), y - .55 * up), (X(x), y + .55 * up), z=.17, gate=bool(g), side=(-1 if m else 1), lw=lw)
            ln(ax, (X(7.05), y + .55), (X(7.6), y + .55), lw=lw); ln(ax, (X(7.05), y - .55), (X(7.6), y - .55), lw=lw)
            for dy, s, xr in ((.75, '+', 8.65), (0, 'N', 8.95), (-.75, '\u2212', 9.25)): tx(ax, X(8.1), y + dy, s, fs=11); ln(ax, (X(8.3), y + dy), (X(xr), y + dy), lw=lw)
        for dy, xr in ((.75, 8.65), (0, 8.95), (-.75, 9.25)): ln(ax, (X(xr), ys[0] + dy), (X(xr), ys[-1] + dy), lw=lw); dot(ax, (X(xr), ys[0] + dy), s=4)
    y = ys[0]
    for dy, xr in ((.75, 8.65), (0, 8.95), (-.75, 9.25)): ln(ax, (xr, y + dy), (20 - xr, y + dy), lw=lw)
    for yc, n in ((y + .375, '1'), (y - .375, '2')):
        ax.add_patch(Rectangle((9.7, yc - .06), .6, .12, fc='white', ec='none', zorder=3)); ln(ax, (10, y + (.75 if n == '1' else 0)), (10, yc + .06), lw=lw); ln(ax, (10, yc - .06), (10, y + (0 if n == '1' else -.75)), lw=lw); [ln(ax, (9.75, yc + s * .06), (10.25, yc + s * .06), lw=2) for s in (-1, 1)]; tx(ax, 10.3, yc, f'$C_{n}$', fs=12, ha='left')
    return f

def cyclo(p, ratio=2, m=.98, phi=np.radians(50), n=24000):
    """cycloconverter output by cosine-wave crossing control. p pulses per input period; the bank follows the sign of the load current."""
    x = np.linspace(0, 2 * np.pi, n); V = [np.sin(ratio * x + 2 * np.pi * k / p) for k in range(p)]; ref = {6: .84, 12: .945}[p] * m * np.sin(x); cur = np.sin(x - phi); out = np.zeros(n); q = np.pi / p
    for b in (1, -1):                                                         # positive bank, negative bank
        al = np.arccos(np.clip(b * ref / np.cos(q), -1, 1))                   # firing angle from the crossing of the cosine wave
        for k in range(p):
            de = ratio * x + 2 * np.pi * k / p - b * np.pi / 2                # angle of phase k past its crest (trough for the negative bank)
            on = np.mod(de - al + q, 2 * np.pi) < 2 * q; out = np.where((b * cur >= 0) & on, V[k], out)
    return x, V, ref, cur, out
def cyclo_fig(p):
    x, V, ref, cur, out = cyclo(p); f, (a, b) = waves(2, w=11.5, ratios=[1, 1.15], h=3.1); phi = np.radians(50); X = 2 * np.pi
    a.plot(x, np.sin(x), color=BLUE); a.plot(x, .82 * cur, color=RED); axis(a, '', '', x=(0, X), y=(-1.05, 1.05)); a.text(-.15, .35, 'Desired\noutput', ha='right', va='center'); ar = dict(arrowstyle='-|>', lw=1.2, mutation_scale=13); a.annotate('Voltage', (1.95, .95), (2.5, 1.25), color=BLUE, ha='left', va='center', arrowprops=dict(color=BLUE, **ar)); a.annotate('Current', (2.95, .82 * np.sin(2.95 - phi)), (3.5, .98), color=RED, ha='left', va='center', arrowprops=dict(color=RED, **ar))
    for v in V: b.plot(x, v, color=GREY, lw=1, zorder=1)
    b.plot(x, out, color=INK, lw=2.8, zorder=3); b.plot(x, ref, color=BLUE, lw=2, ls=(0, (5, 3)), zorder=4); axis(b, '', '$t$', x=(0, X), y=(-1.05, 1.05)); b.text(-.15, .35, 'Load\nvoltage', ha='right', va='center')
    e = [0, phi, np.pi, np.pi + phi, X]; from matplotlib.patches import ConnectionPatch
    for q in e[1:]: f.add_artist(ConnectionPatch((q, 0), (q, 1.1), 'data', 'data', axesA=a, axesB=b, color=GREY, lw=1.2, ls=(0, (4, 4))))
    for q0, q1, s in zip(e, e[1:], ('Inverting', 'Rectifying') * 2): a.text((q0 + q1) / 2, -1.42, s, ha='center', va='center', fontsize=FS - 1, bbox=dict(fc='white', ec='none', pad=1), zorder=6)
    return f
@fig('EE463/cycloconverter_6pulse')
def c6(): return cyclo_fig(6)
@fig('EE463/cycloconverter_12pulse')
def c12(): return cyclo_fig(12)

def dual(ax, x, y, phases, rows=3, dy=.9, w=3.2, lw=1.7):
    """two anti-parallel bridges between a left and a right rail. phases: x positions of the ac lines (relative to x). Returns y of the rows"""
    Y = [y - k * dy for k in range(rows)] + [y - (rows + k) * dy - .35 for k in range(rows)]
    for k, yy in enumerate(Y):
        xp = x + phases[k % rows]; P = k < rows
        for a, b in ((x, x + phases[0] - .12), (x + phases[-1] + .12, x + w)):
            if P: valve(ax, (a, yy), (b, yy), z=.17, lw=lw)
            else: valve(ax, (b, yy), (a, yy), z=.17, lw=lw, side=-1)
        ln(ax, (x + phases[0] - .12, yy), (x + phases[-1] + .12, yy), lw=lw); dot(ax, (xp, yy), s=4.5)
    for q in (x, x + w): ln(ax, (q, Y[0]), (q, Y[-1]), lw=lw)
    return Y
@fig('EE463/12pulse_3ph')
def cc12():
    f, ax = canvas(13.6, 7.6, (-1.2, 26.4), (-5.4, 9.6)); lw = 1.7; ph = (1.25, 1.6, 1.95); w = 3.2; G = 8.9; top = 4.6; ln(ax, (4, 9.4), (4 + 2 * G, 9.4), lw=lw)
    ax.add_patch(FancyBboxPatch((1.9, 6.1), 4.2, 2.75, boxstyle='round,pad=0,rounding_size=.2', fc='#ececec', ec=GREY, lw=1.4, zorder=0)); tx(ax, 1.05, 7.5, 'power\ntransformer', GREY, rotation=90, fs=15)
    ax.add_patch(FancyBboxPatch((-.35, 2.35), 8.3, 2.7, boxstyle='round,pad=0,rounding_size=.2', fc='#fbe3e8', ec=RED, lw=1.6, zorder=0)); ax.add_patch(FancyBboxPatch((-.35, -.7), 8.3, 2.75, boxstyle='round,pad=0,rounding_size=.2', fc='#e4ebf7', ec=BLUE, lw=1.6, zorder=0))
    for g in range(3):
        x = g * G; c = x + 3.8; ln(ax, (c + .2, 9.4), (c + .2, 8.6), lw=lw); [ln(ax, (c + .02, 8.75 + k), (c + .38, 8.95 + k), lw=1.2) for k in (0, .14, .28)]; star(ax, (c + .2, 7.95), .72, 'Y', lw=lw); star(ax, (c - .35, 7), .72, 'D', lw=lw); star(ax, (c + .75, 7), .72, 'Y', lw=lw)
        for q, cx, s in ((x, c - .35, -1), (x + w + 1.2, c + .75, 1)):
            Y = dual(ax, q, top, ph, w=w)
            for k in range(3): xx = q + ph[k]; r = k if s < 0 else 2 - k; ya = 6.75 - .33 * (2 - r if s < 0 else 2 - r); ln(ax, (cx + s * .55, 7.35 - .3 * (2 - r) - .1), (xx, 6.35 - .28 * (r if 0 else (2 - r)) + (0)), (xx, Y[3 + k]), lw=1.4, z=1)
        ln(ax, (x + w, Y[1]), (x + w + 1.2, Y[1]), lw=lw); ln(ax, (x + w, Y[4]), (x + w + 1.2, Y[4]), lw=lw); dot(ax, *[(q, Y[k]) for q in (x + w, x + w + 1.2) for k in (1, 4)], s=5)
    b = Y[-1]; yn = -1.35; R = 2 * w + 1.2; yl = -4.9; st = G + R + .9
    ln(ax, (0, b), (0, yn), (R - .18, yn), lw=lw); [ln(ax, *[(q - .18 * np.cos(t), yn + .18 * np.sin(t)) for t in np.linspace(0, np.pi, 12)], lw=lw) for q in (R, st)]; ln(ax, (R + .18, yn), (st - .18, yn), lw=lw); ln(ax, (st + .18, yn), (2 * G, yn), (2 * G, b), lw=lw); ln(ax, (G, b), (G, yn), lw=lw); dot(ax, (G, yn), (0, b), (G, b), (2 * G, b), (R, b), (G + R, b), (2 * G + R, b))
    ln(ax, (R, b), (R, yl), lw=lw); ax.annotate('', (R, -3.6), (R, -3.1), arrowprops=dict(arrowstyle='-|>', color=RED, lw=2, mutation_scale=22), zorder=6); tx(ax, R + .3, -3.3, '$i_{la}$', RED, ha='left', fs=20); ln(ax, (G + R, b), (st, b), (st, yn - .3), lw=lw); rl(ax, (st, yn - .3), (st, yl), amp=.17); rl(ax, (R, yl), (st, yl), amp=.17); rl(ax, (st, yl), (2 * G + R, yl), amp=.17); ln(ax, (2 * G + R, yl), (2 * G + R, b), lw=lw); dot(ax, (st, yl))
    ax.annotate('', (6.3, 6.35), (5.55, 6.85), arrowprops=dict(arrowstyle='-|>', color=RED, lw=1.8, mutation_scale=16), zorder=6); tx(ax, 6.35, 6.95, '$i_{sec}$', RED, ha='left', fs=18); return f

@fig('EE463/A11_cyclo_3ph_3ph')
def cc6():
    f, ax = canvas(13, 7.2, (-1.4, 17.4), (-3.7, 6.7)); lw = 1.7; ph = (1.45, 1.8, 2.15); w = 3.6; G = 6.2; top = 3.8
    for k, n in enumerate('ABC'): ln(ax, (-.7, 6.3 - .45 * k), (2 * G + ph[k], 6.3 - .45 * k), color=PHASE[k], lw=2); tx(ax, -.95, 6.3 - .45 * k, f'${n}$', PHASE[k])
    for g, n in enumerate('abc'):
        x = g * G; Y = dual(ax, x, top, ph, w=w); b = Y[-1]
        for k in range(3): ln(ax, (x + ph[k], 6.3 - .45 * k), (x + ph[k], Y[3 + k]), color=PHASE[k], lw=1.7, z=1); dot(ax, (x + ph[k], 6.3 - .45 * k), color=PHASE[k])
        yl = -2.4; ln(ax, (x + w, b), (x + w, yl), lw=lw); ln(ax, (x, b), (x, yl), lw=lw); rl(ax, (x, yl), (x + w, yl), amp=.17); dot(ax, (x, b), (x + w, b)); ax.annotate('', (x + w, -1.75), (x + w, -1.25), arrowprops=dict(arrowstyle='-|>', color=RED, lw=2, mutation_scale=20), zorder=6); tx(ax, x + w - .3, -1.5, f'$i_{n}$', RED, ha='right'); tx(ax, x + w / 2, -3.1, f'load phase ${n}$')
        for y, s, c in ((Y[1], 'P', RED), (Y[4], 'N', BLUE)): tx(ax, x - .4, y, s, c, weight='bold')
    return f

def thy(ax, q, a, b, up, c):
    m = a + (.33 if a < 1 else .5) * (b - a); d = .45 * up; ln(ax, (q, a), (q, b), color=c); valve(ax, (q, m - d), (q, m + d), z=.24, color=c, side=-1 if up > 0 else 1)
@fig('EE463/A11_cyclo_1ph_circuit')
def cc1():
    f, ax = canvas(11.5, 6, (-1.6, 15), (-1.9, 6.6)); y0, y1, ym = 0, 4.6, 2.3
    for x, up, n, name in ((1.8, 1, 'P', 'Positive converter'), (10, -1, 'N', 'Negative converter')):
        c = RED if n == 'P' else BLUE
        for k, q in enumerate((x, x + 1.8)):
            for a, b in ((y0, ym), (ym, y1)): valve(ax, (q, a if up > 0 else b), (q, b if up > 0 else a), z=.24, color=c, side=-1 if up > 0 else 1) if 0 else thy(ax, q, a, b, up, c)
        ln(ax, (x, y1), (x + 1.8, y1)); ln(ax, (x, y0), (x + 1.8, y0)); tx(ax, x + .9, y1 + 1.2, name, c); ya, yb = ym + .3, ym - .3; s = x - 1.9
        src = (s, ym); ax.add_patch(Circle(src, .5, fc='white', ec=INK, lw=2, zorder=3)); q = np.linspace(-np.pi, np.pi, 40); ax.plot(s + .28 * q / np.pi, ym + .2 * np.sin(q), color=INK, lw=1.8, zorder=4); ln(ax, (s, ym + .5), (s, ym + 1), (s + 1.1, ym + 1), (s + 1.1, ym), (x, ym)); dot(ax, (x, ym), (x + 1.8, ym)); tx(ax, s - .65, ym, '$v_s$', BLUE, ha='right')
        ln(ax, (s, ym - .5), (s, ym - .75), (x - .2, ym - .75)); r = .2; ln(ax, *[(x - r * np.cos(t), ym - .75 + r * np.sin(t)) for t in np.linspace(0, np.pi, 12)]); ln(ax, (x + .2, ym - .75), (x + .9, ym - .75), (x + .9, ym), (x + 1.8, ym))
    ln(ax, (3.6, y1), (6.2, y1)); ln(ax, (3.6, y0), (6.2, y0)); ln(ax, (6.2, y1), (6.2, 5.2), (10.9, 5.2), (10.9, y1)); ln(ax, (6.2, y0), (6.2, -.7), (10.9, -.7), (10.9, y0)); dot(ax, (6.2, y1), (6.2, y0), (10.9, y1), (10.9, y0)); ln(ax, (6.2, y1), (6.2, 3.2)); ln(ax, (6.2, 1.4), (6.2, y0)); box(ax, 5.55, 1.4, 1.3, 1.8, 'Load'); ax.annotate('', (6.2, 3.5), (6.2, 4.1), arrowprops=dict(arrowstyle='-|>', color=RED, lw=2, mutation_scale=20), zorder=6); tx(ax, 6.45, 3.9, '$i_o$', RED, ha='left'); tx(ax, 5.2, 3.3, '+', BLUE); tx(ax, 5.2, 2.3, '$v_o$', BLUE); tx(ax, 5.2, 1.3, '\u2212', BLUE); return f
@fig('EE463/A11_cyclo_1ph_waves')
def cc1w():
    f, (a, b) = waves(2, w=11.5, ratios=[1, 1.15], h=2.9); N = 3; x = np.linspace(0, 4 * N * np.pi, 12000); X = x[-1]; a.plot(x, np.sin(x), color=BLUE); axis(a, '$v_s$', '$t$', x=(0, X), y=(-1.05, 1.05), color=BLUE)
    al = np.radians([60, 0, 60]); y = x % (2 * N * np.pi); k = (y // np.pi).astype(int); half = k // N; j = k % N; th = y - k * np.pi; s = np.where(half == 0, 1, -1); v = np.where(th >= al[j], np.sin(th), 0) * s; b.plot(x, v, color=INK); b.fill_between(x, np.where(s > 0, v, 0), 0, color=RED, alpha=.2, lw=0); b.fill_between(x, np.where(s < 0, v, 0), 0, color=BLUE, alpha=.2, lw=0)
    A1 = 2 / X * np.trapezoid(v * np.sin(x / N), x); b.plot(x, A1 * np.sin(x / N), color=PURPLE, lw=2.2, ls=(0, (5, 3))); axis(b, '$v_o$', '$t$', x=(0, X), y=(-1.05, 1.05)); p = N * np.pi
    for q in (0, 1, 2, 3): b.text((q + .5) * p, 1.2 if q % 2 == 0 else -1.22, 'P converter on' if q % 2 == 0 else 'N converter on', color=RED if q % 2 == 0 else BLUE, ha='center', va='center', fontsize=16)
    for q in range(1, 5): a.plot([q * p] * 2, [-1.1, 1.1], color=GREY, lw=1.1, ls=(0, (4, 4)), zorder=0); b.plot([q * p] * 2, [-1.1, 1.1], color=GREY, lw=1.1, ls=(0, (4, 4)), zorder=0)
    a.text(X, 1.22, '$f_s$', ha='right', color=BLUE, va='center'); b.text(X * .995, 1.22, '$f_o=f_s/3$', ha='right', va='center', color=PURPLE); return f
@fig('EE463/A11_cyclo_3ph_1ph')
def cc31():
    f, ax = canvas(11.5, 5.8, (-1, 14.4), (-1.3, 6.3)); ys = (4.9, 3.6, 2.3); 
    for k, y in enumerate(ys):
        ln(ax, (0, y), (10.6 + 0 * k, y), color=PHASE[k]); tx(ax, -.35, y, f'${"ABC"[k]}$', PHASE[k])
        for x, up in ((2.2, 1), (8.4, -1)):
            q = x + 1.1 * k; dot(ax, (q, y), color=PHASE[k]); c = RED if up > 0 else BLUE
            ln(ax, (q, y), (q, 1.9), color=PHASE[k], lw=1.8, z=1); valve(ax, (q, 1.9) if up > 0 else (q, .6), (q, .6) if up > 0 else (q, 1.9), z=.26, color=c, side=1 if up > 0 else -1)
    ln(ax, (2.2, .6), (10.6, .6)); dot(ax, (3.3, .6), (4.4, .6), (8.4, .6), (9.5, .6), (6.4, .6)); tx(ax, 3.3, 5.75, 'Positive converter', RED); tx(ax, 9.5, 5.75, 'Negative converter', BLUE)
    ln(ax, (0, -.7), (5.75, -.7)) if 0 else None; ln(ax, (6.4, .6), (6.4, -.6), (12.6, -.6), (12.6, .4)); box(ax, 11.95, 0.4, 1.3, 1.9, 'Load'); ln(ax, (11.6, 2.3), (11.6, 5.95), (13.2, 5.95), (13.2, -1)) if 0 else ln(ax, (12.6, 2.3), (12.6, 3)); ln(ax, (12.2, 3), (13, 3), lw=3); tx(ax, 12.6, 3.4, 'neutral $N$', fs=16); ax.annotate('', (9.2, -.6), (8.4, -.6), arrowprops=dict(arrowstyle='-|>', color=RED, lw=2, mutation_scale=20), zorder=6); tx(ax, 8.8, -1.05, '$i_o$', RED); tx(ax, 13.6, .55, '+', BLUE); tx(ax, 13.6, 1.35, '$v_o$', BLUE); tx(ax, 13.6, 2.15, '\u2212', BLUE); return f

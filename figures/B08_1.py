"""EE362/14: starting of induction motors, numbers and derivations"""
from B08_h import *

@fig('EE362/B08_voltage_dip')
def voltage_dip():
    k = 5; xs = .04 * 400 ** 2 / 250e3; r1, r2, x = R1 / k, R2 / k, X / k; t = [0]; w = [0]; v = [1.]; J, h = 5., .002; TL = 5 * TN
    def bus(n):
        s = max(1 - n, 1e-6); zm = 1j * XM / k; zr = r2 / s + .5j * x; zp = zr * zm / (zr + zm); z = r1 + .5j * x + zp; I = V1 / (z + 1j * xs); Ir = I * zm / (zr + zm); return abs(I * z) / V1, 3 * abs(Ir) ** 2 * r2 / s / WS, abs(I)
    v0, _, i0 = bus(0); print('dip %', 100 * (1 - v0), 'I start', i0, 'S_st', np.sqrt(3) * 400 * abs(V1 / complex(r1 + r2, x)) / 1e3)
    while t[-1] < 4: n = w[-1] / WS; b, T, I = bus(n); w.append(w[-1] + h * (T - TL * n ** 2) / J); t.append(t[-1] + h); v.append(b)
    f, (a, b) = plt.subplots(2, 1, figsize=(7.6, 7.4), gridspec_kw=dict(height_ratios=[1, 1.25], hspace=.08)); a.set_xlim(0, 10); a.set_ylim(1.4, 5.2); a.set_aspect('equal'); a.axis('off')
    src(a, .7, 3.4, .45); wire(a, (1.15, 3.4), (1.6, 3.4)); lc(a, (1.6, 3.4), (4.4, 3.4), PURPLE); tx(a, 3, 4.15, '$X_s$', PURPLE); tx(a, 3, 2.75, 'transformer', PURPLE, fontsize=14); wire(a, (4.4, 3.4), (5.2, 3.4)); wire(a, (5.2, 1.9), (5.2, 4.6), lw=5); tx(a, 5.2, 4.95, 'busbar', fontsize=15)
    wire(a, (5.2, 3.9), (7.1, 3.9)); src(a, 7.65, 3.9, .55, 'M'); tx(a, 6.2, 4.3, '$I_{st}$', RED); tx(a, 8.4, 3.9, 'large motor', ha='left', fontsize=15); wire(a, (5.2, 2.5), (7.2, 2.5)); a.add_patch(Circle((7.55, 2.5), .35, fc='#ffe9a8', ec=INK, lw=2)); a.plot([7.3, 7.8], [2.25, 2.75], color=INK, lw=1.6); a.plot([7.3, 7.8], [2.75, 2.25], color=INK, lw=1.6); tx(a, 8.4, 2.5, 'neighbours', ha='left', fontsize=15)
    b.plot([-.5, 0, 0], [100, 100, 100 * v0], color=BLUE); b.plot(t[1:], 100 * np.array(v[1:]), color=BLUE); style(b, 'Time (s)', 'Busbar voltage (%)', BLUE); b.set_xlim(-.5, 2.5); b.set_ylim(88, 101.5); note(b, 'motor switched on', (0, 100 * v0), (.75, 90.2)); note(b, 'run-up finished', (t[np.argmax(np.array(w) > .96 * WS)], 98.2), (2.0, 95.5)); return f

@fig('EE362/B08_autotransformer')
def autotransformer():
    f, ax = canvas(7.6, 6, (-.6, 10), (-.2, 7.6))
    ax.plot(0, 6.4, 'o', mfc='white', mec=INK, ms=9, mew=2); wire(ax, (.1, 6.4), (3, 6.4), (3, 6)); lc(ax, (3, .8), (3, 6), BLUE, 9, .26, w=4.6); wire(ax, (3, .8), (3, .3), (.1, .3)); ax.plot(0, .3, 'o', mfc='white', mec=INK, ms=9, mew=2); wire(ax, (3, .3), (8.2, .3))
    y = 4.0; wire(ax, (3.1, y), (5.5, y), head=False); wire(ax, (3.6, y), (3.05, y), head=True, lw=1.8); wire(ax, (5.5, y), (8.2, y), (8.2, 3.5)); lc(ax, (8.2, 1.1), (8.2, 3.5), INK, 5); wire(ax, (8.2, 1.1), (8.2, .3)); tx(ax, 9.25, 2.4, 'motor\n$Z$ at $s=1$', ha='center')
    vec(ax, (.8, 6.75), (2.2, 6.75), '$I_{line}=a\\,I_{motor}$', RED, at=.5, off=(24, 16)); vec(ax, (5.3, 4.35), (6.9, 4.35), '$I_{motor}=aV/Z$', RED, at=.5, off=(14, 18)); tx(ax, .1, 3.3, '$V$', BLUE); tx(ax, 5.6, 2.2, '$aV$', BLUE); wire(ax, (.45, 3.3), (.45, 6.1), color=BLUE, lw=1.4, head=True); wire(ax, (.45, 3.3), (.45, .6), color=BLUE, lw=1.4, head=True); wire(ax, (5.1, 2.2), (5.1, 3.85), color=BLUE, lw=1.4, head=True); wire(ax, (5.1, 2.2), (5.1, .5), color=BLUE, lw=1.4, head=True); return f

@fig('EE362/B08_star_delta_currents')
def star_delta_currents():
    f, (a, b) = plt.subplots(1, 2, figsize=(8.6, 5.2)); C = PHASE
    for ax in (a, b): ax.set_xlim(-3.4, 2.9); ax.set_ylim(-3.6, 4.2); ax.set_aspect('equal'); ax.axis('off')
    P = [np.array((np.cos(np.radians(q)), np.sin(np.radians(q)))) * 2.0 for q in (90, 210, 330)]
    for k in range(3): lc(a, (0, 0), P[k], C[k], w=1.5); lc(b, P[(k + 1) % 3], P[k], C[k], w=1.9)
    a.plot(0, 0, 'o', color=INK, ms=8)
    for ax, i, u, z in ((a, '$V_{ll}/(\\sqrt{3}\\,Z)$', '$V_{ll}/\\sqrt{3}$', (1.0, 1.05)), (b, '$\\sqrt{3}\\cdot V_{ll}/Z$', '$V_{ll}$', (2.0, .9))):
        wire(ax, (-3.2, 2.9), (0, 2.9), P[0], color=C[0]); wire(ax, (-3.2, P[1][1]), P[1], color=C[1]); wire(ax, (-3.2, -2.1), (P[2][0], -2.1), P[2], color=C[2]); [ax.plot(-3.2, y, 'o', mfc='white', mec=c, ms=8, mew=2) for y, c in zip((2.9, P[1][1], -2.1), C)]
        vec(ax, (-2.6, 3.2), (-1.3, 3.2), i, RED, at=.5, off=(36, 16), lw=2); tx(ax, *z, u, BLUE)
    a.set_title('Start: star', fontweight='bold', pad=14); b.set_title('Run: delta', fontweight='bold', pad=14); tx(a, 0, -3, 'line current = winding current', fontsize=15); tx(b, 0, -3, r'line current = $\sqrt{3}$ $\times$ winding current', fontsize=15); return f

def dq(t_end, mode, t1=None, gap=.05, J=.35, load=.4, h=2e-5):
    """dynamic model (space vectors, stator frame) of the example motor, per winding of the equivalent star; mode 'dol' or 'yd'.
    In delta the voltage of a winding leads the star voltage by 30 degrees; line currents in A"""
    w0 = 100 * np.pi; Ls = Lr = (XM + X / 2) / w0; Lm = XM / w0; D = Ls * Lr - Lm ** 2; N = int(t_end / h); ps = pr = 0j; w = 0.; out = np.zeros((N, 4)); Vm = V1 * np.sqrt(2); opened = False
    for k in range(N):
        t = k * h; star = mode == 'yd' and t < t1; off = mode == 'yd' and t1 <= t < t1 + gap; e = np.exp(1j * (w0 * t))
        # the winding impedance of the delta motor is 3 Z: all quantities below are those of the equivalent star of the delta connection
        if off:
            if not opened: opened = True
            ir = pr / Lr; i = 0j; ps = Lm * ir
        else: i = (Lr * ps - Lm * pr) / D; ir = (Ls * pr - Lm * ps) / D
        T = 1.5 * 2 * (np.conj(ps) * i).imag; v = 0 if off else Vm * e * (1 if not star else np.exp(-1j * np.pi / 6) / np.sqrt(3))
        line = (i * (np.exp(1j * np.pi / 6) / np.sqrt(3) if star else 1)).real; out[k] = t, w / WS, T, line
        if not off: ps += h * (v - R1 * i)
        pr += h * (-R2 * ir + 1j * 2 * w * pr); w = max(0, w + h * (T - load * TN * (w / WS) ** 2) / J)
    return out

@fig('EE362/B08_switchover')
def switchover():
    f, axs = plt.subplots(2, 1, figsize=(8.2, 7.2), sharex=True, sharey=True, gridspec_kw=dict(hspace=.3)); n, IN = rated(); IN *= np.sqrt(2)
    for a, t1, s in zip(axs, (.8, 2.0), ('Too early', 'Late enough')):
        o = dq(2.6, 'yd', t1); k = np.searchsorted(o[:, 0], t1); print(s, 'speed', o[k, 1], 'peak star', np.abs(o[:k, 3]).max() / IN, 'peak after', np.abs(o[k:, 3]).max() / IN)
        a.plot(o[::12, 0], o[::12, 3] / IN, color=RED, lw=.9); style(a, '', '$i_{line}$ / rated peak', RED); a.set_ylim(-11, 11); a.set_xlim(0, 2.6); b = a.twinx(); b.plot(o[::50, 0], 100 * o[::50, 1], color=GREEN); b.set_ylim(-110, 110); b.set_yticks([0, 50, 100]); b.spines[['top', 'left']].set_visible(False); b.set_title(f'{s}: switched at {100 * o[k, 1]:.0f} % speed', fontsize=FS, loc='left'); b.set_ylabel('Speed (%)', color=GREEN, y=.75)
    axs[1].set_xlabel('Time (s)'); o = dq(.3, 'dol'); print('dol peak', np.abs(o[:, 3]).max() / IN); return f

@fig('EE362/B08_soft_waves')
def soft_waves():
    ph = np.arctan2(X, R1 + R2); print('phi', np.degrees(ph)); th = np.linspace(0, 4 * np.pi, 8000); f, axs = plt.subplots(3, 1, figsize=(7.8, 7.4), sharex=True, gridspec_kw=dict(hspace=.35))
    for a, al in zip(axs, (130, 105, 73)):
        al = np.radians(max(al, np.degrees(ph))); q = th % np.pi; sg = np.where((th // np.pi) % 2 == 0, 1, -1); i = lambda x: np.sin(x - ph) - np.sin(al - ph) * np.exp(-(x - al) / np.tan(ph)); cur = np.zeros_like(th); on = np.zeros_like(th, bool)
        for k in range(-1, 5):
            x = th - k * np.pi; y = i(np.clip(x, al, 2 * al + 4)); b = al + np.argmax((np.linspace(al + .02, al + np.pi + .01, 4000)[:, None] > 0).ravel() * (i(np.linspace(al + .02, al + np.pi + .01, 4000)) < 0)) * (np.pi - .01) / 3999 + .02
            m = (x >= al) & (x < min(b, al + np.pi)); on |= m; cur[m] = (-1) ** k * y[m]
        v = np.sin(th); a.spines[:].set_visible(False); a.set_xticks([]); a.set_yticks([]); a.plot(th, v, color=LIGHT, lw=1.6); u = np.where(on, v, 0); a.plot(th, u, color=BLUE); a.fill_between(th, 0, u, color=BLUE, alpha=.13, lw=0); a.plot(th, cur * .9, color=RED); axis(a, '', '$\\omega t$', x=(0, 4 * np.pi), y=(-1, 1)); r = np.sqrt(np.mean(u[th < 2 * np.pi] ** 2) * 2); ri = np.sqrt(np.mean(cur[(th > 2 * np.pi)] ** 2) * 2); print(np.degrees(al), r, ri)
        a.set_title(f'firing at {np.degrees(al):.0f}°:  $V_{{rms}}$ = {100 * r:.0f} %,  current {100 * ri:.0f} %', fontsize=FS, loc='left')
    axs[0].text(4.0, .35, '$v$', color=BLUE); axs[0].text(8.65, -.45, '$i$', color=RED); return f

@fig('EE362/B08_start_r2')
def start_r2():
    n, IN = rated(); r = np.linspace(.4, 9, 400); T, I = np.array([ss(0, r2=R2 * q) for q in r]).T; f, ax = plot(7.6, 6.2, "Rotor resistance  $r'_2$ / natural value", ''); ax.plot(r, T / TN, color=BLUE); ax.plot(r, I / IN, color=RED); k = np.argmax(T); print('max', r[k], T[k] / TN)
    for q in (1, 4): t, i = ss(0, r2=R2 * q); print(q, t, t / TN, i, i / IN); ax.plot([q, q], [t / TN, i / IN], 'o', color=INK, ms=8, zorder=5); ax.plot([q, q], [0, i / IN], color=GREY, lw=1.2, ls=DASH)
    ax.set_xlim(0, 9); ax.set_ylim(0, 6); ax.text(5.6, 4.0, '$I_{st}$ / rated', color=RED); ax.text(5.6, 3.0, '$T_{st}$ / rated', color=BLUE); return f

@fig('EE362/B08_rotor_heat')
def rotor_heat():
    n = np.linspace(0, 1, 400); f, ax = plot(7.6, 6, 'Speed $\\omega/\\omega_s$', 'Air-gap power $P_{ag}=T\\omega_s$'); P = ss(n)[0] / TN; ax.plot(n, P, color=INK); ax.fill_between(n, 0, P * n, color=GREEN, alpha=.25, lw=0); ax.fill_between(n, P * n, P, color=ORANGE, alpha=.35, lw=0); ax.plot(n, P * n, color=GREEN, lw=1.8); ax.set_xlim(0, 1.02); ax.set_ylim(0, P.max() * 1.12); ax.set_yticks([]); tx(ax, .7, .75, 'accelerates $J$\n$(1-s)\\,P_{ag}$', GREEN); tx(ax, .3, .78 if False else .73, 'heats the rotor\n$s\\,P_{ag}$', '#a85a00'); return f

@fig('EE362/B08_bar_skin')
def bar_skin():
    h = 30e-3; rho = 2.1e-8; mu = 4e-7 * np.pi; y = np.linspace(0, h, 300); f, axs = plt.subplots(1, 2, figsize=(7.8, 6.4), gridspec_kw=dict(wspace=.1)); from matplotlib.colors import LinearSegmentedColormap as C; cm = C.from_list('c', ['#fdf3e6', ORANGE, '#8a2c00'])
    for a, fr, s in zip(axs, (50, 1.5), ('Start: 50 Hz', 'Running: 1.5 Hz')):
        g = (1 + 1j) * np.sqrt(np.pi * fr * mu / rho); Jd = np.abs(g * h * np.cosh(g * y) / np.sinh(g * h)); a.set_xlim(-1.9, 3.6); a.set_ylim(-6, 39); a.axis('off'); a.add_patch(Polygon([(-1.9, -5), (-1.9, 34), (-.35, 34), (-.35, 31), (-.7, 30), (-.7, -.4), (.7, -.4), (.7, 30), (.35, 31), (.35, 34), (3.6, 34), (3.6, -5)], fc=STEEL, ec='none')); a.plot([-1.9, -.35, -.35, -.7, -.7, .7, .7, .35, .35, 3.6], [34, 34, 31, 30, -.4, -.4, 30, 31, 34, 34], color=INK, lw=1.6)
        a.imshow(Jd[:, None], extent=(-.62, .62, 0, 30), origin='lower', aspect='auto', cmap=cm, vmin=0, vmax=3.6, zorder=3); a.add_patch(Rectangle((-.62, 0), 1.24, 30, fc='none', ec=INK, lw=1.8, zorder=4)); a.plot(.95 + Jd * .62, y * 1e3, color=RED, zorder=5); a.plot([.95, .95], [0, 30], color=INK, lw=1.3); a.plot([.95 + .62] * 2, [0, 30], color=GREY, lw=1.2, ls=DASH); a.set_title(s, fontweight='bold', pad=6); a.set_ylim(-6, 39); tx(a, 2.3, 4, '$J(y)$', RED); tx(a, .95 + .62, -2.3, 'mean', GREY, fontsize=14); tx(a, -1.25, 36.3, 'air gap', fontsize=14); print(fr, Jd[0], Jd[-1])
    return f

@fig('EE362/B08_bar_kr')
def bar_kr():
    h = 30e-3; rho = 2.1e-8; mu = 4e-7 * np.pi; fr = np.linspace(.01, 50, 600); xi = h * np.sqrt(np.pi * fr * mu / rho); kr = xi * (np.sinh(2 * xi) + np.sin(2 * xi)) / (np.cosh(2 * xi) - np.cos(2 * xi)); f, ax = plot(7.4, 5.8, 'Rotor frequency $s f_s$ (Hz)', 'Bar resistance $R_{ac}/R_{dc}$'); ax.plot(fr, kr, color=BLUE); ax.set_xlim(0, 53); ax.set_ylim(0, 3.6); print('xi50', xi[-1], 'delta', 1e3 * h / xi[-1], 'kr', kr[-1], np.interp(1.5, fr, kr)); ax.plot([50, 1.5], [kr[-1], np.interp(1.5, fr, kr)], 'o', color=INK, ms=9, zorder=5); note(ax, f'start: {kr[-1]:.1f}', (50, kr[-1]), (42, 3.4)); note(ax, 'running: 1.0', (1.5, 1), (11, .55)); return f

@fig('EE362/B08_modes')
def modes():
    f, axs = plt.subplots(1, 3, figsize=(9.6, 5.8), gridspec_kw=dict(wspace=.08)); g = '#dff0e0'
    for a, (t, s, up, sh) in zip(axs, (('Motoring', '$s=0.05$', 1, 1), ('Generating', '$s=-0.05$', -1, -1), ('Braking', '$s=2$', 1, -1))):
        a.set_xlim(0, 6); a.set_ylim(-.4, 10.6); a.axis('off'); a.set_title(t, fontweight='bold', pad=4)
        for y, n in ((9, 'Stator'), (5, 'Rotor'), (1, 'Shaft')): box(a, .5, y - .55, 3.4, 1.1, n, fill=STEEL_TOP)
        q = (2.2, 8.35), (2.2, 5.65); warrow(a, *(q if up > 0 else q[::-1]), w=.8); p = (2.2, 4.35), (2.2, 1.65); warrow(a, *(p if sh > 0 else p[::-1]), w=.8, fc=g, ec=GREEN); hot = '$s$' and (.05 if abs(up * 1 - 1) + abs(sh - 1) != 2 or t == 'Generating' else 2); big = t == 'Braking'; warrow(a, (3.95, 5), (5.6, 5), w=.9 if big else .22, fc='#fde8cf', ec=ORANGE)
        v = {'Motoring': ('100 %', '95 %', '5 %'), 'Generating': ('100 %', '105 %', '5 %'), 'Braking': ('100 %', '100 %', '200 %')}[t]; tx(a, 2.95, 7, v[0], BLUE, ha='left'); tx(a, 2.95, 3, v[1], GREEN, ha='left'); tx(a, 4.75, 6.1 if big else 5.7, v[2], '#a85a00'); tx(a, 2.2, -.15, s)
    return f

@fig('EE362/B08_plug_heat')
def plug_heat():
    f, ax = plot(7.4, 5.8, '', 'Rotor heat / kinetic energy $\\frac{1}{2}J\\omega_s^2$', grid=False); ax.bar([0, 1.4], [1, 1], .62, color=GREEN, alpha=.45); ax.bar([1.4], [2], .62, bottom=[1], color=BLUE, alpha=.45); ax.bar([0], [0], .5); ax.set_xticks([0, 1.4]); ax.set_xticklabels(['Start\n$s$: 1 to 0', 'Plugging\n$s$: 2 to 1']); ax.set_xlim(-.7, 3.3); ax.set_ylim(0, 3.3); ax.set_yticks([0, 1, 2, 3]); ax.patches[0].set_color(BLUE); tx(ax, 1.8, 2, 'from the grid', BLUE, ha='left'); tx(ax, 1.8, .5, 'from the inertia', GREEN, ha='left'); tx(ax, 0, .5, 'from\nthe grid', BLUE); return f

@fig('EE362/B08_stability')
def stability():
    from scipy.optimize import brentq
    n = np.linspace(0, 1, 500); T = ss(n)[0] / TN; TL = 1.35; g = lambda q: float(ss(q)[0]) / TN - TL; k = np.argmax(T); A, B = brentq(g, 0, n[k]), brentq(g, n[k], 1); print('A B', A, B); f, (a, b) = plt.subplots(2, 1, figsize=(7.4, 7.4), gridspec_kw=dict(hspace=.42)); a.plot(n, T, color=BLUE); a.axhline(TL, color=INK, lw=2); style(a, 'Speed $\\omega/\\omega_s$', 'Torque / rated'); a.set_xlim(0, 1.02); a.set_ylim(0, 3.1)
    for q, s, c, dx in ((A, 'A', RED, -.045), (B, 'B', GREEN, .03)): a.plot(q, TL, 'o', color=c, ms=11, zorder=5); tx(a, q + dx, TL + .3, s, c, fontweight='bold')
    tx(a, .1, TL + .18, '$T_{load}$')
    for q0, c in ((A + .01, RED), (A - .01, RED), (B + .025, GREEN), (B - .025, GREEN)):
        w, L_ = q0, [q0]
        for _ in range(3000): w = max(0, w + 1e-3 * g(w) * TN / (.35 * WS)); L_.append(w)
        b.plot(np.arange(3001) * 1e-3, L_, color=c)
    sl = [(g(q + 1e-4) - g(q - 1e-4)) / 2e-4 * TN / WS for q in (A, B)]; print('slopes', sl, 'tau', [.35 / q for q in sl])
    style(b, 'Time (s)', 'Speed $\\omega/\\omega_s$'); b.set_xlim(0, 1.6); b.set_ylim(0, 1.05); tx(b, .1, A + .1, 'A', RED, fontweight='bold'); tx(b, .1, B - .1, 'B', GREEN, fontweight='bold'); return f

from B09_lib import *
from matplotlib.patches import Wedge
import matplotlib.patheffects as pe
pol = lambda r, d: np.array([r * np.cos(np.radians(d)), r * np.sin(np.radians(d))])

@fig('EE462/B09_torque_angle')
def torque_angle():
    f, (a, b) = plt.subplots(2, 1, figsize=(7.8, 7), sharex=True, gridspec_kw=dict(hspace=.2)); d = np.linspace(0, 180, 721); a.plot(d, 100 * np.sin(np.radians(d)), color=GREEN); clean(a); clean(b); a.set_ylabel('Torque at rated\ncurrent (%)'); a.set_ylim(0, 118)
    m = (d > 20) & (d < 160); y = 100 / np.sin(np.radians(d[m])) ** 2; b.plot(d[m], y, color=ORANGE); b.set_ylim(0, 420); b.set_ylabel('Copper loss at\nrated torque (%)'); b.set_xlabel(r'Angle $\delta$ between rotor flux and stator flux'); b.set_xticks(range(0, 181, 30), [f'{q}°' for q in range(0, 181, 30)]); b.set_xlim(0, 180)
    for q in (a, b): q.axvline(90, color=GREY, lw=1.3, ls=DASH); q.plot(90, 100, 'o', color=RED, ms=9)
    b.plot(60, 100 / .75, 'o', color=INK, ms=8); b.plot(30, 400, 'o', color=INK, ms=8); b.annotate('133 %', (60, 133), (6, 10), textcoords='offset points'); b.annotate('400 %', (30, 400), (12, -6), textcoords='offset points'); b.annotate('100 %', (90, 100), (0, -12), textcoords='offset points', ha='center', va='top', color=RED); return f

@fig('EE462/B09_resolver_signals')
def resolver_signals():
    f, ax = plt.subplots(4, 1, figsize=(8.6, 7.6), sharex=True, gridspec_kw=dict(hspace=.3)); th = np.linspace(0, 360, 9000); c = np.sin(np.radians(th * 24)); s, k = np.sin(np.radians(th)), np.cos(np.radians(th))
    for a, y, e, col, n in zip(ax, (c, s * c, k * c), (None, s, k), (GREY, RED, BLUE), ('rotor:\nexcitation', r'stator 1:' + '\n' + r'$\sin\theta$', r'stator 2:' + '\n' + r'$\cos\theta$')):
        a.plot(th, y, color=col, lw=1.3)
        if e is not None: a.plot(th, e, color=INK, lw=2, ls=DASH)
        a.set_ylabel(n, rotation=0, ha='right', va='center', color=col if col != GREY else INK, labelpad=12); a.set_yticks([]); a.set_ylim(-1.15, 1.15)
    ax[3].plot(th, th, color=GREEN); ax[3].set_yticks([0, 180, 360], ['0', '180°', '360°']); ax[3].set_ylabel('decoded', rotation=0, ha='right', va='center', color=GREEN, labelpad=14); ax[3].set_ylim(0, 370)
    for a in ax: clean(a, 0); a.set_xlim(0, 360)
    ax[3].set_xticks(range(0, 361, 90), [f'{q}°' for q in range(0, 361, 90)]); ax[3].set_xlabel(r'Rotor angle $\theta$'); return f

@fig('EE462/B09_encoder_signals')
def encoder_signals():
    f, ax = plt.subplots(4, 1, figsize=(8.6, 6.8), sharex=True, gridspec_kw=dict(hspace=.25, height_ratios=[1, 1, 1, 1.5])); t = np.linspace(0, 10, 8000); x = np.where(t < 5, t, 10 - t); q = x + .06; A = (q % 1) < .5; B = ((q - .25) % 1) < .5; Z = (q > 2.0) & (q < 2.25); n = np.floor(4 * q)
    for a, y, c, s in zip(ax, (A, B, Z, n), (RED, BLUE, GREEN, INK), ('A', 'B', 'Z', 'count')):
        bare(a); a.plot(t, y, color=c, lw=2.3); a.text(-.25, np.max(y) / 2, s, color=c, ha='right', va='center', fontsize=20); a.set_xlim(-.1, 10.1); a.axvline(5, color=GREY, lw=1.3, ls=DASH)
    ax[0].set_title('A leads B: forward' + ' ' * 22 + 'B leads A: backward', fontsize=18, pad=12); e = .25 - .06; ax[1].annotate('', (1.0 + e, 1.28), (1.0 - .06, 1.28), arrowprops=dict(arrowstyle='<|-|>', color=PURPLE, lw=1.3, mutation_scale=11, shrinkA=0, shrinkB=0), annotation_clip=False); ax[1].text(1.3, 1.28, '¼ period', color=PURPLE, va='center', fontsize=15); ax[3].text(1.3, 13, '4 counts per slot', ha='center'); ax[3].annotate('', (10, -3), (7.6, -3), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.4), annotation_clip=False); ax[3].text(7.4, -3, 'time', ha='right', va='center'); return f

@fig('EE462/B09_hall_plate')
def hall_plate():
    f, ax = canvas(8, 6.2, (-2.6, 10.2), (-2.4, 7.4)); D = (2.4, 1.7); solid(ax, [(0, 0), (6, 0), (6, .7), (0, .7)], depth=D, fc='#c9d6ea', top='#dfe8f5', side='#a9bbd6')
    for u in (.18, .5, .82): x, y = .9 + 4.3 * u + D[0] / 2, .7 + D[1] / 2; vec(ax, (x, 5.6), (x, y + .08), '', GREEN, lw=2.6)
    ax.text(.9 + 4.3 * .5 + D[0] / 2, 6.1, '$B$', color=GREEN, fontsize=22, ha='center')
    vec(ax, (-2.2, .35 + D[1] / 2), (.0 + 1.1, .35 + D[1] / 2), '', RED, lw=3); ax.text(-1.7, .75 + D[1] / 2, '$I$', color=RED, fontsize=22); wire(ax, (7.25, .35 + D[1] / 2), (9.7, .35 + D[1] / 2), color=RED, lw=3)
    m = (3, 0.35); n = (3 + D[0], .7 + D[1]); wire(ax, m, (3, -1.7), color=BLUE, lw=2.2); wire(ax, n, (n[0], n[1] + .5), (9.3, n[1] + .5), (9.3, -1.7), color=BLUE, lw=2.2); [ax.add_patch(Circle(p, .13, fc=BLUE, ec='none', zorder=8)) for p in (m, n)]
    for p in ((3, -1.7), (9.3, -1.7)): ax.add_patch(Circle(p, .14, fc='white', ec=BLUE, lw=2, zorder=8))
    dim(ax, 3.35, 8.95, -1.7, '$V_H$', color=BLUE, above=False); ax.annotate('', (-.35, 0), (-.35, .7), arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=1.2, mutation_scale=11, shrinkA=0, shrinkB=0)); ax.text(-.65, .3, '$t$', ha='right', va='center'); return f
@fig('EE462/B09_hall_switch')
def hall_switch():
    f, (a, b) = plt.subplots(2, 1, figsize=(8, 6), sharex=True, gridspec_kw=dict(height_ratios=[1.5, 1], hspace=.2)); th = np.linspace(0, 720, 4000); y = 60 * np.sin(np.radians(th)); o = np.zeros_like(y); st = 0
    for k, v in enumerate(y): st = 1 if v > 12 else 0 if v < -12 else st; o[k] = st
    a.plot(th, y, color=GREEN); [a.axhline(q, color=GREY, lw=1.4, ls=DASH) for q in (-12, 12)]; a.axhline(0, color=INK, lw=1); a.set_ylabel('$B$ at the sensor (mT)', color=GREEN); a.text(700, 15, 'on', color=GREY, ha='right', va='bottom'); a.text(556, -16, 'off', color=GREY, ha='right', va='top') ; a.text(90, 30, 'N', fontsize=22, ha='center', fontweight='bold', color=RED); a.text(270, -34, 'S', fontsize=22, ha='center', fontweight='bold', color=BLUE); b.plot(th, o, color=BLUE); b.set_yticks([0, 1]); b.set_ylabel('Output', color=BLUE); clean(a); clean(b); b.set_xlim(0, 720); b.set_xticks(range(0, 721, 180)); b.set_xlabel('Electrical rotor angle (°)'); print('hall switch delay deg', np.degrees(np.arcsin(12 / 60))); return f

trap = lambda q: np.interp(np.mod(q, 360), [0, 30, 150, 210, 330, 360], [0, 1, 1, -1, -1, 0])
blk = lambda q: np.where((np.mod(q, 360) > 30) & (np.mod(q, 360) < 150), 1., np.where((np.mod(q, 360) > 210) & (np.mod(q, 360) < 330), -1., 0))
def _torque_fig(e, i, tot, circle):
    f = plt.figure(figsize=(8.8, 7.4)); ax = f.add_axes([.22, .5, .56, .5]); ax.set_aspect('equal'); ax.axis('off'); ax.set_xlim(-1.75, 1.75); ax.set_ylim(-1.35, 1.35)
    if circle: ax.add_patch(Circle((0, 0), 1, fc='none', ec=RED, lw=2.6)); q = 40; ax.add_patch(Arc((0, 0), 2.5, 2.5, theta1=50, theta2=95, color=INK, lw=1.8)); tip(ax, pol(1.25, 97), (-1, -.12), INK, .13)
    else:
        q = 30
        for k in range(6): p = pol(1, 30 + 60 * k); vec(ax, (0, 0), p, '', RED if not k else '#e9a3b0', lw=2.6); ax.text(*pol(1.17, 30 + 60 * k), str(k + 1), color=RED, ha='center', va='center')
        ax.add_patch(Arc((0, 0), 1.4, 1.4, theta1=34, theta2=80, color=INK, lw=1.8)); tip(ax, pol(.7, 83), (-1, .02), INK, .13); ax.text(*pol(.93, 60), '60°', ha='center', va='center')
    if circle: vec(ax, (0, 0), pol(.97, q), r'$\phi_s$', RED, .55, (-6, 14))
    ax.text(-1.72, 1.12, 'stator flux', color=RED, fontsize=18)
    b = f.add_axes([.1, .09, .87, .37]); th = np.linspace(0, 360, 7201); s = 0
    for k in range(3): p = e(th - 120 * k) * i(th - 120 * k); s = s + p; b.plot(th, p, color=PHASE[k], lw=1.9)
    s = tot(th, s); b.plot(th, s, color=GREEN, lw=3); clean(b); b.set_xlim(0, 360); b.set_xticks(range(0, 361, 60)); b.set_xlabel('Electrical angle (°)'); b.set_yticks([0]); b.set_ylim(-.05, 1.25 * s.max()); b.text(4, s.max() * 1.08, 'torque', color=GREEN, va='bottom', fontsize=18); b.text(356, 1.2, r'$e_a i_a,\;e_b i_b,\;e_c i_c$', color=GREY, ha='right', va='center', fontsize=18, bbox=dict(fc='white', ec='none', pad=2, alpha=.8)); return f
@fig('EE462/B09_pmsm_torque')
def pmsm_torque(): return _torque_fig(lambda q: np.sin(np.radians(q)), lambda q: np.sin(np.radians(q)), lambda t, s: s, True)
def commutation(Vd=48., E=18., L=1e-4, I=20.):
    """120 degree blocks, phase A hands over to B while C returns; R neglected. Returns the times, currents and the torque (1 = steady)"""
    tf = 3 * L * I / (Vd + 2 * E); ib = 2 * (Vd - E) / 3 / L * tf; tr = (I - ib) * 2 * L / (Vd - 2 * E); T_ = np.array([-120e-6, 0, tf, tf + tr, 380e-6]); ia = np.array([I, I, 0, 0, 0]); b = np.array([0, 0, ib, I, I]); c = -(ia + b); return T_, ia, b, c, -c / I, tf, tr
@fig('EE462/B09_bldc_torque')
def bldc_torque():
    T_, *_, tq, tf, tr = commutation()
    def tot(th, s): x = np.mod(th - 30, 60) / 60 * 1000e-6; return 2 * np.interp(x, T_, tq)
    return _torque_fig(trap, blk, tot, False)
@fig('EE462/B09_bldc_commutation')
def bldc_commutation():
    T_, a, b, c, tq, tf, tr = commutation(); print('commutation tf us', tf * 1e6, 'tr', tr * 1e6, 'dip', tq[2]); u = T_ * 1e6; f, (p, q) = plt.subplots(2, 1, figsize=(8, 7), sharex=True, gridspec_kw=dict(height_ratios=[1.7, 1], hspace=.16))
    for y, n, k, x, yy in ((a, '$i_a$', 0, -60, 16), (b, '$i_b$', 1, 260, 16), (c, '$i_c$', 2, 260, -17)): p.plot(u, y, color=PHASE[k]); p.text(x, yy, n, color=PHASE[k], ha='center', va='center', fontsize=21)
    p.set_ylabel('Current (A)'); p.set_ylim(-25, 25); p.axhline(0, color=INK, lw=1); q.plot(u, 100 * tq, color=GREEN); q.set_ylim(0, 118); q.set_ylabel('Torque (%)', color=GREEN); q.set_xlabel('Time (µs)'); clean(p); clean(q); q.set_xlim(-120, 380)
    for z in (p, q): z.axvspan(0, tf * 1e6, color=GREY, alpha=.15, lw=0)
    lead(q, f'{100 * tq[2]:.0f} %', (tf * 1e6, 100 * tq[2]), (150, 42), GREEN); p.text(tf * 5e5, 22, '$t_f$', ha='center', va='center'); return f

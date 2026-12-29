"""Package B07, part 3: reactive power, V-curves, limits (EE362/07)"""
from kit import *
def P(r, deg): return np.array([r * np.cos(np.radians(deg)), r * np.sin(np.radians(deg))])
def dash(ax, *p, color=GREY, lw=1.4): ax.plot(*zip(*p), color=color, lw=lw, ls=(0, (5, 4)), zorder=1)
def xy(z, s=1): return np.array([z.real * s, z.imag * s])
def rk(fun, x0, t):
    x = np.zeros((len(t), len(x0))); x[0] = x0; h = t[1] - t[0]
    for k in range(len(t) - 1): a = fun(x[k]); b = fun(x[k] + h / 2 * a); c = fun(x[k] + h / 2 * b); d = fun(x[k] + h * c); x[k + 1] = x[k] + h / 6 * (a + 2 * b + 2 * c + d)
    return x
def span(ax, x0, x1, y, text, color, dy=-.55): ax.annotate('', (x1, y), (x0, y), arrowprops=dict(arrowstyle='<|-|>', color=color, lw=1.5, mutation_scale=12, shrinkA=0, shrinkB=0)); ax.text((x0 + x1) / 2, y + dy, text, color=color, ha='center', va='center', fontsize=18)

@fig('EE362/B07_q_projection')
def q_projection():
    th = 40; XI = .6; S = 9; v = np.array([S, 0]); e = v + P(XI * S, 90 - th); k = np.array([e[0], 0]); f, ax = canvas(9, 5.8, (-.4, 13.6), (-4.4, 5)); vec(ax, (0, 0), v, color=BLUE); vec(ax, (0, 0), e, color=BLUE); vec(ax, v, e, color=PURPLE); vec(ax, (0, 0), P(3.2, -th), color=RED); dash(ax, k, e); ax.plot(*zip(v, k), color=ORANGE, lw=4.5)
    dash(ax, v, v + (0, 1.9)); angle(ax, v, 1.3, 90 - th, 90); ax.text(v[0] + .62, 1.75, r'$\theta$', ha='center', va='center'); angle(ax, (0, 0), 1.4, -th, 0, r'$\theta$', rl=1.9); angle(ax, (0, 0), 3, 0, np.degrees(np.arctan2(e[1], e[0])), r'$\delta$', rl=3.5); ax.plot([k[0] - .35, k[0] - .35, k[0]], [0, .35, .35], color=INK, lw=1.3)
    ax.text(5.4, .45, '$V_t$', color=BLUE, ha='center', va='center', fontsize=20); ax.text(*(e * .55 + (-.2, .6)), '$E_f$', color=BLUE, ha='center', va='center', fontsize=20); q = (v + e) / 2; ax.text(q[0] - .1, q[1] + .6, '$X_sI_a$', color=PURPLE, ha='right', va='center', fontsize=19); q = P(3.2, -th); ax.text(q[0] + .5, q[1], '$I_a$', color=RED, ha='center', va='center', fontsize=20)
    span(ax, v[0], k[0], -.75, r'$X_sI_a\sin\theta$', ORANGE, -.7); span(ax, 0, k[0], -3.1, r'$E_f\cos\delta$', BLUE); dash(ax, k, (k[0], -3.3)); dash(ax, (0, 0), (0, -3.3)); return f

@fig('EE362/B07_pq_delta')
def pq_delta():
    f, ax = plot(8.4, 5.6, r'Load angle $\delta$ (degrees)', '$P$ and $Q$ (pu)'); x = np.linspace(0, 90, 300); r = np.radians(x); E = 1.5; Q = E * np.cos(r) - 1; ax.plot(x, E * np.sin(r), color=ORANGE); ax.plot(x, Q, color=PURPLE); ax.axhline(0, color=INK, lw=1.3); d = np.degrees(np.arccos(1 / E)); print('unity at', d); ax.plot([d], [0], 'o', color=PURPLE, ms=8, zorder=5); shade(ax, x, Q, color=PURPLE, alpha=.14)
    ax.text(60, 1.38, '$P$', color=ORANGE, fontsize=21, ha='right'); ax.text(22, .13, '$Q$ supplied', color=PURPLE, fontsize=18, va='center'); ax.text(77, -.22, '$Q$\nabsorbed', color=PURPLE, fontsize=18, ha='center', va='center'); ax.annotate('unity power factor\n$%.0f^\\circ$' % d, (d, 0), (32, -.62), ha='center', va='center', arrowprops=dict(arrowstyle='-', color=INK, lw=1.1)); ax.set_xticks(range(0, 91, 15)); ax.set_xlim(0, 90); ax.set_ylim(-1.05, 1.6); return f

def pq(sign):
    f, axs = plt.subplots(1, 2, figsize=(13, 6.6), gridspec_kw=dict(wspace=.06)); d = 30 * sign
    for ax, E0, n in zip(axs, (1.5, .8), ('Over-excited', 'Under-excited')):
        E = E0 * np.exp(1j * np.radians(d)); I = sign * (E - 1) / 1j; Q = E0 * np.cos(np.radians(d)) - 1; print(n, sign, 'P', E0 * np.sin(np.radians(d)), 'Q', Q, 'pf angle', np.degrees(np.angle(I)))
        ax.set_aspect('equal'); ax.axis('off'); vec(ax, (0, 0), (1, 0), color=BLUE); vec(ax, (0, 0), xy(E), color=BLUE); vec(ax, *((1, 0), xy(E))[::sign], color=PURPLE, lw=2.2); vec(ax, (0, 0), xy(.62 * I), color=RED); dash(ax, xy(E), (E.real, 0)); dash(ax, (1, 0), (max(1, E.real), 0))
        ax.text(.52, .055 * -sign, '$V_t$', color=BLUE, ha='center', va='center', fontsize=20); m = xy(E); ax.text(m[0] + .04, m[1] + .07 * sign, '$E_f$', color=BLUE, ha='center', va='center', fontsize=20); m = xy(.62 * I); ax.text(m[0] + (.06 if m[0] > 0 else -.06), m[1], '$I_a$', color=RED, ha='center', va='center', fontsize=20); m = (1 + E) / 2; ax.text(m.real + .05, m.imag + (.0 if E0 > 1 else .02 * sign), '$jX_sI_a$', color=PURPLE, ha='left', va='center', fontsize=18)
        ax.text(.65, 1.02 if sign > 0 else .42, n, ha='center', fontsize=22, fontweight='bold'); y = -.62 if sign > 0 else -1.22
        for x, t in ((.12, 'Machine'), (1.18, 'Grid')): box(ax, x - .23, y - .19, .46, .38, t)
        for yy, s, c, t in ((y + .1, sign, ORANGE, '$P$'), (y - .1, np.sign(Q), PURPLE, '$Q$')): a, b = (.4, .9)[::int(s)]; ax.annotate('', (b, yy), (a, yy), arrowprops=dict(arrowstyle='-|>', color=c, lw=2.6, mutation_scale=20)); ax.text(.65, yy + (.075 if yy > y else -.09), t, color=c, ha='center', va='center', fontsize=20)
        ax.set_xlim(-.15, 1.55); ax.set_ylim(*((-.88, 1.12) if sign > 0 else (-1.48, .52)))
    return f
@fig('EE362/B07_pq_generator')
def pq_g(): return pq(1)
@fig('EE362/B07_pq_motor')
def pq_m(): return pq(-1)

@fig('EE362/B07_external')
def external():
    f, ax = plot(8.6, 5.8, 'Load current $X_sI_a/E_f$', '$V_t/E_f$')
    for pf, s, c, n, x in ((0, 1, '#6c8cc4', '0 lead', None), (.8, 1, BLUE, '0.8 leading', .28), (1, 0, ORANGE, 'unity', .55), (.8, -1, RED, '0.8 lagging', .5), (0, -1, '#e07585', '0 lagging', .3)):
        if n == '0 lead': continue
        q = np.sqrt(1 - pf ** 2) * -s; i = np.linspace(0, 1 if s <= 0 else 1 / pf - 1e-9, 500); V = np.sqrt(np.maximum(0, 1 - (i * pf) ** 2)) - i * q; m = V >= 0; ax.plot(i[m], V[m], color=c)
        y = np.interp(x, i, V); ax.text(x + (.02 if n != 'unity' else .02), y + (.1 if s > 0 else .03 if s == 0 else 0), n, color=c, ha='left', va='bottom') if n != '0 lagging' else ax.text(x - .03, y - .03, n, color=c, ha='right', va='top')
        if n == '0.8 leading': k = np.argmax(V); print('max', i[k], V[k]); i = np.linspace(1, 1.25, 300); ax.plot(i, .6 * i - np.sqrt(np.maximum(0, 1 - .64 * i * i)), color=c)
    ax.set_xlim(0, 1.3); ax.set_ylim(0, 1.75); ax.plot([1], [0], 'o', color=INK, ms=9, clip_on=False, zorder=6); ax.text(1.02, .06, 'short circuit', va='bottom'); return f

@fig('EE362/B07_min_excitation')
def min_excitation():
    h = .6; f, ax = plt.subplots(figsize=(9, 5.4)); ax.set_aspect('equal'); ax.axis('off'); dash(ax, (-.35, h), (1.85, h), color=BLUE); ax.add_patch(Rectangle((-.35, 0), .35, h, fc=GREY, alpha=.15, lw=0)); vec(ax, (0, 0), (1, 0), color=BLUE); ax.text(.8, -.08, '$V_t$', color=BLUE, ha='center', va='center', fontsize=20)
    for x, c, n in ((1.6, '#a9bddd', ''), (1, '#6c8cc4', ''), (.45, BLUE, '')): vec(ax, (0, 0), (x, h), color=c)
    vec(ax, (0, 0), (0, h), color=RED, lw=3.2); ax.text(-.02, h + .1, '$E_{f,min}$', color=RED, ha='center', va='center', fontsize=20); ax.text(1.62, h + .09, '$E_f$', color='#6c8cc4', ha='center', va='center', fontsize=20); ax.plot([.07, .07, 0], [0, .07, .07], color=INK, lw=1.3); ax.annotate(r'$\delta=90^\circ$', (.05, .05), (.12, -.2), ha='center', va='center', arrowprops=dict(arrowstyle='-', color=INK, lw=1)); ax.text(-.38, h / 2, 'no\nsynchronism', ha='right', va='center', color=GREY)
    dash(ax, (1, 0), (1.85, 0)); ax.annotate('', (1.78, h), (1.78, 0), arrowprops=dict(arrowstyle='<|-|>', color=ORANGE, lw=1.6, mutation_scale=13, shrinkA=0, shrinkB=0)); ax.text(1.82, h / 2, r'$\dfrac{X_sP}{3V_t}$', color=ORANGE, va='center', fontsize=19); ax.set_xlim(-.9, 2.2); ax.set_ylim(-.3, .85); return f

@fig('EE362/B07_v_curves')
def v_curves():
    f, ax = plot(8.6, 6, 'Excitation $E_f$ (pu)', 'Stator current $I_a$ (pu)'); 
    for p, a in ((0, .3), (.25, .45), (.5, .6), (.75, .8), (1, 1)):
        E = np.linspace(max(p, 1e-6), 2.6, 900); I = np.sqrt(np.maximum(0, E ** 2 + 1 - 2 * np.sqrt(np.maximum(0, E ** 2 - p ** 2)))); c = tuple(1 - a * (1 - np.array(matplotlib.colors.to_rgb(BLUE)))); ax.plot(E, I, color=c); y = np.interp(2.32, E, I); k = np.argmax(E > 2.32)
        ax.text(2.2, float(np.interp(2.2, E, I)), '$P=%g$' % p, color=c, ha='center', va='center', fontsize=14, bbox=dict(fc='white', ec='none', pad=.6), rotation=43) if False else None
        if p: ax.annotate('%g' % p, (np.sqrt(1 + p * p), p), (0, -8), textcoords='offset points', color=c, ha='left', va='top', fontsize=16)
    p = np.linspace(0, 1.45, 100); ax.plot(np.sqrt(1 + p ** 2), p, color=GREEN, lw=2, ls=(0, (6, 4))); ax.plot(p, np.sqrt(1 + p ** 2), color=ORANGE, lw=2, ls=(0, (6, 4))); ax.text(1.72, 1.5, 'unity power factor', color=GREEN, ha='center'); ax.text(.36, 1.32, r'$\delta=90^\circ$', color=ORANGE, ha='center'); ax.text(1.08, .06, '$P$ (pu)', color=GREY, fontsize=15) if False else None
    ax.text(.12, .2, 'under-excited\nabsorbs $Q$', color=GREY, va='center'); ax.text(1.95, .2, 'over-excited\nsupplies $Q$', color=GREY, va='center'); ax.set_xlim(0, 2.6); ax.set_ylim(0, 1.65); return f

@fig('EE362/B07_condenser')
def condenser():
    Pw = 10; q1, q2 = Pw * np.tan(np.arccos(.7)), Pw * np.tan(np.arccos(.95)); print('Q', q1, q2, q1 - q2, 'S', Pw / .7, Pw / .95, 'loss', 1 - (.7 / .95) ** 2); f, ax = canvas(9, 7.4, (-.8, 16), (-1.6, 11.6)); vec(ax, (0, 0), (Pw, 0), color=ORANGE); vec(ax, (0, 0), (Pw, q1), color=GREY); vec(ax, (0, 0), (Pw, q2), color=BLUE); vec(ax, (Pw, 0), (Pw, q2), color=PURPLE); vec(ax, (Pw, q1), (Pw, q2), color=RED)
    ax.text(5, -.6, '$P$ = 10 MW', color=ORANGE, ha='center', va='center'); ax.text(4.2, 5.4, '14.3 MVA\nbefore', color=GREY, ha='right', va='center'); ax.text(6.4, 1.1, '10.5 MVA after', color=BLUE, ha='center', va='center', rotation=18) if False else ax.text(6.6, 3.25, '10.5 MVA\nafter', color=BLUE, ha='center', va='center', fontsize=16); ax.text(Pw + .3, 6.7, '6.9 Mvar from\nthe condenser', color=RED, va='center'); ax.text(Pw + .3, 1.6, '3.3 Mvar\nfrom the grid', color=PURPLE, va='center'); return f

@fig('EE362/B07_limit_circles')
def limit_circles():                 # X = 1, rated point 0.8 + j0.6
    f, ax = plt.subplots(figsize=(9, 6.4)); ax.set_aspect('equal'); ax.axis('off'); E = np.hypot(1.6, .8); print('E', E, 'Qmax', E - 1, 'delta', np.degrees(np.arctan2(.8, 1.6))); t = np.radians(np.linspace(0, 180, 300)); ax.plot(np.cos(t), np.sin(t), color=RED, lw=1.8, ls=(0, (5, 4))); u = np.radians(np.linspace(0, 52, 100)); ax.plot(-1 + E * np.cos(u), E * np.sin(u), color=ORANGE, lw=1.8, ls=(0, (5, 4)))
    a = np.linspace(np.arctan2(.8, 1.6), 0, 60); c = np.linspace(np.pi, np.arctan2(.8, .6), 100); pts = np.r_[np.c_[np.cos(c), np.sin(c)], np.c_[-1 + E * np.cos(a), E * np.sin(a)]]; ax.add_patch(Polygon(pts, fc='#e6f1e7', ec='none', zorder=0)); 
    for p, q in (((-1.15, 0), (1.35, 0)), ((0, 0), (0, 1.3))): ax.annotate('', q, p, arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.4, mutation_scale=15, shrinkA=0, shrinkB=0))
    ax.text(1.32, -.09, '$Q$', ha='center', va='center', fontsize=20); ax.text(-.08, 1.27, '$P$', ha='center', va='center', fontsize=20); vec(ax, (-1, 0), (.6, .8), color=ORANGE); vec(ax, (0, 0), (.6, .8), color=RED); ax.plot([-1, 0, .6], [0, 0, .8], 'o', color=INK, ms=7, zorder=6); ax.text(.64, .86, 'rated point', va='bottom'); ax.text(-1, -.1, r'$-\dfrac{3V_t^2}{X_s}$', ha='center', va='top', fontsize=18); ax.text(0, -.06, '0', ha='center', va='top')
    ax.text(-.45, .56, r'$\dfrac{3V_tE_f}{X_s}$', color=ORANGE, ha='center', va='center', fontsize=18); ax.text(.42, .36, '$3V_tI_a$', color=RED, ha='left', va='center', fontsize=18); ax.text(E - 1, -.05, '0.79', color=ORANGE, ha='center', va='top'); angle(ax, (-1, 0), .3, 0, 26.57, r'$\delta$', rl=.4); ax.text(-.72, .92, 'stator limit', color=RED, ha='center'); ax.text(.88, .62, 'rotor limit', color=ORANGE); ax.set_xlim(-1.3, 1.5); ax.set_ylim(-.35, 1.35); return f

@fig('EE362/B07_swing')
def swing():
    Pm, H, D, p0 = 2, 4, .035, .8; w = 2 * np.pi * 50; t = np.arange(0, 2.5, .0005); d0 = np.arcsin(p0 / Pm); f, (a, b) = plt.subplots(1, 2, figsize=(12.4, 5.4), gridspec_kw=dict(wspace=.22)); x = np.linspace(0, 180, 300); a.plot(x, Pm * np.sin(np.radians(x)), color=INK); from scipy.optimize import brentq
    crit = brentq(lambda p: p * (np.pi - np.arcsin(p / Pm) - d0) - Pm * (np.cos(d0) + np.cos(np.arcsin(p / Pm))), .9, 1.95); print('critical step (no damping)', crit, 'd0', np.degrees(d0))
    for p, c in ((1.2, BLUE), (1.8, RED)):
        y = rk(lambda z: np.array([z[1], (p - Pm * np.sin(z[0]) - D * z[1]) * w / 2 / H]), [d0, 0], t); d = np.degrees(y[:, 0]); k = np.argmax(d > 200) or len(d); b.plot(np.r_[-.2, t[:k]], np.r_[np.degrees(d0), d[:k]], color=c); print(p, 'max', d.max(), 'end', d[-1], np.degrees(np.arcsin(p / Pm))); d1 = np.degrees(np.arcsin(p / Pm))
        if p == 1.2:
            q = np.linspace(np.degrees(d0), d1, 60); a.fill_between(q, Pm * np.sin(np.radians(q)), p, color=RED, alpha=.25, lw=0); q = np.linspace(d1, d.max(), 60); a.fill_between(q, p, Pm * np.sin(np.radians(q)), color=GREEN, alpha=.25, lw=0)
        a.plot([0, 180 - d1], [p, p], color=c, lw=1.8, ls=(0, (5, 4))); a.plot([d1], [p], 'o', color=c, ms=8, zorder=5)
    a.plot([np.degrees(d0)], [p0], 'o', color=INK, ms=8, zorder=5); a.text(26, .62, 'start 0.8', va='center'); a.text(3, 1.22, '1.2', color=BLUE, va='bottom'); a.text(3, 1.82, '1.8', color=RED, va='bottom'); a.set_xlabel(r'$\delta$ (degrees)'); a.set_ylabel('Power (pu)'); a.set_xticks(range(0, 181, 45)); a.set_xlim(0, 180); a.set_ylim(0, 2.25); b.set_xlabel('Time after the step (s)'); b.set_ylabel(r'$\delta$ (degrees)'); b.set_yticks(range(0, 181, 45)); b.set_ylim(0, 185); b.set_xlim(-.2, 2.5); b.axhline(90, color=GREY, lw=1.2, ls=(0, (5, 4))); b.text(1.6, 56, 'step to 1.2 pu', color=BLUE, ha='center'); b.text(1.2, 140, 'step to 1.8 pu:\nout of step', color=RED, va='center')
    for q in (a, b): q.spines[['top', 'right']].set_visible(False); q.grid(color=SOFT); q.set_axisbelow(True)
    return f

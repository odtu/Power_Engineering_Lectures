"""EE361/01-04: diagrams in place of missing or poor pictures from the web"""
from kit import *
W3 = np.sqrt(3)
def _t(ax, x, y, s, color=INK, **kw): return ax.text(x, y, s, color=color, ha=kw.pop('ha', 'center'), va=kw.pop('va', 'center'), **kw)

# ---------- power factor: waveforms beside the phasors ----------
def _pf(phi):
    """phi > 0: the current lags"""
    f, (a, b) = plt.subplots(1, 2, figsize=(11.5, 3.9), gridspec_kw=dict(width_ratios=[2.7, 1], wspace=.06)); T = 5 * np.pi; x = np.linspace(0, T, 900); I = .78
    for q in (a, b): q.spines[:].set_visible(False); q.set_xticks([]); q.set_yticks([])
    a.plot(x, np.sin(x), color=BLUE); a.plot(x, I * np.sin(x - phi), color=RED); axis(a, '', r'$\omega t$', x=(0, T), y=(-1, 1))
    for k in range(1, 5):                                                       # names of the zero crossings, on the side without curves
        up = (k % 2 == 1) == (phi <= 0); a.plot([np.pi * k] * 2, [-.04, .04], color=INK, lw=1.4)
        a.annotate(r'$\pi$' if k == 1 else rf'${k}\pi$', (np.pi * k, 0), (8 if phi <= 0 else -8, 11 if up else -11), textcoords='offset points', ha='left' if phi <= 0 else 'right', va='center', fontsize=15)
    a.text(np.pi / 2, 1.13, '$V$', color=BLUE, ha='center', va='center', fontsize=20); p = np.pi / 2 + phi; a.text(p + (.1 if phi >= 0 else -.1) if phi else p, (I + .13) if phi else I - .16, '$I$', color=RED, ha='center', va='center', fontsize=20)
    if phi:
        k = 2 * np.pi; u, v = sorted((k, k + phi))
        for q in (u, v): a.plot([q, q], [0, -1.12], color=GREY, lw=1.1, ls=(0, (4, 4)), zorder=0)
        dim(a, u, v, -1.1, r'$\phi$', above=False)
    b.set_aspect('equal'); b.set_xlim(-.25, 2.6); b.set_ylim(-1.6, 1.6); vec(b, (0, 0), (2.1, 0), '$V$', BLUE, off=(14, 0)); L = 2.1 * I
    if phi: vec(b, (0, 0), (L * np.cos(phi), -L * np.sin(phi)), '$I$', RED, off=(8, -14 if phi > 0 else 14)); angle(b, (0, 0), .7, 0, -np.degrees(phi), r'$\phi$', rl=.98)
    else: vec(b, (0, 0), (L, 0), '$I$', RED, off=(0, 18)); b.text(.8, -.34, r'$\phi = 0$', ha='center', va='center')
    b.text(1.1, -1.5 if phi <= 0 else 1.0, '$I$ in phase with $V$' if not phi else ('$I$ lags $V$ by $\\phi$' if phi > 0 else '$I$ leads $V$ by $\\phi$'), ha='center', va='center')
    return f
@fig('EE361/A01_pf_unity')
def pf1(): return _pf(0)
@fig('EE361/A01_pf_lagging')
def pf_lag(): return _pf(np.radians(48))
@fig('EE361/A01_pf_leading')
def pf_lead(): return _pf(np.radians(-48))

@fig('EE361/A01_power_triangle')
def triangle():
    f, ax = canvas(10.5, 6, (-2.6, 9.6), (-1.5, 5.5)); P, Q = 5.6, 4.7
    ax.add_patch(Polygon([(0, 0), (P, 0), (P, Q)], fc='#f4f6fa', ec='none'))
    vec(ax, (0, 0), (P, 0), color=GREEN, lw=4); vec(ax, (P, 0), (P, Q), color=PURPLE, lw=4); vec(ax, (0, 0), (P, Q), color=INK, lw=4)
    ax.plot([P - .3, P - .3, P], [0, .3, .3], color=INK, lw=1.3); angle(ax, (0, 0), 1.1, 0, np.degrees(np.arctan2(Q, P)), r'$\theta$', rl=1.42); _t(ax, 1.95, .95, 'phase\nangle', fontsize=14, color=GREY)
    _t(ax, 2.5, 2.75, '$S$', fontsize=26); _t(ax, 3.4, .42, '$P$', GREEN, fontsize=26); _t(ax, P - .42, 2.5, '$Q$', PURPLE, fontsize=26)
    _t(ax, .45, 3.75, 'Apparent power\nmeasured in VA'); _t(ax, .45, 2.95, r'$S = V\,I$', fontsize=20)
    _t(ax, 2.9, -.42, 'Active (real, true) power, measured in W', GREEN); _t(ax, 2.9, -1.05, r'$P = V\,I\,\cos\theta$', GREEN, fontsize=20)
    _t(ax, 7.6, 2.75, 'Reactive power\nmeasured in var', PURPLE); _t(ax, 7.6, 1.95, r'$Q = V\,I\,\sin\theta$', PURPLE, fontsize=20)
    _t(ax, .7, 5.05, r'$S = \sqrt{P^2 + Q^2}$', RED, fontsize=22); return f

@fig('EE361/A01_rms')
def rms():
    f, (a, b) = waves(2, w=11.5, h=3.0); E = 4 * np.pi; x = np.linspace(0, E, 900); s = np.sin(x); r = 1 / np.sqrt(2)
    a.plot(x, s, color=BLUE); a.plot([0, E], [r, r], color=RED, lw=2.4); axis(a, '$v$', '$t$', x=(0, E), y=(-1.05, 1.35), color=BLUE); ymark(a, 1, '$V_m$', x1=E); ymark(a, r, '$V_{rms}$', color=RED)
    for q, n in ((2 * np.pi, '$T$'), (E, '$2T$')): a.annotate(n, (q, 0), (-6, 12), textcoords='offset points', ha='right', va='center')
    q = s ** 2; shade(b, x, q, .5, color=GREEN, where=q >= .5, interpolate=True); shade(b, x, q, .5, color=ORANGE, alpha=.22, where=q <= .5, interpolate=True)
    b.plot(x, q, color=GREEN); b.plot([0, E], [.5, .5], color=RED, lw=2.4); axis(b, '$v^2$', '$t$', x=(0, E), y=(0, 1.3), color=GREEN); ymark(b, 1, '$V_m^2$', x1=E); ymark(b, .5, '$V_{rms}^2$', color=RED); xmarks(b, {2 * np.pi: '$T$', E: '$2T$'})
    for q in (a, b): q.set_xlim(-.15, E + 5.6)
    a.text(E + 1.6, r, 'DC with the same heat:\n$V_{rms} = V_m/\\sqrt{2} = 0.707\\,V_m$', color=RED, va='center'); b.text(E + 1.6, .5, 'mean of $v^2$:\n$V_{rms}^2 = V_m^2/2$', color=RED, va='center'); return f

@fig('EE361/A01_tesla_quote')
def quote():
    f, ax = canvas(11, 5.2, (0, 11), (0, 5.2)); x = np.linspace(0, 11, 900)
    for k, (c, fr, al) in enumerate(((BLUE, 1, .8), (RED, 2, .55), (GREY, 3, .45))): ax.plot(x, .85 + .62 / (k + 1) * np.sin(2 * np.pi * fr * x / 5.5), color=c, lw=2.4, alpha=al)
    _t(ax, 5.5, 3.75, 'If you want to find the secrets of the universe,\nthink in terms of energy, frequency and vibration.', fontsize=27, linespacing=1.4); _t(ax, 5.5, 2.25, 'attributed to Nikola Tesla', GREY, fontsize=20); return f

@fig('EE361/A01_number_table')
def numbers():
    rows = [('Fun fact', 'Negative numbers ($-x$)', 'Complex numbers ($a + bi$)'), ('Invented to answer', '“What is 3 − 4?”', '“What is sqrt(−1)?”'), ('Strange because…', 'How can you have less\nthan nothing?', 'How can you take the square\nroot of less than nothing?'), ('Intuitive meaning', '“Opposite”', '“Rotation”'), ('Considered absurd until', '1700s', 'Today'),
            ('Multiplication cycle\n(and general pattern)', '1, −1, 1, −1…\n$x$, $-x$, $x$, $-x$…', '1, $i$, −1, $-i$…\n$x$, $y$, $-x$, $-y$…'), ('Use in coordinates', 'Go backwards from origin', 'Rotate around origin'), ('Measure size with', 'Absolute value  $\\sqrt{(-x)^2}$', 'Pythagorean theorem  $\\sqrt{a^2 + b^2}$')]
    H = [.6, .6, .95, .6, .6, .95, .6, .7]; f, ax = canvas(11.5, sum(H) * 1.0, (0, 11.5), (0, sum(H))); y = sum(H)
    for k, (h, r) in enumerate(zip(H, rows)):
        ax.add_patch(Rectangle((0, y - h), 11.5, h, fc=INK if k == 0 else ('#f3f4f6' if k % 2 else 'white'), ec='none')); y -= h
        for x, s, c in zip((.15, 3.4, 7.1), r, (INK, INK, INK)): _t(ax, x, y + h / 2, s, 'white' if k == 0 else c, ha='left', weight='bold' if k == 0 or x < 1 else 'normal')
    ax.plot([0, 11.5], [0, 0], color=INK, lw=1.4); return f

# ---------- star and delta ----------
def _winding(ax, a, b, n=4, r=.17, side=1, color=INK):
    """line from a to b with a row of n half circles in its middle, bulging to the left of a -> b (side=1) or to the right"""
    a, b = np.array(a, float), np.array(b, float); L = np.hypot(*(b - a)); u = (b - a) / L; v = side * np.array([-u[1], u[0]]); s0 = L / 2 - n * r; t = np.linspace(0, np.pi, 24)
    p = [a] + [a + (s0 + (2 * k + 1) * r - r * np.cos(q)) * u + 1.15 * r * np.sin(q) * v for k in range(n) for q in t] + [b]; p = np.array(p); ax.plot(p[:, 0], p[:, 1], color=color, lw=2.4, solid_joinstyle='round')
def _dots(ax, *p):
    for q in p: ax.add_patch(Circle(q, .085, fc=INK, ec=INK, zorder=5))
@fig('EE361/A01_delta_star')
def delta_star():
    f, ax = canvas(12, 5.2, (-.2, 14.4), (-1.1, 5.2)); A = dict(head=True)
    T, L, R = (2.2, 3.7), (0, .75), (4.4, .75)                                # delta
    _winding(ax, L, T, side=1); _winding(ax, T, R, side=1); _winding(ax, L, R, side=1); _dots(ax, T, L, R)
    wire(ax, T, (2.2, 4.5), (5.6, 4.5), head=True); wire(ax, R, (5.6, .75), head=True); wire(ax, L, (0, 0), (5.6, 0), head=True)
    _t(ax, 1.45, 1.9, '$U$'); _t(ax, 2.95, 1.9, '$V$'); _t(ax, 2.2, 1.35, '$W$')
    vec(ax, (3.55, 3.05), (4.45, 1.5), color=BLUE, lw=1.8); _t(ax, 4.42, 2.75, '$U_{ph}$', BLUE); _t(ax, 4.42, 3.2, '$I_{ph}$', RED)
    vec(ax, (5.15, 4.3), (5.15, .95), color=BLUE, lw=1.8); _t(ax, 5.3, 2.75, r'$U_{\text{line-line}}$', BLUE, ha='left'); _t(ax, 4.2, 4.82, r'$I_{\text{line}}$', RED); _t(ax, 2.6, -.75, 'Delta connection', weight='bold')
    N, a, b, c = (10.0, 2.3), (8.55, 4.0), (12.2, 2.3), (8.55, .35)            # star
    _winding(ax, a, N, side=1); _winding(ax, N, b, side=1); _winding(ax, c, N, side=1); _dots(ax, N, a, b, c)
    wire(ax, a, (8.55, 4.5), (13.0, 4.5), head=True); wire(ax, b, (13.0, 2.3), head=True); wire(ax, c, (13.0, .35), head=True)
    _t(ax, 8.95, 2.95, '$U$'); _t(ax, 11.1, 1.95, '$V$'); _t(ax, 9.6, 1.1, '$W$')
    vec(ax, (10.5, 2.85), (11.8, 2.85), color=BLUE, lw=1.8); _t(ax, 11.45, 3.2, '$U_{ph}$', BLUE); _t(ax, 10.75, 3.2, '$I_{ph}$', RED)
    vec(ax, (12.65, 4.3), (12.65, 2.5), color=BLUE, lw=1.8); _t(ax, 12.8, 3.4, r'$U_{\text{line-line}}$', BLUE, ha='left'); _t(ax, 10.8, 4.82, r'$I_{\text{line}}$', RED); _t(ax, 10.6, -.75, 'Star connection', weight='bold')
    return f

@fig('EE361/A01_ampere')
def ampere():
    f, ax = canvas(7.4, 6.4, (-4.6, 4.8), (-3.3, 4.7)); q = np.linspace(0, np.pi, 100)
    ax.plot([0, 0], [-3.2, 3.6], color=ORANGE, lw=5, zorder=2, solid_capstyle='round')
    for r in (.75, 2.1, 3.3):
        ax.plot(r * np.cos(q), .26 * r * np.sin(q), color=BLUE, lw=2.2, zorder=1); ax.plot(r * np.cos(q), -.26 * r * np.sin(q), color=BLUE, lw=2.2, zorder=3)
        if r > 1:
            for s, z in ((1, 1), (-1, 3)): m = np.radians(62); x, y = r * np.cos(m), s * .26 * r * np.sin(m); d = np.array([r * np.sin(m), .26 * r * np.cos(m) * (-s)]) * (-s); d = np.array([-s * abs(d[0]), abs(d[1])]) / np.hypot(*d); ax.annotate('', (x + .18 * d[0], y + .18 * d[1]), (x - .18 * d[0], y - .18 * d[1]), arrowprops=dict(arrowstyle='-|>', color=BLUE, lw=2.2, mutation_scale=20, shrinkA=0, shrinkB=0), zorder=z)
    vec(ax, (0, 3.4), (0, 4.5), '$I$', RED, off=(16, -8), lw=3.4)
    note(ax, 'current carrying\nwire', (-.1, 1.7), (-2.4, 2.7), zorder=5); note(ax, 'magnetic field line', (2.45, .6), (3.0, 1.9), zorder=5); _t(ax, 3.55, -.75, r'$\vec{H}$', BLUE, fontsize=20)
    return f

# ---------- charging connectors ----------
SHELL, FACE, PIN = '#bdbdbd', '#4a4a4a', '#c9c9c9'
@fig('EE361/A01_ev_connectors')
def ev():
    f, ax = canvas(13, 5.7, (0, 13), (0, 5.7))
    def pin(x, y, r, hollow=False, h=.45): ax.add_patch(Circle((x, y), r, fc=FACE if hollow else PIN, ec=PIN, lw=1.6 if hollow else 0, zorder=5)); hollow or ax.add_patch(Circle((x, y), h * r, fc=FACE, ec='none', zorder=6))
    def face(x, y, r, flat=None):
        for q, c, z in ((r, SHELL, 3), (.82 * r, FACE, 4)):
            t = np.linspace(0, 2 * np.pi, 200); X, Y = q * np.cos(t), q * np.sin(t)
            if flat: Y = np.minimum(Y, flat * q)
            ax.add_patch(Polygon(np.c_[x + X, y + Y], fc=c, ec='none', zorder=z, joinstyle='round'))
    def pill(x, y):
        for w, h, c, z in ((1.04, .56, SHELL, 3), (.92, .44, FACE, 4)): ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle=f'round,pad=0,rounding_size={h / 2}', fc=c, ec='none', zorder=z))
        for s in (-1, 1): pin(x + s * .23, y, .165, h=.45)
    def type1(x, y, k=1):
        face(x, y, .49 * k)
        for a, b, r in ((-.165, .14, .1), (.165, .14, .1), (-.24, -.12, .06), (.24, -.12, .06), (0, -.24, .1)): pin(x + a * k, y + b * k, r * k)
    def type2(x, y, hollow=False, k=1):
        face(x, y, .52 * k, .72)
        for a, b, r in ((-.13, .19, .07), (.13, .19, .07), (-.26, .01, .1), (0, .01, .1), (.26, .01, .1), (-.13, -.21, .1), (.13, -.21, .1)): pin(x + a * k, y + b * k, r * k, hollow)
    X = (2.4, 4.75, 7.1, 9.45, 11.9)
    for x in (3.57, 5.92, 8.27, 10.62): ax.plot([x, x], [0, 4.7], color=LIGHT, lw=1.3)
    ax.plot([0, 10.62], [2.45, 2.45], color=LIGHT, lw=1.3)
    for x, s, t in zip(X, ('N. America', 'Japan', 'EU', 'China', 'All markets'), ('', '', 'and the rest of markets', '', 'except EU')): _t(ax, x, 5.4, s, RED, fontsize=20); _t(ax, x, 5.02, t, GREY, fontsize=13)
    _t(ax, .65, 3.75, 'AC', RED, fontsize=30, weight='bold'); _t(ax, .65, 1.4, 'DC', RED, fontsize=30, weight='bold')
    type1(X[0], 3.8, 1.1); type1(X[1], 3.8, 1.1); type2(X[2], 3.8, k=1.1); type2(X[3], 3.8, True, 1.2)
    for x, s in zip(X, ('J1772 (Type 1)', 'J1772 (Type 1)', 'Mennekes (Type 2)', 'GB/T')): _t(ax, x, 2.78, s, fontsize=15)
    type1(X[0], 1.78, .9); pill(X[0], 1.0); type2(X[2], 1.78, k=.95); pill(X[2], 1.0)
    face(X[1], 1.4, .54); pin(X[1] - .17, 1.4, .15); pin(X[1] + .17, 1.4, .15)
    for s in (.24, -.24): ax.plot([X[1] - .06, X[1] + .06], [1.4 + s - .06, 1.4 + s + .06], color=PIN, lw=1.6, zorder=5); ax.plot([X[1] - .06, X[1] + .06], [1.4 + s + .06, 1.4 + s - .06], color=PIN, lw=1.6, zorder=5)
    x, y = X[3], 1.35; face(x, y, .7, .92)
    for a, b, r, h in ((-.29, .02, .19, 0), (.29, .02, .19, 0), (-.2, .39, .075, 0), (0, .39, .075, 0), (.2, .39, .075, 0), (0, .19, .075, 0), (-.24, -.33, .075, 0), (0, -.33, .11, 1), (.24, -.33, .075, 0)): pin(x + a, y + b, r, h)
    for x, s in zip(X, ('CCS1', 'CHAdeMO', 'CCS2', 'GB/T', 'Tesla')): _t(ax, x, .28, s, fontsize=16)
    x = X[4]                                                                    # hand-held plug
    ax.add_patch(Rectangle((x - .09, .55), .18, 1.0, fc=SHELL, ec='none', zorder=2)); ax.add_patch(Polygon([(x - .27, 2.15), (x + .27, 2.15), (x + .18, 1.5), (x - .18, 1.5)], fc='#8d8d8d', ec='none', zorder=2.5))
    ax.add_patch(FancyBboxPatch((x - .36, 2.15), .72, 1.4, boxstyle='round,pad=.06,rounding_size=.2', fc='#b5b5b5', ec='none', zorder=3)); ax.add_patch(FancyBboxPatch((x - .2, 2.2), .4, .6, boxstyle='round,pad=0,rounding_size=.2', fc='#949494', ec='none', zorder=4)); ax.add_patch(Circle((x, 3.08), .08, fc='none', ec=RED, lw=1.8, zorder=5))
    ax.add_patch(FancyBboxPatch((x - .5, 3.42), 1.0, .85, boxstyle='round,pad=.06,rounding_size=.3', fc=SHELL, ec='none', zorder=4)); ax.add_patch(FancyBboxPatch((x - .46, 3.48), .92, .75, boxstyle='round,pad=.02,rounding_size=.28', fc=FACE, ec='none', zorder=4.5))
    for s in (-1, 1): pin(x + s * .3, 4.0, .19, True); ax.add_patch(Circle((x + s * .3, 4.0), .06, fc=PIN, ec='none', zorder=6))
    from matplotlib.patches import Ellipse
    ax.add_patch(Ellipse((x, 3.6), .76, .28, fc=PIN, ec='none', zorder=5)); ax.add_patch(Circle((x, 3.6), .065, fc=FACE, ec='none', zorder=6)); [ax.add_patch(Circle((x + s * .22, 3.6), .035, fc=FACE, ec='none', zorder=6)) for s in (-1, 1)]
    return f

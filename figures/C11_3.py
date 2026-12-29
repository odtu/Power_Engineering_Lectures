"""EE464/07: switch utilization of the half bridge, the full bridge and the push-pull inverter.
All for the same dc voltage Vd = 1 and the same output S = 1; square wave, V = height and I = width of the areas."""
from C11_lib import *
K4 = 4 / np.pi / 2 ** .5; DATA = {'half': (K4 / 2, 1, 2), 'full': (K4, 1, 4), 'pp': (K4, 2, 2)}       # Vo1 (rms), VT, q; push-pull with n = 1
NAME = {'half': 'Half bridge', 'full': 'Full bridge', 'pp': 'Push-pull'}
def sw(ax, x, yb, yt, hot=False, side=1):
    c = RED if hot else INK; m = (yb + yt) / 2; ln(ax, (x, yb), (x, m - .55), c=c); ln(ax, (x, m + .55), (x, yt), c=c); el(ax, 'S', (x, m + .55), (x, m - .55), c=c, k=.8); d = x + .5 * side
    ln(ax, (x, m + .48), (d, m + .48), c=c, lw=1.9); ln(ax, (x, m - .48), (d, m - .48), c=c, lw=1.9); el(ax, 'D', (d, m - .48), (d, m + .48), c=c, lw=1.9, k=.75)
def load(ax, a, b): el(ax, 'Z', a, b, k=.9); m = (np.array(a) + b) / 2; tx(ax, *m, 'load', fs=16)
def circuit3(ax, X, Y, kind):
    """circuit in a box 5.2 wide and 3.6 high with the lower left corner (X, Y)"""
    P = lambda x, y: (X + x, Y + y); b, t = .2, 3.5; m = (b + t) / 2; L = lambda *p, **k: ln(ax, *[P(*q) for q in p], **k)
    if kind == 'half':
        el(ax, 'C', P(.7, t), P(.7, m), k=.8); el(ax, 'C', P(.7, m), P(.7, b), k=.8); L((.7, t), (4.2, t)); L((.7, b), (4.2, b)); sw(ax, X + 4.2, Y + b, Y + m); sw(ax, X + 4.2, Y + m, Y + t, True); load(ax, P(4.2, m), P(.7, m)); dots(ax, P(.7, m), P(4.2, m)); 
        for y in ((t + m) / 2, (b + m) / 2): tx(ax, X + .3, Y + y, r'$\frac{V_d}{2}$', BLUE, ha='right', fs=21)
        ax.annotate('', P(3.55, m + .16), P(3.55, t - .1), arrowprops=dict(arrowstyle='-|>', color=RED, lw=2, mutation_scale=14)); tx(ax, X + 3.42, Y + (t + m) / 2, '$V_T,\\ I_T$', RED, ha='right', fs=18)
    if kind == 'full':
        el(ax, 'B', P(.4, t), P(.4, b), k=.9); L((.4, t), (4.5, t)); L((.4, b), (4.5, b)); tx(ax, X - .1, Y + m, '$V_d$', BLUE, ha='right', fs=19)
        for x, s in ((1.9, -1), (4.5, 1)): sw(ax, X + x, Y + b, Y + m, False, s); sw(ax, X + x, Y + m, Y + t, x < 2, s); dots(ax, P(x, m))
        dots(ax, P(1.9, b), P(1.9, t)); load(ax, P(1.9, m), P(4.5, m)); ax.annotate('', P(2.25, m + .3), P(2.25, t - .1), arrowprops=dict(arrowstyle='-|>', color=RED, lw=2, mutation_scale=14)); tx(ax, X + 2.4, Y + (t + m) / 2 + .1, '$V_T,\\ I_T$', RED, ha='left', fs=18)
    if kind == 'pp':
        w = 3.35; el(ax, 'B', P(.1, m + .15), P(.1, b), k=.9); tx(ax, X - .35, Y + .95, '$V_d$', BLUE, ha='right', fs=19); L((.1, b), (2.45, b)); sw(ax, X + 1.0, Y + b, Y + 1.5, True); sw(ax, X + 2.45, Y + b, Y + 1.4); dots(ax, P(1.0, b))
        L((1.0, 1.45), (1.0, t), (w, t), c=RED); L((2.45, 1.35), (2.45, 1.5), (w, 1.5) if False else (2.45, 1.55), (w, 1.55)); y = (t + 1.55) / 2; el(ax, 'L', P(w, t), P(w, y), k=.75); el(ax, 'L', P(w, y), P(w, 1.55), k=.75); L((w, y), (1.17, y)); ax.add_patch(Arc(P(1.0, y), .34, .34, theta1=0, theta2=180, color=INK, lw=2.2, zorder=4)); L((.83, y), (.1, y), (.1, m + .15)); dots(ax, P(w, y))
        [L((w + .33 + q, 1.6), (w + .33 + q, t - .05), lw=2) for q in (0, .12)]; s = w + .78; el(ax, 'L', P(s, 1.75), P(s, t - .2), k=.95); L((s, t - .2), (s + .85, t - .2)); L((s, 1.75), (s + .85, 1.75)); el(ax, 'Z', P(s + .85, t - .2), P(s + .85, 1.75), k=.8); tx(ax, X + s + .85, Y + (t + 1.55) / 2, 'load', fs=14, rotation=90)
        dots(ax, P(w - .25, t - .2), P(w - .25, y - .2), P(s + .4, 1.95), r=.06); ax.annotate('', P(.62, .3), P(.62, 1.4), arrowprops=dict(arrowstyle='-|>', color=RED, lw=2, mutation_scale=14)); tx(ax, X + 1.78, Y + .1 - .22, '', RED); tx(ax, X + .72, Y + 2.05, '', RED)
        tx(ax, X + 1.15, Y + 3.08, '$V_T,\\ I_T$', RED, ha='left', fs=18)
def areas(ax, X, Y, kind, u=1.0, out=True, dims=True):
    """switch areas VT x IT, one per switch, and the output area Vo1 x Io, all in the same scale (u = one unit)"""
    Vo, VT, q = DATA[kind]; Io = 1 / Vo; IT = 2 ** .5 * Io; nx = {'half': 1, 'full': 2, 'pp': 2}[kind]
    for k in range(q): x, y = X + (k % nx) * IT * u, Y + (k // nx) * VT * u; ax.add_patch(Rectangle((x, y), IT * u, VT * u, fc='#f8dde2', ec=RED, lw=2.2, zorder=2)); tx(ax, x + IT * u / 2, y + VT * u / 2, f'$T_{k + 1}$', RED, fs=20)
    if dims:
        ax.annotate('', (X, Y - .22), (X + IT * u, Y - .22), arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=1.3, mutation_scale=12, shrinkA=0, shrinkB=0)); tx(ax, X + IT * u / 2, Y - .52, {'half': r'$I_T=\sqrt{2}\,I_o$', 'full': r'$I_T=\sqrt{2}\,I_o$', 'pp': r'$I_T=\sqrt{2}\,I_o/n$'}[kind], fs=18)
        ax.annotate('', (X - .2, Y), (X - .2, Y + VT * u), arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=1.3, mutation_scale=12, shrinkA=0, shrinkB=0)); tx(ax, X - .32, Y + VT * u / 2, '$2V_d$' if kind == 'pp' else '$V_d$', ha='right', fs=18)
    if out: x = X + nx * IT * u + .35; ax.add_patch(Rectangle((x, Y), Io * u, Vo * u, fc='#dcebdd', ec=GREEN, lw=2.2, zorder=2)); tx(ax, x + Io * u / 2, Y + Vo * u + .3, 'output', GREEN, fs=18); tx(ax, x + Io * u / 2, Y - .52, '$I_o$', GREEN, fs=18)
    return nx * IT * u, (q // nx) * VT * u, q * VT * IT
@fig('EE464/C11_utilization')
def utilization():
    f, ax = canvas(17, 9.0, (0, 20.4), (0, 10.8))
    for k, kind in enumerate(('half', 'full', 'pp')):
        X = .15 + 6.8 * k; panel(ax, X, 0, 6.5, 10.7); tx(ax, X + 3.25, 10.2, NAME[kind], fs=22, fontweight='bold'); circuit3(ax, X + (.95 if kind != 'pp' else .8), 5.9, kind)
        w, h, A = areas(ax, X + 1.02, 2.4, kind, .88); print(kind, 'switches', A, 'utilization', 1 / A, 1 / (2 * np.pi)); q = DATA[kind][2]
        tx(ax, X + 3.25, 1.12, f'{q} switches: {A:.2f} kVA', RED, fs=19); tx(ax, X + 3.25, .55, 'for 1 kVA of output', GREEN, fs=19)
    return f
def circ(kind):
    f, ax = canvas(8.2, 5.0, (0, 7.6), (-.15, 4.45)); circuit3(ax, 1.2 if kind != 'pp' else 1.0, .4, kind); return f
def area(kind):
    f, ax = canvas(8.2, 3.7, (0, 7.6), (.9, 4.3)); areas(ax, 1.15, 1.85, kind); return f
for _k in DATA: fig(f'EE464/C11_util_{_k}')(lambda k=_k: circ(k)); fig(f'EE464/C11_area_{_k}')(lambda k=_k: area(k))
def on(ax, x, yb, yt, closed, side=1):
    """switch with its diode; closed: conducting, with a drop of 1 V"""
    m = (yb + yt) / 2; d = x + .5 * side; c = RED if closed else INK; ln(ax, (x, yb), (x, m - .5)); ln(ax, (x, m + .5), (x, yt)); el(ax, 'S', (x, m + .5), (x, m - .5), c=c, k=.8, closed=closed); ln(ax, (x, m + .46), (d, m + .46), lw=1.9); ln(ax, (x, m - .46), (d, m - .46), lw=1.9); el(ax, 'D', (d, m - .46), (d, m + .46), lw=1.9, k=.7)
@fig('EE464/C11_push_pull_path')
def push_pull_path():
    f, ax = canvas(9.4, 9.2, (0, 9.6), (-.2, 9.2))
    for y, n in ((4.9, 2), (0, 1)): panel(ax, 0, y, 9.6, 4.25)
    # full bridge: from the battery through two switches in series
    y = 4.9; b, t = y + .3, y + 3.9; m = (b + t) / 2; tx(ax, 8.1, t - .15, 'Full bridge', fs=20, fontweight='bold'); band(ax, (1.2, b), (1.2, t), (2.9, t), (2.9, m), (5.7, m), (5.7, b), (1.2, b))
    el(ax, 'B', (1.2, t), (1.2, b), k=.9); tx(ax, .75, m + .4, '12 V', BLUE, ha='center'); ln(ax, (1.2, t), (5.7, t)); ln(ax, (1.2, b), (5.7, b))
    for x, s in ((2.9, -1), (5.7, 1)): on(ax, x, m, t, x < 3, s); on(ax, x, b, m, x > 3, s)
    dots(ax, (2.9, t), (2.9, b), (2.9, m), (5.7, m)); el(ax, 'Z', (2.9, m), (5.7, m)); tx(ax, 4.3, m, '10 V', BLUE, fs=19); tx(ax, 3.45, (m + t) / 2, '1 V', RED, fs=20); tx(ax, 5.2, (m + b) / 2, '1 V', RED, fs=20); tx(ax, 8.1, m + .1, '2 of 12 V\nlost: 17 %', RED, fs=20)
    # push-pull: from the battery through one half of the winding and one switch
    b, t = .3, 3.9; w = 4.75; yc, y0 = 3.05, 2.2; tx(ax, 8.1, t - .15, 'Push-pull', fs=20, fontweight='bold'); band(ax, (.85, b), (.85, yc), (w, yc), (w, t), (2.3, t), (2.3, b), (.85, b))
    el(ax, 'B', (.85, 1.9), (.85, b), k=.9); tx(ax, .42, 1.6, '12 V', BLUE); ln(ax, (.85, b), (3.8, b)); on(ax, 2.3, b, 1.9, True); on(ax, 3.8, b, 1.9, False); ln(ax, (2.3, 1.9), (2.3, t), (w, t)); ln(ax, (3.8, 1.9), (3.8, y0), (w, y0)); ln(ax, (.85, 1.9), (.85, yc), (2.13, yc)); ln(ax, (2.47, yc), (w, yc)); ax.add_patch(Arc((2.3, yc), .34, .34, theta1=0, theta2=180, color=INK, lw=2.2, zorder=4))
    el(ax, 'L', (w, t), (w, yc), k=.7); el(ax, 'L', (w, yc), (w, y0), k=.7); [ln(ax, (w + .38 + q, y0 + .05), (w + .38 + q, t - .05)) for q in (0, .13)]; s = w + .88; el(ax, 'L', (s, y0 + .1), (s, t - .1), k=1.1); ln(ax, (s, t - .1), (s + .75, t - .1), (s + .75, t - .5)); ln(ax, (s, y0 + .1), (s + .75, y0 + .1), (s + .75, y0 + .5)); el(ax, 'Z', (s + .75, t - .1), (s + .75, y0 + .1), k=.75)
    dots(ax, (2.3, b), (w, yc)); dots(ax, (w - .28, t - .2), (w - .28, yc - .2), (s + .42, y0 + .3), r=.06); tx(ax, 1.75, 1.1, '1 V', RED, fs=20); tx(ax, w - .55, (t + yc) / 2, '11 V', BLUE, ha='right', fs=19); tx(ax, 8.1, 2.1, '1 of 12 V\nlost: 8 %', RED, fs=20); return f

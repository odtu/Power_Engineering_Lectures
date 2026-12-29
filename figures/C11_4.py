"""EE464/10: the three groups of resonant converters with their key waveform, four inverters for wireless power transfer"""
from C11_lib import *
PI = np.pi; TANK = '#efe6f6'
def ax0(ax, x, y, w, h, name, c, neg=0): arr(ax, (x, y), (x + w + .3, y), INK, 1.4, 13); ln(ax, (x, y - neg), (x, y + h + .1), lw=1.4); tx(ax, x - .15, y + h * .85, name, c, ha='right', fs=19)
def src(ax, x, b, t, name): el(ax, 'V', (x, t), (x, b)); tx(ax, x, (b + t) / 2 + .2, '+', fs=14); tx(ax, x, (b + t) / 2 - .2, '\u2212', fs=14); tx(ax, x - .62, (b + t) / 2, name, BLUE, ha='right', fs=19)
def panelfig(): f, ax = canvas(11.6, 3.5, (0, 16.2), (0, 4.9)); return f, ax
@fig('EE464/C11_kind_switch')
def kind_switch():
    f, ax = panelfig(); b, t = .5, 3.4; panel(ax, 1.75, .1, 3.5, 3.9, TANK, PURPLE, lw=1.6); src(ax, .95, b, t, '$V_s$'); ln(ax, (.95, t), (1.3, t)); el(ax, 'S', (1.3, t), (3.1, t)); el(ax, 'L', (2.9, t), (4.4, t), c=PURPLE); el(ax, 'C', (4.4, t), (4.4, b), c=PURPLE); ln(ax, (4.4, t), (5.8, t)); el(ax, 'D', (5.8, b), (5.8, t)); el(ax, 'L', (5.8, t), (7.6, t)); el(ax, 'C', (7.6, t), (7.6, b)); ln(ax, (7.6, t), (9.0, t)); el(ax, 'R', (9.0, t), (9.0, b)); ln(ax, (.95, b), (9.0, b)); dots(ax, (4.4, t), (4.4, b), (5.8, t), (5.8, b), (7.6, t), (7.6, b))
    tx(ax, 3.6, 4.45, 'around the switch', PURPLE, fs=20); tx(ax, 3.6, 2.85, '$L_r$', PURPLE, fs=19); tx(ax, 3.9, 1.95, '$C_r$', PURPLE, ha='right', fs=19); tx(ax, 8.95, 4.0, 'load', fs=17)
    q = .7; t1 = q; t2 = t1 + PI + np.arcsin(q); u = np.linspace(0, 9.5, 900); i = np.where(u < t1, u, np.where(u < t2, q + np.sin(u - t1), 0)); g = (u % 9.5); v0 = 1 - np.cos(t2 - t1); T = 9.5; U = np.linspace(0, 2 * T, 2000); I = np.interp(U % T, u, i); ax0(ax, 11.2, 1.55, 4.3, 2.1, '$i_L$', RED); graph(ax, 11.2, 1.55, 4.2, 2.1, U, I, RED, 3, y0=0, y1=1.75); x = lambda s: 11.2 + 4.2 * s / 2 / T
    for k in (0, T): ax.add_patch(Rectangle((x(k), .75), x(t2 + .5) - x(0), .32, fc=GREEN, alpha=.75, ec='none')); dots(ax, (x(k + t2), 1.55), c=GREEN, r=.1)
    tx(ax, 11.05, .9, 'S', GREEN, ha='right', fs=19); tx(ax, 13.3, .25, 'opens at zero current', GREEN, fs=18); return f
@fig('EE464/C11_kind_load')
def kind_load():
    f, ax = panelfig(); b, t = .5, 3.6; m = (b + t) / 2; src(ax, .95, b, t, '$V_{dc}$'); panel(ax, 4.55, 1.35, 3.3, 1.75, TANK, PURPLE, lw=1.6)
    for x in (2.1, 3.7):
        el(ax, 'S', (x, t), (x, m + .0), k=.9); el(ax, 'S', (x, m), (x, b), k=.9); dots(ax, (x, t), (x, b))
    ln(ax, (.95, t), (3.7, t)); ln(ax, (.95, b), (3.7, b)); ya, yb = m + .2, m - .25; ln(ax, (2.1, ya), (3.53, ya)); ax.add_patch(Arc((3.7, ya), .34, .34, theta1=0, theta2=180, color=INK, lw=2.2, zorder=4)); ln(ax, (3.87, ya), (4.6, ya)); el(ax, 'L', (4.6, ya), (6.3, ya), c=PURPLE); el(ax, 'C', (6.3, ya), (7.8, ya), c=PURPLE); ln(ax, (7.8, ya), (9.0, ya), (9.0, ya - .1)); ln(ax, (3.7, yb), (4.3, yb), (4.3, b), (9.0, b)); el(ax, 'R', (9.0, ya), (9.0, b)); dots(ax, (2.1, ya), (3.7, yb))
    tx(ax, 6.2, 4.45, 'in series with the load', PURPLE, fs=20); tx(ax, 5.45, ya - .55, '$L_r$', PURPLE, fs=19); tx(ax, 7.05, ya - .62, '$C_r$', PURPLE, fs=19); tx(ax, 9.0, ya + .45, 'load', fs=17)
    th = np.linspace(0, 4 * PI, 1500); Q, x = 3, 1.12; i = sum(np.sin(h * th - np.arctan(Q * (h * x - 1 / h / x))) / h / np.hypot(1, Q * (h * x - 1 / h / x)) for h in range(1, 40, 2)); ax0(ax, 11.2, 2.15, 4.3, 1.5, '$v$', BLUE, 1.5); tx(ax, 11.05, 2.75, '$i$', RED, ha='right', fs=19); graph(ax, 11.2, .65, 4.2, 3, th, np.sign(np.sin(th + 1e-9)) * .85, BLUE, 2.4, y0=-1, y1=1); graph(ax, 11.2, .65, 4.2, 3, th, i / abs(i).max(), RED, 3, y0=-1, y1=1); tx(ax, 13.3, .25, 'the current is nearly a sine wave', INK, fs=18); return f
@fig('EE464/C11_kind_link')
def kind_link():
    f, ax = panelfig(); b, t = .5, 3.6; m = (b + t) / 2; src(ax, .95, b, t, '$V_s$'); panel(ax, 1.55, .1, 3.0, 4.0, TANK, PURPLE, lw=1.6); el(ax, 'L', (.95, t), (3.5, t), c=PURPLE); ln(ax, (.95, t), (1.7, t)); el(ax, 'C', (3.5, t), (3.5, b), c=PURPLE); ln(ax, (3.5, t), (7.5, t)); ln(ax, (.95, b), (7.5, b)); dots(ax, (3.5, t), (3.5, b)); ys = (m + .4, m, m - .4); X = (5.1, 6.3, 7.5)
    for k, x in enumerate(X):
        el(ax, 'S', (x, t), (x, ys[0]), k=.8); ln(ax, (x, ys[0]), (x, ys[2])); el(ax, 'S', (x, ys[2]), (x, b), k=.8); dots(ax, (x, t), (x, b), (x, ys[k])); p = [x] + [e for q in X[k + 1:] for e in (q - .15, q + .15)] + [8.75]
        for u, w in zip(p[::2], p[1::2]): ln(ax, (u, ys[k]), (w, ys[k]), c=PHASE[k])
        for q in X[k + 1:]: ax.add_patch(Arc((q, ys[k]), .3, .3, theta1=0, theta2=180, color=PHASE[k], lw=2.2, zorder=4))
    ax.add_patch(Circle((9.15, m), .62, fc='#eef0f3', ec=INK, lw=2.2, zorder=4)); tx(ax, 9.15, m, 'load', fs=15); tx(ax, 3.1, 4.55, 'in the dc link', PURPLE, fs=20); tx(ax, 2.25, 3.0, '$L_r$', PURPLE, fs=19); tx(ax, 3.0, m, '$C_r$', PURPLE, ha='right', fs=19); tx(ax, 3.95, m, '$v_C$', BLUE, ha='left', fs=18)
    d = .35; w = 2 * PI - 2 * np.arctan(d); T = w + 1.1; u = np.linspace(0, 3 * T, 3000); s = u % T; v = np.where(s < w, 1 - np.cos(s) + d * np.sin(s), 0); ax0(ax, 11.2, 1.1, 4.3, 2.6, '$v_C$', BLUE); fx, fy = graph(ax, 11.2, 1.1, 4.2, 2.6, u, v, BLUE, 3, y0=0, y1=2.25); ln(ax, (11.2, fy(1)), (15.4, fy(1)), c=GREY, lw=1.2, ls=(0, (4, 4))); tx(ax, 11.05, fy(1), '$V_s$', ha='right', fs=17)
    for k in range(3): ax.add_patch(Rectangle((fx(k * T + w), 1.1), fx(T) - fx(w), .22, fc=GREEN, ec='none', zorder=2))
    tx(ax, 13.3, .4, 'the inverter switches at zero voltage', GREEN, fs=18); print('min', v.min(), 'max', v.max()); return f

def mosfet(ax, x, b, t, name, side=1):
    m = (b + t) / 2; q = -side; k = .9; c = x + q * .42 * k; ln(ax, (x, t), (x, m + .32), (c, m + .32), lw=2); ln(ax, (c, m - .32), (x, m - .32), (x, b), lw=2); ln(ax, (c, m), (x, m), (x, m - .32), lw=2); [ln(ax, (c, m + z + .12), (c, m + z - .12), lw=2.6) for z in (.32, 0, -.32)]; poly(ax, [(c, m), (c - q * .24, m + .1), (c - q * .24, m - .1)], INK, INK, .5); g = c + q * .14; ln(ax, (g, m + .36), (g, m - .36), lw=2); ln(ax, (g, m - .32), (g + q * .36, m - .32), lw=2)
    d = x + side * .48; ln(ax, (x, m + .58), (d, m + .58), lw=2); ln(ax, (x, m - .58), (d, m - .58), lw=2); el(ax, 'D', (d, m - .58), (d, m + .58), lw=2, k=.75); tx(ax, g + q * .2, m + .2, name, fs=18, ha='right' if q < 0 else 'left')
@fig('EE464/C11_wpt_inverters')
def wpt_inverters():
    f, ax = canvas(16.6, 9.4, (-1.0, 25.6), (0, 13.9)); C = dict(a='#fbe3b5', b='#cfe5ee', c='#f9d3d3', d='#d6efd6')
    for n, X, Y, title in (('a', 0, 7.15, 'Class D half bridge'), ('b', 13.3, 7.15, 'Class D full bridge'), ('c', 0, 0, 'Class DE'), ('d', 13.3, 0, 'Class EF$_n$')):
        b, t = Y + 1.0, Y + 5.6; m = (b + t) / 2; L = lambda *p, **k: ln(ax, *[(X + u, v) for u, v in p], **k); E = lambda s, p, q, **k: el(ax, s, (X + p[0], p[1]), (X + q[0], q[1]), **k); w = 4.85
        panel(ax, X + 1.35, Y + .1, w - 1.15 + .15, 6.4, C[n]); panel(ax, X + 5.35, Y + .1, 2.95, 6.4, '#e6f0f5'); panel(ax, X + 8.75, Y + .1, 3.5, 6.4, '#fbeee4')
        tx(ax, X + 3.3, t + .55, title, fs=17, fontweight='bold'); tx(ax, X + 6.8, t + .55, 'resonant tank', fs=17); tx(ax, X + 10.35, t + .55, 'receiver', fs=17); tx(ax, X + .35, t + .5, f'({n})', fs=20, fontweight='bold')
        E('V', (.75, t), (.75, b), k=.9); tx(ax, X + .75, m + .18, '+', fs=13); tx(ax, X + .75, m - .18, '\u2212', fs=13); tx(ax, X + .18, m, '$V_{DC}$', BLUE, ha='right', fs=17); L((.75, b), (2.0, b)); ret = b; out = m
        if n != 'd': L((.75, t), (1.75, t))
        if n in 'ac':
            x = 3.2 if n == 'a' else 2.75; L((1.75, t), (x, t)); mosfet(ax, X + x, m, t, '$S_1$'); mosfet(ax, X + x, b, m, '$S_2$'); L((2.0, b), (5.6, b)); L((x, m), (5.6, m)); dots(ax, (X + x, m), (X + x, b))
            if n == 'c': E('C', (4.35, t), (4.35, m), k=.9); E('C', (4.35, m), (4.35, b), k=.9); L((x, t), (4.35, t)); dots(ax, (X + 4.35, m), (X + 4.35, b), (X + x, t)); tx(ax, X + 4.42, (m + t) / 2 + .6, '$C_{P1}$', fs=16, ha='left'); tx(ax, X + 4.42, (m + b) / 2 - .6, '$C_{P2}$', fs=16, ha='left')
        if n == 'b':
            for x, u, v, s in ((2.55, '$S_1$', '$S_2$', 1), (4.5, '$S_3$', '$S_4$', 1)): mosfet(ax, X + x, m, t, u, s); mosfet(ax, X + x, b, m, v, s); dots(ax, (X + x, t), (X + x, b)) if x < 3 else None
            L((1.75, t), (4.5, t)); L((2.0, b), (4.5, b)); L((2.55, m + .28), (4.33, m + .28)); ax.add_patch(Arc((X + 4.5, m + .28), .34, .34, theta1=0, theta2=180, color=INK, lw=2.2, zorder=4)); L((4.67, m + .28), (5.6, m + .28)); L((4.5, m - .28), (5.45, m - .28), (5.45, b), (5.6, b)); dots(ax, (X + 2.55, m + .28), (X + 4.5, m - .28)); out = m + .28
        if n == 'd':
            E('D', (.75, t), (1.75, t), k=.8); E('L', (1.75, t), (2.75, t), k=.85); tx(ax, X + 2.25, t - .4, '$L_D$', fs=16); L((2.75, t), (5.6, t)); mosfet(ax, X + 2.75, b, t - .9, '$S_1$'); L((2.75, t - .9), (2.75, t)); E('C', (3.95, t), (3.95, b), k=.85); tx(ax, X + 3.95, b + .75, '$C_1$', fs=16, bbox=dict(fc=C[n], ec='none', pad=1)); E('C', (4.75, t), (4.75, m + .3), k=.85); E('L', (4.75, m + .3), (4.75, b), k=1); tx(ax, X + 4.86, m + .55, '$C_2$', fs=16, ha='left'); tx(ax, X + 4.86, b + .5, '$L_2$', fs=16, ha='left'); L((2.0, b), (5.6, b)); dots(ax, *[(X + u, v) for u in (2.75, 3.95, 4.75) for v in (b, t)]); out = t
        E('C', (5.6, out), (7.7, out), k=.95); tx(ax, X + 6.65, out + (.65 if n != 'd' else -.65), '$C_P$', fs=18); y1, y0 = (m + 1.0, m - 1.3) if n != 'd' else (m + 1.0, m - 1.3)
        if out > y1: L((7.7, out), (7.7, y1))
        if out < y1: y1 = out
        y0 = y1 - 1.9 if y1 - 1.9 > b + .2 else b + .2; E('L', (7.7, y0), (7.7, y1), k=1.35); L((7.7, y0), (7.7, b), (5.6, b)); tx(ax, X + 7.3, (y0 + y1) / 2, '$L_P$', fs=18, ha='right')
        yy = (y0 + y1) / 2; s1, s0 = m + 1.5, m - 1.8; E('L', (9.35, s1), (9.35, s0), k=1.35); tx(ax, X + 9.75, (s0 + s1) / 2, '$L_S$', fs=18, ha='left'); E('C', (9.35, s1), (11.3, s1), k=.9); tx(ax, X + 10.3, s1 + .6, '$C_S$', fs=18); E('R', (11.3, s1), (11.3, s0)); L((11.3, s0), (9.35, s0)); tx(ax, X + 11.58, (s0 + s1) / 2, '$R_L$', fs=18, ha='left')
        ax.annotate('', (X + 9.15, yy + .75), (X + 7.95, yy + .75), arrowprops=dict(arrowstyle='<|-|>', connectionstyle='arc3,rad=-.45', color=PURPLE, lw=2, mutation_scale=15)); tx(ax, X + 8.53, yy + 1.35, '$M$', PURPLE, fs=20)
    return f
@fig('EE464/C11_zvs_question')
def zvs_question():
    """what the output filter sees: 20 V, 1 uH, 100 nF, 7 A, 200 kHz"""
    Vs, Lr, Cr, I, fs = 20., 1e-6, 100e-9, 7., 2e5; Z = (Lr / Cr) ** .5; w = 1 / (Lr * Cr) ** .5; t1 = Vs * Cr / I; t2 = t1 + (np.pi + np.arcsin(Vs / I / Z)) / w; i2 = I * np.cos(w * (t2 - t1)); t3 = t2 + (I - i2) * Lr / Vs; T = 1 / fs; print('t1 t2 t3 T', t1, t2, t3, T, 'Vo', Vs * (t1 / 2 + T - t3) / T)
    f, ax = canvas(13, 6.8, (0, 18), (0, 9.4)); b, t = 5.6, 8.6; el(ax, 'D', (2.2, b), (2.2, t)); tx(ax, 2.6, (b + t) / 2, '$D_1$', fs=20, ha='left'); ln(ax, (.5, t), (4.6, t)); ln(ax, (.5, b), (13.4, b)); term(ax, (.5, t), (.5, b)); tx(ax, .5, (b + t) / 2 + .1, 'from\nthe switch', GREY, fs=16)
    tx(ax, 4.1, t - .55, '+', BLUE); tx(ax, 4.1, (b + t) / 2, '$v_x$', BLUE, fs=23); tx(ax, 4.1, b + .55, '\u2212', BLUE); el(ax, 'L', (4.6, t), (7.4, t), k=1.2); tx(ax, 6.0, t + .65, '$L_o$', fs=21); ln(ax, (7.4, t), (13.4, t)); el(ax, 'C', (9.2, t), (9.2, b), k=1.15); tx(ax, 8.55, (b + t) / 2, '$C_o$', ha='right', fs=21); el(ax, 'R', (13.4, t), (13.4, b), k=1.15); tx(ax, 12.95, (b + t) / 2, '$R_L$', ha='right', fs=21); dots(ax, (2.2, t), (2.2, b), (9.2, t), (9.2, b)); tx(ax, 14.6, t - .55, '+', BLUE); tx(ax, 14.9, (b + t) / 2, '$V_o$ = ?', BLUE, fs=25); tx(ax, 14.6, b + .55, '\u2212', BLUE)
    p = [(0, Vs), (t1, 0), (t3, 0), (t3, Vs)]; P = [(q + k * T, v) for k in range(2) for q, v in p] + [(2 * T, Vs)]; P = np.array(P); arr(ax, (1.6, .9), (16.9, .9), INK, 1.4, 14); ln(ax, (1.6, .9), (1.6, 4.3), lw=1.4); fx, fy = graph(ax, 1.6, .9, 14.7, 2.5, P[:, 0], P[:, 1], BLUE, 3.4, y0=0, y1=Vs); ax.fill_between(fx(P[:, 0]), fy(P[:, 1]), .9, color=BLUE, alpha=.12, lw=0); tx(ax, 1.4, 4.1, '$v_x$', BLUE, ha='right', fs=23); tx(ax, 1.4, 3.4, '$V_s$', ha='right', fs=20); tx(ax, 17.1, .5, '$t$', fs=20)
    for q, s in ((0, '0'), (t1, '$t_1$'), (t3, '$t_3$'), (T, '$T$')): tx(ax, float(fx(q)) + (-.12 if q == 0 else .1 if q == t1 else 0), .42, s, fs=19)
    return f

"""EE464/05: the two motor drives as circuits with computed waveforms, pulse width and average"""
from C11_lib import *
PI = np.pi
def bridge6(ax, xs, yb, yt, taps, kind, c=INK):
    for x, y in zip(xs, taps):
        u, l = max(taps), min(taps); ln(ax, (x, l), (x, u))
        if kind == 'D': el(ax, 'D', (x, yb), (x, l)); el(ax, 'D', (x, u), (x, yt))
        else: igbt(ax, x, yb, l, k=.95); igbt(ax, x, u, yt, k=.95)
        dots(ax, (x, yb), (x, yt), (x, y))
def frame(title, ys=(5.05, 8.75)):
    f, ax = canvas(15.2, 8.6, (0, 19), (0, 10.75)); return f, ax
def axes(ax, x, y, w, h, name, c, yl=None):
    arr(ax, (x, y), (x + w + .25, y), INK, 1.4, 13); ln(ax, (x, y - h), (x, y + h), lw=1.4); tx(ax, x - .15, y + h * .72 if yl is None else yl, name, c, ha='right')
def rectifier():
    """400 V, 50 Hz... diode bridge, 540 V, L = 1.5 mH, C = 1 mF, 7.5 kW; returns angle, v_a, i_a, V_d of one steady period"""
    w = 2 * PI * 60; n = 6000; h = 1 / 60 / n; Vm = 400 * 2 ** .5 / 3 ** .5; L, C, R = 2e-3, 1e-3, 39.; vc, i = 540., 14.; out = []
    for k in range(42 * n):
        t = k * h * w; v = Vm * np.sin(t - np.array([0, 2 * PI / 3, 4 * PI / 3])); a, b = v.argmax(), v.argmin(); i = max(0, i + h * (v[a] - v[b] - vc) / L); vc += h * (i - vc / R) / C
        if k >= 40 * n: out.append((t - 40 * 2 * PI, v[0], i * (a == 0) - i * (b == 0), vc))
    return np.array(out).T
def right_half(ax, th, yb, yt, taps):
    xs = (10.6, 12.6, 14.6); bridge6(ax, xs, yb, yt, taps, 'T'); ln(ax, (7.6, yt), (xs[-1], yt)); ln(ax, (7.6, yb), (xs[-1], yb)); el(ax, 'C', (8.3, yt), (8.3, yb), k=1.15); dots(ax, (8.3, yt), (8.3, yb))
    tx(ax, 7.75, (yb + yt) / 2, '$V_d$', BLUE, ha='right', fs=21); tx(ax, 7.7, (yb + yt) / 2 + .8, '+', BLUE); tx(ax, 7.7, (yb + yt) / 2 - .8, '\u2212', BLUE)
    mx, my = 17.75, (yb + yt) / 2
    for k, (x, y, c) in enumerate(zip(xs, taps, PHASE)):
        for q in xs[k + 1:]: ax.add_patch(Arc((q, y), .34, .34, theta1=0, theta2=180, color=c, lw=2.4, zorder=4))
        p = [x] + [e for q in xs[k + 1:] for e in (q - .17, q + .17)] + [mx]
        for a, b in zip(p[::2], p[1::2]): ln(ax, (a, y), (b, y), c=c, lw=2.4)
    ax.add_patch(Circle((mx, my), 1.0, fc='#eef0f3', ec=INK, lw=2.4, zorder=5)); tx(ax, mx, my + .1, 'AC\nmotor', fs=17)
    t = np.linspace(0, 4 * PI, 24000); f1 = lambda s: (.9 * np.sin(t / 2 * 1.0 + 0 - s) > tri(t / 2, 15)).astype(float); v = f1(0) - f1(2 * PI / 3); axes(ax, 11.6, 1.55, 5.6, 1.05, '$v_{AB}$', BLUE); graph(ax, 11.6, .55, 5.6, 2, t, v, BLUE, 1.7, y0=-1, y1=1); graph(ax, 11.6, .55, 5.6, 2, t, .9 * 3 ** .5 / 2 * np.sin(t / 2 + PI / 6), INK, 2.4, y0=-1, y1=1)
def dc(ax, vd, t):
    axes(ax, 7.0, .75, 3.1, 0, '', BLUE); ln(ax, (7.0, .75), (7.0, 2.75), lw=1.4); graph(ax, 7.0, .75, 3.0, 1.8, t, vd, BLUE, 2.8, y0=0, y1=600); tx(ax, 6.85, 2.45, '$V_d$', BLUE, ha='right')
@fig('EE464/C11_drive_one_way')
def one_way():
    f, ax = frame(''); yb, yt, taps = 4.7, 9.3, (7.5, 7.0, 6.5); xs = (3.2, 4.5, 5.8)
    panel(ax, 2.35, 4.4, 4.2, 5.25); panel(ax, 7.0, 4.4, 2.0, 5.25, '#eaf0f8'); panel(ax, 9.45, 4.4, 6.3, 5.25)
    for x, s in ((4.45, 'Diode rectifier'), (8.0, 'DC link'), (12.6, 'Switch-mode inverter')): tx(ax, x, 10.15, s, fs=20)
    bridge6(ax, xs, yb, yt, taps, 'D'); ln(ax, (xs[0], yt), (7.7, yt)); ln(ax, (xs[0], yb), (7.7, yb))
    for x, y, c in zip(xs, taps, PHASE):
        ln(ax, (1.7, y), (x, y), c=c, lw=2.4); term(ax, (1.7, y))
    tx(ax, .85, 7.0, '60 Hz\nac', fs=19); right_half(ax, 0, yb, yt, taps)
    t, va, ia, vd = rectifier(); axes(ax, 1.5, 1.55, 3.6, 1.05, '$v_a$', GREY, 2.35); tx(ax, 1.35, 1.75, '$i_a$', RED, ha='right'); graph(ax, 1.5, .55, 3.6, 2, t, va / va.max(), GREY, 2, y0=-1, y1=1); graph(ax, 1.5, .55, 3.6, 2, t, ia / abs(ia).max(), RED, 2.6, y0=-1.15, y1=1.15); dc(ax, vd, t); print('Vd', vd.min(), vd.max(), 'Ipk', abs(ia).max())
    for x, s in ((3.2, 'grid current in two humps'), (8.5, 'stiff dc voltage'), (14.3, 'new frequency and amplitude')): tx(ax, x, .08, s, GREY, fs=16)
    arr(ax, (1.0, 3.75), (17.6, 3.75), PURPLE, 5, 30); tx(ax, 9.3, 3.35, 'power, one direction only', PURPLE, fs=18, va='center'); return f
@fig('EE464/C11_drive_two_way')
def two_way():
    f, ax = frame(''); yb, yt, taps = 4.7, 9.3, (7.5, 7.0, 6.5); xs = (2.75, 4.4, 6.05)
    panel(ax, 1.95, 4.4, 5.05, 5.25); panel(ax, 7.1, 4.4, 1.95, 5.25, '#eaf0f8'); panel(ax, 9.45, 4.4, 6.3, 5.25)
    for x, s in ((4.45, 'Switch-mode converter'), (8.1, 'DC link'), (12.6, 'Switch-mode converter')): tx(ax, x, 10.15, s, fs=20)
    bridge6(ax, xs, yb, yt, taps, 'T'); ln(ax, (xs[0], yt), (7.7, yt)); ln(ax, (xs[0], yb), (7.7, yb))
    for k, (x, y, c) in enumerate(zip(xs, taps, PHASE)):
        for q in xs[:k]: ax.add_patch(Arc((q, y), .34, .34, theta1=0, theta2=180, color=c, lw=2.4, zorder=4))
        el(ax, 'L', (.35, y), (1.75, y), c=c, k=.75); p = [1.75] + [e for q in xs[:k] for e in (q - .17, q + .17)] + [x]
        for a, b in zip(p[::2], p[1::2]): ln(ax, (a, y), (b, y), c=c, lw=2.4)
        term(ax, (.35, y))
    tx(ax, .75, 8.55, '60 Hz\nac', fs=19); right_half(ax, 0, yb, yt, taps)
    t = np.linspace(0, 4 * PI, 800); axes(ax, 1.5, 1.55, 3.9, 1.05, '$v_a$', GREY, 2.35); tx(ax, 1.35, 1.75, '$i_a$', RED, ha='right'); graph(ax, 1.5, .55, 3.9, 2, t, np.sin(t), GREY, 2, y0=-1, y1=1); g = t <= 2 * PI; graph(ax, 1.5, .55, 3.9, 2, t[g], .65 * np.sin(t[g]), RED, 2.8, x0=0, x1=4 * PI, y0=-1, y1=1); graph(ax, 1.5, .55, 3.9, 2, t[~g], -.65 * np.sin(t[~g]), GREEN, 2.8, x0=0, x1=4 * PI, y0=-1, y1=1); ln(ax, (3.45, .4), (3.45, 2.75), c=GREY, lw=1.2, ls=(0, (4, 4)))
    tx(ax, 2.5, .08, 'motoring', RED, fs=16); tx(ax, 4.45, .08, 'braking', GREEN, fs=16); dc(ax, 0 * t + 560, t)
    for x, s in ((8.5, 'controlled dc voltage'), (14.3, 'new frequency and amplitude')): tx(ax, x, .08, s, GREY, fs=16)
    arr(ax, (1.0, 3.95), (17.6, 3.95), RED, 4, 26); arr(ax, (17.6, 3.5), (1.0, 3.5), GREEN, 4, 26); tx(ax, 9.3, 3.12, 'power in both directions', INK, fs=18); return f
@fig('EE464/C11_pwm_idea')
def pwm_idea():
    f, (a, b) = plt.subplots(2, 1, figsize=(9.4, 7.2), gridspec_kw=dict(hspace=.12, height_ratios=[1.35, 1])); mf, ma = 15, .85; t = np.linspace(0, 2 * PI, 60000); s = np.where(ma * np.sin(t) > tri(t, mf), 1., -1.)
    for x in (a, b): x.spines[:].set_visible(False); x.set_xticks([]); x.set_yticks([])
    a.fill_between(t, s, 0, color=BLUE, alpha=.13, lw=0); a.plot(t, s, color=BLUE, lw=1.8); axis(a, '', '$t$', x=(0, 2 * PI), y=(-1, 1), color=BLUE); a.text(-.08, 1.27, '$v_{Ao}$', color=BLUE, ha='right', va='center', fontsize=21); ymark(a, 1, r'$+V_d/2$'); ymark(a, -1, r'$-V_d/2$')
    e = np.arange(mf + 1) / mf * 2 * PI; m = [s[(t >= p) & (t < q)].mean() for p, q in zip(e[:-1], e[1:])]
    b.stairs(m, e, color=PURPLE, lw=3, baseline=None); b.fill_between(np.repeat(e, 2)[1:-1], np.repeat(m, 2), color=PURPLE, alpha=.13, lw=0); b.plot(t, ma * np.sin(t), color=INK, lw=2, ls=(0, (5, 3))); axis(b, '', '$t$', x=(0, 2 * PI), y=(-1, 1)); b.text(3.5, .72, 'average over each switching period', color=PURPLE, fontsize=19, va='center'); b.text(3.5, .4, 'dashed: the wanted voltage', fontsize=19, va='center')
    k = 4
    for x in (a, b): [x.axvline(q, color=GREY, lw=1.1, ls=(0, (4, 4)), zorder=0) for q in e[k:k + 2]]
    return f

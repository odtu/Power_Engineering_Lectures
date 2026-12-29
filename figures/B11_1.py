"""EE463/06 Power Semiconductor Devices: diode and thyristor"""
from kit import *
G = dict(color=GREY, lw=1.2, ls=(0, (5, 4)))
def _ann(ax, text, xy, xt, color=INK, **k): note(ax, text, xy, xt, color=color, **k)

@fig('EE463/B11_diode_parameters')
def diode_parameters():
    """one switching period of a practical diode; the four data-sheet values are marked on it"""
    V0, R, Vr, Irr = .55, .28, 2.4, .75
    t = np.linspace(0, 6, 6000); i = np.interp(t, [0, 1, 1.12, 3.6, 4.0, 4.25, 6], [0, 0, 1, 1.55, -Irr, 0, 0]); j = t > 4.0; i[j] = -Irr * np.exp(-(t[j] - 4.0) / .14)
    v = np.where(t < 1, -Vr, V0 + R * i); r = (t > 1) & (t < 1.35); v[r] += .55 * np.sin(np.pi * (t[r] - 1) / .35); j = t >= 4.0; v[j] = -Vr + (Vr + V0 - R * Irr) * np.exp(-(t[j] - 4.0) / .09)
    f, (a, b) = waves(2, w=8.4, h=3.3, ratios=[1.5, 1]); a.plot(t, v, color=BLUE); b.plot(t, i, color=RED); a.axhline(-3.3, xmin=.02, xmax=.93, color=PURPLE, lw=1.6, ls=(0, (5, 3)))
    a.set_ylim(-3.7, 1.8); axis(a, '$v$', '$t$', x=(0, 6), y=(-3.7, 1.5)); axis(b, '$i$', '$t$', x=(0, 6), y=(-1, 1.7)); shade(b, t[t > 3.6], np.minimum(i[t > 3.6], 0))
    _ann(a, 'forward voltage and\non-resistance: $V_0 + R_{on}\\,i$', (2.6, .92), (2.75, 2.15), BLUE); a.text(.15, -3.2, 'breakdown voltage', color=PURPLE, va='bottom'); a.text(5.0, -2.25, 'blocking', color=BLUE, ha='center', va='bottom')
    _ann(a, 'forward recovery', (1.2, 1.0), (1.55, -1.1), GREY, ha='left'); _ann(b, 'reverse recovery', (4.12, -.3), (4.75, -.72), RED, ha='left'); return f

def _strip(ax, x, y, w, h, c, s, col=INK): ax.add_patch(Rectangle((x, y), w, h, fc=c, ec=INK, lw=1.5)); ax.text(x + w / 2, y + h + .16, s, ha='center', va='bottom', color=col)
@fig('EE463/B11_pn_schottky')
def pn_schottky():
    """pn diode with stored holes, Schottky diode without; below their turn-off currents, solved with 10 A, 200 A/us and 60 V"""
    f = plt.figure(figsize=(9.4, 6.6)); g = f.add_gridspec(2, 2, height_ratios=[1, 1.45], hspace=.12, wspace=.12); rng = np.random.default_rng(4)
    for c, name in enumerate(('pn diode', 'Schottky diode')):
        a = f.add_subplot(g[0, c]); a.set_xlim(-.1, 6.1); a.set_ylim(-.5, 3); a.set_aspect('equal'); a.axis('off'); a.set_title(name, fontsize=19, fontweight='bold', color=INK, pad=4)
        if c == 0: _strip(a, 0, 0, 1.2, 1.6, '#f9dfe2', 'p')
        else: _strip(a, 0, 0, 1.2, 1.6, STEEL_SIDE, 'metal')
        _strip(a, 1.2, 0, 3.4, 1.6, '#eef3fb', '$n^-$'); _strip(a, 4.6, 0, 1.4, 1.6, '#cfdcf2', '$n$')
        P = [(1.6 + .52 * k + rng.uniform(-.08, .08), y + rng.uniform(-.1, .1)) for k in range(6) for y in (.33, .82, 1.28)]
        for k, (x, y) in enumerate(P):
            hole = c == 0 and k % 2 == 0
            if c and k % 3 != (k // 3) % 3: continue
            a.add_patch(Circle((x, y), .14, fc='white', ec=RED if hole else BLUE, lw=1.5)); a.text(x, y - .015, '+' if hole else '\u2212', ha='center', va='center', fontsize=12, color=RED if hole else BLUE)
        a.text(2.9, -.18, 'stored holes and electrons' if c == 0 else 'electrons only', ha='center', va='top', fontsize=16, color=RED if c == 0 else BLUE)
    b = f.add_subplot(g[1, :]); I, k, V, h = 10., 200e6, 60., 1e-10; t = np.arange(-60e-9, 400e-9, h)
    tau = 250e-9; q = I * tau; i = np.where(t < 0, I, I - k * t); n = np.searchsorted(t, 0)      # charge-control model: q must be zero before the diode blocks
    while q > 0: q += h * (i[n] - q / tau); n += 1
    Irr = -i[n]; i[n:] = -Irr * np.exp(-(t[n:] - t[n]) / 20e-9)
    L, C, R = V / k, 400e-12, 22.; s = np.where(t < 0, I, I - k * t); m = np.searchsorted(t, I / k); y, u = 0., 0.                # Schottky: only the junction capacitance is charged
    for z in range(m, len(t)): y += h * (V - u - R * y) / L; u += h * y / C; s[z] = -y
    print('pn Irr %.1f A, Schottky peak %.1f A' % (Irr, s.min()))
    b.spines[:].set_visible(False); b.set_xticks([]); b.set_yticks([]); T = t * 1e9; b.plot(T, i, color=RED); b.plot(T, s, color=BLUE); shade(b, T[T > 50], np.minimum(i[T > 50], 0)); axis(b, '$i$', '$t$', x=(-60, 330), y=(-Irr - 1, 12))
    b.text(-52, 10.6, '10 A', va='bottom'); _ann(b, 'pn: $Q_{rr}$ is removed', (118, -11), (215, -10), RED, ha='left'); _ann(b, 'Schottky: only the junction capacitance', (62, -1.4), (110, 6), BLUE, ha='left'); return f

@fig('EE463/B11_loss_trends')
def loss_trends():
    """conduction loss over current, total loss over frequency"""
    f, (a, b) = plt.subplots(2, 1, figsize=(7.4, 7.2), gridspec_kw=dict(hspace=.5)); I = np.linspace(0, 60, 200)
    a.plot(I, I * 1 + .01 * I ** 2, color=ORANGE); a.plot(I, I, color=GREY, lw=1.6, ls=(0, (5, 4))); a.set_xlabel('Current (A)'); a.set_ylabel('Conduction loss (W)'); a.text(47, 41, '$V_0\\,I$', color=GREY); a.text(36, 63, '$V_0\\,I + R_{on}I^2$', color=ORANGE, ha='right')
    fs = np.linspace(0, 100, 10); Pc = 28
    for E, n, c in ((.2, 'fast: 0.2 mJ', GREEN), (.6, 'slow: 0.6 mJ', RED)): b.plot(fs, Pc + E * fs, color=c); b.text(97, Pc + E * 97 + 3, n, color=c, ha='right', va='bottom', rotation=0)
    b.fill_between(fs, 0, Pc, color=ORANGE, alpha=.25, lw=0); b.text(50, 13, 'conduction loss', color=ORANGE, ha='center', va='center'); b.set_xlabel('Switching frequency (kHz)'); b.set_ylabel('Total loss (W)'); b.set_ylim(0, 110); b.set_xlim(0, 100); a.set_xlim(0, 60); a.set_ylim(0, 100)
    for q in (a, b): q.spines[['top', 'right']].set_visible(False); q.grid(color=SOFT); q.set_axisbelow(True)
    return f

@fig('EE463/B11_diode_linear')
def diode_linear():
    """forward characteristic of a power diode and the straight line V0 + Ron i that replaces it"""
    i = np.linspace(1e-6, 62, 4000); v = .046 * np.log(i / 1e-6 + 1) * 1.02 + .0091 * i; k = np.polyfit(i[(i > 15) & (i < 60)], v[(i > 15) & (i < 60)], 1); R, V0 = k; print('V0', V0, 'Ron', R)
    f, a = plot(7.4, 4.6, 'Forward voltage (V)', 'Forward current (A)'); a.plot(v, i, color=BLUE); a.plot([V0, V0 + R * 62], [0, 62], color=RED, lw=2, ls=(0, (6, 3))); a.set_xlim(0, 1.9); a.set_ylim(0, 65)
    a.annotate('$V_0$', (V0, 0), (V0 + .1, 1.2), color=RED, fontsize=21); a.text(1.08, 37, 'slope $1/R_{on}$', color=RED, ha='right'); a.text(.62, 9, 'real diode', color=BLUE, ha='right'); return f
@fig('EE463/B11_diode_model')
def diode_model():
    d = circuit(fontsize=20); d += elm.Dot(open=True).at((0, 0)).label('A', loc='left'); d += elm.Line().at((0, 0)).to((.6, 0)); w = elm.Line().at((.6, 0)).to((1.6, 0)); d += w; d += elm.CurrentLabelInline(direction='in', start=True, ofst=-.6).at(w).label('$i$', color=RED).color(RED)
    d += elm.Diode().endpoints((1.6, 0), (3.6, 0)).label('ideal'); d += elm.SourceV().endpoints((5.6, 0), (3.6, 0)).label('$V_0$', color=BLUE, loc='bottom'); d += elm.Resistor().endpoints((5.6, 0), (8, 0)).label('$R_{on}$'); d += elm.Line().at((8, 0)).to((8.8, 0)); d += elm.Dot(open=True).at((8.8, 0)).label('K', loc='right')
    return d

@fig('EE463/B11_recovery_loss')
def recovery_loss():
    """turn-on of the transistor against a diode with recovery: 400 V, 20 A, 500 A/us, Qrr = 300 nC"""
    V, I, k, Q = 400, 20, 500e6, 300e-9; trr = np.sqrt(2 * Q / k); Irr = k * trr; tr = I / k; E = V * (I * trr + Q); print('trr ns', trr * 1e9, 'Irr', Irr, 'E uJ', E * 1e6, 'P50k', E * 5e4)
    x = [-20, 0, tr * 1e9, (tr + trr) * 1e9, (tr + trr) * 1e9 + 6, (tr + trr) * 1e9 + 26, 140]; t = np.linspace(-20, 140, 8000); i = np.interp(t, x, [0, 0, I, I + Irr, I, I, I]); v = np.interp(t, x, [V, V, V, V, V * .77, 4, 4])
    f, (a, b, c) = plt.subplots(3, 1, figsize=(8, 7.4), sharex=True, gridspec_kw=dict(hspace=.24, height_ratios=[1.15, .8, 1])); a.plot(t, i, color=RED); d = I - i; a.plot(t, d, color=GREEN, lw=2.2); b.plot(t, v, color=BLUE); c.plot(t, v * i / 1e3, color=ORANGE); m = (t >= x[2]) & (t <= x[3])
    shade(c, t, v * i / 1e3, color=ORANGE, alpha=.15); shade(c, t[m], (v * i / 1e3)[m], color=ORANGE, alpha=.45); shade(a, t[m], i[m], I, color=RED, alpha=.25); a.axhline(0, color=INK, lw=1); a.set_ylabel('Current (A)'); b.set_ylabel('$v$ (V)', color=BLUE); c.set_ylabel('$p$ (kW)', color=ORANGE); c.set_xlabel('Time (ns)')
    for q in (a, b, c):
        q.spines[['top', 'right']].set_visible(False); q.grid(color=SOFT); q.set_axisbelow(True); q.set_xlim(-20, 140)
        for z in x[2:4]: q.axvline(z, color=GREY, lw=1.1, ls=(0, (4, 4)))
    a.text(x[3] + 8, 31, '$I_o + I_{rr}$', color=RED); a.text(112, 22, 'transistor', color=RED, ha='center'); a.text(112, 3, 'diode', color=GREEN, ha='center'); a.text(x[2] + 27, 21.6, '$Q_{rr}$', color=RED, ha='center', fontsize=16); a.set_ylim(-21, 43); dim(a, x[2], x[3], -9, '', above=True); a.text(x[2] + 8, -11, '$t_{rr}$', ha='center', va='top'); b.set_ylim(0, 460); c.set_ylim(0, 17); return f

def _head(d, a, b, z=.26, color=INK):
    a, b = np.array(a, float), np.array(b, float); u = (b - a) / np.hypot(*(b - a)); n = np.array([-u[1], u[0]]); e = elm.Element(); e.segments.append(schemdraw.segments.SegmentPoly([tuple(b), tuple(b - z * u + .45 * z * n), tuple(b - z * u - .45 * z * n)], fill=color, color=color)); d.add(e.at((0, 0)).theta(0))
def _bjt(d, x, y, s, pnp):
    """transistor with its base bar at (x, y), collector and emitter leads at x + s*.9; the emitter is on top for pnp, at the bottom for npn"""
    L = lambda a, b: d.add(elm.Line().at(a).to(b)); L((x, y - .55), (x, y + .55)); X = x + s * .9
    for k in (1, -1): L((x, y + k * .22), (X, y + k * .75))
    if pnp: _head(d, (X, y + .75), (x + s * .12, y + .29))
    else: _head(d, (x, y - .22), (x + s * .75, y - .66))
    return (X, y + .75), (X, y - .75)
@fig('EE463/B11_thyristor_latch')
def thyristor_latch():
    """two-transistor model with the junction capacitance: Q1 (pnp) feeds the base of Q2 (npn) and Q2 the base of Q1"""
    d = circuit(fontsize=21); S = PURPLE; ln = lambda *p: [d.add(elm.Line().at(a).to(b)) for a, b in zip(p[:-1], p[1:])]
    e1, c1 = _bjt(d, 1.1, 5, -1, True); c2, e2 = _bjt(d, 1.4, 2.4, 1, False); xl, xr = e1[0], c2[0]                         # Q1 left with its base to the right, Q2 right with its base to the left
    ln((1.1, 5), (xr, 5), c2); ln(c1, (xl, 2.4), (1.4, 2.4))
    def run(a, b, n, loc=None):
        ln(a, b); a, b = np.array(a), np.array(b); u = (b - a) / np.hypot(*(b - a)); m = (a + b) / 2; _head(d, m - .2 * u, m + .17 * u, .34, RED); q = m + ((-.35, 0) if u[0] == 0 else (0, .42)); d.add(elm.Label().at(tuple(q)).label(n, color=RED, halign='right' if u[0] == 0 else 'center', valign='center'))
    run((xl, 7.4), e1, '$I_A$'); run((-2.2, 2.4), (xl, 2.4), '$I_G$'); run(e2, (xr, 0), '$I_K$'); d += elm.Dot().at((xl, 2.4)); d += elm.Dot().at((xr, 5))
    for p, n, l in (((xl, 7.5), 'A', 'top'), ((-2.3, 2.4), 'G', 'left'), ((xr, -.1), 'K', 'bottom')): d += elm.Dot(open=True).at(p).label(n, loc=l)
    d += elm.Label().at((-.25, 5)).label('$Q_1$, $\\alpha_1$', halign='right', valign='center'); d += elm.Label().at((2.75, 2.4)).label('$Q_2$, $\\alpha_2$', halign='left', valign='center')
    d += elm.Line().at((xr, 5)).to((4.6, 5)).color(S); d += elm.Capacitor().endpoints((4.6, 5), (4.6, 3.6)).color(S).label('$C_J$', loc='bottom', color=S); ln2 = elm.Line().at((4.6, 3.6)).to((xl, 3.6)).color(S); d += ln2; d += elm.Dot().at((xl, 3.6)).color(S)
    return d

@fig('EE463/B11_thyristor_pulse')
def thyristor_pulse():
    """gate pulse with an inductive load: 100 V, 10 mH, latching current 150 mA; too short and long enough"""
    V, L, IL, IH = 100, 10e-3, .15, .08; f, axs = plt.subplots(2, 2, figsize=(9.6, 5.6), sharex=True, sharey='row', gridspec_kw=dict(height_ratios=[.55, 1.6], hspace=.18, wspace=.12)); t = np.linspace(-6, 40, 5000)
    for c, tp in enumerate((8, 22)):
        a, b = axs[:, c]; i = np.where(t > 0, V / L * t * 1e-6, 0); j = t > tp
        if c == 0: i[j] = V / L * tp * 1e-6 * np.exp(-(t[j] - tp) / 2.5)
        a.plot(t, ((t > 0) & (t < tp)) * 1., color=GREEN); b.plot(t, i * 1e3, color=RED); b.axhline(IL * 1e3, **G); b.axhline(IH * 1e3, color=LIGHT, lw=1.2, ls=(0, (2, 3)))
        if c == 0: b.text(39, IL * 1e3 + 6, 'latching current $I_L$', color=GREY, ha='right'); b.text(39, IH * 1e3 + 6, 'holding current $I_H$', color=GREY, ha='right')
        a.set_title(('Pulse too short: falls back', 'Long enough: stays on')[c], fontsize=18, fontweight='bold', color=(RED, GREEN)[c], pad=10); a.set_yticks([]); b.set_xlabel('Time (µs)')
        for q in (a, b): q.spines[['top', 'right']].set_visible(False)
    axs[0, 0].set_ylabel('$i_G$', color=GREEN, rotation=0, labelpad=18, va='center'); axs[1, 0].set_ylabel('$i_A$ (mA)', color=RED); axs[1, 0].set_ylim(0, 330); axs[0, 0].set_ylim(0, 1.25); axs[1, 0].set_xlim(-6, 40); return f

@fig('EE463/B11_thyristor_junctions')
def thyristor_junctions():
    """which junction blocks in the three states"""
    f, ax = canvas(10.2, 7, (-.6, 13.4), (-1.5, 8.6)); hot, cold = '#f9dfe2', '#dfe8f6'
    for k, (name, sA, sK, block, c) in enumerate((('Reverse blocking', '\u2212', '+', (1, 3), INK), ('Forward blocking', '+', '\u2212', (2,), INK), ('Forward conducting', '+', '\u2212', (), GREEN))):
        x = .7 + 4.5 * k; hs = [1.0, 2.2, .9, .8]; y = 6.3
        for z, (h, n) in list(enumerate(zip(hs, 'PNPN'))): hs[z] = (y - h, h, n); y -= h
        for y0, h, n in hs[::-1]: solid(ax, [(x, y0), (x + 1.9, y0), (x + 1.9, y0 + h), (x, y0 + h)], depth=(.55, .38), fc=hot if n == 'P' else cold, top=hot, side='#ecc3c9' if n == 'P' else '#b9cbe8', lw=1.4)
        for y0, h, n in hs: ax.text(x + .35, y0 + h / 2, n, ha='center', va='center', zorder=9, fontsize=18)
        for j, (y0, h, n) in enumerate(hs[:3], 1):
            on = j in block; ax.text(x - .16, y0, '$J_%d$' % j, ha='right', va='center', color=RED if on else GREY, fontsize=18)
            if on:
                w = .75 if j != 3 else .2; dn = w if hs[j][2] == 'N' else w * .25; up = w * .25 if hs[j][2] == 'N' else w
                ax.add_patch(Rectangle((x, y0 - dn), 1.9, up + dn, fc='#8a8f99', alpha=.55, lw=0, zorder=5)); ax.plot([x, x + 1.9], [y0, y0], color=RED, lw=3, zorder=6)
        if not block:
            for q in (.75, 1.15, 1.55): ax.annotate('', (x + q, 1.55), (x + q, 6.15), arrowprops=dict(arrowstyle='-|>', color=RED, lw=2, mutation_scale=15, shrinkA=0, shrinkB=0), zorder=9)
        X = x + 1.2; ax.plot([X, X], [6.6, 7.2], color=INK, lw=2.2, zorder=1); ax.plot([x + .95] * 2, [1.4, .8], color=INK, lw=2.2, zorder=1); ax.text(X + .2, 7.15, 'A  (%s)' % sA, va='center', color=BLUE); ax.text(x + 1.15, .85, 'K  (%s)' % sK, va='center', color=BLUE); ax.text(x + 1.2, 8.2, name, ha='center', va='center', fontweight='bold', fontsize=18, color=c)
        ax.text(x + 1.1, .05, ('$J_1$ holds the voltage', '$J_2$ holds the voltage', 'full of carriers: 1 to 2 V')[k], ha='center', va='center', color=RED if block else GREEN)
    return f

@fig('EE463/B11_thyristor_turnoff')
def thyristor_turnoff():
    """commutation of a thyristor: reverse voltage for longer and shorter than tq"""
    f, axs = plt.subplots(2, 2, figsize=(9.6, 5.8), sharex=True, gridspec_kw=dict(hspace=.12, wspace=.2, height_ratios=[1, 1.35])); t = np.linspace(0, 10, 5000)
    for c, tc in enumerate((4.2, 1.7)):
        a, b = axs[:, c]; z = 2.5; i = np.interp(t, [0, 1, z, z + .3, z + .55, 10], [1, 1, -.02, -.22, 0, 0]); v = np.interp(t, [0, z + .28, z + .42, z + tc, z + tc + 2.0, 10], [.05, .05, -.55, -.55, 1, 1]); fire = z + tc + .95
        if c: j = t > fire; v[j] = np.maximum(.05, v[j] * 0 + np.interp(fire, t, v) * np.exp(-(t[j] - fire) / .12)); i[j] = np.minimum(1, (t[j] - fire) * 1.1)
        a.plot(t, i, color=RED); b.plot(t, v, color=BLUE); axis(a, '$i_A$', '$t$', x=(0, 10), y=(-.25, 1.1)); axis(b, '$v_{AK}$', '$t$', x=(0, 10), y=(-.6, 1.1)); dim(b, z + .3, z + tc + .7, -.75, '', color=PURPLE); b.text(z + .3 + (tc + .4) / 2, -.8, '> $t_q$' if c == 0 else '< $t_q$', color=PURPLE, ha='center', va='top')
        a.set_title(('Enough time: blocks', 'Too early: conducts again')[c], fontsize=18, fontweight='bold', color=(GREEN, RED)[c], pad=8)
        for q in (a, b): q.spines[:].set_visible(False); q.set_xticks([]); q.set_yticks([])
        b.set_ylim(-1.05, 1.4)
        if c == 0: b.text(z + tc + 1.75, .35, '$dv/dt$', color=BLUE)
    return f

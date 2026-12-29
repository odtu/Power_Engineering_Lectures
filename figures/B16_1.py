from B16_h import *
VS = 230.; WL = 2 * pi * 50

@fig('EE463/B16_applications')
def applications():
    """where thyristor converters stand: HVDC, dc drive, traction, welding"""
    f, ax = canvas(10, 9.4, (0, 10), (0, 9.4)); xc = 3.1
    ys = (8.3, 5.95, 3.6, 1.2); names = ('HVDC transmission', 'DC motor drive', 'Traction substation', 'Welding'); vals = ('some 100 kV, up to GW', 'some 100 V, up to MW', '750 V to 3 kV', '20 to 40 V, some 100 A')
    for y, n, v in zip(ys, names, vals):
        ax.text(0, y + .95, n, fontsize=19, fontweight='bold', va='center'); ax.text(9.9, y + .95, v, color=GREY, ha='right', va='center')
        acsrc(ax, .5, y); wire(ax, (.88, y), (xc - .5, y)); thybox(ax, xc, y)
    y = ys[0]                                                     # HVDC: line with towers and a second converter
    for s in (.28, -.28): wire(ax, (xc + .5, y + s), (6.9, y + s), color=BLUE)
    thybox(ax, 7.4, y); wire(ax, (7.9, y), (9.1, y)); acsrc(ax, 9.48, y); ax.text(5.25, y, 'long dc line', color=BLUE, ha='center', va='center')
    y = ys[1]
    for s in (.28, -.28): wire(ax, (xc + .5, y + s), (6, y + s), (6, y + np.sign(s) * .5) if 0 else (6.05, y + s), color=BLUE)
    ax.add_patch(Circle((6.55, y), .58, fc='white', ec=INK, lw=2.2, zorder=3)); ax.text(6.55, y, 'M', ha='center', va='center', fontsize=20, zorder=4)
    cylinder(ax, 7.13, 8.3, y, .1); ax.text(8.6, y, 'speed\nand torque', va='center', color=GREY)
    y = ys[2]; wire(ax, (xc, y + .5), (xc, y + .62), (9.6, y + .62), color=BLUE); wire(ax, (xc, y - .5), (xc, y - .75), (9.6, y - .75), color=INK, lw=3.4)
    ax.add_patch(FancyBboxPatch((5.7, y - .52), 3, .72, boxstyle='round,pad=0,rounding_size=.16', fc=STEEL, ec=INK, lw=1.8, zorder=3)); [ax.add_patch(Rectangle((q, y - .17), .42, .25, fc='white', ec=INK, lw=1.2, zorder=4)) for q in np.arange(5.95, 8.4, .6)]
    [ax.add_patch(Circle((q, y - .6), .13, fc=INK, ec=INK, zorder=4)) for q in (6.1, 6.5, 7.9, 8.3)]; wire(ax, (7.0, y + .2), (7.3, y + .4), (7.05, y + .62), color=INK, lw=1.8)
    y = ys[3]; wire(ax, (xc + .5, y + .28), (4.4, y + .28), color=RED); t = np.linspace(0, 4 * pi, 200); ax.plot(4.4 + 1.6 * t / t[-1], y + .28 + .16 * abs(np.sin(t)), color=INK, lw=2.2); wire(ax, (6, y + .28), (7.6, y + .28), color=RED); ax.text(5.2, y + .02, '$L$', ha='center', va='top')
    ax.add_patch(Polygon([(7.5, y + .4), (7.7, y + .4), (7.7, y - .1), (7.6, y - .28), (7.5, y - .1)], fc=GREY, ec=INK, lw=1.4, zorder=3)); wire(ax, (xc + .5, y - .28), (4.0, y - .28), (4.0, y - .8), (6.6, y - .8), color=RED); solid(ax, [(6.6, y - .95), (8.6, y - .95), (8.6, y - .6), (6.6, y - .6)], depth=(.35, .18))
    for a in np.radians([215, 245, 270, 295, 325]): ax.plot([7.6 + .05 * np.cos(a), 7.6 + .27 * np.cos(a)], [y - .3 + .05 * np.sin(a), y - .3 + .27 * np.sin(a)], color=ORANGE, lw=2.2, zorder=6)
    ax.text(8.0, y - .2, 'arc', color=ORANGE, va='center'); return f

def vd1(t, a):
    """output of the bridge with constant current: t in rad from the zero crossing of v_s"""
    return np.sin((t - a) % pi + a)

@fig('EE463/B16_average_cases')
def average_cases():
    """mean value of v_d for three firing angles"""
    f, ax = bare(9.6, 8.6, (-1.3, 11.0), (-7.9, 1.65)); t = np.linspace(0, 3 * pi, 6000); H = 2.95
    for k, (a, n) in enumerate(((0, r'$\alpha=0$'), (45, r'$\alpha=45^\circ$'), (135, r'$\alpha=135^\circ$'))):
        y = -k * H - (.35 if k == 2 else 0); v = vd1(t, a * DEG); m = 2 / pi * np.cos(a * DEG); p = v > 0
        ax.fill_between(t, y, y + v, where=p, color=BLUE, alpha=.16, lw=0); ax.fill_between(t, y, y + v, where=~p, color=RED, alpha=.2, lw=0)
        ax.plot(t, y + v, color=BLUE); dots(ax, 0, 3 * pi, y + m, GREEN); tax(ax, 0, 9.9, y, zero=False); lab(ax, -.2, y, '0', ha='right'); lab(ax, -.2, y + (1.0 if k < 2 else .55), n, ha='right', fontsize=18)
        lab(ax, 3 * pi + .12, y + m, '$%.2f\\,V_s$' % (R2 * m), GREEN, ha='left', bbox=dict(fc='white', ec='none', pad=1))
    return f

@fig('EE463/B16_average_pulse')
def average_pulse():
    """one pulse of v_d with the limits of the integral"""
    a = 45 * DEG; t = np.linspace(0, 1.62 * pi, 4000); v = vd1(t, a); f, ax = bare(9, 5.6, (-.75, 6.0), (-1.65, 1.5)); tax(ax, 0, 5.5, 0); yaxis(ax, -1.1, 1.4, '$v_d$', BLUE)
    q = (t >= a) & (t < a + pi); p = q & (v > 0); n = q & (v <= 0); shade(ax, t[p], v[p], color=BLUE, alpha=.2); shade(ax, t[n], v[n], color=RED, alpha=.25); ax.plot(t, np.sin(t), color=BLUE, **THIN); ax.plot(t, v, color=BLUE, lw=3.2)
    m = 2 / pi * np.cos(a); dots(ax, 0, 5.1, m, GREEN); lab(ax, 5.15, m, r'$V_{d\alpha}$', GREEN, ha='left'); lab(ax, 1.75, .22, '$+$', BLUE, fontsize=26); lab(ax, 3.62, -.2, MIN, RED, fontsize=26); ax.plot([0, pi / 2], [1, 1], color=GREY, lw=1.1, ls=DASH); lab(ax, -.08, 1, r'$\sqrt{2}V_s$', BLUE, ha='right')
    for x in (a, a + pi): guide(ax, x, -1.35, 0)
    span(ax, a, a + pi, -1.3, r'$\pi$'); lab(ax, a - .1, -.17, r'$\alpha$'); lab(ax, a + pi + .12, -.17, r'$\alpha+\pi$', ha='left', bbox=dict(fc='white', ec='none', pad=1)); return f

@fig('EE463/B16_power_flow')
def power_flow():
    """instantaneous power of the bridge at 60 degrees"""
    a = 60 * DEG; t = np.linspace(0, 3 * pi, 6000); v = vd1(t, a); f, ax = bare(9.4, 8, (-.9, 10.7), (-7.0, 1.55)); y1, y2 = -2.55, -5.6
    ax.plot(t, np.sin(t), color=BLUE, **THIN); ax.plot(t, v, color=BLUE); tax(ax, 0, 9.9, 0); lab(ax, -.15, .95, '$v_d$', BLUE, ha='right'); lab(ax, 4.72, -.82, '$v_s$', BLUE)
    ax.plot([0, 3 * pi], [y1 + .8] * 2, color=RED); tax(ax, 0, 9.9, y1); lab(ax, -.15, y1 + .8, '$I_d$', RED, ha='right')
    p = v > 0; ax.fill_between(t, y2, y2 + v, where=p, color=ORANGE, alpha=.3, lw=0); ax.fill_between(t, y2, y2 + v, where=~p, color=RED, alpha=.3, lw=0); ax.plot(t, y2 + v, color=ORANGE); tax(ax, 0, 9.9, y2); lab(ax, -.15, y2 + .95, '$p$', ORANGE, ha='right')
    m = 2 / pi * np.cos(a); dots(ax, 0, 3 * pi, y2 + m, GREEN); lab(ax, 9.55, y2 + m, '$P$', GREEN, ha='left')
    lab(ax, 1.8 + pi, y2 + .52, 'to the\nload', ORANGE, bbox=dict(fc='white', ec='none', pad=1.5, alpha=.75)); note(ax, 'back to the grid', (2 * pi + .55, y2 - .25), (2 * pi + .2, y2 - 1.15), RED)
    for x in (a, a + pi, a + 2 * pi): guide(ax, x, y2, 0)
    lab(ax, a - .28, .22, r'$\alpha$'); return f

@fig('EE463/B16_harmonics_pf')
def harmonics_pf():
    f, (a, b) = plt.subplots(2, 1, figsize=(8, 8.2), gridspec_kw=dict(hspace=.42)); h = np.arange(1, 16, 2); s = 90.03 / h
    chart(a, 'Harmonic order $h$', '$I_{sh}/I_d$ (%)', RED); a.grid(axis='x', visible=False); a.bar(h, s, width=.7, color=[RED] + ['#e58a99'] * 7); a.set_xticks(h); a.set_ylim(0, 105); [a.text(q, z + 2, '%.0f' % z, ha='center', va='bottom', fontsize=15) for q, z in zip(h, s)]
    al = np.linspace(0, 180, 400); c = abs(np.cos(al * DEG)); chart(b, r'Firing angle $\alpha$ (degrees)', ''); b.plot(al, c, color=GREY, ls=DASH, lw=2.2); b.plot(al, .9003 * c, color=RED); b.set_xlim(0, 180); b.set_ylim(0, 1.08); b.set_xticks(range(0, 181, 45)); b.text(20, 1.0, r'$DPF=|\cos\alpha|$', color=GREY, ha='left', va='bottom'); b.text(27, .52, '$PF$', color=RED, ha='center'); b.plot([45], [.6366], 'o', color=RED, ms=9); b.annotate('0.64', (45, .6366), (10, 4), textcoords='offset points', color=RED, ha='left', va='bottom'); return f

@fig('EE463/B16_freewheeling_compare')
def freewheeling():
    """constant load current, 60 degrees: without and with the freewheeling diode"""
    a = 60 * DEG; f, ax = bare(14.5, 7, (-1.4, 23.6), (-6.3, 2.35)); t = np.linspace(0, 3 * pi, 8000); y1, y2 = -2.5, -5.2
    for x0, fw in ((0, 0), (12.6, 1)):
        v = vd1(t, a); s = t % pi; on = s >= a; v = np.where(fw & ~on, 0, v); g = np.where(np.floor((t - (0 if fw else a)) / pi) % 2 == 0, 1, -1) * np.where(fw & ~on, 0, 1)
        lab(ax, x0 + 4.7, 2.05, 'with $D_1$' if fw else 'without $D_1$', RED if fw else INK, fontsize=20, fontweight='bold')
        ax.fill_between(x0 + t, 0, v, where=v > 0, color=BLUE, alpha=.15, lw=0); ax.fill_between(x0 + t, 0, v, where=v < 0, color=RED, alpha=.2, lw=0); ax.plot(x0 + t, v, color=BLUE); m = v.mean(); m = (1 + np.cos(a)) / pi if fw else 2 / pi * np.cos(a); dots(ax, x0, x0 + 3 * pi, m, GREEN); lab(ax, x0 + 9.55, m, '$%.2f\\,E_s$' % (R2 * m), GREEN, ha='left')
        tax(ax, x0, x0 + 10, 0, zero=False); ax.plot(x0 + t, y1 + .8 * g, color=RED); ax.plot(x0 + t, y1 + .55 * np.sin(t), color=BLUE, lw=1.3, alpha=.6); tax(ax, x0, x0 + 10, y1, zero=False)
        ax.plot(x0 + t, y2 + (.9 * (~on) if fw else 0 * t), color=PURPLE); tax(ax, x0, x0 + 10, y2, zero=False)
        for q in (a, pi, a + pi, 2 * pi, a + 2 * pi): guide(ax, x0 + q, y2, .0)
        for q, n in ((a, r'$\alpha$'), (pi, r'$\pi$'), (2 * pi, r'$2\pi$')): lab(ax, x0 + q, y2 - .32, n)
    for y, n, c in ((.75, '$E_o$', BLUE), (y1 + .75, '$i_s$', RED), (y2 + .6, '$i_{D1}$', PURPLE)): lab(ax, -.2, y, n, c, ha='right', fontsize=20)
    return f

@fig('EE463/B16_overlap_circuit')
def overlap_circuit():
    """the bridge during the overlap: all four thyristors on"""
    d = circ(22); H = bridge(d, cols=(RED, PURPLE, PURPLE, RED), Ls=True, lab=.5); W(d, (2.8, H), (6.6, H)); W(d, (2.8, 0), (6.6, 0)); isrc(d, (6.6, H), (6.6, 0), '$I_d$'); T(d, (4.6, H - .6), '+', BLUE); T(d, (4.6, H / 2), '$v_d=0$', BLUE); T(d, (4.6, .6), MIN, BLUE)
    T(d, (-3, 4.35), '+', BLUE); T(d, (-1.7, 5.0), '$v_L=v_s$', BLUE); T(d, (-.4, 4.35), MIN, BLUE); ihead(d, (-1.1, 3.4), (-.3, 3.4), '$i_s$', off=(-.1, -.45)); T(d, (-.95, H + .75), '$T_1,\\,T_2$: current rises', RED, ha='left'); T(d, (-.95, -.75), '$T_3,\\,T_4$: current falls', PURPLE, ha='left'); return d

@fig('EE463/B16_overlap_zoom')
def overlap_zoom():
    """voltage and current during the overlap, enlarged"""
    a, u = 45, 25; t = np.linspace(20, 105, 3000); s = np.sin(t * DEG); v = np.where(t < a, -s, np.where(t < a + u, 0, s)); i = np.where(t < a, -1, np.where(t < a + u, -1 + 2 * (np.cos(a * DEG) - np.cos(t * DEG)) / (np.cos(a * DEG) - np.cos((a + u) * DEG)), 1))
    f, ax = bare(8.6, 7.8, (10, 114), (-5.1, 1.5)); y = -3.1; on = (t >= a) & (t <= a + u); shade(ax, t[on], s[on], color=GREEN, alpha=.3); ax.plot(t, s, color=BLUE, **THIN); ax.plot(t, v, color=BLUE, lw=3); tax(ax, 20, 108, 0, zero=False); lab(ax, 17.5, 0, '0'); lab(ax, 30, .72, '$v_s$', BLUE); lab(ax, 87, .82, '$v_d$', BLUE); lab(ax, 32, -.82, '$v_d$', BLUE); lab(ax, a + u / 2 + 1, .42, '$A_u$', GREEN, fontsize=21)
    ax.plot(t, y + 1.1 * i, color=RED, lw=3); tax(ax, 20, 108, y, zero=False); lab(ax, 17.5, y, '0'); lab(ax, 19, y + 1.1, '$+I_d$', RED, ha='right'); lab(ax, 19, y - 1.1, '$-I_d$', RED, ha='right'); dots(ax, 20, a + u, y + 1.1); lab(ax, 90, y + 1.35, '$i_s$', RED)
    for x in (a, a + u): guide(ax, x, y - 1.55, s[np.argmin(abs(t - x))])
    span(ax, a, a + u, y - 1.45, '$u$'); lab(ax, a - 2, y - 1.75, r'$\alpha$'); lab(ax, a + u + 2, y - 1.75, r'$\alpha+u$', ha='left' if 0 else 'center'); ax.annotate('', (a + u + 10, y + 1.1), (a + u + 10, y - 1.1), arrowprops=dict(arrowstyle='<|-|>', color=RED, lw=1.2, shrinkA=0, shrinkB=0)); lab(ax, a + u + 12, y - .55, '$2I_d$', RED, ha='left'); return f

@fig('EE463/B16_dc_equivalent')
def dc_equivalent():
    """dc side: source with an internal resistance, and its characteristic for 230 V, 50 Hz, 2 mH"""
    f, (c, b) = plt.subplots(2, 1, figsize=(8, 8.4), gridspec_kw=dict(hspace=.22, height_ratios=[1, 1.35])); c.set_xlim(0, 10); c.set_ylim(-.3, 4.3); c.axis('off'); c.set_aspect('equal')
    wire(c, (1.6, 1.2), (1.6, .3), (8.4, .3)); wire(c, (1.6, 2.4), (1.6, 3.5), (3.6, 3.5)); wire(c, (5.6, 3.5), (8.4, 3.5)); c.add_patch(Circle((1.6, 1.8), .6, fc='white', ec=INK, lw=2.2)); c.text(1.6, 2.08, '+', color=BLUE, ha='center', va='center'); c.text(1.6, 1.5, MIN, color=BLUE, ha='center', va='center')
    c.text(2.4, 1.8, r'$0.9\,V_s\cos\alpha$', color=BLUE, va='center', fontsize=19); z = np.r_[3.6, 3.6 + 2 * (np.arange(12) + .5) / 12, 5.6]; c.plot(z, 3.5 + .22 * np.r_[0, np.tile([1, -1], 6), 0], color=PURPLE, lw=2.2); c.text(4.6, 3.95, r'$R_c=2\omega L_s/\pi$', color=PURPLE, ha='center', va='bottom', fontsize=19); c.text(4.6, 3.1, 'no loss', color=PURPLE, ha='center', va='top')
    for y in (.3, 3.5): c.add_patch(Circle((8.4, y), .1, fc='white', ec=INK, lw=2, zorder=4))
    c.text(8.75, 1.9, '$V_d$', color=BLUE, va='center', fontsize=20); c.text(8.75, 3.2, '+', color=BLUE, va='center'); c.text(8.75, .6, MIN, color=BLUE, va='center'); c.annotate('', (7.7, 3.85), (6.5, 3.85), arrowprops=dict(arrowstyle='-|>', color=RED, lw=2, mutation_scale=16)); c.text(7.1, 4.15, '$I_d$', color=RED, ha='center')
    I = np.linspace(0, 40, 50); chart(b, '$I_d$ (A)', '$V_d$ (V)', BLUE)
    for a in (0, 45, 60): V = .9003 * VS * np.cos(a * DEG); b.plot(I, 0 * I + V, color=GREY, lw=1.3, ls=DASH); b.plot(I, V - 2 * WL * 2e-3 / pi * I, color=BLUE); b.text(40.5, V - 2 * WL * 2e-3 / pi * 40, r'$\alpha=%d^\circ$' % a, va='center', ha='left')
    b.plot([20], [146.4 - 8], 'o', color=RED, ms=9); b.annotate('$-8$ V', (20, 142), (22.5, 162), color=RED, arrowprops=dict(arrowstyle='-', color=RED, lw=1.1), va='center'); b.set_xlim(0, 40); b.set_ylim(80, 220); return f

def motor_i(a, t, Vs=VS, X=WL * 20e-3):
    """ripple part of i_d with v_d = |v_s| and E_d = mean(v_d), starting from zero at the firing instant"""
    s = (t - a) % pi; return R2 * Vs / X * (np.cos(a) - np.cos(a + s) - 2 / pi * np.cos(a) * s)
@fig('EE463/B16_ccm_limit')
def ccm_limit():
    """load current above and at the limit of continuous conduction: 230 V, 60 degrees, 20 mH"""
    a = 60 * DEG; t = np.linspace(a, a + 2.6 * pi, 6000); i = motor_i(a, t); lim = i[(t < a + 2 * pi)].mean(); print('limit', lim, 2 * R2 * VS * np.sin(a) / (pi * WL * 20e-3), 'min', i.min(), 'peak', i.max())
    f, (x, y) = plt.subplots(2, 1, figsize=(8.6, 7.8), sharex=True, gridspec_kw=dict(hspace=.14)); g = t / DEG; chart(x, '', 'Voltage (V)', BLUE); chart(y, r'$\omega t$ (degrees)', '$i_d$ (A)', RED)
    v = R2 * VS * vd1(t, a); E0 = .9003 * VS * np.cos(a); x.plot(g, v, color=BLUE); dots(x, g[0], g[-1], E0, GREEN); x.text(66, E0 + 12, '$E_d$', color=GREEN, va='bottom'); x.text(118, 318, '$v_d$', color=BLUE); x.set_ylim(-310, 390)
    y.plot(g, i + 20, color=RED, alpha=.45); y.plot(g, i, color=RED); y.axhline(lim + 20, color=GREY, lw=1.3, ls=DASH); y.axhline(lim, color=INK, lw=1.6, ls=DASH); y.text(g[-1] + 6, lim + 20, 'above\nthe limit', color=GREY, va='center'); y.text(g[-1] + 6, lim, 'limit\n%.1f A' % lim, va='center'); y.set_ylim(0, 78); y.set_xlim(60, 60 + 2.6 * 180)
    for q in (240, 420): x.axvline(q, color=GREY, lw=1, ls=DASH); y.axvline(q, color=GREY, lw=1, ls=DASH)
    y.annotate('just touches zero', (240, .5), (290, 9), color=RED, arrowprops=dict(arrowstyle='-', color=RED, lw=1.1), va='center', fontsize=15); return f

def inverter_run(alpha=150, dip=1.0, t0=.045, n=5, Ls=2e-3, Ld=30e-3, r=1., I0=20., tq=150e-6, h=1e-6):
    """single-phase bridge with L_s as inverter, solved step by step. The grid voltage falls to `dip` at t0."""
    a = alpha * DEG; Em = -(.9003 * VS * np.cos(a) - 2 * WL * Ls / pi * I0 - r * I0); N = int(n * .02 / h); t = np.arange(N) * h; vs = R2 * VS * np.sin(WL * t) * np.where(t < t0, 1, dip)
    A, B = False, True; i = I0; s = -I0; offA = offB = -1; I = np.empty(N); S = np.empty(N); V = np.empty(N); k = 0; ev = []; up = vs > 0
    for j in range(N):
        th = WL * t[j]; v = vs[j]
        if th >= a + k * pi:                                           # firing: pair A for even k, pair B for odd k
            if k % 2 == 0 and not A and v > 0: A = True
            if k % 2 == 1 and not B and v < 0: B = True
            k += 1
        if j and up[j] != up[j - 1]:                                   # forward voltage returns too early
            if not up[j] and not B and A and t[j] - offB < tq: B = True
            if up[j] and not A and B and t[j] - offA < tq: A = True
        if A and B:
            vd = 0; s += h * v / Ls; i += h * (-r * i + Em) / Ld
            if s >= i: B, s, offB = False, i, t[j]; ev.append((t[j], 'ok' if (th % (2 * pi)) >= a - .1 else '?'))
            elif s <= -i: A, s, offA = False, -i, t[j]; ev.append((t[j], 'ok' if (th % (2 * pi)) > pi else 'fail'))
        else:
            q = 1 if A else -1; di = (q * v + Em - r * i) / (Ls + Ld); i = max(0, i + h * di); s = q * i; vd = q * v - Ls * di
        I[j], S[j], V[j] = i, s, vd
    return t, vs, V, I, S, ev, Em

@fig('EE463/B16_commutation_failure')
def commutation_failure():
    t, vs, V, I, S, ev, Em = inverter_run(dip=.7, t0=.0600, n=5); print('E', Em, 'before', I[(t > .04) & (t < .058)].mean(), 'events', [(round(1e3 * a, 2), b) for a, b in ev]); q = (t > .040) & (t < .0935); T0 = .04; m = 1e3 * (t[q] - T0)
    f, (a, b) = plt.subplots(2, 1, figsize=(9, 7.8), sharex=True, gridspec_kw=dict(hspace=.14, height_ratios=[1.25, 1])); chart(a, '', 'Voltage (V)', BLUE); chart(b, 'Time (ms)', 'Current (A)', RED); a.plot(m, vs[q], color=GREY, lw=1.5); a.plot(m, V[q], color=BLUE)
    b.plot(m, I[q], color=RED); b.plot(m, S[q], color=PURPLE, lw=1.8); a.set_ylim(-370, 430); a.axhline(0, color=INK, lw=1); b.axhline(0, color=INK, lw=1); a.axvline(20, color=GREY, lw=1.2, ls=DASH); b.axvline(20, color=GREY, lw=1.2, ls=DASH); a.set_xlim(0, 53.5); b.set_ylim(-135, 190)
    a.text(20.6, 395, 'grid voltage falls to 70 %', color=GREY, va='center', fontsize=15); a.text(8.2, 190, '$v_s$', color=GREY); a.text(14.2, -345, '$v_d$', color=BLUE, ha='center', va='center'); a.annotate('$v_d>0$: drives $i_d$ up', (35, 150), (38.5, 290), color=RED, ha='left', va='center', arrowprops=dict(arrowstyle='-', color=RED, lw=1.1), fontsize=15)
    b.text(12, 45, '$i_d$', color=RED, ha='center'); b.text(7, -55, '$i_s$', color=PURPLE, ha='center'); b.annotate('overlap not finished\nwhen $v_s$ reverses', (30.4, 24), (14, 120), ha='center', va='center', arrowprops=dict(arrowstyle='-', color=INK, lw=1.1), fontsize=15); return f

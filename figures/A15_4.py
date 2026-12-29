from A15_lib import *
from math import sqrt
S3 = sqrt(3)

# ---------- hysteresis ----------
@fig('EE464/hysteresis_pwm')
def hyst_buck():
    d = circuit(); T = 8; B = 4.2; d += elm.SourceV().endpoints((0, B), (0, T)); lab(d, (-1.1, 6.4), '$v_g$', BLUE)
    ln(d, (0, T), (2.7, T)); ln(d, (2.7, T), (3.6, T + .5)); ln(d, (3.7, T), (4.6, T)); diode(d, 4.6, B, T); lab(d, (2.4, T + .4), '$a$'); lab(d, (5.4, T + .4), '$c$'); lab(d, (4.1, 6.6), '$p$'); rect(d, (3.9, 7.4), 3.7, 3.5, '', color=GREY, fill=None, ls='--'); lab(d, (3.9, 9.5), 'PWM')
    d += elm.Inductor2().endpoints((6.1, T), (8.3, T)); ln(d, (4.6, T), (6.1, T)); lab(d, (7.2, T + .6), '$L$'); ln(d, (8.3, T), (12.8, T)); ln(d, (0, B), (12.8, B)); dot(d, (4.6, T), (4.6, B), (11, T), (11, B)); d += elm.Resistor().endpoints((12.8, T), (12.8, B)); lab(d, (13.5, 6.1), '$R$')
    d += elm.Resistor().endpoints((11, T), (11, 6)); cap(d, (11, 6), (11, B)); lab(d, (11.45, 7), '$R_c$', ha='left'); lab(d, (11.5, 5.1), '$C$', ha='left'); ring(d, (9.3, T), .22); ln(d, (9.3, T - .22), (9.3, 2.9)); rect(d, (9.3, 2.35), 1.3, 1.1, '$R_i$'); ln(d, (9.3, 1.8), (9.3, .4), (5.9, .4)); flow(d, (9.6, T + .45), (10.7, T + .45), '$i_L$')
    e = elm.Element(); e.segments.append(schemdraw.segments.SegmentPoly([(5.9, 1.1), (5.9, -1.9), (3.7, -.4)], fill='white', color=INK)); d += e.at((0, 0)).theta(0); lab(d, (5.05, -.4), 'Mod'); lab(d, (5.6, .4), '\u2212'); lab(d, (5.6, -1.2), '+'); ln(d, (9.4, -1.2), (5.9, -1.2)); lab(d, (9.6, -1.2), 'Control $V_c$', BLUE, ha='left')
    ln(d, (3.7, -.4), (2.2, -.4), (2.2, T - .2)); tip(d, (2.2, 5), (2.2, 5.6)); lab(d, (1.8, .5), '$d$', ha='right'); lab(d, (1.9, -.75), 'Duty\ncycle', ha='right'); ln(d, (4.0, -3), (4.9, -3), (5.2, -2.3), (5.9, -2.3)); ln(d, (4.6, -3), (4.9, -2.3), (5.2, -2.3))
    x0, y0 = 11.6, .3; ln(d, (x0, y0), (x0 + 3.2, y0), color=GREY); ln(d, (x0, y0 + .9), (x0 + 3.2, y0 + .9), color=GREY); ln(d, *[(x0 + .1 + .43 * k, y0 + .9 * (k % 2)) for k in range(8)], color=RED); lab(d, (x0 + 3.4, y0 + .95), '$V_c^+$', ha='left'); lab(d, (x0 + 3.4, y0), '$V_c^-$', ha='left'); lab(d, (x0 + 1.9, y0 + 1.95), 'Sensed current ramp', RED, fs=15); return d

def hyst(HB, k, m, end, n=40000):
    """L-R-emf load on a half bridge (v = +-1, in V_d/2): di/dt = k (v - m sin), reference sin"""
    t = np.linspace(0, end, n); i = np.zeros(n); s = np.zeros(n); v = 1
    for q in range(n):
        if i[q] >= np.sin(t[q]) + HB: v = -1
        elif i[q] <= np.sin(t[q]) - HB: v = 1
        s[q] = v
        if q < n - 1: i[q + 1] = i[q] + (t[1] - t[0]) * k * (v - m * np.sin(t[q]))
    return t, i, s
@fig('EE464/hysteresis_pwm2')
def hyst2():
    HB = .11; t, i, s = hyst(HB, 1.9, .45, np.pi); f, (a, b) = waves(2, 9.5, 3.9, ratios=[1.35, 1]); f.subplots_adjust(hspace=.12); y = np.sin(t)
    a.plot(t, y, color=BLUE, lw=2.2); [a.plot(t, y + q * HB, color=GREY, lw=1.8, ls=(0, (5, 3))) for q in (1, -1)]; a.plot(t, i, color=RED, lw=2.8); axis(a, '', '$\\omega t$', x=(0, 3.4), y=(0, 1.1)); a.set_ylim(-.14, 1.62); xmarks(a, {np.pi: '$\\pi$'}); ymark(a, 0, '0')
    note(a, 'Sine reference\nwave', (.8, np.sin(.8)), (.98, .3), BLUE); note(a, 'Upper band\n(reference + $HB$)', (1.72, np.sin(1.72) + HB), (1.95, 1.47)); note(a, 'Lower band\n(reference \u2212 $HB$)', (1.25, np.sin(1.25) - HB), (1.85, .5)); k = np.argmin(abs(t - 2.5)); note(a, 'Actual\ncurrent', (t[k], i[k]), (3.1, 1.12), RED)
    u = .95; a.annotate('', (u, np.sin(u) + HB), (u, np.sin(u) - HB), arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=1.2, mutation_scale=10, shrinkA=0, shrinkB=0)); note(a, 'Hysteresis band\n$2HB$', (u, np.sin(u) + .03), (.78, 1.47))
    X, Y = edges(t, s); b.plot(X, Y, color=INK, lw=2.2); axis(b, '', '$\\omega t$', x=(0, 3.4), y=(-1, 1)); ymark(b, 1, '$+0.5V_d$'); ymark(b, 0, '0'); ymark(b, -1, '$-0.5V_d$'); b.set_ylim(-1.15, 1.6); b.annotate('Voltage wave', (0, 1.4), (12, 0), textcoords='offset points', va='center', ha='left', annotation_clip=False)
    c = [x for x in cross(lambda z: np.interp(z, t, s), .3, 3.1, 30000) if 1.3 < x < 2.0][:2]
    for q in c: link(a, np.interp(q, t, i), b, -1, q)
    return f
@fig('EE464/A15_hysteresis_band')
def hyst_band():
    HB = .16; t, i, s = hyst(HB, 2.0, .5, 2 * np.pi); f, (a, b, c) = waves(3, 11, 2.2, ratios=[3, 1, 1]); f.subplots_adjust(hspace=.2); y = np.sin(t); a.fill_between(t, y - HB, y + HB, color=BLUE, alpha=.1, lw=0); a.plot(t, y, color=BLUE, lw=2); [a.plot(t, y + q * HB, color=GREY, lw=1.4, ls=(0, (5, 3))) for q in (1, -1)]; a.plot(t, i, color=RED, lw=2.6); axis(a, '$i$', '$\\omega t$', x=(0, 2 * np.pi), y=(-1.15, 1.15)); a.set_ylim(-1.3, 1.65)
    note(a, 'reference $i^*$', (2.62, np.sin(2.62)), (3.3, .95), BLUE); note(a, 'actual current $i$', (3.95, np.interp(3.95, t, i)), (4.75, .45), RED)
    cr = cross(lambda z: np.interp(z, t, s), .3, 6, 30000); lo = next(x for x in cr if np.interp(x + .02, t, s) < 0 and x > .9); hi = next(x for x in cr if np.interp(x + .02, t, s) > 0 and x > lo)
    a.annotate('upper band reached:\n$T_{A+}$ off, $T_{A-}$ on', (lo, np.interp(lo, t, i)), (.95, 1.72), ha='center', va='center', arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.1)); a.annotate('lower band reached:\n$T_{A+}$ on, $T_{A-}$ off', (hi, np.interp(hi, t, i)), (2.05, -.62), ha='center', va='center', arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.1))
    for ax, z, n in ((b, s > 0, '$T_{A+}$'), (c, s < 0, '$T_{A-}$')): X, Y = edges(t, z.astype(float)); ax.plot(X, Y, color=ORANGE, lw=2.2); shade(ax, X, Y, color=ORANGE); axis(ax, n, '$\\omega t$', x=(0, 2 * np.pi), y=(0, 1))
    for q in (lo, hi): link(a, np.interp(q, t, i), c, 0, q)
    return f

# ---------- two-level inverter, voltage vectors ----------
def vsi(st, active=True, volts=True, zero=False):
    """simplified inverter; st = states of legs W V U ('001' = only U at the positive rail)"""
    d = circuit(); T = 9.4; W, V, U = [int(c) for c in st]; ln(d, (0, T), (8, T)); ln(d, (0, 0), (8, 0)); cap(d, (0, T), (0, 0)); lab(d, (-.8, 4.7), '$C$'); lab(d, (-.4, 7), '+', BLUE); lab(d, (-.4, 2.4), '\u2212', BLUE)
    for x, y, k, s in ((2, 3.2, 'w', W), (5, 4.8, 'v', V), (8, 6.4, 'u', U)):
        c = RED if s and active else INK; o = lambda q: RED if s and active else INK
        ln(d, (x, T), (x, y + .5)); ln(d, (x, y + .5), (x + .5, y + .5), color=c); ln(d, (x, 0), (x, y - .5)); ln(d, (x, y - .5), (x + .5, y - .5), color=c); ln(d, (x + 1.4, y), (x + .5, y + (.5 if s else -.5)), color=c); ln(d, (x + 1.4, y), (x + 1.9, y), color=c); ln(d, (x + 1.9, y), (11.2, y))
        for q in ((x + .5, y + .5), (x + .5, y - .5), (x + 1.4, y)): d += elm.Dot(open=True).at(q).color(c)
        lab(d, (x, T + 1.1), f'Leg {k.upper()}'); lab(d, (x, T + .5), f'({s})', c); dot(d, (11.2, y), open=True); ln(d, (11.2, y), (14.2, y)); d += elm.Inductor2(loops=4).endpoints((14.2, y), (15.7, y)); ln(d, (15.7, y), (16.4, y)); rect(d, (17, y), 1.2, .5); ln(d, (17.6, y), (18.6, y))
        if not zero:
            if s: tip(d, (12.6, y), (13.0, y), .32, RED); yy = T - 1.6 if x != 8 else T - 1.2; tip(d, (x, yy), (x, yy - .35), .32, RED); lab(d, (x - .3, yy - .1), f'$i_{k}$', RED, ha='right')
            else: tip(d, (12.9, y), (12.5, y), .32, RED); tip(d, (x, 1.45), (x, 1.05), .32, RED); lab(d, (x + .3, 1.3), f'$i_{k}$', RED, ha='left')
            lab(d, (12.8, y + .42), f'$i_{k}$', RED)
            if volts: lab(d, (14.95, y + .72), f'$v_{k}$', BLUE); lab(d, (13.95, y + .3), '+' if s else '\u2212', BLUE); lab(d, (15.95, y + .3), '\u2212' if s else '+', BLUE)
    dot(d, (2, T), (5, T), (2, 0), (5, 0), (18.6, 4.8)); ln(d, (18.6, 3.2), (18.6, 6.4)); rect(d, (14.8, 4.9), 8.8, 5.2, '', color=GREY, fill=None, ls='--'); lab(d, (14.8, 7.95), 'Three-phase motor'); return wide(d, 9.5)
@fig('EE464/two_level_vsi_simple')
def vs(): return vsi('100', active=False, volts=False)
@fig('EE464/v0')
def v0(): return vsi('000', zero=True)
@fig('EE464/v1')
def v1(): return vsi('001')
@fig('EE464/v2')
def v2(): return vsi('010')
@fig('EE464/v3')
def v3(): return vsi('011')
@fig('EE464/v4')
def v4(): return vsi('100')
@fig('EE464/v5')
def v5(): return vsi('101')
@fig('EE464/v6')
def v6(): return vsi('110')
@fig('EE464/v7')
def v7(): return vsi('111', zero=True)

@fig('EE464/two_level_vsi')
def two_level():
    d = circuit(); T = 8; xr = (4, 6.1, 8.2); ys = (5.2, 4, 2.8); xl = (14.6, 17.4, 20.2); ln(d, (4, T), (20.2, T)); ln(d, (4, 0), (20.2, 0)); cap(d, (11.2, T), (11.2, 0)); lab(d, (10.5, 4), '$C$')
    for x, y, a, b, n in zip(xr, ys, '135', '246', '123'): diode(d, x, 5.8, T, f'$D_{a}$', side=-1); diode(d, x, 0, 2.2, f'$D_{b}$', side=-1); ln(d, (x, 2.2), (x, 5.8)); ln(d, (1.2, y), (x, y)); dot(d, (x, y)); dot(d, (1.2, y), open=True); lab(d, (.95, y), 'L' + n, ha='right')
    for x, y, a, b, k in zip(xl, ys[::-1], '135', '246', 'WVU'):
        switch(d, (x, 6.7), 'igbt', f'$T_{a}$', h=2.6, diode=False, loc=.3); switch(d, (x, 1.3), 'igbt', f'$T_{b}$', h=2.6, diode=False, loc=.3); ln(d, (x, 2.6), (x, 5.4)); dot(d, (x, y)); lab(d, (x, T + .55), 'Leg ' + k); ln(d, (x, y), (22.6, y)); dot(d, (22.6, y), open=True); lab(d, (22.6, y + .42), k)
        ln(d, (22.6, y), (25.3, y)); tip(d, (24.4, y), (24.8, y), .3, RED); lab(d, (24.6, y + .42), f'$i_{k.lower()}$', RED); d += elm.Inductor2(loops=4).endpoints((25.3, y), (26.8, y)); rect(d, (27.8, y), 1.1, .45); ln(d, (26.8, y), (27.25, y)); ln(d, (28.35, y), (29.1, y))
    dot(d, (29.1, 4)); ln(d, (29.1, 2.8), (29.1, 5.2)); lab(d, (6.1, T + .8), '6-pulse\ndiode rectifier'); lab(d, (11.2, T + .55), 'Capacitor')
    for x, w, t in ((.8, 1.7, 'Three-phase\nsupply'), (22.6, 1.5, 'Motor\nterminals'), (26.7, 5.7, 'Motor\nequivalent')): rect(d, (x, 4.1), w, 4.2, '', color=GREY, fill=None, ls='--'); lab(d, (x, 6.9), t)
    return wide(d, 15)
@fig('EE464/vfd')
def vfd():
    d = circuit(); T = 8; xr = (3.2, 5.2, 7.2); ys = (5.2, 4, 2.8); xl = (13.4, 16.6, 19.8); ln(d, (3.2, T), (19.8, T)); ln(d, (3.2, 0), (19.8, 0)); cap(d, (10, T), (10, 0)); lab(d, (10.5, T - .5), '+', BLUE); dot(d, (10, T), (10, 0))
    for x, y in zip(xr, ys): diode(d, x, 5.8, T); diode(d, x, 0, 2.2); ln(d, (x, 2.2), (x, 5.8)); ln(d, (.8, y), (x, y)); dot(d, (x, y), (x, T), (x, 0))
    lab(d, (.6, 4), '3-phase\nAC', ha='right'); mx, my, R = 24.6, 4, 1.7
    for x, y in zip(xl, ys): switch(d, (x, 6.7), 'igbt', h=2.6); switch(d, (x, 1.3), 'igbt', h=2.6); ln(d, (x, 2.6), (x, 5.4)); dot(d, (x, y), (x, T), (x, 0)); ln(d, (x, y), (mx - sqrt(R * R - (y - my) ** 2), y))
    ring(d, (mx, my), R, '3-phase\nAC motor'); note_x = xl[1]; ln(d, (15.1, 3.35), (15.75, 1.75), color=GREY); tip(d, (15.1, 3.35), (15.85, 1.55), color=GREY); lab(d, (15, 3.55), 'IGBT', GREY, va='bottom') if False else lab(d, (14.75, 3.45), 'IGBT', GREY)
    for x in (2.2, 8.6, 11.6, 21.6): d += elm.Line().at((x, -.4)).to((x, 10)).color(GREEN).linestyle('--')
    for x, t in ((.6, 'Input\npower'), (5.4, 'Rectifier\ncircuit'), (10.1, 'DC\ncircuit'), (16.6, 'Inverter\ncircuit'), (24.6, 'Motor')): lab(d, (x, 9.3), t)
    return wide(d, 13)

# ---------- limits of the modulation methods ----------
def hexa(ax, R=2 / 3, rot=0, **k): a = np.radians(np.arange(0, 360, 60) + rot); ax.add_patch(Polygon(np.c_[R * np.cos(a), R * np.sin(a)], fill=False, **k)); return a
def pol(r, a): return r * np.cos(np.radians(a)), r * np.sin(np.radians(a))
@fig('EE464/spwm_svpwm')
def loc1():
    f, ax = canvas(8.6, 8, (-1.02, 1.3), (-1.0, 1.06)); [ax.plot(*zip((0, 0), pol(2 / 3, a)), color=LIGHT, lw=1.3) for a in range(0, 360, 60)]
    hexa(ax, ec=INK, lw=2.4); hexa(ax, 1 / S3, 30, ec=GREY, lw=1.2); ax.add_patch(Circle((0, 0), 1 / S3, fill=False, ec=BLUE, lw=2.8)); ax.add_patch(Circle((0, 0), .5, fill=False, ec=RED, lw=2.8))
    for a, n in ((0, 'a'), (120, 'b'), (240, 'c')): vec(ax, pol(2 / 3, a), pol(.95, a), f'${n}$', off=(12, 10) if a == 0 else (-14, 0), lw=1.8)
    vec(ax, (0, 2 / 3 * S3 / 2), (0, .95), '$q$', off=(14, 0), lw=1.4, ls='--', color=GREY); ax.text(.83, .055, '$d$', color=GREY, ha='center', va='center')
    kw = dict(arrowprops=dict(arrowstyle='-|>', lw=1.2, color=INK)); note(ax, 'SV PWM', pol(1 / S3, 48), (.72, .72), BLUE, ha='left'); note(ax, 'Sine PWM', pol(.5, -43), (.72, -.62), RED, ha='left')
    ax.annotate(r'$\frac{1}{\sqrt{3}}V_{dc}$', pol(1 / S3, 5), (.86, .32), color=BLUE, ha='center', va='center', fontsize=20, arrowprops=dict(arrowstyle='-|>', lw=1.2, color=BLUE)); ax.annotate(r'$\frac{1}{2}V_{dc}$', pol(.5, -6), (.26, -.2), color=RED, ha='center', va='center', fontsize=20, arrowprops=dict(arrowstyle='-|>', lw=1.2, color=RED)); ax.annotate(r'$\frac{2}{3}V_{dc}$', (2 / 3, -.005), (.86, -.2), ha='center', va='center', fontsize=20, arrowprops=dict(arrowstyle='-|>', lw=1.2, color=INK)); return f
@fig('EE464/svpwm_locus')
def loc2():
    f, ax = canvas(9.6, 7.8, (-1.0, 1.5), (-1.0, 1.02)); [ax.plot(*zip((0, 0), pol(2 / 3, a)), color=INK, lw=1.4) for a in range(0, 360, 60)]
    hexa(ax, ec=INK, lw=2.4); ax.add_patch(Circle((0, 0), 1 / S3, fill=False, ec=BLUE, lw=2.8)); ax.add_patch(Circle((0, 0), .5, fill=False, ec=RED, lw=2.8)); M = pol(1 / S3, 30); ax.plot([0, M[0]], [0, M[1]], color=BLUE, lw=2, ls=(0, (2, 2))); ax.plot([M[0], M[0]], [M[1], 0], color=GREY, lw=1.6, ls=(0, (4, 3)))
    vec(ax, (2 / 3, 0), (.98, 0), r'$\alpha=a$', off=(0, -20), lw=1.8); vec(ax, (0, 0), (0, .92), '', lw=1.8); vec(ax, pol(2 / 3, 120), pol(.95, 120), '$b$', off=(-14, 0), lw=1.8); vec(ax, pol(2 / 3, 240), pol(.95, 240), '$c$', off=(-14, 0), lw=1.8)
    for p, t, o in (((0, 0), '$O$', (-18, 14)), (M, '$M$', (18, 8)), ((.5, 0), '$N$', (-14, 13)), ((2 / 3, 0), '$L$', (12, 13))): ax.plot(*p, 'o', color=INK, ms=6); ax.annotate(t, p, o, textcoords='offset points', ha='center', va='center')
    note(ax, 'Space vector PWM', pol(1 / S3, 55), (.62, .84), BLUE, ha='left'); note(ax, 'Conventional\nsinusoidal PWM', pol(.5, -35), (.72, -.72), RED, ha='left')
    for k, (t, c) in enumerate(((r'$OL=\frac{2}{3}V_{DC}$', INK), (r'$OM=\frac{1}{\sqrt{3}}V_{DC}$', BLUE), (r'$ON=\frac{1}{2}V_{DC}$', RED))): ax.text(.82, .62 - .15 * k, t, color=c, va='center', fontsize=20)
    return f
@fig('EE464/A15_dwell')
def dwell():
    f, ax = canvas(12, 6.6, (-.12, 1.35), (-.1, .7)); R = 2 / 3; m, ph = .913 / S3, 38.3; d1 = S3 * m * np.sin(np.radians(60 - ph)); d3 = S3 * m * np.sin(np.radians(ph)); P = pol(m, ph); A = (d1 * R, 0); B = pol(d3 * R, 60); assert np.allclose(np.add(A, B), P)
    ax.plot([R, pol(R, 60)[0]], [0, pol(R, 60)[1]], color=LIGHT, lw=1.8); ax.add_patch(Arc((0, 0), 2 / S3, 2 / S3, theta1=-4, theta2=66, color=LIGHT, lw=1.6, ls='--')); vec(ax, (0, 0), (R, 0), '$v_1$ (001)', off=(34, 0), color=GREY, lw=2); vec(ax, (0, 0), pol(R, 60), '$v_3$ (011)', off=(0, 14), color=GREY, lw=2)
    ax.plot([A[0], P[0]], [A[1], P[1]], color=GREY, lw=1.4, ls=(0, (4, 3))); ax.plot([B[0], P[0]], [B[1], P[1]], color=GREY, lw=1.4, ls=(0, (4, 3))); vec(ax, (0, 0), A, r'$\frac{T_1}{T_s}\,v_1$', RED, at=.6, off=(0, -24), lw=5); vec(ax, (0, 0), B, r'$\frac{T_3}{T_s}\,v_3$', BLUE, at=.6, off=(-34, 8), lw=5); vec(ax, (0, 0), P, '$v_{ref}$', INK, off=(18, 10), lw=3.4); angle(ax, (0, 0), .1, 0, ph, r'$\phi$', rl=.13)
    x = .86; ax.text(x, .60, r'$v_{ref}=\dfrac{T_1}{T_s}\,v_1+\dfrac{T_3}{T_s}\,v_3$', va='center', fontsize=19)
    for k, (t, c) in enumerate(((r'$\dfrac{T_1}{T_s}=\dfrac{\sqrt{3}\,|v_{ref}|}{V_{DC}}\sin(60^\circ-\phi)$', RED), (r'$\dfrac{T_3}{T_s}=\dfrac{\sqrt{3}\,|v_{ref}|}{V_{DC}}\sin\phi$', BLUE), (r'$T_0=T_s-T_1-T_3$   ($v_0$ and $v_7$)', INK))): ax.text(x, .455 - .135 * k, t, color=c, va='center', fontsize=18)
    ax.text(x, .06, f'Here $\\phi$ = 38.3°, $|v_{{ref}}|$ = 91.3 % of $V_{{DC}}/\\sqrt{{3}}$:\n$T_1$ = {100 * d1:.1f} %,  $T_3$ = {100 * d3:.1f} %,  $T_0$ = {100 * (1 - d1 - d3):.1f} % of $T_s$', va='center', fontsize=16, color=INK); return f

# ---------- transformations and field oriented control ----------
@fig('EE464/A15_clarke')
def clarke():
    f, ax = canvas(12, 5.6, (-1.35, 4.0), (-1.2, 1.3)); g = 20; P = pol(1, g)
    for a, n, c in zip((0, 120, 240), 'abc', PHASE):
        v = np.cos(np.radians(g - a)); vec(ax, (0, 0), pol(1.2, a), f'${n}$', GREY, off=(12, 8) if a < 200 else (-16, 0), lw=1.4); ax.plot(*zip(pol(-1.05, a), (0, 0)), color=LIGHT, lw=1.2, ls='--'); q = pol(v, a); ax.plot([P[0], q[0]], [P[1], q[1]], color=c, lw=1.3, ls=(0, (4, 3))); vec(ax, (0, 0), q, f'$i_{n}$', c, at=.75 if n != 'c' else .8, off={'a': (0, -16), 'b': (-14, -10), 'c': (-20, 4)}[n], lw=4)
    vec(ax, (0, 0), P, '$i_s$', INK, off=(14, 8), lw=3.4); ax.text(1.45, .1, 'Clarke', ha='center', va='bottom'); ax.annotate('', (1.72, .03), (1.2 + .02, .03), arrowprops=dict(arrowstyle='-|>', lw=2, color=INK, mutation_scale=18)) if False else None
    o = np.array([2.75, 0]); vec(ax, o, o + (1.05, 0), r'$\alpha$', GREY, off=(12, 0), lw=1.4); vec(ax, o, o + (0, 1.15), r'$\beta$', GREY, off=(14, 0), lw=1.4); Q = o + P; ax.plot([Q[0], Q[0]], [0, Q[1]], color=GREY, lw=1.3, ls=(0, (4, 3))); ax.plot([o[0], Q[0]], [Q[1], Q[1]], color=GREY, lw=1.3, ls=(0, (4, 3))); vec(ax, o, (Q[0], 0), r'$i_\alpha$', PURPLE, at=.6, off=(0, -17), lw=4); vec(ax, o, (o[0], Q[1]), r'$i_\beta$', GREEN, at=.6, off=(-18, 0), lw=4); vec(ax, o, Q, '$i_s$', INK, off=(14, 8), lw=3.4)
    ax.annotate('', (2.25, -.03), (1.55, -.03), arrowprops=dict(arrowstyle='-|>', lw=2.4, color=INK, mutation_scale=22)); ax.texts[[t.get_text() for t in ax.texts].index('Clarke')].set_position((1.9, .06))
    ax.text(3.05, -.55, r'$i_\alpha=i_a$', ha='center', va='center'); ax.text(3.05, -.92, r'$i_\beta=\dfrac{i_a+2\,i_b}{\sqrt{3}}$   (with $i_a+i_b+i_c=0$)', ha='center', va='center'); return f

def icon(ax, x, y, kind, w=1.7, h=.62):
    t = np.linspace(0, 1, 80); ax.plot([x, x], [y - h, y + h], color=INK, lw=1.2); ax.plot([x, x + w], [y, y], color=INK, lw=1.2)
    if kind == 'dc': [ax.plot([x, x + .85 * w], [y + q * h] * 2, color=c, lw=2.2) for q, c in ((.55, RED), (-.45, BLUE))]
    elif kind == 'pwm':
        for k, c in enumerate(PHASE): u = 2 * np.pi * (t * 1.2 - k / 3); r = [np.sin(2 * np.pi * (t * 1.2 - j / 3)) for j in range(3)]; ax.plot(x + .9 * w * t, y + .8 * h * (r[k] - (np.max(r, 0) + np.min(r, 0)) / 2) / .87, color=c, lw=1.8)
    else: [ax.plot(x + .9 * w * t, y + .8 * h * np.sin(2 * np.pi * (t * 1.2 - k / (3 if kind == 'abc' else 4))), color=c, lw=1.8) for k, c in enumerate(PHASE if kind == 'abc' else (RED, BLUE))]
@fig('EE464/foc_workflow')
def foc_flow():
    f, ax = canvas(15, 5.6, (0, 30), (-.4, 10.6)); X = lambda a, b, y, t='', c=INK: (wire(ax, (a, y), (b, y), color=c, lw=1.8, head=True), ax.text((a + b) / 2 - .15, y + .42, t, ha='center', va='center', color=c))
    for x, w, t in ((2.6, 3.7, '3-phase\nto\n2-phase'), (7.6, 3.6, 'Stationary\nto\nrotating'), (17.1, 3.6, 'Rotating\nto\nstationary'), (22, 3.5, 'SVM')): box(ax, x, 4.1, w, 4, t, fill='#f3ead6')
    ax.add_patch(Rectangle((12.4, 4.1), 3.6, 4, fill=False, ec=INK, lw=1.8)); box(ax, 12.6, 6.35, 3.2, 1.45, '$d$ controller', fill='#f3ead6', fontsize=15); box(ax, 12.6, 4.4, 3.2, 1.45, '$q$ controller', fill='#f3ead6', fontsize=15)
    for k, (y, n) in enumerate(((7.4, 'A'), (6.1, 'B'), (4.8, 'C'))): X(.1, 2.6, y, 'Phase ' + n, PHASE[k]); X(25.5, 28.6, y, 'Phase ' + n, PHASE[k])
    for y, p, q, c in ((7.1, r'$\alpha$', '$d$', RED), (5.1, r'$\beta$', '$q$', BLUE)): X(6.3, 7.6, y, p, c); X(11.2, 12.6, y, q, c); X(15.8, 17.1, y, q, c); X(20.7, 22, y, p, c)
    for x, k in ((.4, 'abc'), (6.1, 'ab'), (11, 'dc'), (15.6, 'dc'), (20.5, 'ab'), (26, 'pwm')): icon(ax, x, 9.55, k)
    for y, r in ((2.1, ((0, 6.7, '3-phase system', ORANGE, '#f4f4f4'), (6.7, 22.5, '2-phase system', ORANGE, '#e9e9e9'), (22.5, 30, '3-phase system', ORANGE, '#f4f4f4'))), (.4, ((0, 11.6, 'Stationary reference frame', BLUE, '#e6ecf6'), (11.6, 16.5, 'Rotating frame', RED, '#fbe8eb'), (16.5, 30, 'Stationary reference frame', BLUE, '#e6ecf6')))):
        for a, b, t, c, fc in r: ax.add_patch(Rectangle((a, y), b - a, 1.5, fc=fc, ec='white', lw=2)); ax.text((a + b) / 2, y + .75, t, color=c, ha='center', va='center')
    return f

def summ(ax, x, y, minus='b', r=.34):
    ax.add_patch(Circle((x, y), r, fc='white', ec=INK, lw=1.8, zorder=3)); q = r * .7; [ax.plot([x - q, x + q], [y - s * q, y + s * q], color=INK, lw=1.4, zorder=4) for s in (1, -1)]
    dx, dy = {'b': (.32, -.55), 't': (.32, .55), 'l': (-.6, .35)}[minus]; ax.text(x + dx, y + dy, '\u2212', ha='center', va='center')
def lk(ax, *p, c=INK, head=True, t=None, at=None, ha='center'):
    wire(ax, *p, color=c, lw=1.9, head=head)
    if t: ax.text(*at, t, ha=ha, va='center', color=c)
FB, FC = '#e6ecf6', '#f3ead6'
@fig('EE464/A15_pmsm_foc')
def pmsm():
    f, ax = canvas(15.5, 7.6, (-.2, 31), (-.6, 14.7)); y, yd = 12, 9.6; B = lambda x, y0, w, h, t, fc=FC: box(ax, x, y0 - h / 2, w, h, t, fill=fc)
    lk(ax, (.2, y), (1.86, y), t=r'$\alpha_{ref}$', at=(.8, y + .55)); summ(ax, 2.2, y); lk(ax, (2.54, y), (3.4, y)); B(3.4, y, 1.6, 1.4, 'PI'); lk(ax, (5, y), (7.16, y), t=r'$\omega_{ref}$', at=(6, y + .55)); summ(ax, 7.5, y); lk(ax, (7.84, y), (8.7, y)); B(8.7, y, 1.6, 1.4, 'PI'); lk(ax, (10.3, y), (12.46, y), t='$i_{q,ref}$', at=(11.3, y + .6)); summ(ax, 12.8, y); lk(ax, (13.14, y), (14.6, y)); B(14.6, y, 1.6, 1.4, 'PI'); lk(ax, (16.2, y), (17.8, y), t='$u_q$', at=(16.95, y + .5))
    lk(ax, (11, yd), (13.36, yd), t='$i_{d,ref}=0$', at=(10.9, yd), ha='right'); summ(ax, 13.7, yd); lk(ax, (14.04, yd), (14.6, yd)); B(14.6, yd, 1.6, 1.4, 'PI'); lk(ax, (16.2, yd), (17.8, yd), t='$u_d$', at=(16.95, yd + .5))
    B(17.8, 10.8, 2, 4.4, 'Inverse\nPark\n2/2'); B(21.4, 10.8, 2.1, 4.4, 'Inverse\nClarke\n2/3'); B(24.9, 10.8, 1.7, 4.4, 'SV\nPWM'); [lk(ax, (19.8, q), (21.4, q), t=n, at=(20.55, q + .45)) for q, n in ((y, r'$u_\alpha$'), (yd, r'$u_\beta$'))]
    for k, (q, n) in enumerate(((12.3, 'U'), (10.8, 'V'), (9.3, 'W'))): lk(ax, (23.5, q), (24.9, q), c=PHASE[k], t=f'$u_{n}$', at=(24.15, q + .45)); lk(ax, (26.6, q), (27.6, q), c=PHASE[k])
    B(27.6, 10.8, 3.4, 4.4, 'Three-phase\ninverter\n(6 switches)', FB)
    xs = (28.5, 29.35, 30.2)
    for k, (x, q, n) in enumerate(zip(xs, (6.6, 5.8, 5.0), 'UVW')): lk(ax, (x, 8.6), (x, 3.35), c=PHASE[k]); ax.plot(x, q, 'o', color=PHASE[k], ms=7); lk(ax, (x, q), (23.5, q), c=PHASE[k], t=f'$i_{n}$', at=(25.6, q + .42)); ax.text(x, 8.2, '') 
    ax.add_patch(Circle((29.35, 2), 1.45, fc=FB, ec=INK, lw=1.8)); ax.text(29.35, 2, 'PMSM', ha='center', va='center'); B(21.4, 5.8, 2.1, 2.7, 'Clarke\n3/2'); B(17.8, 5.8, 2, 2.7, 'Park\n2/2'); [lk(ax, (21.4, q), (19.8, q), t=n, at=(20.6, q + .45)) for q, n in ((6.4, r'$i_\alpha$'), (5.1, r'$i_\beta$'))]
    lk(ax, (17.8, 6.4), (13.7, 6.4), (13.7, yd - .34), t='$i_d$', at=(16.2, 6.85)); lk(ax, (17.8, 5.1), (12.8, 5.1), (12.8, y - .34), t='$i_q$', at=(16.2, 5.5))
    B(22.6, 2, 2.9, 1.8, 'Absolute\nencoder', FB); lk(ax, (27.9, 2), (25.5, 2)); lk(ax, (22.6, 2), (2.2, 2), (2.2, y - .34), t=r'$\alpha$', at=(21.4, 2.45)); B(6.5, 5.8, 2, 1.5, '$d/dt$'); lk(ax, (7.5, 2), (7.5, 5.05)); lk(ax, (7.5, 6.55), (7.5, y - .34), t=r'$\omega$', at=(7.95, 8.6)); ax.plot([7.5, 18.8], [2, 2], 'o', color=INK, ms=7); lk(ax, (18.8, 2), (18.8, 4.45)); lk(ax, (18.8, 7.15), (18.8, 8.6), t=r'$\alpha$', at=(19.2, 7.9)); ax.plot([18.8, 18.8], [4.45, 7.15], color=INK, lw=1.4, ls=(0, (2, 3)), zorder=0)
    ax.add_patch(Rectangle((-.1, .7), 27.1, 13.4, fill=False, ec=GREY, lw=1.6, ls=(0, (5, 4)), zorder=0)); ax.text(.3, 1.25, 'DSP', va='center', color=GREY); return f
@fig('EE464/A15_im_foc')
def im():
    f, ax = canvas(15.5, 7.8, (-.4, 31), (-1, 14.7)); y, yd = 12.4, 9.6; B = lambda x, y0, w, h, t, fc=FC, fs=FS: box(ax, x, y0 - h / 2, w, h, t, fill=fc, fontsize=fs)
    lk(ax, (.1, y), (1.86, y), t=r'$\omega_r^*$', at=(.7, y + .55)); summ(ax, 2.2, y); lk(ax, (2.54, y), (3.5, y)); B(3.5, y, 2.4, 1.6, 'Speed\nPI'); lk(ax, (5.9, y), (12.46, y), t='$i_{qs}^*$', at=(7.6, y + .55)); summ(ax, 12.8, y); lk(ax, (13.14, y), (14.6, y)); B(14.6, y, 1.6, 1.4, 'PI'); lk(ax, (16.2, y), (17.8, y), t='$v_{qs}^*$', at=(16.95, y + .55))
    lk(ax, (.1, yd), (3.5, yd), t=r'$\psi_r^*$', at=(.7, yd + .55)); B(3.5, yd, 2.4, 1.6, r'$1/L_m$'); lk(ax, (5.9, yd), (13.36, yd), t='$i_{ds}^*$', at=(11.2, yd + .55)); summ(ax, 13.7, yd); lk(ax, (14.04, yd), (14.6, yd)); B(14.6, yd, 1.6, 1.4, 'PI'); lk(ax, (16.2, yd), (17.8, yd), t='$v_{ds}^*$', at=(16.95, yd + .55))
    B(17.8, 11, 3, 4.6, r'$dq\rightarrow\alpha\beta$' + '\n\n' + r'$\alpha\beta\rightarrow abc$'); lk(ax, (20.8, 11), (21.6, 11)); B(21.6, 11, 2, 4.6, 'PWM'); lk(ax, (23.6, 11), (26.2, 11), t='gate\nsignals', at=(24.85, 12.2)); B(26.2, 11, 4.2, 4.6, 'Three-phase\ninverter\n$V_{dc}$', FB)
    xs = (27.4, 28.3, 29.2)
    for k, (x, q, n) in enumerate(zip(xs, (6.9, 6.1, 5.3), 'abc')): lk(ax, (x, 8.7), (x, 3.55), c=PHASE[k]); ax.plot(x, q, 'o', color=PHASE[k], ms=7); lk(ax, (x, q), (20.8, q), c=PHASE[k], t=f'$i_{n}$', at=(24, q + .42))
    ax.add_patch(Circle((28.3, 2.2), 1.45, fc=FB, ec=INK, lw=1.8)); ax.text(28.3, 2.2, 'IM', ha='center', va='center'); B(17.8, 6.1, 3, 2.7, r'$abc\rightarrow dq$'); lk(ax, (17.8, 6.7), (13.7, 6.7), (13.7, yd - .34), t='$i_{ds}$', at=(16.4, 7.15)); lk(ax, (17.8, 5.5), (12.8, 5.5), (12.8, y - .34), t='$i_{qs}$', at=(16.4, 5.95))
    B(23, 2.2, 2.6, 1.6, 'Encoder', FB); lk(ax, (26.85, 2.2), (25.6, 2.2)); lk(ax, (23, 2.2), (22.2, 2.2), (22.2, -.4), (2.2, -.4), (2.2, y - .34), t=r'$\omega_r$', at=(21.5, .1)); B(6.7, 6.1, 5.2, 2.1, 'Slip:  ' + r'$\omega_{sl}=\dfrac{R_r}{L_r}\,\dfrac{i_{qs}^*}{i_{ds}^*}$', fs=16)
    ax.plot([8.5], [y], 'o', color=INK, ms=7); ax.plot([10.3], [yd], 'o', color=INK, ms=7); lk(ax, (8.5, y), (8.5, 7.15)); lk(ax, (10.3, yd), (10.3, 7.15)); lk(ax, (9.2, 5.05), (9.2, 2.54), t=r'$\omega_{sl}$', at=(9.85, 3.9)); ax.add_patch(Circle((9.2, 2.2), .34, fc='white', ec=INK, lw=1.8, zorder=3)); ax.text(9.2, 2.2, '+', ha='center', va='center', zorder=4); ax.plot([9.2], [-.4], 'o', color=INK, ms=7); lk(ax, (9.2, -.4), (9.2, 1.86)); lk(ax, (9.54, 2.2), (12.2, 2.2), t=r'$\omega_e$', at=(10.8, 2.7)); B(12.2, 2.2, 1.8, 1.6, r'$\int$'); lk(ax, (14, 2.2), (19.3, 2.2), (19.3, 4.75), t=r'$\theta_e$', at=(16.4, 2.7)); lk(ax, (19.3, 7.45), (19.3, 8.7), t=r'$\theta_e$', at=(19.95, 8.1)); ax.plot([19.3, 19.3], [4.75, 7.45], color=INK, lw=1.4, ls=(0, (2, 3)), zorder=0); return f

from A03_h import *
V = lambda r, t: np.array((r * np.cos(np.radians(t)), r * np.sin(np.radians(t))))
TEAL = '#00798c'; DASH = (0, (5, 4))

def _wind(ax, c, star, turn, names, r=1.75, lw=2.8, volts=None, neutral=False):
    """windings a, b, c in star or delta, drawn as their phasors. Delta: winding a lies between terminals A and B, the dot at A. Returns the terminals."""
    c = np.array(c, float); P = [c + V(r, t + turn) for t in (90, -30, 210)]
    for k in range(3):
        a, b = (c, P[k]) if star else (P[(k + 1) % 3], P[k]); ind(ax, a, b, L=1.05 if star else 1.5, color=PHASE[k], lw=lw); u = (b - a) / np.hypot(*(b - a)); n = np.array([-u[1], u[0]]); m = (a + b) / 2 + u * ((.68 if star else .92)) + .24 * n; ax.plot(*m, 'o', color=PHASE[k], ms=6.5, zorder=7)
    if star: dot(ax, c)
    for k, s in enumerate(names): term(ax, P[k]); T(ax, *(P[k] + V(.42, (90, -30, 210)[k] + turn)), s, fontsize=19)
    if neutral: q = c + V(.95, 150 + turn); ax.plot([c[0], q[0]], [c[1], q[1]], color=GREY, lw=1.8, ls=DASH, zorder=2); term(ax, q, color=GREY); T(ax, *(q + V(.36, 150 + turn)), '$N$' if names[0] == 'A' else '$n$', GREY)
    return P
def _cell(kind, title, lines):
    """primary and secondary drawn as phasors, line voltages with the shift, three facts"""
    f, ax = cv(-3.2, 15.8, -3.6, 4.0, .5); a, b = kind; VL, n = 10000, 25; v1 = VL / np.sqrt(3) if a == 'Y' else VL; v2 = v1 / n; vl = v2 * np.sqrt(3) if b == 'Y' else v2
    turn = (90 if a == 'Y' else 120) - (90 if b == 'Y' else 120); kv = lambda x: f'{x / 1000:.3g} kV' if x >= 1000 else f'{x:.0f} V'
    for c, star, t, nm, col, s, w in (((0, -.6), a == 'Y', 0, 'ABC', INK, VL, v1), ((6.0, -.6), b == 'Y', turn, 'abc', TEAL, vl, v2)):
        P = _wind(ax, c, star, t, nm, r=2.3, lw=3.2, neutral=star); o = V(1.0 if t < 0 else .8, 30 + t); q0, q1 = P[1] + o, P[0] + o; d = q1 - q0; ar(ax, q0 + .06 * d, q1 - .06 * d, col, 3.4, ms=22); m = (q0 + q1) / 2
        if t: f0 = q0 + .06 * d; e = f0 + V(1.9, 120); ax.plot([f0[0], e[0]], [f0[1], e[1]], color=INK, lw=1.8, ls=DASH, zorder=5); angle(ax, f0, 1.35, min(120, 120 + t), max(120, 120 + t), color=PURPLE)
        p = f0 + np.array((.2, -.35)) if t > 0 else m + V(.25, 30 + t); T(ax, *p, kv(s), col, ha='left', fontsize=20, fontweight='bold')
    ax.text(3.1, 3.6, '25 : 1', ha='center', va='center', color=GREY); ar(ax, (2.5, 3.0), (3.7, 3.0), GREY, 2.4)
    T(ax, -3.1, 3.55, title, ha='left', fontsize=25, fontweight='bold')
    for k, (h, s, col) in enumerate(lines): T(ax, 10.2, 3.5 - 1.85 * k, h, GREY, ha='left', fontsize=16); T(ax, 10.2, 2.75 - 1.85 * k, s, col, ha='left', fontsize=20, fontweight='bold' if col == PURPLE else 'normal')
    return f
F = ('line voltage ratio', 'phase shift', '3rd harmonic current', 'neutral, typical use')
@fig('EE361/C2_four_yy')
def four_yy(): return _cell('YY', 'Y-Y', list(zip(F, ('$n$', '0°', 'only with neutral wire', 'both sides; rare'), (INK,) * 4)))
@fig('EE361/C2_four_dd')
def four_dd(): return _cell('DD', 'Δ-Δ', list(zip(F, ('$n$', '0°', 'inside both deltas', 'none; industry, MV'), (INK,) * 4)))
@fig('EE361/C2_four_yd')
def four_yd(): return _cell('YD', 'Y-Δ', list(zip(F, (r'$\sqrt{3}\,n$', '30°, $V_{ab}$ lags', 'inside the delta', 'primary; step-down'), (PURPLE, PURPLE, INK, INK))))
@fig('EE361/C2_four_dy')
def four_dy(): return _cell('DY', 'Δ-Y', list(zip(F, (r'$n\,/\sqrt{3}$', '30°, $V_{ab}$ leads', 'inside the delta', 'secondary; step-up, LV'), (PURPLE, PURPLE, INK, INK))))

def _board(ax, x, star, up, lo, name, d=1.75, y=(0, 3.3), lines=True, fs=19):
    """three windings between two rows of terminals, joined by links: star = one bar, delta = end of each winding to the start of the next one"""
    cu = '#8a94a3'
    for k in range(3):
        q = x + k * d; ind(ax, (q, y[0]), (q, y[1]), .53 * (y[1] - y[0]), 5, -1, PHASE[k], 3.2, z=4); ax.plot(q + .3, y[1] - .55, 'o', color=PHASE[k], ms=6.5, zorder=7)
        if lines: wire(ax, (q, y[1]), (q, y[1] + .85)); T(ax, q, y[1] + 1.2, up[k], fontsize=fs + 1, fontweight='bold')
    if star: ax.plot([x, x + 2 * d], [y[0]] * 2, color=cu, lw=8, solid_capstyle='round', zorder=4); ax.plot([x + 2 * d, x + 2 * d + .75], [y[0]] * 2, color=GREY, lw=1.8, ls=DASH, zorder=3); T(ax, x + 2 * d + 1.0, y[0], '$N$' if up[0] == 'A' else '$n$', GREY, fontsize=fs)
    else:
        for k in (0, 1): ax.plot([x + k * d, x + (k + 1) * d], [y[0], y[1]], color=cu, lw=6, solid_capstyle='round', zorder=3.2)
        e = x + 2 * d; p = [(e, y[0]), (e, y[0] - .55), (x - .75, y[0] - .55), (x - .75, y[1]), (x, y[1])]; ax.plot(*zip(*p), color=cu, lw=6, solid_joinstyle='round', solid_capstyle='round', zorder=3.2)
    for k in range(3): term(ax, (x + k * d, y[0]), (x + k * d, y[1]))
    T(ax, x + d, y[0] - 1.1, name, fontsize=fs)
def _links(a, b):
    f, ax = cv(-1.2, 11.2, -1.6, 6.3, .55); _board(ax, 0, a == 'Y', 'ABC', '', 'primary ' + ('Y' if a == 'Y' else 'Δ'), y=(0, 4.6)); _board(ax, 6.7, b == 'Y', 'abc', '', 'secondary ' + ('Y' if b == 'Y' else 'Δ'), y=(0, 4.6))
    return f
@fig('EE361/C2_links_yy')
def links_yy(): return _links('Y', 'Y')
@fig('EE361/C2_links_dd')
def links_dd(): return _links('D', 'D')
@fig('EE361/C2_links_yd')
def links_yd(): return _links('Y', 'D')
@fig('EE361/C2_links_dy')
def links_dy(): return _links('D', 'Y')

@fig('EE361/C2_star_delta_windings')
def star_delta_windings():
    """left: the windings with their links at the terminals; right: the same connection as a circuit"""
    f, ax = cv(-1.3, 12.6, -1.7, 11.9, .56)
    for oy, star in ((6.8, True), (0, False)):
        _board(ax, 0, star, 'ABC', '', '', d=1.45, y=(oy, oy + 3.3)); T(ax, 5.6, oy + 4.55, 'Star connection' if star else 'Delta connection', fontsize=21); T(ax, 5.35, oy + 1.7, r'$\equiv$', fontsize=32)
        P = _wind(ax, (8.7, oy + (1.55 if star else 1.25)), star, 0, ('', '', ''), r=2.05, neutral=False); y = (P[0][1], P[1][1], oy - .75)
        wire(ax, P[0], (11.6, y[0])); wire(ax, P[1], (11.6, y[1])); wire(ax, P[2], (P[2][0], y[2]), (11.6, y[2]))
        if star: ax.plot([8.7, 11.6], [oy + 1.55] * 2, color=GREY, lw=1.8, ls=DASH, zorder=1); term(ax, (11.6, oy + 1.55), color=GREY); T(ax, 12.1, oy + 1.55, '$N$', GREY)
        for q, s in zip(y, 'ABC'): term(ax, (11.6, q)); T(ax, 12.1, q, s, fontsize=20, fontweight='bold')
        for p in P: dot(ax, p, ms=7)
    return f

@fig('EE361/C2_power_y_delta')
def power_y_delta():
    """the same line values, two connections: 400 V, 10 A"""
    f, ax = cv(-1.2, 12.0, -1.4, 10.6, .58)
    for oy, star in ((5.9, True), (0, False)):
        P = _wind(ax, (5.2, oy + 1.6), star, 0, ('', '', ''), r=2.0); y = (oy + 3.6, P[1][1], oy - .6)
        wire(ax, (0, y[0]), P[0]); wire(ax, (0, y[2]), (P[1][0], y[2]), P[1]); wire(ax, (0, P[2][1]), P[2]); L = (y[0], P[2][1], y[2])
        for q, s in zip(L, 'ACB'): term(ax, (0, q)); T(ax, -.55, q, s, fontsize=20, fontweight='bold')
        for p in P: dot(ax, p, ms=7)
        ar(ax, (.9, y[0] + .3), (2.2, y[0] + .3), RED, 2.8); T(ax, 1.55, y[0] + .75, '10 A', RED, fontsize=20); ar(ax, (.55, y[2] + .2), (.55, y[0] - .2), BLUE, 2.4); T(ax, .8, oy + 2.45, '400 V', BLUE, ha='left', fontsize=20)
        T(ax, 8.0, oy + 3.15, 'Y' if star else 'Δ', fontsize=26, fontweight='bold', ha='left'); T(ax, 8.0, oy + 2.15, '$V_{ph}$ = ' + ('231 V' if star else '400 V'), BLUE, ha='left', fontsize=20); T(ax, 8.0, oy + 1.4, '$I_{ph}$ = ' + ('10 A' if star else '5.77 A'), RED, ha='left', fontsize=20); T(ax, 8.0, oy + .5, r'$3\,V_{ph}I_{ph}$ = 6.93 kVA', PURPLE, ha='left', fontsize=20)
    ax.plot([-.8, 11.9], [4.75, 4.75], color=LIGHT, lw=1.4); return f


@fig('EE361/C2_three_phase_tests')
def three_phase_tests():
    """both tests of the 100 kVA transformer of the nameplate, three lines, instruments and readings"""
    f, ax = cv(-1.0, 10.9, -1.5, 11.2, .62)
    for oy, short in ((6.1, True), (0, False)):
        Y = (oy + 3.0, oy + 1.6, oy + .2); xc = 6.35; r = 1.55
        for y, s in zip(Y, 'ABC' if short else 'abc'):
            wire(ax, (0, y), (xc, y)); wire(ax, (xc + 1.6, y), (10.1, y), lw=4 if short else 2.2); term(ax, (0, y)); T(ax, -.55, y, s, fontsize=20, fontweight='bold')
            if not short: term(ax, (10.1, y))
        if short: ax.plot([10.1, 10.1], [Y[2], Y[0]], color=INK, lw=8, solid_capstyle='round', zorder=4)
        for x, k in ((xc, 1 if short else 0), (xc + 1.6, 0 if short else 1)): ax.add_patch(Circle((x, Y[1]), r, fc='white', ec=INK, lw=2.6, zorder=5 if x == xc else 4.9))
        ax.add_patch(Circle((xc + 1.6, Y[1]), r, fc='none', ec=INK, lw=2.6, zorder=6))
        T(ax, xc - .55, Y[1], 'Δ' if short else 'Y', fontsize=26); T(ax, xc + 2.15, Y[1], 'Y' if short else 'Δ', fontsize=26); T(ax, xc + 2.25, Y[1] - 2.0, '415 V side' if short else '11 kV side', GREY, fontsize=16); T(ax, xc - .75, Y[1] - 2.0, '11 kV side' if short else '415 V side', GREY, fontsize=16)
        wire(ax, (.9, Y[0]), (.9, Y[1])); dot(ax, (.9, Y[0]), (.9, Y[1]), ms=7); meter(ax, .9, (Y[0] + Y[1]) / 2, 'V', .42, BLUE); meter(ax, 2.3, Y[0], 'A', .42, RED); box(ax, 3.15, Y[2] - .35, .95, Y[0] - Y[2] + .7, 'W', ORANGE, lw=2.4, fontsize=21); ax.patches[-1].set_zorder(5); ax.texts[-1].set_zorder(9)
        T(ax, -.9, oy + 4.75, 'Short-circuit test, rated current' if short else 'Open-circuit test, rated voltage', ha='left', fontsize=21, fontweight='bold')
        T(ax, .9, Y[2] - .75, '427 V' if short else '415 V', BLUE, fontsize=20); T(ax, 2.3, oy + 3.75, '5.25 A' if short else '$I_0$', RED, fontsize=20); T(ax, 3.63, Y[2] - .75 - .15, '1750 W' if short else '145 W', ORANGE, fontsize=20, fontweight='bold')
    return f

from A03_h import *
DASH = (0, (5, 4)); BROWN = '#8a5a2b'
def trafo(ax, x, y0, y1, L=2.0, n=5, gap=1.0, names=None, dots=None):
    """vertical windings at x and x + gap between y0 and y1, two core lines; dots = 't' or 'b' per side"""
    ind(ax, (x, y1), (x, y0), L=L, n=n, side=1, lw=2.6); ind(ax, (x + gap, y1), (x + gap, y0), L=L, n=n, side=-1, lw=2.6); m = x + gap / 2
    for q in (m - .07, m + .07): ax.plot([q, q], [(y0 + y1) / 2 - L / 2 - .1, (y0 + y1) / 2 + L / 2 + .1], color=INK, lw=2)
    for s, k in ((x - .28, 0), (x + gap + .28, 1)):
        if dots: ax.plot(s, (y0 + y1) / 2 + (L / 2 + .08) * (1 if dots[k] == 't' else -1), 'o', color=RED, ms=11, zorder=8)
def rbox(ax, x, y, w=.5, h=1.2, color=INK, fc='white'): ax.add_patch(Rectangle((x - w / 2, y - h / 2), w, h, fc=fc, ec=color, lw=2.6, zorder=5))

@fig('EE361/C2_dots')
def dots():
    """a : 1 transformer with the dots at the same and at opposite ends; the waveforms follow from the dots (a = 2)"""
    f = plt.figure(figsize=(14.6, 7.0)); t = np.linspace(0, 4 * np.pi, 600)
    for k, (d, s) in enumerate((('tt', 1), ('tb', -1))):
        ax = f.add_axes([0, .5 - .5 * k, .6, .5]); ax.set_xlim(-.3, 11.5); ax.set_ylim(-.6, 4.0); ax.set_aspect('equal'); ax.axis('off')
        wire(ax, (1.2, 0), (1.2, 3), (4.6, 3)); wire(ax, (1.2, 0), (4.6, 0)); source(ax, 1.2, 1.5, .55, 'ac'); trafo(ax, 4.6, 0, 3, dots=d); wire(ax, (5.6, 3), (9.4, 3), (9.4, 0), (5.6, 0)); rbox(ax, 9.4, 1.5); T(ax, 9.95, 1.5, '$Z_L$', ha='left', fontsize=22)
        T(ax, 5.1, 3.62, '$a : 1$', fontsize=22); ar(ax, (2.1, 3.3), (3.3, 3.3), RED, 2.6); T(ax, 2.7, 3.7, '$I_P$', RED, fontsize=21)
        a, b = ((6.9, 3.3), (8.1, 3.3)) if s > 0 else ((8.1, 3.3), (6.9, 3.3)); ar(ax, a, b, RED, 2.6); T(ax, 7.5, 3.7, '$I_S$', RED, fontsize=21)
        for x, n in ((3.0, '$V_P$'), (7.4, '$V_S$')): T(ax, x, 2.5, '+', BLUE, fontsize=20); T(ax, x, 1.5, n, BLUE, fontsize=23); T(ax, x, .5, M, BLUE, fontsize=20)
        w = f.add_axes([.655, .545 - .5 * k, .32, .37]); w.axis('off'); w.set_xlim(-.2, 13.6); w.set_ylim(-1.15, 1.35); ar(w, (0, 0), (13.4, 0), lw=1.5); ar(w, (0, -1.1), (0, 1.32), lw=1.5); w.text(13.3, -.24, '$t$', ha='center', fontsize=19)
        w.plot(t, np.sin(t), color=BLUE, lw=3.2); w.plot(t, .5 * s * np.sin(t), color='#00798c', lw=3.2); w.text(1.7, 1.13, '$v_P$', color=BLUE, fontsize=22, ha='center'); w.text(4.75 if s < 0 else 7.85, .72 if s < 0 else .2, '$v_S$', color='#00798c', fontsize=22, ha='center')
        w.text(6.6, 1.36, 'in phase' if s > 0 else 'reversed: 180°', ha='center', va='center', fontsize=20, fontweight='bold', color=INK if s > 0 else PURPLE, bbox=dict(fc='white', ec='none', pad=2))
    return f

@fig('EE361/C2_laminations')
def laminations():
    """the same core section, solid and cut into sheets; the flux comes out of the front face; loss per volume ~ 1/n²"""
    f, ax = cv(-.4, 18.0, -2.9, 6.6, .62); W, H, D = 4.2, 4.2, (1.5, 1.05); from matplotlib.patches import FancyArrowPatch
    for j, (n, name) in enumerate(((1, 'solid core'), (3, '3 sheets'), (12, '12 sheets'))):
        o = 6.0 * j; g = 0 if n == 1 else .1 if n == 3 else .06; w = (W - g * (n - 1)) / n
        for k in range(n):                                                                       # the front of each sheet hides the side of the sheet on its left
            x = o + k * (w + g); solid(ax, [(x, 0), (x + w, 0), (x + w, H), (x, H)], (), D, z=2 + k * .2, lw=1.6 if n < 12 else 1.1)
        for k in range(n):
            x = o + k * (w + g); i, r = (.45, .5) if n == 1 else (.22, .25) if n == 3 else (.075, .07); q = np.array(smooth([(x + i, .45), (x + w - i, .45), (x + w - i, H - .45), (x + i, H - .45)], r)); q = np.vstack([q, q[:1]]); ax.plot(q[:, 0], q[:, 1], color=RED, lw={1: 5.5, 3: 3.2, 12: 1.5}[n], zorder=7)
            if n < 12: ar(ax, (x + w - i, H / 2 + .3), (x + w - i, H / 2 - .35), RED, {1: 4, 3: 2.6}[n], 7.1, {1: 34, 3: 24}[n]); ar(ax, (x + i, H / 2 - .3), (x + i, H / 2 + .35), RED, {1: 4, 3: 2.6}[n], 7.1, {1: 34, 3: 24}[n])
        if n == 1:
            for a in (1.4, 2.8):
                for b in (1.3, 2.9): ax.add_patch(Circle((a, b), .24, fc='white', ec=GREEN, lw=2.2, zorder=7)); ax.add_patch(Circle((a, b), .08, fc=GREEN, ec='none', zorder=7.1))
            T(ax, 2.1, 2.1, '$B$ rises', GREEN)
        T(ax, o + W / 2, -.55, name, fontsize=21); p = 100 / n ** 2; ax.add_patch(Rectangle((o, -2.0), 4.2, .55, fc=SOFT, ec='none')); ax.add_patch(Rectangle((o, -2.0), 4.2 * p / 100, .55, fc=RED, ec='none')); T(ax, o + W / 2, -2.55, 'eddy loss ' + {1: '100 %', 3: '11 %', 12: '0.7 %'}[n], RED, fontsize=21, fontweight='bold')
    T(ax, .2, 6.0, 'flux along the sheets, out of the front face', GREEN, ha='left', fontsize=18); return f

def _z(ax, a, b, y, color=INK, kind='r', lw=2.8): (res if kind == 'r' else ind)(ax, (a, y), (b, y), color=color, lw=lw)
@fig('EE361/C2_sc_currents')
def sc_currents():
    """short-circuit test of the 10 kVA transformer from the 2300 V side: 92 V drive 4.35 A through the series branch and 8 mA through the parallel branch"""
    f, ax = cv(-1.6, 11.6, -.9, 5.6, .66); g = '#a9a9a9'
    wire(ax, (0, 0), (10, 0)); wire(ax, (0, 4), (4.6, 4), lw=2.8); wire(ax, (3.2, 4), (3.2, 3.3), color=g); wire(ax, (3.2, .7), (3.2, 0), color=g); wire(ax, (2.4, 3.3), (4.0, 3.3), color=g); wire(ax, (2.4, .7), (4.0, .7), color=g); res(ax, (2.4, 3.3), (2.4, .7), color=g); ind(ax, (4.0, 3.3), (4.0, .7), color=g, side=1)
    T(ax, 1.95, 2.0, '$R_c$', g, fontsize=20, ha='right'); T(ax, 4.55, 2.0, '$X_m$', g, fontsize=20, ha='left'); _z(ax, 4.6, 7.0, 4, ORANGE); _z(ax, 7.0, 9.4, 4, GREEN, 'l'); wire(ax, (9.4, 4), (10, 4), (10, 0), lw=5); T(ax, 5.8, 4.65, '$R_{eq}$', ORANGE, fontsize=22); T(ax, 8.2, 4.65, '$X_{eq}$', GREEN, fontsize=22); T(ax, 10.3, 2, 'short', ha='left')
    term(ax, (0, 0), (0, 4)); ar(ax, (0, .35), (0, 3.65), BLUE, 2.6); T(ax, -.25, 2.25, '92 V', BLUE, ha='right', fontsize=21); T(ax, -.25, 1.65, '4 %', BLUE, ha='right', fontsize=17)
    ar(ax, (.6, 4.3), (2.4, 4.3), RED, 6, ms=30); T(ax, 1.4, 4.95, '4.35 A', RED, fontsize=23, fontweight='bold'); ar(ax, (3.2, 3.95), (3.2, 3.35), RED, 1.6, ms=14); T(ax, 3.4, 3.62, '0.008 A', RED, ha='left', fontsize=19); ar(ax, (6.0, 3.2), (7.8, 3.2), RED, 6, ms=30); T(ax, 6.9, 2.65, '4.35 A', RED, fontsize=20); T(ax, 7.2, 1.45, 'copper loss 190 W', ORANGE, fontsize=19); T(ax, 7.2, .75, 'core loss 0.16 W', GREY, fontsize=19); return f
@fig('EE361/C2_sc_series')
def sc_series():
    """what is left: one resistance that takes all the power, one reactance; the three readings beside it"""
    f, ax = cv(-1.6, 11.8, -2.5, 5.4, .66)
    wire(ax, (0, 0), (10, 0)); wire(ax, (0, 4), (2.2, 4), lw=2.8); _z(ax, 2.2, 5.2, 4, ORANGE); _z(ax, 5.2, 8.6, 4, GREEN, 'l'); wire(ax, (8.6, 4), (10, 4), (10, 0), lw=5); term(ax, (0, 0), (0, 4)); ar(ax, (0, .35), (0, 3.65), BLUE, 2.6); T(ax, -.25, 2, '$V_{sc}$', BLUE, ha='right', fontsize=23); ar(ax, (.5, 4.3), (1.8, 4.3), RED, 4, ms=24); T(ax, 1.15, 4.85, '$I_{sc}$', RED, fontsize=23)
    T(ax, 3.7, 4.75, "$R_{eq} = R_1 + R'_2$", ORANGE, fontsize=21); T(ax, 7.2, 4.75, "$X_{eq} = X_1 + X'_2$", GREEN, fontsize=21); rng = np.linspace(.3, 1, 8)
    for q in rng: ax.add_patch(Circle((3.7, 4), .95 * q, fc='#ff6a1f', ec='none', alpha=.055, zorder=1))
    ar(ax, (3.7, 3.4), (3.7, 2.2), ORANGE, 5, ms=28); T(ax, 3.7, 1.75, 'all of $P_{sc}$', ORANGE, fontsize=21); T(ax, 3.7, 1.15, '190 W', ORANGE, fontsize=21, fontweight='bold'); T(ax, 7.2, 2.6, 'takes no power', GREEN, fontsize=19)
    brace(ax, (10, -.35), (0, -.35), .35); T(ax, 5, -1.3, r'$V_{sc}\,/\,I_{sc} = |R_{eq} + jX_{eq}|$', fontsize=23); T(ax, 5, -2.05, '92 V / 4.35 A = 21.1 Ω', fontsize=19, color=GREY); return f
@fig('EE361/C2_example_answer')
def example_answer():
    f, ax = cv(-1.8, 11.8, -.8, 5.5, .66)
    wire(ax, (0, 0), (10.4, 0)); wire(ax, (0, 4), (4.6, 4)); wire(ax, (3.0, 4), (3.0, 3.4)); wire(ax, (3.0, .6), (3.0, 0)); wire(ax, (2.0, 3.4), (4.0, 3.4)); wire(ax, (2.0, .6), (4.0, .6)); res(ax, (2.0, 3.4), (2.0, .6), color=BROWN, lw=3); ind(ax, (4.0, 3.4), (4.0, .6), color=PURPLE, side=1, lw=3); dot(ax, (3, 4), (3, 0))
    _z(ax, 4.8, 7.2, 4, ORANGE, lw=3); wire(ax, (4.6, 4), (4.8, 4)); _z(ax, 7.2, 9.6, 4, GREEN, 'l', 3); wire(ax, (9.6, 4), (10.4, 4)); term(ax, (0, 0), (0, 4), (10.4, 0), (10.4, 4))
    T(ax, 1.65, 2.0, '1763 Ω', BROWN, ha='right', fontsize=21); T(ax, 4.55, 2.0, 'j534 Ω', PURPLE, ha='left', fontsize=21); T(ax, 6.0, 4.65, '0.558 Ω', ORANGE, fontsize=21); T(ax, 8.4, 4.65, 'j2.13 Ω', GREEN, fontsize=21); T(ax, -.3, 2, '$V_1$\n230 V', BLUE, ha='right', fontsize=20); T(ax, 10.3, 2, "$V'_2$", BLUE, fontsize=22, ha='center')
    T(ax, 3.0, -.5, 'from the no-load test', GREY, fontsize=17); T(ax, 7.2, 3.3, 'from the short-circuit test', GREY, fontsize=17); return f

RR, XX = .019, np.sqrt(.04 ** 2 - .019 ** 2)                                                    # 10 kVA: 190 W and 4 % short-circuit voltage
def reg(x, pf, s): return abs(1 + x * (pf - 1j * s * np.sqrt(1 - pf ** 2)) * (RR + 1j * XX)) - 1    # s = +1 lagging, -1 leading, constant V2
@fig('EE361/C2_regulation_meters')
def regulation_meters():
    """the same transformer without and with load; full load 0.8 lagging"""
    f, ax = cv(-1.0, 13.4, -.7, 11.0, .62); v = 230 * (1 + reg(1, .8, 1))
    for oy, load in ((6.0, False), (0, True)):
        wire(ax, (.3, oy), (.3, oy + 3), (3.4, oy + 3)); wire(ax, (.3, oy), (3.4, oy)); source(ax, .3, oy + 1.5, .55, 'ac'); trafo(ax, 3.4, oy, oy + 3); wire(ax, (4.4, oy + 3), (8.4, oy + 3)); wire(ax, (4.4, oy), (10.4, oy), (10.4, oy + .9)); wire(ax, (6.4, oy), (6.4, oy + 3)); dot(ax, (6.4, oy), (6.4, oy + 3), ms=7); meter(ax, 6.4, oy + 1.5, 'V', .6, BLUE)
        term(ax, (8.4, oy + 3), (9.6, oy + 3)); ax.plot([8.4, 9.6 if load else 9.35], [oy + 3, oy + 3 if load else oy + 3.8], color=INK, lw=3.4, zorder=7); wire(ax, (9.6, oy + 3), (10.4, oy + 3), (10.4, oy + 2.1)); rbox(ax, 10.4, oy + 1.5, .7, 1.4, fc='#fdeaec' if load else 'white'); T(ax, 11.0, oy + 1.5, 'load', ha='left')
        T(ax, 7.2, oy + 1.5, f'{230 if load else v:.1f} V', BLUE, ha='left', fontsize=22, fontweight='bold'); T(ax, .3, oy + 4.35, 'Full load' if load else 'No load', ha='left', fontsize=22, fontweight='bold')
        if load: ar(ax, (7.0, oy + 3.35), (8.1, oy + 3.35), RED, 4, ms=22); T(ax, 7.55, oy + 3.85, '$I_2$', RED, fontsize=21)
    T(ax, 6.2, 4.95, '', INK); T(ax, 12.6, 10.35, f'({v:.1f} {M} 230) / 230 = {100 * (v / 230 - 1):.2f} %', PURPLE, ha='right', fontsize=21, fontweight='bold'); return f
@fig('EE361/C2_three_loads')
def three_loads():
    """output voltage against load current for the same transformer, primary voltage constant (V2 = 100 % / (1 + reg))"""
    f, ax = plot(8.6, 6.2, 'Load current (% of rated)', 'Output voltage (% of no load)'); x = np.linspace(0, 1.25, 200)
    def vout(x, pf, s):                                                                          # source 1, current x at the angle of V2
        V = np.ones_like(x)
        for _ in range(30): V = 1 / (1 + (abs(1 + x / V * (pf - 1j * s * np.sqrt(1 - pf ** 2)) * (RR + 1j * XX)) - 1))
        return V
    for pf, s, c, n, dy in ((.7, 1, GREEN, 'inductive, pf 0.7', -.55), (1, 1, ORANGE, 'resistive', .42), (.7, -1, PURPLE, 'capacitive, pf 0.7', .5)):
        y = 100 * vout(x, pf, s); ax.plot(100 * x, y, color=c, lw=3.6); ax.plot(100, 100 * vout(np.array([1.]), pf, s)[0], 'o', color=c, ms=10); i = 108; ax.text(66 if s > 0 and pf < 1 else 72, np.interp(66 if s > 0 and pf < 1 else 72, 100 * x, y) + dy, n, color=c, ha='right' if s > 0 and pf < 1 else 'center', va='center', fontsize=19)
    ax.axhline(100, color=INK, lw=1.8, ls=DASH, zorder=1); ax.set_xlim(0, 126); ax.set_ylim(94.8, 102.2); ax.axvline(100, color=GREY, lw=1.2, ls=DASH, zorder=0); ax.text(123, 96.7, r'$V_{reg}>0$', ha='right', va='center', fontsize=20); ax.text(123, 100.45, r'$V_{reg}<0$', ha='right', va='center', fontsize=20, color=PURPLE); return f
@fig('EE361/C2_efficiency_measured')
def efficiency_measured():
    """10 kVA, 0.8 pf: 8000 W out, 290 W loss. All readings within 1 %: efficiency from the two powers and from the losses"""
    f, ax = plot(9.6, 6.0, 'Efficiency (%)', '', True); e = 8000 / 8290 * 100; a, b = e * .99 / 1.01, e * 1.01 / .99; c, d = 100 * (1 - 290 * 1.01 / (8290 * .99)), 100 * (1 - 290 * .99 / (8290 * 1.01))
    for y, p, q, col, s, m in ((1, a, b, RED, r'from $P_{out}/P_{in}$, two wattmeters', f'{a:.1f} … {b:.1f} %'), (0, c, d, GREEN, 'from the losses, measured by the two tests', f'{c:.2f} … {d:.2f} %')):
        ax.plot([p, q], [y, y], color=col, lw=16, solid_capstyle='butt', alpha=.9); ax.text(94.1, y + .36, s, color=col, va='center', fontsize=19, bbox=dict(fc='white', ec='none', pad=2)); ax.text(98.85, y, m, color=col, va='center', ha='left', fontsize=18)
    ax.axvline(e, color=INK, lw=1.8, ls=DASH, zorder=0); ax.text(e, 1.72, 'true value 96.5 %', ha='center', va='center', bbox=dict(fc='white', ec='none', pad=2)); ax.set_xlim(94, 100.4); ax.set_ylim(-.55, 1.85); ax.set_yticks([]); ax.spines['left'].set_visible(False); ax.set_xticks([94, 95, 96, 97, 98, 99, 100]); return f

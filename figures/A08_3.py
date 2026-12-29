"""EE362/17 single-phase motors, EE462/03 DC motors"""
from kit import *
from A08_h import *
from scipy.interpolate import PchipInterpolator

@fig('EE362/twophase')
def twophase():
    f, ax = plt.subplots(figsize=(11, 4.4)); x = np.linspace(0, 2 * np.pi, 500); ax.spines[:].set_visible(False); ax.set_xticks([]); ax.set_yticks([])
    for k in range(1, 9): ax.plot([k * np.pi / 4] * 2, [-1.2, 1.2], color=SOFT, lw=1.2, zorder=0)
    for y in (-1, -.5, .5, 1): ax.plot([0, 2 * np.pi], [y, y], color=SOFT, lw=1.2, zorder=0)
    ax.plot(x, np.sin(x), color=RED); ax.plot(x, np.cos(x), color=BLUE, ls=(0, (5, 3))); axis(ax, '$y$', '$x$', y=(-1.15, 1.15)); xmarks(ax, {k * np.pi / 4: n for k, n in zip(range(1, 9), (r'$\frac{1}{4}\pi$', r'$\frac{1}{2}\pi$', r'$\frac{3}{4}\pi$', r'$\pi$', r'$\frac{5}{4}\pi$', r'$\frac{3}{2}\pi$', r'$\frac{7}{4}\pi$', r'$2\pi$'))})
    for y, n in ((1, '1'), (.5, r'$\frac{1}{2}$'), (0, '0'), (-.5, r'$-\frac{1}{2}$'), (-1, '\u22121')): ymark(ax, y, n)
    ax.text(2.35, .86, r'$\sin(x)$', color=RED); ax.text(4.72, .86, r'$\cos(x)$', color=BLUE); return f

def pct(ymax, both, main, sw, labels):
    f, ax = plot(8, 6.6, 'Percent synchronous speed', 'Percent torque'); x = np.linspace(0, 100, 600); B, M = PchipInterpolator(*zip(*both))(x), PchipInterpolator(*zip(*main))(x); a = x <= sw
    ax.plot(x[a], B[a], color=RED, lw=3); ax.plot(x[~a], B[~a], color=RED, lw=2.2, ls=(0, (5, 3))); ax.plot(x[a], M[a], color=BLUE, lw=2.2, ls=(0, (5, 3))); ax.plot(x[~a], M[~a], color=BLUE, lw=3); ax.plot([sw, sw], [M[a][-1], B[a][-1]], color=INK, lw=3); ax.plot([sw, sw], [0, M[a][-1]], color=GREY, lw=1.6, ls=(0, (4, 3)))
    ax.set_xlim(0, 101); ax.set_ylim(0, ymax); ax.set_xticks(range(0, 101, 20)); ax.set_yticks(range(0, ymax + 1, 100)); ax.text(sw - 1.2, 12, 'Switching speed', rotation=90, ha='right', va='bottom', fontsize=16)
    for (n, p, q), c in zip(labels, (RED, BLUE)): ax.annotate(n, p, q, color=c, ha='center', va='center', arrowprops=dict(arrowstyle='-|>', color=c, lw=1.3, mutation_scale=13), bbox=dict(fc='white', ec='none', pad=2))
    return f
@fig('EE362/split_phase_torque')
def split_phase_torque(): return pct(400, [(0, 166), (15, 142), (30, 155), (45, 200), (60, 252), (72, 276), (80, 258), (88, 205), (95, 105), (99.5, 0), (100, -5)], [(0, 0), (20, 35), (40, 78), (60, 140), (72, 195), (80, 225), (86, 215), (92, 180), (97, 90), (99.5, 0), (100, -5)], 79, (('Main and\nauxiliary winding', (47, 208), (28, 262)), ('Main winding\nonly', (50, 107), (24, 100))))
@fig('EE362/capacitor_start_torque')
def capacitor_start_torque(): return pct(450, [(0, 342), (20, 378), (43, 392), (60, 380), (76, 332), (85, 265), (93, 165), (99.5, 0), (100, -5)], [(0, 0), (20, 35), (40, 88), (60, 172), (76, 243), (81, 250), (88, 225), (95, 130), (99.5, 0), (100, -5)], 76, (('Main and\nauxiliary windings', (52, 389), (38, 300)), ('Main winding\nonly', (48, 119), (22, 140))))

def spm(d, sw=False, C=False, run=False, name=True, labels=None):
    """single-phase motor: main winding on the left, auxiliary winding above the rotor"""
    T, B = 5, 0; dot(d, (0, T), (0, B), open=True); L(d, (.07, T), (2, T)); L(d, (.07, B), (2, B)); dot(d, (2, T), (2, B)); sine(d, -1.0, 2.5, .6); L(d, (2, T), (2, 4)); ind(d, (2, 1), (2, 4), BLUE); L(d, (2, 1), (2, 0)); ring(d, 4.4, 2.5, 1.3, STEEL_TOP); txt(d, (4.4, 2.5), 'Rotor'); L(d, (2, T), (2.9, T)); ind(d, (2.9, T), (5.9, T), RED); x = 7
    if run: L(d, (5.9, T), (x, T)); cap(d, (x, T), (x, B)); dot(d, (x, T), (x, B)); L(d, (2, B), (x, B)); x0 = x
    else: x0 = 5.9
    if sw: L(d, (x0, T), (x0 + .8, T)); dot(d, (x0 + .87, T), (x0 + 2.2, T), open=True); L(d, (x0 + .95, T + .5), (x0 + 2.14, T + .04)); arrow(d, (x0 + 1.75, T + 1.15), (x0 + 1.5, T - .25)); x1 = x0 + 3; L(d, (x0 + 2.27, T), (x1, T))
    else: x1 = x0 + 2; L(d, (x0, T), (x1, T))
    cap(d, (x1, T), (x1, B)) if C else L(d, (x1, T), (x1, B)); L(d, (2, B), (x1, B))
    if name: txt(d, (1.75, 2.5), 'Main\nwinding', BLUE, ha='right'); txt(d, (4.4, T + .75), 'Auxiliary winding', RED)
    return x0, x1
@fig('EE362/capacitor_split')
def capacitor_split(): d = circuit(); a, b = spm(d, True, True); txt(d, (b + .55, 2.5), '$C$', ha='left'); txt(d, (b - 1.2, 3.9), 'Centrifugal\nswitch'); return d
@fig('EE362/permanent-split-capacitor')
def psc(): d = circuit(); a, b = spm(d, False, True); txt(d, (b + .55, 2.5), '$C$', ha='left'); return d
@fig('EE362/capacitor-run-motor')
def crun(): d = circuit(); a, b = spm(d, True, True, True); txt(d, (7.55, 2.5), '$C_{run}$', ha='left'); txt(d, (b + .55, 2.5), '$C_{start}$', ha='left'); txt(d, (b - 1.3, 3.9), 'Centrifugal\nswitch'); return d
@fig('EE362/A08_split_phase')
def split_phase():
    d = circuit(); a, b = spm(d, False, False, name=False); txt(d, (4.4, 6.3), 'Start winding'); d.add(elm.Line().at((4.4, 5.95)).to((4.4, 5.5)).linewidth(1.2)); txt(d, (1.6, 2.5), 'Running\nwinding', ha='right')
    rect(d, 5.2, -.3, 7.2, .3, 'white', 'white'); dot(d, (5.3, 0), (6.8, 0), open=True); L(d, (5.36, .05), (6.7, .55)); L(d, (6.87, 0), (7.9, 0)); L(d, (2, 0), (5.23, 0)); txt(d, (6, -.8), 'Centrifugal switch'); return d

def fan(ax, O, V, items, sums=None):
    """voltage and current phasors from the point O; items: name, length, angle in degrees, colour, label shift"""
    vec(ax, O, (O[0] + V, O[1]), r'$\hat V$', BLUE, off=(14, 0)); E = []
    for n, r, a, c, off in items: p = (O[0] + r * np.cos(np.radians(a)), O[1] + r * np.sin(np.radians(a))); vec(ax, O, p, n, c, off=off); E.append(p)
    return E
@fig('EE362/A08_split_phasor')
def split_phasor():
    f, ax = canvas(12, 5.6, (-1.9, 13.6), (-.9, 6.6)); T, B = 5, .4
    def co(x0, y0, x1, y1, c, n=4):
        t = np.linspace(0, n * np.pi, 160); u = np.linspace(0, 1, 160); h = .26 * np.abs(np.sin(t)); dx, dy = x1 - x0, y1 - y0; l = np.hypot(dx, dy); ax.plot(x0 + dx * u - dy / l * h, y0 + dy * u + dx / l * h, color=c, lw=2.6)
    for y in (T, B): wire(ax, (.08, y), (1.6, y)); ax.plot(0, y, 'o', mfc='white', mec=INK, ms=9, mew=2)
    ax.plot(1.6, T, 'o', color=INK, ms=8); ax.plot(1.6, B, 'o', color=INK, ms=8); wire(ax, (1.6, T), (1.6, 3.9)); co(1.6, 1.5, 1.6, 3.9, BLUE); wire(ax, (1.6, 1.5), (1.6, B)); wire(ax, (1.6, T), (2.2, T)); co(2.2, T, 4.2, T, RED); wire(ax, (4.2, T), (4.6, T)); ax.plot([4.68, 5.72], [T, T], 'o', mfc='white', mec=INK, ms=9, mew=2, zorder=5); wire(ax, (4.72, T + .45), (5.66, T + .04)); wire(ax, (5.8, T), (6.6, T), (6.6, B), (1.6, B)); ax.add_patch(Circle((3.6, 2.7), 1.05, fc=STEEL_TOP, ec=INK, lw=2)); ax.text(3.6, 2.7, 'Rotor', ha='center', va='center')
    vec(ax, (.2, 5.5), (1.3, 5.5), r'$\hat I_T$', at=.5, off=(0, 15), lw=2); vec(ax, (2.6, 5.65), (3.8, 5.65), r'$\hat I_{start}$', RED, at=.5, off=(0, 15), lw=2); vec(ax, (1.0, 3.5), (1.0, 2.2), r'$\hat I_{run}$', BLUE, at=.5, off=(-24, 0), lw=2); ax.text(-.35, T, '+', ha='right', va='center'); ax.text(-.35, B, '\u2212', ha='right', va='center'); ax.text(-.9, 2.7, r'$\hat V_T$', ha='center', va='center')
    O = np.array((8.4, 5.6)); r = lambda l, a: O + l * np.array((np.cos(np.radians(a)), np.sin(np.radians(a)))); s, u = r(2.9, -35), r(3.3, -65); vec(ax, O, (13, 5.6), r'$\hat V_T$', INK, off=(6, 16)); t = s + u - O
    vec(ax, O, t, r'$\hat I_T$', INK, off=(12, -8)); vec(ax, O, s, r'$\hat I_{start}$', RED, off=(28, 2)); vec(ax, O, u, r'$\hat I_{run}$', BLUE, off=(-18, -10)); wire(ax, s, t, color=GREY, ls=(0, (4, 3)), lw=1.5); wire(ax, u, t, color=GREY, ls=(0, (4, 3)), lw=1.5); angle(ax, O, 1.25, -65, -35); ax.text(*r(1.62, -42), r'$\phi$', ha='center', va='center'); ax.text(12.6, 4.6, r'$\phi\approx 30^\circ$', ha='center', fontsize=20); return f

@fig('EE362/capacitor_start')
def capacitor_start():
    f, ax = canvas(12, 5.2, (-1.2, 14.6), (-1.5, 5.4)); T, B = 4.4, 0
    def co(x0, y0, x1, y1, c, n=4):
        t = np.linspace(0, n * np.pi, 160); u = np.linspace(0, 1, 160); h = .24 * np.abs(np.sin(t)); dx, dy = x1 - x0, y1 - y0; l = np.hypot(dx, dy); ax.plot(x0 + dx * u - dy / l * h, y0 + dy * u + dx / l * h, color=c, lw=2.6)
    wire(ax, (0.08, 3.3), (.7, 3.3), (.7, T), (7, T), (7, 3.85)); wire(ax, (.08, 1.3), (.7, 1.3), (.7, B), (4.1, B)); ax.plot([0, 0], [3.3, 1.3], 'o', mfc='white', mec=INK, ms=9, mew=2); ax.text(-.3, 3.3, '+', ha='right', va='center'); ax.text(-.3, 1.3, '\u2212', ha='right', va='center'); ax.text(-.45, 2.3, r'$\hat V$', ha='center', va='center', color=BLUE, fontsize=20); vec(ax, (.95, 4.75), (2.1, 4.75), r'$\hat I$', at=.5, off=(0, 15), lw=2)
    ax.plot([3, 3], [T, B], 'o', color=INK, ms=8); wire(ax, (3, T), (3, 3.1)); co(3, 1.2, 3, 3.1, BLUE); wire(ax, (3, 1.2), (3, B)); vec(ax, (3.42, 3.0), (3.42, 1.9), '', BLUE, lw=2); ax.text(3.18, 3.6, r'$\hat I_{main}$', color=BLUE, va='center', fontsize=18); ax.text(2.45, 2.15, 'Main\nwinding', color=BLUE, ha='right', va='center')
    ax.plot(7, 3.77, 'o', mfc='white', mec=INK, ms=9, mew=2, zorder=5); ax.plot(7, 2.95, 'o', color=INK, ms=8, zorder=5); wire(ax, (7, 2.95), (6.55, 3.75)); ax.text(7.25, 3.4, 'Switch', va='center'); wire(ax, (7, 2.95), (7, 1.85)); wire(ax, (6.6, 1.85), (7.4, 1.85)); wire(ax, (6.6, 1.6), (7.4, 1.6)); wire(ax, (7, 1.6), (7, B), (6, B)); ax.text(7.55, 1.72, '$C$', va='center'); co(4.1, B, 6, B, RED); vec(ax, (6.0, .55), (4.5, .55), '', RED, lw=2); ax.text(5.7, .83, r'$\hat I_{aux}$', color=RED, ha='center', va='center', fontsize=18); ax.text(5.05, -.4, 'Auxiliary\nwinding', color=RED, ha='center', va='top')
    ax.add_patch(Circle((5.1, 2.45), 1.12, fc=STEEL_TOP, ec=INK, lw=2)); [ax.add_patch(Circle((5.1 + .78 * np.cos(k * np.pi / 4), 2.45 + .78 * np.sin(k * np.pi / 4)), .17, fc='#e2a87a', ec=INK, lw=1.4)) for k in range(8)]
    O = np.array((9.3, 2.5)); r = lambda l, a: O + l * np.array((np.cos(np.radians(a)), np.sin(np.radians(a)))); a, m = r(2.0, 40), r(3.4, -50); t = a + m - O; vec(ax, O, (13.9, 2.5), r'$\hat V$', BLUE, off=(14, 0)); vec(ax, O, a, r'$\hat I_{aux}$', RED, off=(12, 14)); vec(ax, O, m, r'$\hat I_{main}$', BLUE, off=(14, -14), ls='-'); vec(ax, O, t, r'$\hat I$', INK, off=(14, 0)); wire(ax, a, t, color=GREY, ls=(0, (4, 3)), lw=1.5); wire(ax, m, t, color=GREY, ls=(0, (4, 3)), lw=1.5); return f

def eq(run):
    d = circuit(); T, M1, M2, B = 8.4, 5, 4, .4; x = 5.6
    dot(d, (0, T), (0, B), open=True); L(d, (.07, T), (.9, T)); two(d, elm.Resistor(), (.9, T), (2.7, T)); txt(d, (1.8, T + .65), '$R_{1,main}$'); ind(d, (2.9, T), (4.7, T)); L(d, (2.7, T), (2.9, T)); txt(d, (3.8, T + .65), '$X_{1,main}$'); L(d, (4.7, T), (x, T)); arr(d, (1.7, T - .55), (3.1, T - .55), r'$\hat I_{main}$', off=(0, -.5)); L(d, (.07, B), (x, B))
    for y1, y0, n, r in ((T, M1, 'f', '\\frac{0.5\\,R_2}{s}'), (M2, B, 'b', '\\frac{0.5\\,R_2}{2-s}')):
        dot(d, (x, y1), (x, y0)); L(d, (x, y1), (x, y1 - .5)); ind(d, (x, y0 + .5), (x, y1 - .5)); L(d, (x, y0 + .5), (x, y0)); txt(d, (x + .35, (y0 + y1) / 2), '$0.5\\,X_{m,main}$', ha='left'); L(d, (x, y1), (x + .8, y1)); ind(d, (x + .8, y1), (x + 2.8, y1)); txt(d, (x + 1.8, y1 + .55), '$0.5\\,X_2$'); L(d, (x + 2.8, y1), (x + 4.2, y1)); two(d, elm.Resistor(), (x + 4.2, y1), (x + 4.2, y0)); L(d, (x + 4.2, y0), (x, y0)); txt(d, (x + 4.8, (y0 + y1) / 2), '$0.5\\,R_2$' if not run else f'${r}$', RED, ha='left', fs=17 if not run else 22)
        L(d, (x - 1.4, y1), (x, y1), ls='--', color=GREY, lw=1.2) if y1 != T else None; L(d, (x - 1.4, y0), (x, y0), ls='--', color=GREY, lw=1.2) if y0 != B else None; c = BLUE; xx = x - .7
        d.add(elm.Arrow().at((xx, y0 + 1.6)).to((xx, y1 - .04)).color(c)) if False else None; mid = (y0 + y1) / 2; s = [f'$\\hat E_{{main,{n}}}$', f'$0.5\\,Z_{n}$'] if run else [f'$\\hat E_{{main,{n}}}$']
        d.add(elm.Arrow().at((xx, mid)).to((xx, y1 - .05)).color(c)); d.add(elm.Arrow().at((xx, mid)).to((xx, y0 + .05)).color(c))
        if run: txt(d, (xx - .2, mid + .3), s[0] + ',', c, ha='right'); txt(d, (xx - .2, mid - .45), s[1], c, ha='right'); txt(d, (x + 1.9, y0 + .4), f'${n}$')
        else: txt(d, (xx - .2, mid), s[0], c, ha='right'); txt(d, (xx - .45, mid + .85), '+', c); txt(d, (xx - .45, mid - .85), '\u2212', c)
    L(d, (x, M1), (x, M2)); d.add(elm.Arrow().at((0, 5.0)).to((0, T - .15)).color(BLUE)); d.add(elm.Arrow().at((0, 3.8)).to((0, B + .15)).color(BLUE)); txt(d, (0, 4.4), r'$\hat V$', BLUE); txt(d, (-.45, 5.6), '+', BLUE); txt(d, (-.45, 3.2), '\u2212', BLUE); return d
@fig('EE362/single_phase_eq1')
def eq1(): return eq(False)
@fig('EE362/single_phase_eq2')
def eq2(): return eq(True)

@fig('EE362/A08_two_phasors')
def two_phasors():
    f, ax = canvas(13, 3.6, (-1.7, 14), (-1.75, 1.75))
    for k, (n, a) in enumerate(zip('abcde', (0, 45, 90, 135, 180))):
        x = 3 * k; ax.add_patch(Circle((x, 0), 1.15, fc='white', ec=GREY, lw=1.4)); ax.plot([x - 1.15, x + 1.15], [0, 0], color=LIGHT, lw=1, zorder=0)
        off = .07 if a in (0, 180) else 0
        for s, c in ((1, RED), (-1, BLUE)):
            p = np.radians(s * a); vec(ax, (x, s * off), (x + 1.1 * np.cos(p), s * off + 1.1 * np.sin(p)), '', c, lw=2.8)
            q = np.radians(s * np.linspace(a + 8, a + 42, 20)); 
            if a < 180: ax.plot(x + .62 * np.cos(q[:-2]), .62 * np.sin(q[:-2]), color=c, lw=1.6); ax.annotate('', (x + .62 * np.cos(q[-1]), .62 * np.sin(q[-1])), (x + .62 * np.cos(q[-4]), .62 * np.sin(q[-4])), arrowprops=dict(arrowstyle='-|>', color=c, lw=1.6, mutation_scale=12, shrinkA=0, shrinkB=0))
        m = 2 * np.cos(np.radians(a)) * .5; 
        if abs(m) > .1: ax.plot([x, x + 1.1 * m], [0, 0], color=INK, lw=6, alpha=.25, solid_capstyle='butt')
        ax.text(x + 1.1, -1.35, n, ha='center', va='center')
    ax.text(0, 1.45, r'$\angle 90^\circ$', ha='center', va='center', fontsize=15); ax.text(0, -1.45, r'$\angle{-90}^\circ$', ha='center', va='center', fontsize=15); ax.text(-1.25, 0, r'$\angle 180^\circ$', ha='right', va='center', fontsize=15); ax.text(1.2, .22, r'$\angle 0^\circ$', ha='left', va='center', fontsize=15); return f

@fig('EE362/A08_single_phase_torque')
def single_phase_torque():
    f, ax = plt.subplots(figsize=(10, 6)); ax.spines[:].set_visible(False); ax.set_xticks([]); ax.set_yticks([]); s = np.linspace(1e-6, 2 - 1e-6, 900); t = lambda s: 2 * (.3 / s) / (1 + (.3 / s) ** 2); x = 2 - s
    ax.plot(x, t(s), color=RED, ls=(0, (5, 3))); ax.plot(x, -t(2 - s), color=ORANGE, ls=(0, (5, 3))); ax.plot(x, t(s) - t(2 - s), color=BLUE, lw=3.4); ax.annotate('', (2.15, 0), (-.05, 0), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.4, mutation_scale=15)); ax.plot([0, 0], [-1.15, 1.15], color=INK, lw=1.4); ax.plot([2, 2], [-1.15, 1.15], color=INK, lw=1.4); ax.plot([1, 1], [-1.15, 1.15], color=GREY, lw=1.4, ls=(0, (4, 3)))
    for q, n in ((0, '$s=2$'), (1, '$s=1$'), (2, '$s=0$')): ax.text(q + (.03 if q else -.03), -.09 if q else 0, n, va='center', ha='left' if q else 'right', fontsize=18)
    ax.plot(1, 0, 'o', color=INK, ms=9, zorder=5); ax.text(.02, 1.2, 'Torque', ha='center'); ax.text(2.17, .07, 'Speed', ha='center'); note(ax, 'Torque of the\nforward field', (1.35, t(.65)), (.92, 1.0), RED, ha='right'); note(ax, 'Resultant torque', (1.5, t(.5) - t(1.5)), (1.42, .1), BLUE); note(ax, 'Torque of the\nbackward field', (.65, -t(.65)), (1.06, -.95), ORANGE, ha='left'); return f

# ---------- DC motors ----------
@fig('EE462/A08_dc_parts')
def dc_parts():
    f, ax = canvas(13, 7, (-1.2, 15.2), (-.8, 8)); y = 3.6; cop = '#e2a87a'; R = lambda x, yy, w, h, c, z=3: ax.add_patch(Rectangle((x, yy), w, h, fc=c, ec=INK, lw=1.6, zorder=z))
    ax.add_patch(FancyBboxPatch((2.2, 1.0), 9.2, 5.2, boxstyle='round,pad=0,rounding_size=.35', fc=STEEL_SIDE, ec=INK, lw=1.8, zorder=1)); ax.add_patch(FancyBboxPatch((2.5, 1.3), 8.6, 4.6, boxstyle='round,pad=0,rounding_size=.2', fc='white', ec=INK, lw=1.2, zorder=1.1)); R(2.2, 1.0, .55, 5.2, '#f1b7bd', 1.2)
    for yy, n in ((5.05, 'N'), (1.35, 'S')): R(5.9, yy, 4.2, .8, '#c9d7ee' if n == 'S' else '#f1b7bd', 2); ax.text(8, yy + .4, n, ha='center', va='center', zorder=3, fontweight='bold')
    for yy in (4.92, 2.03): R(5.6, yy if yy > 3 else yy + .1, .3, .3, STEEL_SIDE, 2); R(10.1, yy if yy > 3 else yy + .1, .3, .3, STEEL_SIDE, 2)
    for x in (2.0, 11.1): R(x, y - .55, .5, 1.1, STEEL, 4); [ax.add_patch(Circle((x + .25, y + s * .4), .12, fc='white', ec=INK, lw=1.2, zorder=5)) for s in (1, -1)]
    cylinder(ax, .9, 6.1, y, .17, z=4.4); cylinder(ax, 9.8, 13.1, y, .17, z=4.4)
    cylinder(ax, 5.95, 9.9, y, 1.3, squash=.18, fc='#cfe3d2', end='#e4f0e6', z=4.8)
    for k in np.linspace(-.8, .8, 5): ax.plot([6.0, 9.85], [y + k, y + k - .18], color=cop, lw=6, zorder=5.05, solid_capstyle='butt'); ax.plot([6.0, 9.85], [y + k + .1, y + k - .08], color=INK, lw=.7, zorder=5.06)
    for s in (1, -1): ax.add_patch(Polygon([(5.95, y + 1.15 * s), (5.25, y + .85 * s), (5.05, y + .45 * s), (5.95, y + .2 * s)], fc=cop, ec=INK, lw=1.4, zorder=4.7))
    cylinder(ax, 3.7, 5.05, y, .55, squash=.25, fc=cop, end='#f0c9a8', z=5); [ax.plot([3.64, 5.02], [y + k, y + k], color=INK, lw=1.2, zorder=5.4) for k in (-.33, -.11, .11, .33)]
    for s in (1, -1):
        yy = y + .55 if s > 0 else y - 1.3; R(4.05, yy, .6, .75, GREY, 5.6); z = np.linspace(0, 1, 60); ax.plot(4.35 + .2 * np.sin(z * 10 * np.pi), (y + 1.3 + .75 * z) if s > 0 else (y - 1.3 - .75 * z), color=INK, lw=1.8, zorder=5.6); R(3.85, y + 2.05 if s > 0 else y - 2.2, 1.0, .15, STEEL_SIDE, 5.6)
        ax.plot([4.05, 3.3, 3.3, 1.5, 1.2], [yy + .4, yy + .4, y + 1.7 * s, y + 1.7 * s, y + 2.2 * s], color=RED if s > 0 else BLUE, lw=2.6, zorder=5.7)
    R(1.0, y + 1.0, .35, .5, '#e8c65a', 5.8) if False else None; ax.add_patch(Rectangle((1.55, 5.75), .5, .6, fc='#e8c65a', ec=INK, lw=1.5, zorder=6)); ax.plot([1.8, 1.8], [5.75, y + 1.7], color=INK, lw=1.6, zorder=5.9); ax.plot([1.8, 1.8, 2.3], [6.35, 6.65, 6.2], color=INK, lw=1.6, zorder=5.9)
    N = lambda n, p, q, **k: note(ax, n, p, q, zorder=9, **k)
    N('Capacitor\n("condensor")', (1.8, 6.1), (.3, 7.3)); N('Brush spring', (4.35, 5.3), (3.0, 7.3)); N('Brush', (4.45, 4.7), (5.0, 7.3)); N('Winding\n(wire)', (5.6, 4.25), (6.7, 7.3)); N('Field magnets', (8.6, 5.6), (9.1, 7.3)); N('Outer case', (11.25, 5.4), (12.2, 7.3)); N('Bearing', (2.2, 3.1), (.1, 2.2)); N('Lead wire', (1.35, 1.65), (.1, .7)); N('End bell', (2.45, 1.3), (2.45, -.3)); N('Commutator', (4.3, 3.25), (4.9, -.3)); N('Armature', (7.9, 2.6), (7.6, -.3)); N('Magnet holder', (10.25, 2.25), (10.6, -.3)); N('Shaft', (12.7, 3.5), (13.4, 2.4)); return f

def dcm(d, x=0, dc=False):
    dot(d, (0, 4), (0, 0), open=True); return d
@fig('EE462/A08_dc_simple')
def dc_simple():
    d = circuit(); dot(d, (0, 4), (0, 0), open=True); L(d, (.07, 4), (1.2, 4)); zig(d, (1.2, 4), (3.6, 4)); a, b = motor(d, 5.2, 2); L(d, (3.6, 4), (5.2, 4), a); L(d, b, (5.2, 0), (.07, 0)); txt(d, (2.4, 4.65), '$R_a$'); arr(d, (.2, 4.4), (1.2, 4.4), '$I$'); pm(d, (0, 3.4), (0, .6), '$V$'); pm(d, (6.4, 3.0), (6.4, 1.0), '$E_b$'); return d
@fig('EE462/dc_motor1')
def dc_motor1():
    d = circuit(); dot(d, (0, 4), (0, 0), open=True); L(d, (.07, 4), (1.2, 4)); zig(d, (1.2, 4), (3.6, 4)); a, b = motor(d, 5.2, 2); L(d, (3.6, 4), (5.2, 4), a); L(d, b, (5.2, 0), (.07, 0)); txt(d, (2.4, 3.3), '$R_a$'); arr(d, (.2, 4.4), (1.3, 4.4), '$i_a$'); pm(d, (0, 3.4), (0, .6), '$v_a$'); pm(d, (3.9, 3.0), (3.9, 1.0), '$e_a$'); txt(d, (4.6, -.6), 'Armature')
    x = 7.6; L(d, (x, 4), (x, 3.3)); ind(d, (x, .7), (x, 3.3)); L(d, (x, .7), (x, 0), (x + 5.13, 0)); L(d, (x, 4), (x + 1.4, 4)); zig(d, (x + 1.4, 4), (x + 3.8, 4)); L(d, (x + 3.8, 4), (x + 5.13, 4)); dot(d, (x + 5.2, 4), (x + 5.2, 0), open=True); txt(d, (x + .7, 2), '$L_f$'); txt(d, (x + 2.6, 3.25), '$R_f$'); arr(d, (x + 5, 4.4), (x + 3.9, 4.4), '$i_f$'); pm(d, (x + 5.2, 3.4), (x + 5.2, .6), '$v_f$'); txt(d, (x + .4, -.6), 'Field'); return d
@fig('EE462/dc_field_control')
def dc_field_control():
    d = circuit(); dot(d, (0, 4), (0, 0), open=True); L(d, (.07, 4), (1.2, 4)); zig(d, (1.2, 4), (3.2, 4)); ind(d, (3.2, 4), (5.2, 4)); a, b = motor(d, 6.4, 2); L(d, (5.2, 4), (6.4, 4), a); L(d, b, (6.4, 0), (.07, 0)); txt(d, (2.2, 4.65), '$R_a$'); txt(d, (4.2, 4.75), '$L_a$'); txt(d, (2.2, 3.35), '0.1 Ω', RED); txt(d, (4.2, 3.35), '5 mH', RED); arr(d, (.1, 4.4), (1.1, 4.4), '$I_a$'); pm(d, (0, 3.4), (0, .6), '$V_t$'); pm(d, (5.1, 2.9), (5.1, 1.1), '$E_a$'); txt(d, (3.2, 6), 'Armature circuit')
    x = 9.4; dot(d, (x, 0), (x + 4.4, 0), open=True); L(d, (x, .07), (x, .8)); zig(d, (x, .8), (x, 3)); L(d, (x, 3), (x, 4), (x + 1, 4)); ind(d, (x + 1, 4), (x + 3.4, 4)); L(d, (x + 3.4, 4), (x + 4.4, 4), (x + 4.4, .07)); txt(d, (x + .4, 2.2), '$R_f$', ha='left'); txt(d, (x + .4, 1.5), '20 Ω', RED, ha='left'); txt(d, (x + 2.2, 4.75), '$L_f$'); txt(d, (x + 2.2, 3.4), '20 H', RED); arr(d, (x - .4, .1), (x - .4, 1.2), '$I_f$', off=(-.45, 0)); pm(d, (x + .6, 0), (x + 3.8, 0), '$V_f$'); txt(d, (x + 2.2, 6), 'Field circuit'); return d
@fig('EE462/armature_fiels')
def armature_field():
    f, ax = plt.subplots(figsize=(8.4, 6.2)); ax.spines[:].set_visible(False); ax.set_xticks([]); ax.set_yticks([]); x = np.linspace(1, 1.72, 80); ax.plot(np.r_[0, 1, x], np.r_[.78, .78, .78 / x], color=INK, lw=4); ax.plot([0, 1, 1.72], [0, .95, .95], color=RED, lw=4); axis(ax, '', r'$\omega_m$', x=(0, 1.85), y=(0, 1.2)); xmarks(ax, {1: r'$\omega_{base}$', 1.72: r'$\omega_{f,max}$'}, line=1.22); dim(ax, 0, 1, 1.1, 'Armature\nvoltage control'); dim(ax, 1, 1.72, 1.1, 'Field current\ncontrol'); ax.text(.35, .82, '$T$', fontsize=24); ax.text(1.4, .85, '$P$', color=RED, fontsize=24); ax.set_ylim(-.12, 1.42); return f
@fig('EE462/overload')
def overload():
    f, ax = canvas(12, 4.6, (0, 12), (0, 4.6)); X = (1.0, 3.2, 5.4, 7.9, 10.1); H = dict(va='center')
    ax.add_patch(Rectangle((0, 1.5), 12, 3.1, fc=PALE)); ax.text(6.8, 4.25, 'Overload capacity (with reference to $P_N$ and $n_N$) for', ha='center', fontweight='bold', **H); ax.text(4.3, 3.6, 'motors without compensation', ha='center', fontweight='bold', fontsize=16, **H); ax.text(9, 3.6, 'motors with compensation', ha='center', fontweight='bold', fontsize=16, **H)
    for x, a, b in zip(X[1:], ('Torque', 'Current') * 2, ('$M_{max}/M_N$', '$I_{max}/I_N$') * 2): ax.text(x, 2.75, a, ha='center', **H); ax.text(x, 2.05, b, ha='center', **H)
    for y, r in ((1.1, ('15 s', '1.6', '~ 1.85', '1.8', '~ 1.85')), (.37, ('5 s', '1.8', '~ 2.2', '2.0', '~ 2.1'))): [ax.text(x, y, t, ha='center', fontweight='bold' if x == 1 else None, **H) for x, t in zip(X, r)]
    for y in (1.5, .74): ax.plot([0, 12], [y, y], color=BLUE, lw=1.8)
    ax.plot([6.65, 6.65], [0, 3.9], color='white' if False else LIGHT, lw=1.4); return f
def speed_torque(names, off, head, up):
    f, axs = plt.subplots(1, 2, figsize=(12, 5.4), gridspec_kw=dict(wspace=.3))
    for a in axs: a.spines[:].set_visible(False); a.set_xticks([]); a.set_yticks([])
    x = np.linspace(0, 1, 50)
    for k, (n, c) in enumerate(zip(names, (INK, BLUE, RED))):
        v = (1, .75, .5)[k] if not up else (1, 1.3, 1.6)[k]; y = v - (.05 if not up else .06 * v ** 2) * x; axs[0].plot(x, y, color=c); axs[0].text(.35, y[17] + .02, n + (' (natural)' if k == 0 else ''), color=c, va='bottom')
        t = np.linspace(.06, 1, 200); I = np.sqrt(t / 1) if not up else np.sqrt(t) * np.sqrt(v); w = (v / np.sqrt(t) * .5 - .04) if not up else (np.sqrt(v) / np.sqrt(t) * .5 * v ** .5 - .04) * 1.0; g = w < (1.12 if not up else 1.9); axs[1].plot(t[g], w[g], color=c); j = np.argmin(np.abs(t - (.55, .5, .45)[k])) if not up else np.argmin(np.abs(t - (.5, .55, .6)[k])); axs[1].text(t[j] + .01, w[j] + .025, n + (' (natural)' if k == 0 and not up else ''), color=c, va='bottom')
    for a, n in zip(axs, ('Separate excitation', 'Series excitation')): axis(a, r'$\omega_m$', '$T$', x=(0, 1.05), y=(0, 1.12 if not up else 1.8)); a.text(.52, -.1 * (1 if not up else 1.6), n, ha='center', va='top'); ymark(a, 0, '0')
    f.text(.5, -.02, head, ha='center', va='top'); return f
@fig('EE462/A08_armature_voltage')
def armature_voltage(): return speed_torque(('$V_r$', '$V_1$', '$V_2$'), 0, 'Armature voltage control: $V_r$ (rated) $> V_1 > V_2$', False)
@fig('EE462/A08_field_flux')
def field_flux(): return speed_torque((r'$\phi_r$', r'$\phi_1$', r'$\phi_2$'), 0, r'Field flux control: $\phi_r$ (rated) $> \phi_1 > \phi_2$', True)
@fig('EE462/A08_torque_power')
def torque_power():
    f, axs = plt.subplots(2, 1, figsize=(9, 8.4), gridspec_kw=dict(hspace=.35)); x = np.linspace(1, 2, 60)
    for a, y0, y1, yl, c in ((axs[0], np.r_[1, 1], 1 / x, 'Maximum allowable\ntorque $T$', INK), (axs[1], np.r_[0, 1], x * 0 + 1, 'Maximum allowable\npower $P_m$', RED)):
        a.spines[:].set_visible(False); a.set_xticks([]); a.set_yticks([]); a.plot([0, 1], y0, color=c, lw=3.4); a.plot(x, y1, color=c, lw=3.4); axis(a, '', r'$\omega_m$', x=(0, 2.55), y=(0, 1.12)); a.text(-.16, .6, yl, rotation=90, ha='center', va='center'); xmarks(a, {1: 'Base speed', 2: 'Maximum speed'}, line=1.05); ymark(a, 0, '0')
    axs[0].text(.5, 1.03, 'Constant torque', ha='center', va='bottom'); axs[0].text(1.5, .75, 'Constant power', ha='left', va='bottom'); axs[0].text(.5, .4, 'Armature voltage\ncontrol', ha='center', va='center', color=BLUE); axs[0].text(1.5, .3, 'Field control', ha='center', va='center', color=BLUE); axs[1].text(.42, .52, 'Constant torque', ha='center', va='center', rotation=36); axs[1].text(1.5, 1.03, 'Constant power', ha='center', va='bottom'); axs[1].text(.35, .92, 'Armature voltage\ncontrol', ha='center', va='center', color=BLUE); axs[1].text(1.5, .5, 'Field control', ha='center', va='center', color=BLUE); return f

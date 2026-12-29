"""EE362/14 and 16: torque curves of the induction machine (starting, operating modes, control)"""
from kit import *
from scipy.interpolate import PchipInterpolator
from scipy.optimize import brentq
PALE = '#dce9f7'

def T(w, r2=.12, r1=0, x=1, V=1, f=1):
    """torque of the induction machine at rotor speed w, synchronous speed f (per unit), leakage reactance x at f = 1"""
    s = (f - w) / f; s = np.where(np.abs(s) < 1e-9, 1e-9, s); q = r2 / s
    return V ** 2 * q / ((r1 + q) ** 2 + (f * x) ** 2) / f
def tag(ax, text, xy, xt, color=INK, fc='white', arrow=True, **kw):
    """label in a rounded box with a thin arrow to a point"""
    ax.annotate(text, xy, xt, color=color, ha='center', va='center', arrowprops=dict(arrowstyle='-|>', color=color, lw=1.2, shrinkA=0, shrinkB=3, mutation_scale=12) if arrow else None, bbox=dict(boxstyle='round,pad=.35', fc=fc, ec=color, lw=1.2), zorder=6, **kw)
def bare(w, h, n=1, **k):
    f, axs = plt.subplots(1, n, figsize=(w, h), **k)
    for a in np.atleast_1d(axs): a.spines[:].set_visible(False); a.set_xticks([]); a.set_yticks([])
    return f, axs
def dots(ax, x, y, color=INK, ms=9): ax.plot(x, y, 'o', color=color, ms=ms, zorder=5)
def dash(ax, *pts, color=GREY, lw=1.3, ls=(0, (4, 3))): ax.plot([p[0] for p in pts], [p[1] for p in pts], color=color, lw=lw, ls=ls, zorder=1)

@fig('EE362/A08_torque_curve')
def torque_curve():
    f, ax = bare(9, 5); w = np.linspace(0, 1, 500); t = T(w, .22, .15); ax.plot(w, t, color=BLUE); k = np.argmax(t)
    axis(ax, 'Torque\n(N·m)', 'Motor speed (rpm)', x=(0, 1.15), y=(0, t.max() * 1.15))
    tag(ax, 'Stall torque or\nstarting torque', (0, t[0]), (.2, t[0] * 1.62)); tag(ax, 'Breakover torque or\npull-out torque', (w[k], t[k]), (1.03, t[k] * 1.12)); tag(ax, 'Synchronous\nspeed', (1, 0), (1.1, t[k] * .33)); dots(ax, [0, w[k], 1], [t[0], t[k], 0]); return f

@fig('EE362/A08_start_current')
def start_current():
    f, ax = plot(9.5, 5.6, '', 'Percent of full-load torque and current'); w = np.linspace(0, 100, 800)
    I = PchipInterpolator([0, 20, 40, 60, 75, 85, 92, 96, 100], [500, 494, 482, 452, 390, 295, 185, 100, 0])(w); t = PchipInterpolator([0, 10, 21, 40, 60, 73, 85, 92, 96, 100], [150, 134, 128, 170, 258, 300, 262, 175, 100, 0])(w)
    ax.plot(w, I, color=RED); ax.plot(w, t, color=GREEN); ax.set_xlim(0, 106); ax.set_ylim(0, 540); ax.set_xticks(range(0, 101, 20)); ax.set_xticklabels([f'{q}\n{100 - q}' for q in range(0, 101, 20)]); ax.set_yticks(range(0, 501, 100)); ax.set_yticklabels([f'{q}%' for q in range(0, 501, 100)])
    ax.text(-5, -21, '% $n_s$\n% slip', ha='right', va='top'); dash(ax, (0, 100), (104, 100)); ax.text(62, 462, 'Current', color=RED); ax.text(45, 212, 'Torque', color=GREEN, ha='right')
    tag(ax, 'Locked-rotor current', (0, 500), (20, 430)); tag(ax, 'Locked-rotor torque', (0, 150), (17, 45)); tag(ax, 'Pull-up torque', (21, 128), (43, 72)); tag(ax, 'Breakdown torque', (73, 300), (52, 350)); tag(ax, 'Full-load torque\nand current', (96, 100), (75, 48)); dots(ax, [0, 0, 21, 73, 96], [500, 150, 128, 300, 100])
    return f

@fig('EE362/rotor_resistance')
def rotor_resistance():
    f, ax = bare(9.5, 5.6); w = np.linspace(0, 1, 600); a, b = T(w, .68), T(w, .2); ax.plot(w, a, color=RED); ax.plot(w, b, color=BLUE)
    axis(ax, 'Torque', 'Speed', x=(0, 1.12), y=(0, .62))
    for r, c in ((.68, RED), (.2, BLUE)): dash(ax, (1 - r, 0), (1 - r, .5)); dots(ax, [1 - r], [.5], c); xmarks(ax, {1 - r: '$s_{max}$'})
    tag(ax, 'Large resistance\nrotor', (.32, .505), (.3, .62), RED); tag(ax, 'Small resistance\nrotor', (.8, .505), (.8, .62), BLUE); tag(ax, 'High\nstarting\ntorque', (0, a[0]), (-.14, .42), RED); tag(ax, 'High\nefficiency', (.955, T(.955, .2)), (1.09, .4), BLUE); ax.text(.56, .1, r'$s_{max}\propto R_r$', ha='center', fontsize=20); return f

@fig('EE362/rotor_resistance2')
def rotor_resistance2():
    f, ax = bare(9.2, 7); s = np.linspace(1e-6, 1, 900); q = .4; r = 2.65 * q ** np.arange(4); t = lambda r, s: 2 * (r / s) / (1 + (r / s) ** 2); N = t(2.65, 1)
    for k in r: ax.plot(1 - s, t(k, s), color=GREEN, lw=2.2)
    axis(ax, 'Torque', 'Rotor speed', x=(0, 1.08), y=(0, 1.08)); dash(ax, (0, N), (1.02, N), color=INK); ax.text(1.03, N, 'Nominal\ntorque', va='center')
    for k in range(3):
        z = np.linspace(q ** k, q ** (k + 1), 100); y = t(r[k], z); ax.plot(1 - z, y, color=BLUE, lw=5, zorder=4); ax.annotate('', (1 - z[55], y[55]), (1 - z[45], y[45]), arrowprops=dict(arrowstyle='-|>', color=BLUE, mutation_scale=26, lw=0), zorder=5)
        ax.plot([1 - z[-1]] * 2, [y[-1], N], color=BLUE, lw=5, zorder=4); m = (y[-1] + N) / 2 + .03; ax.annotate('', (1 - z[-1], m + .03), (1 - z[-1], m), arrowprops=dict(arrowstyle='-|>', color=BLUE, mutation_scale=26, lw=0), zorder=5)
    ax.annotate('', (.1, 1.06), (.88, 1.06), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.6, mutation_scale=16)); ax.text(.49, 1.09, 'Increasing rotor resistance', ha='center')
    ax.plot([0, 1.06], [1.3, 1.3], color=INK, lw=1.4)
    for x in (0, .5, 1): ax.plot([x, x], [1.28, 1.32], color=INK, lw=1.4); ax.text(x, 1.34, f'{1 - x:.1f}', ha='center')
    ax.text(1.08, 1.3, 'Slip', va='center'); dash(ax, (1, 0), (1, 1.3)); ax.set_ylim(-.08, 1.42); return f

@fig('EE362/rotor_bars')
def rotor_bars():
    f = plt.figure(figsize=(9.6, 8.6)); ax = f.add_axes([.13, .5, .82, .48]); ax.spines[['top', 'right']].set_visible(False)
    C = {'A': (INK, [(0, 172), (.25, 186), (.5, 205), (.7, 232), (.85, 268), (.905, 277), (.95, 235), (.98, 120), (1, 0)], (.1, 196)), 'B': (GREEN, [(0, 162), (.15, 157), (.35, 163), (.6, 183), (.8, 215), (.88, 226), (.94, 200), (.98, 95), (1, 0)], (.56, 157)),
         'C': (RED, [(0, 250), (.12, 220), (.3, 205), (.5, 206), (.7, 224), (.835, 238), (.9, 205), (.96, 95), (1, 0)], (.21, 234)), 'D': (BLUE, [(0, 281), (.2, 270), (.4, 250), (.6, 215), (.8, 152), (.9, 92), (1, 0)], (.09, 297))}
    x = np.linspace(0, 1, 500)
    for n, (c, p, l) in C.items(): ax.plot(x, PchipInterpolator(*zip(*p))(x), color=c, lw=3); ax.text(*l, n, color=c, ha='center', va='center', fontsize=20, fontweight='bold')
    ax.set_xlim(0, 1.06); ax.set_ylim(0, 320); ax.set_yticks(range(0, 301, 50)); ax.set_yticklabels([f'{q}%' for q in range(0, 301, 50)]); ax.set_xticks([0, .5, .8, .95, 1]); ax.set_xticklabels(['1', '0.5', '0.2', '0.05', '\n0']); ax.set_xlabel('Slip'); ax.set_ylabel('Percent of rated torque'); dash(ax, (0, 100), (1, 100)); dash(ax, (.8, 0), (.8, 300)); dash(ax, (.95, 0), (.95, 300))
    b = f.add_axes([.02, 0, .96, .38]); b.set_xlim(0, 15); b.set_ylim(0, 5.6); b.set_aspect('equal'); b.axis('off'); BAR = '#e2a87a'
    def drop(cx, y0, y1, r0, r1):                      # round top of radius r0 at y0, round bottom of radius r1 at y1
        a = np.linspace(0, np.pi, 40); b.add_patch(Polygon(np.r_[np.c_[cx + r0 * np.cos(a), y0 + r0 * np.sin(a)], np.c_[cx - r1 * np.cos(a), y1 - r1 * np.sin(a)]], fc=BAR, ec=INK, lw=1.6, zorder=4))
    for k, n in enumerate(('Class A', 'Class B', 'Class B', 'Class C', 'Class D')):
        c = 1.5 + 3 * k; a = np.linspace(-1, 1, 30); arc = lambda y, w: np.c_[c + w * a, y - .1 * a ** 2]
        b.add_patch(Polygon(np.r_[arc(5.45, 1.42), arc(4.95, 1.35)[::-1]], fc=STEEL_SIDE, ec=INK, lw=1.4)); b.text(c, 5.17, 'stator', ha='center', va='center', fontsize=14)
        b.add_patch(Polygon(np.r_[arc(4.75, 1.32), arc(.9, .85)[::-1]], fc=STEEL_TOP, ec=INK, lw=1.4)); b.text(c, .38, n, ha='center', va='center')
        if k == 0: drop(c, 4.15, 3.1, .47, .33)
        if k == 1: drop(c, 4.15, 1.9, .47, .22)
        if k in (2, 3):
            b.add_patch(Rectangle((c - .09, 3.2), .18, 1), fc=BAR, ec=INK, lw=1.6, zorder=3) if False else b.add_patch(Rectangle((c - .09, 3.1), .18, .8, fc=BAR, ec=INK, lw=1.4, zorder=3)); b.add_patch(Circle((c, 4.2), .4, fc=BAR, ec=INK, lw=1.6, zorder=4)); drop(c, 3.05, 1.6 if k == 2 else 2.1, .46, .2 if k == 2 else .33)
        if k == 4: b.add_patch(Circle((c, 4.2), .4, fc=BAR, ec=INK, lw=1.6, zorder=4))
    return f

@fig('EE362/induction_torque')
def induction_torque():
    f, ax = bare(11, 6.6); w = np.linspace(-1.05, 2.05, 1500); t = T(w, .13, .05); ax.plot(w, t, color=BLUE, lw=3); m = t.max(); b = -t.min()
    ax.axhline(0, color=INK, lw=1.4); ax.annotate('', (0, m * 1.2), (0, -b * 1.12), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.4, mutation_scale=16, shrinkA=0, shrinkB=0)); ax.text(.03, m * 1.16, 'Torque', va='center'); dash(ax, (1, -b * 1.12), (1, m), color=INK); dash(ax, (-1, -.13), (-1, .17))
    ax.text(-.05, m * .62, 'Motor', rotation=90, ha='center', va='center'); ax.text(-.05, -b * .66, 'Generator', rotation=90, ha='center', va='center')
    for x0, x1, n in ((-1, 0, 'Braking\nregion'), (0, 1, 'Motor\nregion'), (1, 2.05, 'Generator\nregion')):
        ax.annotate('', (x1, -.08), (x0, -.08), arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=1.2, mutation_scale=12, shrinkA=0, shrinkB=0)); q = (x0 + x1) / 2 + (.1 if x0 == 1 else 0); ax.text(q, -.08, n, ha='center', va='center', bbox=dict(fc='white', ec='none', pad=2), zorder=5)
    y = -b * 1.12; ax.plot([-1.05, 2.05], [y, y], color=INK, lw=1.4)
    for k in np.arange(-10, 21, 2): ax.plot([k / 10] * 2, [y, y + .02], color=INK, lw=1.4); ax.text(k / 10, y - .02, str(k * 10).replace('-', '\u2212'), ha='center', va='top', fontsize=15); ax.text(k / 10, y - .19, f'{1 - k / 10 + 0:.1f}'.replace('-', '\u2212') if k != 10 else '0', ha='center', va='top', fontsize=15)
    ax.text(.5, y - .09, 'Speed in percent of synchronous speed', ha='center', va='top'); ax.text(.5, y - .26, 'Slip as a fraction of synchronous speed', ha='center', va='top'); ax.set_xlim(-1.1, 2.1); ax.set_ylim(y - .34, m * 1.2); return f

@fig('EE362/load_curve')
def load_curve():
    f, ax = bare(9.6, 5.6); w = np.linspace(0, 1, 800); t = T(w, .2, .1); k = np.argmax(t); m = t[k]; L1 = .78 * m; L2 = lambda x: m * (.14 + .32 * x ** 2)
    ax.add_patch(Rectangle((w[k], 0), 1.03 - w[k], 1.12 * m, fc=PALE, zorder=0)); dash(ax, (w[k], 0), (w[k], 1.12 * m), color=INK); ax.plot(w, t, color=BLUE, lw=3); ax.plot([0, 1.06], [L1, L1], color=INK, lw=2); x = np.linspace(0, 1.06, 50); ax.plot(x, L2(x), color=INK, lw=2)
    A = brentq(lambda z: T(z, .2, .1) - L1, 0, w[k]); B = brentq(lambda z: T(z, .2, .1) - L1, w[k], 1); C = brentq(lambda z: T(z, .2, .1) - L2(z), w[k], 1); axis(ax, 'Torque', 'Speed', x=(0, 1.2), y=(0, 1.15 * m))
    dots(ax, [A, B, C], [L1, L1, L2(C)]); ax.text(A - .02, L1 + .02, 'A', ha='right', va='bottom'); ax.text(B + .02, L1 + .015, 'B', va='bottom'); ax.text(C - .025, L2(C) + .01, 'C', ha='right', va='bottom')
    ax.text(.12, L1 + .012, '$T_{load\\,1}$', va='bottom', fontsize=19); ax.text(.42, L2(.42) + .012, '$T_{load\\,2}$', ha='right', va='bottom', fontsize=19); ax.text(.33, T(.33, .2, .1) - .015, '$T_{motor}$', color=BLUE, va='top', fontsize=19)
    tag(ax, 'Unstable\npoint', (A, L1), (A - .08, 1.1 * m), RED); tag(ax, 'Maximum torque', (w[k], m), (1.17, 1.06 * m)); tag(ax, 'Stable\npoints', (B, L1), (1.15, .62 * m), GREEN); ax.annotate('', (C, L2(C)), (1.09, .6 * m), arrowprops=dict(arrowstyle='-|>', color=GREEN, lw=1.2, shrinkB=4, mutation_scale=12)); return f

@fig('EE362/voltage_control')
def voltage_control():
    f, ax = bare(9, 6.8); w = np.linspace(0, 1, 800); g = T(w, .2, .1); m = g.max(); L = lambda x: .36 * x ** 2; axis(ax, 'Torque', 'Speed', x=(0, 1.1), y=(0, 1.08)); x = np.linspace(0, 1.06, 60); ax.plot(x, L(x), color=INK, ls=(0, (2, 2)), lw=2.2)
    for v, n in ((1, '$V_s$ = rated voltage'), (.5, r'$V_s$ = rated voltage / $\sqrt{2}$'), (.25, '$V_s$ = rated voltage / 2')):
        ax.plot(w, v * g / m, color=BLUE); ymark(ax, v, f'{v * 100:.0f}%', x1=.8); ax.text(.3, v + .045, n, va='center', bbox=dict(fc='white', ec='none', pad=1), zorder=4); q = brentq(lambda z: v * T(z, .2, .1) / m - L(z), .5, .9999); dots(ax, [q], [L(q)])
    ax.text(1.07, L(1.06), 'Load\ntorque', va='bottom', ha='center'); xmarks(ax, {1: '$n_s$'}); ymark(ax, -.03, '0'); return f

@fig('EE362/torque_freq')
def torque_freq():
    f, ax = plot(9.2, 6.6, 'Speed (r/min)', 'Torque (Nm)'); r1, r2 = .25, .227; k = 75 / T(np.linspace(0, .999, 900), r2, r1).max()
    for hz in (20, 30, 40, 50, 60, 70): F = hz / 60; w = np.linspace(0, F, 600); t = k * T(w, r2, r1, f=F); ax.plot(w * 1800, t, color=BLUE)
    for hz, x, y in ((20, 560, 280), (30, 720, 210), (40, 950, 140), (50, 1190, 98), (60, 1500, 77), (70, 1790, 58)): ax.text(x, y, f'{hz} Hz', bbox=dict(fc='white', ec='none', pad=1))
    ax.set_xlim(0, 2150); ax.set_ylim(0, 300); ax.set_xticks(range(0, 2001, 200)); return f

FL = lambda sl, m=.16: 2 * sl * m / (sl ** 2 + m ** 2)      # torque at constant flux against slip speed sl, maximum 1 at m
@fig('EE362/constant_flux')
def constant_flux():
    f, ax = plot(9, 6.8, 'Speed (r/min)', 'Torque (Nm)', grid=False); m = 260
    for hz in (20, 30, 40, 50, 60): n = 30 * hz; w = np.linspace(0, n, 600); ax.plot(w, FL(n - w, m), color=BLUE); ax.text(n - 95, .46, f'{hz} Hz', ha='center', va='center', bbox=dict(fc='white', ec='none', pad=1), zorder=4)
    TL = .3; sl = brentq(lambda z: FL(z, m) - TL, 1, m); dash(ax, (0, TL), (1800 - sl, TL), color=INK)
    for hz in (20, 30, 40, 50, 60): dash(ax, (30 * hz - sl, 0), (30 * hz - sl, TL), color=INK); dots(ax, [30 * hz - sl], [TL], ms=7)
    ax.set_xlim(0, 1950); ax.set_ylim(0, 1.12); ax.set_yticks([TL]); ax.set_yticklabels(['$T_L$'], fontsize=20); ax.set_xticks(range(0, 1801, 300)); ax.annotate('', (1500 - sl, .06), (1500 - sl - 80, .06), arrowprops=dict(arrowstyle='-|>', color=RED, lw=1.5, shrinkB=0)); ax.annotate('', (1500, .06), (1580, .06), arrowprops=dict(arrowstyle='-|>', color=RED, lw=1.5, shrinkB=0)); ax.text(1590, .06, r'$\omega_{sl}$', color=RED, va='center', fontsize=20); return f

@fig('EE362/constant_torque')
def constant_torque():
    f, ax = bare(9.6, 5.6); m = .13; TL = .63; sl = brentq(lambda z: FL(z, m) - TL, 1e-4, m); wb = 1 - sl; ax.add_patch(Rectangle((0, 0), wb, 1.04, fc=PALE, zorder=0))
    for n in (.32, .49, .66, .83, 1): w = np.linspace(max(0, n - .32) if n == .32 else n - .24, n, 400); ax.plot(w, FL(n - w, m), color=BLUE if n == 1 else INK, lw=2.4); dots(ax, [n - sl], [TL], ms=8); dash(ax, (n - sl, 0), (n - sl, TL), color=INK)
    w = np.linspace(1.02, 1.3, 200); ax.plot(w, .78 * FL(1.3 - w, m), color=GREY, lw=1.8, ls=(0, (4, 3)))
    axis(ax, 'Torque', 'Speed', x=(0, 1.35), y=(0, 1.2)); dash(ax, (0, 1), (wb, 1)); ymark(ax, 1, 'Maximum torque'); ax.plot([0, wb], [TL, TL], color=BLUE, lw=2)
    for y, n, c in ((.3, 'Flux', GREEN), (.12, 'Slip frequency', PURPLE)): ax.plot([0, wb], [y, y], color=c, lw=2.4); ymark(ax, y, n, color=c)
    dash(ax, (wb, 0), (wb, 1.28)); dim(ax, 0, wb, 1.12, 'Constant torque region'); ax.text(1.04, .93, '$f_{rated}$', color=BLUE, fontsize=20); note(ax, r'$\omega_{base}$', (wb, 0), (1.14, .2), fontsize=20); xmarks(ax, {(1 + wb) / 2: '$\\omega_{sl}$'}); ax.annotate('', (wb, -.03), (wb - .06, -.03), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.2, shrinkB=0)); ax.annotate('', (1, -.03), (1.06, -.03), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.2, shrinkB=0)); ymark(ax, 0, '0'); return f

@fig('EE362/field_weakening')
def field_weakening():
    f, ax = bare(11, 5.4); m = .1; TL = .52; sl = brentq(lambda z: FL(z, m) - TL, 1e-4, m); wb = 1 - sl; tq = lambda w, n: (1 / max(n, 1)) ** 2 * FL(n - w, m); wt = wb / TL * .97
    for n in (.2, .4, .6, .8, 1): w = np.linspace(max(0, n - .2), n, 300); ax.plot(w, tq(w, n), color=INK, lw=2); dots(ax, [n - sl], [TL], ms=8)
    ex = np.linspace(1 - m, 3.25, 300); env = np.where(ex < 1 - m, 1, 1 / np.maximum(ex + m, 1) ** 2); ax.plot([0, 1 - m], [1, 1], color=GREY, lw=1.4, ls=(0, (3, 3))); g = ex < 2.05; ax.plot(ex[g], env[g], color=GREY, lw=1.4, ls=(0, (3, 3)))
    P = TL * wb; wBT = brentq(lambda w: 1 / (w + m) ** 2 - P / w, 1.1, 3); L = np.r_[np.linspace(0, wb, 5), np.linspace(wb, wBT, 60), np.linspace(wBT, 3.1, 60)]; ax.plot(L, np.where(L <= wb, TL, np.where(L <= wBT, P / np.maximum(L, .1), 1 / (L + m) ** 2)), color=BLUE, lw=3)
    for x in (wb + (wBT - wb) * np.array([.3, .62, .87])):
        n = brentq(lambda n: tq(x, n) - P / x, x + 1e-3, x + m * .999); w = np.linspace(n - .22, n, 300); ax.plot(w, tq(w, n), color=INK, lw=2); dots(ax, [x], [P / x], ms=8)
    for n in (wBT + m, wBT + m + .35, wBT + m + .72): w = np.linspace(n - .2, n, 300); ax.plot(w, tq(w, n), color=INK, lw=2); dots(ax, [n - m], [1 / n ** 2], ms=8)
    axis(ax, 'Torque', 'Speed', x=(0, 3.15), y=(0, 1.35)); ymark(ax, 1, 'Maximum\ntorque'); ymark(ax, 0, '0'); xmarks(ax, {wb: r'$\omega_{base}$', wBT: r'$\omega_{BT}$'})
    for x in (wb, wBT): dash(ax, (x, 0), (x, 1.5))
    for a, b, n in ((0, wb, 'Constant\ntorque region'), (wb, wBT, 'Constant\npower region'), (wBT, 3.15, 'Breakdown\ntorque region')): dim(ax, a, b, 1.3, n)
    ax.annotate('', (3.15, 1.16), (wb, 1.16), arrowprops=dict(arrowstyle='<|-|>', color=BLUE, lw=1.4, shrinkA=0, shrinkB=0, mutation_scale=13)); ax.text(2.55, 1.14, 'Field-weakening region', color=BLUE, ha='center', va='top')
    note(ax, '$f_{rated}$', (.94, .86), (1.18, 1.02), fontsize=19); bb = dict(fc='white', ec='none', pad=1); note(ax, 'Constant\ntorque locus', (.5, TL), (.42, .25), bbox=bb, zorder=6); note(ax, 'Constant\npower locus', (1.32, P / 1.32), (1.22, .15), bbox=bb, zorder=6); note(ax, 'Breakdown\ntorque locus', (2.55, 1 / 2.65 ** 2), (2.75, .5)); ax.set_ylim(-.08, 1.62); return f

@fig('EE362/capability_induction')
def capability_induction():
    f, ax = bare(8, 7.6); wb = 1; x = np.linspace(1, 1.9, 80); z = np.r_[0, 1, x]
    Y = dict(P=('Power (VA)', INK, np.r_[.1, 1, x * 0 + 1], (1.45, .955)), V=('Voltage', BLUE, np.r_[.04, .72, x * 0 + .72], (1.45, .757)), T=('Torque', RED, np.r_[.58, .58, .58 / x], (1.5, .445)), I=('Current', ORANGE, np.r_[.3, .3, x * 0 + .3], (1.25, .268)), F=('Flux', GREEN, np.r_[.19, .19, .19 / x], (1.58, .16)), S=('Slip frequency', PURPLE, np.r_[.05, .05, .05 * x ** 1.6], (.58, .09)))
    for n, c, y, p in Y.values(): ax.plot(z, y, color=c, lw=2.8); ax.text(*p, n, color=c, ha='center', va='center')
    axis(ax, '', 'Speed', x=(0, 1.9), y=(0, 1.2)); dash(ax, (1, 0), (1, 1.3), color=INK); dim(ax, 0, 1, 1.12, 'Constant torque\nregion'); dim(ax, 1, 1.9, 1.12, 'Constant power\nregion'); xmarks(ax, {1: r'$\omega_{base}$'}); ymark(ax, 0, '0'); ax.set_ylim(-.09, 1.4); return f

@fig('EE362/stator_frequency')
def stator_frequency():
    f, (a, b) = bare(12, 6.8, 2, gridspec_kw=dict(wspace=.12)); m = .3; D = .12; TL = .33; sl = brentq(lambda z: FL(z, m) - TL, 1e-4, m)
    for ax, d, l0 in ((a, D, .05), (b, -D, .45)):
        n1, n2 = 1, 1 + d; w = np.linspace(l0, n1, 400); ax.plot(w, FL(n1 - w, m), color=INK); w = np.linspace(l0 + d, (1 - sl + .02) if d < 0 else n2, 400); ax.plot(w, FL(n2 - w, m), color=BLUE)
        wm = 1 - sl; t2 = FL(n2 - wm, m); w2 = n2 - sl; ax.plot([.0 if d > 0 else .55, 1.3], [0, 0], color=INK, lw=2); ax.text(-.02 if d > 0 else .53, 0, '0', ha='right', va='center'); ax.plot([-.02, w2 if d > 0 else wm] if d > 0 else [.6, wm], [TL, TL], color=GREY, lw=1.6, ls=(0, (1, 2.5)))
        dots(ax, [wm], [TL]); dots(ax, [w2, wm], [TL, t2], BLUE); A = dict(arrowstyle='-|>', color=BLUE, lw=2, mutation_scale=15, shrinkA=0, shrinkB=4); ax.annotate('', (wm, t2), (wm, TL), arrowprops=A); y0 = -.12 if d > 0 else min(t2, 0) - .1
        for x in (wm, 1, n2): dash(ax, (x, TL if x == wm else 0), (x, -.36), ls=(0, (1, 2.5)))
        ax.set_xlim(-.05 if d > 0 else .3, 1.44); ax.set_ylim(-.52, 1.22)
        ax.text(1.22 if d > 0 else 1.2, 1.12, '$f_s<f_s^*$' if d > 0 else '$f_s>f_s^*$', ha='center', va='center', fontsize=22, bbox=dict(boxstyle='round,pad=.35', fc=PALE, ec=BLUE, lw=1.2))
    s = dict(arrowstyle='-|>', lw=1.3, mutation_scale=13, shrinkA=0, shrinkB=0); wm = 1 - sl; h = dict(ha='center', va='center')
    a.text(-.03, 1.0, 'Torque', ha='left'); a.text(-.03, TL, '$T_L$', ha='right', va='center', fontsize=21); note(a, '$f_s$', (.79, FL(.21, m)), (.67, .77), fontsize=21); note(a, '$f_s^*$', (1.01, FL(.11, m)), (1.14, .82), BLUE, fontsize=21); note(a, '$f_m$', (wm - .01, TL - .01), (.8, .18), fontsize=21)
    t2 = FL(sl + D, m); tag(a, 'Torque\nincrease', (wm, .56), (.62, .5), BLUE, PALE); a.annotate('', (wm + D, .41), (wm, .41), arrowprops=dict(s, color=BLUE)); a.text(wm + D + .02, .41, 'Speed increase', color=BLUE, va='center')
    a.annotate('', (1, -.1), (wm, -.1), arrowprops=dict(s, color=INK)); a.text(wm - .02, -.1, '$f_r$', ha='right', va='center', fontsize=21); a.annotate('', (1 + D, -.28), (wm, -.28), arrowprops=dict(s, color=BLUE)); a.text(wm - .02, -.28, '$f_r^*$', ha='right', va='center', fontsize=21, color=BLUE); a.text(.5, -.28, 'Slip frequency\nincrease', color=BLUE, bbox=dict(boxstyle='round,pad=.35', fc=PALE, ec=BLUE, lw=1.2), **h)
    t2 = FL(-(D - sl), m) if D > sl else FL(sl - D, m); note(b, '$f_s$', (.83, FL(.17, m)), (1.02, .92), fontsize=21); note(b, '$f_s^*$', (.62, FL(.26, m)), (.52, .8), BLUE, fontsize=21); note(b, '$f_m$', (wm + .005, TL + .01), (1.12, .45), fontsize=21); tag(b, 'Torque\ndecrease', (wm + .005, .15), (1.2, .19), BLUE, PALE)
    b.annotate('', (wm - D, .41), (wm, .41), arrowprops=dict(s, color=BLUE)); b.text(wm - D - .02, .41, 'Speed decrease', color=BLUE, va='center', ha='right', bbox=dict(fc='white', ec='none', pad=1)); b.annotate('', (1, -.1), (wm, -.1), arrowprops=dict(s, color=INK)); b.text(1.02, -.1, '$f_r$', va='center', fontsize=21); b.annotate('', (1 - D, -.36), (wm, -.36), arrowprops=dict(s, color=BLUE)); b.text(wm + .03, -.36, '$f_r^*$', va='center', fontsize=21, color=BLUE); b.text(.6, -.36, 'Slip frequency\ndecrease', color=BLUE, bbox=dict(boxstyle='round,pad=.35', fc=PALE, ec=BLUE, lw=1.2), **h)
    a.text(-.02, 1.17, '(A)', ha='left'); b.text(.42, 1.17, '(B)', ha='left'); return f

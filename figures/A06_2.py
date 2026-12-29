from kit import *
from A06_lib import *

# ---------- per-phase equivalent circuits ----------
def iarrow(ax, x0, x1, y, name, dy=.36): vec(ax, (x0, y), (x1, y), color=RED); tx(ax, (x0 + x1) / 2, y + dy, name, RED)
def simple(x='$jX_S$', ra=False, v=None, ear=False, both=False):
    f, ax = canvas(9.2, 6.4 if both else 5.8, (-.9, 8.6), (-.5, 6.1 if both else 5.5)); T, E = 4.2, 7.3
    vsource(ax, (0, .8), (0, 3.4), .72, ac=True); wire(ax, (0, .8), (0, 0), (E, 0)); wire(ax, (0, 3.4), (0, T), (2, T)); tx(ax, .95, 2.1, '$E_f$', BLUE, 22, ha='left'); inductor(ax, (2, T), (4.4, T), 1.7); tx(ax, 3.2, T + .62, x, fs=22)
    if ra: resistor(ax, (4.4, T), (6.3, T)); wire(ax, (6.3, T), (E, T)); tx(ax, 5.35, T - .55, '$R_A$')
    else: wire(ax, (4.4, T), (E, T))
    if ear: [tx(ax, q, T - .55, t, BLUE, 22) for q, t in ((2.3, '\u2212'), (3.2, '$E_{ar}$'), (4.1, '+'))]
    node(ax, E, T); node(ax, E, 0); tx(ax, E + .42, T, '+'); tx(ax, E + .42, 0, '\u2212')
    if both: iarrow(ax, 3.7, 2.7, T + 1.05, '$I_A$'); tx(ax, 4.0, T + 1.25, 'Motoring', PURPLE, 19, ha='left'); iarrow(ax, 2.7, 3.7, T - 1.05, '$I_A$'); tx(ax, 3.2, T - 1.45, 'Generating', GREEN, 19)
    else: iarrow(ax, 6.0, 7.0, T + .5, '$I_A$')
    bow(ax, (E + .1, .4), (E + .1, T - .4), .13)
    if v: tx(ax, E + (.62 if ear else -.1), 2.1, v, BLUE, 22, ha='left' if ear else 'right')
    return f
@fig('EE362/sync_simple_equivalent')
def se1(): return simple('$jX_Q$', v='$E_R$', ear=True)
@fig('EE362/sync_simple_equivalent2')
def se2(): return simple()
@fig('EE362/sync_simple_equivalent3')
def se3(): return simple(ra=True, v='$V_{ph}$')
@fig('EE362/sync_simple_equivalent4')
def se4(): return simple(ra=True, v='$V_{ph}$', both=True)

def branch(ax, a, b, n, side, es=None, eo=1.12):
    """one phase from a to b: source (minus at a), jXs, Ra, with the names on one side (+1 = left of the direction a to b)"""
    a, b, L, u, m = _f(a, b); P = lambda s, o=0: a + s * L * u + side * o * m
    vsource(ax, P(0), P(.33)); inductor(ax, P(.33), P(.68), side=side); resistor(ax, P(.68), P(1), .95); tx(ax, *P(.165, eo * (es or 1)), f'$E_{{A{n}}}$', BLUE); tx(ax, *P(.505, .78), '$jX_S$'); tx(ax, *P(.84, .66), '$R_A$')
from A06_lib import _frame as _f
@fig('EE362/synch_wye')
def wye():
    L = 6.4; k = L / np.sqrt(2); X = 7.8; f, ax = canvas(9.4, 8.2, (-5.6, 9.6), (-6.9, 6.4)); A, C, B = (k, k), (-k, k), (0, -L)
    branch(ax, (0, 0), A, 1, 1, eo=1.4); branch(ax, (0, 0), C, 3, 1); branch(ax, (0, 0), B, 2, 1, eo=1.3); node(ax, 0, 0, False); wire(ax, A, (X, k)); wire(ax, C, (-k, k + 1.3), (X, k + 1.3)); wire(ax, B, (X, -L))
    for y in (k, k + 1.3, -L): node(ax, X, y)
    tx(ax, X + .5, k, '+'); u = np.array([1, 1]) / np.sqrt(2); p = np.array([2.95, 2.95]) + .62 * np.array([1, -1]) / np.sqrt(2); vec(ax, p, p + .95 * u, color=RED); tx(ax, p[0] + .85, p[1] + .1, '$I_A$', RED); iarrow(ax, 5.6, 6.8, k + .32, '$I_L$', .42)
    bow(ax, (.95, -.3), (k + .75, k - .35), .3); tx(ax, 4.75, 1.45, r'$V_\phi$', BLUE); tx(ax, k + 1.15, k - .5, '+', BLUE); bow(ax, (X + .15, -L + .5), (X + .15, k - .5), .1); tx(ax, X + 1.3, -.9, '$V_T$', BLUE); return f
@fig('EE362/synch_delta')
def delta():
    s = 7.8; h = s * np.sqrt(3) / 2; A, B, C = (0, h), (-s / 2, 0), (s / 2, 0); X = 6.9; f, ax = canvas(9.8, 7.4, (-5.6, 8.6), (-2.1, 8.1))
    branch(ax, A, C, 1, 1); branch(ax, C, B, 2, 1); branch(ax, B, A, 3, 1, es=-1); wire(ax, A, (X, h)); wire(ax, C, (X, 0)); wire(ax, B, (B[0], -1.8), (X, -1.8))
    for p, o in ((A, 0), (C, 0), (B, 1), ((X, h), 1), ((X, 0), 1), ((X, -1.8), 1)): node(ax, *p, bool(o))
    u = np.array([.5, np.sqrt(3) / 2]); node(ax, *(np.array(A) - .5 * u)); tx(ax, X + .5, h, '+'); tx(ax, X + .5, 0, '\u2212'); p = np.array(B) + .56 * s * u - .42 * np.array([-u[1], u[0]]); vec(ax, p, p + .95 * u, color=RED); tx(ax, p[0] + .7, p[1] + .2, '$I_A$', RED); iarrow(ax, 3, 4.3, h + .35, '$I_L$', .42)
    bow(ax, (B[0] - .3, .5), (-.65, h + .15), -.32); tx(ax, -4.35, 4.75, r'$V_\phi$', BLUE); tx(ax, -.35, h + .5, '+', BLUE); tx(ax, B[0] - .5, .1, '\u2212', BLUE); bow(ax, (X + .15, .5), (X + .15, h - .5), .1); tx(ax, X + 1.15, h / 2, '$V_T$', BLUE); return f

@fig('EE362/synch_phasor')
def phasor():
    f, ax = canvas(12.6, 5, (-2.2, 14.6), (-1.1, 5.4)); T = 4; vsource(ax, (0, .8), (0, 3.2), .72, ac=True); wire(ax, (0, 3.2), (0, T), (1, T)); wire(ax, (0, .8), (0, 0), (5.2, 0)); inductor(ax, (1, T), (3.4, T), 1.8, 5); wire(ax, (3.4, T), (5.2, T)); node(ax, 5.2, T); node(ax, 5.2, 0)
    tx(ax, 2.2, T - .62, '$jX_s$', fs=22); midarrow(ax, (3.4, T), (5.2, T), .55, RED); tx(ax, 4.4, T - .62, r'$\tilde{I}$', RED, 22); vec(ax, (-1.2, .5), (-1.2, 3.5), color=BLUE); tx(ax, -1.75, 2, r'$\tilde{E}$', BLUE, 22); vec(ax, (5.2, .3), (5.2, T - .3), color=BLUE); tx(ax, 5.75, 2, r'$\tilde{V}$', BLUE, 22)
    o = np.array([7.4, 1.7]); k = 4.6; ph = np.radians(30); U = np.array([np.cos(ph), -np.sin(ph)]); N = np.array([np.sin(ph), np.cos(ph)]); V = o + [k, 0]; E = V + .62 * k * N; foot = o + k * np.cos(ph) * U; I = o + .62 * k * U
    vec(ax, o, V, r'$\tilde{V}$', BLUE, off=(16, -10)); vec(ax, o, E, r'$\tilde{E}$', BLUE, at=.62, off=(-8, 18)); vec(ax, V, E, r'$j\tilde{I}X_s$', PURPLE, at=.5, off=(34, -4)); vec(ax, o, I, r'$\tilde{I}$', RED, at=.8, off=(-6, -19))
    ax.plot(*zip(I, foot, V), color=GREY, lw=1.6, ls=(0, (4, 3))); q = .26; ax.plot(*zip(foot - q * U, foot - q * U + q * N, foot + q * N), color=INK, lw=1.4)
    dl = np.degrees(np.arctan2(*(E - o)[::-1])); angle(ax, o, 1.9, 0, dl, r'$\delta$', rl=2.25); angle(ax, o, 1.45, -30, 0, r'$\phi$', rl=1.8); return f

@fig('EE362/synch_full_circuit')
def full():
    f, ax = canvas(12.8, 5.4, (-1.5, 14.6), (-.5, 5.6)); T = 4.4; wire(ax, (0, T), (3, T)); resistor(ax, (3, T), (3, 2.3), var=True); inductor(ax, (3, 2.3), (3, 0), 1.4); wire(ax, (0, 0), (3, 0)); node(ax, 0, T); node(ax, 0, 0); tx(ax, 2.2, 3.4, '$R_F$'); tx(ax, 2.3, 1.15, '$L_F$'); iarrow(ax, 1, 2.1, T + .42, '$I_F$', .42)
    x = 5.6; E = x + 7.4; vsource(ax, (x, .9), (x, 3.5), .75, ac=True); wire(ax, (x, .9), (x, 0), (E, 0)); wire(ax, (x, 3.5), (x, T), (x + 1, T)); tx(ax, x + 1, 2.2, '$E_f$', BLUE, 22, ha='left'); inductor(ax, (x + 1, T), (x + 3.6, T), 1.7); resistor(ax, (x + 3.6, T), (x + 5.6, T)); wire(ax, (x + 5.6, T), (E, T)); tx(ax, x + 2.3, T - .6, '$jX_S$'); tx(ax, x + 4.6, T - .6, '$R_A$')
    iarrow(ax, x + 6, x + 7.1, T + .42, '$I_A$', .42); node(ax, E, T); node(ax, E, 0); tx(ax, E + .42, T, '+'); tx(ax, E + .42, 0, '\u2212'); bow(ax, (-.12, .4), (-.12, T - .4), -.13); tx(ax, -.95, 2.2, '$V_F$', BLUE); bow(ax, (E + .12, .4), (E + .12, T - .4), .13); tx(ax, E + .9, 2.2, '$V$', BLUE); return f

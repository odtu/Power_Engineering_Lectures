"""EE463/04: the three intervals of the two-diode commutation, each circuit above its part of the waveforms.  EE463/07: what a dc-dc converter is for."""
from kit import *

U = np.radians(50)                       # overlap; with this Ls the line current rises from 0 to Id in 0 < wt < u
wLI = 1 - np.cos(U)                      # omega Ls Id, for a source with the peak 1
vs = np.sin
def i_s(x): return np.where(x < 0, 0, np.where(x < U, (1 - np.cos(np.clip(x, 0, U))) / wLI, 1))
def v_d(x): return np.where(x < U, 0, vs(x))

def comm(k):
    f, ax = canvas(6.6, 8.2, (0, 9.9), (-.6, 11.7)); on1, on2 = k > 0, k < 2; pale = '#c4c4c4'; lw = 2.4; G = '#dcebdd'
    c1 = INK if on1 else pale; c2 = INK if on2 else pale; T = lambda x, y, s, c=INK, **q: ax.text(x, y, s, color=c, ha=q.pop('ha', 'center'), va='center', fontsize=q.pop('fs', 21), **q)
    xs, xn, xl, yt, yb = 1.1, 5.9, 8.5, 9.4, 6.0; ym = (yt + yb) / 2
    # wires
    wire(ax, (xs, yt), (1.9, yt), color=c1, lw=lw); wire(ax, (3.5, yt), (xn, yt), color=c1, lw=lw); wire(ax, (xs, yt), (xs, yb), (xn, yb), color=c1, lw=lw); wire(ax, (xn, yt), (xl, yt), (xl, yb), (xn, yb), lw=lw); wire(ax, (xn, yt), (xn, yb), color=c2, lw=lw)
    # source, inductor
    ax.add_patch(Circle((xs, ym), .62, fc='white', ec=c1, lw=lw, zorder=3)); q = np.linspace(-1, 1, 50); ax.plot(xs + .36 * q, ym + .24 * np.sin(np.pi * q), color=c1, lw=2, zorder=4); T(xs + 1.0, ym, r'$v_s$', BLUE if on1 else pale)
    T(xs + .95, ym + .95, '+' if k else '\u2212', BLUE if on1 else pale); T(xs + .95, ym - .95, '\u2212' if k else '+', BLUE if on1 else pale)
    q = np.linspace(0, 4 * np.pi, 200); ax.plot(1.9 + 1.6 * q / (4 * np.pi), yt + .32 * np.abs(np.sin(q)), color=c1, lw=lw + .3, zorder=3); T(2.7, yt - .55, r'$L_s$', c1); T(2.7, yt + .85, [r'$v_L=0$', r'$v_L=v_s$', r'$v_L=0$'][k], BLUE if on1 else pale)
    # diodes, on = green
    def diode(x, y, d, on, name, off):
        u = np.array(d, float); n = np.array([-u[1], u[0]]); p = np.array([x, y], float); c = GREEN if on else pale
        if on: ax.add_patch(Circle(p, .72, fc=G, ec='none', zorder=2.5)); wire(ax, p - .72 * u, p + .72 * u, lw=lw)
        ax.add_patch(Polygon([p - .32 * u + .36 * n, p - .32 * u - .36 * n, p + .32 * u], fc=c if on else 'white', ec=c, lw=2.2, zorder=4)); wire(ax, p + .32 * u + .38 * n, p + .32 * u - .38 * n, color=c, lw=3); T(x + off[0], y + off[1], name, c)
    diode(4.75, yt, (1, 0), on1, r'$D_1$', (0, 1.05)); diode(xn, ym, (0, 1), on2, r'$D_2$', (-1.1, 0))
    # load
    ax.add_patch(Circle((xl, ym), .62, fc='white', ec=INK, lw=lw, zorder=3)); vec(ax, (xl, ym + .4), (xl, ym - .42), color=RED, lw=2.4); T(xl + .95, ym, r'$I_d$', RED); T(7.2, yt - .7, [r'$v_d=0$', r'$v_d=0$', r'$v_d=v_s$'][k], BLUE)
    for y in (yt, yb): ax.plot([xn], [y], 'o', color=INK, ms=7, zorder=5)
    # current paths: heights of the red band follow the current
    def band(pts, w): p = np.array(pts); ax.plot(p[:, 0], p[:, 1], color=RED, lw=w, alpha=.2, solid_capstyle='round', solid_joinstyle='round', zorder=1)
    if k == 0: band([(xn, yb), (xn, yt), (xl, yt), (xl, yb), (xn, yb)], 15)
    if k == 1: band([(xs, yb), (xs, yt), (xl, yt), (xl, yb), (xs, yb)], 8); band([(xn, yb), (xn, yt)], 8)
    if k == 2: band([(xs, yb), (xs, yt), (xl, yt), (xl, yb), (xs, yb)], 15)
    T(3.4, yb - .55, [r'$i_s=0,\ \ i_{D2}=I_d$', r'$i_s$ rises,  $i_{D2}=I_d-i_s$ falls', r'$i_s=I_d,\ \ i_{D2}=0$'][k], RED, fs=20)
    # the part of the waveforms that belongs to this circuit
    a, b = [(-U, 0), (0, U), (U, 2 * U)][k]; X = lambda x: .35 + 9.2 * (x - a) / (b - a); x = np.linspace(a, b, 200)
    ax.add_patch(Rectangle((X(a), .15), 9.2, 4.75, fc='#f4f8f4' if k == 1 else '#fafafa', ec='none', zorder=0))
    zv, sv, zi, si = 3.15, 1.25, .55, 1.15; wire(ax, (X(a), zv), (X(b), zv), lw=1.3); wire(ax, (X(a), zi), (X(b), zi), lw=1.3)
    for e in (a, b): ax.plot([X(e)] * 2, [.15, 4.9], color=GREY, lw=1.1, ls=(0, (4, 4)))
    if k == 1: ax.fill_between(X(x), zv, zv + sv * vs(x), color=GREEN, alpha=.22, lw=0); T(X(.68 * U), zv + .34, r'$A_u$', GREEN)
    ax.plot(X(x), zv + sv * vs(x), color=BLUE, lw=2, ls=(0, (5, 4))); ax.plot(X(x), zv + sv * v_d(x + 1e-9), color=BLUE, lw=3.4)
    if k == 1: ax.plot([X(b)] * 2, [zv, zv + sv * vs(b)], color=BLUE, lw=3.4)
    ax.plot(X(x), zi + si * i_s(x), color=RED, lw=3.4); ax.plot(X(x), zi + si * (1 - i_s(x)), color=GREEN, lw=2.6)
    if k == 0: T(4.3, zv + .38, r'$v_d$', BLUE); T(1.3, 2.72, r'$v_s$', BLUE); T(6.3, zi + si + .32, r'$i_{D2}$', GREEN); T(6.3, zi + .34, r'$i_s$', RED)
    if k == 1: T(2.2, zi + si + .28, r'$i_{D2}$', GREEN); T(8.2, zi + si + .22, r'$i_s$', RED)
    if k == 2: T(5.0, zv + .8, r'$v_d=v_s$', BLUE); T(3.3, zi + si + .32, r'$i_s$', RED); T(3.3, zi + .34, r'$i_{D2}$', GREEN)
    T(4.9, 11.3, [r'$v_s<0$', r'$0<\omega t<u$', r'$u<\omega t<\pi$'][k], fs=23); ax.plot([0, 9.9], [-.6, 11.7], '.', color='white', ms=.1)
    for e, n in ((0, '0'), (U, '$u$')):
        if a - 1e-9 <= e <= b + 1e-9: T(X(e), -.2, n)
    return f
@fig('EE463/C8_comm_0')
def comm0(): return comm(0)
@fig('EE463/C8_comm_1')
def comm1(): return comm(1)
@fig('EE463/C8_comm_2')
def comm2(): return comm(2)

@fig('EE463/C8_step_up_down')
def step():
    f, axs = plt.subplots(3, 1, figsize=(9.4, 8.6), gridspec_kw=dict(hspace=.62)); t = np.linspace(0, 1, 400)
    def row(ax, title, vin, vout, nin, nout, top, ticks):
        ax.spines[['top', 'right']].set_visible(False); ax.set_xlim(0, 1.0); ax.set_ylim(0, top); ax.set_xticks([]); ax.set_yticks(ticks); ax.grid(axis='y', color=SOFT, lw=1.2); ax.set_axisbelow(True)
        ax.fill_between(t, vin, vout, color=PURPLE, alpha=.10, lw=0); ax.plot(t, vin, color=GREY, lw=3); ax.plot(t, vout, color=BLUE, lw=3.6); ax.set_ylabel('V'); ax.set_title(title, loc='left', fontsize=20, fontweight='bold')
        ax.text(1.02, vin[-1] if not callable(nin) else 0, nin, color=GREY, va='center', fontsize=19); ax.text(1.02, vout[-1], nout, color=BLUE, va='center', fontsize=19)
    one = np.ones_like(t); row(axs[0], 'Processor of a laptop', 19 * one, 1.1 * one, 'input 19 V', 'output 1.1 V', 24, [0, 10, 20]); row(axs[1], 'Solar panel to a grid inverter', 35 * one, 400 * one, 'input 35 V', 'output 400 V', 480, [0, 200, 400])
    vb = np.interp(t, [0, .05, .2, .5, .8, .9, .96, 1], [4.2, 4.08, 3.92, 3.7, 3.5, 3.35, 3.18, 3.0])
    ax = axs[2]; row(ax, 'Phone: the battery empties, the supply stays', vb, 3.3 * one, 'input 4.2 to 3.0 V', 'output 3.3 V', 4.6, [3, 3.3, 4.2]); ax.set_ylim(2.8, 4.45)
    for q in list(ax.texts): q.remove()
    ax.text(1.02, 2.97, 'input 4.2 to 3 V', color=GREY, va='center', fontsize=19); ax.text(1.02, 3.38, 'output 3.3 V', color=BLUE, va='center', fontsize=19); x0 = np.interp(-3.3, -vb, t); ax.plot([x0] * 2, [2.8, 3.3], color=GREY, lw=1.2, ls=(0, (4, 4))); ax.plot([x0], [3.3], 'o', color=PURPLE, ms=9)
    ax.text(.42, 3.45, 'step down', color=PURPLE, ha='center', fontsize=19); ax.text(x0 - .015, 3.02, 'step up', color=PURPLE, ha='right', fontsize=19); axs[0].text(.5, 9.5, 'step down', color=PURPLE, ha='center', fontsize=19); axs[1].text(.5, 200, 'step up', color=PURPLE, ha='center', fontsize=19)
    return f

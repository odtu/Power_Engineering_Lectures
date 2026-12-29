"""EE463/06 Power semiconductor devices: switching loss, MOSFET, IGBT"""
from A11_lib import *

@fig('EE463/diode_switching_loss')
def sw_loss():
    f, (a, b, c) = waves(3, w=10.5, ratios=[1.35, 1.6, 1.3], h=3); X = 12.4; ton, toff, T = 1.2, 7.6, 11.6
    tri, tfv, tdon = .8, .55, .35; tdoff, trv, tfi = .8, .75, 1.15; Vd, Io, Von = 1.18, 1.0, .05
    r0 = ton + tdon; r1 = r0 + tri; r2 = r1 + tfv; o0 = toff + tdoff; o1 = o0 + trv; o2 = o1 + tfi
    a.plot([0, ton, ton, toff, toff, T, T, X - .3], [-1, -1, 1, 1, -1, -1, 1, 1], color=INK); axis(a, '', '$t$', x=(0, X), y=(-1.9, 1.3)); a.text(-.15, 1.45, 'Switch\ncontrol\nsignal', ha='right', va='center', fontsize=16); a.text(-.15, 0, '0', ha='right', va='center'); a.text(.55, -.5, 'Off', ha='center', va='center'); a.text(4, .5, 'On', ha='center', va='center'); a.text(9.6, -.5, 'Off', ha='center', va='center')
    a.set_ylim(-4, 1.8); dim(a, ton, toff, -2.2, r'$t_{on}$'); dim(a, toff, T, -2.2, r'$t_{off}$'); dim(a, ton, T, -3.6, r'$T_s=1/f_s$'); [q.set_facecolor('none') for q in (a, b, c)]; f.subplots_adjust(hspace=.12)
    for ax, y, h in ((a, 1, .28), (a, 0, .28), (b, Io, .07), (b, Von, .07)): brk(ax, 6, y, h, .06)
    brk(a, 10.4, 0, .28, .06); brk(a, 10.4, -1, .28, .06)
    b.plot([0, r1, r2, o0, o1, X - .5], [Vd, Vd, Von, Von, Vd, Vd], color=BLUE); b.plot([0, r0, r1, o1, o2, X - .5], [0, 0, Io, Io, 0, 0], color=RED); axis(b, '', '$t$', x=(0, X), y=(-.75, 1.25)); b.text(-.15, 1.35, '$v_T,\\ i_T$', ha='right', va='center'); b.text(-.15, 0, '0', ha='right', va='center')
    b.set_ylim(-.95, 1.5); b.text(.9, Vd + .1, '$V_d$', color=BLUE, ha='center'); b.text(10.9, Vd + .1, '$V_d$', color=BLUE, ha='center'); b.text(4.2, Io + .06, '$I_o$', color=RED, ha='center'); b.annotate('$V_{on}$', (4.8, Von), (4.8, .38), ha='center', va='bottom', color=BLUE, arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.1, mutation_scale=12))
    dim(b, r0, r1, -.3, '$t_{ri}$'); dim(b, r1, r2, -.3, '$t_{fv}$'); dim(b, r0, r2, -.75, '$t_{c(on)}$'); dim(b, toff, o0, -.3, '$t_{d(off)}$'); dim(b, o0, o1, -.3, '$t_{rv}$'); dim(b, o1, o2, -.3, '$t_{fi}$'); dim(b, o0, o2, -.75, '$t_{c(off)}$')
    b.annotate('', (ton, -.3), (ton - .45, -.3), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.2, mutation_scale=12, shrinkA=0, shrinkB=0)); b.text(ton - .5, -.3, '$t_{d(on)}$', ha='right', va='center')
    P = Vd * Io; t = np.linspace(0, X - .5, 6000); v = np.interp(t, [0, r1, r2, o0, o1, X], [Vd, Vd, Von, Von, Vd, Vd]); i = np.interp(t, [0, r0, r1, o1, o2, X], [0, 0, Io, Io, 0, 0]); p = v * i; pl = np.interp(t, [0, r0, r1, r2, o0, o1, o2, X], [0, 0, P, Von, Von, P, 0, 0])
    c.plot(t, pl, color=PURPLE)
    for q0, q1 in ((r0, r2), (o0, o2)): m = (t >= q0) & (t <= q1); c.fill_between(t[m], pl[m], 0, color=PURPLE, alpha=.22, lw=0)
    axis(c, '', '$t$', x=(0, X), y=(0, 1.4)); c.text(-.15, 1.62, '$p_T(t)$', ha='right', va='center', color=PURPLE); ymark(c, P, '$V_dI_o$', x1=o1); c.text(-.15, 0, '0', ha='right', va='center'); brk(c, 6, Von, .08, .06)
    note(c, r'$W_{c(on)}\simeq\frac{1}{2}V_dI_o\,t_{c(on)}$', (r1 + .1, .45), (3.4, .5), ha='left'); note(c, r'$W_{c(off)}\simeq\frac{1}{2}V_dI_o\,t_{c(off)}$', (o1 - .1, .6), (7.7, 1.0), ha='right'); note(c, '$W_{on}$', (6.7, .05), (7.2, .34))
    from matplotlib.patches import ConnectionPatch
    for x, u, y0, w, y1 in ((ton, a, 1, b, -.4), (toff, a, -1, b, -.4), (r0, b, 0, c, 0), (r1, b, Io, c, P), (r2, b, Von, c, 0), (o0, b, Von, c, 0), (o1, b, Io, c, P), (o2, b, 0, c, 0)): f.add_artist(ConnectionPatch((x, y0), (x, y1), 'data', 'data', axesA=u, axesB=w, color=GREY, lw=1.1, ls=(0, (4, 4)), zorder=0))
    a.plot([T, T], [-3.7, -1], color=GREY, lw=1.1, ls=(0, (4, 4))); return f

@fig('EE463/mosfet_types')
def mosfet_types():
    d = circuit()
    for x, y, p, z in ((0, 0, False, False), (6, 0, True, False), (0, -4.4, False, True), (6, -4.4, True, True)):
        mos(d, (x, y + 1.2), (x, y - 1.2), side=-1, p=p, depletion=z, dot=True); T(d, (x - .3, y - 1.75), f"{'P' if p else 'N'}-channel"); T(d, (x - .3, y - 2.3), ('Depletion' if z else 'Enhancement') + ' type')
    return d

@fig('EE463/mosfet_VI')
def mosfet_vi():
    f, ax = canvas(11, 6.2, (-.6, 13.4), (-.5, 7.4)); ax.set_aspect('auto'); X = 9.5; K = .55; ov = [1.1, 1.52, 1.98, 2.45, 2.9]
    vv = np.linspace(0, 3.4, 200); bd = K * vv ** 2; ax.fill(np.r_[0, vv, 0], np.r_[0, bd, bd[-1]], fc='none', ec=GREY, hatch='//', lw=0, zorder=0)
    ln(ax, *zip(vv, bd), color=INK, lw=1.8, ls=':')
    for k in ov: v = np.linspace(0, X, 700); ln(ax, *zip(v, np.where(v < k, K * (2 * k * v - v ** 2), K * k * k)), color=RED, lw=2.6)
    ax.fill_between([0, X], [0, .14], [0, 0], fc='none', ec=GREY, hatch='////', lw=0); ln(ax, (0, 0), (.5, .1), (X, .14), color=RED, lw=2)
    vec(ax, (0, 0), (X + 1, 0), lw=1.6); vec(ax, (0, 0), (0, 7.2), lw=1.6); tx(ax, -.12, 7.1, '$i_D$', ha='right'); tx(ax, X + 1.15, 0, '$V_{DS}$', ha='left')
    q = dict(arrowstyle='<|-|>', color=INK, lw=1.4, mutation_scale=15, shrinkA=0, shrinkB=0); ax.annotate('', (1, 6.5), (9.3, 6.5), arrowprops=q); dot(ax, (3.4, 6.5)); tx(ax, 1.75, 7.0, 'Triode (linear region)', fs=17); tx(ax, 7, 6.98, 'Saturation region (active region)')
    ax.text(1.72, 5.75, '$V_{DS}<V_{GS}-V_{Th}$', ha='center', va='center', fontsize=16, bbox=dict(fc='white', ec='none', pad=1.5), zorder=6); tx(ax, 6.6, 5.75, '$V_{DS}>V_{GS}-V_{Th}$')
    vec(ax, (10.2, 3.2), (10.2, 4.9), lw=2); tx(ax, 10.45, 4.05, '$V_{GS}$ increases', ha='left'); tx(ax, X + .15, K * ov[2] ** 2, '$V_{GS}=V_{Th}+1$', ha='left'); ax.annotate('$V_{GS}<V_{Th}$', (9.4, .07), (11, .75), ha='center', va='center', arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.2, mutation_scale=13)); return f

@fig('EE463/MOSFET_equiv')
def mos_eq():
    d = circuit(); xg, xc, xr = 0, 2.2, 3.8; g = mos(d, (xc, 1.6), (xc, -1.6), side=-1, dot=True)
    yg = g[1]; W(d, g, (xg, yg)); N(d, (xg, yg)); W(d, (xg, yg), (xg, .35)); W(d, (xg, yg), (xg, -.9 - .1)); Cc(d, (xg, 2.1), (xg, .1), '$C_{gd}$', (-.55, 0)); W(d, (xg, .1), (xg, yg)); Cc(d, (xg, -.7), (xg, -2.6), '$C_{gs}$', (-.55, 0))
    W(d, (xg, 2.1), (xr, 2.1)); W(d, (xg, -2.6), (xr, -2.6)); W(d, (xc, 1.6), (xc, 3)); W(d, (xc, -1.6), (xc, -3.5)); Cc(d, (xr, 2.1), (xr, -2.6), '$C_{ds}$', (.55, 0)); N(d, (xc, 2.1), (xc, -2.6))
    Rc(d, (-3, yg), (xg, yg), '$R_g$', (0, .5)); open_term(d, (-3, yg)); T(d, (-3.25, yg), 'Gate', ha='right'); open_term(d, (xc, 3.05)); T(d, (xc, 3.45), 'Drain'); open_term(d, (xc, -3.55)); T(d, (xc, -3.95), 'Source'); return d

@fig('EE463/MOSFET_switching')
def mos_on():
    f, (a, b, c) = waves(3, w=9.5, ratios=[1.45, 1, 1], h=2.6); t = [.7, 2.2, 3.7, 6.5, 10.6]
    a.plot(t, [0, 4, 7.6, 7.6, 14.6], color=GREEN); a.set_ylim(0, 15); axis(a, 'Volts', '$t$', x=(0, 11), y=(0, 15)); ymark(a, 15, '15'); ymark(a, 0, '0'); a.texts[1].set_visible(False)
    a.text(8.7, 13.2, '$V_{GS}$', color=GREEN, ha='center'); a.text(5.1, 8.1, 'Miller plateau', ha='center', va='bottom'); ar = dict(arrowstyle='-|>', color=INK, lw=1.1, mutation_scale=12); a.annotate('$V_{th}$', (2.2, 4), (.9, 7), ha='center', arrowprops=ar); a.annotate('$V_{plt}$', (4.2, 7.6), (5, 3.8), ha='center', arrowprops=ar)
    for x, s in ((1.4, 1), (2.95, 2), (5.1, 3), (7.3, 4)): a.text(x, 11.5 if s < 4 else 11.3, str(s), ha='center', va='center', weight='bold')
    b.plot([0, 3.7, 6.5, 9], [1, 1, .03, .03], color=BLUE); axis(b, 'Volts', '$t$', x=(0, 11), y=(0, 1.1)); b.text(1, 1.06, '$V_{DS}$', color=BLUE, ha='center', va='bottom'); b.text(5.3, .62, 'On resistance', ha='center', va='center', rotation=-29, rotation_mode='anchor')
    c.plot([2.2, 3.7, 10.8], [0, 1, 1], color=RED); axis(c, 'Amps', '$t$', x=(0, 11), y=(0, 1.1)); c.text(5.1, 1.06, '$I_{drain}$', color=RED, ha='center', va='bottom')
    for x in (2.2, 3.7, 6.5):
        a.plot([x, x], [0, 13], color=GREY, lw=1.2, ls=(0, (4, 4)), zorder=0); b.plot([x, x], [0, 1.4], color=GREY, lw=1.2, ls=(0, (4, 4)), zorder=0, clip_on=False); c.plot([x, x], [0, 1.4], color=GREY, lw=1.2, ls=(0, (4, 4)), zorder=0, clip_on=False)
    for q in (a, b, c): [s.set_visible(False) for s in q.texts if s.get_text() in ('Volts', 'Amps')]; q.set_ylabel('Amps' if q is c else 'Volts', labelpad=22)
    return f

@fig('EE463/igbt')
def igbt():
    d = circuit()
    for x, top, bot, name in ((0, 'Drain', 'Source', 'MOSFET'), (5, 'Collector', 'Emitter', 'BJT'), (10, 'Collector', 'Emitter', 'IGBT')):
        for y, s in ((2.2, top), (-2.2, bot)): N(d, (x, y)); T(d, (x + .25, y), s, ha='left', fs=16)
        T(d, (x, -3.1), name, BLUE)
    g = mos(d, (0, 2.2), (0, -2.2), side=-1, gate=1.7); N(d, g); T(d, (g[0], g[1] - .45), 'Gate G', fs=16)
    c = 5 - .75; W(d, (5, 2.2), (5, .75), (c, .25)); W(d, (c, -.25), (5, -.75), (5, -2.2)); W(d, (c, .65), (c, -.65), lw=3); W(d, (c, 0), (c - .95, 0)); N(d, (c - .95, 0)); T(d, (c - .95, -.45), 'Base', fs=16); head(d, (4.93, -.7), (.75, -.5), INK)
    c = 10 - .75; W(d, (10, 2.2), (10, .75), (c, .25)); W(d, (c, -.25), (10, -.75), (10, -2.2)); W(d, (c, .65), (c, -.65), lw=3); W(d, (c - .18, .65), (c - .18, -.65)); W(d, (c - .18, -.55), (c - 1.1, -.55)); N(d, (c - 1.1, -.55)); T(d, (c - 1.1, -1), 'Gate', fs=16); head(d, (9.93, -.7), (.75, -.5), INK)
    T(d, (2.3, 0), '+', fs=30); T(d, (7, 0), '=', fs=30); return d

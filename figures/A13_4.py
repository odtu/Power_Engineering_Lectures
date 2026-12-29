from A13_lib import *
GATE, CLOSED = '#d3d8e0', 'On'

def ct_out(d, x, yt, ym, yb, names=('$D_1$', '$D_2$'), lab=('$S_2$', '$S_1$'), vlab=None, L=True, Lx='$L_x$', vx=True, ix=None, iD=False, dots=True):
    """centre-tapped secondary at x (top yt, tap ym, bottom yb) with two diodes, L, C and R"""
    WIND(d, x, ym, yt, -1, 5, .4); WIND(d, x, yb, ym, -1, 5, .4); PD(d, (x - .5, yt - .35), (x - .5, ym - .35)); N(d, (x, ym)); a = x + 3.4; ex = 1.6
    for y0, y1, n in ((ym, yt, lab[0]), (yb, ym, lab[1])): T(d, (x - .45, (y0 + y1) / 2), n, ha='right') if n else None
    if vlab:
        for y0, y1, n in ((ym, yt, vlab[0]), (yb, ym, vlab[1])): V(d, (x + .6, y1 - .5), (x + .6, y0 + .5), n)
    C(d, 'D', (x, yt), (a, yt), names[0], off=.6); C(d, 'D', (x, yb), (a, yb), names[1], off=.8, side=-1); HOP(d, (a, yb), (a, yt), [ym]); N(d, (a, yt)); c = a + (4.4 if L else 3.4)
    if vx: V(d, (a + .6, yt - (1.1 if L else .6)), (a + .6, ym + .5), '$v_x$')
    if L: C(d, 'L', (a, yt), (a + 3.4, yt), Lx, off=.62); T(d, (a + .85, yt - .48), '+', BLUE); T(d, (a + 1.75, yt - .55), '$v_{L_x}$', BLUE); T(d, (a + 2.65, yt - .48), '\u2212', BLUE); I(d, (a + 3.3, yt + .42), 'r', '$i_{L_x}$'); W(d, (a + 3.4, yt), (c + 2.4, yt))
    else: W(d, (a, yt), (c + 2.4, yt))
    if ix: I(d, (a + 1.7, yt + .42), 'r', ix)
    if iD: I(d, (x + .75, yt - .45), 'r', '$i_{D_1}$', side=-1, ln=.8); I(d, (x + .75, yb + .42), 'r', '$i_{D_2}$', ln=.8)
    W(d, (x, ym), (c + 2.4, ym)); C(d, 'C', (c, yt), (c, ym), '$C$', side=-1); C(d, 'R', (c + 2.4, yt), (c + 2.4, ym), '$R$', side=-1, off=.55); N(d, (c, yt), (c, ym)); V(d, (c + 3.2, yt - .3), (c + 3.2, ym + .3), '$V_o$')

def pp_primary(d, x, yt, ym, yb, xs, base, sw):
    """centre-tapped primary at x; the left switch leg at xs goes to the upper end, the right one to the lower end"""
    WIND(d, x, ym, yt, 1, 5, .4); WIND(d, x, yb, ym, 1, 5, .4); PD(d, (x + .55, yt - .35), (x + .55, ym - .35)); N(d, (x, ym)); T(d, (x + .45, (yt + ym) / 2), '$P_2$', ha='left'); T(d, (x + .45, (yb + ym) / 2), '$P_1$', ha='left')
    V(d, (x - .65, yt - .5), (x - .65, ym + .5), '$v_{P_2}$'); V(d, (x - .65, ym - .5), (x - .65, yb + .5), '$v_{P_1}$'); W(d, (x, yt), (xs, yt)); HOP(d, (xs, yt), (xs, yb), [ym], r=.2); W(d, (x, yb), (x, yb - .3))
    SW(d, (xs, yb), (xs, base), side=1); SW(d, (x, yb - .3), (x, base), side=1); N(d, (xs, base)); W(d, (xs, base), (x, base))
@fig('EE464/push_pull')
def push_pull():
    d = circ(.43); yt, ym, yb, y = 7, 3.6, .2, -3.4; C(d, 'V', (0, -2), (0, 2), '$V_s$', off=.75, side=-1, tc=BLUE); W(d, (0, 2), (0, ym), (4.6, ym)); W(d, (0, -2), (0, y), (1.8, y)); pp_primary(d, 4.6, yt, ym, yb, 1.8, y, None); T(d, (1.45, -1.6), '$Sw_2$', ha='right'); T(d, (4.25, -1.9), '$Sw_1$', ha='right'); V(d, (6.0, -.9), (6.0, -2.9), '$v_{SW}$')
    CORE(d, 6.15, yb + .5, yt - .5); T(d, (6.2, yt + .6), '$N_p:N_s$'); ct_out(d, 7.9, yt, ym, yb, vlab=('$v_{S_2}$', '$v_{S_1}$')); return d
def pulses(rows, h=1.7, w=9.4, T1=2.0):
    """switch signals: rows of (name, [(start, end), ...]); the first pulse carries the word"""
    f, axs = waves(len(rows), w=w, h=h); axs = axs if len(rows) > 1 else [axs]
    for ax, (n, ps, word) in zip(axs, rows):
        for k, (a, b) in enumerate(ps): ax.fill_between([a, b], 0, 1, color=GATE, lw=0); ax.text((a + b) / 2, .5, word, ha='center', va='center') if k == 0 and word else None
        x, y = [0], [0]
        for a, b in ps: x += [a, a, b, b]; y += [0, 1, 1, 0]
        x.append(T1); y.append(0); ax.plot(x, y, color=INK); axis(ax, n, '$t$', x=(0, T1), y=(0, 1))
    return f, axs
D = .33; HALF = {.5: r'$\dfrac{T}{2}$', .5 + D: r'$\dfrac{T}{2}+DT$'}
def two_switch(a, b, word): 
    f, axs = pulses([(a, [(0, D), (1, 1 + D)], word), (b, [(.5, .5 + D), (1.5, 1.5 + D)], '')], h=2.1); xmarks(axs[0], {D: '$DT$', 1: '$T$'}); xmarks(axs[1], HALF); return f
@fig('EE464/push_pull_operation_modes')
def pp_modes(): return two_switch('$Sw_1$', '$Sw_2$', 'On')
@fig('EE464/full_bridge_operating')
def fb_modes(): return two_switch('$Sw_1, Sw_2$', '$Sw_3, Sw_4$', 'Closed')
@fig('EE464/half_bridge_operating')
def hb_modes(): return two_switch('$Sw_1$', '$Sw_2$', 'Closed')
@fig('EE464/push_pull_operation2')
def pp_waves():
    f, axs = waves(4, w=8.6, h=2, ratios=[.8, .8, 1, 1.1]); f.subplots_adjust(hspace=.62); [q.patch.set_visible(False) for q in axs]; t = np.linspace(0, 1.9999, 6000); q = t % .5; on = q < D; vx = on * 1.; i = np.where(on, .75 + .35 * q / D, 1.1 - .35 * (q - D) / (.5 - D))
    for ax, o, n in ((axs[0], 0, '$Sw_1$'), (axs[1], .5, '$Sw_2$')):
        s = ((t - o) % 1 < D) * (t >= o) * 1.; ax.plot(t, s, color=INK); ax.fill_between(t, 0, s, color=GATE, lw=0); axis(ax, n, '$t$', x=(0, 2), y=(0, 1))
    axs[0].text(D / 2, .48, 'On', ha='center', va='center'); xmarks(axs[0], {D: '$DT$', 1: '$T$'}); xmarks(axs[1], HALF)
    a = axs[2]; a.plot(t, vx, color=BLUE); shade(a, t, vx, color=BLUE, alpha=.13); axis(a, '$v_x$', '$t$', x=(0, 2), y=(0, 1), color=BLUE); xmarks(a, {D: '$DT$', **HALF, 1.0: ''}); a.annotate('$T$', (1.03, 0), (0, -5), textcoords='offset points', va='top', ha='left')
    a = axs[3]; a.plot(t, i, color=RED); shade(a, t, i, alpha=.1); axis(a, '$i_{L_x}$', '$t$', x=(0, 2), y=(0, 1.1), color=RED); [a.plot([x, 2.12], [y, y], color=GREY, lw=1.1, ls=(0, (4, 4))) for x, y in ((1.5 + D, 1.1), (2, .75))]; a.annotate('', (2.08, 1.1), (2.08, .75), arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=1.2, mutation_scale=10, shrinkA=0, shrinkB=0)); a.text(2.12, .92, r'$\Delta i_{L_x}$', va='center')
    for x in (0, .5, 1, 1.5): [axs[k].plot([x + D] * 2, [0, 1.2], color=GREY, lw=.9, ls=(0, (3, 4)), zorder=0) for k in (3,)]
    return f
@fig('EE464/push_pull_magnetic')
def pp_magnetic():
    f, axs = plt.subplots(1, 2, figsize=(11.4, 5.4)); f.subplots_adjust(wspace=.18); H = np.linspace(-3.2, 3.2, 900); br = lambda h, hc: 1.0 * np.tanh(1.5 * (h - hc)) + .06 * h
    for ax, nm, c in zip(axs, ('Forward converter\nB-H operating area', 'Push-pull converter\nB-H operating area'), (BLUE, GREEN)):
        ax.axis('off'); ax.set_xlim(-3.9, 4.6); ax.set_ylim(-2.05, 1.75); ax.plot(H, br(H, .55), color=INK, lw=2); ax.plot(H, br(H, -.55), color=INK, lw=2)
        s = dict(arrowstyle='-|>', color=INK, lw=1.4, mutation_scale=15, shrinkA=0, shrinkB=0); ax.annotate('', (3.7, 0), (-3.5, 0), arrowprops=s); ax.annotate('', (0, 1.6), (0, -1.5), arrowprops=s); ax.text(-.15, 1.6, 'Flux density\n$B$ (gauss)', ha='right', va='top', fontsize=15); ax.text(4.6, -.1, 'Magnetic field\nintensity $H$\n(oersted)', ha='right', va='top', fontsize=15); ax.text(.2, -1.62, nm, ha='center', va='top', fontsize=18, weight='bold')
        ax.plot([-.1, .1], [1.06, 1.06], color=INK); ax.text(-.95, .95, r'$B_{SAT}$', ha='right', va='center')
    def loop(ax, B0, B1, c, w=.17):
        """minor loop between two flux densities: rises on the right, falls on the left side"""
        b = np.linspace(B0, B1, 200); hh = np.interp(b, br(H, 0), H) ; g = w * np.sqrt(np.clip(1 - (2 * (b - B0) / (B1 - B0) - 1) ** 6, 0, 1)); x = np.r_[hh + g, (hh - g)[::-1]]; y = np.r_[b, b[::-1]]; ax.fill(x, y, color=c, alpha=.22, lw=0); ax.plot(np.r_[x, x[0]], np.r_[y, y[0]], color=c, lw=2.6)
    a, b = axs; r = br(0, -.55); loop(a, *(.0, 0.0001), BLUE) if 0 else None
    # forward: from the remanent flux up and back
    q = np.linspace(0, 1, 200); x1 = .02 + 1.18 * q; y1 = r + (br(1.2, .12) - r) * q ** 1.0
    up = r + (.93 - r) * q; hu = .0 + .95 * q ** 1.0 + .34 * np.sin(np.pi * q) ** .8; hd = .95 * q - .02 * np.sin(np.pi * q)
    r0 = .28; up = r0 + (.93 - r0) * q; mid = np.interp(up, br(H, 0), H); hu = mid + .2 * np.sin(np.pi * q) ** .5; hd = mid - .2 * np.sin(np.pi * q) ** .5; k = min(hd.min(), 0)
    a.fill(np.r_[hu, hd[::-1]], np.r_[up, up[::-1]], color=BLUE, alpha=.22, lw=0); a.plot(np.r_[hu, hd[::-1]], np.r_[up, up[::-1]], color=BLUE, lw=2.6); a.plot([-.1, .1], [r0, r0], color=INK); a.text(-.62, r0 + .02, '$B_R$', ha='right', va='center')
    a.annotate('Operation in\nquadrant 1 only', (.5, .55), (1.5, .52), color=BLUE, ha='left', va='center', fontsize=16, arrowprops=dict(arrowstyle='-|>', color=BLUE, lw=1.5)); loop(b, -.93, .93, GREEN); b.annotate('Operation in\nquadrants 1 & 3', (.62, .62), (1.5, .52), color=GREEN, ha='left', va='center', fontsize=16, arrowprops=dict(arrowstyle='-|>', color=GREEN, lw=1.5)); b.annotate('', (-.28, -.58), (1.75, .28), arrowprops=dict(arrowstyle='-|>', color=GREEN, lw=1.5)); return f

@fig('EE464/full_bridge')
def full_bridge():
    d = circ(.43); yt, yb = 9, -3; a, b = 2, 4.6; C(d, 'V', (0, 1), (0, 5), '$V_s$', off=.75, side=-1, tc=BLUE); W(d, (0, 5), (0, yt), (b, yt)); W(d, (0, 1), (0, yb), (b, yb)); p1, p2 = 5.4, .6
    SW(d, (a, yt), (a, 6.2), '$Sw_1$'); SW(d, (b, yt), (b, 6.2), '$Sw_3$'); SW(d, (a, -.2), (a, yb), '$Sw_4$'); SW(d, (b, -.2), (b, yb), '$Sw_2$'); W(d, (a, 6.2), (a, -.2)); W(d, (b, 6.2), (b, -.2)); HOP(d, (a, p1), (7, p1), [b]); W(d, (b, p2), (7, p2)); N(d, (a, yt), (a, yb), (a, p1), (b, p2))
    WIND(d, 7, p2, p1, 1, 7, .5); PD(d, (6.65, p1 - .4)); V(d, (6.35, p1 - 1), (6.35, p2 + .7), '$v_P$'); T(d, (7, p1 + .5), '$N_P$'); CORE(d, 7.8, .2, 5.8); ct_out(d, 9, 6.2, 3, -.2, lab=('$N_S$', '$N_S$')) if 0 else None
    WX(d, 9.3, 6.4, 3, -.4); return d
def WX(d, x, yt, ym, yb):
    ct_out(d, x, yt, ym, yb, lab=(None, None)); T(d, (x + .35, (yt + ym) / 2), '$N_S$', ha='left'); T(d, (x + .35, (yb + ym) / 2), '$N_S$', ha='left')
def vp_vx(top, bot, sec):
    f, (a, b) = waves(2, w=8.8, h=3.1, ratios=[1.35, 1]); t = np.linspace(0, 1.9999, 6000); s1, s2 = (t % 1 < D) * 1., ((t - .5) % 1 < D) * 1.; vp = s1 - s2; a.plot(t, vp, color=BLUE); shade(a, t, vp, color=BLUE, alpha=.13); axis(a, '$v_P$', '$t$', x=(0, 2), y=(-1, 1.35), color=BLUE); ymark(a, .9, top); ymark(a, -1, bot)
    b.plot(t, abs(vp), color=BLUE); shade(b, t, abs(vp), color=BLUE, alpha=.13); axis(b, '$v_x$', '$t$', x=(0, 2), y=(0, 1.35), color=BLUE); ymark(b, .85, sec); xmarks(b, {D: '$DT$', **HALF}); b.annotate('$T$', (1.03, 0), (0, -5), textcoords='offset points', va='top', ha='left')
    for x in (D, .5, .5 + D, 1, 1 + D, 1.5, 1.5 + D): b.plot([x, x], [1, 1.5], color=GREY, lw=.9, ls=(0, (3, 4)), zorder=0); a.plot([x, x], [-1.05, 0], color=GREY, lw=.9, ls=(0, (3, 4)), zorder=0)
    return f
@fig('EE464/full_bridge2')
def fb_waves(): return vp_vx('$V_s$', '$-V_s$', r'$V_s\left(\dfrac{N_S}{N_P}\right)$')
@fig('EE464/half_bridge_operating2')
def hb_waves(): return vp_vx(r'$\dfrac{V_s}{2}$', r'$-\dfrac{V_s}{2}$', r'$\dfrac{V_s}{2}\left(\dfrac{N_S}{N_P}\right)$')
@fig('EE464/half_bridge')
def half_bridge():
    d = circ(.43); yt, yb = 9, -3; m = 6; n = 0; c, s = 2.4, 5; C(d, 'V', (0, 1), (0, 5), '$V_s$', off=.75, side=-1, tc=BLUE); W(d, (0, 5), (0, yt), (s, yt)); W(d, (0, 1), (0, yb), (s, yb)); C(d, 'C', (c, yt), (c, m - .2), '$C_1$', off=.5); C(d, 'C', (c, n), (c, yb), '$C_2$', off=.5); W(d, (c, m), (c, n)); SW(d, (s, yt), (s, m), '$Sw_1$'); SW(d, (s, n), (s, yb), '$Sw_2$'); W(d, (s, m), (s, n))
    for y1, y0 in ((yt, m), (n, yb)): T(d, (c - .4, y1 - .55), '+', BLUE); T(d, (c - .4, y0 + .45), '\u2212', BLUE); T(d, (c - .6, (y1 + y0) / 2 - .05), r'$\dfrac{V_s}{2}$', BLUE, 'right')
    p1, p2 = 5.4, .6; W(d, (s, p1), (7.4, p1)); HOP(d, (c, p2), (7.4, p2), [s]); N(d, (c, yt), (c, yb), (s, p1), (c, p2)); WIND(d, 7.4, p2, p1, 1, 7, .5); PD(d, (7.05, p1 - .4)); V(d, (6.7, p1 - 1), (6.7, p2 + .7), '$v_P$'); T(d, (7.4, p1 + .5), '$N_P$'); CORE(d, 8.2, .2, 5.8); WX(d, 9.7, 6.4, 3, -.4); return d

@fig('EE464/DAB-converter')
def dab():
    d = circ(.43); yt, yb = 7.6, 0; W(d, (0, yt), (6, yt)); W(d, (0, yb), (6, yb)); C(d, 'B', (0, yb), (0, yt), r'$V_{in}$', off=.7, tc=BLUE); C(d, 'B', (20, yb), (20, yt), r'$V_{out}$', off=.7, side=-1, tc=BLUE); W(d, (12.8, yt), (20, yt)); W(d, (12.8, yb), (20, yb)); u, v = 4.8, 2.8
    for x, a, b, y in ((2.4, 1, 3, u), (6, 2, 4, v), (12.8, 1, 3, u), (16.4, 2, 4, v)):
        q = 'S' if x < 9 else 'Q'; MOS(d, (x, yt), (x, yt - 2.4), side=-1, text=f'${q}_{a}$', off=1.35, fill=True); MOS(d, (x, 2.4), (x, yb), side=-1, text=f'${q}_{b}$', off=1.35, fill=True); W(d, (x, yt - 2.4), (x, 2.4)); N(d, (x, y), (x, yt), (x, yb))
    HOP(d, (2.4, u), (8.6, u), [6]); W(d, (6, v), (8.6, v)); W(d, (10.2, u), (12.8, u)); HOP(d, (10.2, v), (16.4, v), [12.8]); WIND(d, 8.6, v, u, 1, 4, .2); WIND(d, 10.2, v, u, -1, 4, .2); CORE(d, 9.4, v + .1, u - .1); PD(d, (8.25, u - .4), (10.55, u - .4)); T(d, (9.4, u + .7), '$n_1:n_2$'); return d

@fig('EE464/current_source_converter')
def current_fed():
    d = circ(.42); yt, ym, yb, y = 7, 3.6, .2, -3.4; C(d, 'V', (0, -2), (0, 2), '$V_s$', off=.75, side=-1, tc=BLUE); W(d, (0, 2), (0, ym)); C(d, 'L', (0, ym), (3.4, ym), '$L_x$', off=.62); W(d, (3.4, ym), (7.4, ym)); I(d, (3.4, ym + .42), 'r', '$i_{L_x}$'); T(d, (.7, ym - .5), '+', BLUE); T(d, (1.7, ym - .57), '$v_{L_x}$', BLUE); T(d, (2.7, ym - .5), '\u2212', BLUE)
    W(d, (0, -2), (0, y), (4.7, y)); pp_primary(d, 7.4, yt, ym, yb, 4.7, y, None); V(d, (4.2, -.9), (4.2, -2.9)); T(d, (4.3, -1.9), '$v_{Sw2}$', BLUE, 'right'); V(d, (6.9, -.9), (6.9, -2.9)); T(d, (7.05, -1.9), '$v_{Sw1}$', BLUE, 'right'); T(d, (7.85, ym), '$N_1$', ha='left', fs=15)
    CORE(d, 8.95, yb + .5, yt - .5); T(d, (9, yt + .6), '$N_P:N_S$'); ct_out(d, 10.7, yt, ym, yb, lab=(None, None), L=False, vx=False, ix='$i_x$', iD=True); return d
Dc = .67
@fig('EE464/current_source2')
def cs_switches():
    f, axs = pulses([('$S_1$', [(0, Dc), (1, 1 + Dc)], 'Closed'), ('$S_2$', [(0, Dc - .5), (.5, .5 + Dc), (1.5, 2.08)], '')], h=2.1, T1=2.1); xmarks(axs[0], {Dc: '$DT$', 1: '$T$'}); 
    axs[1].plot([2.08, 2.08], [.0, .98], color='white', lw=5); axs[1].plot([2.05, 2.1], [0, 0], color=INK, lw=1.4)
    for o in (0, .5, 1, 1.5): axs[1 if o % 1 else 0].text(o + (Dc - .5) / 2, .5, 'both\non', ha='center', va='center', fontsize=15, color=RED); [axs[k].fill_between([o, o + Dc - .5], 0, 1, color=RED, alpha=.18, lw=0) for k in (0, 1)]
    return f
@fig('EE464/current_source3')
def cs_currents():
    f, axs = waves(3, w=9, h=1.75); w = 1 - Dc; d1, d2 = [(Dc - .5, .5), (1.5 - .5 + Dc - .5, 1.5)], [(Dc, 1), (1 + Dc, 2)]
    for ax, n, ps in zip(axs, ('$i_{D_1}$', '$i_{D_2}$', '$i_x$'), (d1, d2, sorted(d1 + d2))):
        x, y = [0], [0]
        for a, b in ps: x += [a, a, b, b]; y += [0, 1, 1, 0]
        ax.plot(x + [2.1], y + [0], color=RED); [ax.fill_between([a, b], 0, 1, color=RED, alpha=.12, lw=0) for a, b in ps]; axis(ax, n, '$t$', x=(0, 2.1), y=(0, 1), color=RED)
    xmarks(axs[2], {Dc: '$DT$', 1: '$T$'}); return f

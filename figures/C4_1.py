"""EE361/20, 21, 22: buck and boost modes above their waveforms, question figures"""
from C4_lib import *

def circuit_mode(ax, kind, on, x, y, h=2.5):
    """converter in one switch position, lower left corner x, y; the conducting path is red"""
    t, m, a, r = y + h, y + h / 2, x + 1.25, x + 8.1; c = x + 6.45; R = lambda q: RED if q else OFF
    if kind == 'buck':
        k = x + 3.3; dc(ax, (a, y), (a, t), RED if on else INK); L(ax, (a, t), (a + .3, t), c=R(on)); switch(ax, (a + .3, t), (k, t), on); L(ax, (a, y), (k, y), c=R(on)); diode(ax, (k, y), (k, t), not on)
        L(ax, (k, t), (r, t), c=RED); L(ax, (r, y), (k, y), c=RED); ax.add_patch(Rectangle((k + .55, t - .1), 1.8, .34, fc='white', ec='none', zorder=3.2)); ind(ax, (k + .5, t), (k + 2.4, t), r=.21); mid = k + 1.45; vl = ('$V_d - V_o$' if on else '$-V_o$')
    else:
        k = x + 4.3; dc(ax, (a, y), (a, t), RED); L(ax, (a, t), (k, t), c=RED); L(ax, (a, y), (k, y), c=RED); ax.add_patch(Rectangle((a + .55, t - .1), 1.8, .34, fc='white', ec='none', zorder=3.2)); ind(ax, (a + .5, t), (a + 2.4, t), r=.21); mid = a + 1.45; switch(ax, (k, y), (k, t), on, side=1)
        diode(ax, (k, t), (c, t), not on); L(ax, (k, y), (c, y), c=R(not on)); L(ax, (c, t), (r, t), c=RED if not on else ORANGE); L(ax, (c, y), (r, y), c=RED if not on else ORANGE); vl = '$V_d$' if on else '$V_d - V_o$'
    e = ORANGE if kind == 'boost' and on else INK; cap(ax, (c, y), (c, t), e); res(ax, (r, y), (r, t), e); nodes(ax, (k, y), (k, t), (c, y), (c, t))
    T(ax, a - .85, m, '$V_d$', BLUE, 21); T(ax, r + .55, m, '$V_o$', BLUE, 21); T(ax, r + .5, t - .2, '+', BLUE); T(ax, r + .5, y + .2, '\u2212', BLUE); T(ax, c - .5, m, '$C$'); T(ax, r - .42, m, '$R$')
    T(ax, mid - 1.05, t - .42, '+', BLUE); T(ax, mid, t - .48, '$v_L$', BLUE, 21); T(ax, mid + 1.05, t - .42, '\u2212', BLUE); ar(ax, (mid - .5, t + .52), (mid + .5, t + .52), RED); T(ax, mid + .9, t + .6, '$i_L$', RED, 21, zorder=6)
    return vl

def modes(kind, blank=False):
    """both circuits, each one directly above its part of the period (drawn for D = 0.5)"""
    f, ax = canvas(16.4, 8.6, (-.7, 20.4), (-.45, 10.6)); x0, xm, x1 = .9, 10.2, 19.5; up, dn, r = .95, -.95, .42
    for a, b, c, s in ((x0, xm, RED, 'Switch ON'), (xm, x1, GREEN, 'Switch OFF')): ax.add_patch(Rectangle((a, -.1), b - a, 10.6, fc=c, alpha=.055, ec='none', zorder=0)); T(ax, a + .25, 10.1, s, c, 22, 'left', fontweight='bold')
    for on, x in ((True, x0 + .15), (False, xm + .15)): circuit_mode(ax, kind, on, x + .1, 6.35)
    z1, z2 = 4.3, .55
    for z, s, c, top in ((z1, '$v_L$', BLUE, 5.85), (z2, '$i_L$', RED, 2.75)): ar(ax, (x0, z), (x1 + .6, z), w=1.6); ar(ax, (x0, z - (1.2 if z == z1 else 0)), (x0, top), w=1.6); T(ax, x0 - .25, top - .15, s, c, 23, 'right'); T(ax, x0 - .2, z, '0', size=18, ha='right'); T(ax, x1 + .75, z - .25, '$t$', size=20)
    for x in (xm, x1): ax.plot([x, x], [-.1, 5.8], color=GREY, lw=1.3, ls=(0, (4, 4)), zorder=1)
    if blank: T(ax, (x0 + xm) / 2, z1 + .75, '?', GREY, 40); T(ax, (xm + x1) / 2, z1 - .7, '?', GREY, 40); T(ax, (x0 + xm) / 2, z2 + 1.1, '?', GREY, 40); T(ax, (xm + x1) / 2, z2 + 1.1, '?', GREY, 40)
    else:
        n = ('$V_d - V_o$', '$-V_o$', r'$\dfrac{V_d - V_o}{L}$', r'$\dfrac{-V_o}{L}$') if kind == 'buck' else ('$V_d$', '$V_d - V_o$', r'$\dfrac{V_d}{L}$', r'$\dfrac{V_d - V_o}{L}$')
        L(ax, (x0, z1 + up), (xm, z1 + up), (xm, z1 + dn), (x1, z1 + dn), c=BLUE, w=3.6); ax.fill_between([x0, xm], z1, z1 + up, color=BLUE, alpha=.2, lw=0); ax.fill_between([xm, x1], z1 + dn, z1, color=RED, alpha=.2, lw=0)
        T(ax, x0 + 1.4, z1 + up / 2, 'A', size=23); T(ax, x1 - 1.4, z1 + dn / 2, 'B', size=23); T(ax, (x0 + xm) / 2, z1 + up / 2, n[0], BLUE, 21); T(ax, (xm + x1) / 2, z1 + dn / 2, n[1], BLUE, 21); T(ax, (xm + x1) / 2, z1 + .5, 'A = B in steady state', size=19)
        m = 1.35; L(ax, (x0, z2 + m - r), (xm, z2 + m + r), (x1, z2 + m - r), c=RED, w=3.6); ax.plot([x0, x1], [z2 + m] * 2, color=INK, lw=1.6, ls=(0, (6, 4))); T(ax, x0 - .2, z2 + m, '$I_L$', RED, 21, 'right'); T(ax, x0 + 5.3, z2 + .62, 'slope ' + n[2], RED, 20); T(ax, x1 - 4.6, z2 + .62, 'slope ' + n[3], RED, 20)
    for a, b, s in ((x0, xm, '$t_{on} = D\\,T_s$'), (xm, x1, '$t_{off} = (1-D)\\,T_s$')): ar(ax, (a, .1), (b, .1), w=1.4, m=13, style='<|-|>'); ax.text((a + b) / 2, .1, s, ha='center', va='center', fontsize=19, bbox=dict(fc='white', ec='none', pad=2), zorder=6)
    return f
@fig('EE361/C4_buck_modes')
def buck_modes(): return modes('buck')
@fig('EE361/C4_boost_modes')
def boost_modes(): return modes('boost')
@fig('EE361/C4_boost_question')
def boost_question(): return modes('boost', True)

@fig('EE361/C4_buck_waveforms')
def buck_waveforms():
    """100 V to 40 V: switch, diode voltage, inductor voltage, inductor current; large output capacitor"""
    D, V, I, d = .4, 100, 10, 3.2; f, A = plt.subplots(4, 1, figsize=(9.6, 8.2), sharex=True, gridspec_kw=dict(hspace=.16, height_ratios=[.55, 1.15, 1.35, 1.15])); e = [0, D, D, 1, 1, 1 + D, 1 + D, 2]
    for a in A:
        a.spines[['top', 'right', 'bottom']].set_visible(False); a.tick_params(axis='x', length=0); a.set_xlim(0, 2.02)
        for q in (0, 1): a.axvspan(q, q + D, color=RED, alpha=.06, lw=0)
        for q in (D, 1, 1 + D): a.axvline(q, color=GREY, lw=1.1, ls=(0, (4, 4)), zorder=0)
    s, v, l, i = A; s.set_ylim(0, 1); s.set_yticks([]); s.spines['left'].set_visible(False)
    for q in (0, 1): s.text(q + D / 2, .45, 'ON', color=RED, ha='center', va='center', fontsize=20, fontweight='bold'); s.text(q + (1 + D) / 2, .45, 'OFF', color=GREEN, ha='center', va='center', fontsize=20, fontweight='bold')
    v.plot(e, [V, V, 0, 0, V, V, 0, 0], color=BLUE); v.fill_between([0, D], 0, V, color=BLUE, alpha=.15, lw=0); v.fill_between([1, 1 + D], 0, V, color=BLUE, alpha=.15, lw=0); v.plot([0, 2], [D * V] * 2, color=GREEN, ls=(0, (6, 4))); v.set_yticks([0, D * V, V], ['0', '$V_o$', '$V_d$'], fontsize=20); v.set_ylim(-4, 116); v.text(1.7, 76, 'diode voltage $v_D$', color=BLUE, ha='center', fontsize=19); v.text(1.7, 47, 'average', color=GREEN, ha='center', fontsize=19)
    u, w = V - D * V, -D * V; l.plot(e, [u, u, w, w, u, u, w, w], color=BLUE); l.axhline(0, color=INK, lw=1.4)
    for q in (0, 1): l.fill_between([q, q + D], 0, u, color=BLUE, alpha=.18, lw=0); l.fill_between([q + D, q + 1], w, 0, color=RED, alpha=.18, lw=0); l.text(q + D / 2, u / 2, 'A', ha='center', va='center'); l.text(q + (1 + D) / 2, w / 2, 'B', ha='center', va='center')
    l.set_yticks([w, 0, u], ['$-V_o$', '0', '$V_d - V_o$'], fontsize=20); l.set_ylim(-48, 72); l.text(1.7, 26, 'inductor voltage $v_L$', color=BLUE, ha='center', fontsize=19); l.text(.7, 26, 'A = B', ha='center', fontsize=19)
    i.plot([0, D, 1, 1 + D, 2], [I - d, I + d, I - d, I + d, I - d], color=RED, lw=3.2); i.plot([0, 2], [I, I], color=INK, lw=1.6, ls=(0, (6, 4))); i.set_yticks([0, I - d, I, I + d], ['0', '$I_{min}$', '$I_o$', '$I_{max}$'], fontsize=20); i.set_ylim(0, 14.5); i.spines['bottom'].set_visible(True); i.text(1.7, 2.6, 'inductor current $i_L$', color=RED, ha='center', va='center', fontsize=19); i.set_xticks([0, D, 1, 1 + D, 2], ['0', '$DT_s$', '$T_s$', '', '$2T_s$'], fontsize=20)
    return f

@fig('EE361/C4_three_phase_question')
def three_phase_question():
    """which area, over which width?"""
    f, a = plt.subplots(figsize=(13, 6.6)); a.spines[['top', 'right', 'left', 'bottom']].set_visible(False); a.set_xticks([]); a.set_yticks([]); d = np.linspace(-95, 215, 1500); v = np.max([np.cos(np.radians(d - k)) for k in range(-120, 300, 60)], axis=0)
    for k in range(-60, 240, 60): q = np.linspace(k - 90, k + 90, 200); m = (q > -95) & (q < 215); a.plot(q[m], np.cos(np.radians(q[m] - k)), color=OFF, lw=1.8)
    q = np.linspace(-30, 30, 200); a.fill_between(q, 0, np.cos(np.radians(q)), color=BLUE, alpha=.2, lw=0); a.plot(d, v, color=BLUE, lw=4); a.text(0, .42, 'one piece:\narea = ?', ha='center', va='center', fontsize=26, color=BLUE, bbox=dict(fc='#d2dbeb', ec='none', pad=2))
    for x in (-30, 30): a.plot([x, x], [-.13, np.cos(np.radians(30))], color=GREY, lw=1.5, ls=(0, (4, 4)))
    dim(a, -30, 30, -.1, 'width = ?', above=False); a.plot([-95, 215], [1, 1], color=GREY, lw=1.4, ls=(0, (6, 4))); a.text(-97, 1, r'$\sqrt{2}\,V_{l-l}$', ha='right', va='center', fontsize=24); a.text(-97, 0, '0', ha='right', va='center')
    ar(a, (-95, 0), (224, 0), w=1.6); ar(a, (-95, 0), (-95, 1.22), w=1.6); a.text(-97, 1.17, '$v_o$', color=BLUE, ha='right', va='center', fontsize=25); a.text(224, -.07, r'$\omega t$', ha='center', va='top', fontsize=22); a.text(122, .5, '6 equal pieces in one period of 20 ms', ha='center', va='center', bbox=dict(fc='white', ec='none', pad=3)); a.set_xlim(-120, 230); a.set_ylim(-.28, 1.25); return f

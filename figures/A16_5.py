from kit import *
from A16_h import *
from scipy.optimize import brentq
pi = np.pi; THIN = dict(lw=1.5, alpha=.75)

def gate(ax, x, y, h=.75, w=.35, name=None, dx=.45):
    u = np.linspace(0, w, 60); ax.plot(np.r_[x, x + u], np.r_[y, y + h * np.exp(-u / (w / 5)) * (1 - u / w)], color=RED, lw=2.2)
    if name: lab(ax, x + .12, y + .75 * h, name, RED, ha='left')
def br_(ax, x0, x1, y, txt, dy=0): span(ax, x0, x1, y, txt)

@fig('EE463/thyristor_R_output')
def r_out():
    a = .52; t = np.linspace(0, 8.4, 4000); s = t % (2 * pi); vs = np.sin(t); vd = np.where((s > a) & (s < pi), np.sin(s), 0)
    f, ax = bare(12, 5.4, (-.5, 9.2), (-2.6, 1.35)); ax.plot(t, vs, color=BLUE, **THIN); ax.plot(t, vd, color=BLUE, lw=3.4); ax.plot(t, .32 * vd, color=RED); tax(ax, 0, 8.75, 0); tax(ax, 0, 8.75, -2.4)
    for x in (a, a + 2 * pi): gate(ax, x, -2.4); guide(ax, x, -2.4, 0)
    lab(ax, a + .3, -1.75, '$i_G$', RED, ha='left'); lab(ax, 2.35, .92, '$v_d$', BLUE); lab(ax, 1.55, .45, '$i$', RED); lab(ax, 3.85, -.9, '$v_s$', BLUE); lab(ax, 4.75, .15, '$i,\\ v_d$')
    for x, n in ((0, '0'), (a, r'$\alpha$'), (pi, r'$\pi$'), (2 * pi, r'$2\pi$')): lab(ax, x - (.12 if n == r'$\pi$' else 0), -.2, n) if x else None
    return f

def rl_i(t, a, tf):
    """RL load fed by sin t from the firing angle a: R i, extinction angle"""
    ph = np.arctan(tf); g = lambda u: np.cos(ph) * (np.sin(u - ph) - np.sin(a - ph) * np.exp(-(u - a) / tf)); b = brentq(g, pi, pi + ph + .7)
    return g, b
@fig('EE463/thyristor_RL_output')
def rl_out():
    a = .5; g, b = rl_i(None, a, 1.35); t1 = brentq(lambda u: g(u) - np.sin(u), 1.6, 3.1); t = np.linspace(0, 8.4, 6000); s = np.where(t < 2 * pi, t, t - 2 * pi); on = (s > a) & (s < b); vr = np.where(on, g(s), 0); vd = np.where(on, np.sin(s), 0)
    f, ax = bare(12, 5.8, (-.5, 9.2), (-2.75, 1.45)); u = t[(t > a) & (t < t1)]; w = t[(t > t1) & (t < b)]; ax.fill_between(u, g(u), np.sin(u), color=GREEN, alpha=.25, lw=0); ax.fill_between(w, np.sin(w), g(w), color=RED, alpha=.18, lw=0)
    for x in np.linspace(a + .15, t1 - .2, 8): ax.annotate('', (x, np.sin(x)), (x, g(x)), arrowprops=dict(arrowstyle='-|>', color=GREEN, lw=1, mutation_scale=8, shrinkA=0, shrinkB=0))
    for x in np.linspace(t1 + .3, b - .12, 5): ax.annotate('', (x, np.sin(x)), (x, g(x)), arrowprops=dict(arrowstyle='-|>', color=RED, lw=1, mutation_scale=8, shrinkA=0, shrinkB=0))
    ax.plot(t, np.sin(t), color=BLUE, **THIN); ax.plot(t, vd, color=BLUE, lw=3.4); ax.plot(t, vr, color=PURPLE, lw=2.4); tax(ax, 0, 8.75, 0); tax(ax, 0, 8.75, -2.6); guide(ax, t1, 0, g(t1))
    for x in (a, a + 2 * pi): gate(ax, x, -2.6); guide(ax, x, -2.6, 0)
    lab(ax, a + .3, -1.95, '$i_G$', RED, ha='left'); note(ax, 'Area $A_1$', (1.4, .75), (2.0, 1.28)); note(ax, 'Area $A_2$', (3.15, .2), (4.1, .72)); lab(ax, 2.72, .72, '$v_d$', BLUE); lab(ax, 3.3, .56, '$v_R$', PURPLE); note(ax, '$v_L$', (1.05, .5), (1.65, .16), GREEN); lab(ax, b + .22, -.45, '$v_d$', BLUE); lab(ax, 5.75, -.75, '$v_s$', BLUE); lab(ax, 5.05, .16, '$v_R,\\ v_d$')
    for x, n in ((a, r'$\alpha$'), (t1, r'$\theta_1$'), (pi - .16, r'$\pi$'), (2 * pi + .02, r'$2\pi$')): lab(ax, x, -.2, n, bbox=dict(fc='white', ec='none', pad=.5, alpha=.8))
    ax.annotate(r'$\theta_2$', (b, 0), (b + .5, -.3), ha='center', va='center', arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.1)); return f

@fig('EE463/thyristor_DC_output')
def dc_out():
    E0 = .56; t1 = np.arcsin(E0); a = 1.0; t3 = pi - t1; i = lambda u: np.cos(a) - np.cos(u) - E0 * (u - a); b = brentq(i, t3, 2 * pi); t = np.linspace(0, 8.4, 6000); s = np.where(t < 2 * pi, t, t - 2 * pi); on = (s > a) & (s < b); vd = np.where(on, np.sin(s), E0); k = .46 / i(t3)
    f, ax = bare(11.5, 7.3, (-.5, 9.2), (-4.6, 1.5)); u = t[(t > a) & (t < t3)]; w = t[(t > t3) & (t < b)]; ax.fill_between(u, E0, np.sin(u), color=GREEN, alpha=.25, lw=0); ax.fill_between(w, np.sin(w), E0, color=RED, alpha=.18, lw=0); ax.plot(t, np.sin(t), color=BLUE, **THIN); ax.plot(t, vd, color=BLUE, lw=3.4); ax.plot([0, 8.4], [E0] * 2, color=GREY, lw=1.1); ax.plot(t, np.where(on, k * i(s), 0), color=RED); tax(ax, 0, 8.75, 0)
    y = -2.35; ax.plot(t, y + np.where(on, 0, np.sin(s) - E0), color=PURPLE); tax(ax, 0, 8.75, y); guide(ax, t1, y - .0, E0); guide(ax, a, y, E0); guide(ax, t3, 0, 1.0 * E0)
    note(ax, 'Area $A_1$', (1.5, .8), (2.2, 1.3)); note(ax, 'Area $A_2$', (3.35, .25), (4.1, 1.0)); lab(ax, 2.55, .78, '$v_d$', BLUE); lab(ax, 5.6, E0 + .17, '$v_d$', BLUE); lab(ax, 3.05, -.45, '$v_d$', BLUE); lab(ax, 1.85, .2, '$i$', RED); lab(ax, 5.4, .13, '$i$', RED); lab(ax, 5.95, -.65, '$v_s$', BLUE); lab(ax, 1.75, y + .3, r'$v_\mathrm{thy}$', PURPLE); ax.annotate('', (4.5, E0), (4.5, 0), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.4, shrinkA=0, shrinkB=0)); lab(ax, 4.6, E0 / 2, '$E_d$', BLUE, ha='left')
    for x, n in ((t1, r'$\theta_1$'), (a, r'$\theta_2$'), (t3, r'$\theta_3$'), (2 * pi + .05, r'$2\pi$')): lab(ax, x, -.2, n, bbox=dict(fc='white', ec='none', pad=.5))
    ax.annotate(r'$\theta_4$', (b, 0), (b + .5, -.3), ha='center', va='center', arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.1)); return f

@fig('EE463/thyristor_RL_freewheeling_output')
def fw_out():
    a = .72; tf = .9; g, _ = rl_i(None, a, tf); vp = g(pi); t = np.linspace(0, 2 * pi, 4000); vo = np.where((t > a) & (t < pi), np.sin(t), 0); vr = np.where(t < a, 0, np.where(t < pi, g(t), vp * np.exp(-(t - pi) / tf))); th = brentq(lambda u: g(u) - np.sin(u), 1.6, 3.1)
    f, ax = bare(9, 7.6, (-1.1, 7.7), (-7.1, 1.6)); y1, y2 = -2.3, -5.3; k = 1.35; ax.plot(t, np.sin(t), color=BLUE); tax(ax, 0, 6.9, 0); yaxis(ax, -1.1, 1.5, '$V_s$', BLUE); ax.plot([a, a], [0, np.sin(a)], color=INK, lw=1.4)
    ax.plot(t, y1 + .75 * np.where((t > a) & (t < pi), 0, np.sin(t)), color=PURPLE); tax(ax, 0, 6.9, y1); yaxis(ax, y1 - .85, y1 + .95, r'$V_\mathrm{thy}$', PURPLE)
    u = t[(t > a) & (t < th)]; w = t[t > th]; ax.fill_between(u, y2 + k * np.interp(u, t, vr), y2 + k * np.sin(u), color=GREEN, alpha=.28, lw=0); ax.fill_between(w, y2 + k * np.interp(w, t, vo), y2 + k * np.interp(w, t, vr), color=RED, alpha=.18, lw=0); ax.plot(t, y2 + k * vo, color=BLUE, lw=3); ax.plot(t, y2 + k * vr, color=INK, lw=2.2); ax.plot(t, y2 + .5 * k * vr, color=RED, lw=2); tax(ax, 0, 6.9, y2); yaxis(ax, y2, y2 + 1.9, '$V_o$', BLUE)
    for x in (a, pi): guide(ax, x, y2, 0)
    guide(ax, th, y2, y2 + k * np.sin(th)); lab(ax, pi + .15, .25, r'$\pi$'); lab(ax, 2 * pi, .25, r'$2\pi$'); lab(ax, a, y2 - .28, r'$\alpha$'); lab(ax, th, y2 - .3, r'$\theta_p$')
    note(ax, 'Area A', (1.05, y2 + .85), (-.55, y2 + 1.25), GREEN); note(ax, 'Area B', (3.6, y2 + .45), (5, y2 + 1.35), RED); lab(ax, 2.6, y2 + 1.05, '$V_R$', ha='left'); lab(ax, 1.75, y2 + .22, '$i$', RED); lab(ax, 4.9, y2 - .22, '$V_o=0$', BLUE); m = (pi + 2 * pi) / 2; q = y2 - .5; ax.plot([pi, pi, m, m, m, 2 * pi, 2 * pi], [q + .1, q, q, q - .12, q, q, q + .1], color=INK, lw=1.3); lab(ax, m, q - .75, '$D$ on: LR discharge,\npurely natural response'); return f

def halves(ax, t, lo=False): ax.plot(t, np.sin(t), color=BLUE, **THIN); ax.plot(t, -np.sin(t), color=BLUE, lw=1.1, alpha=.45)
@fig('EE463/single_phase_thyristor_0')
def a0():
    t = np.linspace(0, 7.45, 3000); f, ax = bare(11.5, 5, (-.6, 8.3), (-1.75, 1.35)); ax.plot(t, np.sin(t), color=BLUE, **THIN); ax.plot(t, abs(np.sin(t)), color=BLUE, lw=3.4); i = .45 * np.sign(np.sin(t)); i[0] = -.45; ax.plot(np.r_[-.2, 0, t[1:]], np.r_[-.45, -.45, i[1:]], color=RED); tax(ax, -.2, 7.8, 0)
    for x, y in ((2.35, .82), (3.95, .82)): ax.annotate('', (x, abs(np.sin(x))), (pi, 1.12), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.1, shrinkA=9, shrinkB=0))
    lab(ax, pi, 1.15, '$v_d$', BLUE); lab(ax, 1.75, .58, '$i_s$', RED); lab(ax, 4.75, -.31, '$i_s$', RED); lab(ax, 3.75, -.75, '$v_s$', BLUE); ax.annotate(r'$\omega t=0$', (0, 0), (.55, -.3), ha='center', va='center', arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.1))
    for x in (0, pi, 2 * pi): ax.plot([x, x], [-1.5, -.45 if x else -.45], color=INK, lw=1.1)
    span(ax, 0, pi, -1.35, '1, 2'); span(ax, pi, 2 * pi, -1.35, '3, 4'); return f
@fig('EE463/single_phase_thyristor_nonzero')
def anz():
    a = np.radians(42); t = np.linspace(-.13, 7.45, 5000); s = (t - a) % (2 * pi) < pi; vd = np.where(s, np.sin(t), -np.sin(t)); f, ax = bare(11.5, 8, (-.8, 8.3), (-5.3, 1.45)); ax.plot(t, np.sin(t), color=BLUE, **THIN); ax.plot(t, -np.sin(t), color=BLUE, lw=1.1, alpha=.4, ls=(0, (4, 3))); u = np.linspace(0, a, 100); ax.fill_between(u, -np.sin(u), np.sin(u), color=GREEN, alpha=.3, lw=0); ax.plot(t, vd, color=BLUE, lw=3.4); tax(ax, -.13, 7.8, 0)
    y = -2.9; ax.plot(t, y + np.sin(t), color=BLUE, **THIN); ax.plot(t, y + .42 * np.where(s, 1, -1), color=RED); tax(ax, -.13, 7.8, y); lab(ax, .53, .17, r'$A_\alpha$'); lab(ax, pi, 1.2, '$v_d$', BLUE)
    for x in (2.3, pi + a): ax.annotate('', (x, .74 if x < 3 else .55), (pi, 1.15), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.1, shrinkA=9, shrinkB=0))
    lab(ax, 5.6, -.45, '$v_s$', BLUE); lab(ax, 2.55, y + .8, '$v_s$', BLUE); lab(ax, pi + a + .2, y + .25, '$i_s$', RED); ax.annotate(r'$\omega t=0$', (0, 0), (-.2, .62), ha='center', va='center', arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.1)); lab(ax, pi - .15, -.2, r'$\pi$')
    for x0 in (0, pi): guide(ax, x0, y, 0); ax.annotate('', (x0 + a, -1.2), (x0, -1.2), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.2, shrinkA=0, shrinkB=0)); lab(ax, x0 + a / 2, -1.36, r'$\alpha$')
    for x in (a, pi + a, 2 * pi + a): guide(ax, x, -4.95, -np.sin(a))
    span(ax, a, pi + a, -4.7, '1, 2'); span(ax, pi + a, 2 * pi + a, -4.7, '3, 4'); ax.annotate('', (a, -4.7), (.3, -4.7), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.2, shrinkA=0, shrinkB=0)); lab(ax, .02, -4.7, '3, 4', bbox=dict(fc='white', ec='none', pad=2)); ax.annotate('', (a, y - .75), (0, y - .75), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.2, shrinkA=0, shrinkB=0)); lab(ax, a / 2, y - .93, r'$\alpha$'); return f

@fig('EE463/thyristor_operating_modes')
def modes():
    f, ax = bare(10.5, 5, (-14, 200), (-1.35, 1.45)); a = np.linspace(0, 180, 300); ax.fill_between(a, 0, np.cos(np.radians(a)), color=BLUE, alpha=.1, lw=0); ax.plot(a, np.cos(np.radians(a)), color=BLUE, lw=3); tax(ax, 0, 194, 0, r'$\alpha$'); yaxis(ax, -1.2, 1.35, r'$\dfrac{V_d}{V_{do}}$', BLUE)
    for y, n in ((1, '1.0'), (-1, r'$-1.0$')): ax.plot([-1.5, 1.5], [y, y], color=INK, lw=1.4); lab(ax, -3, y, n, ha='right')
    for x, n in ((90, '90°'), (180, '180°')): ax.plot([x, x], [0, .07], color=INK, lw=1.4); lab(ax, x + (6 if x < 100 else 0), .17, n)
    lab(ax, 5, -.13, '0°'); lab(ax, 32, .4, 'Rectifier mode'); lab(ax, 143, -.33, 'Inverter mode'); return f

@fig('EE463/thyristor_Is')
def is_():
    a = np.radians(42); t = np.linspace(-.2, 7.7, 4000); s = (t - a) % (2 * pi) < pi; f, ax = bare(12, 3.7, (-.6, 8.5), (-1.15, 1.2)); ax.plot(t, np.sin(t), color=BLUE); ax.plot(t, .43 * np.where(s, 1, -1), color=RED); ax.plot(t, .43 * 4 / pi * np.sin(t - a), color=RED, ls=(0, (6, 4)), lw=2); tax(ax, -.2, 8, 0)
    lab(ax, 2.55, .8, '$v_s$', BLUE); lab(ax, 1.55, .62, '$i_{s1}$', RED); lab(ax, 3.5, .58, '$i_s$', RED); x = a + pi / 2; ax.annotate('', (x, .43 * 4 / pi), (x, 0), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.4, shrinkA=0, shrinkB=0)); lab(ax, x - .1, .2, r'$\sqrt{2}\,I_{s1}$', RED, ha='right'); ax.plot([0, 0], [-.72, 0], color=INK, lw=1.1); ax.plot([a, a], [-.72, 0], color=INK, lw=1.1); ax.annotate('', (a, -.62), (0, -.62), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.2, shrinkA=0, shrinkB=0)); lab(ax, a / 2, -.85, r'$\phi_1=\alpha$'); return f

@fig('EE463/thyristor_power')
def power():
    f, ax = bare(9.5, 5.8, (-10, 210), (-1.1, 1.4)); a = np.linspace(0, 180, 300); r = np.radians(a); ax.plot(a, 0 * a + pi / (2 * np.sqrt(2)), color=INK, lw=3); ax.plot(a, 0 * a + 1, color=GREY, lw=3); ax.plot(a, np.cos(r), color=BLUE, lw=3); ax.plot(a, np.sin(r), color=RED, lw=3); tax(ax, -6, 204, 0, r'$\alpha$', zero=False)
    for x in (0, 45, 90, 135, 180): ax.plot([x, x], [0, .07], color=INK, lw=1.4); lab(ax, x - (9 if x == 90 else 0), -.13, f'{x}°' if x else '0')
    lab(ax, 128, 1.21, '$S$', fontsize=20); lab(ax, 163, .88, '$S_1$', GREY, fontsize=20); lab(ax, 76, .42, '$P$', BLUE, fontsize=20); lab(ax, 143, .78, '$Q_1$', RED, fontsize=20); return f

@fig('EE463/1ph_thyristor_resistive2')
def res2():
    a = np.radians(59); t = np.linspace(0, 2 * pi, 4000); s = t % pi; f, ax = bare(9.6, 5, (-.5, 7.2), (-.25, 1.3)); ax.plot(t, np.where(s < a, abs(np.sin(t)), np.nan), color=BLUE, ls=(0, (5, 4)), lw=1.8); ax.plot(t, np.where(s > a, abs(np.sin(t)), 0), color=BLUE, lw=3); tax(ax, 0, 6.8, 0, zero=False); yaxis(ax, 0, 1.25, '$v_o$', BLUE)
    for x, n in ((0, '0'), (a, r'$\alpha$'), (pi, r'$\pi$'), (pi + a, r'$\pi+\alpha$'), (2 * pi, r'$2\pi$')): lab(ax, x, -.1, n)
    return f
@fig('EE463/1ph_thyristor_rl2')
def rl2():
    a = np.radians(62); tf = 4; ph = np.arctan(tf); c = 2 * np.sin(ph - a) / (1 - np.exp(-pi / tf)); io = lambda u: np.sin(u - ph) + c * np.exp(-(u - a) / tf); t = np.linspace(0, 4 * pi, 9000); k = np.floor((t - a) / pi); u = t - k * pi; vo = np.sin(u); f, ax = bare(10.5, 7.6, (-.7, 13.6), (-1.35, 3.0)); ax.plot(t, 1.6 + .85 * io(u) / io(np.linspace(a, a + pi, 200)).max(), color=RED); tax(ax, 0, 13, 1.6); yaxis(ax, 1.6, 2.9, '$i_o$', RED); ax.plot(t, np.sin(t), color=BLUE, **THIN); ax.plot(t, -np.sin(t), color=BLUE, **THIN); ax.plot(t, vo, color=BLUE, lw=3.2); tax(ax, 0, 13, 0); yaxis(ax, -1.2, 1.3, '$v_o$', BLUE)
    for x, n in ((a, r'$\alpha$'), (pi - .15, r'$\pi$'), (pi + a + .25, r'$\pi+\alpha$')): lab(ax, x, 1.45, n)
    for x, n in ((pi, r'$\pi$'), (2 * pi, r'$2\pi$'), (3 * pi, r'$3\pi$')): lab(ax, x, -.15, n, bbox=dict(fc='white', ec='none', pad=1))
    return f
@fig('EE463/1ph_thyristor_rl3')
def rl3():
    a = np.radians(61); g, b = rl_i(None, a, .38); t = np.linspace(0, 2.33 * pi, 9000); k = np.floor((t - a) / pi); u = t - k * pi; on = u < b; f, ax = bare(10, 7.6, (-.6, 8.3), (-1.35, 3.0)); ax.plot(t, 1.7 + .9 * np.where(on, g(u), 0), color=RED); tax(ax, 0, 7.8, 1.7); yaxis(ax, 1.7, 2.9, '$i_o$', RED); ax.plot(t, np.sin(t), color=BLUE, **THIN); ax.plot(t, -np.sin(t), color=BLUE, **THIN); ax.plot(t, np.where(on, np.sin(u), 0), color=BLUE, lw=3.2); tax(ax, 0, 7.8, 0); yaxis(ax, -1.2, 1.35, '$v_o$', BLUE); ax.plot([-.06, .06], [1, 1], color=INK, lw=1.4); lab(ax, -.12, 1, '$V_m$', BLUE, ha='right')
    for x, n in ((a, r'$\alpha$'), (pi - .06, r'$\pi$'), (b + .1, r'$\beta$'), (pi + a, r'$\pi+\alpha$'), (2 * pi, r'$2\pi$')): lab(ax, x, 1.54, n)
    for x, n in ((pi + .02, r'$\pi$'), (2 * pi, r'$2\pi$')): lab(ax, x, -.15, n, bbox=dict(fc='white', ec='none', pad=1))
    return f

def comm(a, u, t):
    """constant I_d with L_s: v_d and i_s/I_d"""
    k = np.floor((t - a) / pi); x = t - k * pi; sg = np.where(k % 2 == 0, 1, -1); D = np.cos(a) - np.cos(a + u); return np.where(x < a + u, 0, np.sin(x)), sg * np.where(x < a + u, -1 + 2 * (np.cos(a) - np.cos(x)) / D, 1)
@fig('EE463/thyristor_commutation')
def commut():
    a, u = np.radians((40, 11)); t = np.linspace(-.22, 7.7, 9000); vd, i = comm(a, u, t); f, ax = bare(11.5, 6.8, (-.8, 8.5), (-5, 1.2)); y = -3.35; h = .41; w = np.linspace(0, 2 * pi, 4001); iw = comm(a, u, w)[1] * h; p = 2 * np.mean(iw * np.sin(w)); q = 2 * np.mean(iw * np.cos(w)); ax.plot(t, np.sin(t), color=BLUE); ax.plot(t, h * i, color=RED); ax.plot(t, p * np.sin(t) + q * np.cos(t), color=RED, ls=(0, (6, 4)), lw=2); f1 = -np.arctan2(q, p); tax(ax, -.22, 8, 0); lab(ax, 2.5, .8, '$v_s$', BLUE); lab(ax, 1.5, .62, '$i_{s1}$', RED); lab(ax, 3.5, .56, '$i_s$', RED)
    ax.plot([0, 0], [-.75, 0], color=INK, lw=1.1); ax.plot([f1, f1], [-.75, 0], color=INK, lw=1.1); ax.annotate('', (f1, -.63), (0, -.63), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.2, shrinkA=0, shrinkB=0)); lab(ax, f1 / 2 + .1, -.98, r'$\phi_1\approx\alpha+\dfrac{1}{2}u$')
    ax.plot(t, y + np.sin(t), color=BLUE, **THIN); ax.plot(t, y - np.sin(t), color=BLUE, lw=1.1, alpha=.4, ls=(0, (4, 3))); m = np.linspace(a, a + u, 50); ax.fill_between(m, y, y + np.sin(m), color=GREEN, alpha=.4, lw=0); ax.plot(t, y + vd, color=BLUE, lw=3.2); tax(ax, -.22, 8, y); lab(ax, 2.55, y + .85, '$v_d$', BLUE); lab(ax, 5.75, y - .72, '$v_s$', BLUE); note(ax, '$A_u$', (a + u / 2, y + .3), (.3, y + .55), GREEN)
    for x in (0, a, a + u): guide(ax, x, y - 1.2, y)
    z = y - 1.08; ax.annotate('', (a, z), (0, z), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.2, shrinkA=0, shrinkB=0)); lab(ax, a / 2, z - .22, r'$\alpha$'); ax.annotate('', (a + u, z), (a + u + .3, z), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.2, shrinkA=0, shrinkB=0)); lab(ax, a + u / 2, z - .22, '$u$'); return f

def motor(a, r, i0):
    """bridge with L_s = r (L_s + L_d), r_d = 0 and the emf E (times the peak voltage). Continuous current with the value i0 at the firing angle (i0 = 0: gap before the firing).
    Returns E, the function giving v_d, i_d, over one half period, and the extinction angle"""
    Ld = 1 - r
    def run(E0, n=4000):
        # commutation: v_d = 0, L_d di/dt = -E ; i_s goes from -i to i with L_s di_s/dt = v_s
        F = lambda x: (np.cos(a) - np.cos(x)) / r - (2 * i0 - E0 * (x - a) / Ld); u = brentq(F, a, a + 1.5) - a if i0 > 0 else 0; x = np.linspace(a, a + pi, n); iu = i0 - E0 * u / Ld if i0 > 0 else 0
        i = np.where(x < a + u, i0 - E0 * (x - a) / Ld, iu + np.cos(a + u) - np.cos(x) - E0 * (x - a - u)); return x, i, u
    return run
@fig('EE463/thyristor_continuous_conduction')
def ccm():
    a = np.radians(42); r = .18; run = motor(a, r, .13); E0 = brentq(lambda e: run(e)[1][-1] - .13, .2, .7); x, i, u = run(E0); vd = np.where(x < a + u, 0, E0 + (1 - r) * (np.sin(x) - E0)); f, ax = bare(13, 4.4, (-1, 8.6), (-1.3, 1.25)); t = np.linspace(-.52, 7.75, 9000); k = np.floor((t - a) / pi); q = t - k * pi; ax.plot(t, np.sin(t), color=BLUE, **THIN); ax.plot(t, -np.sin(t), color=BLUE, lw=1.1, alpha=.4, ls=(0, (4, 3))); ax.plot(t, np.interp(q, x, vd), color=BLUE, lw=3.2); s = .52 / i.max(); ax.plot(t, s * np.interp(q, x, i), color=RED); ax.plot([-.52, 7.75], [E0] * 2, color=GREY, ls=(0, (6, 4)), lw=1.8); tax(ax, -.52, 8.05, 0)
    lab(ax, 2.25, 1.0, '$v_s$', BLUE); lab(ax, 1.6, .7, '$v_d$', BLUE); lab(ax, 3.95, 1.02, '$v_d$', BLUE); lab(ax, 3.3, E0 + .12, '$E_d$', GREY); lab(ax, 1.75, .18, '$i_d$', RED); z = -.85
    for g in (0, a, a + u): guide(ax, g, z - .1, 0)
    ax.annotate('', (a, z), (0, z), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.2, shrinkA=0, shrinkB=0)); lab(ax, a / 2, z - .17, r'$\alpha$'); ax.annotate('', (a + u, z), (a + u + .35, z), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.2, shrinkA=0, shrinkB=0)); lab(ax, a + u / 2, z - .17, '$u$'); return f
@fig('EE463/thyristor_discontinuous_conduction')
def dcm():
    a = np.radians(47); r = .12; ex = np.radians(180 + 36); E0 = (np.cos(a) - np.cos(ex)) / (ex - a); x = np.linspace(a, a + pi, 4000); i = np.where(x < ex, np.cos(a) - np.cos(x) - E0 * (x - a), 0); vd = np.where(x < ex, E0 + (1 - r) * (np.sin(x) - E0), E0); f, ax = bare(13, 4.6, (-1, 8.6), (-1.45, 1.25)); t = np.linspace(-.52, 7.75, 9000); k = np.floor((t - a) / pi); q = t - k * pi; ax.plot(t, np.sin(t), color=BLUE, **THIN); ax.plot(t, -np.sin(t), color=BLUE, lw=1.1, alpha=.4, ls=(0, (4, 3))); ax.plot([-.52, 7.75], [E0] * 2, color=GREY, ls=(0, (6, 4)), lw=1.8); ax.plot(t, np.interp(q, x, vd), color=BLUE, lw=3.2); ax.plot(t, .33 / i.max() * np.interp(q, x, i), color=RED); tax(ax, -.52, 8.05, 0)
    lab(ax, 2.35, .97, '$v_s$', BLUE); lab(ax, 1.75, .74, '$v_d$', BLUE); lab(ax, 4.2, 1.02, '$v_d$', BLUE); lab(ax, 3.3, E0 + .12, '$E_d$', GREY); lab(ax, 1.65, .27, '$i_d$', RED); b = ex - pi
    guide(ax, 0, -1.25, 0); guide(ax, b, -.95, 0); guide(ax, a, -1.25, 0); ax.annotate('', (a, -1.17), (0, -1.17), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.2, shrinkA=0, shrinkB=0)); lab(ax, a / 2, -1.35, r'$\alpha$'); ax.annotate('', (b, -.85), (b - .3, -.85), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.2, shrinkA=0, shrinkB=0)); ax.annotate('', (a, -.85), (a + .35, -.85), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.2, shrinkA=0, shrinkB=0)); lab(ax, a + .42, -.93, 'Period of\ndiscontinuity', ha='left', bbox=dict(fc='white', ec='none', pad=1)); return f

@fig('EE463/thyristor_discontinuous_conduction2')
def dcm2():
    from scipy.interpolate import PchipInterpolator as Pch
    f, ax = plot(8, 6.4, '$I_d$', '$V_d$'); C = (('0', [0, 2, 5, 10, 15, 20, 40, 80], [340, 300, 274, 248, 229, 212, 203, 189], '-'), ('30', [5, 10, 15, 20, 28, 50, 80], [274, 247, 228, 211, 187, 178, 167], (0, (6, 3))), ('45', [10, 15, 20, 25, 35, 60, 80], [246, 226, 206, 189, 163, 141, 134], (0, (3, 2))), ('60', [10, 15, 24, 30, 37, 46, 55, 64], [240, 215, 175, 157, 134, 105, 100, 97], (0, (1.2, 1.6))))
    for n, x, y, ls in C: q = np.linspace(x[0], x[-1], 300); ax.plot(q, Pch(x, y)(q), color=BLUE, ls=ls, lw=2.8); ax.annotate(rf'$\alpha={n}^\circ$', (x[-1], y[-1]), (7, 0), textcoords='offset points', va='center')
    ax.set_xlim(0, 92); ax.set_ylim(0, 370); ax.set_xticks(range(0, 81, 10)); ax.set_yticks(range(0, 351, 50)); return f

@fig('EE463/thyristor_inverter_mode')
def inv():
    a, u = np.radians((134, 25)); t = np.linspace(-.13, 7.3, 9000); vd, i = comm(a, u, t); f, ax = bare(11.5, 6.2, (-.5, 8), (-3.1, 1.2)); ax.plot(t, np.sin(t), color=BLUE, **THIN); ax.plot(t, .19 * i, color=RED); ax.plot(t, vd, color=BLUE, lw=3.2); tax(ax, -.13, 7.55, 0); lab(ax, 2.35, .9, '$v_s$', BLUE); lab(ax, 4.1, .34, '$i_s$', RED); lab(ax, 2.85, -.93, '$v_d$', BLUE)
    for x, y in ((a, -.55), (3.62, -.46)): ax.annotate('', (x, y), (2.85, -.93), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.1, shrinkA=10, shrinkB=0))
    K = dict(color=INK, lw=1.1); ax.plot([0, 0], [-1.5, 0], **K); ax.plot([pi, pi], [-1.5, 0], **K); ax.plot([a, a], [-1.5, -.7], **K); ax.plot([a + pi] * 2, [-1.5, -.7], **K); ax.plot([a + u] * 2, [-.55, 0], **K); ax.plot([a + pi + u] * 2, [-.4, 0], **K); span(ax, 0, a + u, -.46, '3, 4'); span(ax, a, a + u + pi, -.28, '1, 2'); ax.annotate('', (a + pi, -.46), (7.3, -.46), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.2, shrinkA=0, shrinkB=0)); lab(ax, 6.35, -.46, '3, 4', bbox=dict(fc='white', ec='none', pad=2.5)); span(ax, 0, a, -1.35, r'$\alpha_{1,2}$'); span(ax, pi, pi + a, -1.35, r'$\alpha_{3,4}$')
    for x, n in ((a, '$(i_G)_{1,2}$'), (a + pi, '$(i_G)_{3,4}$')): tax(ax, x - .5, x + 1.35, -2.75); gate(ax, x, -2.75, .7, name=n); guide(ax, x, -2.75, -1.5)
    return f
@fig('EE463/thyristor_inverter_device_voltage')
def invdev():
    a, u = np.radians((130, 25)); t = np.linspace(-2.95, 4.55, 9000); vd, i = comm(a, u, t); x = t % (2 * pi); on1 = (x > a + u) & (x < a + pi); v3 = np.where(on1, -np.sin(t), 0); f, ax = bare(12.5, 5.4, (-3.4, 5.4), (-2.6, 1.3)); ax.plot(t, np.sin(t), color=BLUE, **THIN); ax.plot(t, .15 * i, color=RED, lw=2); ax.plot(t, v3, color=PURPLE, lw=3.4); tax(ax, -2.95, 4.85, 0); f3 = a - pi
    lab(ax, 2.0, 1.06, '$v_s$', BLUE); lab(ax, -2.3, .27, '$i_s$', RED); lab(ax, f3 + .1, .55, r'$(v_\mathrm{thy})_3$', PURPLE, ha='left'); K = dict(color=INK, lw=1.1); z = -.6
    for q in (0, a, a + u, pi): ax.plot([q, q], [z - .12, 0], **K)
    span(ax, 0, a, z, r'$\alpha_{1,2}$'); span(ax, a, a + u, z, '$u$'); span(ax, a + u, pi, z, r'$\gamma$')
    for q, n in ((f3, '$(i_G)_{3,4}$'), (a, '$(i_G)_{1,2}$')): tax(ax, q - .55, q + 1.5, -2.2); gate(ax, q, -2.2, .7, name=n); guide(ax, q, -2.2, 0)
    return f

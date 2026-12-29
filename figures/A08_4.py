"""EE462/04 choppers"""
from kit import *
from A08_h import *

@fig('EE462/motor_drive_control')
def motor_drive_control():
    f, ax = canvas(13, 6.6, (0, 17.2), (0, 8.6)); y = 4; g = dict(fontsize=15)
    ax.add_patch(FancyBboxPatch((6.2, 1.1), 9, 5.2, boxstyle='round,pad=0,rounding_size=.4', fc=SOFT, ec='none', zorder=0)); tri = lambda x: ax.add_patch(Polygon([(x, y - .55), (x, y + .55), (x + 1.15, y)], fc='white', ec=INK, lw=2, zorder=3))
    wire(ax, (0, y), (1.55, y), head=True); wire(ax, (2.05, y), (3.0, y), head=True); wire(ax, (4.15, y), (6.55, y), head=True); wire(ax, (7.05, y), (7.9, y), head=True); wire(ax, (9.05, y), (9.95, y), head=True); tri(3.0); tri(7.9)
    for x in (1.8, 6.8): ax.add_patch(Circle((x, y), .25, fc='white', ec=INK, lw=2, zorder=4)); ax.text(x - .32, y - .55, '\u2212', ha='center', va='center')
    ax.text(3.4, 5.1, 'Speed\ncontroller', ha='center', va='center', **g); ax.text(8.3, 5.1, 'Current\ncontroller', ha='center', va='center', **g); note(ax, 'Speed\nerror', (2.4, y - .05), (2.9, 2.7), **g); note(ax, 'Current\nerror', (7.35, y - .05), (7.95, 2.7), **g)
    ax.add_patch(Rectangle((9.95, 2.5), 1.8, 3.1, fc='white', ec=INK, lw=2.2, zorder=3)); wire(ax, (10.85, 3.1), (10.85, 5.0)); ax.lines[-1].set_zorder(4); ax.add_patch(Polygon([(10.45, 3.7), (11.25, 3.7), (10.85, 4.35)], fc=INK, zorder=5)); ax.plot([10.45, 11.25], [4.37, 4.37], color=INK, lw=2.2, zorder=5); ax.plot([10.95, 11.35], [4.37, 4.7], color=INK, lw=2, zorder=5)
    wire(ax, (11.75, 5.2), (14, 5.2), (14, 4.85)); wire(ax, (11.75, 2.9), (14, 2.9), (14, 3.15)); [ax.add_patch(Rectangle((13.85, q), .3, .2, fc=INK, zorder=5)) for q in (4.68, 3.12)]; ax.add_patch(Circle((14, y), .72, fc='white', ec=INK, lw=2.2, zorder=4)); ax.text(14, y, 'M', ha='center', va='center', fontsize=21, zorder=5)
    for k in (-.06, .06): wire(ax, (14.7, y + k), (15.8, y + k), lw=1.4)
    ax.add_patch(Circle((16.2, y), .42, fc=SOFT, ec=INK, lw=1.8, zorder=4)); ax.text(16.2, y, 'TG', ha='center', va='center', fontsize=15, zorder=5); wire(ax, (16.2, 4.42), (16.2, 5.2), (15.6, 5.2), (15.6, 4.9), lw=1.6); [wire(ax, (15.6 - w, 4.9 - k), (15.6 + w, 4.9 - k), lw=1.6) for w, k in ((.22, 0), (.14, .1), (.06, .2))]
    ax.add_patch(Rectangle((12.6, 2.7), .4, .4, fc=LIGHT, ec=INK, lw=1.8, zorder=5)); wire(ax, (12.8, 2.7), (12.8, 1.75), (6.8, 1.75), (6.8, 3.75), color=RED, head=True); ax.text(10, 1.45, 'Current feedback', color=RED, ha='center', va='center', **g); wire(ax, (16.2, 3.58), (16.2, .5), (1.8, .5), (1.8, 3.75), color=BLUE, head=True); ax.text(3.8, .78, 'Speed feedback', color=BLUE, ha='center', va='center', **g)
    for x, w, h, s, c in ((.75, 1.5, 7.4, 'Speed\nreference', BLUE), (5.3, 2.2, 7.0, 'Current\nreference, $I_{ref}$', RED)): box(ax, x - w / 2, h - .5, w, 1.1, s, c, fontsize=15, lw=1.5); wire(ax, (x, h - .5), (x, y + .08), color=c, lw=2.2, head=True)
    return f

@fig('EE462/motor_drive_control2')
def motor_drive_control2():
    f, ax = canvas(10, 8.2, (-.4, 11), (-.2, 9.2)); y = 2.2; ax.add_patch(FancyBboxPatch((2.4, 4.1), 7.2, 4.8, boxstyle='round,pad=0,rounding_size=.4', fc='#f4f5f7', ec=GREY, lw=1.5)); ax.add_patch(Polygon([(6.3, 4.13), (7.3, 4.13), (6.75, 2.75)], fc='#f4f5f7', ec=GREY, lw=1.5, zorder=1)); ax.plot([6.33, 7.27], [4.12, 4.12], color='#f4f5f7', lw=4, zorder=2)
    cx, cy = 6, 6.3; wire(ax, (3, cy), (9.2, cy), lw=1.6, head=True); wire(ax, (cx, 4.5), (cx, 8.2), lw=1.6, head=True); ax.text(cx, 8.5, 'Current reference', color=RED, ha='center', va='center'); ax.text(8.3, cy - .3, 'Speed error', ha='center', va='center', color=BLUE)
    x = np.linspace(-2.6, 2.6, 400); v = 1.35 * np.clip(x / .3, -1, 1); m = np.abs(x) < 2.0; ax.plot(cx + x[m], cy + v[m], color=RED, lw=3); [ax.plot(cx + s * np.array([2.0, 2.6]), [cy + s * 1.35] * 2, color=RED, lw=3, ls=(0, (1, 2))) for s in (1, -1)]; ax.text(cx - .15, cy + 1.35, '$I_{max}$', ha='right', va='center'); ax.text(cx + .15, cy - 1.35, '$-I_{max}$', ha='left', va='center')
    wire(ax, (.9, y), (2.55, y), head=True); ax.add_patch(Circle((2.8, y), .25, fc='white', ec=INK, lw=2, zorder=4)); wire(ax, (3.05, y), (5.6, y), head=True); ax.add_patch(Polygon([(5.6, y - 1.1), (5.6, y + 1.1), (8, y)], fc='white', ec=INK, lw=2.2, zorder=3)); ax.text(6.35, y, 'Speed\ncontroller', ha='center', va='center', zorder=4, fontsize=15); wire(ax, (8, y), (9.2, y), head=True); wire(ax, (8.4, .3), (2.8, .3), (2.8, y - .25), color=BLUE, head=True)
    ax.text(.8, y, 'Speed\nreference', ha='right', va='center'); ax.text(4.2, y + .5, 'Speed\nerror', ha='center', va='center'); ax.text(9.3, y, 'Current\nreference', va='center', color=RED); ax.text(5.6, .62, 'Speed feedback', color=BLUE, ha='center', va='center'); ax.text(3.15, y - .5, '\u2212', ha='center', va='center'); return f

@fig('EE462/simple_pwm')
def simple_pwm():
    d = circuit(); T, B = 4, 0; ring(d, 0, 2, .7); d.add(elm.Arrow().at((0, 1.55)).to((0, 2.5))); L(d, (0, 2.7), (0, T), (2.3, T)); L(d, (0, 1.3), (0, B), (5.2, B), (5.2, 1.2)); txt(d, (.95, 2), '12 V', ha='left'); dot(d, (2.37, T), (3.3, T), open=True); L(d, (2.2, T + .4), (3.45, T + .4), lw=3.6); L(d, (2.82, T + .4), (2.82, T + 1)); L(d, (3.37, T), (5.2, T), (5.2, 2.8)); rect(d, 4.95, 1.2, 5.45, 2.8, fill=LIGHT); txt(d, (5.7, 2), '2 Ω', ha='left')
    d.add(elm.Arrow().at((3.3, T + 1.1)).to((3.3, T + 1.9)).color(BLUE)); d.add(elm.Arrow().at((2.35, T + 1.9)).to((2.35, T + 1.1)).color(BLUE)); txt(d, (3.55, T + 1.6), 'Off', BLUE, ha='left'); txt(d, (2.1, T + 1.6), 'On', BLUE, ha='right')
    x0, H, P = 9, 3.4, 2.5; D = .667; arrow(d, (x0, 0), (x0 + 7, 0)); arrow(d, (x0, 0), (x0, H + 1)); q = []
    for k in range(3): a = .5 + k * P; q += [(a, 0), (a, H), (a + D * P, H), (a + D * P, 0)] if k < 2 else [(a, 0), (a, H), (a + .9, H)]
    curve(d, x0, 0, [0] + [p[0] for p in q], [0] + [p[1] for p in q], BLUE, 2.8); L(d, (x0, D * H), (x0 + 6.6, D * H), color=RED, ls='--'); txt(d, (x0 - .2, H), '12', ha='right'); L(d, (x0 - .1, H), (x0 + .1, H)); txt(d, (x0 - .2, 0), '0', ha='right'); txt(d, (x0 - .2, H + .9), 'Volts', ha='right'); txt(d, (x0 + 6.4, -.7), 'Time'); txt(d, (x0 + 4.1, H + .95), 'Average', RED); d.add(elm.Line().at((x0 + 3.5, H + .7)).to((x0 + 2.55, D * H + .06)).color(RED).linewidth(1.2)); return d

@fig('EE462/one_quadrant_dc_drive')
def one_quadrant():
    d = circuit(); dot(d, (0, 4), (0, 0), open=True); L(d, (.07, 4), (2, 4)); L(d, (2, 4), (3.0, 4.55)); L(d, (3.1, 4), (8.6, 4)); L(d, (.07, 0), (8.6, 0)); dio(d, (5, 0), (5, 4)); dot(d, (5, 4), (5, 0)); txt(d, (0, 2), 'DC supply'); a, b = motor(d, 8.6, 2); L(d, (8.6, 4), a); L(d, b, (8.6, 0)); pm(d, (6, 3.4), (6, .6), '$v_a$'); arr(d, (6.5, 4.4), (7.9, 4.4), '$i_a$'); return d

@fig('EE462/one_quadrant_continuous')
def one_quadrant_continuous():
    tau, T, D, E = 1.35, 1, .66, .38; q1, q2 = np.exp(-D * T / tau), np.exp(-(1 - D) * T / tau); M = np.linalg.solve([[q1, -1], [-1, q2]], [-(1 - E) * (1 - q1), E * (1 - q2)]); I1, I2 = M
    t = np.linspace(0, 2.6, 4001); p = t % T; on = p < D; i = np.where(on, I1 * np.exp(-p / tau) + (1 - E) * (1 - np.exp(-p / tau)), I2 * np.exp(-(p - D) / tau) - E * (1 - np.exp(-(p - D) / tau))); f, axs = waves(4, 9, 2.0, ratios=[1.35, 1.2, 1.2, 1.2]); m = .1
    s = 2.2; z = (i - I1) * s + .45; a1, a2 = .45, (I2 - I1) * s + .45
    axs[0].plot(t, on * 1., color=BLUE); axs[1].plot(t, z, color=RED); axs[2].plot(t, np.where(on, z, 0), color=RED); axs[3].plot(t, np.where(on, 0, z), color=RED)
    axis(axs[0], '', '', x=(0, 2.6), y=(-.75, 1)); nm(axs[0], '$v_a$', .5, BLUE)
    for a, n in zip(axs[1:], ('$i_a$', '$i_S$', '$i_D$')): axis(a, '', '', x=(0, 2.6), y=(0, a2)); nm(a, n, a2 / 2, RED); ymark(a, a1, '$I_1$', x1=2.6); ymark(a, a2, '$I_2$', x1=2.6); ymark(a, 0, '0')
    a = axs[0]; ymark(a, 1, '$V_s$'); ymark(a, 0, '0'); a.text(D / 2, 1.06, 'A', ha='center', va='bottom'); a.text((1 + D) / 2, 1.06, 'B', ha='center', va='bottom'); dim(a, 0, D, -.33, '$t_1$'); dim(a, D, 1, -.33, '$t_2$'); dim(a, 0, 1, -.78, '$T$')
    for k, a in enumerate(axs):
        for x in (D, 1): a.plot([x, x], [-.8 if k == 0 else 0, a.get_ylim()[1]], color=GREY, lw=1.2, ls=(0, (4, 3)), zorder=0)
    axs[3].annotate('$t$', (2.72, 0), (0, -5), textcoords='offset points', va='top'); return f

def dash_switch(d, x, y0, y1, name, side=-1):
    m = (y0 + y1) / 2; L(d, (x, y0), (x, m - .45)); L(d, (x, m + .45), (x, y1)); L(d, (x, m - .45), (x + .42, m + .4)); rect(d, x - .5, m - .8, x + .65, m + .8, ls='--', lw=1.4); txt(d, (x - .65, m) if side < 0 else (x + .8, m), name, ha='right' if side < 0 else 'left')
def vs(d, x, T): dot(d, (x, T), (x, 0), open=True); pm(d, (x, T - .5), (x, .5), '$V_s$')
@fig('EE462/A08_chopper_q1')
def chopper_q1():
    d = circuit(); T = 4.4; vs(d, 0, T); L(d, (.07, T), (1.7, T)); L(d, (1.7, T), (2.6, T + .45)); L(d, (2.7, T), (7.6, T), (7.6, 3.1)); rect(d, 1.3, T - .55, 3.1, T + .75, ls='--', lw=1.4); txt(d, (2.2, T + 1.1), 'Chopper'); arr(d, (3.4, T + .35), (4.5, T + .35), '$I$'); arr(d, (6.2, T + .35), (7.3, T + .35), '$i_o$'); dio(d, (5, 0), (5, T), 'FD', -1); dot(d, (5, T), (5, 0)); L(d, (.07, 0), (7.6, 0), (7.6, 1.3)); rect(d, 7.3, 1.3, 7.9, 3.1); txt(d, (8.1, 2.2), 'Load', ha='left'); pm(d, (6.3, T - .6), (6.3, .6), '$V_o$'); quadrant(d, 12.2, 2.1, cells=(1,), texts=((1.7, 1.2, 'Chopper, FD', INK),)); return d
@fig('EE462/A08_chopper_q2')
def chopper_q2():
    d = circuit(); T = 4.4; vs(d, 0, T); L(d, (.07, T), (1, T)); two(d, elm.Diode(), (2.8, T), (1, T)); txt(d, (1.9, T + .65), '$D_2$'); L(d, (2.8, T), (7.6, T)); arr(d, (4.2, T + .35), (3.1, T + .35), '$I$'); arr(d, (6.0, T + .35), (7.1, T + .35), '$i_o$'); dash_switch(d, 4.9, 0, T, 'Chopper'); dot(d, (4.9, T), (4.9, 0)); L(d, (.07, 0), (7.6, 0)); pm(d, (6.5, T - .6), (6.5, .6), '$V_o$'); ind(d, (7.6, 2.2), (7.6, T)); txt(d, (8.05, 3.3), '$L$', ha='left'); two(d, elm.BatteryCell(), (7.6, 0), (7.6, 2.2)); txt(d, (8.1, 1.1), '$E$', ha='left'); txt(d, (7.95, 1.65), '+', BLUE, fs=14); quadrant(d, 12.2, 2.1, cells=(2,), texts=((-1.7, 1.2, 'Chopper, $D_2$', INK),)); return d
@fig('EE462/A08_chopper_two')
def chopper_two():
    d = circuit(); T = 6; vs(d, 0, T); L(d, (.07, T), (5, T)); L(d, (.07, 0), (9.6, 0)); dash_switch(d, 2.9, 3, T, 'CH1'); dash_switch(d, 2.9, 0, 3, 'CH2'); arr(d, (.6, T + .35), (1.8, T + .35), '$I$'); dio(d, (5, 3), (5, T), '$D_2$', 1); dio(d, (5, 0), (5, 3), 'FD', -1); L(d, (2.9, 3), (7, 3)); dot(d, (2.9, 3), (5, 3), (2.9, T), (2.9, 0), (5, 0)); ind(d, (7, 3), (9, 3)); L(d, (9, 3), (9.6, 3), (9.6, 2.4)); txt(d, (8, 3.7), '$L$'); arr(d, (9.95, 2.95), (9.95, 1.95), '$i_o$', off=(.4, 0)); two(d, elm.BatteryCell(), (9.6, 0), (9.6, 2.4)); txt(d, (10.1, 1.0), '$E$', ha='left'); txt(d, (9.25, 1.6), '+', BLUE, fs=14); pm(d, (6.5, 2.5), (6.5, .5), '$V_o$'); quadrant(d, 14.6, 3, cells=(1, 2), texts=((1.4, 1.2, 'CH1, FD', INK), (-1.4, 1.2, 'CH2, $D_2$', INK))); return d

def dc_side(d, T, x1=1.9):
    two(d, elm.Battery(), (0, 0), (0, T)); txt(d, (-.55, T / 2), '$V_s$', BLUE, ha='right'); txt(d, (-.4, T / 2 + .75), '+', BLUE); txt(d, (-.4, T / 2 - .75), '\u2212', BLUE); cap(d, (x1, T), (x1, 0)); txt(d, (x1 - .45, T / 2), '$C_f$', ha='right'); txt(d, (x1 + .4, T / 2 + .55), '+', BLUE); dot(d, (x1, T), (x1, 0)); L(d, (0, T), (x1, T)); L(d, (0, 0), (x1, 0))
def emf(d, a, b):
    m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2); r = .5; u = np.array((b[0] - a[0], b[1] - a[1])); u = u / np.hypot(*u); L(d, a, (m[0] - r * u[0], m[1] - r * u[1])); L(d, (m[0] + r * u[0], m[1] + r * u[1]), b); ring(d, *m, r); return m
@fig('EE462/two_quadrant')
def two_quadrant():
    d = circuit(); T = 7; dc_side(d, T); L(d, (1.9, T), (5, T)); L(d, (1.9, 0), (11, 0)); bjt(d, (5, 5.3), 3.4, '$T_1$', '$D_1$'); bjt(d, (5, 1.7), 3.4, '$T_4$', '$D_4$'); L(d, (5, 3.6), (5, 3.4)); dot(d, (5, 3.5), (5, 0)); L(d, (5, 3.5), (8, 3.5)); zig(d, (8, 3.5), (9.4, 3.5)); ind(d, (9.4, 3.5), (10.9, 3.5)); L(d, (10.9, 3.5), (11, 3.5), (11, 2.6)); txt(d, (8.7, 4.1), '$R_a$'); txt(d, (10.15, 4.15), '$L_a$')
    emf(d, (11, 2.6), (11, 0)); txt(d, (11, 1.52), '+', BLUE, fs=14); txt(d, (11, 1.1), '\u2212', BLUE, fs=14); txt(d, (11.7, 1.3), '$E$', ha='left'); arr(d, (11.35, 3.4), (11.35, 2.4), '$i_a$', off=(.4, 0)); pm(d, (7.7, 3.0), (7.7, .5), '$V_o$'); quadrant(d, 15.4, 5.0, 2.1, (1, 2), ((1.3, 1.25, '$T_1$, $D_4$', RED), (-1.3, 1.25, '$T_4$, $D_1$', RED), (.37, .36, 'I', INK), (-.37, .36, 'II', INK)), ('$I_a$', '$V_o$')); return d
@fig('EE462/alternative_two_quadrant')
def alt_two():
    d = circuit(); T = 6.6; dc_side(d, T); L(d, (1.9, T), (10.6, T)); L(d, (1.9, 0), (10.6, 0)); y = 3.3; bjt(d, (4.8, 4.95), 3.3, '$T_1$', diode=False); dio(d, (4.8, 0), (4.8, y), '$D_4$', 1); dio(d, (10.6, y), (10.6, T), '$D_3$', 1); bjt(d, (10.6, 1.65), 3.3, '$T_2$', diode=False); dot(d, (4.8, y), (10.6, y), (4.8, T), (4.8, 0)); L(d, (4.8, y), (5.7, y)); zig(d, (5.7, y), (7.1, y)); ind(d, (7.1, y), (8.5, y)); emf(d, (8.5, y), (10.6, y)); txt(d, (9.55, y), '$E$', fs=16); txt(d, (8.85, y + .4), '+', BLUE); txt(d, (10.25, y + .4), '\u2212', BLUE); txt(d, (6.4, y + .6), '$R_a$'); txt(d, (7.8, y + .65), '$L_a$'); arr(d, (4.95, y + .4), (5.65, y + .4), '$i_a$'); pm(d, (5.4, 2.4), (8.7, 2.4), '$V_o$')
    quadrant(d, 14.8, y, 3.1, (1, 4), ((1.7, 2.7, '$(T_1, T_2)$', RED), (1.7, 2.0, '$(T_1, D_3)$', RED), (1.7, 1.3, '$(T_2, D_4)$', RED), (.37, .37, 'I', INK), (.37, -.37, 'IV', INK), (1.7, -1.3, '$(D_3, D_4)$', RED), (1.7, -2.0, '$(T_1, D_3)$', RED), (1.7, -2.7, '$(T_2, D_4)$', RED)), ('$I_a$', '$V_o$')); return d
@fig('EE462/four_quadrant')
def four_quadrant():
    d = circuit(); T = 7; dc_side(d, T); X = (5, 13); L(d, (1.9, T), (X[1], T)); L(d, (1.9, 0), (X[1], 0)); arr(d, (2.3, T + .35), (3.5, T + .35), '$i_s$')
    for x, a, b in ((X[0], 1, 4), (X[1], 3, 2)): bjt(d, (x, 5.3), 3.4, f'$T_{a}$', f'$D_{a}$'); bjt(d, (x, 1.7), 3.4, f'$T_{b}$', f'$D_{b}$'); L(d, (x, 3.6), (x, 3.4)); dot(d, (x, 3.5)); dot(d, (x, T), (x, 0)) if x == X[0] else None
    y = 3.5; L(d, (5, y), (6, y)); zig(d, (6, y), (7.4, y)); ind(d, (7.4, y), (8.8, y)); emf(d, (8.8, y), (13, y)); txt(d, (10.9, y), '$E$', fs=16); txt(d, (10.15, y + .35), '+', BLUE); txt(d, (11.65, y + .35), '\u2212', BLUE); txt(d, (6.7, y + .6), '$R_a$'); txt(d, (8.1, y + .6), '$L_a$'); arr(d, (5.1, y + .35), (5.85, y + .35), '$i_a$'); pm(d, (5.4, 2.9), (12.4, 2.9)); txt(d, (8.9, 2.6), '$V_o$', BLUE)
    z = np.linspace(0, 1, 60); curve(d, 6.0, y + 1.0, 5.5 * z, .28 * (np.clip(z / .06, 0, 1) ** .5 * np.clip((1 - z) / .06, 0, 1) ** .5 + np.exp(-((z - .5) / .025) ** 2)), RED, 1.8); txt(d, (8.75, y + 1.65), 'Armature circuit', RED); return d

@fig('EE462/chopper_input')
def chopper_input():
    d = circuit(); T, B = 5, 0
    for a, b, n in ((.6, 5.6, 'Rectifier'), (5.8, 9.9, 'DC link\nfilter'), (10.1, 12.8, 'Braking\ncircuit'), (13, 16.2, '')): rect(d, a, -.6, b, 5.7, GREY, lw=1.6); txt(d, ((a + b) / 2, -1.4), n) if n else None
    for k, (x, y, n, m) in enumerate(((1.9, 3.3, 1, 4), (3.4, 2.5, 3, 6), (4.9, 1.7, 5, 2))): L(d, (-.4, y), (x, y), color=PHASE[k]); dot(d, (x, y)); dio(d, (x, B), (x, 1.7)); L(d, (x, 1.7), (x, 3.3)); dio(d, (x, 3.3), (x, T)); txt(d, (x - .28, 4.65), f'$D_{n}$', ha='right', fs=15); txt(d, (x - .28, .35), f'$D_{m}$', ha='right', fs=15)
    txt(d, (-.6, 2.5), 'Three-phase\nac supply', ha='right'); L(d, (1.9, T), (6.1, T)); ind(d, (6.1, T), (7.7, T)); txt(d, (6.9, 4.45), '$L_f$'); L(d, (7.7, T), (13, T)); L(d, (1.9, B), (13, B)); cap(d, (8.2, T), (8.2, B)); dot(d, (8.2, T), (8.2, B)); txt(d, (8.65, 2.5), '$C_f$', ha='left', fs=15); txt(d, (8.6, 3.2), '+', BLUE); pm(d, (7.3, 3.9), (7.3, .7), '$V_s$')
    zig(d, (11.6, T), (11.6, 3.2)); txt(d, (11.2, 4.1), '$R_{ex}$', ha='right'); bjt(d, (11.6, 1.6), 3.2, '', diode=False); txt(d, (11.85, 1.6), '$T_7$', ha='left'); dot(d, (11.6, T), (11.6, B)); txt(d, (14.6, 2.55), 'Chopper\nand load'); return d

# ---------- pictures that are no longer online ----------
@fig('EE462/A08_pwm_control')
def pwm_control():
    f, axs = waves(3, 10, 2.3, ratios=[1.3, 1, 1]); t = np.linspace(0, 4, 8001); tri = 1 - 4 * np.abs((t + .5) % 1 - .5); c = .4; on = c > tri; v = np.where(on, 1, -1); E = .4; i = np.cumsum(v - E) * (t[1] - t[0]); i -= i.mean()
    axs[0].plot(t, tri, color=GREY); axs[0].plot(t, 0 * t + c, color=BLUE); axs[0].text(4.35, c, '$v_{control}$', color=BLUE, va='center'); axs[0].text(4.35, tri[-1] * .9, '$v_{tri}$', color=GREY, va='center'); axs[1].plot(t, v, color=BLUE); axs[1].plot(t, 0 * t + c, color=GREEN, ls=(0, (5, 3)), lw=2); axs[1].text(4.35, c, '$V_o$ (average)', color=GREEN, va='center'); axs[2].plot(t, .9 + 1.6 * i, color=RED); axs[2].plot(t, 0 * t + .9, color=GREEN, ls=(0, (5, 3)), lw=2); axs[2].text(4.35, .9, '$I_a$ (average)', color=GREEN, va='center')
    axis(axs[0], '', '', x=(0, 4), y=(-1, 1)); axis(axs[1], '', '', x=(0, 4), y=(-1, 1)); nm(axs[1], '$v_o$', 0, BLUE, -20); axis(axs[2], '$i_a$', '$t$', color=RED, x=(0, 4), y=(0, 1.3)); ymark(axs[1], 1, '$+V_s$'); ymark(axs[1], -1, '$-V_s$'); sw = np.flatnonzero(np.diff(on)); dim(axs[0], t[sw[1]] - .5 + (.5 - (t[sw[1]] % 1) + .5) if False else 1, 2, 1.12, '$T_s = 1/f_s$ (fixed)')
    for k in sw[:]:
        for a in axs: a.plot([t[k]] * 2, a.get_ylim(), color=LIGHT, lw=1, ls=(0, (4, 3)), zorder=0)
    return f
@fig('EE462/A08_hysteresis')
def hysteresis():
    f, axs = waves(2, 11, 2.6, ratios=[1.2, 1]); t, h = np.linspace(0, 6, 12001, retstep=True); i = np.zeros_like(t); s = np.zeros_like(t); q = 1; x = -.5; r = lambda t: 1.6 + 0 * t
    for k, z in enumerate(t):
        x += h * (1.35 if q else -.62); q = 0 if x > .5 else 1 if x < -.5 else q; i[k] = x; s[k] = q
    a, b = axs; a.plot(t, 1.6 + i, color=RED); a.plot(t, 0 * t + 1.6, color=GREEN, lw=2, ls=(0, (5, 3))); [a.plot(t, 0 * t + 1.6 + e, color=GREY, lw=1.6, ls=(0, (6, 2, 1, 2))) for e in (.5, -.5)]; b.plot(t, s, color=BLUE); axis(a, '$i_a$', '', color=RED, x=(0, 6), y=(0, 2.2)); axis(b, '', '$t$', x=(0, 6), y=(0, 1)); nm(b, 'Switch', .5, BLUE, -20); ymark(b, 1, 'on'); ymark(b, 0, 'off')
    a.text(6.55, 2.1, 'Upper threshold', va='center'); a.text(6.55, 1.6, 'Reference $I_{ref}$', color=GREEN, va='center'); a.text(6.55, 1.1, 'Lower threshold', va='center')
    for k in np.flatnonzero(np.diff(s)): a.plot([t[k]] * 2, [0, 2.4], color=LIGHT, lw=1.2, ls=(0, (4, 3)), zorder=0); b.plot([t[k]] * 2, [0, 1.3], color=LIGHT, lw=1.2, ls=(0, (4, 3)), zorder=0)
    return f
@fig('EE462/A08_regenerating')
def regenerating():
    d = circuit(); W, H = 2.6, 1.9; txt(d, (-.4, 3), 'Three-phase\nac supply', ha='right')
    for k, y in enumerate((3.25, 3, 2.75)): L(d, (-.2, y), (1.0 + .2 * k, y), color=PHASE[k]); L(d, (1.0 + .2 * k, 5.25 - .25 * k), (1.0 + .2 * k, 1.25 - .25 * k), color=PHASE[k]); L(d, (1.0 + .2 * k, 5.25 - .25 * k), (2.7, 5.25 - .25 * k), color=PHASE[k]); L(d, (1.0 + .2 * k, 1.25 - .25 * k), (2.7, 1.25 - .25 * k), color=PHASE[k]); dot(d, (1.0 + .2 * k, y), color=PHASE[k])
    for y, up in ((5, 1), (1, 0)): rect(d, 2.7, y - H / 2, 2.7 + W, y + H / 2); x = 2.7 + W / 2; (two(d, elm.Diode(), (x, y - .8), (x, y + .8)) if up else two(d, elm.SCR(), (x, y + .8), (x, y - .8)))
    txt(d, (4, 6.35), 'Diode rectifier'); txt(d, (4, -.4), 'Regenerating converter\n(thyristors, α close to 180°)'); x = 6.4
    L(d, (5.3, 5.6), (13, 5.6)); L(d, (5.3, 4.4), (6.9, 4.4), (6.9, .4)); L(d, (5.3, 1.6), (6.2, 1.6), (6.2, 5.6)); L(d, (5.3, .4), (13, .4)); dot(d, (6.2, 5.6), (6.9, .4)); cap(d, (8.4, 5.6), (8.4, .4)); dot(d, (8.4, 5.6), (8.4, .4)); txt(d, (8.9, 3), '$C_f$', ha='left'); pm(d, (10.4, 4.9), (10.4, 1.1), '$V_s$'); rect(d, 13, -.1, 15.9, 6.1); txt(d, (14.45, 3), 'Chopper\nand dc\nmotor'); arr(d, (7.6, 6.1), (9.8, 6.1), 'Motoring', GREEN); arr(d, (12, -.15), (9.8, -.15), 'Regenerative braking', ORANGE, off=(0, -.45)); return d

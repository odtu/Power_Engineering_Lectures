from A15_lib import *

@fig('EE464/inverter_bidirectional')
def inv_bi():
    d = circuit()
    for x in (0, 7): rect(d, (x, 0), 2.6, 2.6); ln(d, (x, 1.3), (x, 2)); ln(d, (x, -1.3), (x, -2)); ln(d, (x, 1.0), (x, .45)); ln(d, (x, -.45), (x, -1.0)); ln(d, (x, .45), (x - .5, -.4)); tip(d, (x, .45), (x - .5, -.4), .3)
    ln(d, (0, 2), (7, 2)); ln(d, (0, -2), (7, -2)); cap(d, (3.5, 2), (3.5, -2)); dot(d, (3.5, 2), (3.5, -2)); pm(d, (4.3, .9), (4.3, -.9), '$V_d$')
    ln(d, (-3.4, 0), (-1.3, 0)); lab(d, (-3.6, 0), '60 Hz\nac', ha='right'); ln(d, (8.3, 0), (10, 0)); ring(d, (11.1, 0), 1.1, 'ac\nmotor')
    for x, t in ((0, 'Switch-mode\nconverter'), (3.5, 'Filter\ncapacitor'), (7, 'Switch-mode\nconverter')): lab(d, (x, -2.35), t, va='top')
    return d

@fig('EE464/one_leg_inverter')
def one_leg():
    d = circuit(); y0, m, y1 = 0, 3, 6; dclink(d, 0, y0, y1, o=False); ln(d, (-1, m), (0, m)); dot(d, (0, m), open=True); lab(d, (.4, m), '$o$')
    leg(d, 4.6, y0, y1, 'A'); ln(d, (0, y1), (6.1, y1)); ln(d, (0, y0), (6.1, y0))
    for y in (y0, y1): ln(d, (6.1, y), (8, y)); d += elm.Line().at((8, y)).to((10.6, y)).linestyle('--')
    ln(d, (6.1, m), (10.2, m)); lab(d, (5.35, m + .35), '$A$'); flow(d, (7.6, m + .4), (8.9, m + .4), '$i_o$'); dot(d, (5.35, y0), open=True); lab(d, (5.35, y0 - .45), '$N$')
    pm(d, (9, m - .5), (9, y0 + .5), '$v_{AN}$'); return d

def sine_pwm(rows, mf=13, ma=.8, end=1.13):
    e = 2 * np.pi * end; t = np.linspace(0, e, 60000); f, axs = waves(rows, w=9, h=3.6 if rows == 2 else 4.6); a = axs[0] if rows > 1 else axs
    x, y = corners(mf, e); a.plot(x, y, color=GREY, lw=1.7); a.plot(t[::60], ma * np.sin(t[::60]), color=BLUE, lw=3)
    axis(a, '', '$t$', x=(0, e), y=(-max(1, ma), max(1, ma))); return f, axs, a, t, e
@fig('EE464/svpwm1')
def svpwm1():
    f, _, a, t, e = sine_pwm(1); a.set_ylim(-1.55, 1.5)
    note(a, 'Modulated wave (sine)', (1.75, .79), (2.3, 1.38), BLUE); note(a, 'Carrier wave (triangle)', (4.98, -.9), (5.3, -1.4), GREY); return f
@fig('EE464/svpwm2')
def svpwm2():
    f, (a, b), _, t, e = sine_pwm(2); a.set_ylim(-1.5, 1.5); note(a, 'Modulated wave (sine)', (1.75, .79), (2.3, 1.4), BLUE); note(a, 'Carrier wave (triangle)', (4.98, -.9), (5.3, -1.38), GREY)
    s = (.8 * np.sin(t) > tri(t, 13)).astype(float); x, y = edges(t, s); b.plot(x, y, color=ORANGE, lw=2.2); shade(b, x, y, color=ORANGE); axis(b, '', '$t$', x=(0, e), y=(0, 1)); b.annotate('PWM output signal', (0, 1.17), (10, 0), textcoords='offset points', ha='left', va='center', color=ORANGE, annotation_clip=False); return f
@fig('EE464/overmodulation')
def overmod():
    ma = 1.8; f, (a, b), _, t, e = sine_pwm(2, 13, ma); a.set_ylim(-2.1, 2.4); note(a, 'Modulated wave (sine)', (1.75, 1.76), (2.6, 2.25), BLUE); note(a, 'Carrier wave (triangle)', (1.57, -.95), (1.9, -1.6), GREY)
    s = (ma * np.sin(t) > tri(t, 13)).astype(float); x, y = edges(t, s); b.plot(x, y, color=ORANGE, lw=2.2); shade(b, x, y, color=ORANGE); axis(b, '', '$t$', x=(0, e), y=(0, 1)); b.annotate('PWM output signal', (0, 1.17), (10, 0), textcoords='offset points', ha='left', va='center', color=ORANGE, annotation_clip=False); return f

@fig('EE464/analog_svpwm')
def analog():
    f, ax = canvas(12, 4.2, (0, 17), (0, 6))
    box(ax, .1, 4, 3.6, 1.6, 'Sine wave\ngenerating circuit'); box(ax, .1, .4, 3.6, 1.6, 'Triangle wave\ngenerating circuit')
    ax.add_patch(Polygon([(7.2, 5.9), (7.2, .1), (11.6, 3)], fc='white', ec=INK, lw=2.2)); ax.text(8.75, 3, 'Comparator', ha='center', va='center'); wire(ax, (3.7, 4.8), (7.2, 4.8), head=True); wire(ax, (3.7, 1.2), (7.2, 1.2), head=True); ax.text(7.55, 4.8, '+', ha='center', va='center', fontsize=22); ax.text(7.55, 1.2, '\u2212', ha='center', va='center', fontsize=22)
    x = np.linspace(0, 1, 100); ax.plot(4.5 + 1.6 * x, 5.45 + .45 * np.sin(2 * np.pi * x), color=BLUE); ax.plot(4.5 + 1.6 * np.arange(9) / 8, 1.5 + .85 * (np.arange(9) % 2), color=GREY, lw=2)
    ax.text(5.35, 4.4, '(modulating wave)', ha='center', va='center', fontsize=15); ax.text(5.35, .75, '(carrier wave)', ha='center', va='center', fontsize=15); wire(ax, (11.6, 3), (13.2, 3), head=True)
    t = np.linspace(0, 2 * np.pi, 20000); X, Y = edges(t, (.8 * np.sin(t) > tri(t, 13)).astype(float)); ax.plot(13.4 + 3.4 * X / (2 * np.pi), 2.3 + 1.4 * Y, color=ORANGE, lw=1.8); ax.text(15.1, 4.25, 'SPWM signal', ha='center', va='center', color=ORANGE); return f

def fundamental(b, e, amp, color=BLUE): t = np.linspace(0, e, 500); b.plot(t, amp * np.sin(t), color=color, lw=2.8, ls=(0, (5, 3)))
def leg_pwm(vc, vt, vo, vo1, notes=True):
    mf, ma = 15, .8; e = 2 * np.pi * 1.03; t = np.linspace(0, e, 60000); f, (a, b) = waves(2, 11, 3.9 if notes else 3.3, ratios=[1, 1.35] if notes else None); f.subplots_adjust(hspace=.12)
    x, y = corners(mf, e); a.plot(x, y, color=GREY, lw=1.7); a.plot(t[::60], ma * np.sin(t[::60]), color=BLUE, lw=3); axis(a, '', '$t$', x=(0, e), y=(-1, 1)); a.set_ylim(-1.9, 1.5)
    note(a, vc, (1.72, .8), (1.95, 1.33), BLUE); note(a, vt, (2.55, .85), (2.95, 1.33), GREY)
    p = np.pi / mf; k = 8.5 * p; dim(a, k, k + 2 * p, -1.2, ''); [a.plot([q, q], [-1.02, -1.34], color=INK, lw=1.2) for q in (k, k + 2 * p)]; a.text(k + 2.4 * p, -1.42, r'$\dfrac{1}{f_s}$', ha='left', va='center')
    x, y = edges(t, np.where(ma * np.sin(t) > tri(t, mf), 1, -1)); b.plot(x, y, color=INK, lw=2); fundamental(b, e, ma); axis(b, vo, '$t$', x=(0, e), y=(-1, 1)); b.set_ylim(-3.15 if notes else -1.5, 1.45); ymark(a, 0, '0'); ymark(b, 0, '0')
    c = cross(lambda u: ma * np.sin(u) - tri(u, mf), 5 * p, 7.5 * p)
    for q in c: link(a, 1.05, b, (-1.75 if q != c[2] else -2.05) if notes else 1, q)
    if notes:
        inward(b, c[0], c[1], -1.35, .22); inward(b, c[1], c[2], -1.85, .22)
        b.annotate(VC + ' < ' + VT + '\n$T_{A-}$ on, $T_{A+}$ off', (c[0] - .02, -1.42), (.35, -2.3), ha='center', va='center', arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.1)); b.annotate(VC + ' > ' + VT + '\n$T_{A+}$ on, $T_{A-}$ off', ((c[1] + c[2]) / 2, -1.92), (2.75, -2.65), ha='center', va='center', arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.1))
        b.plot([np.pi] * 2, [-1.3, 1.25], color=INK, lw=1.4); b.text(np.pi, -1.5, '$t=0$', ha='center', va='center')
    if vo1: b.annotate(vo1, (2.72, .8 * np.sin(2.72)), (4.7, 1.42), color=BLUE, ha='center', va='center', arrowprops=dict(arrowstyle='-', color=BLUE, lw=1.1))
    X = e * 1.11; vdim(b, X, .02, 1, r'$\dfrac{V_d}{2}$'); vdim(b, X, -1, -.02, r'$-\dfrac{V_d}{2}$'); [b.plot([e, X * 1.012], [s, s], color=GREY, lw=1, clip_on=False) for s in (1, -1)]; b.set_xlim(-.05, e * 1.14); a.set_xlim(-.05, e * 1.14); return f
@fig('EE464/svpwm_one_leg')
def svpwm_one_leg(): return leg_pwm(VC, VT, '$v_{Ao}$', r'$v_{Ao,\,\mathrm{fundamental}}=(v_{Ao})_1$')
@fig('EE464/spwm')
def spwm(): return leg_pwm('$V_r$', '$V_c$', '$V_o$', '', False)

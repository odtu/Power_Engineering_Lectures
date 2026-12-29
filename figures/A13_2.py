from A13_lib import *

@fig('EE464/flyback_schematic2')
def flyback_schematic2():
    d = circ(.44); h = 5; y = -4.2
    C(d, 'V', (0, y + .6), (0, h - 2), '$V_s$', off=.75, side=-1, tc=BLUE); W(d, (0, h - 2), (0, h), (8.6, h)); W(d, (0, y + .6), (0, y), (2.4, y)); I(d, (1.7, h + .4), 'r', '$i_s$')
    SW(d, (2.4, -.2), (2.4, y), closed=False); W(d, (2.4, -.2), (2.4, 0), (8.6, 0)); V(d, (3.4, -1), (3.4, -3.3), r'$v_{SW}$', at=(3.9, -2.1))
    C(d, 'L', (5.4, h), (5.4, 0), '$L_m$', off=.45); I(d, (4.75, 2.5), 'd', '$i_{L_m}$', side=-1); I(d, (6.9, h + .4), 'r', '$i_1$'); N(d, (5.4, h), (5.4, 0))
    WIND(d, 8.6, 0, h, 1, 6, .8); WIND(d, 10.2, 0, h, -1, 6, .8); CORE(d, 9.4, .9, 4.1); PD(d, (8.95, 4.35), (9.85, .65)); T(d, (8.6, h + .5), '$N_1$'); T(d, (10.2, h + .5), '$N_2$')
    V(d, (8, 4), (8, 1), '$v_1$'); V(d, (10.8, 1), (10.8, 4), '$v_2$'); BOX(d, 3.6, -1.35, 11.9, 6.1, ls='--', color=GREY, lw=1.6); T(d, (8.4, -1.85), 'Transformer')
    C(d, 'D', (12.4, h), (14.8, h)); W(d, (10.2, h), (12.4, h)); W(d, (14.8, h), (18.6, h)); W(d, (10.2, 0), (18.6, 0)); I(d, (13.6, h + .75), 'r', '$i_D$'); T(d, (12.75, h - .55), '+', BLUE); T(d, (13.6, h - .62), '$v_D$', BLUE); T(d, (14.45, h - .55), '\u2212', BLUE)
    C(d, 'C', (16, h), (16, 0), '$C$', off=.55, side=-1); I(d, (15.5, 3.85), 'd', '$i_C$', side=-1); C(d, 'R', (18.6, h), (18.6, 0), '$R$', off=.5, side=-1); I(d, (18.05, 4.05), 'd', '$i_R$', side=-1); N(d, (16, h), (16, 0)); V(d, (19.4, h - .3), (19.4, .3), '$V_o$'); I(d, (11, -.45), 'r', '$i_2$', side=-1); return d

@fig('EE464/flyback_on')
def flyback_on():
    d = circ(.46); h = 5; y = -2
    W(d, (0, 3.3), (0, h), (7.4, h)); C(d, 'V', (0, -.6), (0, 3.3), '$V_s$', off=.75, side=-1, tc=BLUE); W(d, (0, -.6), (0, y), (2, y), (2, 0), (7.4, 0)); I(d, (1.7, h + .4), 'r', '$i_s=i_{L_m}$'); W(d, (0, h), (4, h), (4, 3.6), color=RED, lw=3.4); W(d, (4, 1.4), (4, 0), (2, 0), (2, y), (0, y), (0, .8), color=RED, lw=3.4); W(d, (0, 1.9), (0, h), color=RED, lw=3.4)
    C(d, 'L', (4, h - 1), (4, 1), color=RED); I(d, (3.35, 2.5), 'd', '$i_{L_m}$', side=-1); N(d, (4, h), (4, 0)); A(d, (5.1, h + .4), (6.1, h + .4), color=GREY); T(d, (5.6, h + .8), '0')
    WIND(d, 7.4, 0, h, 1, 6, .8); WIND(d, 9, 0, h, -1, 6, .8); CORE(d, 8.2, .9, 4.1); PD(d, (7.75, 4.35), (8.65, .65)); T(d, (7.4, h + .5), '$N_1$'); T(d, (9, h + .5), '$N_2$'); V(d, (6.8, 4.1), (6.8, .9)); T(d, (6.85, 2.5), '$v_1=V_s$', BLUE, 'right')
    W(d, (9, h), (10.4, h)); W(d, (11.8, h), (15.6, h)); O(d, (10.4, h), (11.8, h)); W(d, (9, 0), (15.6, 0)); A(d, (9.6, -.45), (10.6, -.45), color=GREY); T(d, (11, -.45), '0'); C(d, 'C', (13.4, h), (13.4, 0)); C(d, 'R', (15.6, h), (15.6, 0)); N(d, (13.4, h), (13.4, 0)); return d

@fig('EE464/flyback_off')
def flyback_off():
    d = circ(.46); h = 5; y = -3.8
    W(d, (0, 3.2), (0, h), (3, h)); C(d, 'V', (0, -.6), (0, 3.2), '$V_s$', off=.75, side=-1, tc=BLUE); W(d, (0, -.6), (0, y), (2, y)); SW(d, (2, 0), (2, y)); W(d, (2, 0), (3, 0)); V(d, (3.1, -.9), (3.1, -3)); T(d, (3.4, -1.95), r'$v_{SW}=V_s+V_o\left(\dfrac{N_1}{N_2}\right)$', BLUE, 'left')
    W(d, (3, h), (7.6, h), color=RED, lw=3.4); W(d, (3, 0), (7.6, 0), color=RED, lw=3.4); C(d, 'L', (3, h), (3, 0), color=RED); WIND(d, 7.6, 0, h, 1, 6, .8, RED); N(d, (3, h), (3, 0))
    A(d, (4.4, .85), (4.5, .5), (6, .5), (6.1, 1.25), color=RED); T(d, (3.95, 1.05), '$i_{L_m}$', RED); WIND(d, 9.2, 0, h, -1, 6, .8, RED); CORE(d, 8.4, .9, 4.1); PD(d, (7.95, 4.35), (8.85, .65)); T(d, (7.6, h + .5), '$N_1$'); T(d, (9.2, h + .5), '$N_2$')
    V(d, (7, 4.2), (7, .95)); T(d, (7.15, 2.6), r'$v_1=-V_o\left(\dfrac{N_1}{N_2}\right)$', BLUE, 'right'); V(d, (9.8, .9), (9.8, 4.1)); T(d, (9.75, 2.5), '$v_2=-V_o$', BLUE, 'left')
    W(d, (9.2, h), (16, h), color=RED, lw=3.4); W(d, (9.2, 0), (16, 0), color=RED, lw=3.4); I(d, (11.6, h + .4), 'r', '$i_D$'); C(d, 'C', (13.6, h), (13.6, 0)); C(d, 'R', (16, h), (16, 0)); N(d, (13.6, h), (13.6, 0)); V(d, (16.9, h - .3), (16.9, .3), '$V_o$'); return d

DT = .36
def tri(t, D=DT, lo=.62, hi=1.0):
    """current that rises during D and falls during 1-D (period 1)"""
    p = t % 1; return np.where(p < D, lo + (hi - lo) * p / D, hi - (hi - lo) * (p - D) / (1 - D))
def dtaxis(ax, **k): xmarks(ax, {DT: '$DT$', 1: '$T$', **k})
@fig('EE464/flyback_waveform1')
def flyback_waveform1():
    t = np.linspace(0, 1.9999, 4000); i = tri(t); on = t % 1 < DT; f, axs = waves(3, w=8.2, h=2.5)
    for ax, y, n in zip(axs, (i, i * on, i * ~on), ('$i_{L_m}$', '$i_s$', '$i_D$')): ax.plot(t, y, color=RED); shade(ax, t, y, alpha=.1); axis(ax, n, '$t$', x=(0, 2), y=(0, 1), color=RED); dtaxis(ax)
    a = axs[0]; [a.plot([1.38 if y == 1 else 2, 2.12], [y, y], color=GREY, lw=1.1, ls=(0, (4, 4))) for y in (.62, 1)]; a.annotate('', (2.08, 1), (2.08, .62), arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=1.2, shrinkA=0, shrinkB=0)); a.text(2.11, .81, r'$\Delta i_{L_m}$', va='center'); return f
@fig('EE464/flyback_waveform2')
def flyback_waveform2():
    t = np.linspace(0, 1.9999, 4000); on = t % 1 < DT; iD = tri(t) * ~on; io = (1 - DT) * .81; f, (a, b) = waves(2, w=8.2, h=3)
    a.plot(t, iD - io, color=RED); shade(a, t, np.clip(iD - io, 0, 9), alpha=.15); shade(a, t, np.clip(iD - io, -9, 0), color=GREY, alpha=.15); axis(a, '$i_C$', '$t$', x=(0, 2), color=RED, y=(-.55, .6)); ymark(a, -io, r'$-\dfrac{V_o}{R}$'); xmarks(a, {DT + .06: '$DT$', 1.04: '$T$'})
    v = np.where(on, 1, -DT / (1 - DT)); b.plot(t, v, color=BLUE); shade(b, t, np.clip(v, 0, 9), color=BLUE, alpha=.13); shade(b, t, np.clip(v, -9, 0), color=BLUE, alpha=.13); axis(b, '$v_1$', '$t$', x=(0, 2), y=(-.75, 1.15), color=BLUE); ymark(b, .97, '$V_s$'); ymark(b, -DT / (1 - DT), r'$-V_o\left(\dfrac{N_1}{N_2}\right)$'); xmarks(b, {DT + .07: '$DT$', 1.04: '$T$'}); return f
@fig('EE464/flyback_dcm')
def flyback_dcm():
    D, d2 = .5, .27; t = np.linspace(0, 1.9999, 4000); p = t % 1; i = np.where(p < D, p / D, np.clip(1 - (p - D) / d2, 0, 1)); f, axs = waves(2, w=9, h=2.8)
    for ax, y, n in zip(axs, (i, i * (p < D)), ('$i_{L_m}$', '$i_s$')): ax.plot(t, y, color=RED); shade(ax, t, y, alpha=.1); axis(ax, n, '$t$', x=(0, 2), y=(0, 1), color=RED); xmarks(ax, {D: '$DT$', 1: '$T$'})
    return f
def textfig(w, h, lines, x0=.02):
    f, ax = plt.subplots(figsize=(w, h)); ax.axis('off'); ax.set_xlim(0, w); ax.set_ylim(0, h)
    for x, y, s in lines: ax.text(x, y, s, ha='left', va='center', fontsize=17)
    return f
@fig('EE464/flyback_example')
def flyback_example():
    P = ['$V_s$ = 24 V', '$N_1/N_2$ = 3.0', r'$L_m$ = 500 $\mu$H', r'$R$ = 5 $\Omega$', r'$C$ = 200 $\mu$F', '$f$ = 40 kHz', '$V_o$ = 5 V']
    return textfig(8.9, 4.1, [(0, 3.9, 'A flyback converter has the following circuit parameters:'), *[(.6, 3.42 - .36 * k, s) for k, s in enumerate(P)], (0, .86, 'Determine (a) the required duty ratio $D$; (b) the average, maximum, and minimum'), (0, .5, 'values for the current in $L_m$; and (c) the output voltage ripple.'), (0, .14, 'Assume that all components are ideal.')])
@fig('EE464/forward_example')
def forward_example():
    P = ['$V_s$ = 48 V', r'$R$ = 10 $\Omega$', '$L_x$ = 0.4 mH,   $L_m$ = 5 mH', r'$C$ = 100 $\mu$F', '$f$ = 35 kHz', '$N_1/N_2$ = 1.5,   $N_1/N_3$ = 1', '$D$ = 0.4']
    return textfig(8.9, 4.7, [(0, 4.5, 'The forward converter has the following parameters:'), *[(.6, 4.02 - .36 * k, s) for k, s in enumerate(P)], (0, 1.4, '(a) Determine the output voltage, the maximum and minimum currents in $L_x$, and'), (0, 1.04, 'the output voltage ripple. (b) Determine the peak current in the transformer primary'), (0, .68, 'winding. Verify that the magnetizing current is reset to zero during each switching'), (0, .32, 'period. Assume all components are ideal.')])

@fig('EE464/two_transistor_flyback')
def two_transistor_flyback():
    d = circ(.5); W(d, (0, 9.6), (5, 9.6)); W(d, (0, 0), (5, 0)); SW(d, (5, 9.6), (5, 6.6), '$T_1$', side=-1, tside=1); SW(d, (5, 3), (5, 0), '$T_2$', side=-1, tside=1)
    WIND(d, 5, 3, 6.6, 1, 5, .5); WIND(d, 6.4, 3, 6.6, -1, 5, .5); CORE(d, 5.7, 3.6, 6); PD(d, (4.65, 5.95), (6.75, 3.65)); T(d, (5.75, 7.1), '$N_1:N_2$')
    C(d, 'D', (2.8, 7), (2.8, 9.6)); W(d, (2.8, 7), (2.8, 3), (5, 3)); C(d, 'D', (1.4, 0), (1.4, 6)); W(d, (1.4, 6), (1.4, 6.6)); HOP(d, (1.4, 6.6), (5, 6.6), [2.8]); N(d, (2.8, 9.6), (1.4, 0), (5, 6.6), (5, 3))
    C(d, 'D', (6.4, 6.6), (8.8, 6.6)); W(d, (8.8, 6.6), (11, 6.6)); W(d, (6.4, 3), (11, 3)); C(d, 'C', (9.2, 6.6), (9.2, 3)); C(d, 'R', (11, 6.6), (11, 3)); N(d, (9.2, 6.6), (9.2, 3)); V(d, (.1, 9.1), (.1, .5), '$V_d$'); return d

@fig('EE464/parallel_flyback')
def parallel_flyback():
    d = circ(.46); W(d, (0, 10), (4.4, 10)); W(d, (0, 2.6), (1.4, 2.6)); V(d, (.1, 9.5), (.1, 3.1), '$V_d$'); I(d, (.7, 10.4), 'r', '$i_d$'); N(d, (2.2, 10), (1.4, 2.6)); T(d, (5.2, 10.5), '$N_1:N_2$'); T(d, (5.2, 4.75), '$N_1:N_2$')
    for y in (10, 4.2):
        WIND(d, 4.4, y - 2.8, y, 1, 4, .4); WIND(d, 5.8, y - 2.8, y, -1, 4, .4); CORE(d, 5.1, y - 2.4, y - .4); PD(d, (4.05, y - .4), (6.15, y - 2.4)); SW(d, (4.4, y - 2.8), (4.4, y - 4.9), side=-1); C(d, 'D', (5.8, y), (8, y))
    W(d, (4.4, 5.1), (1.4, 5.1), (1.4, -.7), (4.4, -.7)); HOP(d, (2.2, 10), (2.2, 4.2), [5.1]); W(d, (2.2, 4.2), (4.4, 4.2)); W(d, (8, 10), (12.6, 10)); W(d, (5.8, 7.2), (12.6, 7.2)); W(d, (8, 4.2), (8.4, 4.2)); HOP(d, (8.4, 4.2), (8.4, 10), [7.2]); W(d, (5.8, 1.4), (10.8, 1.4), (10.8, 7.2))
    C(d, 'C', (10.8, 10), (10.8, 7.2)); C(d, 'R', (12.6, 10), (12.6, 7.2)); N(d, (8.4, 10), (10.8, 10), (10.8, 7.2)); I(d, (9.6, 10.4), 'r', '$i_o$'); V(d, (13.4, 9.8), (13.4, 7.4), '$V_o$'); return d

@fig('EE464/forward_converter')
def forward_converter():
    d = circ(.45); h = 4; W(d, (0, h), (3, h)); WIND(d, 3, 0, h, 1, 5, .6); WIND(d, 4.4, 0, h, -1, 5, .6); CORE(d, 3.7, .7, 3.3); PD(d, (2.65, 3.4), (4.75, 3.4)); T(d, (2.75, .55), '$N_1$', ha='right'); T(d, (4.75, .5), '$N_2$', ha='left'); SW(d, (3, 0), (3, -2.4), side=-1); W(d, (3, -2.4), (0, -2.4)); V(d, (.1, h - .5), (.1, -1.9), '$V_d$'); buck_out(d, 4.4, h); return d

@fig('EE464/forward_rcd')
def forward_rcd():
    d = circ(.44); h = 5; y = -3.6; C(d, 'B', (0, y), (0, h), r'$V_{DC}$', off=.75, side=-1, tc=BLUE); W(d, (0, h), (7.6, h)); W(d, (0, y), (7.6, y))
    C(d, 'R', (2.4, h), (2.4, 1.6), r'$R_{sn}$', off=.45, side=-1); C(d, 'C', (4, h), (4, 1.6)); W(d, (2.4, 1.6), (4, 1.6)); T(d, (3.2, 4.45), '\u2212', BLUE); T(d, (3.2, 3.75), r'$V_{sn}$', BLUE); T(d, (3.2, 2.1), '+', BLUE); C(d, 'D', (3.2, -.6), (3.2, 1.6), r'$D_{reset}$', off=.5, side=-1); W(d, (3.2, -.6), (7.6, -.6)); I(d, (4.7, -.2), 'l', r'$I_{sn}$')
    C(d, 'L', (5.9, h), (5.9, .2), '$L_m$', off=.25, side=-1); W(d, (5.9, .2), (7.6, .2)); I(d, (6.65, .58), 'r', '$I_M$', ln=.8); WIND(d, 7.6, .2, h, 1, 6, .7); W(d, (7.6, .2), (7.6, -.6)); WIND(d, 9, .2, h, -1, 6, .7); CORE(d, 8.3, 1, 4.2); PD(d, (7.95, 4.55), (8.65, 4.55)); T(d, (7.5, h + .5), '$N_p$'); T(d, (9.1, h + .5), '$N_s$')
    MOS(d, (7.6, -.6), (7.6, y), side=-1, diode=False, gate=r'$V_{gs}$'); V(d, (8.3, -1), (8.3, -3.2), r'$V_{ds}$', at=(8.6, -2.1)); N(d, (2.4, h), (4, h), (5.9, h), (3.2, 1.6), (7.6, .2), (7.6, -.6))
    a = 12; C(d, 'D', (9, h), (11.4, h)); W(d, (11.4, h), (a, h)); C(d, 'D', (a, .2), (a, h)); C(d, 'L', (a, h), (a + 3.4, h), '$L$'); W(d, (a + 3.4, h), (a + 6, h)); W(d, (9, .2), (a + 6, .2)); C(d, 'C', (a + 4, h), (a + 4, .2)); C(d, 'R', (a + 6, h), (a + 6, .2)); N(d, (a, h), (a, .2), (a + 4, h), (a + 4, .2)); T(d, (a + 5, h + .5), '$V_o$', BLUE); return d

@fig('EE464/flyback_rcd')
def flyback_rcd():
    d = circ(.5); h = 6; TEAL = '#0b8494'; C(d, 'B', (0, -2.6), (0, h), '$V_{in}$', off=.75, side=-1, tc=BLUE); W(d, (0, h), (5, h)); W(d, (0, -2.6), (5, -2.6)); WIND(d, 5, 2.6, h, 1, 5, .4); W(d, (5, 2.6), (5, .2)); WIND(d, 6.4, 2.6, h, -1, 5, .4); CORE(d, 5.7, 3, 5.6); PD(d, (4.65, 5.45), (6.75, 3.15)); MOS(d, (5, .2), (5, -2.6), side=-1, diode=False)
    W(d, (3.4, h), (3.4, 5.4), color=TEAL); C(d, 'R', (3.4, 5.4), (3.4, 3), color=TEAL); C(d, 'C', (2.3, 5.4), (2.3, 3), color=TEAL); W(d, (2.3, 5.4), (3.4, 5.4), color=TEAL); W(d, (2.3, 3), (3.4, 3), color=TEAL); C(d, 'D', (3.4, .8), (3.4, 3), color=TEAL); W(d, (3.4, .8), (3.4, .5), (5, .5), color=TEAL); N(d, (3.4, 5.4), (3.4, 3), color=TEAL); N(d, (3.4, h), (5, .5))
    C(d, 'D', (6.4, h), (9.4, h)); W(d, (9.4, h), (12, h)); W(d, (6.4, 2.6), (12, 2.6)); C(d, 'C', (9.9, h), (9.9, 2.6)); C(d, 'R', (12, h), (12, 2.6)); N(d, (9.9, h), (9.9, 2.6)); return d

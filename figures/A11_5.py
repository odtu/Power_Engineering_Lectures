"""EE463/15 Other DC/DC converters: Cuk, SEPIC, interleaved"""
from A11_lib import *

def cuk_right(d, x, H, xc, xr):
    """output half: node at (x, H), L2, C, R with the negative output on top"""
    Lc(d, (x, H), (xc, H)); m = (x + xc) / 2; T(d, (m, H - .45), '$L_2$'); PM(d, (m + 1.05, H - 1.05), (m - 1.05, H - 1.05), '$v_{L2}$'); arrow(d, (m + .65, H + .55), (m - .65, H + .55), color=RED); T(d, (m, H + 1.05), "$i_{L2}$", RED)
    W(d, (xc, H), (xr, H)); Rc(d, (xr, H), (xr, 0), '$R$', (-.55, 0)); PM(d, (xr + .75, .5), (xr + .75, H - .5), '$V_o$'); N(d, (xc, H), (xc, 0))
def cuk_left(d, H, x):
    open_term(d, (0, H)); open_term(d, (0, 0)); PM(d, (0, H - .5), (0, .5), '$V_d$'); Lc(d, (0, H), (x, H)); m = x / 2; T(d, (m, H - .45), '$L_1$'); PM(d, (m - 1.05, H - 1.05), (m + 1.05, H - 1.05), '$v_{L1}$'); arrow(d, (m - .65, H + .55), (m + .65, H + .55), color=RED); T(d, (m, H + 1.05), "$i_{L1}$", RED)

@fig('EE463/cuk_converter')
def cuk():
    d = circuit(); H = 4; cuk_left(d, H, 3.6); blade(d, (3.6, H), (3.6, 0), arc=False, side=-1, label='$T$', off=(.4, 0)); W(d, (3.6, H), (4.2, H)); Cc(d, (4.2, H), (6.2, H)); W(d, (6.2, H), (7, H)); T(d, (5.2, H - .8), '$C_1$'); PM(d, (4.4, H + .75), (6, H + .75), '$v_{C1}$'); Dc(d, (7, H), (7, 0), '$D$', (.5, 0)); cuk_right(d, 7, H, 11, 13.4); Cc(d, (11, H), (11, 0), '$C$', (.5, 0)); W(d, (0, 0), (13.4, 0)); N(d, (3.6, H), (3.6, 0), (7, H), (7, 0)); return d
def cuk_state(on):
    d = circuit(); H = 4.6; a, m, b = 3.5, 4.7, 5.9; y = 1.7; cuk_left(d, H, a); cuk_right(d, b, H, 9.4, 11.6); Cc(d, (9.4, H), (9.4, 0), '$C$', (-.55, 0)); W(d, (0, 0), (11.6, 0)); x, o = (b, a) if on else (a, b); W(d, (o, H), (o, y)); W(d, (x, H), (x, 3.9)); Cc(d, (x, 3.9), (x, 1.9)); W(d, (x, 1.9), (x, y)); W(d, (a, y), (b, y)); W(d, (m, y), (m, 0)); cur(d, (m, .85), (0, -1)); T(d, (m + .35, .8), '$T$' if on else '$D$', ha='left'); N(d, (m, y), (m, 0))
    if on: PM(d, (b - .5, 2.2), (b - .5, 3.6), '$V_{C1}$', at=(b - .95, 2.9))
    else: PM(d, (a + .5, 3.6), (a + .5, 2.2), '$V_{C1}$', at=(a + .95, 2.9))
    return d
@fig('EE463/cuk_on')
def cuk_on(): return cuk_state(True)
@fig('EE463/cuk_off')
def cuk_off(): return cuk_state(False)

@fig('EE463/cuk_inductor_voltage')
def cuk_v():
    f, axs = waves(2, w=8.6, h=3); off = .4; D = 1 - off; Vd = 1; Vo = Vd * D / off; k = .55
    for ax, n, hi, lo in ((axs[0], '1', '$V_d$', '$(V_d-V_{C1}=-V_o)$'), (axs[1], '2', '$(V_{C1}-V_o)$', '$(-V_o)$')):
        ax.plot([0, off, off, 1, 1, 1.22], [-Vo, -Vo, Vd, Vd, -Vo, -Vo], color=BLUE); axis(ax, f'$v_{{L{n}}}$', '$t$', x=(0, 1.36), y=(-1.75, 1.2), color=BLUE); ax.text(-.02, 0, '0', ha='right', va='center'); ax.text(.7, .5, 'on', ha='center', va='center'); ax.text(.2, -.75, 'off', ha='center', va='center'); ax.text(1.02, .9, hi, color=BLUE, va='center'); ax.text(.43, -1.5, lo, color=BLUE, va='center'); shade(ax, [off, 1], [Vd, Vd], color=BLUE, alpha=.1); shade(ax, [0, off], [-Vo, -Vo], color=BLUE, alpha=.1)
    return f
@fig('EE463/cuk_inductor_current')
def cuk_i():
    f, axs = waves(2, w=8.6, h=3, ratios=[1, 1.35]); off = .42; D = 1 - off
    for ax, n, I, lo in ((axs[0], '1', 1.0, 0), (axs[1], '2', .75, -.75)):
        ax.plot([0, off, 1, 1.15], [I + .22, I - .22, I + .22, I + .22 - .44 * .15 / off], color=RED); ax.plot([0, 1.25], [I, I], color=RED, lw=1.3, ls=(0, (5, 4))); axis(ax, f'$i_{{L{n}}}$', '$t$', x=(0, 1.36), y=(lo, 1.4 if n == '1' else 1.15), color=RED); ax.text(-.02, 0, '0', ha='right', va='center'); ax.annotate('', (1.08, 0), (1.08, I), arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=1.2, mutation_scale=12, shrinkA=0, shrinkB=0)); ax.text(1.1, I / 2, f'$I_{{L{n}}}$', color=RED, va='center')
    ax = axs[1]
    for x in (0, off, 1): ax.plot([x, x], [-.75, 0 if x != off else .53], color=GREY, lw=1.1, ls=(0, (4, 4)), zorder=0)
    dim(ax, 0, off, -.35, '$(1-D)T_s$'); dim(ax, off, 1, -.35, '$DT_s$'); ax.text(off / 2, -.42, r'$(=t_{off})$', ha='center', va='top'); ax.text((1 + off) / 2, -.42, r'$(=t_{on})$', ha='center', va='top'); return f

@fig('EE463/dc_dc_ripples')
def ripples():
    d = circuit(s=.62)
    for k, name in enumerate(('Buck topology', 'Boost topology', 'Polarity inverting buck-boost topology')):
        y = -5.2 * k; H = 3; Y = y + H; W(d, (0, y), (11, y)); W(d, (0, Y), (3, Y)); W(d, (8, Y), (11, Y)); Cc(d, (1.4, Y), (1.4, y)); Cc(d, (9.6, Y), (9.6, y)); gnd(d, (9.6, y)); N(d, (1.4, Y), (1.4, y), (9.6, Y), (9.6, y)); T(d, (0, Y + .4), 'VIN', BLUE); T(d, (11, Y + .4), 'VOUT', BLUE); T(d, (0, y - (.6 if k < 2 else 1.05)), name, ha='left')
        a, b = (2.5, .5) if k != 1 else (2, 1); m = y + H / 2; e = {0: .65, 1: 1.25, 2: -.95}[k]; q = .65 if k == 1 else .95; arrow(d, (.1, m + q), (.1, m - q), color=BLUE); arrow(d, (10.9, m + e), (10.9, m - e), color=BLUE); x = 5.4
        if k == 1: Lc(d, (3, Y), (x, Y)); mos(d, (x, Y), (x, y), side=-1); Dc(d, (x, Y), (8, Y))
        else:
            mos(d, (3, Y), (x, Y), side=-1, gate=1)
            if k == 0: Dc(d, (x, y), (x, Y)); Lc(d, (x, Y), (8, Y))
            else: Lc(d, (x, Y), (x, y)); Dc(d, (8, Y), (x, Y))
        N(d, (x, Y), (x, y))
    return d

@fig('EE463/cuk_example')
def cuk_ex():
    f, ax = canvas(11.4, 3.9, (0, 11.4), (-.4, 3.5)); ax.add_patch(Rectangle((0, -.3), .07, 3.75, fc=RED, ec='none')); tx(ax, .3, 3.4, 'Example 7-3', RED, ha='left', va='top', weight='bold', fs=19)
    tx(ax, .3, 2.95, 'In a Ćuk converter operating at 50 kHz, $L_1=L_2=1$ mH and $C_1=5$ µF. The output\ncapacitor is sufficiently large to yield an essentially constant output voltage. Here $V_d=10$ V\nand the output $V_o$ is regulated to be constant at 5 V. It is supplying 5 W to a load.\nAssume ideal components.', ha='left', va='top', fs=19, linespacing=1.35)
    tx(ax, .3, .75, 'Calculate the percentage errors in assuming a constant voltage across $C_1$ or in assuming\nconstant currents $i_{L1}$ and $i_{L2}$.', ha='left', va='top', fs=19, linespacing=1.35); return f

def sepic_out(d, x, H, xr, R=True):
    Cc(d, (x, H), (x, 0), '$C_2$', (-.55, 0)); W(d, (x, H), (xr, H)); Rc(d, (xr, H), (xr, 0), '$R$' if R else '', (-.55, 0)); arrow(d, (x + .4, H - .5), (x + .4, H - 1.4), color=RED); T(d, (x + .6, H - .95), '$i_{C_2}$', RED, ha='left'); PM(d, (xr + .7, H - .5), (xr + .7, .5), '$V_o$')
def sepic_in(d, H, x):
    Vs(d, (0, 0), (0, H), '$V_s$'); Lc(d, (0, H), (x, H), '$L_1$', (0, .6)); m = x / 2; PM(d, (m - 1.05, H - .55), (m + 1.05, H - .55), '$v_{L_1}$')
def L2(d, x, H, y=None):
    Lc(d, (x, 0), (x, H)); T(d, (x - .45, H / 2), '$L_2$', ha='right'); PM(d, (x + .5, H / 2 - 1), (x + .5, H / 2 + 1), '$v_{L_2}$'); cur(d, (x, .55), (0, 1), '$i_{L_2}$', (-.3, .05), ha='right')
@fig('EE463/sepic_operation')
def sepic():
    d = circuit(); H = 4.4; sepic_in(d, H, 3.4); W(d, (3.4, H), (4.2, H)); cur(d, (3.35, H), (1, 0), '$i_{L_1}$', (0, .5)); x = 4.2; blade(d, (x, H), (x, 0), side=-1); Cc(d, (x, H), (x + 2.4, H)); T(d, (x + 1.2, H + .85), '$C_1$'); PM(d, (x + .5, H - .7), (x + 1.95, H - .7), '$v_{C_1}$', at=(x + 1.22, H - .95)); cur(d, (x + 1.9, H), (1, 0), '$i_{C_1}$', (.15, .5)); y = x + 2.8; W(d, (x + 2.4, H), (y, H)); L2(d, y, H)
    Dc(d, (y, H), (y + 2.6, H)); W(d, (y + 2.6, H), (y + 3.4, H)); cur(d, (y + 2.3, H), (1, 0), '$i_D$', (0, .5)); sepic_out(d, y + 3.4, H, y + 5.6); W(d, (0, 0), (y + 5.6, 0)); N(d, (x, H), (x, 0), (y, H), (y, 0), (y + 3.4, H), (y + 3.4, 0)); return d
@fig('EE463/sepic_on')
def sepic_on():
    d = circuit(); H = 4.4; sepic_in(d, H, 3.4); W(d, (3.4, H), (4.2, H)); cur(d, (3.35, H), (1, 0), '$i_{L_1}$', (0, .5)); x = 4.2; W(d, (x, H), (x, 0)); cur(d, (x, H / 2 - .2), (0, -1), '$i_{sw}$', (-.3, 0), ha='right'); Cc(d, (x, H), (x + 2.4, H)); T(d, (x + 1.2, H + .85), '$C_1$'); PM(d, (x + .5, H - .7), (x + 1.95, H - .7), '$v_{C_1}$', at=(x + 1.22, H - .95)); cur(d, (x + 1.9, H), (1, 0), '$i_{C_1}$', (.15, .5)); y = x + 2.8; W(d, (x + 2.4, H), (y, H)); L2(d, y, H)
    sepic_out(d, y + 3.4, H, y + 5.6); W(d, (0, 0), (y + 5.6, 0)); N(d, (x, H), (x, 0), (y, 0), (y + 3.4, 0)); return d
@fig('EE463/sepic_off')
def sepic_off():
    d = circuit(); H = 4.4; sepic_in(d, H, 3.4); W(d, (3.4, H), (4.4, H)); cur(d, (3.7, H), (1, 0), '$i_{L_1}=i_{C_1}$', (0, .55)); x = 4.4; Cc(d, (x, H), (x + 2.2, H)); T(d, (x + 1.1, H + .85), '$C_1$'); PM(d, (x + .4, H - .7), (x + 1.85, H - .7), '$v_{C_1}$', at=(x + 1.12, H - .95)); y = x + 2.6; W(d, (x + 2.2, H), (y + 3.4, H)); L2(d, y, H)
    sepic_out(d, y + 3.4, H, y + 5.6); W(d, (0, 0), (y + 5.6, 0)); N(d, (y, H), (y, 0), (y + 3.4, H), (y + 3.4, 0)); return d

@fig('EE463/sepic_current')
def sepic_i():
    D = .4; T1 = 1; Iin, Io = 1, 1.5; di = .8; f, axs = waves(6, w=9.5, ratios=[1, 1, 1, 1.25, 1, 1], h=1.4); t = np.linspace(0, 1.985, 8000); ph = t % 1; on = ph < D; tri = np.where(on, -.5 + ph / D, .5 - (ph - D) / (1 - D)) * di; i1, i2 = Iin + tri, Io + tri
    rows = [('$V_{Q1}$', np.where(on, 0, 2.5), BLUE, [(2.5, '$V_{IN}+V_{OUT}$')]), ('$I_{Q1}$', np.where(on, i1 + i2, 0), RED, [(Iin + Io, '$I_{IN}+I_{OUT}$')]), ('$I_{D1}$', np.where(on, 0, i1 + i2), RED, [(Iin + Io, '$I_{IN}+I_{OUT}$')]), ('$I_{Cs}$', np.where(on, -i2, i1), RED, [(Iin, '$I_{IN}$'), (-Io, '$-I_{OUT}$')]), ('$I_{L1}$', i1, RED, [(Iin, '$I_{IN}$')]), ('$I_{L2}$', i2, RED, [(Io, '$I_{OUT}$')])]
    for ax, (n, y, c, lev) in zip(axs, rows):
        ax.plot(t, y, color=c); axis(ax, '', '$t$', x=(0, 2), y=(min(0, y.min()), max(y.max(), 1.55))); ax.text(-.03, (y.max() + min(0, y.min())) / 2, n, color=c, ha='right', va='center')
        for v, s in lev: ax.plot([0, 2.03], [v, v], color=GREY, lw=1.2, ls=(0, (4, 4)), zorder=0); ax.text(2.05, v, s, va='center')
        for x in (D, 1, 1 + D): ax.axvline(x, color=LIGHT, lw=1, ls=':', zorder=-1)
    axs[0].text(D / 2, 1.25, 'Q1\nON', ha='center', va='center', fontsize=16); axs[0].text(.7, 1.25, 'Q1\nOFF', ha='center', va='center', fontsize=16); return f

@fig('EE463/sepic_coupled_inductor')
def sepic_c():
    d = circuit(); H = 8.2; Vs(d, (0, 0), (0, H), '$V_s$'); a, b = 4.2, 5.4; W(d, (0, H), (a, H), (a, 7.2)); Lc(d, (a, 7.2), (a, 5.2), side=1 - 2); Lc(d, (b, 7.2), (b, 5.2), side=1); T(d, (a - .55, 6.2), '$L_1$', ha='right'); T(d, (b + .5, 6.2), '$L_2=L_1$', ha='left'); N(d, (a + .32, 7.15), (b - .32, 7.15)); T(d, (4.8, H + .45), '$1:1$'); W(d, (b, 7.2), (b, H), (6.6, H), (6.6, 7.9)); gnd(d, (6.6, 7.9))
    y = 3.8; W(d, (a, 5.2), (a, 4.7), (3.7, 4.7), (3.7, y)); W(d, (b, 5.2), (b, 4.7), (5.9, 4.7), (5.9, y)); Cc(d, (3.7, y), (5.9, y)); T(d, (4.8, y - .75), '$C_1$'); blade(d, (3.7, y), (3.7, 0), side=-1); Dc(d, (5.9, y), (9.4, y)); W(d, (9.4, y), (11.4, y)); Cc(d, (9.4, y), (9.4, 0), '$C_2$', (-.55, 0)); Rc(d, (11.4, y), (11.4, 0), '$R$', (-.55, 0)); W(d, (0, 0), (11.4, 0)); gnd(d, (3.7, 0)); N(d, (3.7, y), (5.9, y), (9.4, y), (9.4, 0), (3.7, 0)); return d

@fig('EE463/interleaved_buck')
def ibuck():
    d = circuit(); H = 3.8; Vs(d, (0, 0), (0, H), '$V_s$'); W(d, (0, H), (1.2, H)); y = -1.8; W(d, (1.2, H), (1.2, y))
    for Y, k in ((H, 1), (y, 2)): blade(d, (3.6, Y), (1.2, Y), side=-1 if 0 else 1 * -1); T(d, (2.6, Y - .55), f'$S_{k}$'); W(d, (3.6, Y), (4, Y)); Lc(d, (4, Y), (7.6, Y), f'$L_{k}$', (0, .6)); N(d, (4, Y))
    Dc(d, (4, 0), (4, H)); Dc(d, (4, y - 2.4), (4, y)); gnd(d, (4, 0)); gnd(d, (4, y - 2.4)); W(d, (7.6, y), (9, y), (9, H)); W(d, (7.6, H), (12.8, H)); Cc(d, (10.8, H), (10.8, 0)); Rc(d, (12.8, H), (12.8, 0)); W(d, (0, 0), (1, 0)); W(d, (1.4, 0), (8.8, 0)); W(d, (9.2, 0), (12.8, 0)); hop(d, 1.2, 0); hop(d, 9, 0); PM(d, (13.5, H - .5), (13.5, .5), '$V_o$'); N(d, (1.2, H), (4, 0), (9, H), (10.8, H), (10.8, 0)); return d
def hop(d, x, y, r=.2): W(d, *[(x - r * np.cos(t), y + r * np.sin(t)) for t in np.linspace(0, np.pi, 15)])
@fig('EE463/interleaved_boost')
def iboost():
    d = circuit(); H = 3.8; Vs(d, (0, 0), (0, H), '$V_s$'); W(d, (0, H), (1.6, H)); y = -1.8; W(d, (1.6, H), (1.6, y))
    for Y, k, b in ((H, 1, 0), (y, 2, y - 2.6)): Lc(d, (1.6, Y), (5, Y), f'$L_{k}$', (0, .6)); blade(d, (5, Y), (5, b), side=1, label=f'$S_{k}$', off=(.75, 0)); Dc(d, (5, Y), (8.6, Y)); gnd(d, (5, b)); N(d, (5, Y))
    W(d, (8.6, y), (9, y), (9, H)); W(d, (8.6, H), (12.8, H)); Cc(d, (10.8, H), (10.8, 0)); Rc(d, (12.8, H), (12.8, 0)); W(d, (0, 0), (1.4, 0)); W(d, (1.8, 0), (8.8, 0)); W(d, (9.2, 0), (12.8, 0)); hop(d, 1.6, 0); hop(d, 9, 0); PM(d, (13.5, H - .5), (13.5, .5), '$V_o$'); N(d, (1.6, H), (5, 0), (9, H), (10.8, H), (10.8, 0)); return d

@fig('EE463/interleaved_buck2')
def iwaves():
    D = .36; f, ax = waves(1, w=11.5, h=6); t = np.linspace(-.06, 3.05, 9000)
    def tri(s): p = (t - s) % 1; return np.where(p < D, -.5 + p / D, .5 - (p - D) / (1 - D))
    g = lambda s: (((t - s) % 1) < D) * 1.; i1, i2 = tri(0), tri(.5); s = i1 + i2
    ax.plot(t, 7.3 + .95 * s * 1.2, color=INK); ax.plot(t, 5 + 1.15 * i1, color=RED); ax.plot(t, 5 + 1.15 * i2, color=BLUE); ax.plot(t, 2.1 + .8 * g(.5), color=BLUE); ax.plot(t, .6 + .8 * g(0), color=RED)
    ax.annotate('', (3.15, 0), (-.06, 0), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.4, mutation_scale=15, shrinkA=0, shrinkB=0)); ax.annotate('', (-.06, 8.4), (-.06, 0), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.4, mutation_scale=15, shrinkA=0, shrinkB=0)); ax.text(3.15, -.35, '$t$', ha='center')
    q = dict(ha='right', va='center'); ax.text(-.1, 7.3, '$i_{L_1}+i_{L_2}$', **q); ax.text(-.1, 5.35, '$i_{L_1}$', color=RED, **q); ax.text(-.1, 4.6, '$i_{L_2}$', color=BLUE, **q); ax.text(-.1, 2.4, '$S_2$', color=BLUE, **q); ax.text(-.1, .9, '$S_1$', color=RED, **q)
    c = dict(ha='center', va='center', fontsize=16); ax.text(.18, .95, 'closed', **c); ax.text(.68, .95, 'open', **c); ax.text(.68, 2.45, 'closed', **c); ax.text(.22, 2.45, 'open', **c)
    for x in (.5, .5 + D, 1, 1 + D): ax.plot([x, x], [0, 8.1], color=GREY, lw=1.2, ls=(0, (4, 4)), zorder=0)
    ax.set_xlim(-.4, 3.2); ax.set_ylim(-.5, 8.6); return f

"""EE463/07 Review of DC/DC converters: circuits"""
from A11_lib import *

@fig('EE463/ESR')
def esr():
    d = circuit(); W(d, (0, 0), (1.6, 0)); Cc(d, (1.6, 0), (3.6, 0)); W(d, (3.6, 0), (5.4, 0)); Rc(d, (5.4, 0), (8, 0)); W(d, (8, 0), (9.6, 0)); arrow(d, (.1, .55), (1.4, .55), color=RED); T(d, (.75, 1), r'$\Delta i_C$', RED)
    T(d, (2.6, .85), '$C$'); T(d, (6.7, .7), '$r_C$'); PM(d, (1.3, -.45), (3.9, -.45), r'$\Delta V_{o,C}$', at=(2.6, -.95)); PM(d, (5.2, -.45), (8.6, -.45), r'$\Delta V_{o,ESR}$', at=(6.7, -.95)); return d

@fig('EE463/sync_buck3')
def sync():
    d = circuit(); H = 4.4; Vs(d, (0, 0), (0, H)); g = mos(d, (0, H), (3.6, H), side=-1); T(d, (1.8, H + .55), '$S_1$'); x = 4.4; W(d, (3.6, H), (x, H)); g = mos(d, (x, 3.4), (x, 1), side=-1); T(d, (x + .3, 2.2), '$S_2$', ha='left'); W(d, (x, H), (x, 3.4)); W(d, (x, 1), (x, 0))
    W(d, (x, 3.2), (x + 1.4, 3.2)); W(d, (x, 1.2), (x + 1.4, 1.2)); Dc(d, (x + 1.4, 1.2), (x + 1.4, 3.2)); Lc(d, (x, H), (x + 4.2, H)); W(d, (x + 4.2, H), (x + 6, H)); Cc(d, (x + 4.2, H), (x + 4.2, 0)); Rc(d, (x + 6, H), (x + 6, 0)); W(d, (0, 0), (x + 6, 0)); N(d, (x, H), (x, 3.2), (x, 1.2), (x, 0), (x + 4.2, H), (x + 4.2, 0)); return d

@fig('EE463/boost_on_off')
def boost_states():
    d = circuit()
    for x0, on in ((0, True), (10.6, False)):
        H = 3; open_term(d, (x0, H)); open_term(d, (x0, 0)); PM(d, (x0, H - .45), (x0, .45), '$V_d$'); Lc(d, (x0, H), (x0 + 3, H)); PM(d, (x0 + .75, H - .5), (x0 + 2.25, H - .5), '$v_L$'); arrow(d, (x0 + 1, H + .6), (x0 + 2, H + .6), color=RED); T(d, (x0 + 1.5, H + 1), '$i_L$', RED)
        xc, xr = x0 + 4.4, x0 + 6.3
        if on: W(d, (x0 + 3, H), (x0 + 3, 0)); N(d, (x0 + 3, 0)); W(d, (xc, H), (xr, H))
        else: W(d, (x0 + 3, H), (xr, H)); N(d, (xc, H))
        W(d, (x0, 0), (xr, 0)); Cc(d, (xc, H), (xc, 0)); Rc(d, (xr, H), (xr, 0)); N(d, (xc, 0)); PM(d, (xr + .75, H - .45), (xr + .75, .45), '$V_o$'); T(d, (x0 + 3.1, -.8), '(a) switch on' if on else '(b) switch off')
    return d

@fig('EE463/buck_boost', 'EE464/buck_boost')
def bb():
    d = circuit(); H = 5; W(d, (0, H), (2.6, H)); W(d, (0, 0), (8.4, 0)); open_term(d, (0, H)); open_term(d, (0, 0)); PM(d, (0, H - .5), (0, .5), '$V_d$'); blade(d, (2.6, H), (2.6, 2.7), arc=False, side=-1); arrow(d, (.8, H + .4), (2, H + .4), color=RED); T(d, (1.4, H + .8), '$i_d$', RED); x = 2.6
    Lc(d, (x, 2.7), (x, 0), '$L$', (.0, 0)) if 0 else Lc(d, (x, 2.7), (x, 0)); T(d, (x + .45, .5), '$L$', ha='left'); PM(d, (x - .8, 2.3), (x - .8, .45), '$v_L$'); arrow(d, (x + .6, 2.2), (x + .6, 1.3), color=RED); T(d, (x + .8, 1.75), '$i_L$', RED, ha='left')
    Dc(d, (x + 3.2, 2.7), (x, 2.7)); W(d, (x + 3.2, 2.7), (8.4, 2.7)); Cc(d, (x + 3.2, 2.7), (x + 3.2, 0), '$C$', (-.55, 0)); Rc(d, (8.4, 2.7), (8.4, 0), '$R$', (.45, 0)); PM(d, (7.3, .45), (7.3, 2.3), '$V_o$'); arrow(d, (6.6, -.4), (7.8, -.4), color=RED); T(d, (7.2, -.85), '$i_o$', RED); N(d, (x, 2.7), (x, 0), (x + 3.2, 2.7), (x + 3.2, 0)); return d

@fig('EE463/buck_boost_1')
def bb1():
    d = circuit(); H = 4.2; Vs(d, (0, 0), (0, H), '$V_s$'); W(d, (0, H), (3, H)); cur(d, (1.3, H), (1, 0), '$I_s$', (0, .5)); W(d, (3, H), (3, 3.1)); cur(d, (3, 3.65), (0, -1), '$I_L$', (.3, 0), ha='left'); Lc(d, (3, 3.1), (3, 0)); T(d, (3.45, 1.55), '$L$', ha='left'); T(d, (2.55, 2.55), '+', BLUE); T(d, (2.55, .55), '\u2212', BLUE)
    x = 6.4; W(d, (0, 0), (9.4, 0)); W(d, (x, H), (9.4, H)); Cc(d, (x, H), (x, .5)); W(d, (x, .5), (x, 0)); cur(d, (x, .75), (0, -1), '$I_C$', (.3, 0), ha='left'); T(d, (x + .55, 2.35), '$C$', ha='left'); PM(d, (x - .55, 1.5), (x - .55, 3.2), '$V_C$', at=(x - .8, 2.35)); load(d, 9.4, 0, H); PM(d, (10.7, .6), (10.7, H - .6), '$V_o$'); N(d, (3, 0), (x, 0)); return d

@fig('EE463/buck_boost_2')
def bb2():
    d = circuit(); H = 4.2; Vs(d, (0, 0), (0, H), '$V_s$'); W(d, (0, H), (1.2, H)); d.add(elm.Dot(open=True).at((1.25, H))); x = 6.4; W(d, (3, H), (9.4, H)); W(d, (3, H), (3, 3.1)); cur(d, (3, 3.65), (0, -1)); Lc(d, (3, 3.1), (3, 0)); T(d, (3.45, 1.55), '$L$', ha='left'); W(d, (0, 0), (9.4, 0)); W(d, (x, H), (x, 3.2)); cur(d, (x, 3.35), (0, 1)); Cc(d, (x, 3.2), (x, 0), '$C$', (.55, 0)); load(d, 9.4, 0, H); PM(d, (10.7, .6), (10.7, H - .6), '$V_o$'); N(d, (3, 0), (x, 0), (x, H)); return d

@fig('EE463/non_inverting_buck_boost')
def nibb():
    d = circuit(); H = 4.2; Vs(d, (0, 0), (0, H), '$V_s$'); W(d, (0, H), (1, H)); cur(d, (.75, H), (1, 0), '$I_s$', (0, .5)); mos(d, (1, H), (3.6, H), side=-1); T(d, (2.3, H + .5), '$Q_1$'); W(d, (3.6, H), (4, H)); Dc(d, (4, 0), (4, H)); Lc(d, (4, H), (7.4, H), '$L$', (0, .6)); mos(d, (7.4, H), (7.4, 0), side=-1, dot=True); T(d, (7.7, 2.1), '$S\\ (Q_2)$', ha='left')
    Dc(d, (7.4, H), (10.2, H), '$D$', (0, -.65)); Cc(d, (10.2, H), (10.2, 0), '$C$', (.5, 0)); W(d, (10.2, H), (12.6, H)); load(d, 12.6, 0, H); PM(d, (13.9, H - .6), (13.9, .6), '$V_o$'); W(d, (0, 0), (12.6, 0)); N(d, (4, H), (4, 0), (7.4, H), (7.4, 0), (10.2, H), (10.2, 0)); return d

@fig('EE463/4_switch')
def four():
    d = circuit(); H = 4; Vs(d, (0, 0), (0, H)); mos(d, (0, H), (3.4, H), side=-1); T(d, (1.05, H - .6), '$Q_1$', ha='right'); PM(d, (.7, H + .5), (2.7, H + .5), '$v_{Q1}$'); W(d, (3.4, H), (4.2, H)); cur(d, (3.35, H), (1, 0), '$i_{Q1}$', (-.05, -.55)); mos(d, (4.2, H), (4.2, 0), side=-1); T(d, (4.5, 2), '$Q_2$', ha='left')
    W(d, (4.2, H), (5.6, H)); cur(d, (5, H), (1, 0), '$i_L$', (0, .5)); Lc(d, (5.6, H), (8, H), '$L$', (0, .6)); W(d, (8, H), (8.8, H)); mos(d, (8.8, H), (8.8, 0), side=-1); T(d, (9.1, 2), '$Q_3$', ha='left'); mos(d, (12, H), (8.8, H), side=1); T(d, (10.4, H + .5), '$Q_4$')
    W(d, (12, H), (14, H)); Cc(d, (12.6, H), (12.6, 0), '$C$', (-.55, 0)); Rc(d, (14, H), (14, 0), '$R$', (-.55, 0)); PM(d, (14.7, H - .4), (14.7, .4), '$V$'); W(d, (0, 0), (14, 0)); N(d, (4.2, H), (4.2, 0), (8.8, H), (8.8, 0), (12.6, H), (12.6, 0)); return d

@fig('EE463/input_output_noise')
def noise():
    d = circuit(fontsize=16, s=.8); tri = [(0, 1.1), (.55, 1.6), (1.1, 1.1), (1.65, 1.6), (2.2, 1.1)]
    ramp = [(0, 0), (0, .9), (.55, 1.6), (.55, 0), (1.1, 0), (1.1, .9), (1.65, 1.6), (1.65, 0), (2.2, 0)]; fall = [(0, 0), (.55, 0), (.55, 1.6), (1.1, .9), (1.1, 0), (1.65, 0), (1.65, 1.6), (2.2, .9), (2.2, 0)]
    def plotw(x, y, pts, name, color, good):
        W(d, *[(x + a, y + b) for a, b in pts], color=color, lw=2.6); arrow(d, (x, y), (x + 2.7, y)); arrow(d, (x, y), (x, y + 2.2)); T(d, (x - .15, y + 2.1), name, color, ha='right'); T(d, (x + 2.95, y), '$t$'); T(d, (x + 1.1, y - .5), 'Low noise' if good else 'Noisy', GREEN if good else RED)
    for k, (name, ig, irc) in enumerate((('Buck', ramp, tri), ('Boost', tri, fall), ('Buck-boost', ramp, fall))):
        y = -5.1 * k; H = 3; x = 5; plotw(0, y + .3, ig, '$i_g$', RED, k == 1); plotw(16.2, y + .3, irc, '$i_{RC}$', BLUE, k == 0)
        d.add(elm.Battery().endpoints((x, y), (x, y + H))); T(d, (x - .5, y + 1.5), '$v_g$', ha='right'); W(d, (x, y), (x + 8.4, y)); W(d, (x, y + H), (x + .7, y + H)); arrow(d, (x + .1, y + H + .4), (x + 1, y + H + .4), color=RED); T(d, (x + .55, y + H + .9), '$i_g$', RED); a, b, c, e = x + .7, x + 3.2, x + 6, x + 7.9
        if k == 1: Lc(d, (a, y + H), (b, y + H), '$L$', (0, -.5)); mos(d, (b, y + H), (b, y), side=-1); T(d, (b + .25, y + 1.5), '$S$', ha='left'); Dc(d, (b, y + H), (c, y + H), '$D$', (-.1, -.7))
        else:
            mos(d, (a, y + H), (b, y + H), side=-1, gate=1); T(d, (a + .25, y + H - .6), '$S$')
            if k == 0: Dc(d, (b, y), (b, y + H), '$D$', (.5, 0)); Lc(d, (b, y + H), (c, y + H), '$L$', (0, -.5))
            else: Lc(d, (b, y + H), (b, y), '$L$', (-.5, 0)); Dc(d, (c, y + H), (b, y + H), '$D$', (0, -.7))
        T(d, (c + .1, y + H + 1.05), '$i_{RC}$', BLUE); arrow(d, *([(c - .4, y + H + .4), (c + .6, y + H + .4)][::-1 if k == 2 else 1]), color=BLUE)
        W(d, (c, y + H), (x + 8.4, y + H)); Cc(d, (c + .4, y + H), (c + .4, y), '$C$', (-.5, 0)); Rc(d, (x + 8.4, y + H), (x + 8.4, y), '$R_L$', (-.42, 0)); up, dn = (y + H - .75, y + .75); up, dn = (dn, up) if k == 2 else (up, dn); T(d, (c + .7, up), '+'); T(d, (c + .7, dn), '\u2212')
        PM(d, (x + 9, up), (x + 9, dn), '$v_o$', INK); N(d, (b, y + H), (b, y), (c + .4, y + H), (c + .4, y)); T(d, (x + 4.2, y - .5), name)
    return d

@fig('EE463/A11_pv_system')
def pv():
    f, ax = canvas(11.5, 5.4, (0, 14.6), (-.4, 6.6)); ax.add_patch(Polygon([(.4, 3.4), (2.6, 3.4), (3, 6), (.8, 6)], fc='#dbe6f5', ec=INK, lw=2))
    for k in (1, 2, 3): ln(ax, (.4 + 2.2 * k / 4, 3.4), (.8 + 2.2 * k / 4, 6), lw=1.2)
    for k in (1, 2): ln(ax, (.4 + .4 * k / 3, 3.4 + 2.6 * k / 3), (2.6 + .4 * k / 3, 3.4 + 2.6 * k / 3), lw=1.2)
    tx(ax, 1.6, 2.85, 'PV array'); box(ax, 5.6, 3.4, 3.4, 2.6, 'DC/DC\nconverter'); box(ax, 11.2, 3.4, 3, 2.6, 'DC load,\nbattery or\ninverter')
    for y, s in ((5.5, '+'), (3.9, '\u2212')): ln(ax, (2.92 if s == '+' else 2.68, y), (5.6, y)); ln(ax, (9, y), (11.2, y)); tx(ax, 5.35, y - .3, s, BLUE); tx(ax, 9.3, y - .3, s, BLUE)
    vec(ax, (4.3, 5.5), (4.7, 5.5), color=RED); tx(ax, 4.45, 5.95, '$i_{pv}$', RED); tx(ax, 5.1, 4.7, '$v_{pv}$', BLUE); tx(ax, 9.7, 4.7, '$V_{dc}$', BLUE); vec(ax, (9.9, 5.5), (10.4, 5.5), color=RED); tx(ax, 10.1, 5.95, '$i_{dc}$', RED)
    box(ax, 5.6, .2, 3.4, 1.7, 'MPPT\ncontrol'); wire(ax, (3.7, 5.5), (3.7, 1.5), (5.6, 1.5), color=RED, lw=1.8, head=True); dot(ax, (3.7, 5.5), color=RED); wire(ax, (4.4, 3.9), (4.4, .6), (5.6, .6), color=BLUE, lw=1.8, head=True); dot(ax, (4.4, 3.9), color=BLUE); tx(ax, 3.5, 1.1, 'measured\n$i_{pv},\\ v_{pv}$', ha='right'); wire(ax, (7.3, 1.9), (7.3, 3.4), lw=2, head=True); tx(ax, 7.5, 2.62, 'duty cycle $D$', ha='left'); return f

@fig('EE463/A11_lc_filter')
def lc_filter():
    f, (a, b) = plt.subplots(2, 1, figsize=(8, 7.4), gridspec_kw=dict(height_ratios=[1, 1.75], hspace=.22)); a.axis('off'); a.set_xlim(0, 10); a.set_ylim(-.35, 3.1); a.set_aspect('equal')
    y = 2.4; u = np.linspace(0, 1, 121); ln(a, (1.4, y), (3, y), *[(3 + 2 * z, y + .3 * abs(np.sin(4 * np.pi * z))) for z in u], (8.4, y)); ln(a, (6.6, y), (6.6, 1.55)); ln(a, (6.6, 1.35), (6.6, .5)); [ln(a, (6.2, q), (7, q), lw=2.6) for q in (1.55, 1.35)]; [ln(a, (6.6 - w, q), (6.6 + w, q)) for w, q in ((.35, .5), (.22, .37), (.09, .24))]; dot(a, (6.6, y)); [a.plot(x, y, 'o', mfc='white', mec=INK, ms=9, mew=1.8, zorder=5) for x in (1.4, 8.4)]; tx(a, 1.1, y, 'IN', ha='right'); tx(a, 8.7, y, 'OUT', ha='left'); tx(a, 4, y - .4, '$L$'); tx(a, 7.2, 1.45, '$C$', ha='left')
    w = np.logspace(-1.3, 1.5, 900); G = lambda z: 20 * np.log10(abs(1 / (1 - w ** 2 + 2j * z * w))); b.semilogx(w, G(.35), color=RED); b.semilogx(w, G(.06), color=RED, lw=1.8, ls=(0, (4, 3))); b.set_ylim(-60, 27); b.set_xlim(w[0], w[-1]); b.spines[['top', 'right']].set_visible(False); b.set_xticks([.1, 1, 10], ['$0.1f_c$', '$f_c$', '$10f_c$']); b.minorticks_off(); b.set_yticks([-40, -20, 0, 20]); b.grid(color=SOFT, lw=1.2); b.set_ylabel('$|V_{out}/V_{in}|$ (dB)'); b.set_xlabel('frequency (log scale)')
    q = dict(arrowstyle='-|>', color=INK, lw=1.2, mutation_scale=14); b.annotate('resonant peak\n(low damping)', (1.06, 16), (3, 18), ha='left', va='center', arrowprops=q); b.annotate('\u221240 dB/decade', (5, -28), (7, -14), ha='left', va='center', arrowprops=q); return f

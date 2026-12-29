from kit import *
# EE361/22: step-up converter. Example of the live page: 50 V to 100 V, 5 A, 100 uH, 50 kHz, with 100 uF
def _clean(a): a.spines[:].set_visible(False); a.set_xticks([]); a.set_yticks([])

@fig('EE361/B05_boost_volt_second')
def boost_volt_second():
    """volt-second balance of the boost converter"""
    D = .4; t = np.linspace(0, 2, 8001); on = t % 1 < D; on[-1] = False; v = np.where(on, .6, -.6 * D / (1 - D)); p = t % 1; i = np.where(on, p / D, (1 - p) / (1 - D)) - .5; i[-1] = -.5
    f, (a, b) = plt.subplots(2, 1, figsize=(8, 7), gridspec_kw=dict(hspace=.35)); [_clean(q) for q in (a, b)]; lo = v.min()
    a.plot(t, v, color=BLUE); shade(a, t, np.maximum(v, 0), color=BLUE, alpha=.2); shade(a, t, np.minimum(v, 0), color=RED, alpha=.2); axis(a, '$v_L$', '$t$', x=(0, 2), y=(lo, .78)); ymark(a, .6, '$V_d$'); ymark(a, lo, '$V_d-V_o$')
    a.text(D / 2, .3, 'A', ha='center', va='center', fontsize=22, color=BLUE); a.text((1 + D) / 2, lo / 2, 'B', ha='center', va='center', fontsize=22, color=RED); a.text(1.7, .3, 'A = B', ha='center', va='center', fontsize=20)
    b.plot(t, 1.6 + .8 * i, color=RED); b.plot([0, 2], [1.6, 1.6], color=GREY, lw=1.6, ls=(0, (6, 4))); axis(b, '$i_L$', '$t$', x=(0, 2), y=(0, 2)); ymark(b, 1.6, '$I_d$'); b.text(.2, .75, '$\\frac{V_d}{L}$', color=RED, ha='center', fontsize=21); b.text(.7, .75, '$\\frac{V_d-V_o}{L}$', color=RED, ha='center', fontsize=21)
    for q, h in ((a, .6), (b, 2.)): [q.plot([x, x], [lo if q is a else 0, h], color=GREY, lw=1.1, ls=(0, (4, 4)), zorder=0) for x in (D, 1)]
    for x0, x1, n in ((0, D, '$DT_s$'), (D, 1, '$(1-D)T_s$')): b.annotate('', (x1, -.22), (x0, -.22), arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=1.2, mutation_scale=11, shrinkA=0, shrinkB=0), annotation_clip=False); b.text((x0 + x1) / 2, -.3, n, ha='center', va='top')
    return f

@fig('EE361/B05_boost_ripple')
def boost_ripple():
    """inductor current, diode current and output ripple, computed"""
    Vd, Vo, Io, L, C, fs = 50, 100, 5, 100e-6, 100e-6, 50e3; D = 1 - Vd / Vo; T = 1 / fs; t = np.linspace(0, 2 * T, 8001); p = (t / T) % 1; on = p < D; on[-1] = False; di = Vd * D * T / L; Id = Io / (1 - D); i = Id + di * (np.where(on, p / D, (1 - p) / (1 - D)) - .5); i[-1] = Id - di / 2; iD = np.where(on, 0, i); v = np.cumsum(iD - Io) * (t[1] - t[0]) / C; v -= v[:4000].mean(); print('dI', di, 'dV', np.ptp(v), 'formula', Io * D * T / C)
    f, axs = plt.subplots(3, 1, figsize=(8, 7.6), sharex=True, gridspec_kw=dict(hspace=.2)); u = t * 1e6
    for a, y, c, n in zip(axs, (i, iD, v), (RED, PURPLE, BLUE), ('$i_L$ (A)', '$i_D$ (A)', '$v_o-V_o$ (V)')): a.plot(u, y, color=c); a.spines[['top', 'right']].set_visible(False); a.grid(color=SOFT); a.set_axisbelow(True); a.set_xlim(0, 40); a.set_ylabel(n, color=c)
    axs[0].axhline(Id, color=GREY, lw=1.4, ls=(0, (6, 4))); axs[1].axhline(Io, color=GREY, lw=1.4, ls=(0, (6, 4))); axs[0].set_ylim(0, 14); axs[1].set_ylim(0, 14); axs[2].set_ylim(-.4, .4); axs[0].text(25, 7.6, '$I_d$ = 10 A', color=INK, ha='center', va='top'); axs[1].text(25, 5.6, '$I_o$ = 5 A', ha='center', va='bottom'); axs[2].set_xlabel('Time (µs)'); shade(axs[1], u, iD, color=PURPLE)
    f.align_ylabels(axs); return f

@fig('EE361/B05_prius')
def prius():
    """voltage and current along the drive of the hybrid car at 50 kW"""
    f, a = canvas(13, 4.2, (0, 26), (0, 8.4)); y = 4
    for x, w, n, c in ((.2, 4, 'Battery', INK), (9, 3.6, 'Boost\n$D$ = 0.69', RED), (17.6, 3.4, 'Inverter', INK)): box(a, x, y - 1.5, w, 3, n, color=c, fontsize=21)
    a.add_patch(Circle((24.2, y), 1.5, fc='white', ec=INK, lw=2)); a.text(24.2, y, 'M', ha='center', va='center', fontsize=24)
    for x0, x1, lw, v, i in ((4.2, 9, 8, '200 V', '250 A'), (12.6, 17.6, 2.5, '650 V', '77 A')):
        for s in (-.9, .9): a.plot([x0, x1], [y + s] * 2, color=INK, lw=lw, solid_capstyle='butt', zorder=0)
        a.text((x0 + x1) / 2, y + 2.3, v, color=BLUE, ha='center', va='center', fontsize=25); a.text((x0 + x1) / 2, y - 2.3, i, color=RED, ha='center', va='center', fontsize=25)
    [a.plot([21, 22.9], [y + s, y + s], color=INK, lw=2, zorder=0) for s in (-.55, 0, .55)]; a.text(13, .35, '50 kW everywhere (no losses)', color=ORANGE, ha='center', va='center', fontsize=21); return f

@fig('EE361/B05_boost_gain')
def boost_gain():
    """gain and efficiency of the boost converter with winding resistance"""
    f, (a, b) = plt.subplots(2, 1, figsize=(7.8, 7.4), sharex=True, gridspec_kw=dict(hspace=.14, height_ratios=[1.35, 1])); D = np.linspace(0, .9999, 4000); a.plot(D, 1 / (1 - D), color=BLUE, ls=(0, (6, 4)), label='ideal $1/(1-D)$')
    for k, c, n in ((.0025, ORANGE, '0.25 %'), (.01, RED, '1 %'), (.04, PURPLE, '4 %')):
        e = 1 / (1 + k / (1 - D)**2); M = e / (1 - D); a.plot(D, M, color=c, label='$r_L/R$ = ' + n); b.plot(D, 100 * e, color=c); m = M.argmax(); print(n, 'max', M[m], 'at', D[m], 'eta', e[m], 'eta at .5', 1 / (1 + 4 * k)); a.plot(D[m], M[m], 'o', color=c, ms=8); b.plot(D[m], 100 * e[m], 'o', color=c, ms=8)
    a.legend(loc='upper left', frameon=False, fontsize=16, borderpad=0, labelspacing=.25); a.set_ylim(0, 11); a.set_ylabel('$V_o/V_d$'); b.set_ylabel('Efficiency (%)'); b.set_xlabel('Duty cycle $D$'); b.set_ylim(0, 105); a.set_xlim(0, 1)
    b.axhline(50, color=GREY, lw=1.3, ls=(0, (4, 4))); b.text(.02, 46, 'highest voltage: always 50 %', color=INK, va='top')
    for q in (a, b): q.spines[['top', 'right']].set_visible(False); q.grid(color=SOFT); q.set_axisbelow(True)
    return f

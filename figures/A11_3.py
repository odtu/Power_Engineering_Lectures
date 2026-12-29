"""EE463/07 Review of DC/DC converters: waveforms, limits of continuous conduction, ripple"""
from A11_lib import *

def vl_il(w, h, D, d1, vp, vn, pk, ylab, texts, tend=1.18, il0=None):
    """inductor voltage and current over one period Ts = 1: on for D, current down to zero after d1, then zero until 1"""
    f, ax = plt.subplots(figsize=(w, h)); ax.spines[:].set_visible(False); ax.set_xticks([]); ax.set_yticks([])
    p = [(0, vp), (D, vp), (D, vn), (D + d1, vn)] + ([(D + d1, 0), (1, 0)] if D + d1 < 1 else []) + [(1, vp), (tend, vp)]
    ax.plot(*zip(*p), color=BLUE); ax.plot([0, D, D + d1, 1, tend - .03], [0, pk, 0, 0, pk * (tend - .03 - 1) / D], color=RED); return f, ax
def bars(ax, xs, y0, y1):
    for x in xs: ax.plot([x, x], [y0, y1], color=GREY, lw=1.1, ls=(0, (4, 4)), zorder=0)

@fig('EE463/buck_dcm_boundary')
def b1():
    D, Vd = .6, 1; Vo = D; f, ax = vl_il(10, 6, D, 1 - D, Vd - Vo, -Vo, .22, '', None, 1.32); axis(ax, '', '$t$', x=(0, 1.45), y=(-1.12, .62)); ax.text(-.02, 0, '0', ha='right', va='center')
    ax.text(.26, .42, '$v_L$', color=BLUE, ha='center', va='bottom'); ax.text(D + .02, .42, '$(V_d-V_o)$', color=BLUE, va='bottom'); ax.text(1.02, -Vo, '$(-V_o)$', color=BLUE, va='center'); ax.text(.84, .15, '$i_L$', color=RED); ax.annotate('$i_{L,peak}$', (D, .22), (.33, .27), color=RED, ha='center', va='center', arrowprops=dict(arrowstyle='-|>', color=RED, lw=1.2, mutation_scale=13))
    ax.plot([0, 1.4], [.11, .11], color=RED, lw=1.3, ls=(0, (5, 4))); ax.annotate('$I_{LB}=I_{oB}$', (1.36, .2), ha='center', va='bottom', color=RED)
    for y, z in ((.24, .11), (-.13, 0)): ax.annotate('', (1.36, z), (1.36, y), arrowprops=dict(arrowstyle='-|>', color=RED, lw=1.3, mutation_scale=12, shrinkA=0, shrinkB=0))
    bars(ax, (0, D, 1), -1.12, 0); dim(ax, 0, D, -.78, '$t_{on}$'); dim(ax, D, 1, -.78, '$t_{off}$'); dim(ax, 0, 1, -1.05, '$T_s$'); return f

@fig('EE463/buck_dcm')
def b2():
    D, d1, Vd = .56, .3, 1; Vo = D / (D + d1); pk = .62; f, ax = vl_il(10, 6, D, d1, Vd - Vo, -Vo, pk, '', None, 1.2); axis(ax, '', '$t$', x=(0, 1.32), y=(-1.45, .7)); IL = pk * (D + d1) / 2; ax.text(-.02, 0, '0', ha='right', va='center')
    vp = Vd - Vo; ax.text(.1, vp + .02, '$v_L$', color=BLUE, ha='center', va='bottom'); ax.text(D, pk + .02, '$i_{L,peak}$', color=RED, ha='center', va='bottom'); ax.text(.74, .32, '$i_L$', color=RED); ax.plot([0, 1.27], [IL, IL], color=RED, lw=1.3, ls=(0, (5, 4))); ax.text(1.27, IL + .03, '$I_L=I_o$', color=RED, ha='center', va='bottom')
    q = dict(arrowstyle='<|-|>', color=BLUE, lw=1.2, mutation_scale=12, shrinkA=0, shrinkB=0); ax.annotate('', (.46, vp), (.46, 0), arrowprops=q); ax.text(.445, .06, '$V_d-V_o$', color=BLUE, ha='right', va='center', fontsize=15) ; ax.annotate('', (.72, 0), (.72, -Vo), arrowprops=q); ax.text(.74, -.35, '$V_o$', color=BLUE, va='center')
    bars(ax, (0, D, D + d1, 1), -1.42, 0); dim(ax, 0, D, -1.0, '$DT_s$'); dim(ax, D, D + d1, -1.0, r'$\Delta_1T_s$'); dim(ax, D + d1, 1, -1.0, r'$\Delta_2T_s$'); dim(ax, 0, 1, -1.33, '$T_s$'); return f

@fig('EE463/boost_boundary')
def o1():
    D, Vd = .59, 1; Vo = Vd / (1 - D); s = .4; f, ax = vl_il(9.5, 6.2, D, 1 - D, Vd * s, (Vd - Vo) * s, .62, '', None, 1.38); axis(ax, '', '$t$', x=(0, 1.42), y=(-1.12, .85)); ax.text(-.02, 0, '0', ha='right', va='center')
    ax.text(.12, .42, '$v_L$', color=BLUE, ha='center', va='bottom'); ax.text(D, .65, '$i_{L,peak}$', color=RED, ha='center', va='bottom'); ax.text(.79, .36, '$i_L$', color=RED); ax.plot([0, 1.38], [.31, .31], color=RED, lw=1.3, ls=(0, (5, 4))); ax.annotate('$I_L=I_{LB}$', (1.3, .31), (1.24, .74), color=RED, ha='center', va='center', arrowprops=dict(arrowstyle='-|>', color=RED, lw=1.2, mutation_scale=13))
    bars(ax, (0, D, 1), -1.1, 0); dim(ax, 0, D, -.78, '$t_{on}$'); dim(ax, D, 1, -.78, '$t_{off}$'); dim(ax, 0, 1, -1.05, '$T_s$'); return f

@fig('EE463/boost_dcm')
def o2():
    D, d1, Vd = .6, .3, 1; Vo = Vd * (D + d1) / d1; s = .4; f, ax = vl_il(9.5, 6.4, D, d1, Vd * s, (Vd - Vo) * s, .6, '', None, 1.22); axis(ax, '', '$t$', x=(0, 1.3), y=(-1.45, .7)); ax.text(-.02, 0, '0', ha='right', va='center')
    ax.text(.12, .42, '$v_L$', color=BLUE, ha='center', va='bottom'); ax.text(.76, .33, '$i_L$', color=RED); ax.annotate('', (.48, .4), (.48, 0), arrowprops=dict(arrowstyle='<|-|>', color=BLUE, lw=1.2, mutation_scale=12, shrinkA=0, shrinkB=0)); ax.text(.495, .14, '$V_d$', color=BLUE, va='center'); ax.text(.915, -.72, '$(V_d-V_o)$', color=BLUE, va='center', bbox=dict(fc='white', ec='none', pad=1), zorder=3)
    bars(ax, (0, D, D + d1, 1), -1.42, 0); dim(ax, 0, D, -1.05, '$DT_s$'); dim(ax, D, D + d1, -1.05, r'$\Delta_1T_s$'); dim(ax, D + d1, 1, -1.05, r'$\Delta_2T_s$'); dim(ax, 0, 1, -1.36, '$T_s$'); return f

def cons(ax, x, y, s): ax.text(x, y, s, ha='center', va='center', bbox=dict(fc='white', ec=INK, lw=1.4, pad=6))
@fig('EE463/buck_dcm_boundary2')
def lim1():
    f, ax = plot(8.4, 5.2, grid=False); D = np.linspace(0, 1, 300); ax.plot(D, 4 * D * (1 - D), color=RED); ax.set_xlim(0, 1.12); ax.set_ylim(0, 1.5); ax.set_xticks([.5, 1], ['0.5', '1.0']); ax.set_yticks([0], ['0']); ax.set_xlabel('$D$', loc='right'); ax.set_ylabel('$I_{LB}=I_{oB}$', rotation=0, loc='top', labelpad=-45); ax.yaxis.set_label_coords(.01, 1.0); ax.yaxis.label.set_ha('left')
    ax.plot([.5, .62], [1, 1], color=GREY, lw=1.3, ls=(0, (5, 4))); ax.text(.63, 1.04, r'$I_{LB,max}=\dfrac{T_sV_d}{8L}$', va='center', fontsize=19); ax.plot([.5, .5], [0, 1], color=GREY, lw=1.1, ls=(0, (5, 4))); cons(ax, .62, 1.38, '$V_d$ = constant'); return f

@fig('EE463/boost_boundary2')
def lim2():
    f, ax = plot(9.6, 6, grid=False); D = np.linspace(0, 1, 400); lb = D * (1 - D) / 2; ob = lb * (1 - D); ax.plot(D, lb, color=RED); ax.plot(D, ob, color=BLUE); ax.set_xlim(0, 1.12); ax.set_ylim(0, .165); ax.set_xticks([0, .25, .5, .75, 1], ['0', '0.25', '0.5', '0.75', '1.0']); ax.set_yticks([]); ax.set_xlabel('$D$', loc='right')
    g = dict(color=GREY, lw=1.2, ls=(0, (5, 4))); ax.plot([.5, .5], [0, .125], **g); ax.plot([1 / 3, 1 / 3], [0, 2 / 27], **g); ax.plot([.5, .76], [.125, .125], **g); ax.text(.77, .1265, r'$I_{LB,max}=\dfrac{T_sV_o}{8L}$', va='center', color=RED); ax.annotate(r'$\left(\frac{1}{3}\right)$', (1 / 3, 0), (0, -30), textcoords='offset points', ha='center', va='top', fontsize=20)
    ax.text(.5, .098, r'$I_{oB,max}=\dfrac{0.074\,T_sV_o}{L}$', color=BLUE, fontsize=16, ha='center', va='center', bbox=dict(fc='white', ec='none', pad=1), zorder=3); ax.plot([1 / 3, .4], [2 / 27, .087], color=BLUE, lw=1)
    note(ax, '$I_{LB}$', (.86, .0602), (.94, .078), RED); note(ax, '$I_{oB}$', (.7, .0315), (.77, .047), BLUE); cons(ax, .2, .152, '$V_o$ = constant'); return f

@fig('EE463/buck_cm_dcm')
def map1():
    f, ax = plot(9.6, 6.2, r'$I_o\,/\,I_{LB,max}$', ''); x = np.linspace(0, 2, 900)
    for D in (.1, .3, .5, .7, .9, 1): b = 4 * D * (1 - D); y = np.where(x < b, D * D / (D * D + x / 4), D); ax.plot(x, y, color=BLUE); ax.text(1.88, D + .008, ('$D=1.0$' if D == 1 else f'{D}'), ha='center', va='bottom', fontsize=16)
    d = np.linspace(0, 1, 300); ax.plot(4 * d * (1 - d), d, color=RED, ls=(0, (5, 4)), lw=2.2); ax.text(.42, .33, 'Discontinuous', ha='center', va='center', color=RED, bbox=dict(fc='white', ec='none', pad=1)); ax.set_xlim(0, 2.05); ax.set_ylim(0, 1.16); ax.set_yticks([0, .25, .5, .75, 1]); ax.set_xticks([0, .5, 1, 1.5, 2]); ax.set_ylabel(r'$\dfrac{V_o}{V_d}$', rotation=0, labelpad=20)
    cons(ax, .55, 1.11, '$V_d$ = constant'); ax.text(1.3, 1.12, r'$I_{LB,max}=\dfrac{T_sV_d}{8L}$', ha='center', va='center'); return f

@fig('EE463/buck_cm_dcm_contant_vo')
def map2():
    f, ax = plot(9.6, 6.4, r'$I_o\,/\,I_{LB,max}$', ''); x = np.linspace(0, 1.3, 900)
    for r in (1.25, 2, 5): D = 1 / r; ax.plot(x, np.where(x < 1 - D, D * np.sqrt(x / (1 - D)), D), color=BLUE); ax.text(1.12, D + .015, rf'$V_d/V_o={r:g}$', ha='center', va='bottom', fontsize=17)
    ax.plot([0, 1], [1, 0], color=RED, ls=(0, (5, 4)), lw=2.2); ax.text(.5, .3, 'Discontinuous', ha='center', va='center', color=RED); ax.set_xlim(0, 1.36); ax.set_ylim(0, 1.16); ax.set_xticks([0, .25, .5, .75, 1, 1.25]); ax.set_yticks([0, .25, .5, .75, 1]); ax.set_ylabel('$D$', rotation=0, labelpad=16); cons(ax, .45, 1.05, '$V_o$ = constant'); ax.text(1.05, 1.05, r'$I_{LB,max}=\dfrac{T_sV_o}{2L}$', ha='center', va='center'); return f

@fig('EE463/boost_dcm2')
def map3():
    f, ax = plot(9.6, 6.6, r'$I_o\,/\,I_{oB,max}$', ''); x = np.linspace(0, 1.3, 1200); d = np.linspace(0, 1, 400); B = lambda D: 27 / 4 * D * (1 - D) ** 2; ax.plot(B(d), d, color=RED, ls=(0, (5, 4)), lw=2.2)
    for r, s in ((.25, '0.25'), (.5, '0.5'), (.8, '0.8')): M = 1 / r; D = 1 - r; ax.plot(x, np.where(x < B(D), np.sqrt(4 / 27 * M * (M - 1) * x), D), color=BLUE); ax.text(1.17, D + .015, f'$V_d/V_o={s}$', ha='center', va='bottom', fontsize=17)
    ax.text(.4, .42, 'Discontinuous', ha='center', va='center', color=RED, bbox=dict(fc='white', ec='none', pad=1)); ax.set_xlim(0, 1.36); ax.set_ylim(0, 1.12); ax.set_xticks([0, .25, .5, .75, 1, 1.25]); ax.set_yticks([0, .25, .5, .75, 1]); ax.set_ylabel('$D$', rotation=0, labelpad=16); cons(ax, .5, 1.0, '$V_o$ = constant'); ax.text(1.08, 1.0, r'$I_{oB,max}=0.074\,\dfrac{T_sV_o}{L}$', ha='center', va='center'); return f

@fig('EE463/buck_ripple')
def ripple1():
    D = .69; f, (a, b, c) = waves(3, w=9.6, ratios=[.85, 1.35, 1.2], h=2.9); T0 = 0; t = np.linspace(0, 1.42, 6000); ph = t % 1; IL, dI = 1.5, 1.1; X = 1.5
    a.plot([0, D, D, 1, 1, 1.42], [1 - D, 1 - D, -D, -D, 1 - D, 1 - D], color=BLUE); axis(a, '$v_L$', '$t$', x=(0, X), y=(-.75, .45), color=BLUE); a.text(D + .02, .36, '$(V_d-V_o)$', color=BLUE, va='bottom'); a.text(1.02, -.62, '$(-V_o)$', color=BLUE, va='center'); a.text(-.015, 0, '0', ha='right', va='center')
    i = IL + np.where(ph < D, -dI / 2 + dI * ph / D, dI / 2 - dI * (ph - D) / (1 - D)); b.plot(t, i, color=RED); t0, t1 = D / 2, D + (1 - D) / 2; m = (t >= t0) & (t <= t1); b.fill_between(t[m], i[m], IL, color=RED, alpha=.25, lw=0); b.text(D - .035, IL + .15, r'$\Delta Q$', ha='center', va='center')
    axis(b, '$i_L$', '$t$', x=(0, X), y=(0, 2.1), color=RED); b.plot([0, 1.42], [IL, IL], color=INK, lw=1.3); b.text(-.015, 0, '0', ha='right', va='center'); dim(b, t0, t1, .5, r'$\dfrac{T_s}{2}$'); q = dict(arrowstyle='<|-|>', color=INK, lw=1.2, mutation_scale=12, shrinkA=0, shrinkB=0)
    b.plot([D, .95], [IL + dI / 2] * 2, color=GREY, lw=1.1); b.annotate('', (.9, IL), (.9, IL + dI / 2), arrowprops=q); b.text(.915, IL + .29, r'$\dfrac{\Delta i_L}{2}$', va='center', fontsize=16); b.annotate('', (1.3, 0), (1.3, IL), arrowprops=q); b.text(1.285, .7, '$I_L=I_o$', va='center', ha='right')
    ic = i - IL; dt = t[1] - t[0]; v = np.cumsum(ic) * dt; one = t <= 1; v = v - v[one].mean(); v = v / np.ptp(v) * .9; Vm = 1.55; c.plot(t, Vm + v, color=BLUE); c.plot([0, 1.42], [Vm, Vm], color=INK, lw=1.3); axis(c, '$v_o$', '$t$', x=(0, X), y=(0, 2.1), color=BLUE); c.text(-.015, 0, '0', ha='right', va='center')
    lo, hi = Vm + v[one].min(), Vm + v[one].max(); c.plot([t0, .56], [lo, lo], color=GREY, lw=1.1); c.plot([.5, t1], [hi, hi], color=GREY, lw=1.1); c.annotate('', (.53, lo), (.53, hi), arrowprops=q); c.text(.515, Vm + .2, r'$\Delta V_o$', ha='right', va='center'); c.annotate('', (1.2, 0), (1.2, Vm), arrowprops=q); c.text(1.215, .95, '$V_o$', va='center')
    c.add_patch(Rectangle((-.03, .42), .06, .1, fc='white', ec='none', zorder=6)); c.add_patch(Rectangle((1.17, .42), .06, .1, fc='white', ec='none', zorder=6))
    for x in (0, 1.2):
        for y in (.42, .52): c.plot([x - .012, x + .012], [y - .03, y + .03], color=INK, lw=1.3, zorder=7, clip_on=False)
    from matplotlib.patches import ConnectionPatch
    for x, y in ((t0, lo), (t1, hi)): f.add_artist(ConnectionPatch((x, IL), (x, y), 'data', 'data', axesA=b, axesB=c, color=GREY, lw=1.1, ls=(0, (4, 4))))
    return f

@fig('EE463/boost_ripple')
def ripple2():
    D = .6; Io = 1; IL = Io / (1 - D); dI = 1.2; f, (a, b) = waves(2, w=10, ratios=[1, 1.35], h=3.3); t = np.linspace(-.12, 1.75, 6000); ph = t % 1; off = ph >= D; i = np.where(off, IL + dI / 2 - dI * (ph - D) / (1 - D), 0); a.plot(t, i, color=RED)
    for x0, x1, s in ((0, D, .5), (D, 1, 1.9)): m = (t > x0 + 1e-3) & (t < x1 - 1e-3); a.fill_between(t[m], i[m], Io, color=RED, alpha=.22, lw=0); a.text((x0 + x1) / 2, s, r'$\Delta Q$', ha='center', va='center')
    axis(a, '', '$t$', x=(-.12, 1.8), y=(-1.15, 3.2)); a.plot([-.12, 1.78], [Io, Io], color=INK, lw=1.3); a.text(1.02, 2.4, '$i_D$', color=RED); a.text(-.02, -.12, '0', ha='right', va='top'); a.text(1.36, 1.1, '$I_D=I_o$', ha='center', va='bottom'); q = dict(arrowstyle='<|-|>', color=INK, lw=1.2, mutation_scale=12, shrinkA=0, shrinkB=0); a.annotate('', (1.2, 0), (1.2, Io), arrowprops=q); dim(a, 0, D, -1.1, '$t_{on}$'); dim(a, D, 1, -1.1, '$t_{off}$')
    ic = i - Io; v = np.cumsum(ic) * (t[1] - t[0]); k = (t >= 0) & (t <= 1); v = (v - v[k].mean()) / np.ptp(v[k]); Vm = 1.75; b.plot(t, Vm + v, color=BLUE); b.plot([-.12, 1.78], [Vm, Vm], color=INK, lw=1.3); axis(b, '$v_o$', '$t$', x=(-.12, 1.8), y=(-.75, 2.5), color=BLUE); b.text(-.02, 0, '0', ha='right', va='center'); hi, lo = Vm + v[k].max(), Vm + v[k].min()
    for y, x0, x1 in ((hi, .5, .7), (lo, .5, .7)): b.plot([x0, x1], [y, y], color=GREY, lw=1.1)
    b.annotate('', (D, lo), (D, hi), arrowprops=q); b.text(D - .015, Vm + .17, r'$\Delta V_o$', ha='right', va='center'); b.annotate('', (1.15, 0), (1.15, Vm), arrowprops=q); b.text(1.17, .95, '$V_o$', va='center'); dim(b, 0, D, -.65, '$DT_s$'); dim(b, D, 1, -.65, '$(1-D)T_s$')
    for x in (0, 1.15):
        b.add_patch(Rectangle((x - .03, .42), .06, .12, fc='white', ec='none', zorder=6))
        for y in (.42, .54): b.plot([x - .014, x + .014], [y - .035, y + .035], color=INK, lw=1.3, zorder=7)
    for x in (0, D, 1): a.plot([x, x], [-1.15, 0], color=GREY, lw=1.1, ls=(0, (4, 4))); b.plot([x, x], [-.7, lo if x == D else 0], color=GREY, lw=1.1, ls=(0, (4, 4)))
    return f

"""EE464/01 Review: definitions, average voltages, gains and ripple of the basic converters"""
from kit import *
from B13_lib import thin, shade
DASH = (0, (4, 4))

def bare(f, axs):
    for a in axs: a.spines[:].set_visible(False); a.set_xticks([]); a.set_yticks([])

@fig('EE464/B13_definitions')
def definitions():
    """square line current of an inductive rectifier, 30 degrees late, with its fundamental and its spectrum"""
    ph = np.radians(30); t = np.linspace(0, 4 * np.pi, 8000); i = np.sign(np.sin(t - ph)); i1 = 4 / np.pi * np.sin(t - ph); v = 1.75 * np.sin(t); n = np.arange(1, 14, 2); h = 4 / np.pi / n / np.sqrt(2)
    print('Is1/Is', h[0], 'THD', np.sqrt(1 - h[0] ** 2) / h[0], 'PF', h[0] * np.cos(ph))
    f, (a, b) = plt.subplots(2, 1, figsize=(8.6, 7), gridspec_kw=dict(height_ratios=[1.5, 1], hspace=.38)); bare(f, (a,)); a.plot(t, v, color=BLUE); a.plot(t, i, color=RED); a.plot(t, i1, color=RED, ls=DASH, lw=2); axis(a, '', '$\\omega t$', y=(-1.75, 1.75))
    a.text(1.05, 1.72, '$v_s$', color=BLUE, ha='right'); a.text(5.2, -.62, '$i_s$', color=RED, ha='center', va='center'); a.annotate('$i_{s1}$', (2.75, i1[np.argmin(abs(t - 2.75))]), (3.4, 1.45), color=RED, arrowprops=dict(arrowstyle='-', color=RED, lw=1.1), ha='left', va='center')
    x = 2 * np.pi; [a.plot([q, q], [-2.1, 0], color=GREY, lw=1.1, ls=DASH, zorder=0) for q in (x, x + ph)]; a.annotate('', (x + ph, -2), (x + ph + .8, -2), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.2)); a.annotate('', (x, -2), (x - .8, -2), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.2)); a.set_ylim(-2.15, 2.25); a.text(x + ph + .9, -2, '$\\varphi_1$', va='center')
    b.spines[['top', 'right']].set_visible(False); b.bar(n, h, color=[RED] + ['#e48a99'] * 6, width=.9); b.set_xticks(n); b.set_xlabel('Harmonic order'); b.set_ylabel('$I_{sn}\\,/\\,I_s$'); b.set_ylim(0, 1.12); b.set_yticks([0, .5, 1])
    b.text(1.6, .93, 'fundamental $I_{s1}$: 0.90', color=RED, va='center'); b.text(5, .5, 'all other harmonics together: 0.44', color=GREY, va='center'); return f

@fig('EE464/B13_halfwave_pulse')
def halfwave_pulse():
    """one 120 degree pulse of the half-wave rectifier and the rectangle with the same area"""
    x = np.linspace(-np.pi * .82, np.pi * .82, 2000); M = 3 * np.sqrt(3) / 2 / np.pi; f, a = waves(1, w=8, h=5.6); p = abs(x) <= np.pi / 3
    for s, c in ((-2 * np.pi / 3, RED), (2 * np.pi / 3, BLUE), (0, ORANGE)): y = np.cos(x - s); a.plot(x[y > -.12], np.where(y > -.12, y, np.nan)[y > -.12], color=c, lw=1.5, alpha=.75) if s else a.plot(np.where(y > -.12, x, np.nan), y, color=c, lw=1.5, alpha=.75)
    vo = np.max([np.cos(x - s) for s in (0, 2 * np.pi / 3, -2 * np.pi / 3)], 0); a.plot(x, vo, color=INK); shade(a, x[p], vo[p], color=ORANGE, alpha=.25); axis(a, '', '$\\omega t$', x=(-np.pi * .82, np.pi * .82), y=(0, 1.05))
    a.plot([-np.pi / 3, -np.pi / 3, np.pi / 3, np.pi / 3], [0, M, M, 0], color=BLUE, ls=DASH, lw=2); a.text(0, M - .1, '$V_{dc}=0.83\\,\\hat V$', color=BLUE, ha='center', va='top', bbox=dict(fc='#f6e0c4', ec='none', pad=2)); a.text(0, .3, 'same area', ha='center', color=INK, bbox=dict(fc='#f6e0c4', ec='none', pad=2)); a.text(.09, 1.1, '$\\hat V=\\sqrt{2}\\,V_{rms}$', ha='left')
    xmarks(a, {-np.pi / 3: r'$-\dfrac{\pi}{3}$', np.pi / 3: r'$\dfrac{\pi}{3}$'}); a.text(-2.28, .87, '$v_o$'); return f

@fig('EE464/B13_bridge_currents')
def bridge_currents():
    """output voltage and the current of phase a, smooth load current"""
    d = np.linspace(0, 720, 7000); r = np.radians(d); ph = [np.sin(r - k * 2 * np.pi / 3) for k in range(3)]; vd = np.max(ph, 0) - np.min(ph, 0); ia = (ph[0] >= np.max(ph, 0)) * 1. - (ph[0] <= np.min(ph, 0)); M = 3 / np.pi * np.sqrt(3)
    print('avg/peak', M / np.sqrt(3), vd.mean() / np.sqrt(3), 'Ia rms', np.sqrt((ia ** 2).mean()))
    f, (a, b) = waves(2, w=8.4, h=3.1, ratios=[1, 1.2]); a.plot(d, vd, color=BLUE); a.plot([0, 720], [M, M], color=BLUE, ls=DASH, lw=1.6); axis(a, '$v_d$', '', y=(0, 1.8), color=BLUE); a.annotate('$V_{dc}=1.35\\,V_{l-l}$', (560, M), (560, .95), ha='center', color=BLUE, arrowprops=dict(arrowstyle='-', color=BLUE, lw=1.1)); a.annotate('peak $1.41\\,V_{l-l}$', (240, 1.73), (240, .95), ha='center', color=GREY, arrowprops=dict(arrowstyle='-', color=GREY, lw=1.1))
    b.plot(d, ph[0], color=BLUE, lw=1.6, ls=DASH); b.plot(d, ia, color=RED); shade(b, d, ia); axis(b, '$i_a$', '$\\omega t$', y=(-1.05, 1.05), color=RED); b.text(158, .92, '$I_d$', color=RED); b.text(30, -.95, '$v_{an}$', color=BLUE); dim(b, 30 + 360, 150 + 360, 1.16, '$120\\degree$'); b.set_ylim(-1.2, 1.5); return f

@fig('EE464/B13_halfwave_alpha')
def halfwave_alpha():
    """three-phase half-wave thyristor rectifier at alpha = 45 degrees, continuous current"""
    al = 45; d = np.linspace(0, 600, 9000); ph = [np.sin(np.radians(d - 120 * k)) for k in range(3)]; k = (np.floor((d - 30 - al) / 120) % 3).astype(int); vo = np.choose(k, ph); M = 3 * np.sqrt(3) / 2 / np.pi * np.cos(np.radians(al)); s = (d >= 195) & (d < 315); print('avg', M, vo[(d >= 75) & (d < 435)].mean())
    f, (a, b) = plt.subplots(2, 1, figsize=(8.4, 7), gridspec_kw=dict(height_ratios=[1.45, 1], hspace=.35)); bare(f, (a,)); [a.plot(d, p, color=c, lw=1.4, alpha=.8) for p, c in zip(ph, PHASE)]; q = d >= 75; a.plot(d[q], vo[q], color=INK); shade(a, d[s], vo[s], color=ORANGE, alpha=.3); axis(a, '$v_o$', '$\\omega t$', x=(0, 600), y=(-1, 1.12)); a.plot([75, 600], [M, M], color=INK, ls=DASH, lw=1.6); a.text(606, M, '$V_{dc}$', va='center', ha='left')
    for x in (150, 195): a.plot([x, x], [.3, 1.2], color=GREY, lw=1.1, ls=DASH)
    a.annotate('', (195, 1.16), (150, 1.16), arrowprops=dict(arrowstyle='<|-|>', color=PURPLE, lw=1.3, mutation_scale=11, shrinkA=0, shrinkB=0)); a.text(172, 1.2, '$\\alpha$', ha='center', va='bottom', color=PURPLE); a.set_ylim(-1.05, 1.42)
    x = np.linspace(0, 180, 200); y = np.cos(np.radians(x)); b.spines[['top', 'right']].set_visible(False); b.grid(color=SOFT); b.plot(x, y, color=BLUE); b.axhline(0, color=INK, lw=1); b.plot(45, np.cos(np.radians(45)), 'o', color=RED, ms=10); b.text(51, .74, '$45\\degree$: 71 %', color=RED, va='bottom'); b.set_xticks(range(0, 181, 45)); b.set_xlim(0, 180); b.set_yticks([-1, 0, 1]); b.set_xlabel('$\\alpha$ (degrees)'); b.set_ylabel('$V_{dc}(\\alpha)/V_{dc}(0)$', color=BLUE); return f

@fig('EE464/B13_gains')
def gains():
    D = np.linspace(0, .84, 500); f, a = plot(7.6, 6.2, 'Duty cycle $D$', '$V_o\\,/\\,V_d$'); a.axhline(1, color=GREY, lw=1.3, ls=DASH); a.plot(np.linspace(0, 1, 50), np.linspace(0, 1, 50), color=BLUE); a.plot(D, 1 / (1 - D), color=RED); a.plot(D, D / (1 - D), color=ORANGE); a.set_xlim(0, 1); a.set_ylim(0, 5); a.set_yticks(range(6)); a.set_xticks(np.arange(0, 1.01, .25))
    a.text(.5, 2.35, 'Boost  $\\dfrac{1}{1-D}$', color=RED, ha='right', va='center'); a.text(.68, 1.55, 'Buck-boost  $\\dfrac{D}{1-D}$', color=ORANGE, ha='left', va='center'); a.text(.76, .5, 'Buck  $D$', color=BLUE, ha='left', va='center'); a.plot([.5, .5, .5], [.5, 1, 2], 'o', color=INK, ms=7); return f

@fig('EE464/B13_buck_currents')
def buck_currents():
    """inductor current and input current of a buck converter: the input is the piece during D"""
    D = .4; t = np.linspace(0, 2.9999, 9000); q = t % 1; iL = np.where(q < D, .85 + .3 * q / D, 1.15 - .3 * (q - D) / (1 - D)); i = iL * (q < D); print('Id/Io', i.mean(), 'rms', np.sqrt((i ** 2).mean()))
    f, (a, b) = waves(2, w=8, h=3); a.plot(t, iL, color=RED); axis(a, '$i_L$', '$t$', x=(0, 3), y=(0, 1.2), color=RED); a.plot([0, 3], [1, 1], color=INK, ls=DASH, lw=1.5); a.text(2.55, .82, 'average $I_o$', ha='center', va='top'); b.plot(t, i, color=RED); shade(b, t, i); axis(b, '$i_d$', '$t$', x=(0, 3), y=(0, 1.2), color=RED); b.plot([0, 3], [D, D], color=INK, ls=DASH, lw=1.5); b.text(2.46, D + .05, 'average $I_d=D\\,I_o$', ha='left', va='bottom'); xmarks(b, {D: '$DT_s$', 1: '$T_s$', 2: '$2T_s$'}); b.set_ylim(-.1, 1.4); return f

@fig('EE464/B13_ripple_charge')
def ripple_charge():
    """capacitor current and the output voltage ripple that follows from it (exact integration)"""
    D = .4; t = np.linspace(0, 2, 8001); q = t % 1; ic = np.where(q < D, -.5 + q / D, .5 - (q - D) / (1 - D)); ic[-1] = -.5; v = np.cumsum(ic) * (t[1] - t[0]); v -= v[:-1].mean(); pp = v.max() - v.min(); print('pp', pp, '= 1/8')
    f, (a, b) = waves(2, w=8, h=3.1, ratios=[1.15, 1]); a.plot(t, ic, color=RED); s = (t >= D / 2) & (t <= D + (1 - D) / 2); shade(a, t[s], ic[s], alpha=.3); s2 = (t >= 1 + D / 2) & (t <= 1 + D + (1 - D) / 2); shade(a, t[s2], ic[s2], alpha=.12); axis(a, '$i_C$', '$t$', x=(0, 2), y=(-.5, .5), color=RED); a.text(D + .04, .17, '$\\Delta Q$', ha='center', va='center'); dim(a, D / 2, D + (1 - D) / 2, -.12, '$T_s/2$', above=False)
    a.plot([D, 1.95], [.5, .5], color=GREY, lw=1.1, ls=DASH); a.annotate('', (1.0, .5), (1.0, 0), arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=1.2, mutation_scale=11, shrinkA=0, shrinkB=0)); a.text(1.03, .33, '$\\Delta i_L/2$', ha='left', va='center')
    b.plot(t, v, color=BLUE); s = dict(arrowstyle='-|>', color=INK, lw=1.4, mutation_scale=15, shrinkA=0, shrinkB=0); lo, hi = v.min(), v.max(); y0 = lo - .05; b.set_xlim(a.get_xlim()); b.set_ylim(y0 - .035, hi + .05); b.annotate('', (2.1, y0), (0, y0), arrowprops=s); b.annotate('', (0, hi + .045), (0, y0), arrowprops=s); b.annotate('$t$', (2.1, y0), (4, -3), textcoords='offset points', va='top', ha='center'); b.annotate('$v_o$', (0, hi + .045), (-8, 0), textcoords='offset points', ha='right', va='top', color=BLUE)
    [b.plot([0, 2.06], [y, y], color=GREY, lw=1.1, ls=DASH, zorder=0) for y in (lo, hi)]; b.annotate('', (2.04, hi), (2.04, lo), arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=1.2, mutation_scale=11, shrinkA=0, shrinkB=0)); b.text(2.07, 0, '$\\Delta V_o$', va='center')
    for x in (D / 2, D + (1 - D) / 2): b.plot([x, x], [y0, hi], color=GREY, lw=1, ls=DASH, zorder=0)
    return f

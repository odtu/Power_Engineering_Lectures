from kit import *

@fig('EE361/P00_smco')
def smco():
    """demagnetisation curves of Sm2Co17 at four temperatures: typical grade, Br 1.08 T (-0.03 %/K), Hcj 1600 kA/m (-0.25 %/K)"""
    mu0 = 4e-7 * np.pi; f, ax = plot(9, 5.8, '$H$ (kA/m)', '$B$, $J$ (T)')
    for T, c in ((20, BLUE), (150, GREEN), (250, ORANGE), (350, RED)):
        Br, Hc = 1.08 * (1 - .0003 * (T - 20)), 1600 * (1 - .0025 * (T - 20)); H = np.linspace(-1700, 0, 3000); J = (Br + mu0 * 1e3 * .06 * H) * (1 - np.clip(-H / Hc, 0, 1) ** 24); J[-H > Hc] = np.nan; B = J + mu0 * 1e3 * H
        ax.plot(H, J, color=c, lw=1.8, ls=(0, (5, 3))); ax.plot(H[B > 0], B[B > 0], color=c); ax.text(-Hc - 14, .1 if T == 350 else .5, f'{T} °C', color=c, ha='right')
    ax.set_xlim(-1900, 40); ax.set_ylim(0, 1.2); ax.yaxis.tick_right(); ax.yaxis.set_label_position('right'); ax.spines['right'].set_visible(True); ax.spines['left'].set_visible(False); ax.text(-1500, 1.11, 'dashed: $J$', color=GREY); ax.text(-1500, 1.03, 'solid: $B$', color=GREY); return f

@fig('EE361/P00_start_torque')
def start_torque():
    f, ax = plot(9, 5.6, 'Speed (% of maximum)', 'Torque (% of maximum)'); n = np.linspace(0, 100, 400); m = np.minimum(100, 100 * 35 / np.maximum(n, 1e-6)); ax.plot(n, m, color=RED); e = np.linspace(13, 100, 300); ax.plot(e, 45 * (1 - ((e - 60) / 75) ** 2), color=GREY); ax.plot([13, 13], [0, 45 * (1 - (47 / 75) ** 2)], color=GREY, lw=1.4, ls=(0, (4, 4)))
    ax.set_xlim(0, 104); ax.set_ylim(0, 112); ax.text(17, 104, 'electric motor: full torque from standstill', color=RED); ax.text(62, 34, 'combustion engine', color=GREY, ha='center', va='top'); ax.text(6.5, 5, 'needs\na clutch', color=GREY, ha='center', fontsize=15); return f

@fig('EE361/P00_etron_layout')
def etron():
    f, ax = canvas(10, 5.2, (0, 12), (0, 6.2)); ax.add_patch(FancyBboxPatch((.6, 1), 10.8, 4.2, boxstyle='round,pad=0,rounding_size=1.1', fc='#f4f5f7', ec=GREY, lw=1.6)); box(ax, 3.7, 1.7, 4.4, 2.8, 'Battery', BLUE, '#dbe6f5', fontsize=20)
    for x in (1.9, 10.1):
        for y in (.75, 4.75): ax.add_patch(FancyBboxPatch((x - .75, y), 1.5, .7, boxstyle='round,pad=0,rounding_size=.2', fc='#555', ec=INK))
    ax.plot([1.9, 1.9], [1.45, 4.75], color=INK, lw=4, zorder=1); box(ax, 1.15, 2.45, 1.5, 1.3, 'Motor 1\nfront', RED, '#fdeef0', fontsize=16)
    for y, n in ((1.7, 3), (3.4, 2)): box(ax, 9.3, y, 1.6, 1.15, f'Motor {n}', RED, '#fdeef0', fontsize=16)
    ax.plot([10.1, 10.1], [1.45, 1.7], color=INK, lw=4); ax.plot([10.1, 10.1], [4.55, 4.75], color=INK, lw=4)
    for p in (((3.7, 3.1), (2.65, 3.1)), ((8.1, 3.98), (9.3, 3.98)), ((8.1, 2.28), (9.3, 2.28))): wire(ax, *p, color=ORANGE, lw=3)
    ax.text(.3, 5.8, 'front', color=GREY); ax.text(11.7, 5.8, 'rear: one motor for each wheel', color=GREY, ha='right'); return f

@fig('EE462/P00_dunning_kruger')
def dunning():
    f, ax = canvas(9.5, 5.4, (-.6, 11), (-.9, 6.4)); x = np.linspace(.15, 10, 500); y = 5.2 * np.exp(-((x - 1.5) / .95) ** 2) + .7 + 3.6 / (1 + np.exp(-(x - 7.4) * 1.1)) * (x > 0); y *= np.clip(x / .9, 0, 1); ax.plot(x, y, color=RED, lw=3.4)
    s = dict(arrowstyle='-|>', color=INK, lw=1.5, mutation_scale=17, shrinkA=0, shrinkB=0); ax.annotate('', (10.7, 0), (0, 0), arrowprops=s); ax.annotate('', (0, 6.3), (0, 0), arrowprops=s); ax.text(10.7, -.35, 'knowledge', ha='right', va='top'); ax.text(-.15, 6.2, 'confidence', rotation=90, ha='right', va='top')
    ax.text(2.9, 5.5, '"I know everything"', color=INK); ax.text(4.5, .25, '"I will never understand this"', color=INK, ha='center'); ax.text(9.9, 4.75, '"It depends"', color=INK, ha='right'); return f

@fig('EE462/P00_hvf')
def hvf():
    """contributions to the harmonic voltage factor of the slide, V_n/n, for a six-step inverter (V_n = V_1/n)"""
    n = np.array([5, 7, 11, 13, 17, 19]); f, ax = plot(8, 5.2, 'Harmonic order $n$', '$V_n/n$ (% of $V_1$)'); ax.bar(range(6), 100 / n ** 2, color=RED, width=.6); ax.set_xticks(range(6)); ax.set_xticklabels(n)
    for k, q in enumerate(n): ax.text(k, 100 / q ** 2 + .08, f'{100 / q ** 2:.1f}', ha='center', color=RED)
    N = np.array([k for k in range(5, 2000) if k % 6 in (1, 5)]); h = np.sqrt(np.sum(1. / N ** 4)); ax.text(5.4, 3.6, f'six-step inverter:\nHVF = {h:.3f}', ha='right', fontsize=20); print('HVF', h); return f

@fig('EE464/P00_to_be_continued')
def tbc():
    f, ax = canvas(9, 3.2, (0, 10), (0, 3.5)); ax.text(4.4, 1.75, 'To be continued', fontsize=44, color=RED, ha='center', va='center', fontweight='bold'); wire(ax, (8.2, 1.7), (9.7, 1.7), color=RED, lw=6, head=True); return f

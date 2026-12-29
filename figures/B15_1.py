"""EE464/05 inverters, second pass: PWM definitions, spectra, bridge states, ripple, filter, dc link."""
from A15_lib import *
from scipy.special import jv
DASH = dict(color=GREY, lw=1.2, ls=(0, (4, 4)), zorder=0)
def bare(a): a.spines[:].set_visible(False); a.set_xticks([]); a.set_yticks([])
def yname(a, text, color=INK, dx=8):
    """name of the vertical axis on the right of its arrow head"""
    y0, y1 = a.get_ylim(); a.annotate(text, (0, y1), (dx, -2), textcoords='offset points', ha='left', va='top', color=color, annotation_clip=False)
def steps(a, t, s, color=BLUE, lw=2.2, **k): x, y = edges(t, s); a.plot(x, y, color=color, lw=lw, **k); return x, y

@fig('EE464/B15_mf_definition')
def mf_definition():
    """the same sine with two carriers"""
    f, axs = waves(2, w=8.4, h=3.1); f.subplots_adjust(hspace=.5); t = np.linspace(0, 2 * np.pi, 3000)
    for a, mf in zip(axs, (9, 21)):
        a.plot(*corners(mf, 2 * np.pi), color=GREY, lw=1.6); a.plot(t, .8 * np.sin(t), color=BLUE, lw=3); axis(a, '', '$t$', x=(0, 2 * np.pi), y=(-1, 1)); T = 2 * np.pi / mf
        for x in (1.5 * np.pi / mf, 1.5 * np.pi / mf + T): a.plot([x, x], [1, 1.28], color=INK, lw=1.1)
        inward(a, 1.5 * np.pi / mf, 1.5 * np.pi / mf + T, 1.22, .28); a.text(1.5 * np.pi / mf + T + .36, 1.22, '$1/f_s$', va='center'); a.text(2 * np.pi, 1.22, f'$m_f = {mf}$', ha='right', va='center', fontsize=21, color=RED); a.set_ylim(-1.5, 1.45)
    dim(axs[0], 0, 2 * np.pi, -1.32, '$1/f_1$', color=BLUE, above=False); axs[0].set_ylim(-1.75, 1.45); return f

@fig('EE464/B15_mf_tradeoff')
def mf_tradeoff():
    """ripple current falls with 1/fs, switching loss rises with fs; the ear hears what lies between"""
    f, ax = plot(8.4, 5.6, 'Switching frequency $f_s$ (kHz)', 'Relative to 2 kHz'); x = np.logspace(np.log10(.3), np.log10(40), 100)
    ax.axvspan(1, 10, color=ORANGE, alpha=.16, lw=0); ax.axvspan(10, 20, color=ORANGE, alpha=.07, lw=0); ax.loglog(x, 2 / x, color=RED); ax.loglog(x, x / 2, color=BLUE)
    ax.set_xticks([.5, 1, 2, 5, 10, 20, 40]); ax.set_xticklabels(['0.5', '1', '2', '5', '10', '20', '40']); ax.set_yticks([.1, 1, 10]); ax.set_yticklabels(['0.1', '1', '10']); ax.minorticks_off(); ax.set_xlim(.3, 40); ax.set_ylim(.018, 60)
    ax.text(.34, 9.5, 'current ripple', color=RED); ax.text(11.5, 3.6, 'switching loss', color=BLUE, va='top'); ax.text(3.16, 22, 'loudest\nfor the ear', ha='center', color=ORANGE); ax.text(28.5, 22, 'silent', ha='center', color=GREY)
    ax.plot(2, 1, 'o', color=INK, ms=8, zorder=5); ax.annotate('$m_f=40$ at 50 Hz', (2, 1), (2, .42), va='top', ha='center', fontsize=16)
    for x0, s in ((.55, 'MW drives'), (4.5, 'kW drives'), (28.5, 'PV, UPS')): ax.text(x0, .025, s, ha='center', color=INK, fontsize=16)
    return f

@fig('EE464/B15_synchronous')
def synchronous():
    """ma = 1.1 with mf = 5 and 4.6: spectrum of the voltage, current in a load with R = 0.2 wL"""
    P, N = 5, 2 ** 20; th = np.arange(N) / N * 2 * np.pi * P; o = np.arange(N // 2 + 1) / P; f, axs = plt.subplots(2, 2, figsize=(10.6, 6.4), gridspec_kw=dict(hspace=.75, wspace=.12, width_ratios=[1.5, 1]))
    for (a, b), mf, c, name in zip(axs, (5, 4.6), (BLUE, RED), ('Synchronous, $m_f=5$', 'Asynchronous, $m_f=4.6$')):
        s = np.where(1.1 * np.sin(th) > tri(th, mf), 1., -1.); F = np.fft.rfft(s) / N; H = 2 * abs(F); Z = .2 + 1j * o; F[0] = 0; i = np.fft.irfft(F / Z * N, N)
        bare(a); a.plot(th[::200], i[::200], color=RED, lw=2.2); q = 2 * abs(F[P] / Z[P]); [a.plot([0, 2 * np.pi * P], [k * q] * 2, **DASH) for k in (-1, 1)]; axis(a, '$i_o$', '$t$', x=(0, 2 * np.pi * P), y=(-1.6, 1.6)); a.set_title(name, fontsize=18, fontweight='bold', color=INK, pad=10)
        b.spines[['top', 'right']].set_visible(False); b.set_yticks([]); sub = 0
        for k in np.flatnonzero((H > .02) & (o < 8)):
            r = 0 < o[k] < .99; b.plot([o[k]] * 2, [0, H[k]], color=RED if r else BLUE, lw=5, solid_capstyle='butt'); sub = max(sub, H[k] * r)
        b.set_xlim(0, 8); b.set_ylim(0, 1.3); b.set_xticks([1, 3, 5, 7]); b.set_xlabel('order $h$', labelpad=0)
        if sub: b.annotate('below $f_1$', (.6, sub), (1.5, .72), color=RED, va='center', arrowprops=dict(arrowstyle='-', color=RED, lw=1.1)); print('subharmonic v, i', sub, 2 * abs(F[3] / Z[3]) / q)
    return f

@fig('EE464/B15_ma_cases')
def ma_cases():
    """reference against carrier and the output for three modulation indices"""
    f, axs = plt.subplots(3, 1, figsize=(8, 8.2), gridspec_kw=dict(hspace=.3)); t = np.linspace(0, 2 * np.pi, 40000)
    for a, ma, n in zip(axs, (.4, 1, 1.5), ('linear', 'limit', 'overmodulation')):
        bare(a); a.plot(*corners(15, 2 * np.pi), color=GREY, lw=1.4); a.plot(t[::40], ma * np.sin(t[::40]), color=BLUE, lw=3); s = np.where(ma * np.sin(t) > tri(t, 15), 1., 0)
        x, y = edges(t, s); y = -2.55 + .75 * y; a.plot(x, y, color=ORANGE, lw=1.8); a.fill_between(x, y, -2.55, color=ORANGE, alpha=.22, lw=0); [a.plot([0, 2 * np.pi], [k, k], **DASH) for k in (-1, 1)]
        a.text(6.5, .3, f'$m_a = {ma}$', color=RED if ma > 1 else BLUE, fontsize=21, va='center'); a.text(6.5, -.55, n, color=RED if ma > 1 else BLUE, va='center'); a.set_xlim(-.1, 8.4); a.set_ylim(-2.7, 1.65)
    return f

@fig('EE464/B15_harmonics_ma')
def harmonics_ma():
    """amplitudes of the leg voltage over ma, from the Bessel formula"""
    f, ax = plot(8, 5.4, '$m_a$', r'$\hat{V}_h\,/\,\frac{V_d}{2}$'); m = np.linspace(1e-6, 1, 300); B = lambda j, k: 4 / (j * np.pi) * abs(jv(k, j * np.pi / 2 * m))
    for y, c, n, p in ((m, BLUE, 'fundamental', (.3, .43)), (B(1, 0), RED, '$m_f$', (.35, 1.22)), (B(2, 1), ORANGE, r'$2m_f\pm1$', (.56, .25)), (B(1, 2), PURPLE, r'$m_f\pm2$', (.78, .13))): ax.plot(m, y, color=c, lw=3.4 if c == BLUE else 2.4); ax.text(*p, n, color=c, ha='center')
    ax.texts[0].set_rotation(35); ax.set_xlim(0, 1); ax.set_ylim(0, 1.35); return f

@fig('EE464/B15_carrier_period')
def carrier_period():
    """one carrier period with constant control voltage: duty ratio from similar triangles, average"""
    c = .5; f, (a, b) = waves(2, w=8.2, h=3.3, ratios=[1.15, 1]); f.subplots_adjust(hspace=.32); t = [0, .5, 1]; v = [1, -1, 1]; on = (1 - c) / 4; off = 1 - on
    a.plot(t, v, color=GREY, lw=2.4); a.plot([0, 1], [c, c], color=BLUE); axis(a, '', '$t$', x=(0, 1), y=(-1, 1)); a.plot([on, .5, off], [c, -1, c], color=RED, lw=4, zorder=4); dim(a, on, off, c + .13, '$T_{on}$', color=RED)
    for y, s in ((1, r'$\hat{V}_{tri}$'), (-1, r'$-\hat{V}_{tri}$')): ymark(a, y, s)
    ymark(a, c, '$v_{control}$', color=BLUE); a.plot([0, 1], [-1, -1], **DASH); a.plot([0, 1], [1, 1], **DASH); vdim(a, .5, -1, c, ''); note(a, r'$v_{control}+\hat{V}_{tri}$', (.5, -.78), (.73, -.78)); a.set_ylim(-1.15, 1.25)
    x = [0, on, on, off, off, 1]; y = [-1, -1, 1, 1, -1, -1]; b.plot(x, y, color=BLUE); shade(b, x, y, color=BLUE, alpha=.13); axis(b, '', '$t$', x=(0, 1), y=(-1, 1)); b.plot([0, 1], [c, c], color=PURPLE, ls=(0, (6, 4))); b.text(.5, c - .07, 'average $V_{Ao}$', color=PURPLE, ha='center', va='top')
    ymark(b, 1, '$V_d/2$'); ymark(b, -1, '$-V_d/2$'); b.set_ylim(-1.75, 1.35); yname(b, '$v_{Ao}$', BLUE); dim(b, 0, 1, -1.35, '$T_s$', above=False)
    for q in (on, off): link(a, c, b, -1, q)
    return f

@fig('EE464/B15_symmetry')
def symmetry():
    """second half period, inverted and laid over the first"""
    f, axs = plt.subplots(2, 1, figsize=(8, 5.8), gridspec_kw=dict(hspace=.55)); t = np.linspace(0, np.pi, 60000)
    for a, mf in zip(axs, (9, 8)):
        bare(a); g = lambda th: np.where(.8 * np.sin(th) > tri(th, mf), 1., -1.); p, q = g(t), -g(t + np.pi); d = p != q
        a.fill_between(t, -1, 1, where=d, color=RED, alpha=.2, lw=0); steps(a, t, p, BLUE, 3); steps(a, t, q, RED, 1.8, ls=(0, (3, 2.2))); axis(a, '', '$t$', x=(0, np.pi), y=(-1, 1)); xmarks(a, {np.pi: ''})
        a.set_title(f'$m_f={mf}$: ' + ('the halves match, only odd $h$' if mf == 9 else 'they differ, even harmonics'), fontsize=18, color=BLUE if mf == 9 else RED, pad=4); a.set_ylim(-1.15, 1.3)
    axs[1].text(.02, -.12, 'first half', color=BLUE, transform=axs[1].transAxes, va='top'); axs[1].text(.98, -.12, 'second half, inverted', color=RED, transform=axs[1].transAxes, va='top', ha='right'); return f

@fig('EE464/B15_square_fundamental')
def square_fundamental():
    f, a = waves(1, w=8, h=5.2); t = np.linspace(0, 2 * np.pi, 2000); x = [0, 0, np.pi, np.pi, 2 * np.pi, 2 * np.pi]; y = [0, 1, 1, -1, -1, 0]; shade(a, x, y, color=BLUE, alpha=.08); q = 4 / np.pi
    a.plot(t, q * np.sin(t), color=RED, lw=3); a.plot(t, q / 3 * np.sin(3 * t), color=ORANGE, lw=2); a.plot(t, q / 5 * np.sin(5 * t), color=PURPLE, lw=1.8); a.plot(x, y, color=BLUE, lw=3); axis(a, '', r'$\theta$', x=(0, 2 * np.pi), y=(-1.3, 1.3)); yname(a, '$v_{Ao}$', BLUE)
    ymark(a, 1, '$V_d/2$', color=BLUE); ymark(a, q, r'$1.27\;V_d/2$', x1=np.pi / 2, color=RED); xmarks(a, {np.pi: ''}); a.text(np.pi + .1, .08, r'$\pi$'); a.text(2.35, 1.12, 'fundamental', color=RED, va='center'); a.text(3.3, .5, '3rd', color=ORANGE); a.text(4.05, .32, '5th', color=PURPLE); return f

# ---------- bridge states ----------
def bridge(a, x, y, on, path, vo, name=None):
    """small full bridge on a canvas. on = closed switches, path = list of points of the current"""
    h, w = 1.5, 2.6; xa, xb = x + 1.1, x + 1.1 + w; P = dict(A=(xa, y), B=(xb, y))
    wire(a, (x, y + h), (xb, y + h), color=INK, lw=1.8); wire(a, (x, y - h), (xb, y - h), color=INK, lw=1.8); wire(a, (x, y + h), (x, y + .12), lw=1.8); wire(a, (x, y - h), (x, y - .12), lw=1.8); [a.plot([x - s, x + s], [y + k, y + k], color=BLUE, lw=2.4) for s, k in ((.32, .12), (.17, -.12))]
    for c, X in (('A', xa), ('B', xb)):
        for s, z in ((1, '+'), (-1, '-')):
            k = c + z in on; u, v = (y + s * (.75 + .3), y + s * (.75 - .3)); wire(a, (X, y), (X, v), lw=1.8); wire(a, (X, u), (X, y + s * h), lw=1.8); lo, hi = min(u, v), max(u, v)
            a.plot([X, X if k else X - .3], [lo, hi if k else hi - .04], color=INK if k else LIGHT, lw=3 if k else 2)
            a.text(X + (.2 if c == 'B' else -.2) + (-.14 if c == 'A' and not k else 0), y + s * .75, f'$T_{{{c}{z}}}$', color=INK if k else GREY, ha='left' if c == 'B' else 'right', va='center', fontsize=15)
        a.plot(X, y, 'o', color=INK, ms=5)
    wire(a, (xa, y), (xa + .75, y), lw=1.8); wire(a, (xb - .75, y), (xb, y), lw=1.8); a.add_patch(Rectangle((xa + .75, y - .2), w - 1.5, .4, fc='white', ec=INK, lw=1.8, zorder=3)); a.text((xa + xb) / 2, y + .42, vo, color=BLUE, ha='center', fontsize=19)
    p = dict(xa=xa, xb=xb, t=y + h, b=y - h, m=y, x=x); q = [(p[i] if isinstance(i, str) else i, p[j]) for i, j in path]; a.plot(*zip(*q), color=RED, lw=5.5, alpha=.38, zorder=2, solid_joinstyle='round')
    u, v = q[path.index(('xa', 'm'))], q[path.index(('xb', 'm'))]; a.annotate('', (xb - .12, y), (xb - .7, y), arrowprops=dict(arrowstyle='-|>', color=RED, lw=2.4, mutation_scale=18, shrinkA=0, shrinkB=0), zorder=6); a.text(xb - .42, y - .38, '$i_o$', color=RED, ha='center', fontsize=16)
    if name: a.text((x + xb) / 2, y - h - .18, name, ha='center', va='top', fontsize=16, color=GREY)
P1 = [('x', 'm'), ('x', 't'), ('xa', 't'), ('xa', 'm'), ('xb', 'm'), ('xb', 'b'), ('x', 'b'), ('x', 'm')]
P2 = [('x', 'm'), ('x', 'b'), ('xa', 'b'), ('xa', 'm'), ('xb', 'm'), ('xb', 't'), ('x', 't'), ('x', 'm')]
PT = [('xa', 't'), ('xa', 'm'), ('xb', 'm'), ('xb', 't'), ('xa', 't')]; PB = [(i, {'t': 'b'}.get(j, j)) for i, j in PT]
@fig('EE464/B15_bipolar_states')
def bipolar_states():
    f, a = canvas(5.2, 6.8, (-.5, 5.1), (-6.2, 2)); bridge(a, 0, 0, ('A+', 'B-'), P1, '$v_o=+V_d$', 'source gives energy'); bridge(a, 0, -4.05, ('A-', 'B+'), P2, '$v_o=-V_d$', 'load returns energy'); return f
@fig('EE464/B15_unipolar_states')
def unipolar_states():
    f, a = canvas(9, 6.1, (-.5, 11), (-6.1, 1.8))
    for x, y, on, p, vo, n in ((0, 0, ('A+', 'B-'), P1, '$v_o=+V_d$', 'source gives energy'), (6, 0, ('A-', 'B+'), P2, '$v_o=-V_d$', 'load returns energy'), (0, -4.1, ('A+', 'B+'), PT, '$v_o=0$', 'current stays in the upper rail'), (6, -4.1, ('A-', 'B-'), PB, '$v_o=0$', 'current stays in the lower rail')): bridge(a, x, y, on, p, vo, n)
    return f

@fig('EE464/B15_bridge_levels')
def bridge_levels():
    """largest fundamentals from the same V_d"""
    f, a = waves(1, w=8.2, h=5.4); t = np.linspace(0, 2 * np.pi, 800); q = 4 / np.pi
    a.fill_between(t, np.sin(t), q * np.sin(t), color=RED, alpha=.13, lw=0); a.plot(t, .5 * np.sin(t), color=GREY); a.plot(t, np.sin(t), color=BLUE, lw=3); a.plot(t, q * np.sin(t), color=RED); axis(a, '$v_{o1}$', '$t$', x=(0, 2 * np.pi), y=(-1.3, 1.3))
    for y, s, c in ((.5, r'$V_d/2$', GREY), (1, '$V_d$', BLUE), (q, r'$\frac{4}{\pi}V_d$', RED)): ymark(a, y, s, x1=np.pi / 2, color=c)
    for y, s, c in ((1.22, 'square wave', RED), (.72, 'full bridge, $m_a=1$', BLUE), (.24, 'half bridge, $m_a=1$', GREY)): a.text(3.25, y, s, color=c, va='center')
    return f

@fig('EE464/B15_output_filter')
def output_filter():
    d = circuit(fontsize=18); rect(d, (0, 1.5), 1.9, 3.8, 'full\nbridge'); ln(d, (.95, 3), (1.6, 3)); ln(d, (.95, 0), (7.6, 0)); d += elm.Inductor2(loops=4).endpoints((1.9, 3), (4.6, 3)).label('$L_f$'); ln(d, (1.6, 3), (1.9, 3)); ln(d, (4.6, 3), (7.6, 3))
    d += elm.Capacitor().endpoints((5.3, 3), (5.3, 0)).label('$C_f$', loc='top'); dot(d, (5.3, 3), (5.3, 0)); d += elm.Resistor().endpoints((7.6, 3), (7.6, 0)).label('load', loc='bottom'); pm(d, (2, 2.45), (2, .5), '$v_o$'); lab(d, (6.5, 2.5), '+', BLUE); lab(d, (6.4, 1.5), '$v_{load}$', BLUE); lab(d, (6.4, .5), '\u2212', BLUE); return d

@fig('EE464/B15_filter_spectrum')
def filter_spectrum():
    """bipolar and unipolar at 10 kHz, 400 V, ma = 0.8, behind 1 mH and 25 uF"""
    N = 2 ** 21; th = np.arange(N) / N * 2 * np.pi; f1, mf, V = 50, 200, 400; f0 = 1 / (2 * np.pi * np.sqrt(1e-3 * 25e-6)); f, axs = plt.subplots(2, 1, figsize=(8.6, 6.4), sharex=True, gridspec_kw=dict(hspace=.22)); h = np.arange(N // 2 + 1); G = np.r_[1, 1 / np.maximum(1e-9, abs(1 - (h[1:] * f1 / f0) ** 2))]
    c = .8 * np.sin(th); s = tri(th, mf); bi = V * np.where(c > s, 1., -1.); un = V * ((c > s).astype(float) - (-c > s))
    for a, w, n in zip(axs, (bi, un), ('bipolar', 'unipolar')):
        H = harm(w); a.spines[['top', 'right']].set_visible(False); a.grid(color=SOFT, axis='y'); a.set_axisbelow(True)
        for k in np.flatnonzero(H[:900] > 8): a.plot([k * f1 / 1e3] * 2, [1e-2, H[k]], color=LIGHT, lw=2.4, zorder=1); a.plot([k * f1 / 1e3] * 2, [1e-2, H[k] * G[k]], color=BLUE, lw=3.2, zorder=2)
        x = np.logspace(-2, np.log10(45), 400) * 1e3; a.plot(x / 1e3, np.minimum(3e3, V / abs(1 - (x / f0) ** 2)), color=PURPLE, lw=1.6, ls=(0, (5, 3))); a.set_yscale('log'); a.set_xscale('log'); a.set_ylim(.03, 2500); a.set_xlim(.035, 45); a.set_yticks([.1, 1, 10, 100, 1000]); a.set_yticklabels(['0.1', '1', '10', '100', '1000']); a.minorticks_off(); a.set_ylabel('V (peak)')
        a.text(.07, .1, n, fontsize=20, fontweight='bold'); j = np.argmax((H * G)[100:900]) + 100; print(n, j * f1, H[j], (H * G)[j]); a.annotate(f'{(H * G)[j]:.1f} V' if n == 'bipolar' else f'{(H * G)[j]:.2f} V', (j * f1 / 1e3, (H * G)[j]), (3.2 if n == 'bipolar' else 6, .35 if n == 'bipolar' else .12), color=BLUE, va='center', ha='center', arrowprops=dict(arrowstyle='-', color=BLUE, lw=1))
    axs[1].set_xticks([.05, 1, 10, 20]); axs[1].set_xticklabels(['0.05', '$f_0=1$', '10', '20']); axs[1].set_xlabel('Frequency (kHz)'); axs[0].text(.25, 900, 'filter gain', color=PURPLE, ha='center'); return f

@fig('EE464/B15_current_ripple')
def current_ripple():
    """example circuit (100 V, 20 mH, 10 ohm, 60 Hz, ma 0.8, mf 21): exact current minus its fundamental, with the envelope of the formula"""
    N = 2 ** 18; th = np.arange(N) / N * 2 * np.pi; c = .8 * np.sin(th); s = tri(th, 21); f, axs = plt.subplots(2, 1, figsize=(8.2, 6.8), sharex=True, gridspec_kw=dict(hspace=.35)); K = 100 / (2 * .02 * 1260); d = np.degrees(th); h = np.arange(N // 2 + 1); m = abs(c)
    for a, v, D, n in zip(axs, (100 * np.where(c > s, 1., -1.), 100 * ((c > s).astype(float) - (-c > s))), (K * (1 - m ** 2), K * m * (1 - m)), ('Bipolar', 'Unipolar')):
        F = np.fft.rfft(v) / N; F[:2] = 0; i = np.fft.irfft(F / (10 + 1j * h * 2 * np.pi * 60 * .02) * N, N); print(n, 'pp', np.ptp(i), 'formula max', D.max())
        a.spines[['top', 'right']].set_visible(False); a.grid(color=SOFT); a.set_axisbelow(True); a.fill_between(d, -D / 2, D / 2, color=PURPLE, alpha=.13, lw=0); a.plot(d, D / 2, color=PURPLE, lw=1.8); a.plot(d, -D / 2, color=PURPLE, lw=1.8); a.plot(d[::20], i[::20], color=RED, lw=2); a.set_title(n, fontsize=20, fontweight='bold'); a.set_ylim(-1.25, 1.25); a.set_yticks([-1, 0, 1]); a.set_ylabel('ripple (A)', color=RED)
    axs[0].text(90, .95, r'$\Delta i$ from the formula', color=PURPLE, ha='center'); axs[1].set_xlim(0, 360); axs[1].set_xticks([0, 90, 180, 270, 360]); axs[1].set_xticklabels(['0°', '90°', '180°', '270°', '360°']); axs[1].set_xlabel(r'$\omega_1 t$', labelpad=0); return f

@fig('EE464/B15_dc_link_1ph')
def dc_link_1ph():
    """load power of a single-phase inverter and the voltage of its dc link: 5 kVA, 230 V, 50 Hz, cos phi 0.9, 400 V, 2 mF"""
    S, pf, Vd, C, w = 5e3, .9, 400, 2e-3, 2 * np.pi * 50; ph = np.arccos(pf); t = np.linspace(0, .04, 4000); p = S * pf - S * np.cos(2 * w * t - ph); v2 = Vd ** 2 + 2 / C * S / (2 * w) * np.sin(2 * w * t - ph); v = np.sqrt(v2)
    f, axs = plt.subplots(3, 1, figsize=(8.2, 7.4), sharex=True, gridspec_kw=dict(hspace=.3)); T = t * 1e3; print('ripple pp', np.ptp(v), S / (w * C * Vd))
    for a in axs: a.spines[['top', 'right']].set_visible(False); a.grid(color=SOFT); a.set_axisbelow(True)
    a, b, c = axs; a.plot(T, 230 * 2 ** .5 * np.sin(w * t), color=BLUE); a.plot(T, 5 * S / 230 * 2 ** .5 * np.sin(w * t - ph), color=RED); a.set_ylim(-400, 400); a.set_yticks([-300, 0, 300]); a.text(5, 345, '$v_{o1}$ (V)', color=BLUE, ha='center', va='bottom'); a.text(12.4, 170, r'$5\times i_o$ (A)', color=RED, ha='left', va='bottom')
    b.plot(T, p / 1e3, color=ORANGE); b.axhline(S * pf / 1e3, color=GREY, lw=1.4, ls=(0, (5, 4))); b.fill_between(T, p / 1e3, S * pf / 1e3, where=p > S * pf, color=ORANGE, alpha=.3, lw=0); b.set_ylabel('$p$ (kW)', color=ORANGE); b.set_yticks([0, 5, 10]); b.text(40.4, 4.5, '$P$', color=GREY, va='center')
    c.plot(T, v, color=BLUE); c.set_ylabel('$v_d$ (V)', color=BLUE); c.set_ylim(385, 415); c.set_yticks([390, 400, 410]); c.set_xlabel('Time (ms)'); c.set_xlim(0, 40); return f

@fig('EE464/B15_shift_cancel')
def shift_cancel():
    """block of 120 degrees times cos(theta) and cos(3 theta)"""
    f, axs = waves(3, w=8, h=2.35); f.subplots_adjust(hspace=.42); t = np.linspace(-np.pi / 2, np.pi / 2, 3001); be = np.pi / 3; w = abs(t) <= be; axs[0].plot([-np.pi / 2, -be, -be, be, be, np.pi / 2], [0, 0, 1, 1, 0, 0], color=BLUE, lw=3); shade(axs[0], [-be, be], [1, 1], color=BLUE, alpha=.1)
    for a, h, c in ((axs[1], 1, RED), (axs[2], 3, ORANGE)):
        y = np.cos(h * t); a.plot(t, y, color=c, lw=1.6, ls=(0, (4, 3))); a.plot(t[w], y[w], color=c, lw=3); a.fill_between(t, y, 0, where=w & (y > 0), color=c, alpha=.3, lw=0); a.fill_between(t, y, 0, where=w & (y < 0), color=GREY, alpha=.35, lw=0); print(h, np.trapezoid(y * w, t))
    for a, s, lo in zip(axs, ('$v_o$', r'$\cos\theta$', r'$\cos 3\theta$'), (0, 0, -1)):
        k = dict(arrowstyle='-|>', color=INK, lw=1.3, mutation_scale=13, shrinkA=0, shrinkB=0); a.annotate('', (1.85, 0), (-1.6, 0), arrowprops=k); a.annotate('', (0, 1.35), (0, lo), arrowprops=k); a.set_xlim(-1.65, 2.3); a.set_ylim(lo - .12, 1.4)
        a.annotate(r'$\theta$', (1.85, 0), (4, -4), textcoords='offset points', va='top', ha='center'); a.text(-1.6, 1.05, s, va='center', fontsize=20); [a.plot([q, q], [lo, 1], **DASH) for q in (-be, be)]
    axs[0].text(.06, 1.17, '$V_d$', va='center', color=BLUE); axs[0].text(-be, -.08, r'$-\beta$', ha='center', va='top'); axs[0].text(be, -.08, r'$\beta$', ha='center', va='top'); axs[1].text(1.2, .85, 'area $2\\sin\\beta$', color=RED, va='center'); axs[2].text(1.2, .75, 'areas\ncancel', color=ORANGE, va='center')
    return f

@fig('EE464/B15_example_spectrum')
def example_spectrum():
    """example 8.8: 100 V, ma 0.8, mf 21, 10 ohm, 20 mH"""
    N = 2 ** 19; th = np.arange(N) / N * 2 * np.pi; s = 100 * np.where(.8 * np.sin(th) > tri(th, 21), 1., -1.); F = np.fft.rfft(s) / N; F[0] = 0; h = np.arange(len(F)); I = F / (10 + 1j * h * 2 * np.pi * 60 * .02); i = np.fft.irfft(I * N, N); V, J = 2 * abs(F), 2 * abs(I); print('THD v i', np.sqrt((V[2:] ** 2).sum()) / V[1], np.sqrt((J[2:] ** 2).sum()) / J[1], 'only 19-23', np.sqrt((J[19:24] ** 2).sum()) / J[1])
    f = plt.figure(figsize=(11.6, 3.9)); g = f.add_gridspec(1, 2, wspace=.2, width_ratios=[1.15, 1]); a = f.add_subplot(g[0]); b = f.add_subplot(g[1])
    for k in range(1, 46):
        for q, H, c, dx in ((V, 1, BLUE, -.32), (J, 1, RED, .32)):
            if q[k] / q[1] > .008: a.plot([k + dx] * 2, [0, 100 * q[k] / q[1]], color=c, lw=5 if k == 1 else 4, solid_capstyle='butt')
    for q in (a, b): q.spines[['top', 'right']].set_visible(False); q.grid(color=SOFT, axis='y'); q.set_axisbelow(True)
    a.set_xticks([1, 21, 42]); a.set_xlabel('Harmonic $n$'); a.set_ylabel('% of fundamental'); a.text(4, 88, 'voltage $V_n$', color=BLUE); a.text(4, 70, 'current $I_n$', color=RED); a.annotate('8 %', (21.4, 9), (25.5, 22), color=RED, va='center', arrowprops=dict(arrowstyle='-', color=RED, lw=1)); a.set_ylim(0, 108)
    T = th / (2 * np.pi) / 60 * 1e3; b.plot(T[::80], i[::80], color=RED, lw=2.4); b.plot(T[::80], (J[1] * np.sin(th - np.arctan(7.54 / 10)))[::80], color=GREY, lw=1.5, ls=(0, (5, 3))); b.set_xlabel('Time (ms)'); b.set_ylabel('$i_o$ (A)', color=RED); b.set_xlim(0, 1e3 / 60); return f

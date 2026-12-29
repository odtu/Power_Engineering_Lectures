from A03_h import *
from scipy.optimize import brentq
DASH = (0, (5, 4)); MU0 = 4e-7 * np.pi

@fig('EE361/B03_lorentz_field')
def lorentz_field():
    """uniform field plus the field of a wire (current out of the page): contour lines of the vector potential are the field lines"""
    f, ax = cv(-5.2, 5.2, -3.4, 3.6, .72); x, y = np.meshgrid(np.linspace(-3.6, 3.6, 721), np.linspace(-3, 3, 601)); r = np.hypot(x, y); A = y - 1.15 * np.log(np.maximum(r, .5)); A[r < .5] = np.nan
    ax.contour(x, y, A, levels=np.arange(-6, 3, .42), colors='#6d8fc7', linewidths=1.8, linestyles='solid'); 
    for x0, s in ((-5.1, 'N'), (3.7, 'S')): ax.add_patch(Rectangle((x0, -3), 1.4, 6, fc='#d9dde3', ec=INK, lw=2)); T(ax, x0 + .7, 0, s, fontsize=24)
    ar(ax, (-3.2, -2.75), (-2.2, -2.75), BLUE, 2.2); T(ax, -1.95, -2.75, r'$\vec{B}$', BLUE, fontsize=20, bbox=dict(fc='white', ec='none', pad=1))
    ax.add_patch(Circle((0, 0), .5, fc='#f6d7ad', ec=ORANGE, lw=2.6, zorder=6)); ax.plot(0, 0, 'o', color=ORANGE, ms=9, zorder=7); T(ax, 1.05, .35, r'$\vec{J}$', ORANGE, fontsize=22, bbox=dict(fc='white', ec='none', pad=1)); ar(ax, (0, .55), (0, 2.7), RED, 4, 8, 26); T(ax, .5, 2.3, r'$\vec{f}$', RED, fontsize=24, bbox=dict(fc='white', ec='none', pad=1)); return f

@fig('EE361/B03_losses_outside')
def losses_outside():
    f, ax = cv(-1.5, 15.2, -1.7, 3.8, .5); h = 2.4; wire(ax, (0, 0), (5.6, 0)); wire(ax, (0, h), (.8, h)); res(ax, (.8, h), (2.6, h), color=RED); T(ax, 1.7, h + .7, '$R$', RED); wire(ax, (2.6, h), (5.6, h)); res(ax, (3.9, h), (3.9, 0), color=ORANGE); T(ax, 4.6, h / 2, '$R_c$', ORANGE); dot(ax, (3.9, h), (3.9, 0)); term(ax, (0, 0), (0, h)); T(ax, -.8, h / 2, '$V$', BLUE)
    box(ax, 5.6, -.5, 3.4, h + 1, 'Lossless\nmagnetic\nsystem', fill=SOFT, lw=2.2); y = h / 2; wire(ax, (9, y), (10.2, y), lw=3.4); wire(ax, (10.2, y), (10.2, .3), lw=2.2); wire(ax, (10.2, y), (14, y), lw=3.4); ar(ax, (12.2, y), (14.6, y), GREEN, 3.4); T(ax, 13.2, y + .7, 'force, motion', GREEN)
    P = PURPLE; wire(ax, (10.2, .3), (11.1, .3), color=P); wire(ax, (11.1, -.05), (11.1, .65), color=P); wire(ax, (12.0, -.2), (10.8, -.2), color=P, lw=2.2); wire(ax, (10.8, .8), (12, .8), (12, -.2), color=P); wire(ax, (12, .3), (12.9, .3), color=P); [wire(ax, (12.9, k), (13.2, k + .3), color=INK, lw=1.4) for k in (-.3, 0, .3, .6)]; wire(ax, (12.9, -.3), (12.9, .9))
    T(ax, 1.7, -1.1, 'ohmic', RED); T(ax, 3.9, -1.1, 'core', ORANGE); T(ax, 11.7, -1.1, 'friction', P); return f

def _lam(i, s=1.): return s * i / (1 + (.75 * i) ** 3) ** (1 / 3)
@fig('EE361/B03_coenergy_saturation')
def coenergy_saturation():
    f, axs = plt.subplots(1, 2, figsize=(10, 5), gridspec_kw=dict(wspace=.22)); i = np.linspace(0, 2.6, 400)
    for ax, y, s in zip(axs, (.52 * i, 1.45 * _lam(i)), ('Linear', 'Saturated')):
        I = 2.2; Y = np.interp(I, i, y); k = i <= I; Wc = np.trapezoid(y[k], i[k]); W = I * Y - Wc; print(s, 'W/W\'', W / Wc); ax.fill_between(i[k], y[k], Y, color=BLUE, alpha=.22, lw=0); ax.fill_between(i[k], 0, y[k], color=ORANGE, alpha=.25, lw=0); ax.plot(i, y, color=INK); ax.spines[:].set_visible(False); ax.set_xticks([]); ax.set_yticks([]); axis(ax, r'$\lambda$', '$i$', x=(0, 2.7), y=(0, 1.75)); ax.plot([0, I, I], [Y, Y, 0], color=GREY, ls=DASH, lw=1.4); ax.plot(I, Y, 'o', color=INK)
        ax.text(*((.65, .86) if s == 'Linear' else (.42, 1.26)), '$W_{mag}$', color=BLUE, ha='center', va='center', fontsize=20); ax.text(1.45, .36 if s == 'Linear' else .6, "$W'_{mag}$", color=ORANGE, ha='center', va='center', fontsize=20); ax.set_title(s, fontweight='bold', pad=12)
    return f

@fig('EE361/B03_ac_force')
def ac_force():
    f, (a, b) = waves(2, 7.6, 2.8); w = np.linspace(0, 4 * np.pi, 600); a.plot(w, np.sin(w), color=RED); b.plot(w, np.sin(w) ** 2, color=GREEN); shade(b, w, np.sin(w) ** 2, color=GREEN, alpha=.15); a.set_ylim(-1.1, 1.1); axis(a, '$i$', '$t$', x=(0, 4 * np.pi), y=(-1, 1), color=RED); axis(b, r'$f \propto i^2$', '$t$', x=(0, 4 * np.pi), y=(0, 1), color=GREEN); b.plot([0, 4 * np.pi], [.5, .5], color=INK, ls=DASH, lw=1.6); b.text(4 * np.pi + .1, .5, 'average', ha='left', va='center'); xmarks(b, {np.pi: '10 ms', 2 * np.pi: '20 ms'}); b.set_xlim(-.1, 4 * np.pi * 1.17); return f

def _curve(ph, x): return ph * (.35 + 1.1 * x) + .22 * ph ** 9             # MMF needed for the flux ph: gap x and a saturating core
def _two(ax, dx=.22):
    p = np.linspace(0, 1.3, 600); 
    for x, c, s in ((.7, GREY, '$x$'), (.7 - dx, INK, '$x + dx$')): ax.plot(_curve(p, x), p, color=c, lw=2.4); q = 1.2; 
    ax.spines[:].set_visible(False); ax.set_xticks([]); ax.set_yticks([]); return p
@fig('EE361/B03_const_flux')
def const_flux():
    f, ax = plt.subplots(figsize=(7, 5)); p = _two(ax); P0 = 1.; k = p <= P0; a, b = _curve(p, .7), _curve(p, .48); ax.fill_betweenx(p[k], b[k], a[k], color=GREEN, alpha=.35, lw=0); ax.set_xlim(0, 2.2); ax.set_ylim(0, 1.25); axis(ax, r'$\Phi$', r'$\mathcal{F} = Ni$', x=(0, 2.1), y=(0, 1.15)); ax.plot([0, 1.95], [P0, P0], color=BLUE, ls=DASH, lw=1.6); ax.text(.04, P0 + .03, r'$\Phi$ constant', color=BLUE); A, B = (_curve(P0, .7), P0), (_curve(P0, .48), P0); ax.plot(*zip(A, B), 'o', color=INK, ls='none'); ar(ax, A, (B[0] + .02, P0), INK, 2.6)
    note(ax, r'work $= -dW_{mag}$', (.62, .66), (1.55, .42), GREEN); ax.text(1.72, .93, 'before', color=GREY, ha='left', va='center', fontsize=15); ax.text(1.5, 1.23, 'after', color=INK, ha='right', va='center', fontsize=15); return f
@fig('EE361/B03_const_mmf')
def const_mmf():
    f, ax = plt.subplots(figsize=(7, 5)); p = _two(ax); F = 1.34; a, b = _curve(p, .7), _curve(p, .48); g = np.linspace(0, F, 400); pa, pb = np.interp(g, a, p), np.interp(g, b, p); ax.fill_between(g, pa, pb, color=GREEN, alpha=.35, lw=0); ax.set_xlim(0, 2.2); ax.set_ylim(0, 1.25); axis(ax, r'$\Phi$', r'$\mathcal{F} = Ni$', x=(0, 2.1), y=(0, 1.15)); ax.plot([F, F], [0, 1.18], color=RED, ls=DASH, lw=1.6); ax.text(F + .04, .1, r'$\mathcal{F}$ constant', color=RED); ax.plot([F, F], [pa[-1], pb[-1]], 'o', color=INK); ar(ax, (F, pa[-1]), (F, pb[-1] - .01), INK, 2.6)
    note(ax, r"work $= dW'_{mag}$", (.72, .74), (.5, 1.02), GREEN); ax.text(1.72, .93, 'before', color=GREY, ha='left', va='center', fontsize=15); ax.text(1.5, 1.23, 'after', color=INK, ha='right', va='center', fontsize=15); return f

@fig('EE361/B03_energy_slope')
def energy_slope():
    """plunger of the example (N = 1000, l = 10 cm, d = 15 cm, g = 2 mm) at constant flux linkage"""
    k = MU0 * 1000 ** 2 * .1 / (2 * .002); d = .15; lam = k * d * 2; x = np.linspace(0, .1, 300); W = lam ** 2 / (2 * k * (d - x)); x0 = .05; W0 = lam ** 2 / (2 * k * (d - x0)); s = lam ** 2 / (2 * k * (d - x0) ** 2); i0 = lam / (k * (d - x0)); print('lam', lam, 'W0', W0, 'slope N', s, 'i', i0, 'half i2 dL/dx', .5 * i0 ** 2 * k, 'W at 0', W[0])
    f, ax = plot(7.6, 5.4, 'Position $x$ (cm), plunger moves out', r'$W_{mag}$ (J) at constant $\lambda$', grid=False); ax.plot(x * 100, W, color=BLUE); t = np.array([.015, .088]); ax.plot(t * 100, W0 + s * (t - x0), color=RED, ls=DASH, lw=2); ax.plot(x0 * 100, W0, 'o', color=INK, ms=9); ax.set_ylim(5, 30); ax.set_xlim(0, 10); ax.text(4.7, W0 + 3, f'slope {s:.0f} N', color=RED, ha='right'); ar(ax, (4.7, 8), (2.2, 8), GREEN, 3); ax.text(4.9, 8, '$f = -\\partial W/\\partial x$', color=GREEN, va='center', ha='left'); return f

@fig('EE361/B03_energy_split')
def energy_split():
    f, ax = cv(-3.2, 9.6, -2.6, 2.6, .55); ax.add_patch(Polygon([(0, 1.5), (3, 1.5), (5.2, 2.1), (6.4, 2.1), (6.4, 2.5), (7.5, 1.35), (6.4, .2), (6.4, .6), (5, .6), (3.6, .02), (3.6, -.02), (5, -.6), (6.4, -.6), (6.4, -.2), (7.5, -1.35), (6.4, -2.5), (6.4, -2.1), (5.2, -2.1), (3, -1.5), (0, -1.5)], fc='#f6d7ad', ec=ORANGE, lw=2.2, joinstyle='round'))
    T(ax, 1.5, 0, r'$i\,\Delta\lambda = i^2\Delta L$', fontsize=19); T(ax, -.25, 0, 'from the\nsource\n6.28 J', ha='right'); T(ax, 7.7, 1.35, 'work\n3.14 J', GREEN, ha='left'); T(ax, 7.7, -1.35, 'field\n3.14 J', BLUE, ha='left'); return f

N, l, A, G = 500, .6, 25e-4, 1e-3
H = lambda B: 150 * B + 6 * B ** 13
def flux_density(i, g=G): return brentq(lambda B: H(B) * l + 2 * g * B / MU0 - N * i, 0, 4)
@fig('EE361/B03_saturation_force')
def saturation_force():
    i = np.linspace(.01, 10, 300); B = np.array([flux_density(q) for q in i]); F = B ** 2 * A / MU0; Bl = MU0 * N * i / (2 * G); Fl = Bl ** 2 * A / MU0
    def co(I, g): q = np.linspace(0, I, 2001); return np.trapezoid([N * A * flux_density(v, g) if v else 0 for v in q], q)          # check: derivative of the co-energy at constant current
    for I in (3, 6): e = 1e-5; L = lambda g: N * A * flux_density(I, g) / I; print('i', I, 'B', flux_density(I), 'f', flux_density(I) ** 2 * A / MU0, 'co-energy', -(co(I, G + e) - co(I, G - e)) / 2 / e, 'linear', (MU0 * N * I / 2 / G) ** 2 * A / MU0, 'half i2 dL/dx', -.5 * I * I * (L(G + e) - L(G - e)) / 2 / e)
    f, (a, b) = plt.subplots(2, 1, figsize=(7.6, 7), sharex=True, gridspec_kw=dict(hspace=.14, height_ratios=[1, 1.3]))
    for x in (a, b): x.spines[['top', 'right']].set_visible(False); x.grid(color=SOFT); x.set_axisbelow(True)
    a.plot(i, Bl, color=GREY, ls=DASH, lw=2); a.plot(i, B, color=BLUE); a.set_ylim(0, 2.6); a.set_ylabel('$B$ in the gap (T)', color=BLUE); b.plot(i, Fl / 1e3, color=GREY, ls=DASH, lw=2); b.plot(i, F / 1e3, color=GREEN); b.set_ylim(0, 14); b.set_ylabel('Force (kN)', color=GREEN); b.set_xlabel('Current (A)'); b.set_xlim(0, 10); a.text(6.6, 2.32, r'$\mu\rightarrow\infty$', color=GREY, ha='right'); a.text(9.9, 1.35, 'real iron', color=BLUE, ha='right'); b.text(5.1, 11, r'$\propto i^2$', color=GREY, ha='right'); b.text(9.9, 3.7, 'real iron', color=GREEN, ha='right'); return f

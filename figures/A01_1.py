"""EE361/01-04: the old pictures of the slides, redrawn"""
from kit import *

# ---------- helpers ----------
def _src(ax, c, r=.62, rot=0, color=INK, lw=2.2):
    ax.add_patch(Circle(c, r, fc='white', ec=color, lw=lw, zorder=4)); s = np.linspace(-1, 1, 60); a = np.radians(rot)
    x, y = .55 * r * s, .3 * r * np.sin(np.pi * s); ax.plot(c[0] + x * np.cos(a) - y * np.sin(a), c[1] + x * np.sin(a) + y * np.cos(a), color=color, lw=1.9, zorder=5)
def _imp(ax, a, b, l=1.25, w=.42, lw=2.2):
    """impedance box half way between two points (the wire is drawn separately)"""
    a, b = np.array(a, float), np.array(b, float); m, u = (a + b) / 2, (b - a) / np.hypot(*(b - a)); n = np.array([-u[1], u[0]])
    ax.add_patch(Polygon([m + s * u * l / 2 + t * n * w / 2 for s, t in ((-1, -1), (1, -1), (1, 1), (-1, 1))], fc='white', ec=INK, lw=lw, zorder=4))
def _t(ax, x, y, s, color=INK, **kw): ax.text(x, y, s, color=color, ha=kw.pop('ha', 'center'), va=kw.pop('va', 'center'), **kw)
def _mid(ax, x, y, color=RED, d=(1, 0)):
    """arrow head on a wire"""
    ax.annotate('', (x + .22 * d[0], y + .22 * d[1]), (x - .1 * d[0], y - .1 * d[1]), arrowprops=dict(arrowstyle='-|>', color=color, lw=2.2, mutation_scale=22, shrinkA=0, shrinkB=0), zorder=6)
def _dot(ax, *p, r=.1, color=INK):
    for q in p: ax.add_patch(Circle(q, r, fc=color, ec=color, zorder=6))
def _cable(ax, x, y, color, edge, stripe=None, l=2.6, h=.42):
    """piece of insulated wire with bare strands at its right end, (x, y) = centre"""
    x -= (l + .3) / 2; ax.add_patch(Rectangle((x + l - .05, y - .32 * h), .38, .64 * h, fc='#c77b4a', ec='#8f5530', lw=1, zorder=2))
    for k in (-.12, .06): ax.plot([x + l, x + l + .33], [y + k * h] * 2, color='#8f5530', lw=.8, zorder=2.5)
    ax.add_patch(Rectangle((x, y - h / 2), l, h, fc=color, ec='none', zorder=3))
    if stripe: ax.add_patch(Rectangle((x, y - h / 6), l, h / 3, fc=stripe, ec='none', zorder=3.1))
    ax.add_patch(Rectangle((x, y + .2 * h), l, .1 * h, fc='white', alpha=.35, ec='none', zorder=3.2)); ax.add_patch(Rectangle((x, y - h / 2), l, h, fc='none', ec=edge, lw=1.2, zorder=3.3))

# ---------- 02 AC power ----------
@fig('EE361/active-reactive-power')
def ac_equations():
    f, ax = canvas(11, 5.9, (0, 11), (0, 5.9)); s = 23
    rows = [(5.35, 'Complex Power', r'$\mathbf{S} = P + jQ = \mathbf{V}_{rms}(\mathbf{I}_{rms})^{*}$'), (4.5, '', r'$= V_{rms}\, I_{rms}\,\angle\,(\theta_v - \theta_i)$'), (3.65, 'Apparent Power', r'$S = |\mathbf{S}| = V_{rms}\, I_{rms} = \sqrt{P^2 + Q^2}$'),
            (2.8, 'Real Power', r'$P = \mathrm{Re}(\mathbf{S}) = S\,\cos(\theta_v - \theta_i)$'), (1.95, 'Reactive Power', r'$Q = \mathrm{Im}(\mathbf{S}) = S\,\sin(\theta_v - \theta_i)$'), (.85, 'Power Factor', r'$\mathrm{PF} = \dfrac{P}{S} = \cos(\theta_v - \theta_i)$')]
    for y, a, b in rows: _t(ax, 3.3, y, a, ha='right', fontsize=20, color=GREY); _t(ax, 3.75 if a else 4.28, y, b, ha='left', fontsize=s)
    for y in (3.22, 2.37, 1.5, 4.08): ax.plot([.4, 10.6], [y, y], color=SOFT, lw=1.3, zorder=0)
    return f

# ---------- 03 three-phase systems ----------
def _colours(single, three, neutral):
    f, ax = canvas(8.6, 7.1, (0, 10.4), (0, 8.6)); g = dict(color=LIGHT, lw=1.5)
    for y in (7.85, 2.9, 1.5): ax.plot([0, 10.4], [y, y], **g)
    ax.plot([2.9, 2.9], [0, 8.6], **g); ax.plot([6.65, 6.65], [2.9, 8.6], **g)
    _t(ax, 4.78, 8.22, 'Single Phase', weight='bold'); _t(ax, 8.52, 8.22, 'Three Phase', weight='bold')
    for y, s in ((5.4, 'Phase\nConductor\n(Line)'), (2.2, 'Neutral\nConductor'), (.72, 'Protective\nConductor\n(Earth)')): _t(ax, 1.45, y, s, weight='bold')
    if len(single) == 3:
        for y in (6.12, 4.57): _t(ax, 4.78, y, 'or', color=GREY)
    for x, lab, seq in ((4.78, '', single), (8.52, 'Line {} ', three)):
        for k, (n, c, e) in enumerate(seq): y = (7.2 - 1.55 * k) if len(seq) == 3 else 5.65; _cable(ax, x, y, c, e); _t(ax, x, y - .54, (lab.format(k + 1) if lab else '') + n)
    n, c, e = neutral; _cable(ax, 6.65, 2.45, c, e); _t(ax, 6.65, 1.91, n); _cable(ax, 6.65, 1.02, '#58a618', '#3d7411', '#ffd800'); _t(ax, 6.65, .46, 'Green-and-Yellow')
    return f
R_, Y_, B_, K_, N_, G_ = ('Red', '#d9151f', '#8f0d14'), ('Yellow', '#ffd800', '#b39700'), ('Blue', '#1259a8', '#0b3a6e'), ('Black', '#2b2b2b', '#000000'), ('Brown', '#8a4b1f', '#54290c'), ('Grey', '#9a9a9a', '#5f5f5f')
@fig('EE361/old_color_code')
def old_colours(): return _colours([R_, Y_, B_], [R_, Y_, B_], K_)
@fig('EE361/new_color_code')
def new_colours(): return _colours([N_], [N_, K_, G_], B_)

@fig('EE361/3phase_phasors')
def phasors3():
    f, ax = canvas(6.6, 5.8, (-2.9, 3.7), (-3, 2.8)); r = 2.5
    ax.add_patch(Circle((0, 0), r, fc='none', ec=LIGHT, lw=1.2, ls=(0, (4, 4))))
    for a, n, c, o in ((0, '$V_a$', RED, (20, 0)), (-120, '$V_b$', ORANGE, (-14, -16)), (120, '$V_c$', BLUE, (-14, 16))): vec(ax, (0, 0), (r * np.cos(np.radians(a)), r * np.sin(np.radians(a))), n, c, off=o, lw=3.4)
    for a, b in ((0, 120), (120, 240), (240, 360)): angle(ax, (0, 0), .75, a, b); m = np.radians((a + b) / 2); _t(ax, 1.25 * np.cos(m), 1.18 * np.sin(m), '120°')
    _dot(ax, (0, 0), r=.07); return f

@fig('EE361/3phase_voltages')
def voltages3():
    f, ax = canvas(12, 4.6, (-.4, 18), (-.35, 6.35)); n, m = (3.3, 3.75), (14.35, 3.75); W = lambda *p: wire(ax, *p)
    W(n, (3.3, 5.6), (14.35, 5.6), m); W(n, (0, 1.87), (0, 0), (17.6, 0), (17.6, 1.87), m); W(n, (6.54, 1.87), (12, 1.87), m); ax.plot([n[0], m[0]], [n[1], m[1]], color=GREY, lw=1.5, ls=(0, (6, 4)), zorder=1)
    for c, name, q in (((3.3, 4.68), '$v_a$', (.92, .05)), ((1.78, 2.88), '$v_c$', (.98, 0)), ((4.8, 2.88), '$v_b$', (.98, .08))): _src(ax, c, .5); _t(ax, c[0] + q[0], c[1] + q[1], name, BLUE)
    for x, y, s in ((2.95, 5.4, '+'), (2.95, 4.05, '\u2212'), (1, 2.85, '+'), (2.33, 3.6, '\u2212'), (5.42, 2.05, '+'), (3.85, 3.02, '\u2212')): _t(ax, x, y, s, BLUE)
    _imp(ax, (14.35, 5.6), m, 1, .36); _imp(ax, (12, 1.87), m, 1, .36); _imp(ax, (17.6, 1.87), m, 1, .36); _t(ax, 14.85, 4.72, '$Z$'); _t(ax, 13.6, 2.4, '$Z$'); _t(ax, 16.55, 3.12, '$Z$')
    _dot(ax, n, m); _t(ax, 3.62, 3.98, '$n$'); _t(ax, 14.68, 4.0, '$n$')
    for x, y, s in ((9.3, 5.6, '$i_a$'), (9.3, 1.87, '$i_b$'), (9.3, 0, '$i_c$')): _mid(ax, x, y); _t(ax, x, y + (-.42 if s == '$i_a$' else .4), s, RED)
    for x, a, b, s, y, q in ((8.0, 3.85, 5.5, '$v_{an}$', 4.65, .5), (7.0, 3.65, .1, '$v_{cn}$', 2.95, .5), (8.2, 3.65, 1.97, '$v_{bn}$', 2.95, .5), (10.3, 1.97, 5.5, '$v_{ab}$', 4.65, .5), (11.6, .1, 5.5, '$v_{ac}$', 4.65, .5), (10.3, .1, 1.77, '$v_{bc}$', .95, .5)):
        vec(ax, (x, a), (x, b), color=BLUE, lw=1.6); _t(ax, x + q, y, s, BLUE)
    return f

@fig('EE361/3_Phase_Power_Connected_to_Wye_Load')
def wye_load():
    f, ax = canvas(11, 5.6, (-.6, 17.8), (-.5, 8.5)); n, m = (3.5, 4), (13.9, 4); W = lambda *p: wire(ax, *p); d = 1.0
    W(n, (0, 6), (0, 7.4), (17.3, 7.4), (17.3, 6), m); W(n, (6.9, 6), (10.5, 6), m); W(n, (3.5, 0), (13.9, 0), m)
    for c, r, name, q in (((1.75, 5), 0, '$V_1$', (.55, 1.12)), ((5.2, 5), 0, '$V_2$', (.75, -1.05)), ((3.5, 2), 0, '$V_3$', (1.2, 0))): _src(ax, c, .8, r); _t(ax, c[0] + q[0], c[1] + q[1], name, BLUE)
    for x, y, s in ((1.0, 6.25, '+'), (3.0, 4.95, '\u2212'), (6.5, 5.0, '+'), (4.65, 3.75, '\u2212'), (3.95, 3.15, '\u2212'), (3.95, .85, '+')): _t(ax, x, y, s, BLUE)
    _imp(ax, (10.5, 6), m, 1.6, .5); _imp(ax, (17.3, 6), m, 1.6, .5); _imp(ax, (13.9, 0), m, 1.6, .5); _t(ax, 12.7, 5.55, '$Z_Y$'); _t(ax, 16.0, 4.45, '$Z_Y$'); _t(ax, 13.05, 2, '$Z_Y$')
    for x, s in ((n[0], -1), (m[0], 1)):                                    # both neutral points are earthed
        g = x + s * 1.05; W((x, 4), (g, 4), (g, 3.62))
        for k, w in enumerate((.52, .34, .16)): ax.plot([g - w, g + w], [3.62 - .2 * k] * 2, color=INK, lw=2.2)
        _t(ax, g + s * .8, 3.35, '$n$')
    _dot(ax, n, m)
    for y, s in ((7.4, '$I_1$'), (6, '$I_2$'), (0, '$I_3$')): _mid(ax, 8.7, y); _t(ax, 8.7, y + .5, s, RED)
    return f

# ---------- 04 magnetic circuits ----------
@fig('EE361/magnetic_electric_circuit')
def analogy():
    f, ax = canvas(13, 5.4, (0, 13), (0, 5.4)); X = (.1, 1.95, 4.0, 5.1, 7.85, 9.1, 11.85); P = '#6b6b6b'
    rows = [('Excitation', 'Force', 'N', 'EMF', 'V', 'MMF ($NI$)', 'A'), ('', r'Pressure, $\vec{P}$', 'N/m²', r'Electric field, $\vec{E}$', 'V/m', r'Magnetic field, $\vec{H}$', 'A/m'),
            ('Outcome', 'Water flow', 'm³/s', 'Current, $I$', 'A', r'Flux, $\Phi$', 'Wb'), ('', 'Flow density', 'm/s', r'Current density, $\vec{J}$', 'A/m²', r'Flux density, $\vec{B}$', 'Wb/m², T'),
            ('Flow limiter', 'Resistance', '', 'Resistance, $R$', 'Ω', r'Reluctance, $\mathcal{R}$', 'A/Wb'), ('', '', '', r'Conductivity, $\sigma$', 'S/m', r'Permeability, $\mu$', 'H/m'), ('', '', '', r'Resistivity, $\rho$', 'Ω·m', r'Reluctivity, $\nu$', 'm/H')]
    for x, w, c in ((1.8, 3.1, '#f1f3f6'), (4.95, 3.95, '#eaf0fa'), (8.95, 4.05, '#fdeef0')): ax.add_patch(Rectangle((x, 0), w, 5.4, fc=c, ec='none'))
    for x, s, c in ((.1, 'Circuit', INK), (1.95, 'Water', INK), (5.1, 'Electric', BLUE), (9.1, 'Magnetic', RED)): _t(ax, x, 5.02, s, c, ha='left', weight='bold')
    for y in (4.65, 3.35, 2.02): ax.plot([0, 13], [y, y], color=INK if y > 4 else LIGHT, lw=1.6 if y > 4 else 1.2)
    for k, r in enumerate(rows):
        for j, (x, s) in enumerate(zip(X, r)): _t(ax, x, 4.32 - .663 * k, s, P if j in (2, 4, 6) else INK, ha='left')
    return f

@fig('EE361/c_core1')
def c_core1():
    f, ax = canvas(9.5, 6, (-3.6, 11.6), (-.4, 7.4))
    solid(ax, [(0, 0), (6, 0), (6, 6), (0, 6)], [[(1.4, 1.4), (4.6, 1.4), (4.6, 4.6), (1.4, 4.6)]])
    ax.add_patch(Polygon([(4.6, 3), (6, 3), (7.1, 3.75), (5.7, 3.75)], fc=RED, alpha=.13, ec='none', zorder=4)); ax.add_patch(Polygon([(4.6, 3), (6, 3), (7.1, 3.75), (5.7, 3.75)], fc='none', ec=INK, lw=1.4, ls=(0, (4, 3)), zorder=4))
    ax.plot([.7, 5.3, 5.3, .7, .7], [.7, .7, 5.3, 5.3, .7], color=GREEN, ls=(0, (5, 4)), lw=2, zorder=2.15)
    for x0, x1, y in ((3.2, 3.6, 5.3), (3.2, 2.8, .7)): ax.annotate('', (x1, y), (x0, y), arrowprops=dict(arrowstyle='-|>', color=GREEN, mutation_scale=18), zorder=4)
    ax.text(3, 5.62, r'$\Phi$', color=GREEN, ha='center', va='center', zorder=4)
    lo, hi = coil3d(ax, 0, 1.4, 1.75, 4.35, 7)
    for (x, y), s in ((lo, '\u2212'), (hi, '+')): ax.plot(x, y, 'o', mfc='white', mec=ORANGE, ms=9, mew=2, zorder=5); ax.text(x - .4, y, s, ha='center', va='center')
    ax.text(lo[0] - .4, (lo[1] + hi[1]) / 2, r'$\lambda$', ha='center', va='center'); vec(ax, (-1.35, hi[1] + .35), (-.35, hi[1] + .35), '$i$', RED, at=.5, off=(0, 13)); ax.text(-2, 1.2, 'Winding,\n$N$ turns', ha='center', va='top')
    note(ax, 'Mean core length $l_c$', (5.3, 4.9), (7.6, 5.6), ha='left', zorder=6); note(ax, 'Cross-sectional\narea $A_c$', (6.2, 3.4), (7.6, 3.5), ha='left', zorder=6); note(ax, 'Magnetic core:\npermeability $\\mu$', (6.5, 1.4), (7.6, 1.3), ha='left', zorder=6)
    ax.text(3.6, 3.95, 'Magnetic\nflux lines', color=GREEN, ha='center', va='center', fontsize=15, zorder=5)
    return f

@fig('EE361/c_core3')
def c_core3():
    f, ax = canvas(9.6, 5.6, (-.4, 12.4), (-1.7, 5.75))
    def loop(x, src, i, r1, r2, ci, cs, eq):
        w = 3.9; wire(ax, (x, 0), (x, 4.5), (x + w, 4.5), (x + w, 0), (x, 0))
        for y, r in ((3.35, r1), (1.15, r2)):
            z = np.linspace(-.6, .6, 8); ax.plot([x + w] * 2, [y - .6, y + .6], color='white', lw=5, zorder=3); q = np.array([0, *(.24 * (-1) ** k for k in range(6)), 0]); ax.plot(x + w + q, y + z, color=INK, lw=2.2, zorder=4, solid_joinstyle='round'); _t(ax, x + w + .35, y, r, ha='left', fontsize=20)
        ax.add_patch(Circle((x, 2.25), .52, fc='white', ec=INK, lw=2.2, zorder=4)); _t(ax, x - .38, 3.05, '+', cs); _t(ax, x - .38, 1.45, '\u2212', cs); _t(ax, x - .72, 2.25, src, cs, ha='right', fontsize=20)
        vec(ax, (x + 1.2, 4.95), (x + 2.3, 4.95), i, ci, at=.5, off=(0, 14)); _t(ax, x + w / 2, -1.05, eq, fontsize=22)
    loop(1.1, '$V$', '$I$', '$R_1$', '$R_2$', RED, BLUE, r'$I = \dfrac{V}{R_1 + R_2}$'); loop(7.4, r'$\mathcal{F}$', r'$\phi$', r'$\mathcal{R}_c$', r'$\mathcal{R}_g$', GREEN, INK, r'$\phi = \dfrac{\mathcal{F}}{\mathcal{R}_c + \mathcal{R}_g}$')
    return f

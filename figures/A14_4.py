from A14_lib import *
from matplotlib.ticker import FixedLocator, FuncFormatter
pw = FuncFormatter(lambda v, _: f'$10^{{{int(round(np.log10(v)))}}}$')

def _bode1(w, y, yl, yt, x0, x1, marks, ylab, top, notes=()):
    """one Bode curve with dashed lines at the corner frequencies"""
    f, ax = plot(8.4, 5.6, r'$\omega$ (rad/s, log scale)', ylab); ax.set_xscale('log'); ax.plot(w, y, color=BLUE if 'dB' in ylab else RED, lw=3); ax.set_xlim(x0, x1); ax.set_ylim(*yl); ax.set_yticks(yt); ax.xaxis.set_major_formatter(pw); ax.grid(which='minor', color='#f4f4f4', lw=.8)
    if yl[0] < 0 < yl[1]: ax.axhline(0, color=GREY, lw=1.2)
    for m, s, dx in marks: ax.axvline(m, color=INK, lw=1.4, ls=(0, (5, 4))); ax.annotate(s, (m, 1), (dx, 6), xycoords=('data', 'axes fraction'), textcoords='offset points', ha='center', va='bottom', fontsize=16)
    for s, p, q in notes: ax.annotate(s, p, q, ha='center', va='center', bbox=dict(fc='white', ec='none', pad=1), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.3, mutation_scale=13))
    return f
w3 = np.logspace(3, 6, 1500); s3 = 1j * w3; FW = 8 * (1 + s3 / 5e4) / (1 + 2 * .425 * s3 / 1e4 + (s3 / 1e4) ** 2)          # Mohan 10-1: w0 = 1/sqrt(LC), xi = 0.425
w2 = np.logspace(2, 6, 4000); s2 = 1j * w2; FB = 21.1 * (1 + s2 / 1e4) * (1 - s2 / 4.44e4) / (1 + 2 * .05 * s2 / 785.6 + (s2 / 785.6) ** 2)   # dc gain and damping read from the original
MF = [(1e4, r'$(\omega_0 = 10^4)$', -14), (5e4, r'$(\omega_z = 5\times 10^4)$', 14)]; MB = [(785.6, r'$(\omega_0 = 785.6)$', -14), (1e4, r'$(\omega_{z1} = 10^4)$', -34), (4.44e4, 'RHP zero\n' + r'$(\omega_{z2} = 4.44\times 10^4)$', 34)]
@fig('EE464/forward_bode_gain')
def fwd_gain(): return _bode1(w3, db(FW), (-40, 30), range(-40, 31, 10), 1e3, 1e6, MF, r'$20\,\log_{10}|\tilde{v}_o(s)/\tilde{d}(s)|$ in dB', 0, (('−40 dB/decade', (2.4e4, 4), (7e4, 13)), ('−20 dB/decade', (2.6e5, -22.7), (3.6e5, -12))))
@fig('EE464/forward_bode_phase')
def fwd_phase(): return _bode1(w3, ph(FW), (-140, 5), range(-140, 1, 20), 1e3, 1e6, MF, r'Phase angle of $\tilde{v}_o(s)/\tilde{d}(s)$ in degrees', 0)
@fig('EE464/flyback_bode_gain')
def fly_gain(): return _bode1(w2, db(FB), (-40, 50), range(-40, 51, 10), 1e2, 1e6, MB, 'Gain plot in dB', 0, (('(−40 dB/decade)', (2.6e3, 6), (3.0e4, 17)), ('(−20 dB/\ndecade)', (2.2e4, -23.5), (1.6e5, -10))))
@fig('EE464/flyback_bode_phase')
def fly_phase(): return _bode1(w2, ph(FB), (-180, 20), range(-180, 21, 20), 1e2, 1e6, MB, 'Phase plot in degrees', 0)

def zbox(ax, a, b, s): L(ax, a, b); bx(ax, (a[0] + b[0]) / 2, (a[1] + b[1]) / 2, 1.0, .36, ''); T(ax, (a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + .5, s, fs=20)
@fig('EE464/error_amplifier')
def error_amp():
    f, ax = cv(-1.6, 13.4, -.6, 5.0, .8); a, b = opamp(ax, 6.3, 2.2, 1.35); zbox(ax, (0, a[1]), a, '$Z_i$'); L(ax, (3.3, a[1]), (3.3, 4.2)); zbox(ax, (3.3, 4.2), (7.0, 4.2), '$Z_f$'); L(ax, (7, 4.2), (7, 2.2)); dots(ax, (3.3, a[1]), (7, 2.2)); L(ax, (6.3, 2.2), (7, 2.2)); ar(ax, (7, 2.2), (8.3, 2.2))
    L(ax, b, (3.3, b[1]), (3.3, .6)); T(ax, 3.3, .2, '$V_{o,ref}$', BLUE, fs=19); T(ax, .2, 2.0, r'$v_o = V_o + \tilde{v}_o$', BLUE, fs=19); T(ax, .2, 1.35, '(converter\noutput)', va='top'); T(ax, 8.5, 2.2, r'Control voltage $v_c = V_c + \tilde{v}_c$', ha='left', fs=18); return f

def _type(ax, k, y=0):
    """Type 1, 2 or 3 amplifier"""
    a, b = opamp(ax, 8.2, y + 1.63, 1.3); yi = a[1]; term(ax, (0, yi)); T(ax, -.25, yi, 'IN', ha='right'); res(ax, (.1, yi), (3.1, yi), 1.3); L(ax, (3.1, yi), a); res(ax, (3.3, yi - 2.2), (3.3, yi), 1.1); gnd(ax, 3.3, yi - 2.2, 1.1); T(ax, 2.9, yi - 1.1, '$R_{bias}$', ha='right', fs=18); T(ax, 1.6, yi + .5, '$R_1$', fs=18)
    L(ax, b, (5.4, b[1]), (5.4, y - .3)); term(ax, (5.4, y - .4)); T(ax, 5.75, y - .55, '$V_{ref}$', BLUE, ha='left', fs=18); xl, xr = 5.0, 8.9; L(ax, (8.2, y + 1.63), (10.1, y + 1.63)); term(ax, (10.2, y + 1.63)); T(ax, 10.45, y + 1.63, 'OUT', ha='left'); d = [(3.3, yi), (xl, yi), (xr, y + 1.63)]
    y1 = yi + 1.35; y2 = yi + 2.55; tp = y1 if k == 1 else y2; L(ax, (xl, yi), (xl, tp)); L(ax, (xr, y + 1.63), (xr, tp)); cap(ax, (xl, tp), (xr, tp), 1.1); T(ax, 6.95, tp + .55, '$C_1$' if k == 1 else '$C_2$', fs=18)
    if k > 1: res(ax, (xl, y1), (6.9, y1), 1.2); cap(ax, (6.9, y1), (xr, y1), 1.1); d += [(xl, y1), (xr, y1)]; T(ax, 5.95, y1 + .45, '$R_2$', fs=18); T(ax, 7.9, y1 + .55, '$C_1$', fs=18)
    if k > 2: yb = yi + 1.95; L(ax, (.6, yi), (.6, yb)); cap(ax, (.6, yb), (2.6, yb), 1.1); res(ax, (2.6, yb), (xl, yb), 1.2); d += [(.6, yi), (xl, yb)]; T(ax, 1.6, yb + .55, '$C_3$', fs=18); T(ax, 3.8, yb + .45, '$R_3$', fs=18)
    dots(ax, *d)
def _typebode(ax, k):
    """asymptotic gain and computed phase, drawn over log frequency 0..4; the zeros are at x = 1.4, the poles at 2.6"""
    x = np.linspace(0, 4, 400); z, p = 1.4, 2.6; n = k - 1; g = 1.9 - x + n * (np.clip(x - z, 0, 9) - np.clip(x - p, 0, 9)) - (0 if k == 1 else .15 if k == 2 else .8); G = lambda v: 1.55 * v if k == 1 else 1.35 * v
    P = -270 + n * np.degrees(np.arctan(10 ** (x - z)) - np.arctan(10 ** (x - p))); Q = lambda v: v / 90 * 1.45; ax.set_ylim(-5, 3.4); ax.set_xlim(-1.1, 5.1); ax.axis('off')
    for q in (0, 4.1): L(ax, (q, -4.8), (q, 3.1))
    L(ax, (0, 0), (4.1, 0), lw=1.5); T(ax, -.12, 2.5, 'GAIN\n(dB)', ha='right', color=BLUE); T(ax, 4.25, 2.5, 'PHASE\n(deg)', ha='left', color=RED); T(ax, -.12, 0, '0', ha='right')
    m = (x > .08) & (x < 3.95) & (G(g) > -4) & (G(g) < 3); ax.plot(x[m], G(g[m]), color=BLUE, lw=3); ax.plot(x, Q(P), color=RED, lw=3)
    for v in (0, -90, -180, -270): L(ax, (4.02, Q(v)), (4.18, Q(v))); T(ax, 4.28, Q(v), str(v).replace('-', '−'), ha='left')
    at = lambda u: G(np.interp(u, x, g))
    if k == 1: T(ax, 1.75, at(1.3) + .35, 'GAIN', BLUE); T(ax, 2.75, at(2.5) + .3, '−1', BLUE); T(ax, 1, Q(-270) + .4, 'PHASE', RED)
    else:
        ax.plot([0, 4.1], [Q(-270)] * 2, color=GREY, lw=1.5, ls=(0, (5, 4))); T(ax, .28, at(.7) - .75, 'GAIN', BLUE, ha='left', fs=16) if k == 2 else T(ax, .2, -.5, 'GAIN', BLUE, ha='left', fs=16); T(ax, 1.05, at(.8) + .2, '−1', BLUE); T(ax, 2.0, at(2.0) + (.4 if k == 2 else .5), '0' if k == 2 else '+1', BLUE, ha='center' if k == 2 else 'right'); T(ax, *((3.75, -.45) if k == 2 else (3.5, .75)), '−1', BLUE)
        ar(ax, (2, Q(-270)), (2, Q(P[200])), style='<|-|>', lw=1.6); note(ax, 'BOOST', (2.04, Q((P[200] - 270) / 2)), (3.1, Q(P[200]) + .3), ha='left'); T(ax, .85, Q(P[85]) + .5, 'PHASE', RED, fs=16)
@fig('EE464/A14_type1_circuit')
def type1c(): f, ax = cv(-1, 11.4, -1.2, 5.0, .78); _type(ax, 1); return f
@fig('EE464/A14_type2_circuit')
def type2c(): f, ax = cv(-1, 11.4, -1.2, 5.6, .78); _type(ax, 2); return f
@fig('EE464/A14_type1_bode')
def type1b(): f, ax = plt.subplots(figsize=(8, 5.8)); _typebode(ax, 1); return f
@fig('EE464/A14_type2_bode')
def type2b(): f, ax = plt.subplots(figsize=(8, 5.8)); _typebode(ax, 2); return f
@fig('EE464/A14_type3')
def type3():
    f = plt.figure(figsize=(7.4, 9.4)); a = f.add_axes([0, .5, 1, .5]); a.set_xlim(-1, 11.4); a.set_ylim(-1.3, 5.6); a.set_aspect('equal'); a.axis('off'); _type(a, 3); _typebode(f.add_axes([.06, 0, .88, .5]), 3); return f

@fig('EE464/type_2_compensator')
def type2ex():
    f, ax = cv(-.6, 17.4, -.2, 10.4, .7); y1, y2 = 5.6, 3.0; xc = 8.4
    ax.add_patch(Rectangle((xc, 1.0), 8.8, 7.5, fc='#f7f8fa', ec=INK, lw=6, zorder=1)); T(ax, 15, 1.8, 'LM5015', fs=20, fontweight='bold')
    L(ax, (.7, 7.5), (1.7, 7.5), lw=2.6); T(ax, 1.2, 7.85, '$V_{OUT}$', BLUE, fs=18); res(ax, (1.2, y1), (1.2, 7.5), 1.0); T(ax, 1.55, 6.6, '$R_1$', ha='left', fs=18); L(ax, (1.2, y1), (1.2, y2)); res(ax, (1.2, 1.2), (1.2, y2), 1.0); T(ax, 1.55, 2.1, '$R_{FB}$', ha='left', fs=18); ax.add_patch(Polygon([(1.0, 1.2), (1.4, 1.2), (1.2, .95)], fc='white', ec=INK, lw=2, zorder=4))
    L(ax, (1.2, y1), (10.6, y1)); L(ax, (1.2, y2), (3.0, y2)); L(ax, (3, y2), (3, 4.0)); L(ax, (5.9, y2), (5.9, 4.0)); cap(ax, (3, 4.0), (5.9, 4.0), 1.1); res(ax, (3, y2), (4.5, y2), 1.0); cap(ax, (4.5, y2), (5.9, y2), 1.1); L(ax, (5.9, y2), (12.55, y2), (12.55, 6.1)); T(ax, 4.45, 4.6, '$C_1$', fs=18); T(ax, 3.75, 2.4, '$R_2$', fs=18); T(ax, 5.2, 2.4, '$C_2$', fs=18)
    p, m = opamp(ax, 12.2, 6.1, 1.2, '+'); L(ax, (10.6, y1), m); L(ax, p, (9.9, p[1]), (9.9, 7.2)); L(ax, (9.5, 7.2), (10.3, 7.2), lw=2.6); T(ax, 9.9, 7.55, '1.26 V', BLUE); T(ax, 10.7, 4.6, 'EA')
    q = 11.55; L(ax, (q - .35, 6.1), (q - .3, 6.1), z=7, lw=1.2); L(ax, (q - .3, 6.25), (q - .3, 5.95), z=7, lw=1.3); L(ax, (q - .2, 6.25), (q - .2, 5.95), z=7, lw=1.3); L(ax, (q - .2, 6.22), (q + .02, 6.22), (q + .02, 6.1), (12.2, 6.1), z=7, lw=1.2); L(ax, (q - .2, 5.98), (q + .02, 5.98), (q + .02, 5.8), z=7, lw=1.2); ax.add_patch(Polygon([(q - .07, 5.8), (q + .11, 5.8), (q + .02, 5.7)], fc='white', ec=INK, lw=1.1, zorder=7))
    L(ax, (12.2, 6.1), (13.2, 6.1)); batt(ax, (14.4, 6.1), (13.2, 6.1), .85, cells=1); T(ax, 13.85, 5.45, '1.3 V', BLUE); res(ax, (13.2, 6.1), (13.2, 7.7), .9); L(ax, (12.85, 7.7), (13.55, 7.7), lw=2.6); T(ax, 13.2, 8.03, 'VDD', fs=16); T(ax, 12.92, 6.95, '5k', ha='right', fs=16); dots(ax, (1.2, y1), (1.2, y2), (3, y2), (5.9, y2), (12.55, 6.1), (13.2, 6.1))
    L(ax, (14.4, 6.1), (14.95, 6.1)); ax.add_patch(Polygon([(14.9, 7.0), (14.9, 5.6), (16.1, 6.3)], fc='white', ec=INK, lw=2, zorder=4)); T(ax, 15.12, 6.62, '+', fs=15); T(ax, 15.12, 6.05, '\u2212', fs=15); L(ax, (16.1, 6.3), (16.9, 6.3)); T(ax, 15.9, 7.1, 'PWM', fs=16)
    for y, n in ((y1, 'FB'), (y2, 'COMP')): ax.add_patch(Rectangle((xc - .17, y - .17), .34, .34, fc='white', ec=INK, lw=1.8, zorder=7)); T(ax, xc + .3, y + .38, n, ha='left', fontweight='bold')
    ax.add_patch(Rectangle((2.55, 6.15), 5.55, 4.1, fc='white', ec=INK, lw=1.6, zorder=3)); T(ax, 2.8, 9.8, r'$F_{DC\_POLE} = 0$ Hz', ha='left', fs=18); T(ax, 2.8, 8.75, r'$F_{ZERO} = \dfrac{1}{2\pi R_2 C_2}$', ha='left', fs=18); T(ax, 2.8, 7.15, r'$F_{POLE} = \dfrac{1}{2\pi R_2 \left(\dfrac{C_1 C_2}{C_1 + C_2}\right)}$', ha='left', fs=18); return f

@fig('EE464/gain_vs_phase_margin')
def gain_pm():
    q = np.logspace(2, 6, 3000); s = 1j * q / 5e3; H = 1 / (1 + s / 3.16 + s * s); f, a, b = two(); c1, c2 = 5e3 * np.sqrt(2 - .1), None; g = lambda k: q[np.where(k * np.abs(H) >= 1)[0][-1]]; c1, c2 = g(1.0001), g(10)
    a.plot(q, db(10 * H), color=GREEN); a.plot(q, db(H), color=RED); b.plot(q, ph(H), color=INK); a.set_ylim(-100, 40); a.set_yticks(range(-100, 41, 20)); b.set_ylim(-200, 5); b.set_yticks([0, -50, -100, -150, -180, -200]); b.axhline(-180, color=GREY, lw=1.4, ls=(0, (5, 4))); a.axhline(0, color=GREY, lw=1.4); a.set_ylabel('Gain (dB)'); b.set_ylabel('Phase (deg)'); b.set_xlabel('Frequency (Hz)'); b.set_xlim(1e2, 1e6); b.set_xticks([1e2, 1e3, 1e4, 1e5, 1e6], [hz[v] for v in (1e2, 1e3, 1e4, 1e5, 1e6)])
    from matplotlib.patches import ConnectionPatch
    for c in (c1, c2): f.add_artist(ConnectionPatch((c, 0), (c, np.interp(c, q, ph(H))), 'data', 'data', axesA=a, axesB=b, color=BLUE, lw=1.8)); b.plot(c, np.interp(c, q, ph(H)), 'o', color=BLUE, ms=7); a.plot(c, 0, 'o', color=BLUE, ms=7)
    k = dict(arrowstyle='-|>', color=INK, lw=1.3); a.annotate('Increased modulator\ngain increases the\ncrossover (0 dB)\nfrequency', (c2 * .97, 1), (4.5e2, -52), arrowprops=k, ha='left', va='center'); a.text(5e4, 8, 'Modulator plus filter', color=GREEN); a.text(2.1e4, -86, 'Filter only', color=RED); b.text(1.5e2, -22, 'Both cases', va='top'); b.annotate('Phase margin is degraded', (c2 * 1.05, np.interp(c2, q, ph(H)) + 2), (4e4, -85), arrowprops=k, ha='left', va='center')
    for c, x in ((c1, 'right'), (c2, 'left')): m = 180 + np.interp(c, q, ph(H)); b.annotate(f'PM = {m:.0f}°', (c, -190), (-6 if x == 'right' else 6, 0), textcoords='offset points', ha=x, va='center', color=BLUE, fontsize=16)
    return f
@fig('EE464/bode_plot_with_controller')
def bode_ctrl():
    # corner frequencies fitted to the original curves
    q = np.logspace(1, 6, 4000); s = 1j * q; M = 10 ** (27.5 / 20) * (1 + s / 3e4) / (1 + s / 3.2e3 / 4 + (s / 3.2e3) ** 2) / (1 + s / 6e5); E = 510 / s * (1 + s / 3.17e3) ** 2 / (1 + s / 6e4) ** 2 * -1j * 1j; T0 = M * E; f, a, b = two(size=(10.8, 7.6))
    for H, c, l in ((T0, RED, '-'), (M, BLUE, (0, (5, 2))), (E, GREEN, (0, (6, 2, 1.5, 2)))): a.plot(q, db(H), color=c, ls=l); b.plot(q, ph(H), color=c, ls=l)
    a.set_ylim(-20, 50); a.set_yticks(range(-20, 51, 10)); b.set_ylim(-225, 90); b.set_yticks(range(-225, 91, 45)); a.axhline(0, color=GREY, lw=1.4); b.axhline(-180, color=GREY, lw=1.4, ls=(0, (5, 4))); a.set_ylabel('Gain (dB)'); b.set_ylabel('Phase (deg)'); b.set_xlabel('Frequency (Hz)'); b.set_xlim(1e1, 1e6); b.set_xticks(list(hz), list(hz.values())); c = q[np.where(np.abs(T0) >= 1)[0][-1]]; m = np.interp(c, q, ph(T0)); 
    for x in (a, b): x.axvline(c, color=INK, lw=1.2, ls=(0, (2, 3)))
    a.plot(c, 0, 'o', color=INK, ms=7); b.annotate('', (c, m), (c, -180), arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=1.6, mutation_scale=13, shrinkA=0, shrinkB=0)); b.text(c / 1.12, -203, 'Phase margin', ha='right', va='center', fontsize=16); a.text(130, 42, 'Complete loop', color=RED); a.text(4.6e3, 36, 'Modulator + filter', color=BLUE); a.text(26, 5, 'Error amplifier', color=GREEN, ha='left'); 
    b.text(12, 12, 'Modulator + filter', color=BLUE); b.text(2.2e4, 48, 'Error amplifier', color=GREEN); b.text(3e2, -122, 'Complete loop', color=RED); return f

def _fwd(ax, x, Vd=None, on=True):
    """output filter of the forward converter with the state variables, starting at x"""
    t = 3.8; res(ax, (x, t), (x + 2, t), 1.15); T(ax, x + 1, t - .5, '$r_L$', fs=20); ind(ax, (x + 2, t), (x + 4.1, t), 1.2); T(ax, x + 3.05, t - .45, '$L$', fs=20); L(ax, (x + 4.1, t), (x + 7.4, t)); ar(ax, (x + 2.5, t + .65), (x + 3.6, t + .65), RED); T(ax, x + 3.05, t + 1.0, '$x_1$', RED, fs=20); c = x + 4.7; res(ax, (c, 2.05), (c, t), 1.1); cap(ax, (c, 0), (c, 2.05), 1.1); T(ax, c + .35, 2.95, '$r_C$', ha='left', fs=20); T(ax, c - .4, 1.5, '+', BLUE); T(ax, c - .7, 1.02, '$x_2$', BLUE, fs=20); T(ax, c - .4, .55, '\u2212', BLUE); res(ax, (x + 7.4, 0), (x + 7.4, t), 1.1); T(ax, x + 7.0, 1.9, '$R$', fs=20); T(ax, x + 7.95, 1.9, '$v_o$', BLUE, fs=20); T(ax, x + 7.95, 2.6, '+', BLUE); T(ax, x + 7.95, 1.2, '\u2212', BLUE); dots(ax, (c, t), (c, 0)); return t, c
@fig('EE464/forward_controller')
def forward_ctrl():
    f, ax = cv(-1.6, 14.6, -2.6, 5.3, .8); t, c = _fwd(ax, 5.8); a, b, r, s = trafo(ax, 1.8, 2.6, 1.7, 1.2, 4, dc=False, core=False); T(ax, 1.8, 4.35, '$1:1$', fs=20); L(ax, (-.9, t), (a[0], t), a); L(ax, b, (b[0], .4)); lever(ax, (b[0], .4), (b[0], -1.6), 1.2, -1); L(ax, (b[0], -1.6), (b[0], -2.0), (-.9, -2.0)); L(ax, r, (r[0], t)); dio(ax, (r[0], t), (4.9, t), 1.1); L(ax, (4.9, t), (5.8, t)); L(ax, s, (s[0], 0), (13.2, 0)); dio(ax, (4.9, 0), (4.9, t), 1.1); dots(ax, (4.9, t), (4.9, 0)); T(ax, c + .45, 1.02, '$C$', ha='left', fs=20); T(ax, -.9, 3.2, '+', BLUE); T(ax, -.9, .9, '$V_d$', BLUE, fs=20); T(ax, -.9, -1.45, '\u2212', BLUE); return f
def _state(on):
    f, ax = cv(-1.2, 9.3, -.5, 5.4, .95); t, c = _fwd(ax, .4); L(ax, (0, t), (.4, t)); L(ax, (0, 0), (7.8, 0)); ar(ax, (5.6, t + .5), (6.9, t + .5), RED); T(ax, 6.25, t + .95, r'$(x_1 - C\dot{x}_2)$', RED, fs=20); ar(ax, (c, 2.2), (c, 1.75), RED, ms=18); T(ax, c + .3, 1.9, r'$C\dot{x}_2$', RED, ha='left', fs=20); T(ax, c + .45, 1.02, '$C$', ha='left', fs=20)
    if on: term(ax, (0, t), (0, 0)); T(ax, 0, 1.9, '$V_d$', BLUE, fs=20); T(ax, 0, 3.2, '+', BLUE); T(ax, 0, .6, '\u2212', BLUE)
    else: L(ax, (0, 0), (0, t)); T(ax, .25, 1.9, '$V_d = 0$', BLUE, ha='left', fs=20); T(ax, .4, 3.1, '+', BLUE); T(ax, .4, .7, '\u2212', BLUE)
    return f
@fig('EE464/forward_controller_on')
def fwd_on(): return _state(True)
@fig('EE464/forward_controller_off')
def fwd_off(): return _state(False)

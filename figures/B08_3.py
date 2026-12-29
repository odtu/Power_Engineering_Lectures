"""EE362/17: single-phase induction motors"""
from B08_h import *

@fig('EE362/B08_two_waves')
def two_waves():
    th = np.linspace(-np.pi, np.pi, 500); f, axs = plt.subplots(3, 1, figsize=(7.6, 7.4), gridspec_kw=dict(hspace=.3))
    for k, (a, w) in enumerate(zip(axs, (0, np.pi / 4, np.pi / 2))):
        F, B = .5 * np.cos(th - w), .5 * np.cos(th + w); a.spines[:].set_visible(False); a.set_xticks([]); a.set_yticks([]); a.plot(th, F + B, color=INK, lw=3.4); a.plot(th, F, color=RED); a.plot(th, B, color=BLUE, ls='--' if k == 0 else '-'); a.plot([-np.pi, 3.4], [0, 0], color=INK, lw=1.2); a.set_xlim(-3.9, 3.6); a.set_ylim(-1.1, 1.2); tx(a, -3.95, .95, ('$\\omega t=0$', '$\\omega t=45^\\circ$', '$\\omega t=90^\\circ$')[k], ha='left')
        if k: vec(a, (w - .75, .66), (w + .1, .66), '', RED, lw=2); vec(a, (-w + .75, -.0 + .66), (-w - .1, .66), '', BLUE, lw=2)
        tx(a, 3.55, -.17, '$\\theta_e$')
    tx(axs[0], .75, 1.02, 'sum', ha='left'); tx(axs[2], 1.6, .2, 'forward', RED, fontsize=15); tx(axs[2], -1.57, .2, 'backward', BLUE, fontsize=15); return f

@fig('EE362/B08_split_stator')
def split_stator():
    f, ax = canvas(7.4, 7.2, (-3.7, 3.7), (-3.6, 3.6)); ax.add_patch(Circle((0, 0), 3.35, fc=STEEL, ec=INK, lw=1.8)); ax.add_patch(Circle((0, 0), 2.02, fc='white', ec=INK, lw=1.6)); N = 24
    from matplotlib.patches import PathPatch
    def slot(q, y0, y1, fc, ec=INK, w=.17, lw=1.2, z=3): c, s = np.cos(q), np.sin(q); R = np.array([[c, -s], [s, c]]); p = np.array([(y0, -w), (y1, -w * 1.25), (y1, w * 1.25), (y0, w)]) @ R.T; ax.add_patch(Polygon(p, fc=fc, ec=ec, lw=lw, zorder=z))
    for k in range(N):
        q = 2 * np.pi * (k + .5) / N; main = min(abs(((np.degrees(q) - c + 180) % 360) - 180) for c in (90, 270)) < 61 ; aux = min(abs(((np.degrees(q) - c + 180) % 360) - 180) for c in (0, 180)) < 31
        slot(q, 2.02, 3.0, 'white')
        up = np.sin(q) > 0; right = np.cos(q) > 0
        if main and not aux:
            for r in (2.38, 2.82): ax.add_patch(Circle((r * np.cos(q), r * np.sin(q)), .165, fc=BLUE, ec=INK, lw=1, zorder=4)); tx(ax, r * np.cos(q), r * np.sin(q), '•' if up else '×', 'white', zorder=5, fontsize=13)
        if aux:
            for r in (2.2, 2.4, 2.6, 2.8):
                for e in (-.045, .045): ax.add_patch(Circle((r * np.cos(q) - e * 2 * np.sin(q), r * np.sin(q) + e * 2 * np.cos(q)), .068, fc=RED, ec=INK, lw=.7, zorder=4))
    ax.add_patch(Circle((0, 0), 1.88, fc=STEEL_TOP, ec=INK, lw=1.6)); [ax.add_patch(Circle((1.68 * np.cos(q), 1.68 * np.sin(q)), .1, fc='#e2a87a', ec=INK, lw=1)) for q in np.linspace(0, 2 * np.pi, 20)[:-1]]
    vec(ax, (-1.3, 0), (1.35, 0), '', BLUE); vec(ax, (0, -1.3), (0, 1.35), '', RED); tx(ax, .8, -.3, 'main', BLUE); tx(ax, .15, 1.0, 'auxiliary', RED, ha='left'); return f

@fig('EE362/B08_field_ellipse')
def field_ellipse():
    f, axs = plt.subplots(1, 3, figsize=(9.4, 5.6), gridspec_kw=dict(wspace=.1)); t = np.linspace(0, 2 * np.pi, 300)
    for a, p in zip(axs, (0, 30, 90)):
        q = np.radians(p); a.plot(np.cos(t), np.cos(t + q), color=INK, lw=3); a.set_xlim(-1.35, 1.35); a.set_ylim(-3.6, 1.4); a.set_aspect('equal'); a.axis('off'); a.plot([-1.2, 1.2], [0, 0], color=GREY, lw=1); a.plot([0, 0], [-1.2, 1.2], color=GREY, lw=1); a.set_title(f'$\\phi={p}^\\circ$', pad=2); z = np.exp(1j * q); F, B = abs(1 + z * -1j) / 2, abs(1 + z * 1j) / 2; F, B = max(F, B), min(F, B)
        for y, v, c, n in ((-2.0, F, RED, '$F_f$'), (-2.65, B, BLUE, '$F_b$')): a.add_patch(Rectangle((-.6, y - .17), v * 1.35, .34, fc=c, ec='none')); tx(a, -.72, y, n, c, ha='right'); tx(a, -.6 + v * 1.35 + .08, y, f'{v:.2f}', c, ha='left', fontsize=14)
        tx(a, 0, -3.3, f'$\\sin\\phi={np.sin(q):.1f}$', fontsize=18)
    return f

Zm, Za = 4.5 + 3.7j, 9.5 + 3.5j
@fig('EE362/B08_cap_choice')
def cap_choice():
    w = 100 * np.pi; V = 230; Im = V / Zm; C = np.r_[np.linspace(20e-6, 700e-6, 3000), np.linspace(.7e-3, 2, 4000)]; Ia = V / (Za + 1 / (1j * w * C)); x90 = Za.imag + Za.real * Zm.real / Zm.imag; C90 = 1 / (w * x90); i90 = V / (Za - 1j * x90); T = np.abs(Im) * np.abs(Ia) * np.sin(np.angle(Ia) - np.angle(Im)); k = np.argmax(T); i0 = V / Za
    print('Xc', x90, 'C90', C90 * 1e6, 'Im', abs(Im), np.degrees(np.angle(Im)), 'Ia90', abs(i90), np.degrees(np.angle(i90)), 'no C', abs(i0), np.degrees(np.angle(i0)), 'T90/T0', abs(i90) / (abs(i0) * np.sin(np.angle(i0) - np.angle(Im))), 'Cmax', C[k] * 1e6, T[k] / np.interp(C90, C, T), 'Vc', abs(i90) * x90)
    f, (a, b) = plt.subplots(2, 1, figsize=(7.4, 7.6), gridspec_kw=dict(height_ratios=[1.25, 1], hspace=.12)); a.set_aspect('equal'); a.axis('off'); a.set_xlim(-3, 46); a.set_ylim(-27, 17); a.plot(Ia.real, Ia.imag, color=RED, lw=1.4, ls=DASH); vec(a, (0, 0), (42, 0), '$\\hat V$', INK, off=(14, 0)); vec(a, (0, 0), (Im.real, Im.imag), '$\\hat I_{main}$', BLUE, off=(26, -4)); vec(a, (0, 0), (i90.real, i90.imag), '$\\hat I_{aux}$', RED, off=(-10, 14)); vec(a, (0, 0), (i0.real, i0.imag), '', '#e08a98', lw=2); note(a, 'without $C$', (i0.real, i0.imag), (33, -11), '#c05a6c')
    u, v = i90 / abs(i90) * 2.4, Im / abs(Im) * 2.4; a.plot([u.real, (u + v).real, v.real], [u.imag, (u + v).imag, v.imag], color=INK, lw=1.6); tx(a, 25.6, 6.5, 'larger $C$', RED, fontsize=14, ha='left')
    m = C < 700e-6; b.plot(C[m] * 1e6, T[m] / (abs(Im) * abs(i0) * np.sin(np.angle(i0) - np.angle(Im))), color=ORANGE); style(b, 'Capacitance (µF)', '$T_{st}$ / without $C$', '#a85a00'); b.set_xlim(0, 700); b.set_ylim(0, 4.4); y = np.interp(C90, C, T) / (abs(Im) * abs(i0) * np.sin(np.angle(i0) - np.angle(Im))); b.plot(C90 * 1e6, y, 'o', color=INK, ms=10, zorder=5); note(b, f'$90^\\circ$: {C90 * 1e6:.0f} µF', (C90 * 1e6, y), (330, 1.7)); b.axhline(1, color=GREY, lw=1.3, ls=DASH); return f

@fig('EE362/B08_split_rotor')
def split_rotor():
    f, axs = plt.subplots(1, 2, figsize=(8.8, 6.4), gridspec_kw=dict(wspace=.12))
    def br(a, y1, y0, m, x2, r, c):
        wire(a, (0, y1), (5.2, y1)); wire(a, (0, y0), (5.2, y0)); wire(a, (1.2, y1), (1.2, y1 - .1)); lc(a, (1.2, y0), (1.2, y1), c, 4, .26, w=min(1.6, .6 * (y1 - y0))); tx(a, 1.45, (y0 + y1) / 2 + (.35 if c != INK else 0), m, c, ha='left', fontsize=22); a.plot([1.2, 1.2], [y0, y1], 'o', color=INK, ms=6); a.add_patch(Rectangle((2.2, y1 - .2), 2, .5, fc='white', ec='none')); lc(a, (2.0, y1), (4.4, y1), c); tx(a, 3.2, y1 + .66, x2, c, fontsize=22); res(a, (5.2, y0), (5.2, y1), c); tx(a, 5.5, (y0 + y1) / 2, r, c, ha='left', fontsize=28)
    for a, t in zip(axs, ('One rotating field', 'Two rotating fields')): a.set_xlim(-.4, 7.1); a.set_ylim(-.6, 9.4); a.axis('off'); a.set_title(t, fontweight='bold')
    br(axs[0], 6.6, 1.8, '$X_m$', '$X_2$', '$\\frac{R_2}{s}$', INK); br(axs[1], 8.1, 5, '$X_m/2$', '$X_2/2$', '$\\frac{R_2}{2s}$', RED); br(axs[1], 3.3, .2, '$X_m/2$', '$X_2/2$', '$\\frac{R_2}{2(2-s)}$', BLUE); wire(axs[1], (0, 5), (0, 3.3)); tx(axs[1], 3.3, 5.75, 'forward', RED, fontsize=19); tx(axs[1], 3.3, .95, 'backward', BLUE, fontsize=19); return f

@fig('EE362/B08_two_slips')
def two_slips():
    f, ax = canvas(9, 5.6, (-1.25, 1.3), (-.62, .97)); ax.annotate('', (1.25, 0), (-1.2, 0), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.6, mutation_scale=18)); tx(ax, 1.22, -.1, '$n/n_s$')
    for x, c, s, y in ((-1, BLUE, 'backward\nfield', -.27), (0, INK, 'standstill', -.2), (.95, GREEN, 'rotor', -.4), (1, RED, 'forward field', .56)): ax.plot([x, x], [-.05, .05], color=c, lw=3)
    tx(ax, -1, -.2, 'backward field\n$-n_s$', BLUE); tx(ax, 0, -.13, '0'); ax.plot(.95, 0, 'o', color=GREEN, ms=14, zorder=5); note(ax, 'rotor, $0.95\\,n_s$', (.95, -.03), (.68, -.3), GREEN); vec(ax, (-1, 0), (-1, .001), '', BLUE) if False else None
    ax.plot([-1, -1], [0, .48], color=GREY, lw=1.1, ls=DASH); ax.plot([.95, .95], [0, .48], color=GREY, lw=1.1, ls=DASH); ax.annotate('', (.95, .42), (-1, .42), arrowprops=dict(arrowstyle='<|-|>', color=BLUE, lw=2, mutation_scale=17, shrinkA=0, shrinkB=0)); tx(ax, 0, .55, '$(2-s)\\,n_s$,  rotor current 97.5 Hz', BLUE); ax.plot([1, 1], [0, .8], color=GREY, lw=1.1, ls=DASH); note(ax, '$s\\,n_s$,  rotor current 2.5 Hz', (.975, .2), (.42, .2), RED); tx(ax, 1.0, .88, 'forward field, $+n_s$', RED); return f

# example motor: 0.18 kW, 230 V, 50 Hz, 4 poles
r1, x1, r2, x2, xm, Vs = 9., 11., 17., 9., 260., 230.; ws = 50 * np.pi
def zfb(s, k=.5): zr = k * (r2 / s + 1j * x2); return zr * 1j * k * xm / (zr + 1j * k * xm)
def sp(s): zf, zb = zfb(s), zfb(2 - s); I = Vs / (r1 + 1j * x1 + zf + zb); return I, zf, zb, abs(I) ** 2 * zf.real / ws, abs(I) ** 2 * zb.real / ws
@fig('EE362/B08_1ph_example')
def one_ph():
    s = np.linspace(1e-4, 1.9999, 1200); Tf, Tb = np.array([sp(q)[3:] for q in s]).T; f, ax = plot(7.4, 6, 'Speed $n/n_s$', 'Torque (N·m)'); n = 1 - s; ax.plot(n, Tf, color=RED, ls=DASH, lw=2); ax.plot(n, -Tb, color=BLUE, ls=DASH, lw=2); ax.plot(n, Tf - Tb, color=INK, lw=3.4); ax.axhline(0, color=INK, lw=1.1); ax.axvline(0, color=GREY, lw=1.1); I, zf, zb, a, b = sp(.05); print('I', abs(I), 'pf', np.cos(np.angle(I)), 'Zf', zf, 'Zb', zb, 'T', a, b, a - b, 'Pm', (a - b) * ws * .95, 'Pin', Vs * abs(I) * np.cos(np.angle(I)), 'eta', (a - b) * ws * .95 / (Vs * I.real)); print('r cu', .05 * a * ws, 1.95 * b * ws, 'Vf', abs(I * zf), 'Vb', abs(I * zb))
    ax.plot(.95, a - b, 'o', color=INK, ms=10, zorder=5); ax.set_xlim(-1, 1); tx(ax, .1, 3.55, 'forward', RED); tx(ax, -.12, -3.5, 'backward', BLUE); tx(ax, .32, .28, 'sum', ha='left'); note(ax, '$s=0.05$', (.95, a - b), (.62, -.45)); return f

@fig('EE362/B08_torque_ripple')
def torque_ripple():
    """steady state in the time domain: the stator field and the rotor currents of both sequences"""
    I, zf, zb, Tf, Tb = sp(.05); w = 100 * np.pi; t = np.linspace(0, .04, 1200); Ef, Eb = I * zf, I * zb; i = np.sqrt(2) * np.abs(I) * np.cos(w * t + np.angle(I)); v = np.sqrt(2) * Vs * np.cos(w * t)
    # air-gap flux linkage and rotor current of the forward and backward fields; torque from their products
    pf, pb = Ef / 1j, Eb / 1j                                 # flux phasors times w
    If, Ib = I, I                                              # each stator current component
    T0 = (Ef * np.conj(I)).real / ws - (Eb * np.conj(I)).real / ws; A = (Ef * I - Eb * I) / ws                                                        # pulsating part at 2w
    T = T0 + np.abs(A) * np.cos(2 * w * t + np.angle(A)); print('avg', T0, Tf - Tb, 'amplitude', abs(A)); f, axs = plt.subplots(2, 1, figsize=(7.4, 7), sharex=True, gridspec_kw=dict(hspace=.2)); a, b = axs; ms = t * 1e3; a.plot(ms, v * i, color=ORANGE); a.axhline(Vs * I.real, color=INK, ls=DASH, lw=1.6); style(a, '', '$p=v\\,i$ (W)', '#a85a00'); b.plot(ms, T, color=BLUE); b.axhline(T0, color=INK, ls=DASH, lw=1.6); style(b, 'Time (ms)', 'Torque (N·m)', BLUE); [q.axhline(0, color=INK, lw=1) for q in axs]; b.set_xlim(0, 40); tx(a, 39.5, Vs * I.real + 45, 'average', ha='right', fontsize=15, bbox=dict(fc='white', ec='none', pad=1.5)); tx(b, 39.5, T0 + .28, 'average', ha='right', fontsize=15, bbox=dict(fc='white', ec='none', pad=1.5)); return f

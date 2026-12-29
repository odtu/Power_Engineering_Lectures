from B16_h import *
from scipy.optimize import fsolve

def plane(lo, hi, x1=3.35):
    f, ax = canvas(9.4, 7, (-.75, x1), (lo - .1, hi + .1)); s = dict(arrowstyle='-|>', color=INK, lw=1.6, mutation_scale=18, shrinkA=0, shrinkB=0); ax.annotate('', (x1 - .15, 0), (-.3, 0), arrowprops=s); ax.annotate('', (0, hi), (0, lo), arrowprops=s); ax.text(x1 - .15, -.2, '$v_C$', color=BLUE, ha='center', va='center', fontsize=21); ax.text(.1, hi - .02, '$Z_0i_L$', color=RED, ha='left', va='center', fontsize=21); return f, ax
def way(ax, vs, is_, c, lw=3, at=.5):
    ax.plot(vs, is_, color=c, lw=lw); k = int(at * (len(vs) - 2)); ax.annotate('', (vs[k + 1], is_[k + 1]), (vs[k], is_[k]), arrowprops=dict(arrowstyle='-|>', color=c, lw=lw, mutation_scale=22, shrinkA=0, shrinkB=0))
@fig('EE464/B16_zvs_state_plane')
def zvs_plane():
    x = 1.4; f, ax = plane(-1.75, 2.0); t1, t2, t3, i, v, vx = zvs(x); u = np.linspace(t1, t2, 200); L = np.linspace(0, 1, 60); full = np.linspace(0, 2 * pi, 300); ax.plot(1 + x * np.cos(full), x * np.sin(full), color=GREY, lw=1.3, ls=DASH); ax.plot(1 + .7 * np.cos(full), .7 * np.sin(full), color=ORANGE, lw=1.8, ls=DASH)
    way(ax, L, x + 0 * L, BLUE); way(ax, v(u), i(u), BLUE, at=.35); i2 = float(i(t2)); way(ax, 0 * L, i2 + (x - i2) * L, BLUE, at=.75); ax.plot([1], [0], 'o', color=INK, ms=8); ax.text(1.0, .2, '$V_s$', ha='center', va='center', fontsize=19); q = -.75; ax.annotate('', (1 + x * np.cos(q), x * np.sin(q)), (1, 0), arrowprops=dict(arrowstyle='-|>', color=PURPLE, lw=2, mutation_scale=16, shrinkA=0, shrinkB=0)); ax.text(1.72, -.42, '$Z_0I_o$', color=PURPLE, ha='left', va='center', fontsize=19, bbox=dict(fc='white', ec='none', pad=.5))
    ax.text(-.1, x, '$t_3$', ha='right', va='center', fontsize=19); ax.text(1, x + .2, '$t_1$', ha='center', va='center', fontsize=19); ax.text(-.1, i2 - .12, '$t_2$', ha='right', va='center', fontsize=19); ax.annotate('$v_C=0$:\nswitch on', (0, -.5), (-.42, -.3), color=RED, ha='center', va='center', arrowprops=dict(arrowstyle='-', color=RED, lw=1.1), bbox=dict(fc='white', ec='none', pad=1), zorder=6); ax.text(2.3, 1.5, '$Z_0I_o<V_s$:\nnever reaches zero', color=ORANGE, ha='left', va='center'); return f

@fig('EE464/B16_zvs_vx')
def zvs_vx():
    """v_x over one period with its two areas"""
    x = 1.4; t1, t2, t3, i, v, vx = zvs(x); T_ = 9.5; t = np.linspace(-1.2, 12.5, 9000); u = np.where(t < 0, t + T_, np.where(t >= T_, t - T_, t)); q = vx(u); f, ax = bare(9.2, 5, (-2.3, 14.2), (-.62, 1.6)); s = (t >= 0) & (t <= t1); w = (t >= t3) & (t <= T_); shade(ax, t[s], q[s], color=BLUE, alpha=.45); shade(ax, t[w], q[w], color=BLUE, alpha=.18); ax.plot(t, q, color=BLUE, lw=3); tax(ax, -1.2, 13, 0, '$t$', zero=False); lab(ax, -1.4, 1, '$V_s$', BLUE, ha='right'); lab(ax, 6.1, 1.35, '$v_x(t)$', BLUE)
    m = np.trapezoid(vx(np.linspace(0, T_, 9000)), np.linspace(0, T_, 9000)) / T_; print('vx mean', m, 1 - (t3 - t1 / 2) / T_); dots(ax, -1.2, 12.6, m, GREEN); lab(ax, 12.75, m, '$V_o$', GREEN, ha='left'); note(ax, r'$\frac{1}{2}V_st_1$', (.2, .4), (1.9, .75), BLUE, fontsize=22); lab(ax, (t3 + T_) / 2, .62, '$V_s(T-t_3)$', BLUE, bbox=dict(fc='none', ec='none'))
    for z, n in ((0, '0'), (t1, '$t_1$'), (t2, '$t_2$'), (t3, '$t_3$'), (T_, '$T$')): lab(ax, z, -.14, n)
    span(ax, 0, t3, -.42, 'fixed'); span(ax, t3, T_, -.42, 'free', color=RED); return f
@fig('EE464/B16_zvs_two_fs')
def zvs_two():
    x = 1.4; t1, t2, t3, i, v, vx = zvs(x); f, ax = bare(10, 6.4, (-1.8, 28), (-2.75, 1.75)); t = np.linspace(0, 25, 9000)
    for y, T_, n in ((0, 15., 'low $f_s$'), (-2.3, 7.6, 'high $f_s$')):
        q = vx(t % T_); ax.fill_between(t, y, y + q, color=BLUE, alpha=.18, lw=0); ax.plot(t, y + q, color=BLUE); tax(ax, 0, 26, y, '$t$'); m = 1 - (t3 - t1 / 2) / T_; dots(ax, 0, 25, y + m, GREEN); lab(ax, 25.3, y + m, '$V_o$', GREEN, ha='left'); lab(ax, -.3, y + 1, '$V_s$', BLUE, ha='right'); lab(ax, 12.5, y + 1.42, n, fontsize=19)
        for k in range(int((25 - t3) / T_) + 1): span(ax, k * T_, k * T_ + t3, y - .28, 'off', fs=15)
    return f

@fig('EE464/B16_fundamental')
def fundamental():
    """square wave, its fundamental, and the current of a tank with Q = 3.2 at 1.19 f0"""
    Vdc, L, C, R, fs = 100., 100e-6, 100e-9, 10., 60e3; w = 2 * pi * fs; t = np.linspace(0, 2 / fs, 8000); h = np.arange(1, 400, 2); a = 4 * Vdc / pi / h; Z = R + 1j * (h * w * L - 1 / (h * w * C)); i = np.sum((a / abs(Z))[:, None] * np.sin(h[:, None] * w * t - np.angle(Z)[:, None]), axis=0); sq = Vdc * np.sign(np.sin(w * t)); Z0 = np.sqrt(L / C); r = fs * 2 * pi * np.sqrt(L * C); M = 1 / np.sqrt(1 + (Z0 / R) ** 2 * (r - 1 / r) ** 2)
    print('Q', Z0 / R, 'fs/f0', r, 'M', M, 'lag', np.degrees(np.angle(Z[0])), 'I1 pk', a[0] / abs(Z[0]), 'I3 pk', a[1] / abs(Z[1]), 'P', .5 * R * (a[0] / abs(Z[0])) ** 2, 'P exact', R * np.mean(i ** 2)); m = t * 1e6; f, (p, q) = plt.subplots(2, 1, figsize=(8.8, 7.8), sharex=True, gridspec_kw=dict(hspace=.14)); chart(p, '', '$v_i$ (V)', BLUE); chart(q, 'Time (µs)', '$i$ (A)', RED); p.plot(m, sq, color=BLUE); p.plot(m, a[0] * np.sin(w * t), color=BLUE, lw=1.8, ls=DASH); p.set_ylim(-150, 175); p.text(4.17, 134, r'fundamental $4V_{dc}/\pi$', color=BLUE, ha='left', va='bottom', fontsize=15)
    q.plot(m, i, color=RED, lw=3); q.plot(m, a[0] / abs(Z[0]) * np.sin(w * t - np.angle(Z[0])), color=INK, lw=1.5, ls=DASH); q.set_ylim(-11, 12.5); q.text(17.3, 9.8, 'dashed: fundamental only', fontsize=15) if 0 else q.text(11.2, 9.6, 'dashed: fundamental only', fontsize=15); q.axhline(0, color=INK, lw=1); p.axhline(0, color=INK, lw=1); p.set_xlim(0, m[-1]); z = np.angle(Z[0]) / w * 1e6
    for b in (p, q): b.axvline(1e6 / fs, color=GREY, lw=1.1, ls=DASH); b.axvline(1e6 / fs + z, color=RED, lw=1.1, ls=DASH)
    q.annotate('current lags', (1e6 / fs + z / 2, -6.2), (24.5, -9.2), color=RED, ha='left', va='center', arrowprops=dict(arrowstyle='-', color=RED, lw=1.1)); q.annotate('', (1e6 / fs + z, -6), (1e6 / fs, -6), arrowprops=dict(arrowstyle='<|-|>', color=RED, lw=1.2, mutation_scale=11, shrinkA=0, shrinkB=0)); return f

V_, CO, TD, FS_, LM = 400., 200e-12, 150e-9, 100e3, 344e-6
@fig('EE464/B16_half_bridge_coss')
def half_bridge():
    """half bridge with the output capacitances; the load current charges one and discharges the other"""
    d = circ(22); W(d, (0, 0), (0, 2.6)); vsrc(d, (0, 0), (0, 8), '$V_{dc}$'); W(d, (0, 8), (3.4, 8)); W(d, (0, 0), (3.4, 0))
    for y, n, g in ((6, '$S_1$', 't'), (2, '$S_2$', 'b')): q = switch(d, (3.4, y), 'mosfet', h=4 if 0 else 3.2, diode=True); T(d, (1.55, y + .75), n); W(d, (3.4, y + 1.6), (3.4, 8 if y > 4 else 4)); W(d, (3.4, y - 1.6), (3.4, 4 if y > 4 else 0)); W(d, (3.4, y + 1.45), (6.2, y + 1.45), color=PURPLE); W(d, (3.4, y - 1.45), (6.2, y - 1.45), color=PURPLE); d += elm.Capacitor().endpoints((6.2, y + 1.45), (6.2, y - 1.45)).color(PURPLE); T(d, (6.85, y), '$C_{oss}$', PURPLE, ha='left'); dot(d, (3.4, y + 1.45), (3.4, y - 1.45))
    W(d, (3.4, 4), (8.6, 4)); dot(d, (3.4, 4)); T(d, (3.0, 4.0), 'A', ha='right'); E(d, elm.Inductor2, (8.6, 4), (11.2, 4)); T(d, (9.9, 4.75), '$L_m$'); arr(d, (7.2, 4.35), (8.5, 4.35), RED); T(d, (7.9, 4.85), '$I_m$', RED); W(d, (11.2, 4), (12, 4)); T(d, (12.3, 4), r'$\dfrac{V_{dc}}{2}$', BLUE, ha='left'); dot(d, (12, 4), open=True); return d

def node(I0, t, L=LM):
    """voltage of A after S1 opens; L_m ends at V/2; the diode of S2 clamps at zero"""
    w = 1 / np.sqrt(L * 2 * CO); Z = np.sqrt(L / (2 * CO)); v = V_ / 2 + V_ / 2 * np.cos(w * t) - I0 * Z * np.sin(w * t); k = np.argmax(v <= 0) if (v <= 0).any() else None
    if k is not None: v = np.where(np.arange(len(t)) >= k, 0, v)
    return v
@fig('EE464/B16_dead_time_zvs')
def dead_time():
    f, ax = plot(8.4, 6.6, 'Time after $S_1$ opens (ns)', '$v_A$ (V)'); t = np.linspace(-40e-9, 230e-9, 6000); q = t >= 0; Im = V_ / (8 * LM * FS_); need = 2 * CO * V_ / TD; print('Im', Im, 'needed', need, 'time', 2 * CO * V_ / Im, 'Lm max', TD / (16 * CO * FS_), 'energy', .5 * LM * Im ** 2 * 1e6, CO * V_ ** 2 * 1e6)
    ax.axvspan(0, TD * 1e9, color=GREY, alpha=.12, lw=0); ax.text(75, 425, 'dead time 150 ns', color=GREY, ha='center', va='bottom')
    for I0, c, n in ((Im, BLUE, '1.45 A'), (.5, RED, '0.5 A')):
        v = np.full_like(t, V_); v[q] = node(I0, t[q]); k = t < TD; end = np.interp(TD, t, v); ax.plot(t[k] * 1e9, v[k], color=c, lw=3); ax.plot(t[~k] * 1e9, 0 * t[~k], color=c, lw=3 if c == BLUE else 3); 
        if end > 5: ax.plot([150, 150], [end, 0], color=c, lw=3); ax.annotate('hard: %.0f V left' % end, (150, end * .6), (160, end * .8), color=c, ha='left', va='center'); print('left', end, 'loss uJ', .5 * 2 * CO * end ** 2 * 1e6)
        else: j = np.argmax((v <= 0)); print('zero after', t[j] * 1e9)
    ax.text(40, 160, '$I_m=1.45$ A', color=BLUE, ha='right', va='center', bbox=dict(fc='white', ec='none', pad=1, alpha=.0)); ax.text(82, 335, '$0.5$ A', color=RED, ha='left', va='center'); ax.annotate('gate of $S_2$', (150, 0), (185, 90), ha='center', va='center', arrowprops=dict(arrowstyle='-', color=INK, lw=1.1)); ax.annotate('diode on: ZVS', (120, 0), (48, 40), color=BLUE, ha='center', va='center', arrowprops=dict(arrowstyle='-', color=BLUE, lw=1.1)); ax.set_xlim(-40, 230); ax.set_ylim(-15, 460); return f

def llc(x, Q, Ln=5.): return 1 / np.hypot(1 + (1 - 1 / x ** 2) / Ln, Q * (x - 1 / x))
@fig('EE464/B16_llc_gain')
def llc_gain():
    f, ax = plot(9, 7.2, '$f_s/f_r$', r'Gain $M=\dfrac{nV_o}{V_{in}/2}$'); x = np.linspace(.35, 1.8, 4000); Ln = 5.; xs = np.linspace(1 / np.sqrt(1 + Ln) + 1e-4, .9999, 600); im = lambda z, Q: z - 1 / z + Ln * z / (1 + (Q * Ln * z) ** 2)      # imaginary part of the input impedance / Z0
    mb = [llc(z, brentq(lambda q: im(z, q), 0, 1e3)) for z in xs]; ax.fill_between(xs, 0, mb, color=ORANGE, alpha=.14, lw=0); ax.axvspan(.35, xs[0], color=ORANGE, alpha=.14, lw=0); ax.plot(xs, mb, color=ORANGE, lw=1.8, ls=DASH); print('boundary', xs[::100], mb[::100])
    for Q, c in ((.2, BLUE), (.4, RED), (.8, PURPLE)): g = llc(x, Q); ax.plot(x, g, color=c); k = np.argmax(g); print('Q', Q, 'peak', x[k], g[k]); ax.text(*{.2: (.48, 2.4), .4: (.42, 1.17), .8: (.62, .78)}[Q], '$Q=%.1f$' % Q, color=c, ha='left', va='center')
    print('360V need', 400 / 360, 'at Q .4 f/fr', brentq(lambda z: llc(z, .4) - 400 / 360, .65, 1), 'and 420', brentq(lambda z: llc(z, .4) - 400 / 420, 1, 1.8)); ax.plot([1], [1], 'o', color=INK, ms=10, zorder=5); ax.annotate('$M=1$ for every load', (1, 1), (1.12, 1.3), ha='left', va='center', arrowprops=dict(arrowstyle='-', color=INK, lw=1.1)); ax.text(1.3, 1.9, 'inductive:\nZVS of the switches', color=INK, ha='center', va='center'); ax.text(.72, .25, 'capacitive: ZVS lost', color=ORANGE, ha='center', va='center'); ax.set_xlim(.35, 1.8); ax.set_ylim(0, 2.6); return f

# ---------- series resonant converter: exact steady state as in A16_3 (voltages / (V_d/2), currents / (V_d/2Z0)) ----------
def arc_(v0, i0, c): return lambda q: (c + (v0 - c) * np.cos(q) + i0 * np.sin(q), -(v0 - c) * np.sin(q) + i0 * np.cos(q))
def slr(M, g):
    if g > 2 * pi: return [(pi, 'T+', -2 * M, 0, 1 - M), (pi, 'D+', 2, 0, 1 + M), (g - 2 * pi, 'None', 2 * M, 0, None)]
    if g < pi:
        def F(u): vc, a = u; v1, i1 = arc_(-vc, 0, 1 - M)(a); v2, i2 = arc_(v1, i1, -1 - M)(g - a); return v2 - vc, i2
        vc, a = fsolve(F, (2, .7 * g)); v1, i1 = arc_(-vc, 0, 1 - M)(a); return [(a, 'T+', -vc, 0, 1 - M), (g - a, 'D-', v1, i1, -1 - M)]
    def F(u): v0, i0, a = u; v1, i1 = arc_(v0, i0, 1 - M)(a); v2, i2 = arc_(v1, 0, 1 + M)(g - a); return i1, v2 + v0, i2 + i0
    v0, i0, a = fsolve(F, (-1, 1.6, 2.2)); v1, _ = arc_(v0, i0, 1 - M)(a); return [(a, 'T+', v0, i0, 1 - M), (g - a, 'D+', v1, 0, 1 + M)]
SWAP = {'T+': 'T-', 'D+': 'D-', 'D-': 'D+', 'None': 'None'}
def src_switch(M, r, texts):
    """voltage and current of the upper position T+ / D+ over about 1.6 periods; r = fs/f0"""
    S = slr(M, pi / r); f, ax = bare(9.2, 7.6, (-.13, 1.78), (-4.1, 1.95)); P = 2 * pi / r; y = -2.6; seg = []; t0 = 0
    for rep in range(4):
        for (L, n, v0, i0, c) in S: seg.append((t0, L, n if rep % 2 == 0 else SWAP[n], 1 if rep % 2 == 0 else -1, v0, i0, c)); t0 += L
    mx = max(abs(arc_(v0, i0, c)(np.linspace(0, L, 200))[1]).max() for L, n, v0, i0, c in S if c is not None); k = 1.15 / mx; end = 1.62; last = None; J = {}
    for t0, L, n, s, v0, i0, c in seg:
        u = np.linspace(0, L, 300); z = (t0 + u) / P; ok = z <= end
        if not ok.any(): continue
        z = z[ok]; i = s * arc_(v0, i0, c)(u)[1][ok] if c is not None else 0 * z; up = n in ('T+', 'D+'); col = RED if n == 'T+' else PURPLE if n == 'D+' else GREY
        if n == 'None': ax.axvspan(z[0], z[-1], color=GREY, alpha=.13, lw=0); lv = None
        else: lv = 0 if up else 1.3; ax.plot([z[0], z[-1]], [lv, lv], color=BLUE, lw=3)
        if last is not None and lv is not None and last != lv: ax.plot([z[0]] * 2, [last, lv], color=BLUE, lw=3)
        last = lv if lv is not None else None; q = y + k * i if up else y + 0 * z; ax.plot(z, q, color=col if up else RED, lw=3)
        if up: ax.fill_between(z, y, q, color=col, alpha=.18, lw=0); ax.text((z[0] + z[-1]) / 2, y + (.3 if n == 'T+' else -.17), '$T_+$' if n == 'T+' else '$D_+$', color=col, ha='center', va='center', fontsize=18) if n == 'T+' else ax.text((z[0] + z[-1]) / 2, y + .22, '$D_+$', color=col, ha='center', va='center', fontsize=18)
        if up and abs(i[0]) > .02: ax.plot([z[0]] * 2, [y, q[0]], color=col, lw=3)
        if up and len(z) == 300 and abs(i[-1]) > .02: ax.plot([z[-1]] * 2, [q[-1], y], color=col, lw=3)
        J.setdefault(n, []).append((z[0], z[-1], k * i[0], k * i[-1]))
    tax(ax, 0, 1.68, 0, '$t$'); tax(ax, 0, 1.68, y, '$t$'); lab(ax, -.02, 1.3, '$V_d$', BLUE, ha='right'); lab(ax, -.02, 1.75, '$v_{T+}$', BLUE, ha='right', fontsize=20); lab(ax, -.02, y + 1.15, '$i_{T+}$', RED, ha='right', fontsize=20); print('fs/f0', r, 'peak i', mx, [(a, L) for L, a, *_ in S]); return f, ax, J, y
def callout(ax, xy, xt, s, c): ax.plot(*xy, 'o', mfc='none', mec=c, ms=17, mew=2.2, zorder=6); ax.annotate(s, xy, xt, color=c, ha='center', va='center', arrowprops=dict(arrowstyle='-', color=c, lw=1.2, shrinkB=9), bbox=dict(fc='white', ec='none', pad=1), zorder=7)
@fig('EE464/B16_src_above')
def src_above():
    f, ax, J, y = src_switch(.5, 1.25, 0); a = J['T+'][1]; b = J['T+'][0]; callout(ax, (a[0], y), (a[0] - .02, y + 1.35), 'on: diode conducts,\n$v=0$', GREEN); callout(ax, (b[1], y + b[3]), (b[1] + .2, y + 1.75), 'off: full current', ORANGE); return f
@fig('EE464/B16_src_below')
def src_below():
    f, ax, J, y = src_switch(.5, .8, 0); a = J['T+'][1]; b = J['T+'][0]; callout(ax, (a[0], y + a[2]), (a[0] - .22, y + 1.6), 'on: full voltage\nand current', ORANGE); callout(ax, (b[1], y), (b[1] + .05, y + 1.3), 'off: $i=0$', GREEN); return f
@fig('EE464/B16_src_dcm')
def src_dcm():
    f, ax, J, y = src_switch(.52, 1 / 2.35, 0); a = J['T+'][1]; b = J['T+'][0]; d = J['D+'][0]; callout(ax, (a[0], y), (a[0] - .12, y + 1.05), 'on: $i=0$', GREEN); callout(ax, (b[1], y), (b[1] + .16, y + .8), 'off: $i=0$', GREEN); ax.text((d[1] + .5) / 2, .65, 'nothing\nconducts', color=GREY, ha='center', va='center', fontsize=13, rotation=90); return f

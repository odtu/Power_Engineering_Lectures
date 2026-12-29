from B09_lib import *
from matplotlib.patches import Wedge
# traction motor with buried magnets: pole pairs, magnet flux, inductances, current limit, voltage limit (400 V dc, space vector PWM)
P4, LM, LD, LQ, IM, VM = 4, .08, .3e-3, .8e-3, 200., 400 / np.sqrt(3)
def tq(d, q): return 1.5 * P4 * (LM * q + (LD - LQ) * d * q)
def mtpa(I): d = (LM - np.sqrt(LM ** 2 + 8 * (LQ - LD) ** 2 * I ** 2)) / 4 / (LQ - LD); return d, np.sqrt(I * I - d * d)
D0, Q0 = mtpa(IM); PSI = np.hypot(LM + LD * D0, LQ * Q0); WB = VM / PSI
print('MTPA', D0, Q0, 'delta', np.degrees(np.arctan2(Q0, D0)), 'T', tq(D0, Q0), 'T at 90', tq(0, IM), 'base speed rpm', WB / P4 * 30 / np.pi, 'psi', PSI, 'kW', tq(D0, Q0) * WB / P4 / 1000, 'Ich', LM / LD)

@fig('EE462/B09_rotor_types')
def rotor_types():
    f, ax = cv((-3.6, 11.4), (-3.9, 4.3), .62); pol = lambda r, a: np.array([r * np.cos(np.radians(a)), r * np.sin(np.radians(a))])
    for x0, kind, t1, t2 in ((0, 's', 'Surface magnets', r'$L_d \approx L_q$'), (7.6, 'i', 'Buried magnets', r'$L_d < L_q$')):
        c = np.array([x0, 0]); R = 2.5; ax.add_patch(Circle(c, R if kind == 'i' else 2.15, fc=STEEL, ec=INK, lw=2, zorder=2))
        for k in range(4):
            a = 90 * k; col = RED if k % 2 == 0 else BLUE
            if kind == 's': ax.add_patch(Wedge(c, R, a - 36, a + 36, width=.36, fc=col, ec=INK, lw=1.5, zorder=3, alpha=.85))
            else:
                u, v = pol(1, a), pol(1, a + 90); ax.add_patch(Polygon([c + 1.62 * u + 1.2 * v, c + 1.98 * u + 1.2 * v, c + 1.98 * u - 1.2 * v, c + 1.62 * u - 1.2 * v], fc=col, ec=INK, lw=1.5, zorder=3, alpha=.85))
        ax.add_patch(Circle(c, .55, fc=STEEL_SIDE, ec=INK, lw=1.6, zorder=3)); vec(ax, c, c + (3.3, 0), '$d$', RED, 1, (4, 13)); vec(ax, c, c + pol(3.3, 45), '$q$', BLUE, 1, (12, 6)); T(ax, x0, 3.75, t1, fs=19); T(ax, x0, -3.4, t2, fs=20)
    return f
@fig('EE462/B09_torque_parts')
def torque_parts():
    d = np.linspace(0, 180, 1000); r = np.radians(d); m = 1.5 * P4 * LM * IM * np.sin(r); k = 1.5 * P4 * (LD - LQ) * IM ** 2 * np.sin(r) * np.cos(r); f, a = plot(8.6, 6.4, r'Angle $\delta$ of the current vector from the $d$ axis', 'Torque (Nm)'); a.axhline(0, color=INK, lw=1); a.axvline(90, color=GREY, lw=1.2, ls=DASH)
    a.plot(d, m, color=BLUE); a.plot(d, k, color=PURPLE); a.plot(d, m + k, color=RED, lw=3.4); j = np.argmax(m + k); a.plot(d[j], (m + k)[j], 'o', color=RED, ms=10); print('parts', d[j], (m + k)[j], m[j], k[j], m.max()); a.set_xlim(0, 180); a.set_xticks(range(0, 181, 30), [f'{q}°' for q in range(0, 181, 30)]); a.set_ylim(-72, 160)
    a.text(26, 62, 'magnet', color=BLUE, ha='right'); a.text(94, -28, 'reluctance', color=PURPLE, ha='left'); a.annotate(f'{d[j]:.0f}°, {(m + k)[j]:.0f} Nm', (d[j], (m + k)[j]), (0, 9), textcoords='offset points', ha='center', color=RED); a.text(161, 84, 'total', color=RED); return f

def plane(a):
    a.set_aspect('equal'); a.set_xlim(-295, 60); a.set_ylim(-8, 232); a.axis('off'); a.annotate('', (55, 0), (-290, 0), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.5)); a.annotate('', (0, 230), (0, -6), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.5)); a.text(50, -5, '$i_d$', ha='center', va='top'); a.text(8, 224, '$i_q$'); g = np.radians(np.linspace(90, 180, 200)); a.plot(IM * np.cos(g), IM * np.sin(g), color=BLUE, lw=2.4); a.text(-204, -4, '-200 A', ha='center', va='top', color=BLUE)
@fig('EE462/B09_mtpa')
def mtpa_plane():
    f, a = plt.subplots(figsize=(9.4, 6.6)); plane(a); d = np.linspace(-215, 30, 400)
    for t in (45, 90, tq(D0, Q0)): q = t / 1.5 / P4 / (LM + (LD - LQ) * d); m = q < 215; a.plot(d[m], q[m], color=LIGHT if t < 130 else ORANGE, lw=2.2); a.text(-220, q[0], f'{t:.0f} Nm', color=ORANGE if t > 130 else GREY, va='center', ha='right', fontsize=16)
    i = np.linspace(1, IM, 100); dd, qq = mtpa(i); a.plot(dd, qq, color=RED, lw=3.6); vec(a, (0, 0), (D0, Q0), '', INK, lw=2.4); a.plot(D0, Q0, 'o', color=RED, ms=11, zorder=6); a.text(D0 - 8, Q0 + 9, 'A', fontsize=20, fontweight='bold', ha='center'); a.text(-83, 77, r'$\hat I$', fontsize=20, ha='right'); a.text(-24, 118, 'MTPA', color=RED, fontsize=18, ha='center', bbox=dict(fc='white', ec='none', pad=1)); a.text(-203, 20, 'current limit', color=BLUE, ha='right'); angle(a, (0, 0), 34, 0, np.degrees(np.arctan2(Q0, D0)), r'$\delta$', rl=48); return f

def envelope(w):
    """largest torque at the electrical speed w inside both limits (search over the current plane)"""
    if w <= WB: return tq(D0, Q0), D0, Q0
    d, q = np.meshgrid(np.linspace(-IM, 0, 801), np.linspace(0, IM, 801)); ok = (d * d + q * q <= IM ** 2 + 1) & ((LM + LD * d) ** 2 + (LQ * q) ** 2 <= (VM / w) ** 2); t = np.where(ok, tq(d, q), -1); j = np.unravel_index(t.argmax(), t.shape); return t[j], d[j], q[j]
@fig('EE462/B09_limits_plane')
def limits_plane():
    f, a = plt.subplots(figsize=(9.4, 6.6)); plane(a); g = np.linspace(0, np.pi, 400)
    for k, s in ((1, '$\\omega_b$'), (1.5, '$1.5\\,\\omega_b$'), (3, '$3\\,\\omega_b$')):
        r = VM / WB / k; d, q = (-LM + r * np.cos(g)) / LD, r * np.sin(g) / LQ; m = (d > -292) & (d < 48); a.plot(d[m], q[m], color=GREEN, lw=2.1); y = np.interp(-250, d[::-1], q[::-1]) if k < 3 else None
        a.text(*((-286, y + 9) if k < 3 else (-266, 72)), s, color=GREEN, ha='left', va='bottom')
    pts = np.array([envelope(WB * k)[1:] for k in np.linspace(1, 3, 30)]); i = np.linspace(1, IM, 60); a.plot(*mtpa(i), color=RED, lw=3.4); a.plot(pts[:, 0], pts[:, 1], color=RED, lw=3.4, ls=(0, (3, 1.5))); a.plot(D0, Q0, 'o', color=RED, ms=11, zorder=6); a.plot(*pts[-1], 'o', color=RED, ms=11, zorder=6); a.text(D0 + 4, Q0 + 9, 'A', fontsize=20, fontweight='bold', ha='center'); a.text(pts[-1, 0] + 12, pts[-1, 1] - 4, 'B', fontsize=20, fontweight='bold', ha='left', va='top'); a.plot(-LM / LD, 0, '+', color=GREEN, ms=14, mew=2.4); a.text(-LM / LD, -5, r'$-\lambda/L_d$', color=GREEN, ha='center', va='top'); a.text(-140, 172, 'current limit', color=BLUE, ha='right') if 0 else None; print('B', pts[-1], envelope(3 * WB)); return f
@fig('EE462/B09_speed_envelope')
def speed_envelope():
    k = np.linspace(.01, 3, 60); t = np.array([envelope(WB * q)[0] for q in k]); n = k * WB / P4 * 30 / np.pi; p = t * k * WB / P4 / 1e3; f, a = plot(8.4, 6.2, 'Speed (rpm)', ''); a.plot(n, t, color=RED, lw=3); a.plot(n, p, color=ORANGE); a.set_xlim(0, n[-1]); a.set_ylim(0, 160); i0 = np.argmax(k > 1); a.plot(WB / P4 * 30 / np.pi, tq(D0, Q0), 'o', color=RED, ms=10); a.annotate('A', (WB / P4 * 30 / np.pi, tq(D0, Q0)), (4, 9), textcoords='offset points', fontsize=20, fontweight='bold'); a.plot(n[-1], t[-1], 'o', color=RED, ms=10, clip_on=False); a.annotate('B', (n[-1], t[-1]), (-12, 9), textcoords='offset points', fontsize=20, fontweight='bold'); a.text(400, 142, 'torque (Nm)', color=RED); a.text(1500, 11, 'power (kW)', color=ORANGE); a.axvline(WB / P4 * 30 / np.pi, color=GREY, lw=1.2, ls=DASH); a.text(7600, 120, 'field weakening', ha='center'); print('envelope end', t[-1], p[-1], p.max()); return f

"""EE464/06: what the two matrix formulas of state-space averaging give for buck, boost and buck-boost (computed from A1, A2, B1, B2, C)"""
from C11_lib import *
def mats(kind, L, C, R, rL=0.):
    """states iL, vC; output vC (positive output of the buck-boost: diode turned round)"""
    off = np.array([[-rL / L, -1 / L], [1 / C, -1 / (R * C)]]); on = np.array([[-rL / L, 0], [0, -1 / (R * C)]]); b = np.array([1 / L, 0]); z = 0 * b
    return {'buck': (off, off, b, z), 'boost': (on, off, b, b), 'bb': (on, off, b, z)}[kind]
def op(kind, D, Vd, **k): A1, A2, B1, B2 = mats(kind, **k); A = D * A1 + (1 - D) * A2; B = D * B1 + (1 - D) * B2; return A, B, -np.linalg.solve(A, B) * Vd
def Tp(kind, D, Vd, w, **k):
    A1, A2, B1, B2 = mats(kind, **k); A, _, X = op(kind, D, Vd, **k); e = (A1 - A2) @ X + (B1 - B2) * Vd; return np.array([np.linalg.solve(1j * q * np.eye(2) - A, e)[1] for q in w])
@fig('EE464/C11_dc_gain')
def dc_gain():
    f, a = plot(8.6, 6.2, 'Duty cycle $D$', '$V_o\\,/\\,V_d$'); D = np.linspace(0, .985, 400); k = dict(L=50e-6, C=1e-4, R=6.)
    for kind, ideal, c, n, xy in (('buck', lambda d: d, BLUE, 'buck', (.86, .55)), ('boost', lambda d: 1 / (1 - d), RED, 'boost', (.47, 2.3)), ('bb', lambda d: d / (1 - d), ORANGE, 'buck-boost', (.8, 1.35))):
        y = np.array([op(kind, d, 1., rL=.15, **k)[2][1] for d in D]); a.plot(D, y, color=c, lw=3.2); g = ideal(D) < 6; a.plot(D[g], ideal(D)[g], color=c, lw=1.6, ls=(0, (5, 4))); a.text(*xy, n, color=c, ha='center', va='center', fontsize=20, bbox=dict(fc='white', ec='none', pad=1)); print(kind, op(kind, .5, 1., **k)[2], y.max())
    a.set_xlim(0, 1); a.set_ylim(0, 5); a.text(.03, 4.65, 'dashed: ideal\nsolid: coil resistance 2.5 % of $R$', va='top', fontsize=19); return f
@fig('EE464/C11_ac_gain')
def ac_gain():
    F = np.logspace(2, 5, 500); f, (a, b) = plt.subplots(2, 1, figsize=(8.6, 7.4), sharex=True, gridspec_kw=dict(hspace=.12)); k = dict(L=50e-6, C=1e-4, R=6.)
    for kind, c, n in (('buck', BLUE, 'buck'), ('boost', RED, 'boost')): H = Tp(kind, .5, 12., 2 * np.pi * F, **k); a.semilogx(F, 20 * np.log10(abs(H)), color=c, lw=3.2, label=n); b.semilogx(F, np.degrees(np.unwrap(np.angle(H))), color=c, lw=3.2); print(n, 20 * np.log10(abs(H[0])), np.degrees(np.unwrap(np.angle(H)))[-1])
    w = .25 * 6 / 50e-6; print('RHP zero', w / 2 / np.pi)
    for x in (a, b): x.spines[['top', 'right']].set_visible(False); x.grid(color=SOFT, lw=1.2); x.set_xlim(1e2, 1e5)
    a.set_ylabel('Gain (dB)'); b.set_ylabel('Phase (degrees)'); b.set_xlabel('Frequency (Hz)'); a.set_ylim(-60, 60); a.set_yticks([-40, 0, 40]); b.set_ylim(-280, 10); b.set_yticks([0, -90, -180, -270]); a.text(3.2e4, 9, 'boost', color=RED, fontsize=20, ha='center'); a.text(1.1e4, -46, 'buck', color=BLUE, fontsize=20, ha='center')
    b.text(3e4, -168, 'buck: \u2212180°', color=BLUE, ha='center', fontsize=19); b.text(7e3, -262, 'boost: \u2212270°', color=RED, ha='right', va='center', fontsize=19); return f

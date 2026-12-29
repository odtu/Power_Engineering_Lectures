"""EE464/06: the converter of the lecture (Mohan 10-1), its loop, and switched and averaged simulation"""
from A14_lib import *
VD, L_, C_, RC, RL, R_, FSW, VP = 8.0, 5e-6, 2e-3, .01, .02, .2, 200e3, 2.0
TS = 1 / FSW; W0, WZ = 1 / np.sqrt(L_ * C_), 1 / (RC * C_)
def Tp(f, R=R_, rC=RC, rL=RL):
    """duty cycle to output voltage, exact"""
    s = 2j * np.pi * np.asarray(f, float); zc = rC + 1 / (s * C_); z = R * zc / (R + zc); return VD * z / (z + rL + s * L_)
# type 3 amplifier: both zeros at the LC resonance, poles at the ESR zero and at half the switching frequency, crossover at a tenth of the switching frequency
FC = FSW / 10; WP2 = np.pi * FSW
shape = lambda f: (1 + 2j * np.pi * f / W0) ** 2 / (2j * np.pi * f) / (1 + 2j * np.pi * f / WZ) / (1 + 2j * np.pi * f / WP2)
KI = VP / abs(Tp(FC) * shape(FC))
Gc = lambda f: KI * shape(np.asarray(f, float)); T3 = lambda f: Gc(f) * Tp(f) / VP
def pm(T, lo=2, hi=6):
    f = np.logspace(lo, hi, 200001); m = np.abs(T(f)); i = np.where(m >= 1)[0][-1]; return f[i], 180 + np.degrees(np.unwrap(np.angle(T(f))))[i]
def switched_buck(d, t_end, x0, n=200, R=R_, load=0.0):
    """exact states of the switched buck converter sampled n times per period; d = function of time (sampled once per period)"""
    k = int(round(t_end / TS)); h = TS / n; a = R * RC / (R + RC); b = R / (R + RC); A = np.array([[-(RL + a) / L_, -b / L_], [b / C_, -1 / (C_ * (R + RC))]]); B = np.array([VD / L_, 0])
    from scipy.linalg import expm
    Ad = expm(A * h); Bd = np.linalg.solve(A, (Ad - np.eye(2)) @ B); x = np.array(x0, float); X = [x]; D = []
    for j in range(k):
        m = d(j * TS)
        for i in range(n): on = np.clip(m * n - i, 0, 1); x = Ad @ x + Bd * on; X.append(x); D.append(m)
    X = np.array(X); return np.arange(len(X)) * h, X[:, 0], a * X[:, 0] + b * X[:, 1], np.array(D)
def clean(ax):
    ax.spines[['top', 'right']].set_visible(False); ax.grid(color=SOFT, lw=1.2); ax.set_axisbelow(True)
def bode2(curves, size=(8.6, 7.4), xl=(100, 1e6), gy=(-60, 55), py=(-190, 5), unit='$v_o/d$'):
    f, a, b = two(size=size, h=(1.25, 1)); q = np.logspace(np.log10(xl[0]), np.log10(xl[1]), 3000)
    for fn, c, ls in curves: a.plot(q, db(fn(q)), color=c, ls=ls); b.plot(q, ph(fn(q)), color=c, ls=ls)
    a.set_ylim(*gy); b.set_ylim(*py); a.set_ylabel('Gain (dB)'); b.set_ylabel('Phase (deg)'); b.set_xlabel('Frequency (Hz)'); b.set_xlim(*xl); m = [v for v in hz if xl[0] <= v <= xl[1]]; b.set_xticks(m, [hz[v] for v in m]); b.set_yticks([v for v in range(-270, 91, 45) if py[0] <= v <= py[1]]); return f, a, b

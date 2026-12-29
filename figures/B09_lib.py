"""Helpers of package B09: the example induction motor and small plotting shortcuts."""
from A09_lib import *
from scipy.linalg import expm
# 7.5 kW, 400 V (Y), 50 Hz, 4 poles; ohms per phase at 50 Hz
R1, X1, XM, R2, X2, V1, PP = .72, 1.6, 45., .70, 1.6, 400 / np.sqrt(3), 2
NS = 1500
def thev(v=V1, k=1.0):
    """Thevenin source at the frequency k * 50 Hz"""
    zm = 1j * XM * k; z = R1 + 1j * X1 * k; q = zm / (z + zm); return abs(v * q), z * q
def torque(s, v=V1, k=1.0, r2=R2):
    s = np.where(np.abs(s) < 1e-9, 1e-9, s); vt, zt = thev(v, k); ws = 2 * np.pi * 50 * k / PP
    return 3 * vt ** 2 * r2 / s / ws / ((zt.real + r2 / s) ** 2 + (zt.imag + X2 * k) ** 2)
def clean(a, grid=True):
    a.spines[['top', 'right']].set_visible(False)
    if grid: a.grid(color=SOFT, lw=1.1); a.set_axisbelow(True)
def bare(a): a.spines[:].set_visible(False); a.set_xticks([]); a.set_yticks([])
def lead(a, s, xy, xt, color=INK, **k): note(a, s, xy, xt, color, **k)
DASH = (0, (5, 4))
VD = 540.
def cm_legs(mf=9, ma=.8, N=36000):
    t = np.arange(N) / N; c = 1 - 4 * np.abs(((mf * t + .25) % 1) - .5); return t, np.array([ma * np.sin(2 * np.pi * t - 2 * np.pi / 3 * k) > c for k in range(3)]).astype(float), c

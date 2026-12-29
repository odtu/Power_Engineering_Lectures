"""EE361/04 magnetic circuits: field of the exercise core with a 3 mm gap, solved in 2D (vector potential, finite volumes)"""
from kit import *
import functools
def _t(ax, x, y, s, color=INK, **kw): return ax.text(x, y, s, color=color, ha=kw.pop('ha', 'center'), va=kw.pop('va', 'center'), **kw)
MU0 = 4e-7 * np.pi
W, LW, G = 175., 50., 3.                          # outer size, limb width, gap (mm): mean length 4 x 125 = 500 mm, area 50 x 50 mm
COIL = dict(y0=52.5, y1=122.5, t=8.)              # winding on the left limb
@functools.lru_cache
def field(gap=G, NI=50., mur=4000.):
    """returns node coordinates (mm) and the vector potential A (Wb/m); the gap is in the middle of the right limb"""
    import scipy.sparse as sp, scipy.sparse.linalg as sl
    def lines(marks, lo, hi, fine):                # grid lines: every mark is a line; fine spacing near `fine`, coarser away from it
        q = [lo]
        while q[-1] < hi: q.append(q[-1] + np.clip(.12 * min(abs(q[-1] - f) for f in fine), .3, 6 if -20 < q[-1] < W + 20 else 40))
        q = np.array(q); q[-1] = hi
        for m in marks: q[np.argmin(abs(q - m))] = m
        return np.unique(q)
    c = W / 2; t = COIL['t']; x = lines((0, LW, W - LW, W, -t, LW + t), -500, 700, (0, LW, W - LW, W)); y = lines((0, LW, W - LW, W, c - G / 2, c + G / 2, COIL['y0'], COIL['y1']), -500, 700, (LW, W - LW, c - G / 2, c + G / 2, c, 0, W))
    xc, yc = (x[1:] + x[:-1]) / 2, (y[1:] + y[:-1]) / 2; X, Y = np.meshgrid(xc, yc, indexing='ij'); iron = (X > 0) & (X < W) & (Y > 0) & (Y < W) & ~((X > LW) & (X < W - LW) & (Y > LW) & (Y < W - LW)) & ~((X > W - LW) & (abs(Y - c) < gap / 2))
    nu = 1 / (MU0 * np.where(iron, mur, 1.)); inside = (Y > COIL['y0']) & (Y < COIL['y1']); S = t * (COIL['y1'] - COIL['y0']) * 1e-6; J = NI / S * (inside & (X > LW) & (X < LW + t)).astype(float) - NI / S * (inside & (X < 0) & (X > -t)); dx, dy = np.diff(x), np.diff(y)
    nx, ny = len(x), len(y); n = lambda i, j: i * ny + j; I, Q, V = [], [], []; b = np.zeros(nx * ny); i, j = np.meshgrid(range(nx - 1), range(ny - 1), indexing='ij')
    def link(a, c, g): I.extend([a, c, a, c]); Q.extend([a, c, c, a]); V.extend([g, g, -g, -g])
    gx = nu * (dy[None, :] / dx[:, None]) / 2; gy = nu * (dx[:, None] / dy[None, :]) / 2
    link(n(i, j).ravel(), n(i + 1, j).ravel(), gx.ravel()); link(n(i, j + 1).ravel(), n(i + 1, j + 1).ravel(), gx.ravel()); link(n(i, j).ravel(), n(i, j + 1).ravel(), gy.ravel()); link(n(i + 1, j).ravel(), n(i + 1, j + 1).ravel(), gy.ravel())
    q = J * dx[:, None] * dy[None, :] * 1e-6 / 4
    for a in (0, 1):
        for e in (0, 1): np.add.at(b, n(i + a, j + e).ravel(), q.ravel())
    K = sp.csr_matrix((np.concatenate(V), (np.concatenate(I), np.concatenate(Q))), shape=(nx * ny,) * 2); edge = np.zeros((nx, ny), bool); edge[[0, -1], :] = True; edge[:, [0, -1]] = True; fr = np.flatnonzero(~edge.ravel()); A = np.zeros(nx * ny); A[fr] = sl.spsolve(K[fr][:, fr].tocsc(), b[fr]); return x, y, A.reshape(nx, ny)
def at(f, px, py):
    from scipy.interpolate import RegularGridInterpolator
    return RegularGridInterpolator(f[:2], f[2])((px, py))
def report():
    d = .05; f0, f = field(gap=0.), field(); F = lambda f, y, a, b: float(at(f, b, y) - at(f, a, y)) * d * 1e6
    c = W / 2; print('no gap: left limb', F(f0, c, 0, LW), 'ideal 1257 uWb'); y = c; L, R = F(f, y, 0, LW), F(f, y, W - LW, W); zone = F(f, y, W - LW - 37.5, 700); tot = zone
    print('gap: left limb', L, 'gap between the faces', R, 'gap with fringing (window half .. outside)', tot, 'yoke-right limb', F(f, W - LW, W - LW, W), 'mid top', float(at(f, W / 2, W) - at(f, W / 2, W - LW)) * d * 1e6); print('ideal gap 50.27 uWb (series, no fringing)'); return f

def _lines(ax, f, n, dense=1, **kw):
    """flux lines with equal flux between them (fringing and leakage `dense` times closer); main flux blue, fringing flux orange, leakage purple"""
    x, y, A = f; c = W / 2; mid = float(at(f, W / 2, c)); a0, a1 = float(at(f, W, c)), float(at(f, W - LW, c)); lo, hi = sorted((A.min(), A.max())); s = mid / n; b0, b1 = sorted((a0, a1)); grid = lambda d: (np.arange(int(lo / d) - 2, int(hi / d) + 2) + .5) * d
    for q in [*(v for v in grid(s) if b0 < v < b1), *(v for v in grid(s / dense) if not b0 < v < b1)]:
        if not lo < q < hi: continue
        col = PURPLE if q > mid or q < 0 else GREEN if min(a0, a1) < q < max(a0, a1) else ORANGE
        ax.contour(x, y, A.T, levels=[q], colors=[col], linewidths=kw.get('lw', 1.6), linestyles='solid', zorder=5)
def _core2(ax):
    c = W / 2; ax.add_patch(Polygon([(0, 0), (W, 0), (W, c - G / 2), (W - LW, c - G / 2), (W - LW, LW), (LW, LW), (LW, W - LW), (W - LW, W - LW), (W - LW, c + G / 2), (W, c + G / 2), (W, W), (0, W)], fc=STEEL, ec=INK, lw=1.8, zorder=1))

@fig('EE361/B01_fringing')
def fringing():
    """the lines bulge out of the gap: field solution"""
    f, ax = plt.subplots(figsize=(8.6, 6.2)); ax.set_aspect('equal'); ax.axis('off'); c = W / 2; _core2(ax); _lines(ax, field(), 30, lw=1.9); ax.set_xlim(98, 202); ax.set_ylim(c - 33, c + 33)
    ax.annotate('', (W, c + 26), (W - LW, c + 26), arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=1.4, mutation_scale=14, shrinkA=0, shrinkB=0), zorder=8); _t(ax, W - LW / 2, c + 29.6, '$a = 50$ mm', bbox=dict(fc=STEEL, ec='none', pad=1), zorder=8)
    ax.annotate('$g = 3$ mm', (W - 1, c), (190, c - 14), ha='center', va='center', arrowprops=dict(arrowstyle='-', color=INK, lw=1.2), zorder=8, bbox=dict(fc='white', ec='none', pad=2)); _t(ax, 109, c + 27, 'fringing\nflux', ORANGE, bbox=dict(fc='white', ec='none', pad=2), zorder=8); _t(ax, 191, c + 27, 'fringing\nflux', ORANGE, bbox=dict(fc='white', ec='none', pad=2), zorder=8); return f

@fig('EE361/B01_leakage')
def leakage():
    f, ax = plt.subplots(figsize=(7.4, 7.2)); ax.set_aspect('equal'); ax.axis('off'); _core2(ax); _lines(ax, field(), 12, 4); t = COIL['t']; h = COIL['y1'] - COIL['y0']
    for x, s in ((-t, 'o'), (LW, 'x')):
        for k in range(5):
            q = COIL['y0'] + (k + .5) * h / 5; ax.add_patch(Circle((x + t / 2, q), 5.2, fc='#f4b66a', ec=INK, lw=1.3, zorder=7)); ax.plot(x + t / 2, q, '.' if s == 'o' else 'x', color=INK, ms=7, mew=1.6, zorder=8)
    ax.set_xlim(-56, 238); ax.set_ylim(-24, 218); _t(ax, 87, 206, 'main flux', GREEN); _t(ax, -27, 160, 'leakage', PURPLE, bbox=dict(fc='white', ec='none', pad=2), zorder=9); _t(ax, 87, -16, 'purple and orange lines drawn 4 times denser', GREY, fontsize=14, bbox=dict(fc='white', ec='none', pad=1), zorder=9); _t(ax, 206, 160, 'fringing', ORANGE, bbox=dict(fc='white', ec='none', pad=2), zorder=9); return f

@fig('EE361/B01_leakage_circuit')
def leakage_circuit():
    f, ax = canvas(7.4, 6.4, (-1.6, 10.6), (-1.2, 6.6))
    def res(x, y, n, col=INK, v=True, l=1.3, off=.45):
        z = np.linspace(-l / 2, l / 2, 8); q = np.array([0, *(.26 * (-1) ** k for k in range(6)), 0]); a = ([x, x], [y - l / 2, y + l / 2]) if v else ([x - l / 2, x + l / 2], [y, y]); ax.plot(*a, color='white', lw=6, zorder=3); ax.plot(*((x + q, y + z) if v else (x + z, y + q)), color=col, lw=2.3, zorder=4, solid_joinstyle='round'); _t(ax, x + (off if v else 0), y + (0 if v else .75), n, col, ha='left' if v else 'center', fontsize=21)
    wire(ax, (.6, 0), (.6, 5), (8.6, 5), (8.6, 0), (.6, 0)); wire(ax, (5.2, 5), (5.2, 0), color=PURPLE); [ax.plot(5.2, y, 'o', color=INK, ms=7, zorder=5) for y in (0, 5)]
    ax.add_patch(Circle((.6, 2.5), .62, fc='white', ec=INK, lw=2.2, zorder=4)); _t(ax, -.3, 2.5, '$NI$', ha='right', fontsize=20); _t(ax, .15, 3.45, '+'); _t(ax, .15, 1.55, '\u2212')
    res(2.6, 5, r'$\mathcal{R}_c$', v=False); res(5.2, 2.5, r'$\mathcal{R}_l$', PURPLE); res(8.6, 2.5, r'$\mathcal{R}_g$')
    vec(ax, (3.6, 5), (4.6, 5), color=GREEN); _t(ax, 4.15, 5.65, r'$\Phi$', GREEN, fontsize=20); vec(ax, (5.2, 4.7), (5.2, 3.7), color=PURPLE); _t(ax, 4.65, 4.1, r'$\Phi_l$', PURPLE, fontsize=20); vec(ax, (6.5, 5), (7.5, 5), color=GREEN); _t(ax, 7.0, 5.65, r'$\Phi_g$', GREEN, fontsize=20); return f
if __name__ == '__main__': report()

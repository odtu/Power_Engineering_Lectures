"""Package B02, helpers: field solver, B-H models, small drawing tools (EE361/05 to 09, 23, 24)."""
from kit import *
import kit
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve
MU0 = 4e-7 * np.pi
RHO = 1.72e-8                                                        # copper, 20 C
def tip(ax, p, d, color=INK, size=17, z=5):
    """arrow head at p in the direction d"""
    d = np.array(d, float); d /= np.hypot(*d); p = np.array(p, float); ax.annotate('', p + .012 * d, p - .012 * d, arrowprops=dict(arrowstyle='-|>', color=color, lw=.1, mutation_scale=size, shrinkA=0, shrinkB=0), zorder=z)
def oval(ax, c, a, b, t0=0, t1=360, color=INK, lw=2, arrows=(), rev=False, z=3, ls='-'):
    """ellipse arc; arrows = angles with a head, anticlockwise unless rev"""
    t = np.radians(np.linspace(t0, t1, 200)); ax.plot(c[0] + a * np.cos(t), c[1] + b * np.sin(t), color=color, lw=lw, zorder=z, ls=ls); s = -1 if rev else 1
    for q in np.radians(arrows): tip(ax, (c[0] + a * np.cos(q), c[1] + b * np.sin(q)), (-s * a * np.sin(q), s * b * np.cos(q)), color, z=z + .1)
def out(ax, x, y, r=.13, color=BLUE, z=3):
    """field or current towards the reader"""
    ax.add_patch(Circle((x, y), r, fc='white', ec=color, lw=1.6, zorder=z)); ax.add_patch(Circle((x, y), r * .3, fc=color, ec=color, zorder=z + .1))
def into(ax, x, y, r=.13, color=BLUE, z=3):
    ax.add_patch(Circle((x, y), r, fc='white', ec=color, lw=1.6, zorder=z)); q = r * .68; [ax.plot([x - q, x + q], [y - s * q, y + s * q], color=color, lw=1.6, zorder=z + .1) for s in (1, -1)]
def bare(axs):
    for a in np.ravel(axs): a.spines[:].set_visible(False); a.set_xticks([]); a.set_yticks([])
def solve2d(x, y, mur, J):
    """static field in a plane section: div(1/mu grad A) = -J, A = 0 on the border. x, y: node lines; mur, J: values of the cells (ny-1, nx-1). Returns A at the nodes (Wb/m)."""
    nx, ny = len(x), len(y); hx, hy = np.diff(x), np.diff(y); nu = 1 / (MU0 * mur); idx = lambda j, i: j * nx + i; I, K, V = [], [], []; rhs = np.zeros(nx * ny)
    # finite elements on rectangles split into edges: conductance of an edge = sum over the two cells beside it of nu * (half the cell width) / length
    gx = np.zeros((ny, nx - 1)); gx[:-1] += nu * hy[:, None] / 2; gx[1:] += nu * hy[:, None] / 2; gx /= hx[None]
    gy = np.zeros((ny - 1, nx)); gy[:, :-1] += nu * hx[None] / 2; gy[:, 1:] += nu * hx[None] / 2; gy /= hy[:, None]
    q = J * hx[None] * hy[:, None] / 4; R = np.zeros((ny, nx)); R[:-1, :-1] += q; R[1:, :-1] += q; R[:-1, 1:] += q; R[1:, 1:] += q
    jj, ii = np.mgrid[0:ny, 0:nx - 1]; a, b, g = idx(jj, ii).ravel(), idx(jj, ii + 1).ravel(), gx.ravel(); jj, ii = np.mgrid[0:ny - 1, 0:nx]; a = np.r_[a, idx(jj, ii).ravel()]; b = np.r_[b, idx(jj + 1, ii).ravel()]; g = np.r_[g, gy.ravel()]
    M = coo_matrix((np.r_[g, g, -g, -g], (np.r_[a, b, a, b], np.r_[a, b, b, a])), shape=(nx * ny,) * 2).tocsr(); m = np.zeros((ny, nx), bool); m[1:-1, 1:-1] = True; m = m.ravel()
    A = np.zeros(nx * ny); A[m] = spsolve(M[m][:, m].tocsc(), R.ravel()[m]); return A.reshape(ny, nx)
def centres(x): return (x[1:] + x[:-1]) / 2
def bsat(H, mur=4000, bs=1.6):
    """the saturating iron of the interactive pages of the course"""
    return MU0 * H + bs * 2 / np.pi * np.arctan(np.pi * MU0 * (mur - 1) * H / (2 * bs))
def nocap(ax): ax.spines[['top', 'right']].set_visible(False); ax.grid(color=SOFT); ax.set_axisbelow(True)
def gapfield(w, g, L=None, q=None):
    """field of the gap g between two pole pieces (width w, infinite permeability): scalar potential +-1/2 on the iron. Returns x, y and a function field(x, y) -> (Hx, Hy)"""
    from scipy.interpolate import RegularGridInterpolator as R
    L = L or 6 * g; q = q or g / 16; x = np.arange(-L, w + L + q / 2, q); y = np.arange(0, L + g / 2 + q / 2, q); nx, ny = len(x), len(y); X, Y = np.meshgrid(x, y); iron = (X > -q / 4) & (X < w + q / 4) & (Y > g / 2 - q / 4)
    fix = (iron | (Y < q / 4)).ravel(); u = np.where(iron, .5, 0.).ravel(); I = np.arange(nx * ny).reshape(ny, nx); a = np.r_[I[:, :-1].ravel(), I[:-1].ravel()]; b = np.r_[I[:, 1:].ravel(), I[1:].ravel()]; o = np.ones(len(a))
    M = coo_matrix((np.r_[o, o, -o, -o], (np.r_[a, b, a, b], np.r_[a, b, b, a])), shape=(nx * ny,) * 2).tocsr(); f = ~fix; u[f] = spsolve(M[f][:, f].tocsc(), -(M[f][:, fix] @ u[fix])); U = u.reshape(ny, nx)
    gy, gx = np.gradient(U, q); gy[0] = (U[1] - U[0]) / q; hx, hy = (R((y, x), v, bounds_error=False, fill_value=None) for v in (gx, gy)); return x, y, lambda X, Y: (np.sign(Y) * hx((abs(Y), X)), hy((abs(Y), X)))

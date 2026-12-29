"""Helpers of the B13 figures: small SVG files"""
from kit import *
def thin(x, *ys, eps=1e-10):
    """drops the points in the middle of straight pieces, so that the SVG stays small"""
    x = np.asarray(x, float); ys = [np.broadcast_to(np.asarray(y, float), x.shape) for y in ys]; keep = np.zeros(len(x), bool); keep[[0, -1]] = True
    for y in ys: m = max(np.ptp(y), 1e-12); d = np.abs(np.diff(y, 2)) > eps * m; keep[1:-1] |= d
    return (x[keep], *[y[keep] for y in ys])
def shade(ax, x, y, y2=0, color=RED, alpha=.18, **kw): x, y, y2 = thin(x, y, y2); ax.fill_between(x, y, y2, color=color, alpha=alpha, lw=0, **kw)

"""Makes the drawn SVG files small: long polylines (filled areas, dense curves) lose the points that cannot be seen.
   build.py uses it for every figure.   python figures/slim.py EE464/img/name.svg …   does it for finished files."""
import re, sys
import numpy as np
TOL = .03   # pt; one slide pixel is about 0.5 pt
TOK = re.compile(r'[MLz]|-?[\d.]+(?:e-?\d+)?')

def keep(p, tol):
    """Douglas-Peucker without recursion; returns the mask of points that stay."""
    k = np.zeros(len(p), bool); k[0] = k[-1] = True; todo = [(0, len(p) - 1)]
    while todo:
        a, b = todo.pop()
        if b - a < 2: continue
        q = p[a + 1:b]; v = p[b] - p[a]; n = v @ v; w = q - p[a]
        t = np.clip(w @ v / n, 0, 1) if n else np.zeros(len(q))
        d = np.hypot(*(w - t[:, None] * v).T); i = int(d.argmax())
        if d[i] > tol: i += a + 1; k[i] = True; todo += [(a, i), (i, b)]
    return k

def path(m):
    d = m[2]
    if len(d) < 1200 or re.search('[a-ln-yA-KN-Z]', re.sub(r'e-?\d', '', d)): return m[0]
    out, sub, closed = [], [], False
    def flush(z=''):
        if sub: p = np.array(sub, float); p = p[keep(p, TOL)] if len(p) > 3 else p; out.append('M' + 'L'.join(f'{x:.2f} {y:.2f}' for x, y in p) + z); sub.clear()
    t = TOK.findall(d); i = 0
    while i < len(t):
        if t[i] == 'z': flush('z'); i += 1
        elif t[i] == 'M': flush(); sub.append((t[i + 1], t[i + 2])); i += 3
        elif t[i] == 'L': sub.append((t[i + 1], t[i + 2])); i += 3
        else: return m[0]
    flush(); return m[1] + ''.join(out) + m[3]

def slim(svg): return re.sub(r'(<path [^>]*?\bd=")([^"]*)(")', path, svg)

if __name__ == '__main__':
    for f in sys.argv[1:]:
        s = open(f, encoding='utf8', newline='').read()
        if 'Matplotlib' not in s: continue
        n = slim(s)
        if len(n) < .97 * len(s): open(f, 'w', encoding='utf8', newline='').write(n)

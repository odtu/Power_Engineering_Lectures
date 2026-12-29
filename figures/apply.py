"""Puts redrawn figures into the slides: every ../img/name.png|jpg|gif|webp with a drawing ../img/name.svg made by the kit now shows the drawing.
   python figures/apply.py [filter, e.g. EE361/04]"""
import glob, os, re, sys
from urllib.parse import unquote
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); want = sys.argv[1] if len(sys.argv) > 1 else ''
made = set()
for f in glob.glob(os.path.join(ROOT, 'figures', '*.py')):
    for d in re.findall(r'@fig\((.*?)\)\s*\n', open(f, encoding='utf8').read(), re.S): made.update(re.findall(r'EE\d+/[^\'"]+', d))
n = 0
for f in sorted(glob.glob(os.path.join(ROOT, 'EE*', '*', 'index.html'))):
    name = os.path.relpath(f, ROOT).replace('\\', '/')
    if want not in name: continue
    t = open(f, encoding='utf8', newline='').read()
    def swap(m):
        global n
        stem = unquote(m[1]).rsplit('.', 1)[0]
        if f'{name[:5]}/{stem}' not in made or not os.path.exists(os.path.join(ROOT, name[:5], 'img', stem + '.svg')): return m[0]
        n += 1; return re.sub(r'--w:[^"]*', '--w:100%', m[0].replace(m[1], stem.replace(' ', '%20') + '.svg'))
    u = re.sub(r'<img src="\.\./img/([^"]+\.(?:png|jpe?g|gif|webp))"[^>]*>', swap, t, flags=re.I)
    if u != t: open(f, 'w', encoding='utf8', newline='').write(u)
print(n, 'pictures replaced')

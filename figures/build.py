"""Draws the lecture figures.   python figures/build.py [filter] [--compare] [--file=EE463_1]
   Writes EExxx/img/<name>.svg. --compare also saves old | new side by side in tools/out/compare/<course>_<name>.jpg
   (the old picture is looked up in tools/out/old, a copy of the original images)."""
import glob, importlib.util, io, os, sys, traceback
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE)
import kit
from slim import slim
from PIL import Image
args = [a for a in sys.argv[1:] if not a.startswith('--')]; compare = '--compare' in sys.argv; only = next((a[7:] for a in sys.argv if a.startswith('--file=')), '')
for f in sorted(glob.glob(os.path.join(HERE, '*.py'))):
    n = os.path.basename(f)[:-3]
    if n in ('kit', 'build', 'apply', 'slim') or (only and n != only): continue
    try: spec = importlib.util.spec_from_file_location(n, f); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    except Exception: print('cannot load', n); traceback.print_exc(limit=-2)
want = args[0] if args else ''
done, bad, cache = 0, 0, {}
for target, fn in kit.FIGS.items():
    if want not in target: continue
    try:
        if fn not in cache:
            r = fn(); figure = r if hasattr(r, 'savefig') else r.draw(show=False).fig
            svg, png = io.BytesIO(), io.BytesIO(); o = dict(bbox_inches='tight', pad_inches=.08, facecolor='white')
            figure.savefig(svg, format='svg', metadata={'Date': None}, **o); figure.savefig(png, format='png', dpi=75, **o); kit.plt.close('all'); cache[fn] = slim(svg.getvalue().decode()).encode(), png.getvalue()
        svg, png = cache[fn]; course, name = target.split('/')
        with open(os.path.join(ROOT, course, 'img', name + '.svg'), 'wb') as h: h.write(svg)
        done += 1
        if compare:
            new = Image.open(io.BytesIO(png)).convert('RGB'); old = [p for p in glob.glob(os.path.join(ROOT, 'tools/out/old', course, glob.escape(name) + '.*'))]
            H = 420; S = Image.new('RGB', (1300, H), '#999')
            for k, im in enumerate(([Image.open(old[0]).convert('RGBA')] if old else [None]) + [new]):
                if im is None: continue
                if im.mode == 'RGBA': bg = Image.new('RGBA', im.size, 'white'); bg.alpha_composite(im); im = bg.convert('RGB')
                s = min(646 / im.width, H / im.height); im = im.resize((max(1, int(im.width * s)), max(1, int(im.height * s)))); S.paste(im, (k * 654 + (646 - im.width) // 2, (H - im.height) // 2))
            os.makedirs(os.path.join(ROOT, 'tools/out/compare'), exist_ok=True); S.save(os.path.join(ROOT, 'tools/out/compare', course + '_' + name + '.jpg'), quality=82)
    except Exception: bad += 1; print('FAILED', target); traceback.print_exc(limit=-2)
print(done, 'figures drawn,', bad, 'failed')

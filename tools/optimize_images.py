"""Shrinks large lecture images in place: PNG and JPG wider than 1800 px are resized (a slide is 1472 px wide), large PNGs recompressed.
   python optimize_images.py   (needs Pillow; animated files are left alone)"""
import glob, os, concurrent.futures as cf
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def shrink(f):
    size = os.path.getsize(f)
    if size < 150_000: return 0
    im = Image.open(f)
    if getattr(im, 'is_animated', False): return 0
    fmt = im.format
    if fmt not in ('PNG', 'JPEG'): return 0
    if im.width > 1800:
        if im.mode == 'P': im = im.convert('RGBA')
        im = im.resize((1800, round(im.height * 1800 / im.width)), Image.LANCZOS)
    elif fmt == 'JPEG': return 0
    tmp = f + '.tmp'
    im.save(tmp, fmt, **({'optimize': True} if fmt == 'PNG' else {'quality': 88, 'optimize': True}))
    new = os.path.getsize(tmp)
    if new < size * 0.95: os.replace(tmp, f); return size - new
    os.remove(tmp); return 0

if __name__ == '__main__':
    files = [f for f in glob.glob(os.path.join(ROOT, 'EE*', 'img', '*')) if f.lower().endswith(('.png', '.jpg', '.jpeg'))]
    with cf.ProcessPoolExecutor(8) as ex: saved = sum(ex.map(shrink, files))
    print(f'{len(files)} images, {saved / 1e6:.1f} MB saved')

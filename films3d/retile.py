"""python retile.py <dir>: small one-page sheets per story from the downloaded sheets"""
import sys, glob, re, math
from pathlib import Path
from PIL import Image
D = Path(sys.argv[1]); only = sys.argv[2:]; o = D / 'small'; o.mkdir(exist_ok=True)
def cells(slug, mode):
    w, h, c = (644, 364, 4) if mode == 'long' else (364, 644, 7); out = []
    for f in sorted(D.glob(f'sheet-{slug}-{mode}-*.jpg')):
        im = Image.open(f)
        for y in range(0, im.height - h + 1, h):
            for x in range(0, im.width - w + 1, w):
                q = im.crop((x, y, x + w - 4, y + h - 4))
                if min(q.resize((8, 8)).convert('L').getdata()) < 250: out.append(q)
    return out
slugs = sorted({re.match(r'sheet-(\w+)-', f.name)[1] for f in D.glob('sheet-*.jpg')})
for s in slugs:
    if only and s not in only: continue
    L = cells(s, 'long'); c = 7; w, h = 290, 163; S = Image.new('RGB', (c * (w + 3), math.ceil(len(L) / c) * (h + 3)), 'white')
    for i, q in enumerate(L): S.paste(q.resize((w, h), Image.LANCZOS), (i % c * (w + 3), i // c * (h + 3)))
    S.save(o / f'{s}-L.jpg', quality=85)
    P = cells(s, 'short')
    if not P: print(s, len(L)); continue
    c = 13; w, h = 155, 275; S = Image.new('RGB', (c * (w + 3), math.ceil(len(P) / c) * (h + 3)), 'white')
    for i, q in enumerate(P): S.paste(q.resize((w, h), Image.LANCZOS), (i % c * (w + 3), i // c * (h + 3)))
    S.save(o / f'{s}-P.jpg', quality=85); print(s, len(L), len(P))
T = sorted(D.glob('*-thumb.jpg')); c = 4; w, h = 480, 270; S = Image.new('RGB', (c * (w + 4), math.ceil(len(T) / c) * (h + 4)), 'white')
for i, f in enumerate(T): S.paste(Image.open(f).resize((w, h), Image.LANCZOS), (i % c * (w + 4), i // c * (h + 4)))
S.save(o / 'thumbs.jpg', quality=88); print([f.stem for f in T])

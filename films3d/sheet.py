"""python sheet.py <slug> <mode> : contact sheet of the stills"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw
H = Path(__file__).resolve().parent; slug, mode = sys.argv[1:3]; F = sorted((H / 'stills' / f'{slug}-{mode}').glob('*.jpg')); im = [Image.open(f) for f in F]; w, h = im[0].size; c = 4 if mode == 'long' else 7; per = c * (6 if mode == 'long' else 3)
(H / 'dist').mkdir(exist_ok=True)
for p in range(0, len(im), per):
    q = im[p:p + per]; r = (len(q) + c - 1) // c; S = Image.new('RGB', (c * (w + 4), r * (h + 4)), 'white')
    for i, x in enumerate(q): S.paste(x, (i % c * (w + 4), i // c * (h + 4))); ImageDraw.Draw(S).text((i % c * (w + 4) + 4, i // c * (h + 4) + 2), F[p + i].stem, fill='red')
    S.save(H / 'dist' / f'sheet-{slug}-{mode}-{p // per}.jpg', quality=82)

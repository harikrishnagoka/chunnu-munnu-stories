"""python left.py : voice lines still missing per story"""
import sys, re
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
H = Path(__file__).parent; sys.path.insert(0, str(H))
import build
tot = {}
for f in sorted((H / 'stories').glob('*.txt')):
    s = f.stem.split('_', 1)[1]; S = build.load(s); miss = {}; n = 0
    for sh in S['shots']:
        for l in sh['L']:
            if not l[1]: continue
            n += 1; k = build.kind(S, l[0])
            if not (H / 'voice' / s / f'{build.vkey(k, l[1])}.ogg').exists(): miss[k] = miss.get(k, 0) + 1
    tot[s] = len(miss); print(f'{s:11} {n:3} lines, missing', miss or 'none')
print('requests needed', sum(tot.values()))

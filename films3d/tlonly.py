"""python tlonly.py <slug> <mode>: timeline json without mixing the sound (for test frames); prints when each shot starts"""
import sys, json, build
sys.stdout.reconfigure(encoding='utf-8'); slug, mode = sys.argv[1:3]
S, T, v, m = build.timeline(slug, mode); d = build.H / 'work' / slug; d.mkdir(parents=True, exist_ok=True)
f = d / f'{mode}.json'; old = json.loads(f.read_text(encoding='utf-8')) if f.exists() else {'story': {k: S.get(k) for k in ('slug', 'te', 'en', 'hook', 'moral', 'cast', 'thumb')}}
old['tl'] = T; f.write_text(json.dumps(old, ensure_ascii=False), encoding='utf-8'); p = None
for b in T['beats']:
    print(round(b['b0'], 1), 'shot', b.get('shot', b.get('si')), b.get('who'), b.get('kind', ''), (b.get('text') or b.get('tx') or '')[:30], '|', b.get('cam'))

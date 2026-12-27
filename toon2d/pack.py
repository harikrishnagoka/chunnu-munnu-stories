"""python pack.py <folder with finished films> <channel folder> [slug..] : one folder per 2D remake: film, Short, thumbnail, titles + yt_meta files. Queues nothing."""
import json, shutil, sys
from pathlib import Path
H = Path(__file__).parent; sys.path.insert(0, str(H.parent / 'films3d')); sys.stdout.reconfigure(encoding='utf-8')
import build, meta
SRC, OUT = Path(sys.argv[1]), Path(sys.argv[2]); ONLY = sys.argv[3:]
TAGS = [('2d animation telugu' if t == '3d animation telugu' else t) for t in meta.TAGS]
END = 'Original story, made for children aged 3 to 9. Drawings, voices and music were made with code and AI tools, and edited by our team.'
for i, s in enumerate(meta.ORDER, 1):
    if ONLY and s not in ONLY: continue
    lt, st, te, en, tg = meta.T[s]; S = build.load(s); name = lt.split('|')[1].strip(); f = OUT / f'{i:02d} {name}'; f.mkdir(parents=True, exist_ok=True)
    ask = [l for sh in S['shots'] for l in sh['L'] if l[1]][-1][1]
    L = dict(title=lt, description=f'{te}\n\n{en}\n\n🌟 నీతి: {S["moral"]}\n\n💬 {ask}\n\n{END}\n\n#TeluguStories #ChunnuMunnu #TeluguMoralStories', tags=tg + TAGS, categoryId='1', madeForKids=True, privacyStatus='private')
    P = dict(title=st + ' #shorts', description=f'{te}\n\n🌟 {S["moral"]}\n\nపూర్తి కథ మా ఛానెల్‌లో చూడండి: {S["te"]}\n\n{END}\n\n#shorts #TeluguStories #ChunnuMunnu #TeluguKids', tags=(tg + TAGS)[:12], categoryId='1', madeForKids=True, privacyStatus='private')
    for m in (L, P): assert '3d' not in json.dumps(m, ensure_ascii=False).lower() and len(m['title']) <= 100 and sum(len(x) + 3 for x in m['tags']) < 480, s
    for a, b in ((f'{s}-2d-long.mp4', f'{name} - film.mp4'), (f'{s}-2d-short.mp4', f'{name} - Short.mp4'), (f'{s}-2d-thumb.jpg', 'Thumbnail.jpg')): shutil.copyfile(SRC / a, f / b)
    for n, m in (('yt_meta_long.json', L), ('yt_meta_short.json', P)): (f / n).write_text(json.dumps(m, ensure_ascii=False, indent=1), encoding='utf-8')
    (f / 'Titles and descriptions.txt').write_text('\n\n\n'.join(f'==== {h} ====\n{m["title"]}\n\n{m["description"]}\n\nTags: {", ".join(m["tags"])}\nMade for Kids: Yes' for h, m in (('FULL FILM', L), ('SHORT', P))), encoding='utf-8')
    print(f.name, 'ok')

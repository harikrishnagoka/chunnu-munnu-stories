"""python place.py <folder with checked films> <slug...> : copies finished films, thumbnail, metadata and the dated queue file into 07-Published. Never overwrites a folder that already has a receipt."""
import sys, shutil, json
from pathlib import Path
import meta
sys.stdout.reconfigure(encoding='utf-8'); D = Path(sys.argv[1]); meta.main(True)
for s in sys.argv[2:]:
    day = meta.DAYS[meta.ORDER.index(s)]; f = meta.OUT / f'{day} {s}'
    if list(f.glob('receipt_*.json')): print(s, 'already has a receipt, left alone'); continue
    for a, b in ((f'{s}-long.mp4', f'{s}_long.mp4'), (f'{s}-short.mp4', f'{s}_short.mp4'), (f'{s}-thumb.jpg', 'thumbnail.jpg')): shutil.copy2(D / a, f / b)
    q = dict(channel='chunnu', topic=meta.T[s][0].split(' |')[0], ready_at=f'{day}T07:00', not_before=day, long=dict(file=f'{s}_long.mp4', meta='yt_meta_long.json', thumb='thumbnail.jpg'), short=dict(file=f'{s}_short.mp4', meta='yt_meta_short.json'))
    (f / 'publish_ready.json').write_text(json.dumps(q, ensure_ascii=False, indent=1), encoding='utf-8'); print(s, '->', f.name)

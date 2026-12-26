"""python meta.py kites <out folder> : title, description with chapters, tags. Files are only prepared here, nothing is queued."""
import sys, json
from pathlib import Path
H = Path(__file__).parent; sys.stdout.reconfigure(encoding='utf-8')
TAGS = ['telugu stories', 'telugu comedy', 'telugu cartoon', 'telugu animated stories', 'telugu moral stories', 'telugu stories for kids', 'chunnu munnu', 'telugu kathalu', 'neethi kathalu', 'funny telugu story']
M = dict(kites=dict(
    long='ఒకటి కొంటే పది ఫ్రీ! 😱 చున్ను మున్ను గాలిపటాల కొట్టు | Kite Shop Comedy | Telugu Stories', short='ఒకటి కొంటే పది ఫ్రీ! 😱🪁 కొట్టు మొత్తం ఖాళీ!',
    te='గాలిపటం ఇరవై రూపాయలే... అంతేకాదు, ఒకటి కొంటే పది ఫ్రీ! మరి చున్ను, మున్నుల కొట్టు ఎన్ని రోజులు నిలిచింది? ఎదురుగా ఉన్న బుల్లెబ్బాయ్‌ని ఓడించిన అమ్మమ్మ ఐడియా ఏంటి?',
    en='Chunnu and Munnu open a kite shop with the craziest offer in the village: buy one, get ten free. A funny Sankranti story about shops, sums and playing fair.',
    moral='లెక్క చూసుకోవాలి, న్యాయంగా అమ్మాలి.', tags=['sankranti story telugu', 'gaalipatam katha', 'kite story', 'business story for kids', 'buy one get ten free'],
    ch={0: 'ఒకటి కొంటే పది ఫ్రీ!', 2: 'కొట్టు పెట్టారు', 9: 'ఆఫర్ల యుద్ధం', 13: 'మూడు ప్లాన్లు', 20: 'అమ్మమ్మ ఐడియా', 24: 'దారం లెక్క', 27: 'గాలిపటాల పందెం'}))
def main(slug, out):
    m = M[slug]; out = Path(out); out.mkdir(parents=True, exist_ok=True); T = json.loads((H / 'work' / slug / 'long.json').read_text(encoding='utf-8'))['beats']; first = {}
    for b in T: first.setdefault(b['shot'], b['t0'])
    ch = '\n'.join(f"{int(first[k])//60}:{int(first[k])%60:02d} {v}" for k, v in m['ch'].items())
    tail = '\n\nOriginal story for the whole family. Drawings, voices and music were made with code and AI tools, and edited by our team.\n\n'
    L = dict(title=m['long'], description=f"{m['te']}\n\n{m['en']}\n\n{ch}\n\n🌟 నీతి: {m['moral']}{tail}#TeluguStories #ChunnuMunnu #TeluguComedy", tags=m['tags'] + TAGS, categoryId='1', madeForKids=True)
    S = dict(L, title=m['short'], description=f"{m['te']}{tail}#Shorts #TeluguStories #ChunnuMunnu")
    for n, x in (('long', L), ('short', S)):
        assert len(x['title']) <= 100 and sum(len(t) + 3 for t in x['tags']) < 480; (out / f'{slug}-{n}.json').write_text(json.dumps(x, ensure_ascii=False, indent=1), encoding='utf-8'); print(x['title'], len(x['title']))
    print(ch)
if __name__ == '__main__': main(*sys.argv[1:3])

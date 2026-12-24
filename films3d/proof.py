"""python proof.py : a Telugu proof-reading pass over every story by a language model; prints only definite mistakes"""
import sys, build, voice
from concurrent.futures import ThreadPoolExecutor
sys.stdout.reconfigure(encoding='utf-8')
def one(s):
    S = build.load(s); L = [f'{i}. [{l[0]}] {l[1]}' for i, l in enumerate(l for sh in S['shots'] for l in sh['L'] if l[1])]
    ask = f'You are a native Telugu editor of children\'s cartoons. Story "{S["te"]}" ({S["en"]}), title hook "{S["hook"]}", thumbnail "{S["thumb"].get("text")}", moral "{S["moral"]}". Spoken, colloquial style is intended, and English loan words are fine. List ONLY definite mistakes: wrong spelling, wrong grammar, wrong word, a line that makes no sense in the story, or anything unsuitable for children. For each: line number, the problem in English, the corrected Telugu line. If there are none, answer OK. Do not suggest style changes.\n\n' + '\n'.join(L)
    for m in voice.HEAR * 3:
        try: return s, ''.join(x.get('text', '') for x in voice.post(m, {'contents': [{'parts': [{'text': ask}]}], 'generationConfig': {'temperature': 0}}, 60)).strip()
        except Exception as e: r = repr(e)[:120]
    return s, r
with ThreadPoolExecutor(5) as ex:
    for s, r in ex.map(one, sys.argv[1:] or [f.stem.split('_', 1)[1] for f in sorted((build.H / 'stories').glob('*.txt'))]): print('##', s, '\n' + r[:1500])

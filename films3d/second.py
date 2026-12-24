"""python second.py slug:id ... : three listeners hear one finished line"""
import sys, json
from concurrent.futures import ThreadPoolExecutor
import voice as v, weak
def go(q):
    s, i = q.split(':'); c = next(x for x in json.loads((v.H / 'voice' / s / 'check.json').read_text(encoding='utf-8')) if x['id'] == i); import subprocess
    w = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(v.H / 'voice' / s / f'{i}.ogg'), '-ar', '24000', '-ac', '1', '-f', 'wav', '-'], capture_output=True).stdout; R = []
    for m in ('gemini-3.8-flash', 'gemini-2.5-flash', 'gemini-3.8-flash-lite'):
        try: R.append(v.hear1(w, [m]))
        except Exception as e: R.append(repr(e)[:60])
    return f"{q} best {max(weak.psim(c['want'], r) for r in R):.2f} | {c['want']} | " + ' | '.join(R)
if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    with ThreadPoolExecutor(5) as ex:
        for r in ex.map(go, sys.argv[1:]): print(r)

"""python ear.py kites long|short : listens to the finished sound track in pieces of about 70 s and compares each with the script"""
import sys, subprocess, json, base64
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
H = Path(__file__).parent; sys.path.insert(0, str(H.parent / 'films3d')); import voice
sys.stdout.reconfigure(encoding='utf-8'); slug, mode = sys.argv[1:3]; B = json.loads((H / f'work/{slug}/{mode}.json').read_text(encoding='utf-8'))['beats']; P = []; a = 0
for i, b in enumerate(B):
    if b['t1'] - B[a]['t0'] > 65 or i == len(B) - 1: P.append((B[a]['t0'], b['t1'], ' '.join(x['te'] for x in B[a:i + 1] if x['te']))); a = i + 1
def one(p):
    s, e, want = p; mp = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(s), '-t', str(e - s), '-i', str(H / f'work/{slug}/{mode}.wav'), '-ac', '1', '-ar', '16000', '-b:a', '64k', '-f', 'mp3', '-'], capture_output=True).stdout
    ask = 'Write down all the Telugu speech in this funny cartoon sound track, in Telugu script, in order, words only. Then on a last line starting with NOTE: say in English if any speech is hard to hear under the music, robotic, cut off or wrongly spoken, and quote it. If all is clear say NOTE: clear.'
    for m in voice.HEAR:
        try: t = ''.join(x.get('text', '') for x in voice.post(m, {'contents': [{'parts': [{'text': ask}, {'inlineData': {'mimeType': 'audio/mp3', 'data': base64.b64encode(mp).decode()}}]}], 'generationConfig': {'temperature': 0}}, 50)); n = t.rfind('NOTE:'); return f'{s:.0f}-{e:.0f}s match {voice.sim(want, t[:n] if n > 0 else t):.2f} {t[n:].strip()[:400]}'
        except Exception as x: err = repr(x)[:120]
    return f'{s:.0f}s FAILED {err}'
with ThreadPoolExecutor(3) as ex:
    for r in ex.map(one, P): print(mode, r)

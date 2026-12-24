"""python recut.py <slug> <kind>_<att> <gap>            : list the pieces of a recording at that pause length
   python recut.py <slug> <kind>_<att> <gap> id=a-b ...  : re-cut single lines from pieces a..b (inclusive)"""
import sys, json, subprocess, wave
import voice as v
sys.stdout.reconfigure(encoding='utf-8'); slug, rec, gap = sys.argv[1:4]; kind = rec.rsplit('_', 1)[0]; raw = v.H / 'work' / 'voice' / slug
with wave.open(str(raw / f'{rec}.wav')) as w: rate, pcm = w.getframerate(), w.readframes(w.getnframes())
P = v.pieces(pcm, rate, float(gap)); tf = raw / f'{rec}_{len(P)}.json'
if not tf.exists(): tf.write_text(json.dumps(v.hear([v.wav(pcm[a * 2:b * 2], rate) for a, b in P]), ensure_ascii=False), encoding='utf-8')
T = json.loads(tf.read_text(encoding='utf-8'))
if len(sys.argv) == 4: print(slug, rec, [f'{i}:{t} ({P[i][0]/rate:.2f}-{P[i][1]/rate:.2f})' for i, t in enumerate(T)]); sys.exit()
cf = v.H / 'voice' / slug / 'check.json'; C = json.loads(cf.read_text(encoding='utf-8')); pitch, speed = v.V[kind][1:]
for x in sys.argv[4:]:
    lid, r = x.split('='); i, j = map(int, r.split('-')); a, b = P[i][0], P[j][1]; c = next(q for q in C if q['id'] == lid)
    fl = f'asetrate={int(rate * pitch)},aresample=48000,atempo={speed / pitch:.4f}' if pitch != 1 else f'aresample=48000,atempo={speed}'
    fl += ',silenceremove=stop_periods=-1:stop_duration=0.42:stop_threshold=-42dB:stop_silence=0.3,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000,afade=t=in:d=0.01'
    o = v.H / 'voice' / slug / f'{lid}.ogg'; subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 's16le', '-ar', str(rate), '-ac', '1', '-i', '-', '-af', fl, '-c:a', 'libopus', '-b:a', '64k', str(o)], input=pcm[a * 2:b * 2], check=True)
    c['got'] = v.hear1(v.wav(pcm[a * 2:b * 2], rate)); c['score'] = round(v.sim(c['want'], c['got']), 2); print(lid, c['score'], c['want'], '|', c['got'])
cf.write_text(json.dumps(C, ensure_ascii=False, indent=0), encoding='utf-8')

"""python voice.py <slug...> : Gemini voices. One request per voice per story, cut at the pauses, every line heard back and compared.
Writes voice/<slug>/<line id>.ogg, voice/<slug>/check.json. Key from GEMINI_API_KEY."""
import base64, difflib, io, json, os, re, subprocess, sys, time, urllib.request, urllib.error, wave
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import build
H = Path(__file__).resolve().parent; KEY = os.environ['GEMINI_API_KEY']
MODELS = os.environ.get('TTS', 'gemini-3.8-flash-tts gemini-2.5-flash-preview-tts').split(); HEAR = os.environ.get('HEAR', 'gemini-2.5-flash gemini-3.8-flash gemini-3.8-flash-lite').split()
# cast type -> (voice, pitch, speed)
V = dict(n=('Sulafat', 1, 1.06), ammamma=('Sulafat', 1, 1.04), amma=('Kore', 1.06, 1.06), chunnu=('Puck', 1.2, 1.06), munnu=('Achird', 1.32, 1.06), chinni=('Leda', 1.16, 1.06), ramu=('Puck', 1.3, 1.08), nanna=('Orus', 1, 1.05), trader=('Algenib', 1.04, 1.08), thief=('Fenrir', .96, 1.08), sage=('Charon', .92, 1), king=('Orus', .9, 1.04), thatha=('Charon', 1, 1.05), poor=('Iapetus', 1.02, 1.04), teacher=('Kore', 1, 1.05), devi=('Aoede', 1.05, 1), guard=('Fenrir', 1, 1.08), cook=('Umbriel', 1.05, 1.08), spirit=('Algieba', .86, 1), tree=('Algieba', .92, 1), lion=('Algenib', .84, 1.02), donkey=('Umbriel', 1.18, 1.05), parrot=('Leda', 1.36, 1.1), crow=('Algenib', 1.3, 1.1), dog=('Fenrir', 1.18, 1.05), cow=('Autonoe', .95, 1), monkey=('Puck', 1.4, 1.1), owl=('Charon', 1.06, 1), cat=('Aoede', 1.25, 1.05), elephant=('Algieba', .85, 1))
V['ammamma'] = V['n']
norm = lambda s: re.sub(r'[\W_]+', '', s.lower())
sim = lambda a, b: difflib.SequenceMatcher(None, norm(a), norm(b), autojunk=False).ratio()
def post(model, body, t=150):
    r = urllib.request.Request(f'https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent', data=json.dumps(body).encode(), headers={'Content-Type': 'application/json', 'x-goog-api-key': KEY}); return json.load(urllib.request.urlopen(r, timeout=t))['candidates'][0]['content']['parts']
def tts(voice, text):
    last = ''
    for model in MODELS:
        for n in range(4):
            try:
                p = next(x for x in post(model, {'contents': [{'parts': [{'text': text}]}], 'generationConfig': {'responseModalities': ['AUDIO'], 'speechConfig': {'voiceConfig': {'prebuiltVoiceConfig': {'voiceName': voice}}}}}) if 'inlineData' in x)['inlineData']; raw = base64.b64decode(p['data'])
                if raw[:4] == b'RIFF':
                    with wave.open(io.BytesIO(raw)) as w: return w.getframerate(), w.readframes(w.getnframes()), model
                q = re.search(r'rate=(\d+)', p.get('mimeType', '')); return int(q.group(1)) if q else 24000, raw, model
            except urllib.error.HTTPError as e:
                msg = e.read().decode('utf-8', 'replace'); last = f'{model} {e.code} ' + ' '.join(re.findall(r'"(?:quotaId|quotaValue)": "([^"]{0,90})', msg)); 
                if e.code != 429 and e.code < 500 or 'PerDay' in msg: break
                time.sleep(20)
            except Exception as e: last = f'{model} {e!r}'[:200]; time.sleep(5)
    raise RuntimeError(last)
def safe(slug, k, L):
    try: return one(slug, k, L)
    except Exception as e: return f'{slug} {k} ERROR {e!r}'[:220]
def hear1(f, models=None):
    last = ''
    for n, model in enumerate(models or HEAR * 3):
        try: return ''.join(x.get('text', '') for x in post(model, {'contents': [{'parts': [{'text': 'Transcribe exactly the Telugu speech in this short clip, in Telugu script. Output only the words that are spoken, nothing else. If there is no speech output -'}, {'inlineData': {'mimeType': 'audio/wav', 'data': base64.b64encode(f).decode()}}]}], 'generationConfig': {'temperature': 0}}, 60)).strip()
        except Exception as e: last = repr(e)[:160]; time.sleep(3 + 4 * n)
    raise RuntimeError('hear ' + last)
def hear(files):
    with ThreadPoolExecutor(6) as ex: return list(ex.map(hear1, files))
def wav(pcm, rate):
    b = io.BytesIO(); 
    with wave.open(b, 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate); w.writeframes(pcm)
    return b.getvalue()
def pieces(pcm, rate, d=.28):
    import numpy as np
    a = np.frombuffer(pcm, np.int16).astype(np.float32) / 32768; n = int(rate * .01); r = np.sqrt((a[:len(a) // n * n].reshape(-1, n) ** 2).mean(1)); th = max(.006, np.percentile(r, 95) * .045); loud = r > th; out = []; s = None; q = 0
    for i, l in enumerate(loud):
        if l:
            if s is None: s = i
            q = i
        elif s is not None and (i - q) * .01 >= d: out.append((s, q + 1)); s = None
    if s is not None: out.append((s, q + 1))
    out = [(x, y) for x, y in out if y - x > 7]; L = len(a); return [(max(0, x * n - int(.06 * rate)), min(L, y * n + int(.12 * rate))) for x, y in out]
def align(tf, P, pcm, rate, L):
    n, m = len(P), len(L)
    if tf.exists(): T = json.loads(tf.read_text(encoding='utf-8'))
    else: T = hear([wav(pcm[a * 2:b * 2], rate) for a, b in P]); tf.write_text(json.dumps(T, ensure_ascii=False), encoding='utf-8')
    # best cut: line k takes pieces i..j, up to 3 stray pieces (repeats, noises) may be dropped between lines
    B = {0: (0, [])}
    for k in range(m):
        nb = {}
        for e, (v, path) in B.items():
            for i in range(e, min(n, e + 4)):
                for j in range(i + 1, min(n, i + 14) + 1):
                    w = v + sim(L[k][1], ' '.join(T[i:j])) - .12 * (i - e)
                    if j not in nb or w > nb[j][0]: nb[j] = (w, path + [(i, j)])
        B = nb
    if not B: return 'no alignment'
    path = max(((v - .12 * (n - e), p) for e, (v, p) in B.items()), key=lambda x: x[0])[1]; R = [round(sim(L[k][1], ' '.join(T[path[k][0]:path[k][1]])), 2) for k in range(m)]
    for k in range(m):
        if R[k] < .8:
            c = wav(pcm[P[path[k][0]][0] * 2:P[path[k][1] - 1][1] * 2], rate)
            for q in HEAR:
                try: g = hear1(c, [q])
                except Exception: continue
                if sim(L[k][1], g) > R[k]: R[k] = round(sim(L[k][1], g), 2)
    if min(R) < .7: return f'bad {[(R[k], L[k][1][:40], " ".join(T[path[k][0]:path[k][1]])[:60]) for k in range(m) if R[k] < .7]}'
    return path, R, T
def one(slug, kind, L):
    """L = [(line id, text)] all of one voice"""
    voice, pitch, speed = V[kind]; d = H / 'voice' / slug; raw = H / 'work' / 'voice' / slug; raw.mkdir(parents=True, exist_ok=True); d.mkdir(parents=True, exist_ok=True); err = ''
    for att in range(int(os.environ.get('TRIES', '2'))):
        f = raw / f'{kind}_{att}.wav'
        if f.exists():
            with wave.open(str(f)) as w: rate, pcm, model = w.getframerate(), w.readframes(w.getnframes()), (raw / f'{kind}_{att}.txt').read_text()
        else:
            rate, pcm, model = tts(voice, '\n\n'.join(t for _, t in L)) if att < 2 or len(L) > 6 else tts(voice, ' ... \n\n'.join(t for _, t in L)); f.write_bytes(wav(pcm, rate)); (raw / f'{kind}_{att}.txt').write_text(model)
        got = None
        for d0 in (.28, .17, .11):
            P = pieces(pcm, rate, d0); n, m = len(P), len(L)
            if n < m: err = f'{n} pieces for {m} lines'; continue
            r = align(raw / f'{kind}_{att}_{n}.json', P, pcm, rate, L)
            if isinstance(r, str): err = r; print('  finer', slug, kind, att, d0, err[:200], flush=True); continue
            got = r; break
        if not got: continue
        path, R, T = got
        for k, (lid, t) in enumerate(L):
            a, b = P[path[k][0]][0], P[path[k][1] - 1][1]; fl = f'asetrate={int(rate * pitch)},aresample=48000,atempo={speed / pitch:.4f}' if pitch != 1 else f'aresample=48000,atempo={speed}'
            # shorten pauses inside a line, level the line
            fl += ',silenceremove=stop_periods=-1:stop_duration=0.42:stop_threshold=-42dB:stop_silence=0.3,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000,afade=t=in:d=0.01'
            subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 's16le', '-ar', str(rate), '-ac', '1', '-i', '-', '-af', fl, '-c:a', 'libopus', '-b:a', '64k', str(d / f'{lid}.ogg')], input=pcm[a * 2:b * 2], check=True)
        return [dict(id=lid, want=t, got=' '.join(T[path[k][0]:path[k][1]]), score=R[k], voice=voice, model=model) for k, (lid, t) in enumerate(L)]
    return f'{slug} {kind} FAILED {err}'
def story(slug):
    S = build.load(slug); G = {}; d = H / 'voice' / slug; c = d / 'check.json'; old = {x['id']: x for x in json.loads(c.read_text(encoding='utf-8'))} if c.exists() else {}
    for lid, i, j, sh, l in build.lines(S):
        o = l[2] if len(l) > 2 else {}
        if l[0] in ('title', 'end') or not l[1]: continue
        t = o.get('say', l[1])
        k = build.kind(S, l); lid = build.vkey(S, l); k = 'n' if k == 'ammamma' else k
        if (d / f'{lid}.ogg').exists() or any(q[0] == lid for q in G.get(k, [])): continue
        G.setdefault(k, []).append((lid, t))
    if not G: return slug + ' have all'
    bad = [k for k in G if k not in V]; assert not bad, bad
    with ThreadPoolExecutor(3) as ex: R = list(ex.map(lambda k: safe(slug, k, G[k]), G))
    ok = [x for r in R if not isinstance(r, str) for x in r]; old.update({x['id']: x for x in ok}); d.mkdir(parents=True, exist_ok=True); c.write_text(json.dumps(sorted(old.values(), key=lambda x: x['id']), ensure_ascii=False, indent=0), encoding='utf-8')
    return f'{slug} ok {len(ok)} min {min([x["score"] for x in ok] or [0])} {[r for r in R if isinstance(r, str)] or ""}'
if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    with ThreadPoolExecutor(3) as ex:
        for r in ex.map(lambda s: (lambda: story(s))(), sys.argv[1:]): print(r, flush=True)

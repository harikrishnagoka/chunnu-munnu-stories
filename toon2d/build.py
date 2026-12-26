"""python build.py lines|voice|build <slug> [long|short] : story -> voices, timeline (work/<slug>/<mode>.json) and sound (.wav)"""
import hashlib, json, subprocess, sys
from pathlib import Path
import numpy as np
H = Path(__file__).resolve().parent; sys.path.insert(0, str(H.parent / 'films3d'))
import build as b3
class _NP:  # numpy, but long moving averages go through a running sum instead of a slow convolution
    def __getattr__(self, k): return getattr(np, k)
    def convolve(self, a, k, mode='full'):
        w = len(k)
        if mode != 'same' or w < 200: return np.convolve(a, k, mode)
        c = np.cumsum(np.concatenate([np.zeros(w // 2 + 1), a, np.zeros(w - w // 2 - 1)])); return ((c[w:] - c[:-w])[:len(a)]) / w
b3.np = _NP()
b3.H = H; SR, FPS = 48000, 24
WHO = dict(n='narr', chunnu='chunnu', munnu='munnu', chitti='chitti', ammamma='ammamma', bulle='bulle', bosu='bosu', thatha='thatha')
def film(slug):
    js = "const fs=require('fs'),vm=require('vm');const c=vm.createContext({console});for(const f of ['engine/toon.js','engine/anim.js','stories/%s.js'])vm.runInContext(fs.readFileSync(f,'utf8'),c);vm.runInContext('this.F=FILM',c);process.stdout.write(JSON.stringify({slug:c.F.slug,te:c.F.te,en:c.F.en,scenes:c.F.scenes.map(s=>({set:s.set,mood:s.mood,L:s.L.map(l=>({who:l.who,te:l.te,s:l.s,dur:l.dur,hold:l.hold,pre:l.pre,sfx:l.sfx}))}))}))" % slug
    return json.loads(subprocess.run(['node', '-e', js], cwd=H, capture_output=True, check=True).stdout.decode('utf-8'))
key = lambda k, te: hashlib.md5((WHO[k] + '|' + te).encode()).hexdigest()[:10]
def want(F):
    G = {}
    for s in F['scenes']:
        for l in s['L']:
            if l['te']:
                for w in l['who'].split('+'):
                    x = (key(w, l['te']), l['te'])
                    if x not in G.setdefault(WHO[w], []): G[WHO[w]].append(x)
    return G
def voices(slug):
    import voice as v
    from concurrent.futures import ThreadPoolExecutor
    v.H = H; v.V.update(narr=('Umbriel', 1.03, 1.1), chitti=('Leda', 1.3, 1.08), bosu=('Fenrir', 1.22, 1.1), bulle=('Algenib', 1, 1.1)); d = H / 'voice' / slug; c = d / 'check.json'; old = {x['id']: x for x in json.loads(c.read_text(encoding='utf-8'))} if c.exists() else {}
    G = {k: [x for x in L if not (d / f'{x[0]}.ogg').exists()] for k, L in want(film(slug)).items()}; G = {k: L for k, L in G.items() if L}
    with ThreadPoolExecutor(3) as ex:
        for k, r in zip(G, ex.map(lambda k: v.safe(slug, k, G[k]), G)):
            if isinstance(r, str): print('FAIL', k, r[:900])
            else: old.update({x['id']: x for x in r}); print(k, len(r), 'min', min(x['score'] for x in r), [(x['want'], x['got']) for x in r if x['score'] < .85])
    c.parent.mkdir(parents=True, exist_ok=True); c.write_text(json.dumps(list(old.values()), ensure_ascii=False, indent=0), encoding='utf-8')
# ---- extra comedy sounds
rng = np.random.default_rng(7); K = lambda d: np.arange(int(d * SR)) / SR; sw, ns, pl, hz = b3.sweep, b3.noise, b3.pluck, b3.hz
def seq(parts, d):
    y = np.zeros(int(d * SR) + SR * 3)
    for t, a in parts: i = int(t * SR); y[i:i + len(a)] += a
    return y[:int(d * SR)]
def brass(m, d, g=.13): k = K(d); f = hz(m) * (1 + .012 * np.sin(2 * np.pi * 6 * k)); p = 2 * np.pi * np.cumsum(f) / SR; return g * sum(np.sin(p * h) / h for h in range(1, 7)) * np.minimum(1, k / .03) * np.minimum(1, (d - k) / .06)
def babble(d, g): return sum(np.sin(2 * np.pi * np.cumsum(rng.uniform(240, 620) * (1 + .15 * np.sin(2 * np.pi * rng.uniform(2, 5) * K(d) + rng.uniform(0, 6)))) / SR) for _ in range(14)) * g / 5 * np.sin(np.pi * K(d) / d) + ns(d, 4, 1) * g * .7
def sound(nm):
    k = K(.5)
    if nm == 'pop': return sw(300, 950, .09) * .22
    if nm == 'boing': f = 190 * (1 + .5 * np.sin(2 * np.pi * 13 * k) * np.exp(-k * 5)) * (1 + k); return .2 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-k * 5)
    if nm == 'ask': return sw(480, 800, .22) * .12
    if nm == 'coin': return seq([(0, pl(hz(95), .5, .14)), (.07, pl(hz(100), .7, .14))], .8)
    if nm == 'coins': return seq([(q * .09, pl(hz(92 + rng.integers(0, 9)), .4, .08)) for q in range(24)], 2.6)
    if nm == 'stack': return seq([(q * .09, sw(260 + q * 45, 420 + q * 60, .07) * .16) for q in range(11)], 1.2)
    if nm == 'crow': return seq([(q * .38, (np.sign(np.sin(2 * np.pi * np.cumsum(520 - 260 * K(.28)) / SR)) * .5 + ns(.28, 3, 2) * .6) * np.sin(np.pi * K(.28) / .28) * .1) for q in range(3)], 1.3)
    if nm == 'crash': return seq([(0, ns(.7, 7, 6) * .2), (0, b3.drum('ge', .5))], .8)
    if nm == 'scratch': return np.concatenate([ns(.12, 2, 1) * sw(400, 2400, .12), ns(.2, 3, 3) * sw(2200, 200, .2)]) * .35
    if nm == 'rewind': return sw(300, 2600, .55) * .05 + ns(.55, 4, 1) * .06
    if nm == 'whoosh': return ns(.42, 14, 0) * np.sin(np.pi * K(.42) / .42) ** 2 * .22
    if nm == 'ding': return seq([(0, pl(hz(88), 1.4, .2)), (.09, pl(hz(95), 1.4, .16))], 1.6)
    if nm == 'chalk': return seq([(q * .13, ns(.08, 2, 10) * .07) for q in range(6)], .9)
    if nm == 'wah': return seq([(q * .3, brass(58 - q, .28 if q < 3 else .8)) for q in range(4)], 1.8)
    if nm == 'drum': return seq([(q * .055, b3.drum('na', .1 + q * .012)) for q in range(12)] + [(.72, b3.drum('ge', .5))], 1.2)
    if nm == 'cheer': return babble(1.5, .07)
    if nm == 'haha': return seq([(q * .17, brass(50 - (q % 3), .11, .1)) for q in range(9)], 1.7)
    if nm == 'shutter': return seq([(q * .035, ns(.05, 5, 30) * .16) for q in range(16)] + [(.58, b3.drum('ge', .5))], .95)
    if nm == 'tiny': return seq([(q * .13, pl(hz(96 + [0, 4, 7, 12, 7, 4][q % 6]), .3, .07)) for q in range(14)], 2)
    if nm == 'cricket': return seq([(p * .5 + q * .055, np.sin(2 * np.pi * 4300 * K(.03)) * np.hanning(int(.03 * SR)) * .06) for p in range(4) for q in range(4)], 2.2)
    if nm == 'firework': return seq([(0, sw(300, 1500, .3) * .05), (.32, ns(.8, 9, 5) * .2)], 1.2)
    if nm == 'zoom': return seq([(0, brass(46, .16, .12)), (0, b3.drum('ge', .45))], .4)
    if nm == 'sob': return seq([(q * .3, sw(620, 430, .2) * .06) for q in range(4)], 1.3)
    if nm == 'snip': return seq([(0, ns(.05, 2, 40) * .3), (.08, ns(.06, 2, 40) * .35), (.1, pl(hz(100), .7, .15))], .9)
    if nm == 'fanfare': return seq([(0, brass(67, .16)), (.18, brass(67, .16)), (.36, brass(67, .16)), (.54, brass(72, .8))] + [(.54, brass(76, .8, .08))], 1.5)
    raise KeyError(nm)
def build(slug, mode, snd=True):
    F = film(slug); t = 0.; beats, vo, fx = [], [], []; short = mode == 'short'; draft = 0
    for i, s in enumerate(F['scenes']):
        L = [(j, l) for j, l in enumerate(s['L']) if not short or l.get('s')]
        for j, l in L:
            b0 = t; t0 = t + (l.get('pre') or 0) + (.1 if l['te'] else 0); env = None
            if l['te']:
                A = []
                for w in l['who'].split('+'):
                    a = b3.voice(slug, key(w, l['te']))
                    if a is not None: A.append(a)
                if A: m = max(map(len, A)); a = sum(np.pad(x, (0, m - len(x))) for x in A) / len(A) ** .6; d = len(a) / SR; env = b3.envelope(a); vo.append((t0, a))
                else: d = .5 + len(l['te']) * .066; env = [round(abs(np.sin(q * .9)) * .8, 2) for q in range(int(d * FPS))]; draft += 1
            else: d = l['dur']
            t1 = t0 + d; t = t1 + (l.get('hold') or (.1 if l['te'] else 0)); fx += [(t0 + d * f, nm) for nm, f in (l.get('sfx') or [])]
            beats.append(dict(id=f'{i:02d}{j:02d}', shot=i, n=j, who=l['who'], te=l['te'], t0=round(t0, 3), t1=round(t1, 3), b0=round(b0, 3), b1=round(t, 3), env=env))
        if L: t += .06; beats[-1]['b1'] = round(t, 3)
    T = dict(slug=slug, mode=mode, dur=round(t, 3), beats=beats); d = H / 'work' / slug; d.mkdir(parents=True, exist_ok=True); (d / f'{mode}.json').write_text(json.dumps(T, ensure_ascii=False), encoding='utf-8')
    if not snd: print(slug, mode, T['dur'], f'DRAFT {draft}' if draft else ''); return T
    M = dict(T, beats=[dict(b, shot=k) for b in beats for k in [sorted({x['shot'] for x in beats}).index(b['shot'])]]); src = [dict(mood=s['mood'], tod='day', set='village' if s['set'] in ('home', 'field', 'grass') else 'x') for s in F['scenes']]
    a = b3.mix(dict(shots=src), M, vo, [('title', b['t0']) for b in beats if b['who'] == 'title'] + [('end', b['t0']) for b in beats if b['who'] == 'end'])
    for ts, nm in fx: y = sound(nm); i = max(0, int(ts * SR)); y = y[:max(0, len(a) - i)]; a[i:i + len(y)] += y * .8
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', str(d / f'{mode}.wav')], input=np.tanh(a).astype(np.float32).tobytes(), check=True); print(slug, mode, T['dur'], 's', len(beats), 'beats', f'DRAFT {draft}' if draft else ''); return T
if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8'); c, slug = sys.argv[1:3]
    if c == 'lines': [print(k, len(L)) for k, L in want(film(slug)).items()]
    if c == 'voice': voices(slug)
    if c == 'time': [build(slug, m, False) for m in ('long', 'short')]
    if c == 'build': [build(slug, m) for m in sys.argv[3:] or ['long', 'short']]

"""Story -> timeline + sound. python build.py <slug> <long|short> writes work/<slug>/<mode>.json and .wav
Stories live in stories/*.py (dict S). Voices: voice/<slug>/<line id>.ogg. Without a voice file the length is estimated (draft)."""
import hashlib, json, math, subprocess, sys
from pathlib import Path
import numpy as np
import dsl
H = Path(__file__).resolve().parent; FPS, SR = 24, 48000

def load(slug): return dsl.parse(next((H / 'stories').glob(f'*_{slug}.txt')))
def lines(S):
    for i, sh in enumerate(S['shots']):
        for j, l in enumerate(sh['L']): yield f'{i:02d}{j:02d}', i, j, sh, l
_v = {}
def kind(S, l):
    o = l[2] if len(l) > 2 else {}; return o.get('voice') or S.get('voices', {}).get(l[0]) or ('n' if l[0] == 'n' else S['cast'][l[0]])
def vkey(S, l): o = l[2] if len(l) > 2 else {}; return hashlib.md5((kind(S, l) + '|' + o.get('say', l[1])).encode()).hexdigest()[:10]
def voice(slug, lid):
    if (slug, lid) in _v: return _v[slug, lid]
    f = H / 'voice' / slug / f'{lid}.ogg'; a = None
    if f.exists(): a = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', str(f), '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32)
    _v[slug, lid] = a; return a
def envelope(a):
    n = SR // FPS; k = len(a) // n; r = np.sqrt((a[:k * n].reshape(k, n) ** 2).mean(1)); p = np.percentile(r, 92) + 1e-6; return [round(float(x), 2) for x in np.clip(r / p, 0, 1)]
SPEED = {'walk': 1.15, 'run': 2.7}; DUR = {'to': .9, 'size': .7, 'glow': .5, 'jump': .5, 'spin': .8, 'y': .8, 'roll': .5, 'ry': .8, 'rz': .6, 'fly': 1.4, 'slide': .8, 'shake': .8}
FX = {'sparkle': 2.2, 'burst': 1.1, 'smoke': 1.3, 'coins': 2.2, 'mangoes': 2.2, 'hearts': 2.4, 'notes': 3, 'zzz': 3, 'bang': 1.1, 'ask': 1.3, 'flash': .5, 'shake': .7, 'rain': 6, 'petals': 5, 'leaves': 4, 'snow': 8, 'rainmud': 4, 'rainmango': 4, 'raincoins': 4, 'swirl': 2.4}

def timeline(slug, mode):
    S = load(slug); pick = {k for k, i, j, sh, l in lines(S) if len(l) > 2 and l[2].get('s')} if mode == 'short' else None; t = 0.0; shots, beats, voices, marks, n, draft = [], [], [], [], 0, 0; prev = None
    for i, sh in enumerate(S['shots']):
        L = [(f'{i:02d}{j:02d}', l) for j, l in enumerate(sh['L'])]
        if pick is not None and not any(k in pick for k, _ in L): continue
        ev, pos, start = [], {k: list(v[:2]) for k, v in sh.get('at', {}).items()}, t; pend = 0
        for k, l in L:
            who, te = l[0], l[1]; o = l[2] if len(l) > 2 else {}; use = pick is None or k in pick
            if who == 'title' and mode == 'short': use = False
            if use:
                b0 = t; t += o.get('pre', 0)
                if who == 'title': d = o.get('dur', 2.4); t0 = t; t1 = t + d; env = None; marks.append(('title', t0))
                elif who == 'end': d = o.get('dur', 3.4); t0 = t; t1 = t + d; env = None; marks.append(('end', t0))
                elif not te: d = o.get('dur', 1.2); t0 = t; t1 = t + d; env = None
                else:
                    a = voice(slug, vkey(S, l)); t0 = t + o.get('gap', .2)
                    if a is None: d = .5 + len(te) * .068; env = [round(abs(math.sin(q * .9)) * .8, 2) for q in range(int(d * FPS))]; draft += 1
                    else: d = len(a) / SR; env = envelope(a); voices.append((t0, a))
                    t1 = t0 + d
                t = t1 + o.get('hold', .12); beats.append(dict(id=k, i=n, n=n, kind='line' if te and who not in ('title', 'end') else who if who in ('title', 'end') else 'pause', shot=len(shots), who=who, te=te, t0=round(t0, 3), t1=round(t1, 3), b0=round(b0, 3), cam=o.get('cam'), look=o.get('look'), view=o.get('view'), env=env, prevWho=prev)); n += 1; prev = who
            for e in o.get('do', []):
                w, verb, arg = e[0], e[1], e[2] if len(e) > 2 else None; dl = e[3] if len(e) > 3 else 0; du = e[4] if len(e) > 4 else None
                if verb in ('walk', 'run', 'at', 'slide', 'fly') and w in sh.get('at', {}) or verb in ('walk', 'run'):
                    to = [arg[0], arg[2] if verb == 'fly' else arg[1]]; p0 = pos.get(w, to)
                    if verb in SPEED and du is None: du = max(.35, math.hypot(to[0] - p0[0], to[1] - p0[1]) / SPEED[verb])
                    pos[w] = to
                if du is None: du = FX.get(verb, 1.4) if w == 'fx' else DUR.get(verb, 0)
                if use: ts = (t1 if dl == 'end' else t0 + (t1 - t0) * float(dl[:-1]) / 100 if isinstance(dl, str) else t0 + dl); ev.append([round(ts, 3), du, w, verb, arg] + list(e[5:6])); (marks.append((verb, ts)) if w == 'fx' or verb in ('jump', 'run') else None)
                elif w != 'fx': pend += 1; ev.append([start - 99 + pend * .01, 0 if verb not in ('spin', 'jump', 'shake') else .001, w, verb, arg] + list(e[5:6]))
        # events of skipped lines are finished before the next used line; keep order by time
        t += sh.get('tail', .22); shots.append(dict(set=sh['set'], tod=sh.get('tod'), at=sh.get('at', {}), props=sh.get('props', {}), events=ev, frozen=sh.get('frozen')))
        # fix skipped events that come after used ones
    for a, b in zip(beats, beats[1:] + [None]): a['b1'] = b['b0'] if b else round(t, 3)
    return S, dict(slug=slug, mode=mode, fps=FPS, dur=round(t, 3), beats=beats, shots=shots, fade=mode == 'long', draft=draft), voices, marks

# ---------------------------------------------------------------- sound: plucked strings, flute, tabla, effects (all synthesized here)
rng = np.random.default_rng(4); hz = lambda m: 440 * 2 ** ((m - 69) / 12)
def pluck(f, d, a):
    n = int(d * SR); N = int(SR / f); b = rng.uniform(-1, 1, N); b = np.convolve(b, np.ones(3) / 3, 'same'); y = np.zeros(n); 
    k = np.arange(n) / SR; y = sum(np.sin(2 * np.pi * f * h * k * (1 + .0004 * h * h)) * np.exp(-k * (2.2 + h * 1.5)) / h ** 1.15 for h in range(1, 8)); return y * a * np.minimum(1, k / .003)
def flute(f, d, a):
    k = np.arange(int(d * SR)) / SR; v = 1 + .006 * np.sin(2 * np.pi * 5.2 * k) * np.minimum(1, k / .3); y = np.sin(2 * np.pi * f * np.cumsum(v) / SR) + .22 * np.sin(4 * np.pi * f * np.cumsum(v) / SR); return y * a * np.minimum(1, k / .07) * np.minimum(1, (d - k) / .1)
def drum(kind, a):
    k = np.arange(int(.32 * SR)) / SR
    if kind == 'ge': f = 78 + 46 * np.exp(-k * 16); return a * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-k * 9)
    if kind == 'na': return a * .5 * (np.sin(2 * np.pi * 392 * k) + .5 * np.sin(2 * np.pi * 790 * k)) * np.exp(-k * 26)
    return a * .3 * np.convolve(rng.standard_normal(len(k)), [.5, -.5], 'same') * np.exp(-k * 60)
def noise(d, L, dec): m = int(d * SR); z = np.convolve(rng.standard_normal(m), np.ones(L) / L, 'same'); k = np.arange(m) / SR; return z / (abs(z).max() + 1e-9) * np.exp(-k * dec)
def sweep(f0, f1, d): k = np.arange(int(d * SR)) / SR; f = f0 * (f1 / f0) ** (k / d); return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.minimum(1, k / .01) * np.minimum(1, (d - k) / .05)
MOOD = {'day': ([0, 2, 4, 7, 9], 62, .27, 1), 'happy': ([0, 2, 4, 7, 9], 64, .22, 1), 'sad': ([0, 3, 5, 7, 10], 57, .5, 0), 'night': ([0, 1, 5, 7, 8], 57, .42, 0), 'sneak': ([0, 3, 6, 7, 10], 55, .3, .6), 'magic': ([0, 2, 4, 6, 9], 66, .24, .3), 'grand': ([0, 1, 4, 5, 7, 8, 11], 60, .27, 1)}
def mix(S, T, voices, marks):
    n = int((T['dur'] + .05) * SR); mus = np.zeros(n + SR * 4); fx = np.zeros(n + SR * 4); vo = np.zeros(n + SR * 4)
    def put(b, t, y, g=1.0): i = max(0, int(t * SR)); y = y[:max(0, len(b) - i)]; b[i:i + len(y)] += y * g
    for t0, a in voices: put(vo, t0, a)
    r = np.random.default_rng(abs(sum(map(ord, T['slug']))) % 9999)
    mm = {}; used = [i for i, sh in enumerate(S['shots'])]
    # mood per timeline shot
    src = [sh for i, sh in enumerate(S['shots']) if any(b['id'].startswith(f'{i:02d}') for b in T['beats'])]
    for si, sh in enumerate(src):
        B = [b for b in T['beats'] if b['shot'] == si]; a, e = B[0]['b0'], B[-1]['b1']; m = sh.get('mood') or ('night' if 'night' in (sh.get('tod') or '') else 'magic' if sh.get('tod') == 'magic' else 'sad' if sh.get('tod') == 'rain' else 'day'); sc, root, st, dr = MOOD[m]
        t, j, pos = a, 0, 4; motif = [int(x) for x in r.integers(-2, 3, 8)]
        while t < e - .05:
            if j % 16 not in (5, 11, 13): pos = int(np.clip(pos + motif[j % 8], 0, 2 * len(sc) - 1)); f = hz(root + 12 * (pos // len(sc)) + sc[pos % len(sc)]); put(mus, t, pluck(f, min(1.3, st * 5), .1 if j % 4 == 0 else .07))
            if j % 8 == 0: put(mus, t, pluck(hz(root - 12), 2.0, .1)); 
            if j % 8 == 4: put(mus, t, pluck(hz(root - 5), 1.6, .07))
            if j % 32 == 0 and m in ('sad', 'night', 'day', 'magic'): put(mus, t, flute(hz(root + 12 + sc[(j // 32) % len(sc)]), min(st * 7, e - t + .2), .03))
            if dr:
                q = [('ge', 1), None, ('na', .7), ('ti', .6), ('ge', .7), ('na', .7), ('ti', .5), ('na', .8)][j % 8]
                if q: put(mus, t, drum(q[0], .13 * q[1] * dr))
            t += st; j += 1
        if sh.get('tod') == 'rain': put(fx, a, noise(e - a, 6, 0) * np.minimum(1, np.arange(int((e - a) * SR)) / SR / .4), .05)
        elif 'night' in (sh.get('tod') or ''):
            t = a + .3
            while t < e - .3: put(fx, t, sum(np.pad(np.sin(2 * np.pi * 4300 * np.arange(int(.03 * SR)) / SR) * np.hanning(int(.03 * SR)), (int(q * .055 * SR), int((3 - q) * .055 * SR))) for q in range(4)), .012); t += 1.1
        elif sh['set'] in ('village', 'forest', 'river', 'field', 'school'):
            t = a + .5
            while t < e - .4:
                for q in range(int(r.integers(2, 5))): put(fx, t + q * .13, sweep(2700 + 600 * r.random(), 3500 + 500 * r.random(), .09), .016)
                t += 2.2 + 2 * r.random()
    pent = [0, 2, 4, 7, 9, 12, 14, 16]
    for v, t in marks:
        if v in ('sparkle', 'swirl', 'title'):
            for q in range(8): put(fx, t + q * .06, pluck(hz(84 + pent[q]), .9, .1))
        if v == 'burst': put(fx, t - .02, noise(.5, 5, 7), .13); [put(fx, t + q * .045, pluck(hz(79 + pent[q]), 1.2, .15)) for q in range(8)]
        if v == 'smoke': put(fx, t, noise(.7, 26, 5), .3); put(fx, t, sweep(900, 170, .35), .1)
        if v in ('coins', 'raincoins'): [put(fx, t + q * .085 + .03 * r.random(), pluck(hz(94 + r.integers(0, 7)), .35, .09)) for q in range(20)]
        if v == 'bang': put(fx, t, sweep(420, 980, .13), .13)
        if v == 'ask': put(fx, t, sweep(500, 760, .2), .1)
        if v == 'flash': put(fx, t, noise(.6, 3, 5), .15)
        if v == 'shake': put(fx, t, noise(.6, 120, 6), .42); put(fx, t, drum('ge', .6))
        if v == 'jump': put(fx, t, sweep(300, 640, .16), .07)
        if v in ('rainmud', 'mangoes', 'rainmango'): [put(fx, t + q * .19 + .08 * r.random(), sweep(260, 90, .1), .15) for q in range(14)]
        if v == 'end': [put(fx, t + a, pluck(hz(m), 2.2, .13)) for a, m in ((0, 62), (.14, 66), (.28, 69), (.42, 74), (.42, 78))]
    # music steps back under the voice
    w = int(.12 * SR); lv = np.convolve(np.abs(vo), np.ones(w) / w, 'same'); duck = 1 - .62 * np.clip(lv / .035, 0, 1); w2 = int(.2 * SR); duck = np.convolve(duck, np.ones(w2) / w2, 'same')
    out = vo * .95 + mus * duck * 1.25 + fx * (1 - .25 * np.clip(lv / .05, 0, 1)); out = out[:n]; k = np.arange(n) / SR; out *= np.minimum(1, (n / SR - k) / .5) if T['mode'] == 'long' else np.minimum(1, (n / SR - k) / .12); return np.tanh(out * 1.15) / 1.15

def main(slug, mode):
    S, T, v, m = timeline(slug, mode); d = H / 'work' / slug; d.mkdir(parents=True, exist_ok=True); cast = S['cast']
    (d / f'{mode}.json').write_text(json.dumps(dict(story=dict(te=S['te'], en=S['en'], moral=S['moral'], hook=S.get('hook'), cast=cast), tl=T), ensure_ascii=False), encoding='utf-8')
    a = mix(S, T, v, m); subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', str(d / f'{mode}.wav')], input=a.astype(np.float32).tobytes(), check=True)
    print(slug, mode, T['dur'], 's', len(T['beats']), 'beats', 'DRAFT lines %d' % T['draft'] if T['draft'] else ''); return T
if __name__ == '__main__': sys.stdout.reconfigure(encoding='utf-8'); main(sys.argv[1], sys.argv[2])

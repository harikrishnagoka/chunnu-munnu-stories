"""Chunnu Munnu Kathalu #2 — The Clever Rabbit and the Lion, flat 2D, two separate layouts.
python film.py L|P audio | still T.. | render [workers]
"""
import json, math, os, subprocess, sys, wave
from functools import lru_cache
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
O = sys.argv[1] if len(sys.argv) > 1 and sys.argv[1] in ('L', 'P') else 'L'
W, H = (1920, 1080) if O == 'L' else (1080, 1920)
FPS, SR = 24, 24000
FAM = '../story01_2d/art/'

# ------------------------------------------------------------------ timeline
S = json.load(open('voice/script.json', encoding='utf-8'))
C, LINE, VOX = {}, {}, {}
t = 0.0
for it in S:
    if it[0] == 'hold': C[it[1]] = (t, t + it[2]); t += it[2]; continue
    lid, who, te, en, pause = it; t += pause
    with wave.open(f'voice/{lid}.wav') as w: pcm = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    VOX[lid] = pcm; C[lid] = (t, t + len(pcm) / SR); LINE[lid] = (who, en); t += len(pcm) / SR
TOTAL = t + 0.3
s_ = lambda k: C[k][0]; e_ = lambda k: C[k][1]

def env(lid, tt):
    if lid not in VOX: return 0.0
    a, b = C[lid]
    if not (a <= tt < b): return 0.0
    i = int((tt - a) * SR); seg = VOX[lid][i:i + 1200]
    return float(np.sqrt((seg ** 2).mean())) if len(seg) else 0.0
def speaker(tt):
    for lid, (who, en) in LINE.items():
        if C[lid][0] - .1 <= tt < C[lid][1] + .1: return lid, who
    return None, None

SHOTS = [('bed1', 0), ('title', s_('title')), ('den1', e_('title')), ('meet1', s_('l7')), ('den2', s_('l9')), ('meet2', s_('l12')),
         ('well1', s_('l14')), ('den3', s_('l16')), ('bedq', s_('l20')), ('well2', e_('think')), ('party', s_('l29')), ('bed2', s_('l30'))]
def shot_at(tt):
    cur = SHOTS[0]
    for sh in SHOTS:
        if tt >= sh[1]: cur = sh
    return cur
LEAP = (s_('l27') + 1.0, s_('l27') + 1.0 + .9)          # lion jumps into the well
SPLASH = LEAP[1]

# ------------------------------------------------------------------ audio
def audio():
    n = int(TOTAL * SR); out = np.zeros(n, np.float32); tt = np.arange(n) / SR
    for lid in VOX: i = int(s_(lid) * SR); out[i:i + len(VOX[lid])] += VOX[lid] * .95
    def put(i, seg):
        if i < n: out[i:i + len(seg)] += seg[:max(0, n - i)]
    def note(at, f, dur, amp, kind='box'):
        k = np.arange(int(dur * SR)) / SR
        if kind == 'box': w = np.sin(2 * np.pi * f * k) + .35 * np.sin(4 * np.pi * f * k); e = np.exp(-k * 3.2)
        elif kind == 'mar': w = np.sin(2 * np.pi * f * k) + .2 * np.sin(8 * np.pi * f * k) * np.exp(-k * 20); e = np.exp(-k * 5)
        elif kind == 'pad': w = np.sin(2 * np.pi * f * k) + .3 * np.sin(2 * np.pi * f * 1.003 * k); e = np.minimum(1, k / .4) * np.minimum(1, (dur - k) / .5)
        else: w = np.sin(2 * np.pi * f * k); e = np.exp(-k * 4)
        put(int(at * SR), (w * e * amp).astype(np.float32))
    hz = lambda m: 440 * 2 ** ((m - 69) / 12)
    sec = [(0, s_('title'), 'lull'), (s_('title'), s_('l5'), 'lilt'), (s_('l5'), s_('l12'), 'tense'), (s_('l12'), s_('l16'), 'lilt'),
           (s_('l16'), s_('l20'), 'tense'), (s_('l20'), e_('think'), 'none'), (e_('think'), s_('l28'), 'tense'), (s_('l28'), e_('party'), 'theme'),
           (e_('party'), TOTAL, 'lull')]
    prog = {'lull': [[60, 64, 67, 72], [57, 60, 64, 69], [53, 57, 60, 65], [55, 59, 62, 67]],
            'lilt': [[62, 66, 69, 74], [59, 62, 66, 71], [55, 59, 62, 67], [57, 61, 64, 69]],
            'theme': [[60, 64, 67, 72], [65, 69, 72, 77], [67, 71, 74, 79], [60, 64, 67, 72]], 'tense': [[45, 48, 52], [44, 48, 51]]}
    for a, b, st in sec:
        if st == 'none': continue
        beat = {'lull': .5, 'lilt': .3, 'theme': .24, 'tense': 1.2}[st]; x, j = a, 0
        while x < b - .2:
            ch = prog[st][(j // 8) % len(prog[st])]
            if st == 'tense':
                if j % 2 == 0: note(x, hz(ch[0] - 12), 2.6, .05, 'pad'); note(x, hz(ch[2]), 2.6, .02, 'pad')
            else:
                pat = [0, 1, 2, 3, 2, 1, 0, 2]; kind = 'box' if st == 'lull' else 'mar'
                note(x, hz(ch[pat[j % 8]] + (12 if st == 'lull' else 0)), 1.2, .045 if kind == 'box' else .055, kind)
                if j % 4 == 0: note(x, hz(ch[0] - 12), 1.6, .04, 'sine')
            x += beat; j += 1
    rng = np.random.default_rng(7)
    def noise(at, dur, amp, lo=.02, decay=8.0):
        m = int(dur * SR); z = rng.standard_normal(m); L = max(1, int(1 / lo)); z = np.convolve(z, np.ones(L) / L, 'same')
        k = np.arange(m) / SR; put(int(at * SR), (z / (np.abs(z).max() + 1e-9) * amp * np.exp(-k * decay)).astype(np.float32))
    def sweep(at, f0, f1, dur, amp):
        k = np.arange(int(dur * SR)) / SR; f = f0 + (f1 - f0) * k / dur
        put(int(at * SR), (amp * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-k * 3 / dur)).astype(np.float32))
    def roar(at, dur=1.3, amp=.35, echo=False):
        m = int(dur * SR); k = np.arange(m) / SR; z = rng.standard_normal(m)
        z = np.convolve(z, np.ones(12) / 12, 'same'); f = 95 - 30 * k / dur
        saw = 2 * ((np.cumsum(f) / SR) % 1) - 1; growl = 1 + .6 * np.sin(2 * np.pi * 28 * k)
        e = np.minimum(1, k / .12) * np.exp(-np.maximum(0, k - dur * .55) * 5)
        seg = (z * .6 + saw * .5) * growl * e; seg = seg / (np.abs(seg).max() + 1e-9) * amp
        put(int(at * SR), seg.astype(np.float32))
        if echo:
            for j, g in ((1, .5), (2, .25)): put(int((at + .35 * j) * SR), (seg * g).astype(np.float32))
    for _, st in SHOTS[1:]: noise(st - .05, .45, .08, .2, 9)
    roar(s_('title') + .4, 1.0, .25); roar(s_('roar1') + .05, 1.3, .4); roar(s_('l19') - .25, .5, .2)
    roar(s_('roar2') + .05, 1.0, .38, echo=True)
    for j, f in enumerate((1318.5, 1568, 2093)): note(s_('idea') + .3 + j * .09, f, .9, .1, 'sine')
    for k in range(int((e_('think') - s_('think')) * 2)): noise(s_('think') + k * .5, .05, .25, .9, 60)
    for k in range(int((e_('l14') - s_('l14')) * 2.5)): sweep(s_('l14') + k * .4, 400, 900, .12, .05)   # hops
    sweep(LEAP[0], 300, 1200, .5, .12); noise(SPLASH, 1.4, .45, .04, 3); noise(SPLASH + .05, .4, .3, .3, 12)
    for k in range(10): note(s_('party') + k * .18, hz(72 + [0, 4, 7, 12][k % 4]), .4, .05, 'sine')
    fade = np.minimum(1, np.minimum(tt / .5, (TOTAL - tt) / 1.5)); out *= fade
    with wave.open('mix.wav', 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(out, -1, 1) * 32767).astype(np.int16).tobytes())
    print('audio', round(TOTAL, 2))

# ------------------------------------------------------------------ art
BGF = {'bed': FAM + 'bg_bed.png' if O == 'L' else 'art/bgP_bed.png'}
for k in ('den', 'meet', 'well'): BGF[k] = f'art/bg{O}_{k}.png'
BGS = {}
def bg(name):
    if name not in BGS:
        b = Image.open(BGF[name]).convert('RGBA'); s = max(W / b.width, H / b.height) * 1.04
        BGS[name] = b.resize((int(b.width * s), int(b.height * s)), Image.LANCZOS)
    return BGS[name]
NAMES = {'r_hop': 'rr0', 'r_think': 'rr1', 'r_bow': 'rr2', 'r_point': 'rr3', 'r_scared': 'rr4', 'r_cheer': 'rr5',
         'l_roar': 'll0', 'l_angry': 'll1', 'l_hungry': 'll2', 'l_look': 'll3', 'l_leap': 'll4', 'l_wet': 'll5',
         'g_scared': 'aa0', 'g_cheer': 'aa1', 'e_talk': 'aa2', 'e_cheer': 'aa3'}
FAMN = {'a_tell': 'ff0', 'a_smile': 'ff1', 'a_teach': 'ff2', 'ch_talk': 'ff3', 'ch_think': 'ff4', 'ch_sleep': 'ff5',
        'mu_up': 'ff6', 'mu_shock': 'ff7', 'mu_sleep': 'ff8'}
@lru_cache(None)
def raw(name):
    if name in FAMN: return Image.open(FAM + FAMN[name] + '.png').convert('RGBA')
    return Image.open(f'art/{NAMES.get(name, name)}.png').convert('RGBA')
@lru_cache(512)
def spr(name, h, flip=False):
    im = raw(name); f = h / im.height; im = im.resize((max(1, int(im.width * f)), max(1, int(h))), Image.LANCZOS)
    return im.transpose(Image.FLIP_LEFT_RIGHT) if flip else im
BOLD = next(f for f in ('C:/Windows/Fonts/segoeuib.ttf', '/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf') if os.path.exists(f))
F_B = lambda n: ImageFont.truetype(BOLD, n)
F_TE = ImageFont.truetype('../story01/fonts/Mallanna-Regular.ttf', 110 if O == 'L' else 104, layout_engine=ImageFont.Layout.RAQM)
F_CAP, F_NAME, F_BIG, F_MID = (F_B(48), F_B(30), F_B(84), F_B(54)) if O == 'L' else (F_B(54), F_B(32), F_B(76), F_B(48))
NAME = {'a': ('Ammamma', (190, 70, 140)), 'l': ('Lion', (200, 110, 0)), 'r': ('Bujji', (230, 90, 140)),
        'e': ('Grandpa Elephant', (100, 110, 130)), 'c': ('Chunnu', (215, 150, 0)), 'm': ('Munnu', (40, 100, 200))}

# ------------------------------------------------------------------ layouts: (x, bottom y, height, flip)
LAY = {
 'L': {'bed': dict(ch=(420, 790, 330, 0), mu=(720, 795, 300, 0), am=(1690, 930, 430, 1), chs=(400, 740, 150, 1), mus=(760, 745, 135, 1), amflip_teach=0),
       'den': dict(lion=(1330, 800, 430, 1), rab=(760, 960, 300, 0), grp=(760, 965, 360, 0), ele=(280, 985, 460, 0), cam_l=(1250, 520), cam_r=(800, 640)),
       'meet': dict(grp=(480, 950, 400, 0), ele=(1450, 960, 500, 1), rab=(980, 1000, 300, 0), cam_g=(600, 620), cam_e=(1350, 560), cam_r=(980, 700)),
       'well': dict(well=(540, 730), rab_path=((1950, 1000), (900, 985)), rab=(880, 990, 290, 1), rab2=(1330, 995, 290, 1), lion=(870, 985, 330, 1), wet=(1000, 990, 330, 0), cam_w=(800, 600)),
       'cap': 'bottom', 'inset': (1700, 210, 150)},
 'P': {'bed': dict(ch=(560, 1430, 330, 1), mu=(830, 1440, 300, 1), am=(230, 1760, 520, 0), chs=(560, 1380, 160, 1), mus=(820, 1420, 145, 1), amflip_teach=1),
       'den': dict(lion=(740, 1300, 470, 1), rab=(330, 1720, 330, 0), grp=(800, 1800, 360, 0), ele=(260, 1790, 460, 0), cam_l=(700, 1050), cam_r=(400, 1450)),
       'meet': dict(grp=(300, 1660, 400, 0), ele=(820, 1700, 520, 1), rab=(560, 1820, 320, 0), cam_g=(400, 1350), cam_e=(780, 1300), cam_r=(560, 1500)),
       'well': dict(well=(690, 1290), rab_path=((-120, 1800), (520, 1760)), rab=(520, 1760, 320, 0), rab2=(870, 1860, 280, 1), lion=(300, 1560, 330, 0), wet=(450, 1600, 330, 0), cam_w=(620, 1350)),
       'cap': 'top', 'inset': (870, 760, 150)},
}[O]

def ease(x): x = min(1, max(0, x)); return x * x * (3 - 2 * x)
def lerp(a, b, x): return a + (b - a) * x
def act(name, pos, who=None, **kw):
    x, y, h, fl = pos; return dict(spr=name, x=x, y=y, h=h, flip=bool(fl), who=who, **kw)
def popf(tt, t0, d=.3, k=.22):
    u = tt - t0; return 1 + k * math.sin(min(1, max(0, u) / d) * math.pi) * (0 <= u < d)

# ------------------------------------------------------------------ scenes
def scene(tt):
    sh, st = shot_at(tt); A, FX = [], []; lid, who = speaker(tt); cam = (W / 2, H / 2, 1.0)
    if sh.startswith('bed'):
        Lb = LAY['bed']
        if sh == 'bed2' and tt >= e_('l35') + .3:
            A += [act('ch_sleep', Lb['chs']), act('mu_sleep', Lb['mus']), act('a_smile', Lb['am'], 'a')]
            FX.append(('night', ease((tt - e_('l35') - .3) / 1.2))); FX.append(('goodnight', tt - e_('l35') - .3))
        else:
            ch, mu, am = 'ch_talk', 'mu_up', 'a_smile'
            if sh == 'bedq': mu = 'mu_shock'; ch = 'ch_talk' if who == 'c' else 'ch_think'
            if who == 'a': am = 'a_teach' if lid == 'l32' else 'a_tell'
            amp = Lb['am'] if am != 'a_teach' else Lb['am'][:3] + (Lb['amflip_teach'],)
            A += [act(ch, Lb['ch'], 'c'), act(mu, Lb['mu'], 'm'), act(am, amp, 'a')]
        if sh == 'bedq' and tt >= s_('think'): FX.append(('think', tt - s_('think')))
        if sh == 'bed2' and s_('l32') + .3 <= tt < e_('l35') + .3: FX.append(('moral', tt))
        return 'bed', A, FX, (W / 2, H / 2, 1.04)
    if sh == 'title':
        Ld = LAY['den']; A.append(act('l_roar', Ld['lion'][:2] + (Ld['lion'][2] * popf(tt, st + .4, .4, .12), Ld['lion'][3])))
        A.append(act('r_hop', (Ld['rab'][0], Ld['rab'][1] - 40 * abs(math.sin((tt - st) * 5)), Ld['rab'][2], 0)))
        FX.append(('title', tt - st)); return 'den', A, FX, (W / 2, H / 2, 1.0)
    if sh in ('den1', 'den2', 'den3'):
        Ld = LAY['den']; cam = (Ld['cam_l'][0], Ld['cam_l'][1], 1.12)
        if sh == 'den1':
            pose = 'l_roar' if tt < s_('l5') or tt >= s_('roar1') else 'l_hungry'
            A.append(act(pose, Ld['lion'][:2] + (Ld['lion'][2] * popf(tt, s_('roar1'), .4, .15), Ld['lion'][3]), 'l'))
            if s_('roar1') <= tt < s_('l7'): FX.append(('roar', tt - s_('roar1')))
            if tt < s_('l5'): cam = (W / 2, H / 2, 1.0)
        elif sh == 'den2':
            A.append(act('l_angry' if tt < s_('l10') else 'l_hungry', Ld['lion'], 'l'))
            A.append(act('g_scared', Ld['grp'])); A.append(act('e_talk', Ld['ele'], 'e'))
            cam = (Ld['cam_r'][0], Ld['cam_r'][1], 1.08) if who == 'e' else (Ld['cam_l'][0], Ld['cam_l'][1], 1.12) if who == 'l' else (W / 2, H / 2, 1.0)
            if s_('l11') - .3 <= tt < e_('l11') + .5: FX.append(('inset', 'mu_shock', 'm', tt - s_('l11') + .3))
        else:
            x = lerp(W + 200 if O == 'L' else -200, Ld['rab'][0], ease((tt - st) / 2.2))
            A.append(act('l_angry' if tt < s_('l19') else 'l_roar', Ld['lion'][:2] + (Ld['lion'][2] * popf(tt, s_('l19'), .35, .12), Ld['lion'][3]), 'l'))
            rp = 'r_hop' if tt < st + 2.2 else 'r_bow' if tt < s_('l19') else 'r_scared'
            A.append(act(rp, (x, Ld['rab'][1] - (30 * abs(math.sin((tt - st) * 6)) if rp == 'r_hop' else 0), Ld['rab'][2], 1 if (O == 'L' and rp == 'r_hop') else 0), 'r'))
            cam = (Ld['cam_r'][0], Ld['cam_r'][1], 1.1) if who == 'r' else (Ld['cam_l'][0], Ld['cam_l'][1], 1.12) if who == 'l' else (W / 2, H / 2, 1.0)
            if s_('l19') <= tt < s_('l19') + .5: FX.append(('shake', tt - s_('l19')))
        return 'den', A, FX, cam
    if sh in ('meet1', 'meet2', 'party'):
        Lm = LAY['meet']
        if sh == 'meet1':
            A += [act('g_scared', Lm['grp']), act('e_talk', Lm['ele'], 'e')]
            cam = (Lm['cam_e'][0], Lm['cam_e'][1], 1.12) if who == 'e' else (Lm['cam_g'][0], Lm['cam_g'][1], 1.08)
        elif sh == 'meet2':
            A += [act('g_scared', Lm['grp']), act('e_talk', Lm['ele'])]
            rp = 'r_scared' if tt < s_('l13') else 'r_think'
            A.append(act(rp, Lm['rab'][:2] + (Lm['rab'][2] * popf(tt, st + .8, .3, .25), 0), 'r'))
            cam = (Lm['cam_r'][0], Lm['cam_r'][1], 1.15)
            if tt >= s_('l13') + 1.5: FX.append(('sparkle', tt))
        else:
            b = lambda k: 30 * abs(math.sin(tt * 6 + k))
            A += [act('g_cheer', (Lm['grp'][0], Lm['grp'][1] - b(0)) + Lm['grp'][2:]), act('e_cheer', Lm['ele'], 'e'),
                  act('r_cheer', (Lm['rab'][0], Lm['rab'][1] - b(1.5)) + Lm['rab'][2:])]
            FX.append(('confetti', tt - st)); cam = (W / 2, H / 2, 1.02)
        return 'meet', A, FX, cam
    # well shots
    Lw = LAY['well']; wx, wy = Lw['well']; cam = (Lw['cam_w'][0], Lw['cam_w'][1], 1.08)
    if sh == 'well1':
        (x0, y0), (x1, y1) = Lw['rab_path']; u = ease((tt - st) / (e_('l14') - st - .3))
        if tt < e_('l14'):
            A.append(act('r_hop', (lerp(x0, x1, u), lerp(y0, y1, u) - 35 * abs(math.sin((tt - st) * 6)), Lw['rab'][2], Lw['rab'][3]), 'r'))
        else:
            A.append(act('r_point' if tt < s_('idea') else 'r_think', Lw['rab'][:3] + (Lw['rab'][3] if True else 0,), 'r'))
            if tt >= s_('l15'): FX.append(('wellview', tt - s_('l15'), 'rab'))
        if tt >= s_('idea'): FX.append(('bulb', tt - s_('idea')))
        cam = (Lw['cam_w'][0], Lw['cam_w'][1], 1.15 if tt >= e_('l14') else 1.0)
        return 'well', A, FX, cam
    # well2: the trick
    rab = act('r_point' if tt < s_('l28') else 'r_cheer', Lw['rab2'], 'r')
    lx, ly, lh, lf = Lw['lion']
    if tt < s_('l24'):
        u = ease((tt - st) / 2.5); A.append(act('l_angry', (lerp(lx + (500 if O == 'L' else -500), lx, u), ly, lh, lf), 'l'))
    elif tt < LEAP[0]:
        A.append(act('l_look' if not (s_('roar2') <= tt < s_('l25') or s_('l26') <= tt < e_('l26')) else 'l_roar', (lx, ly, lh, lf), 'l'))
    elif tt < LEAP[1]:
        u = (tt - LEAP[0]) / (LEAP[1] - LEAP[0]); px = lerp(lx, wx, ease(u)); py = lerp(ly, wy + 40, u) - 260 * math.sin(u * math.pi)
        A.append(act('l_leap', (px, py, lh * (1 - .55 * u * u), lf), 'l', rot=(-1 if lf else 1) * -35 * u))
    elif tt >= s_('l28'):
        u = (tt - s_('l28')) / 2.8; wxp = lerp(Lw['wet'][0], -400, ease(u)); A.append(act('l_wet', (wxp, Lw['wet'][1] - 20 * abs(math.sin(tt * 9)), Lw['wet'][2], 0), 'l'))
    A.append(rab)
    if s_('roar2') - .2 <= tt < e_('l25') + .3: FX.append(('wellview', tt - s_('roar2') + .2, 'lion'))
    if SPLASH <= tt < SPLASH + 2.0: FX.append(('splash', tt - SPLASH))
    if s_('roar2') <= tt < e_('l25'): FX.append(('roar', tt - s_('roar2')))
    cam = (Lw['cam_w'][0], Lw['cam_w'][1], 1.15 if s_('l24') <= tt < s_('l28') else 1.0)
    return 'well', A, FX, cam

# ------------------------------------------------------------------ camera
_CAM = None
def cam_path():
    global _CAM
    if _CAM is not None: return _CAM
    n = int(TOTAL * FPS) + 2; out = np.zeros((n, 3)); cur = None; prev = None
    for i in range(n):
        tt = i / FPS; tg = np.array(scene(tt)[3], float); sh = shot_at(tt)[0]
        if cur is None or sh != prev: cur = tg.copy()
        else: cur += (tg - cur) * (1 - math.exp(-1 / FPS / .55))
        prev = sh; out[i] = cur
    _CAM = out; return out

# ------------------------------------------------------------------ drawing
def paste_actor(img, a, tt, lid, who):
    im = spr(a['spr'], int(a['h']), a.get('flip', False)); sq = 1.0
    if a.get('who') and a['who'] == who and lid: sq = 1 + min(.05, env(lid, tt) * .45) * abs(math.sin(tt * 17))
    if sq != 1: im = im.resize((im.width, int(im.height * sq)), Image.BICUBIC)
    if a.get('rot'): im = im.rotate(a['rot'], resample=Image.BICUBIC, expand=True)
    img.alpha_composite(im, (int(a['x'] - im.width / 2), int(a['y'] - im.height)))
def star(d, x, y, r, col):
    d.polygon([(x, y - r), (x + r * .3, y - r * .3), (x + r, y), (x + r * .3, y + r * .3), (x, y + r), (x - r * .3, y + r * .3), (x - r, y), (x - r * .3, y - r * .3)], fill=col)
def glow(d, cx, cy, r, col, a):
    for i in range(10, 0, -1): rr = r * i / 10; d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), fill=col + (int(a * (11 - i) / 10),))
def card(d, box, a=1, fill=(255, 252, 240), r=30):
    x0, y0, x1, y1 = box
    d.rounded_rectangle((x0 + 6, y0 + 8, x1 + 6, y1 + 8), r, fill=(0, 0, 0, int(70 * a)))
    d.rounded_rectangle(box, r, fill=fill + (int(240 * a),), outline=(70, 50, 40, int(255 * a)), width=5)

def draw_world_fx(img, FX, A, tt):
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    rab = next((a for a in A if a.get('who') == 'r'), None); lion = next((a for a in A if a.get('who') == 'l'), None)
    for fx in FX:
        k = fx[0]
        if k == 'bulb' and rab:
            a = min(1, fx[1] / .25) * min(1, (e_('idea') + .3 - tt) / .3); bx, by = rab['x'] + 20, rab['y'] - rab['h'] - 110 - 8 * math.sin(tt * 3)
            glow(d, bx, by, 130, (255, 230, 120), int(150 * a))
            for i in range(10):
                ang = math.radians(i * 36 + tt * 40); d.line((bx + math.cos(ang) * 70, by + math.sin(ang) * 70, bx + math.cos(ang) * 100, by + math.sin(ang) * 100), fill=(255, 200, 40, int(255 * a)), width=7)
            d.ellipse((bx - 46, by - 54, bx + 46, by + 38), fill=(255, 221, 64, int(255 * a)), outline=(110, 70, 20, int(255 * a)), width=6)
            d.rounded_rectangle((bx - 23, by + 32, bx + 23, by + 64), 8, fill=(150, 150, 165, int(255 * a)), outline=(80, 80, 90, int(255 * a)), width=5)
        if k == 'sparkle' and rab:
            for i in range(6):
                ph = (tt * .8 + i / 6) % 1; sx = rab['x'] + 160 * math.cos(i * 1.7 + tt * .4); sy = rab['y'] - rab['h'] * .6 + 140 * math.sin(i * 2.3) - 60 * ph
                star(d, sx, sy, 16 * math.sin(ph * math.pi), (255, 255, 255, 220))
        if k == 'roar' and lion:
            u = fx[1]; hx = lion['x'] + (-1 if lion['flip'] else 1) * lion['h'] * .3; hy = lion['y'] - lion['h'] * .72
            for j in range(3):
                r = 80 + ((u * 260 + j * 90) % 270); al = int(200 * (1 - r / 350))
                d.arc((hx - r, hy - r, hx + r, hy + r), -40 + (180 if lion['flip'] else 0), 40 + (180 if lion['flip'] else 0), fill=(255, 255, 255, al), width=8)
        if k == 'splash':
            u = fx[1]; wx, wy = LAY['well']['well']
            for j in range(16):
                ang = math.radians(200 + j * 140 / 15); v = 520 + 80 * (j % 3); x = wx + math.cos(ang) * v * u; y = wy - 30 + math.sin(ang) * v * u + 700 * u * u
                r = 16 + 6 * (j % 3); d.ellipse((x - r, y - r * 1.2, x + r, y + r * 1.2), fill=(120, 190, 240, int(255 * max(0, 1 - u / 1.2))), outline=(255, 255, 255, int(255 * max(0, 1 - u / 1.2))), width=3)
        if k == 'confetti':
            rr = np.random.default_rng(1)
            for j in range(60):
                x = (rr.uniform(0, W) + 40 * math.sin(tt * 2 + j)) % W; y = (rr.uniform(-H, 0) + fx[1] * (300 + 200 * rr.uniform())) % (H + 100) - 50
                col = [(240, 80, 90), (255, 200, 40), (80, 180, 240), (120, 210, 100), (200, 120, 230)][j % 5]
                d.rectangle((x, y, x + 14, y + 22), fill=col + (230,))
        if k == 'night':
            ov.alpha_composite(Image.new('RGBA', (W, H), (15, 20, 60, int(120 * fx[1]))))
    img.alpha_composite(ov)

@lru_cache(None)
def reflection(kind):
    if kind == 'lion': im = raw('l_angry'); im = im.crop((int(im.width * .35), 0, im.width, int(im.height * .62)))
    else: im = raw('r_point'); im = im.crop((0, 0, im.width, int(im.height * .55)))
    a = np.asarray(im).astype(np.float32)
    a[..., :3] = a[..., :3] * .6 + np.array([40, 90, 140]) * .4; return Image.fromarray(a.astype(np.uint8))

def draw_ui(out, FX, tt, lid, who):
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov); top = LAY['cap'] == 'top'
    for fx in FX:
        k = fx[0]
        if k == 'title':
            u = fx[1]; a = min(1, u / .4) * min(1, (e_('title') - s_('title') - u) / .3); sc = 1 + .15 * max(0, 1 - u / .35)
            cy = 290 if O == 'L' else 520; bw, bh = (1100 if O == 'L' else 980) * sc, 360 * sc
            card(d, (W / 2 - bw / 2, cy - bh / 2, W / 2 + bw / 2, cy + bh / 2), a, (255, 248, 225), 40)
            d.text((W / 2, cy - 80), 'సింహం, కుందేలు', font=F_TE, fill=(150, 60, 20, int(255 * a)), anchor='mm')
            d.text((W / 2, cy + 60), 'The Clever Rabbit and the Lion', font=F_MID, fill=(60, 110, 50, int(255 * a)), anchor='mm')
            d.text((W / 2, cy + 135), 'Chunnu Munnu Kathalu · Story 2', font=F_NAME, fill=(80, 60, 50, int(255 * a)), anchor='mm')
        if k == 'wellview':                                         # circle: looking down into the well
            u, kind = fx[1], fx[2]; a = min(1, u / .3); R = 230 if O == 'L' else 300; cx, cy = (W - 330, 330) if O == 'L' else (W / 2, 820)
            dd = Image.new('RGBA', (2 * R, 2 * R), (0, 0, 0, 0)); g = ImageDraw.Draw(dd)
            g.ellipse((0, 0, 2 * R - 1, 2 * R - 1), fill=(120, 110, 100, 255)); g.ellipse((28, 28, 2 * R - 29, 2 * R - 29), fill=(25, 45, 70, 255))
            g.ellipse((70, 70, 2 * R - 71, 2 * R - 71), fill=(50, 100, 150, 255))
            rf = reflection(kind); f = (1.5 * R) / max(rf.size); rf = rf.resize((int(rf.width * f), int(rf.height * f)))
            wob = int(6 * math.sin(tt * 4)); dd.alpha_composite(rf, (R - rf.width // 2 + wob, R - rf.height // 2))
            for j in range(4):
                rr = 60 + ((u * 50 + j * 45) % 180); g.ellipse((R - rr, R - rr * .5, R + rr, R + rr * .5), outline=(200, 230, 255, 90), width=3)
            m = Image.new('L', dd.size, 0); ImageDraw.Draw(m).ellipse((0, 0, 2 * R - 1, 2 * R - 1), fill=int(255 * a))
            dd.putalpha(Image.fromarray(np.minimum(np.asarray(dd.getchannel('A')), np.asarray(m))))
            d.ellipse((cx - R - 8, cy - R - 8, cx + R + 8, cy + R + 8), fill=(255, 255, 255, int(255 * a)), outline=(70, 50, 40, int(255 * a)), width=6)
            ov.alpha_composite(dd, (int(cx - R), int(cy - R)))
            if kind == 'lion' and s_('roar2') <= tt < s_('roar2') + 1.8:
                for j in range(2):
                    v = tt - s_('roar2') - j * .4
                    if 0 <= v < 1.2:
                        d.text((cx + (-1) ** j * 120, cy - R - 40 - 40 * v), 'GRRR!', font=F_B(int(70 - 18 * j)), fill=(255, 240, 200, int(255 * (1 - v / 1.2))), anchor='mm', stroke_width=6, stroke_fill=(90, 40, 10, int(255 * (1 - v / 1.2))))
        if k == 'roar' and shot_at(tt)[0] == 'den1':
            v = fx[1]; d.text((W / 2, (300 if O == 'L' else 640) - 30 * v), 'ROAR!', font=F_B(int(120 + 30 * min(1, v * 3))), fill=(255, 200, 40, int(255 * max(0, 1 - v / 1.4))), anchor='mm', stroke_width=8, stroke_fill=(90, 40, 10, int(255 * max(0, 1 - v / 1.4))))
        if k == 'splash':
            v = fx[1]; d.text((W / 2, (260 if O == 'L' else 640)), 'SPLASH!', font=F_B(int(110 + 40 * min(1, v * 4))), fill=(120, 200, 255, int(255 * max(0, 1 - v / 1.8))), anchor='mm', stroke_width=8, stroke_fill=(20, 60, 120, int(255 * max(0, 1 - v / 1.8))))
        if k == 'think':
            u = fx[1]; a = min(1, u / .3); ty = 140 if O == 'L' else 560
            tw = d.textlength('What would you do?', font=F_BIG) / 2 + 60; card(d, (W / 2 - tw, ty - 70, W / 2 + tw, ty + 70), a, (255, 236, 150))
            d.text((W / 2, ty), 'What would you do?', font=F_BIG, fill=(90, 40, 20, int(255 * a)), anchor='mm')
            cx, cy, r = (1560, 360, 90) if O == 'L' else (W / 2, 790, 90)
            d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(255, 255, 255, int(250 * a)), outline=(90, 40, 20, int(255 * a)), width=8)
            ang = math.radians(-90 + 180 * math.floor(u * 2) / 2)
            d.line((cx, cy, cx + 70 * math.cos(ang), cy + 70 * math.sin(ang)), fill=(200, 40, 40, int(255 * a)), width=7)
            for j in range(3):
                qx, qy = ((300 + j * 140, 300 + 30 * math.sin(u * 3 + j)) if O == 'L' else (200 + j * 340, 980 + 30 * math.sin(u * 3 + j)))
                d.text((qx, qy), '?', font=F_B(100 + 20 * j), fill=(255, 255, 255, int(230 * a)), anchor='mm', stroke_width=6, stroke_fill=(90, 40, 20, int(230 * a)))
        if k == 'moral':
            rows = [('Brains beat strength!', s_('l32') + .3), ('Pride always loses.', s_('l32') + 2.6)]
            for j, (txt, t0) in enumerate(rows):
                if tt < t0: continue
                a = min(1, (tt - t0) / .3); y = (70 if O == 'L' else 560) + j * 120; bw = d.textlength(txt, font=F_MID) + 140
                card(d, (W / 2 - bw / 2, y, W / 2 + bw / 2, y + 100), a, (230, 250, 215)); star(d, W / 2 - bw / 2 + 60, y + 50, 26, (255, 190, 30, int(255 * a)))
                d.text((W / 2 + 25, y + 50), txt, font=F_MID, fill=(40, 90, 40, int(255 * a)), anchor='mm')
        if k == 'goodnight':
            a = min(1, fx[1] / .5); y0 = 160 if O == 'L' else 600; card(d, (W / 2 - 350, y0, W / 2 + 350, y0 + 170), a, (40, 50, 110))
            d.text((W / 2, y0 + 85), 'Good night!', font=F_BIG, fill=(255, 235, 160, int(255 * a)), anchor='mm')
        if k == 'inset':
            name, kw, u = fx[1], fx[2], fx[3]; a = min(1, u / .25); cx, cy, r = LAY['inset']; pop = 1 + .2 * max(0, 1 - u / .25)
            disc = Image.new('RGBA', (2 * r, 2 * r), (0, 0, 0, 0)); dd = ImageDraw.Draw(disc); dd.ellipse((0, 0, 2 * r - 1, 2 * r - 1), fill=(255, 236, 170, 255))
            k_ = spr(name, 380); dy = int(8 * abs(math.sin(tt * 17)) * min(1, (env(lid, tt) if who == kw else 0) * 10))
            disc.alpha_composite(k_, (r - k_.width // 2, 40 - dy)); m = Image.new('L', disc.size, 0); ImageDraw.Draw(m).ellipse((0, 0, 2 * r - 1, 2 * r - 1), fill=int(255 * a))
            disc.putalpha(Image.fromarray(np.minimum(np.asarray(disc.getchannel('A')), np.asarray(m)))); disc = disc.resize((int(2 * r * pop), int(2 * r * pop)))
            d.ellipse((cx - r * pop - 8, cy - r * pop - 8, cx + r * pop + 8, cy + r * pop + 8), fill=(255, 255, 255, int(255 * a)), outline=(70, 50, 40, int(255 * a)), width=5)
            ov.alpha_composite(disc, (int(cx - disc.width / 2), int(cy - disc.height / 2)))
    if lid:
        who_, en = LINE[lid]; a = min(1, (tt - s_(lid) + .1) / .2, (e_(lid) + .1 - tt) / .2)
        if a > 0:
            maxw = 1350 if O == 'L' else 900; words, lines, cur = en.split(), [], ''
            for wd in words:
                if d.textlength(cur + ' ' + wd, font=F_CAP) > maxw and cur: lines.append(cur); cur = wd
                else: cur = (cur + ' ' + wd).strip()
            lines.append(cur); lh = F_CAP.size + 14
            bw = max(d.textlength(l, font=F_CAP) for l in lines) + 90; bh = lh * len(lines) + 46
            by = (H - 60 - bh) if not top else 250; bx = (W - bw) / 2
            card(d, (bx, by, bx + bw, by + bh), a)
            nm, col = NAME[who_]; nw = d.textlength(nm, font=F_NAME) + 44
            d.rounded_rectangle((bx + 40, by - 26, bx + 40 + nw, by + 24), 24, fill=col + (int(255 * a),))
            d.text((bx + 62, by - 21), nm, font=F_NAME, fill=(255, 255, 255, int(255 * a)))
            for i, l in enumerate(lines): d.text((W / 2, by + 30 + lh * i), l, font=F_CAP, fill=(45, 35, 30, int(255 * a)), anchor='mt')
    out.alpha_composite(ov)

def frame(i):
    tt = i / FPS; b, A, FX, _ = scene(tt); lid, who = speaker(tt)
    B = bg(b); img = Image.new('RGBA', (W, H)); mx = (B.width - W) / 2 - 8
    img.paste(B, (int(-(B.width - W) / 2 + max(-mx, min(mx, -6 * math.sin(tt * .2)))), -(B.height - H) // 2))
    for a in A: paste_actor(img, a, tt, lid, who)
    draw_world_fx(img, FX, A, tt)
    cx, cy, s = cam_path()[i]
    for fx in FX:
        if fx[0] in ('shake',) or (fx[0] == 'roar' and fx[1] < .5) or (fx[0] == 'splash' and fx[1] < .4): cx += 12 * math.sin(tt * 90); cy += 6 * math.cos(tt * 70)
    vw, vh = W / s, H / s; x0, y0 = max(0, min(W - vw, cx - vw / 2)), max(0, min(H - vh, cy - vh / 2))
    out = img.crop((int(x0), int(y0), int(x0 + vw), int(y0 + vh))).resize((W, H), Image.BICUBIC)
    draw_ui(out, FX, tt, lid, who)
    for st in [x[1] for x in SHOTS[1:]]:
        dd = abs(tt - st)
        if dd < .12: out = Image.blend(out, Image.new('RGBA', (W, H), (255, 250, 235, 255)), .55 * (1 - dd / .12))
    fade = min(1, tt / .5, (TOTAL - tt) / 1.2)
    if fade < 1: out = Image.blend(Image.new('RGBA', (W, H), (0, 0, 0, 255)), out, max(0, fade))
    return out.convert('RGB')

NAMEOUT = f'simham-kundelu-{"16x9" if O == "L" else "9x16"}'
def render_part(args):
    k, parts = args; N = int(TOTAL * FPS); a, b = N * k // parts, N * (k + 1) // parts
    cam_path(); os.makedirs(f'parts{O}', exist_ok=True); out = f'parts{O}/p{k:02d}.mp4'
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    for i in range(a, b): p.stdin.write(frame(i).tobytes())
    p.stdin.close(); p.wait(); return out

if __name__ == '__main__':
    cmd = sys.argv[2]
    if cmd == 'audio': audio()
    elif cmd == 'cues': print({k: [round(a, 1), round(b, 1)] for k, (a, b) in C.items()}, round(TOTAL, 1))
    elif cmd == 'still':
        os.makedirs('stills', exist_ok=True)
        for v in sys.argv[3:]:
            tt = float(v) if v[0].isdigit() else s_(v) + .6
            frame(int(tt * FPS)).save(f'stills/{O}_{v}.jpg', quality=85)
    elif cmd == 'part':                       # GitHub Actions: render one slice
        print(render_part((int(sys.argv[3]), int(sys.argv[4]))))
    elif cmd == 'assemble':
        n = int(sys.argv[3]); outs = [f'p{k:02d}.mp4' for k in range(n)]
        open(f'parts{O}/list.txt', 'w').write(''.join(f"file '{o}'\n" for o in outs))
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', f'parts{O}/list.txt', '-i', 'mix.wav',
                        '-c:v', 'libx264', '-crf', '24', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-af', 'loudnorm=I=-14:TP=-1.5',
                        '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', NAMEOUT + '.mp4'], check=True)
        print('done', NAMEOUT)
    elif cmd == 'render':
        from multiprocessing import Pool
        n = int(sys.argv[3]) if len(sys.argv) > 3 else 4; parts = 8
        with Pool(n) as pool: outs = pool.map(render_part, [(k, parts) for k in range(parts)])
        open(f'parts{O}/list.txt', 'w').write(''.join(f"file '{os.path.basename(o)}'\n" for o in outs))
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', f'parts{O}/list.txt', '-i', 'mix.wav',
                        '-c:v', 'libx264', '-crf', '24', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-af', 'loudnorm=I=-14:TP=-1.5',
                        '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', NAMEOUT + '.mp4'], check=True)
        print('done', NAMEOUT)

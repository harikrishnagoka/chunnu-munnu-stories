"""Chunnu Munnu Kathalu #3 — The Thirsty Crow, flat 2D, wide (L) and tall (P) layouts.
python film.py L|P audio | cues | still T.. | part k n | assemble n | render [workers]
"""
import json, math, os, subprocess, sys, wave
from functools import lru_cache
import numpy as np
from PIL import Image, ImageDraw, ImageFont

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

SHOTS = [('bed1', 0), ('title', s_('title')), ('field', e_('title')), ('garden1', s_('l8')), ('bedq', s_('l14')),
         ('garden2', e_('think')), ('party', s_('party')), ('bed2', s_('l25'))]
def shot_at(tt):
    cur = SHOTS[0]
    for sh in SHOTS:
        if tt >= sh[1]: cur = sh
    return cur
DROPS = [s_(f'c{n}') for n in range(1, 6)]                 # pebble lands in the pot at each count
def level(tt):                                             # water level inside the pot, 0..1
    lv = .18
    for d in DROPS:
        if tt >= d: lv += .1 * min(1, (tt - d) / .35)
    if tt >= s_('l20'): lv += .17 * min(1, (tt - s_('l20')) / 3)
    if tt >= s_('l22'): lv += .15 * min(1, (tt - s_('l22')) / 2)
    return min(1, lv)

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
    sec = [(0, s_('title'), 'lull'), (s_('title'), s_('l8'), 'lilt'), (s_('l8'), s_('l14'), 'tense'), (s_('l14'), e_('think'), 'none'),
           (e_('think'), s_('c1'), 'lilt'), (s_('c1'), e_('c5'), 'none'), (e_('c5'), e_('party'), 'theme'), (e_('party'), TOTAL, 'lull')]
    prog = {'lull': [[60, 64, 67, 72], [57, 60, 64, 69], [53, 57, 60, 65], [55, 59, 62, 67]],
            'lilt': [[62, 66, 69, 74], [59, 62, 66, 71], [55, 59, 62, 67], [57, 61, 64, 69]],
            'theme': [[60, 64, 67, 72], [65, 69, 72, 77], [67, 71, 74, 79], [60, 64, 67, 72]], 'tense': [[50, 53, 57], [48, 52, 55]]}
    for a, b, st in sec:
        if st == 'none': continue
        beat = {'lull': .5, 'lilt': .3, 'theme': .24, 'tense': 1.2}[st]; x, j = a, 0
        while x < b - .2:
            ch = prog[st][(j // 8) % len(prog[st])]
            if st == 'tense':
                if j % 2 == 0: note(x, hz(ch[0] - 12), 2.6, .045, 'pad'); note(x, hz(ch[2]), 2.6, .018, 'pad')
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
    for _, st in SHOTS[1:]: noise(st - .05, .45, .08, .2, 9)
    for k in range(5): sweep(s_('title') + .3 + k * .35, 500, 900, .12, .04)              # wing flaps
    for k in range(int((e_('fly') - s_('l7')) * 2.5)): sweep(s_('l7') + k * .4, 450, 850, .12, .035)
    note(s_('l9') - .2, 1318.5, .5, .06, 'sine')
    for k in range(3): noise(s_('l13') + .4 + k * .5, .25, .12, .1, 10)                     # pot scrapes
    for j, f in enumerate((1318.5, 1568, 2093)): note(s_('idea') + .3 + j * .09, f, .9, .1, 'sine')
    for k in range(int((e_('think') - s_('think')) * 2)): noise(s_('think') + k * .5, .05, .25, .9, 60)
    for d in DROPS: sweep(d, 900, 250, .18, .18); noise(d + .02, .25, .08, .3, 18)            # plop
    for k in range(4): sweep(s_('drink') + .2 + k * .45, 300, 180, .16, .12)                # gulps
    for k in range(10): note(s_('party') + k * .18, hz(72 + [0, 4, 7, 12][k % 4]), .4, .05, 'sine')
    fade = np.minimum(1, np.minimum(tt / .5, (TOTAL - tt) / 1.5)); out *= fade
    with wave.open('mix.wav', 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(out, -1, 1) * 32767).astype(np.int16).tobytes())
    print('audio', round(TOTAL, 2))

# ------------------------------------------------------------------ art
BGF = {'bed': FAM + 'bg_bed.png' if O == 'L' else 'art/bgP_bed.png', 'field': f'art/bg{O}_field.png', 'garden': f'art/bg{O}_garden.png'}
BGS = {}
def bg(name):
    if name not in BGS:
        b = Image.open(BGF[name]).convert('RGBA'); s = max(W / b.width, H / b.height) * 1.04
        BGS[name] = b.resize((int(b.width * s), int(b.height * s)), Image.LANCZOS)
    return BGS[name]
NAMES = {'k_fly': 'kk0', 'k_tired': 'kk1', 'k_happy': 'kk2', 'k_think': 'kk3', 'k_pebble': 'kk4', 'k_drink': 'kk5',
         'u_laugh': 'uu0', 'u_wow': 'uu1', 'u_clap': 'uu2', 'pot': 'uu3', 'pebbles': 'uu4', 'pot_full': 'uu5'}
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
F_TE = ImageFont.truetype('../story01/fonts/Mallanna-Regular.ttf', 110 if O == 'L' else 100, layout_engine=ImageFont.Layout.RAQM)
F_CAP, F_NAME, F_BIG, F_MID = (F_B(48), F_B(30), F_B(84), F_B(54)) if O == 'L' else (F_B(54), F_B(32), F_B(76), F_B(48))
NAME = {'a': ('Ammamma', (190, 70, 140)), 'k': ('Chinni', (60, 60, 70)), 'u': ('Chitti', (170, 110, 50)),
        'c': ('Chunnu', (215, 150, 0)), 'm': ('Munnu', (40, 100, 200))}
NUM = ['One', 'Two', 'Three', 'Four', 'Five']

# ------------------------------------------------------------------ layouts: (x, bottom y, height, flip)
LAY = {
 'L': {'bed': dict(ch=(420, 790, 330, 0), mu=(720, 795, 300, 0), am=(1690, 930, 430, 1), chs=(400, 740, 150, 1), mus=(760, 745, 135, 1), amflip_teach=0),
       'field': dict(tired=(960, 830, 300, 0), sky=(380, 260)),
       'garden': dict(pot=(860, 930, 360, 0), peb=(330, 950, 130, 0), crow=(600, 940, 250, 0), sq=(1500, 900, 230, 0), rim=(760, 600),
                      cam_pot=(800, 640), cam_sq=(1300, 620)),
       'cap': 'bottom', 'inset': (1700, 210, 150), 'view': (W - 320, 320, 220)},
 'P': {'bed': dict(ch=(560, 1430, 330, 1), mu=(830, 1440, 300, 1), am=(230, 1760, 520, 0), chs=(560, 1380, 160, 1), mus=(820, 1420, 145, 1), amflip_teach=1),
       'field': dict(tired=(540, 1700, 330, 0), sky=(200, 700)),
       'garden': dict(pot=(640, 1640, 400, 0), peb=(190, 1680, 140, 0), crow=(370, 1650, 270, 0), sq=(880, 1500, 230, 0), rim=(530, 1250),
                      cam_pot=(520, 1400), cam_sq=(800, 1350)),
       'cap': 'top', 'inset': (870, 760, 150), 'view': (W / 2, 820, 260)},
}[O]

def ease(x): x = min(1, max(0, x)); return x * x * (3 - 2 * x)
def lerp(a, b, x): return a + (b - a) * x
def act(name, pos, who=None, **kw):
    x, y, h, fl = pos; return dict(spr=name, x=x, y=y, h=h, flip=bool(fl), who=who, **kw)
def popf(tt, t0, d=.3, k=.22):
    u = tt - t0; return 1 + k * math.sin(min(1, max(0, u) / d) * math.pi) * (0 <= u < d)

def crow_pebbles(tt, G):
    """Crow shuttles between the pebble pile and the pot; it is over the pot at each drop time."""
    px, pot = G['peb'][0] + 40, G['pot'][0] - 30; gy = G['pot'][1] - G['pot'][2] - 40
    T = [DROPS[0] - 1.6] + DROPS
    for a, b in zip(T, T[1:]):
        if a <= tt < b:
            u = (tt - a) / (b - a)
            if u < .35: x = lerp(pot if a != T[0] else px, px, ease(u / .35)); going = False      # back to the pile
            else: x = lerp(px, pot, ease((u - .35) / .65)); going = True                         # carry a pebble
            y = lerp(G['peb'][1] - 40, gy, ease((u - .35) / .65) if going else 1 - ease(u / .35)) - 120 * math.sin(u * math.pi)
            return act('k_pebble' if going else 'k_fly', (x, y, G['crow'][2] * .95, 0 if going else 1), 'k')
    return act('k_happy', G['crow'], 'k')

# ------------------------------------------------------------------ scenes
def scene(tt):
    sh, st = shot_at(tt); A, FX = [], []; lid, who = speaker(tt); cam = (W / 2, H / 2, 1.0)
    if sh.startswith('bed'):
        Lb = LAY['bed']
        if sh == 'bed2' and tt >= e_('l30') + .3:
            A += [act('ch_sleep', Lb['chs']), act('mu_sleep', Lb['mus']), act('a_smile', Lb['am'], 'a')]
            FX.append(('night', ease((tt - e_('l30') - .3) / 1.2))); FX.append(('goodnight', tt - e_('l30') - .3))
        else:
            ch, mu, am = 'ch_talk', 'mu_up', 'a_smile'
            if sh == 'bedq': mu = 'mu_shock'; ch = 'ch_talk' if who == 'c' else 'ch_think'
            if who == 'a': am = 'a_teach' if lid == 'l27' else 'a_tell'
            amp = Lb['am'] if am != 'a_teach' else Lb['am'][:3] + (Lb['amflip_teach'],)
            A += [act(ch, Lb['ch'], 'c'), act(mu, Lb['mu'], 'm'), act(am, amp, 'a')]
        if sh == 'bedq' and tt >= s_('think'): FX.append(('think', tt - s_('think')))
        if sh == 'bed2' and s_('l27') + .3 <= tt < e_('l30') + .3: FX.append(('moral', tt))
        return 'bed', A, FX, (W / 2, H / 2, 1.04)
    if sh in ('title', 'field'):
        Lf = LAY['field']
        if sh == 'title':
            u = (tt - st) / (e_('title') - st); x = lerp(-250, W + 250, u); y = Lf['sky'][1] + 60 * math.sin(tt * 4)
            A.append(act('k_fly', (x, y + 150, 230 if O == 'L' else 250, 0))); FX.append(('title', tt - st)); FX.append(('heat', tt))
            return 'field', A, FX, (W / 2, H / 2, 1.0)
        FX.append(('heat', tt))
        if tt < s_('l5'): return 'field', A, FX, (W / 2, H / 2, 1.0)
        if tt < s_('l7'):
            A.append(act('k_tired', Lf['tired'], 'k')); FX.append(('sweat', tt))
            return 'field', A, FX, (Lf['tired'][0], Lf['tired'][1] - Lf['tired'][2] * .6, 1.18)
        u = (tt - s_('l7')) / (e_('fly') - s_('l7')); x = lerp(-120, W + 200, u); y = Lf['sky'][1] + 80 * math.sin(tt * 3)
        A.append(act('k_fly', (x, y + 180, 220 if O == 'L' else 250, 0), 'k'))
        return 'field', A, FX, (W / 2, H / 2, 1.0)
    G = LAY['garden']; potn = 'pot'
    A.append(act('pebbles', G['peb']))
    if sh == 'garden1':
        wob = 0
        if s_('l13') + .3 <= tt < e_('l13'): wob = 4 * math.sin(tt * 18)
        A.append(act(potn, G['pot'], rot=wob))
        if tt < s_('l9'):
            u = ease((tt - st) / 2.4); A.append(act('k_fly', (lerp(-200, G['crow'][0], u), lerp(G['crow'][1] - 350, G['crow'][1], u), G['crow'][2], 0), 'k'))
        elif tt < s_('l10'): A.append(act('k_happy', G['crow'][:2] + (G['crow'][2] * popf(tt, s_('l9'), .3, .2), 0), 'k'))
        elif tt < s_('l13') or tt >= e_('l13'):
            rx, ry = G['rim']; A.append(act('k_drink', (rx, ry + 30, G['crow'][2], 0), 'k'))
            if s_('l10') + 1 <= tt < s_('l11'): FX.append(('potview', tt - s_('l10') - 1))
        else: A.append(act('k_tired', (G['pot'][0] - 170, G['crow'][1], G['crow'][2], 0), 'k'))
        if tt >= s_('l11'):
            A.append(act('u_laugh', G['sq'][:2] + (G['sq'][2] * popf(tt, s_('l11'), .3, .25), 0), 'u'))
        cam = (G['cam_sq'][0], G['cam_sq'][1], 1.15) if who == 'u' else (G['cam_pot'][0], G['cam_pot'][1], 1.12) if tt >= s_('l9') else (W / 2, H / 2, 1.0)
        return 'garden', A, FX, cam
    # garden2 + party
    full = tt >= s_('l22') + 1.5
    A.append(act('pot_full' if full else potn, G['pot'] if not full else (G['pot'][0], G['pot'][1], G['pot'][2] * 1.0, 0)))
    if sh == 'garden2':
        if tt < s_('l18'):
            A.append(act('k_think', G['crow'], 'k'))
            if tt >= s_('l17'): FX.append(('glint', tt))
        elif tt < DROPS[0] - 1.6: A.append(act('k_happy', G['crow'][:2] + (G['crow'][2] * popf(tt, s_('l18'), .3, .2), 0), 'k'))
        elif tt < s_('l22'):
            a = crow_pebbles(tt, G)
            if tt >= e_('c5') + .4: rx, ry = G['rim']; a = act('k_happy', (rx - 40, ry + 30, G['crow'][2], 0), 'k')
            A.append(a)
        else:
            rx, ry = G['rim']; A.append(act('k_drink', (rx, ry + 30, G['crow'][2], 0), 'k'))
        if s_('idea') <= tt < e_('idea') + .2: FX.append(('bulb', tt - s_('idea')))
        for n, d in enumerate(DROPS):
            if d <= tt < d + 1.0: FX.append(('count', n, tt - d)); FX.append(('plop', tt - d))
        if DROPS[0] - .3 <= tt < s_('l22') + 1.2: FX.append(('potview', tt - DROPS[0] + .3))
        sp = 'u_laugh' if tt < s_('c1') else 'u_wow'
        A.append(act(sp, G['sq'], 'u'))
        if tt >= s_('drink'): FX.append(('drops', tt - s_('drink')))
        cam = (G['cam_sq'][0], G['cam_sq'][1], 1.15) if who == 'u' else (G['cam_pot'][0], G['cam_pot'][1], 1.1) if tt < s_('l19') or tt >= s_('l22') else (W / 2, H / 2, 1.0)
        return 'garden', A, FX, cam
    b = lambda k: 26 * abs(math.sin(tt * 6 + k))
    rx, ry = G['rim']
    A.append(act('k_happy', (rx - 40, ry + 30 - b(0), G['crow'][2], 0), 'k'))
    A.append(act('u_clap', (G['sq'][0], G['sq'][1] - b(1.5)) + G['sq'][2:], 'u'))
    FX.append(('confetti', tt - st))
    return 'garden', A, FX, (W / 2, H / 2, 1.02)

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
    crow = next((a for a in A if a.get('who') == 'k'), None); G = LAY.get('garden')
    for fx in FX:
        k = fx[0]
        if k == 'heat':
            for j in range(5):
                y = H * (.55 + .07 * j); ph = tt * 1.5 + j
                pts = [(x, y + 6 * math.sin(x / 60 + ph)) for x in range(0, W + 40, 40)]
                d.line(pts, fill=(255, 255, 255, 40), width=3)
        if k == 'sweat' and crow:
            for j in range(2):
                v = (tt * .9 + j * .5) % 1; x = crow['x'] + crow['h'] * (.25 + .1 * j); y = crow['y'] - crow['h'] * .95 + 80 * v
                d.ellipse((x - 9, y - 14, x + 9, y + 10), fill=(140, 200, 255, int(230 * (1 - v))), outline=(60, 110, 170, int(230 * (1 - v))), width=2)
        if k == 'bulb' and crow:
            a = min(1, fx[1] / .25) * min(1, (e_('idea') + .2 - tt) / .3); bx, by = crow['x'] + 20, crow['y'] - crow['h'] - 110 - 8 * math.sin(tt * 3)
            glow(d, bx, by, 130, (255, 230, 120), int(150 * a))
            for i in range(10):
                ang = math.radians(i * 36 + tt * 40); d.line((bx + math.cos(ang) * 70, by + math.sin(ang) * 70, bx + math.cos(ang) * 100, by + math.sin(ang) * 100), fill=(255, 200, 40, int(255 * a)), width=7)
            d.ellipse((bx - 46, by - 54, bx + 46, by + 38), fill=(255, 221, 64, int(255 * a)), outline=(110, 70, 20, int(255 * a)), width=6)
            d.rounded_rectangle((bx - 23, by + 32, bx + 23, by + 64), 8, fill=(150, 150, 165, int(255 * a)), outline=(80, 80, 90, int(255 * a)), width=5)
        if k == 'glint':
            px, py = G['peb'][0], G['peb'][1] - G['peb'][2] * .6
            for i in range(4):
                ph = (tt * 1.2 + i / 4) % 1; star(d, px + 90 * math.cos(i * 1.9), py + 50 * math.sin(i * 2.3), 18 * math.sin(ph * math.pi), (255, 255, 255, 230))
        if k == 'plop':
            u = fx[1]; px, py = G['pot'][0], G['pot'][1] - G['pot'][2] * .97
            for j in range(6):
                ang = math.radians(-160 + j * 28); r = 10
                x = px + math.cos(ang) * 160 * u; y = py + math.sin(ang) * 160 * u + 400 * u * u
                d.ellipse((x - r, y - r * 1.3, x + r, y + r * 1.3), fill=(120, 190, 240, int(255 * max(0, 1 - u / .7))))
        if k == 'drops':
            u = fx[1]; px, py = G['pot'][0], G['pot'][1] - G['pot'][2]
            for j in range(5):
                v = (u * .8 + j / 5) % 1; x = px - 140 + 70 * j; y = py - 60 - 120 * math.sin(v * math.pi)
                d.ellipse((x - 10, y - 14, x + 10, y + 10), fill=(140, 210, 255, int(220 * math.sin(v * math.pi))))
        if k == 'confetti':
            rr = np.random.default_rng(1)
            for j in range(60):
                x = (rr.uniform(0, W) + 40 * math.sin(tt * 2 + j)) % W; y = (rr.uniform(-H, 0) + fx[1] * (300 + 200 * rr.uniform())) % (H + 100) - 50
                col = [(240, 80, 90), (255, 200, 40), (80, 180, 240), (120, 210, 100), (200, 120, 230)][j % 5]
                d.rectangle((x, y, x + 14, y + 22), fill=col + (230,))
        if k == 'night':
            ov.alpha_composite(Image.new('RGBA', (W, H), (15, 20, 60, int(120 * fx[1]))))
    img.alpha_composite(ov)

def draw_ui(out, FX, tt, lid, who):
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov); top = LAY['cap'] == 'top'
    for fx in FX:
        k = fx[0]
        if k == 'title':
            u = fx[1]; a = min(1, u / .4) * min(1, (e_('title') - s_('title') - u) / .3); sc = 1 + .15 * max(0, 1 - u / .35)
            cy = 300 if O == 'L' else 560; bw, bh = (1100 if O == 'L' else 980) * sc, 360 * sc
            card(d, (W / 2 - bw / 2, cy - bh / 2, W / 2 + bw / 2, cy + bh / 2), a, (255, 248, 225), 40)
            d.text((W / 2, cy - 80), 'దాహం వేసిన కాకి', font=F_TE, fill=(150, 60, 20, int(255 * a)), anchor='mm')
            d.text((W / 2, cy + 60), 'The Thirsty Crow', font=F_MID, fill=(40, 90, 150, int(255 * a)), anchor='mm')
            d.text((W / 2, cy + 135), 'Chunnu Munnu Kathalu · Story 3', font=F_NAME, fill=(80, 60, 50, int(255 * a)), anchor='mm')
        if k == 'potview':                                      # circle: looking down into the pot
            u = fx[1]; a = min(1, u / .3); cx, cy, R = LAY['view']; lv = level(tt)
            dd = Image.new('RGBA', (2 * R, 2 * R), (0, 0, 0, 0)); g = ImageDraw.Draw(dd)
            g.ellipse((0, 0, 2 * R - 1, 2 * R - 1), fill=(160, 75, 45, 255)); g.ellipse((26, 26, 2 * R - 27, 2 * R - 27), fill=(70, 35, 25, 255))
            r = int((R - 40) * (.25 + .75 * lv))                 # the higher the water, the wider and brighter its circle
            col = (int(40 + 60 * lv), int(90 + 80 * lv), int(140 + 90 * lv))
            g.ellipse((R - r, R - r, R + r, R + r), fill=col + (255,))
            for j in range(3):
                rr = r * (.3 + ((u * .4 + j / 3) % 1) * .7); g.ellipse((R - rr, R - rr * .6, R + rr, R + rr * .6), outline=(220, 240, 255, 90), width=3)
            for j in range(sum(1 for dr in DROPS if tt >= dr)):    # pebbles sitting under the water
                ang = j * 2.2; pr = r * .45; g.ellipse((R + pr * math.cos(ang) - 16, R + pr * math.sin(ang) - 11, R + pr * math.cos(ang) + 16, R + pr * math.sin(ang) + 11), fill=(110, 110, 110, 170))
            m = Image.new('L', dd.size, 0); ImageDraw.Draw(m).ellipse((0, 0, 2 * R - 1, 2 * R - 1), fill=int(255 * a))
            dd.putalpha(Image.fromarray(np.minimum(np.asarray(dd.getchannel('A')), np.asarray(m))))
            d.ellipse((cx - R - 8, cy - R - 8, cx + R + 8, cy + R + 8), fill=(255, 255, 255, int(255 * a)), outline=(70, 50, 40, int(255 * a)), width=6)
            ov.alpha_composite(dd, (int(cx - R), int(cy - R)))
            bw = 200; d.rounded_rectangle((cx - bw / 2, cy + R - 10, cx + bw / 2, cy + R + 40), 20, fill=(255, 255, 255, int(235 * a)), outline=(70, 50, 40, int(255 * a)), width=3)
            d.text((cx, cy + R + 15), 'Inside the pot', font=F_B(26), fill=(70, 50, 40, int(255 * a)), anchor='mm')
        if k == 'count':
            n, v = fx[1], fx[2]; a = max(0, 1 - max(0, v - .6) / .4); sc = 1 + .4 * max(0, 1 - v / .2)
            cx, cy = (W / 2, 190) if O == 'L' else (W / 2, 600)
            d.text((cx, cy), f'{n + 1}', font=F_B(int(150 * sc)), fill=(255, 220, 60, int(255 * a)), anchor='mm', stroke_width=9, stroke_fill=(90, 50, 10, int(255 * a)))
            d.text((cx, cy + 115), NUM[n], font=F_MID, fill=(255, 255, 255, int(255 * a)), anchor='mm', stroke_width=6, stroke_fill=(90, 50, 10, int(255 * a)))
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
            rows = [("Don't give up!", s_('l27') + .3), ('Think, and find a way.', s_('l27') + 2.8)]
            for j, (txt, t0) in enumerate(rows):
                if tt < t0: continue
                a = min(1, (tt - t0) / .3); y = (70 if O == 'L' else 560) + j * 120; bw = d.textlength(txt, font=F_MID) + 140
                card(d, (W / 2 - bw / 2, y, W / 2 + bw / 2, y + 100), a, (230, 250, 215)); star(d, W / 2 - bw / 2 + 60, y + 50, 26, (255, 190, 30, int(255 * a)))
                d.text((W / 2 + 25, y + 50), txt, font=F_MID, fill=(40, 90, 40, int(255 * a)), anchor='mm')
        if k == 'goodnight':
            a = min(1, fx[1] / .5); y0 = 160 if O == 'L' else 600; card(d, (W / 2 - 350, y0, W / 2 + 350, y0 + 170), a, (40, 50, 110))
            d.text((W / 2, y0 + 85), 'Good night!', font=F_BIG, fill=(255, 235, 160, int(255 * a)), anchor='mm')
    if lid and not lid.startswith('c'):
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
    vw, vh = W / s, H / s; x0, y0 = max(0, min(W - vw, cx - vw / 2)), max(0, min(H - vh, cy - vh / 2))
    out = img.crop((int(x0), int(y0), int(x0 + vw), int(y0 + vh))).resize((W, H), Image.BICUBIC)
    draw_ui(out, FX, tt, lid, who)
    for st in [x[1] for x in SHOTS[1:]]:
        dd = abs(tt - st)
        if dd < .12: out = Image.blend(out, Image.new('RGBA', (W, H), (255, 250, 235, 255)), .55 * (1 - dd / .12))
    fade = min(1, tt / .5, (TOTAL - tt) / 1.2)
    if fade < 1: out = Image.blend(Image.new('RGBA', (W, H), (0, 0, 0, 255)), out, max(0, fade))
    return out.convert('RGB')

NAMEOUT = f'daham-kaaki-{"16x9" if O == "L" else "9x16"}'
def render_part(args):
    k, parts = args; N = int(TOTAL * FPS); a, b = N * k // parts, N * (k + 1) // parts
    cam_path(); os.makedirs(f'parts{O}', exist_ok=True); out = f'parts{O}/p{k:02d}.mp4'
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    for i in range(a, b): p.stdin.write(frame(i).tobytes())
    p.stdin.close(); p.wait(); return out
def assemble(n):
    open(f'parts{O}/list.txt', 'w').write(''.join(f"file 'p{k:02d}.mp4'\n" for k in range(n)))
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', f'parts{O}/list.txt', '-i', 'mix.wav',
                    '-c:v', 'libx264', '-crf', '24', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-af', 'loudnorm=I=-14:TP=-1.5',
                    '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', NAMEOUT + '.mp4'], check=True)
    print('done', NAMEOUT)

if __name__ == '__main__':
    cmd = sys.argv[2]
    if cmd == 'audio': audio()
    elif cmd == 'cues': print({k: [round(a, 1), round(b, 1)] for k, (a, b) in C.items()}, round(TOTAL, 1))
    elif cmd == 'still':
        os.makedirs('stills', exist_ok=True)
        for v in sys.argv[3:]:
            tt = float(v) if v[0].isdigit() else s_(v) + .6
            frame(int(tt * FPS)).save(f'stills/{O}_{v}.jpg', quality=85)
    elif cmd == 'part': print(render_part((int(sys.argv[3]), int(sys.argv[4]))))
    elif cmd == 'assemble': assemble(int(sys.argv[3]))
    elif cmd == 'render':
        from multiprocessing import Pool
        n = int(sys.argv[3]) if len(sys.argv) > 3 else 4; parts = 8
        with Pool(n) as pool: pool.map(render_part, [(k, parts) for k in range(parts)])
        assemble(parts)

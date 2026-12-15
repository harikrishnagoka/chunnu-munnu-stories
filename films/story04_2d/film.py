"""Chunnu Munnu Kathalu #4 — The Lion and the Mouse, flat 2D, wide (L) and tall (P) layouts.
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

SHOTS = [('bed1', 0), ('title', s_('title')), ('clear', e_('title')), ('path1', s_('l15')), ('bedq', s_('l18')),
         ('path2', e_('think')), ('party', s_('l24')), ('bed2', s_('l26'))]
def shot_at(tt):
    cur = SHOTS[0]
    for sh in SHOTS:
        if tt >= sh[1]: cur = sh
    return cur
BITES = [e_(f'c{n}') - .45 for n in range(1, 6)]              # a rope snaps at each count
FALL = s_('fall') + .5                                   # net lands on the lion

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
    sec = [(0, s_('title'), 'lull'), (s_('title'), s_('wake'), 'lilt'), (s_('wake'), s_('l14'), 'tense'), (s_('l14'), s_('fall'), 'lilt'),
           (s_('fall'), s_('l18'), 'tense'), (s_('l18'), e_('think'), 'none'), (e_('think'), s_('c1'), 'lilt'), (s_('c1'), e_('c5'), 'none'),
           (e_('c5'), e_('party'), 'theme'), (e_('party'), TOTAL, 'lull')]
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
    for k in range(int((s_('l7') - s_('snore')) / 1.6)):                                   # snores
        a0 = s_('snore') + k * 1.6; sweep(a0, 70, 110, .7, .12); noise(a0, .7, .05, .05, 2)
    for k in range(8): note(s_('title') + .3 + k * .17, 1700 + 200 * (k % 2), .06, .05, 'sine')  # tiny pitter-patter
    for k in range(5): note(s_('l8') + .3 + k * .14, hz(84 - k * 2), .2, .05, 'sine')    # slide down the mane
    noise(s_('wake') + .2, 1.2, .22, .015, 2.2); sweep(s_('wake') + .2, 90, 60, 1.2, .15)  # ROAR
    noise(s_('l9') + .1, .8, .12, .015, 3)
    sweep(s_('l13') - .1, 300, 600, .3, .05)
    for k in range(10): note(s_('l14') + .2 + k * .12, 1800 + 150 * (k % 2), .05, .04, 'sine')
    sweep(FALL - .5, 1400, 300, .5, .08); noise(FALL, .5, .2, .1, 7)                        # whoosh + thud
    noise(s_('l17') + .1, 1.0, .15, .015, 2.5); sweep(s_('l17') + .1, 85, 60, 1.0, .1)
    for k in range(int((e_('think') - s_('think')) * 2)): noise(s_('think') + k * .5, .05, .25, .9, 60)
    for k in range(10): note(s_('l20') + k * .12, 1800 + 150 * (k % 2), .05, .04, 'sine')
    for b_ in BITES:
        for k in range(3): noise(b_ - .35 + k * .1, .06, .2, .8, 40)                          # crunch
        sweep(b_, 1200, 500, .12, .14); noise(b_, .15, .18, .5, 25)                          # snap
    noise(s_('l23'), .6, .25, .1, 6); sweep(s_('free'), 300, 900, .5, .08)
    for k in range(10): note(s_('party') + k * .18, hz(72 + [0, 4, 7, 12][k % 4]), .4, .05, 'sine')
    fade = np.minimum(1, np.minimum(tt / .5, (TOTAL - tt) / 1.5)); out *= fade
    with wave.open('mix.wav', 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(out, -1, 1) * 32767).astype(np.int16).tobytes())
    print('audio', round(TOTAL, 2))

# ------------------------------------------------------------------ art
BGF = {'bed': FAM + 'bg_bed.png' if O == 'L' else 'art/bgP_bed.png', 'clear': f'art/bg{O}_clear.png', 'path': f'art/bg{O}_path.png'}
BGS = {}
def bg(name):
    if name not in BGS:
        b = Image.open(BGF[name]).convert('RGBA'); s = max(W / b.width, H / b.height) * 1.04
        BGS[name] = b.resize((int(b.width * s), int(b.height * s)), Image.LANCZOS)
    return BGS[name]
NAMES = {'l_sleep': 'll0', 'l_roar': 'll1', 'l_laugh': 'll2', 'l_scared': 'll3', 'l_happy': 'll4', 'l_jump': 'll5',
         'e_run': 'mm0', 'e_plead': 'mm1', 'e_wave': 'mm2', 'e_bite': 'mm3', 'e_cheer': 'mm4', 'net': 'mm5'}
FAMN = {'a_tell': 'ff0', 'a_smile': 'ff1', 'a_teach': 'ff2', 'ch_talk': 'ff3', 'ch_think': 'ff4', 'ch_sleep': 'ff5',
        'mu_up': 'ff6', 'mu_shock': 'ff7', 'mu_sleep': 'ff8'}
@lru_cache(None)
def raw(name):
    if name in FAMN: return Image.open(FAM + FAMN[name] + '.png').convert('RGBA')
    return Image.open(f'art/{NAMES.get(name, name)}.png').convert('RGBA')
@lru_cache(512)
def spr(name, h, flip=False, wfac=1.0):
    im = raw(name); f = h / im.height; im = im.resize((max(1, int(im.width * f * wfac)), max(1, int(h))), Image.LANCZOS)
    return im.transpose(Image.FLIP_LEFT_RIGHT) if flip else im
BOLD = next(f for f in ('C:/Windows/Fonts/segoeuib.ttf', '/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf') if os.path.exists(f))
F_B = lambda n: ImageFont.truetype(BOLD, n)
F_TE = ImageFont.truetype('../story01/fonts/Mallanna-Regular.ttf', 110 if O == 'L' else 96, layout_engine=ImageFont.Layout.RAQM)
F_CAP, F_NAME, F_BIG, F_MID = (F_B(48), F_B(30), F_B(84), F_B(54)) if O == 'L' else (F_B(54), F_B(32), F_B(76), F_B(48))
NAME = {'a': ('Ammamma', (190, 70, 140)), 'l': ('Simha Raju', (200, 120, 20)), 'e': ('Chinchu', (90, 100, 120)),
        'c': ('Chunnu', (215, 150, 0)), 'm': ('Munnu', (40, 100, 200))}
NUM = ['One', 'Two', 'Three', 'Four', 'Five']

# ------------------------------------------------------------------ layouts: (x, bottom y, height, flip)
LAY = {
 'L': {'bed': dict(ch=(420, 790, 330, 0), mu=(720, 795, 300, 0), am=(1690, 930, 430, 1), chs=(400, 740, 150, 1), mus=(760, 745, 135, 1), amflip_teach=0),
       'clear': dict(lion=(1000, 930, 300, 0), lionup=(980, 950, 420, 0), mouse=(1420, 960, 210, 0), ground=950, cam_l=(1000, 700), cam_m=(1300, 760)),
       'path': dict(lion=(940, 960, 400, 0), netc=(940, 990, 470), branch=260, mouse=(560, 980, 210, 0), cam=(900, 700)),
       'cap': 'bottom'},
 'P': {'bed': dict(ch=(560, 1430, 330, 1), mu=(830, 1440, 300, 1), am=(230, 1760, 520, 0), chs=(560, 1380, 160, 1), mus=(820, 1420, 145, 1), amflip_teach=1),
       'clear': dict(lion=(560, 1650, 340, 0), lionup=(500, 1690, 470, 0), mouse=(880, 1700, 200, 0), ground=1690, cam_l=(560, 1450), cam_m=(760, 1500)),
       'path': dict(lion=(600, 1700, 460, 0), netc=(600, 1730, 540), branch=640, mouse=(200, 1730, 200, 0), cam=(540, 1450)),
       'cap': 'top'},
}[O]

def ease(x): x = min(1, max(0, x)); return x * x * (3 - 2 * x)
def lerp(a, b, x): return a + (b - a) * x
def act(name, pos, who=None, **kw):
    x, y, h, fl = pos; return dict(spr=name, x=x, y=y, h=h, flip=bool(fl), who=who, **kw)
def popf(tt, t0, d=.3, k=.22):
    u = tt - t0; return 1 + k * math.sin(min(1, max(0, u) / d) * math.pi) * (0 <= u < d)
def hop(tt, sp=9, amp=12): return amp * abs(math.sin(tt * sp))

def net_act(tt, G, hold=None):
    """The rope net: drops from the branch, sits over the lion, jiggles at each bite, falls away when it snaps."""
    x, yb, h = G['netc']
    if tt < FALL - .5: return None
    if tt < FALL:
        u = ease((tt - FALL + .5) / .5); return act('net', (x, lerp(G['branch'] + 100, yb, u), h, 0), wfac=1.35)
    jig = sum(6 * math.sin((tt - b) * 40) * max(0, 1 - (tt - b) / .4) for b in BITES if tt >= b)
    rot = jig * .4
    if tt >= s_('l23'):
        u = (tt - s_('l23')) / 1.0
        if u >= 1: return None
        return act('net', (x - 200 * u, yb + 300 * u * u, h, 0), wfac=1.35, rot=-25 * u, alpha=1 - u)
    return act('net', (x + jig, yb, h, 0), wfac=1.35, rot=rot)

# ------------------------------------------------------------------ scenes
def scene(tt):
    sh, st = shot_at(tt); A, FX = [], []; lid, who = speaker(tt); cam = (W / 2, H / 2, 1.0)
    if sh.startswith('bed'):
        Lb = LAY['bed']
        if sh == 'bed2' and tt >= e_('l31') + .3:
            A += [act('ch_sleep', Lb['chs']), act('mu_sleep', Lb['mus']), act('a_smile', Lb['am'], 'a')]
            FX.append(('night', ease((tt - e_('l31') - .3) / 1.2))); FX.append(('goodnight', tt - e_('l31') - .3))
        else:
            ch, mu, am = 'ch_talk', 'mu_up', 'a_smile'
            if sh == 'bedq': mu = 'mu_shock'; ch = 'ch_talk' if who == 'c' else 'ch_think'
            if who == 'a': am = 'a_teach' if lid == 'l28' else 'a_tell'
            amp = Lb['am'] if am != 'a_teach' else Lb['am'][:3] + (Lb['amflip_teach'],)
            A += [act(ch, Lb['ch'], 'c'), act(mu, Lb['mu'], 'm'), act(am, amp, 'a')]
        if sh == 'bedq' and tt >= s_('think'): FX.append(('think', tt - s_('think')))
        if sh == 'bed2' and s_('l28') + .3 <= tt < e_('l31') + .3: FX.append(('moral', tt))
        return 'bed', A, FX, (W / 2, H / 2, 1.04)
    if sh in ('title', 'clear'):
        G = LAY['clear']; lx, ly, lh, _ = G['lion']; mh = G['mouse'][2]
        if sh == 'title':
            u = (tt - st) / (e_('title') - st); x = lerp(-150, W + 150, u)
            A.append(act('e_run', (x, G['ground'] - hop(tt), mh, 0))); FX.append(('title', tt - st))
            return 'clear', A, FX, (W / 2, H / 2, 1.0)
        if tt < s_('wake') + .2:                                           # lion asleep
            A.append(act('l_sleep', G['lion'], 'l'))
            if tt >= s_('snore'): FX.append(('zzz', tt))
            lw = raw('l_sleep').width * lh / raw('l_sleep').height
            if s_('l6') <= tt < s_('l7'):
                u = ease((tt - s_('l6')) / 2.2); A.append(act('e_run', (lerp(W + 100, G['mouse'][0], u), G['ground'] - hop(tt), mh, 1), 'e'))
            elif tt >= s_('l7'):
                # on the back (left/middle of the sleeping lion), then a slide down the mane to the front
                bx, by = lx - lw * .18, ly - lh * .62
                if tt < s_('l8') + .5:
                    u = ease((tt - s_('l7')) / 1.4); x = lerp(G['mouse'][0], bx, u); y = lerp(G['ground'], by, u) - 60 * math.sin(u * math.pi)
                    A.append(act('e_run' if u < 1 else 'e_cheer', (x, y - (hop(tt, 7, 8) if u >= 1 else 0), mh * .8, 1 if u < 1 else 0), 'e'))
                else:
                    u = ease((tt - s_('l8') - .5) / 2.5); x = lerp(bx, lx + lw * .45, u); y = lerp(by, G['ground'] - 10, u) - 40 * math.sin(u * math.pi)
                    A.append(act('e_cheer', (x, y, mh * .8, 0), 'e', rot=-20 * math.sin(u * math.pi)))
            cam = (G['cam_l'][0], G['cam_l'][1], 1.15) if tt >= s_('l7') else (W / 2, H / 2, 1.0)
            return 'clear', A, FX, cam
        # awake
        ux, uy, uh, _ = G['lionup']; mx = ux + raw('l_roar').width * uh / raw('l_roar').height * .55
        if tt < s_('l13'):
            shake = 8 * math.sin(tt * 50) * max(0, 1 - (tt - s_('wake') - .2) / 1.2) if tt < s_('l9') else 0
            A.append(act('l_roar', (ux + shake, uy, uh * popf(tt, s_('wake') + .2, .3, .1), 0), 'l'))
            if tt < s_('l10'): A.append(act('e_cheer', (mx, G['ground'] - 10, mh * .8, 0), 'e'))
            else: A.append(act('e_plead', (mx, G['ground'], mh * .85, 0), 'e'))
            if s_('wake') + .2 <= tt < e_('l9'): FX.append(('roar', tt - s_('wake') - .2, ux + uh * .35, uy - uh * .75))
            if s_('l10') <= tt < s_('l13'): FX.append(('tears', tt, mx, G['ground'] - mh * .85))
            cam = (G['cam_m'][0], G['cam_m'][1], 1.25) if who == 'e' else (G['cam_l'][0], G['cam_l'][1], 1.12)
            return 'clear', A, FX, cam
        if tt < s_('l14') + .4:
            A.append(act('l_laugh', (ux, uy, uh * .95, 0), 'l')); A.append(act('e_plead', (mx + 40, G['ground'], mh * .85, 0), 'e'))
            return 'clear', A, FX, (G['cam_l'][0], G['cam_l'][1], 1.1)
        A.append(act('l_laugh', (ux, uy, uh * .95, 0), 'l'))
        u = ease((tt - s_('l14') - .4) / 2.2); A.append(act('e_run', (lerp(mx + 40, W + 150, u), G['ground'] - hop(tt), mh, 0), 'e'))
        return 'clear', A, FX, (W / 2, H / 2, 1.0)
    G = LAY['path']; lx, ly, lh, _ = G['lion']; mh = G['mouse'][2]
    if sh == 'path1':
        if tt < FALL:                                                       # strolling in, then the net drops
            u = ease((tt - st) / max(.1, (FALL - .6 - st)))
            A.append(act('l_happy', (lerp(-200, lx, u), ly - hop(tt, 5, 10) * (u < 1), lh * .95, 0), 'l'))
        else:
            sh_ = 6 * math.sin(tt * 30) if s_('l17') <= tt < e_('l17') else 0
            A.append(act('l_scared', (lx + sh_, ly, lh * popf(tt, FALL, .25, .08), 0), 'l'))
            if s_('l17') <= tt < e_('l17'): FX.append(('roar', tt - s_('l17'), lx + lh * .3, ly - lh * .8))
        n = net_act(tt, G)
        if n: A.append(n)
        if FALL <= tt < FALL + .6: FX.append(('dust', tt - FALL, lx, ly))
        return 'path', A, FX, (G['cam'][0], G['cam'][1], 1.1 if tt >= FALL else 1.0)
    if sh == 'path2':
        A.append(act('l_scared' if tt < s_('l23') else 'l_jump', (lx, ly, lh, 0), 'l') if tt < s_('l23') else
                 act('l_jump', (lx + 60, ly - 260 * math.sin(min(1, (tt - s_('l23')) / 1.4) * math.pi), lh * .95, 0), 'l'))
        n = net_act(tt, G)
        if n: A.append(n)
        bx = lx - lh * .55; mx_, my = G['mouse'][0], G['mouse'][1]
        if tt < s_('l21'):
            u = ease((tt - s_('l20') - .5) / 2.0); A.append(act('e_run', (lerp(-150, mx_, u), my - hop(tt), mh, 0), 'e'))
        elif tt < s_('l22') + .5: A.append(act('e_wave', (mx_, my, mh * popf(tt, s_('l21'), .3, .2), 0), 'e'))
        elif tt < s_('l23'):
            u = ease((tt - s_('l22') - .5) / .8); x = lerp(mx_, bx, u)
            gn = 4 * math.sin(tt * 30) if tt >= BITES[0] - .4 else 0
            A.append(act('e_bite' if u >= 1 else 'e_run', (x + gn, my, mh, 0), 'e'))
            for k, b_ in enumerate(BITES):
                if b_ <= tt < b_ + 1.0: FX.append(('count', k, tt - b_)); FX.append(('snap', tt - b_, bx + 40, my - mh * .6))
        else: A.append(act('e_cheer', (bx, my - hop(tt, 8, 30), mh, 0), 'e'))
        cam = (bx + 120, my - 160, 1.35) if (s_('l22') + 1 <= tt < s_('l23')) else (G['cam'][0], G['cam'][1], 1.05)
        return 'path', A, FX, cam
    # party: lion and mouse friends in the clearing
    G = LAY['clear']; ux, uy, uh, _ = G['lionup']; mh = G['mouse'][2]
    b = lambda k: 22 * abs(math.sin(tt * 6 + k)) if tt >= s_('party') else 0
    A.append(act('l_happy', (ux, uy - b(0), uh, 0), 'l'))
    A.append(act('e_cheer' if tt >= s_('l25') else 'e_wave', (ux + (380 if O == 'L' else 330), G['ground'] - b(1.5), mh * 1.1, 0), 'e'))
    if tt >= s_('l24') + .5: FX.append(('hearts', tt - s_('l24')))
    if tt >= s_('party'): FX.append(('confetti', tt - s_('party')))
    return 'clear', A, FX, (W / 2, H / 2 + (120 if O == 'L' else 250), 1.08)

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
def star(d, x, y, r, col):
    d.polygon([(x, y - r), (x + r * .3, y - r * .3), (x + r, y), (x + r * .3, y + r * .3), (x, y + r), (x - r * .3, y + r * .3), (x - r, y), (x - r * .3, y - r * .3)], fill=col)
def glow(d, cx, cy, r, col, a):
    for i in range(10, 0, -1): rr = r * i / 10; d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), fill=col + (int(a * (11 - i) / 10),))
def card(d, box, a=1, fill=(255, 252, 240), r=30):
    x0, y0, x1, y1 = box
    d.rounded_rectangle((x0 + 6, y0 + 8, x1 + 6, y1 + 8), r, fill=(0, 0, 0, int(70 * a)))
    d.rounded_rectangle(box, r, fill=fill + (int(240 * a),), outline=(70, 50, 40, int(255 * a)), width=5)

def paste_actor(img, a, tt, lid, who):
    im = spr(a['spr'], int(a['h']), a.get('flip', False), a.get('wfac', 1.0)); sq = 1.0
    if a.get('who') and a['who'] == who and lid: sq = 1 + min(.05, env(lid, tt) * .45) * abs(math.sin(tt * 17))
    if sq != 1: im = im.resize((im.width, int(im.height * sq)), Image.BICUBIC)
    if a.get('rot'): im = im.rotate(a['rot'], resample=Image.BICUBIC, expand=True)
    if a.get('alpha', 1) < 1:
        im = im.copy(); im.putalpha(im.getchannel('A').point(lambda v: int(v * max(0, a['alpha']))))
    img.alpha_composite(im, (int(a['x'] - im.width / 2), int(a['y'] - im.height)))

def draw_world_fx(img, FX, A, tt):
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    lion = next((a for a in A if a.get('who') == 'l'), None)
    for fx in FX:
        k = fx[0]
        if k == 'zzz' and lion:
            for j in range(3):
                v = (tt * .45 + j / 3) % 1; x = lion['x'] + lion['h'] * (.55 + .5 * v); y = lion['y'] - lion['h'] * (1.0 + .9 * v)
                d.text((x, y), 'Z', font=F_B(int(40 + 40 * v)), fill=(255, 255, 255, int(255 * math.sin(v * math.pi))), anchor='mm',
                       stroke_width=4, stroke_fill=(60, 60, 120, int(255 * math.sin(v * math.pi))))
        if k == 'roar':
            u, x, y = fx[1], fx[2], fx[3]
            for j in range(3):
                v = (u * 1.6 + j / 3) % 1; r = 60 + 220 * v
                d.arc((x - r * .4, y - r, x + r * 1.2, y + r), -50, 50, fill=(255, 255, 255, int(230 * (1 - v))), width=10)
        if k == 'tears':
            x, y = fx[2], fx[3]
            for j in range(2):
                v = (tt * 1.4 + j * .5) % 1; xx = x + (-30 if j else 30) - (40 * v if j else -40 * v); yy = y + 20 + 60 * v - 50 * math.sin(v * math.pi)
                d.ellipse((xx - 8, yy - 12, xx + 8, yy + 8), fill=(140, 200, 255, int(230 * (1 - v))))
        if k == 'dust':
            u, x, y = fx[1], fx[2], fx[3]
            for j in range(9):
                ang = math.radians(180 + j * 22.5); r = 60 + 300 * u
                cx, cy = x + math.cos(ang) * r, y - 20 + math.sin(ang) * r * .3; rr = 30 + 40 * u
                d.ellipse((cx - rr, cy - rr * .7, cx + rr, cy + rr * .7), fill=(220, 200, 160, int(200 * (1 - u / .6))))
        if k == 'snap':
            u, x, y = fx[1], fx[2], fx[3]; a = max(0, 1 - u / .5)
            for j in range(8):
                ang = math.radians(j * 45 + 20); r0, r1 = 20 + 60 * u, 60 + 110 * u
                d.line((x + math.cos(ang) * r0, y + math.sin(ang) * r0, x + math.cos(ang) * r1, y + math.sin(ang) * r1), fill=(255, 220, 60, int(255 * a)), width=8)
            star(d, x, y, 40 * a + 5, (255, 255, 255, int(255 * a)))
        if k == 'hearts':
            for j in range(6):
                v = (fx[1] * .4 + j / 6) % 1; x = W * (.3 + .07 * j) + 30 * math.sin(tt * 2 + j); y = H * .75 - H * .5 * v; r = 24
                c = (240, 80, 120, int(230 * math.sin(v * math.pi)))
                d.ellipse((x - r, y - r, x, y), fill=c); d.ellipse((x, y - r, x + r, y), fill=c); d.polygon([(x - r, y - r / 2), (x + r, y - r / 2), (x, y + r)], fill=c)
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
            d.text((W / 2, cy - 80), 'సింహం, చిట్టి ఎలుక', font=F_TE, fill=(150, 60, 20, int(255 * a)), anchor='mm')
            d.text((W / 2, cy + 60), 'The Lion and the Mouse', font=F_MID, fill=(40, 90, 150, int(255 * a)), anchor='mm')
            d.text((W / 2, cy + 135), 'Chunnu Munnu Kathalu · Story 4', font=F_NAME, fill=(80, 60, 50, int(255 * a)), anchor='mm')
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
            rows = [('No one is too small!', s_('l28') + .3), ('Be kind, kindness comes back.', s_('l28') + 3.0)]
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

NAMEOUT = f'simham-eluka-{"16x9" if O == "L" else "9x16"}'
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

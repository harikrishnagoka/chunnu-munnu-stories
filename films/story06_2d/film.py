"""Chunnu Munnu Kathalu 30 s Short — The Honest Woodcutter. 9:16 only (L mode is a no-op for the shared workflow).
python film.py P audio | cues | still T.. | part k n | assemble n
"""
import json, math, os, subprocess, sys, wave
from functools import lru_cache
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
O = sys.argv[1] if len(sys.argv) > 1 and sys.argv[1] in ('L', 'P') else 'P'
W, H = 1080, 1920
FPS, SR = 30, 24000

S = json.load(open('voice/script.json', encoding='utf-8'))
C, LINE, VOX = {}, {}, {}
t = 0.0
for it in S:
    if it[0] == 'hold': C[it[1]] = (t, t + it[2]); t += it[2]; continue
    lid, who, te, en, pause = it; t += pause
    with wave.open(f'voice/{lid}.wav') as w: pcm = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    VOX[lid] = pcm; C[lid] = (t, t + len(pcm) / SR); LINE[lid] = (who, te, en); t += len(pcm) / SR
TOTAL = t
s_ = lambda k: C[k][0]; e_ = lambda k: C[k][1]
def env(lid, tt):
    a, b = C[lid]
    if not (a <= tt < b): return 0.0
    seg = VOX[lid][int((tt - a) * SR):int((tt - a) * SR) + 1200]
    return float(np.sqrt((seg ** 2).mean())) if len(seg) else 0.0
def speaker(tt):
    for lid in LINE:
        if C[lid][0] - .1 <= tt < C[lid][1] + .1: return lid, LINE[lid][0]
    return None, None

def audio():
    n = int(TOTAL * SR); out = np.zeros(n, np.float32); tt = np.arange(n) / SR
    for lid in VOX: i = int(s_(lid) * SR); out[i:i + len(VOX[lid])] += VOX[lid] * .95
    def put(i, seg):
        if i < n: out[i:i + len(seg)] += seg[:max(0, n - i)]
    def note(at, f, dur, amp, kind='mar'):
        k = np.arange(int(dur * SR)) / SR
        w = np.sin(2 * np.pi * f * k) + (.2 * np.sin(8 * np.pi * f * k) * np.exp(-k * 20) if kind == 'mar' else 0)
        put(int(at * SR), (w * np.exp(-k * (5 if kind == 'mar' else 4)) * amp).astype(np.float32))
    hz = lambda m: 440 * 2 ** ((m - 69) / 12)
    prog = [[60, 64, 67, 72], [57, 60, 64, 69], [53, 57, 60, 65], [55, 59, 62, 67]]
    x, j = 0.0, 0
    while x < TOTAL - .5:
        if not (s_('l2') - .1 <= x < s_('l3')):
            ch = prog[(j // 8) % 4]; note(x, hz(ch[[0, 1, 2, 3, 2, 1, 0, 2][j % 8]] + 12), 1.0, .04)
            if j % 4 == 0: note(x, hz(ch[0] - 12), 1.4, .035, 'sine')
        x += .3; j += 1
    rng = np.random.default_rng(3)
    def noise(at, dur, amp, L=30, decay=6):
        m = int(dur * SR); z = np.convolve(rng.standard_normal(m), np.ones(L) / L, 'same'); k = np.arange(m) / SR
        put(int(at * SR), (z / (np.abs(z).max() + 1e-9) * amp * np.exp(-k * decay)).astype(np.float32))
    def sweep(at, f0, f1, dur, amp):
        k = np.arange(int(dur * SR)) / SR; f = f0 + (f1 - f0) * k / dur
        put(int(at * SR), (amp * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-k * 3 / dur)).astype(np.float32))
    sweep(0, 900, 300, .8, .08); noise(SPLASH, .9, .3, 8, 4); sweep(SPLASH, 600, 150, .3, .12)       # whoosh + SPLASH
    for k in range(3): note(s_('l2') + .2 + k * .5, hz(64 - k * 3), .7, .05, 'sine')                  # sad notes
    noise(s_('l3') + .2, 1.5, .18, 12, 1.5)                                                           # water rising
    for t0 in (s_('l4'), s_('l6'), s_('l8')):
        for j2, f in enumerate((1318.5, 1568, 2093, 2637)): note(t0 - .1 + j2 * .08, f, .9, .06, 'sine')   # magic chimes
    for k in range(10): note(s_('l8') + 1.2 + k * .15, hz(72 + [0, 4, 7, 12][k % 4]), .4, .05, 'sine')
    fade = np.minimum(1, np.minimum(tt / .1, (TOTAL - tt) / .6)); out *= fade
    with wave.open('mix.wav', 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(out, -1, 1) * 32767).astype(np.int16).tobytes())
    print('audio', round(TOTAL, 2))

SPLASH = 0.9
CUTS = []
def shot(tt): return 'river'
RIVER = (600, 1120)
DEVI = (420, 1330)                       # where the axe goes in and the goddess rises
def axe_float(tt):
    """which axe the goddess is showing, and alpha"""
    if tt < s_('l3') + 1.2: return None
    if tt < s_('l6'): return 'gold'
    if tt < s_('l8'): return 'silver'
    return None
def scene(tt):
    A, FX = [], []; lid, who = speaker(tt); cam = (W / 2, H / 2, 1.0)
    if .12 <= tt < SPLASH:                                    # the axe flies into the river
        u = (tt - .12) / (SPLASH - .12); FX.append(('flyaxe', u))
    elif SPLASH <= tt < SPLASH + 1.2: FX.append(('splash', tt - SPLASH))
    if tt < s_('l1') + 3.6: FX.append(('hook', tt))
    if tt < s_('l2'):
        A.append(('r_chop' if tt < .12 else 'r_no', 300, 1840, 600 if tt < .12 else 560, 'r', 0))
        cam = (W / 2, 1250, 1.12)
    elif tt < s_('l3'):
        A.append(('r_cry', 400, 1840, 500, 'r', 0)); FX.append(('tears', tt))
        cam = (420, 1500, 1.25)
    else:
        rise = ease((tt - s_('l3') - .3) / 1.4)
        if tt >= s_('l3') + .3: A.append(('devi', DEVI[0], DEVI[1] + 260 - 330 * rise + 8 * math.sin(tt * 2), 660, 'g', 0))
        if tt < s_('l8') + .6:
            wob = 8 * math.sin((tt - s_(lid)) * 9) if lid in ('l5', 'l7') else 0
            A.append(('r_no', 860, 1860, 560, 'r', wob))
        else:
            hop = abs(math.sin(tt * 6)) * 50; A.append(('r_joy', 800, 1860 - hop, 640, 'r', 0)); FX.append(('sparkle', tt))
        if lid == 'l7' or (s_('l7') <= tt < s_('l8')): FX.append(('think', tt - s_('l7')))
        if tt >= s_('l8') + .2 and tt < s_('l8') + .6: FX.append(('three', tt - s_('l8') - .2))
        if tt >= s_('l9'): FX.append(('moral', tt - s_('l9')))
        cam = (W / 2, 1150, 1.08) if tt < s_('l8') else (W / 2, H / 2, 1.0)
    return 'river', A, FX, cam

def world(img, A, FX, tt, lid, who):
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    for fx in FX:
        if fx[0] == 'rings':
            for j in range(3):
                v = ((tt - s_('l3')) * .5 + j / 3) % 1; rx, ry = 260 * (.3 + v), 60 * (.3 + v)
                d.ellipse((RIVER[0] - 140 - rx, RIVER[1] + 230 - ry, RIVER[0] - 140 + rx, RIVER[1] + 230 + ry), outline=(255, 255, 255, int(200 * (1 - v))), width=5)
    img.alpha_composite(ov)
    for n, x, y, h, w_, rot in A:
        im = spr(n, int(h))
        if w_ and w_ == who and lid:
            sq = 1 + min(.05, env(lid, tt) * .45) * abs(math.sin(tt * 17)); im = im.resize((im.width, int(im.height * sq)), Image.BICUBIC)
        if rot: im = im.rotate(rot, resample=Image.BICUBIC, expand=True)
        if n == 'devi':                                   # only the part above the water line shows
            wl = DEVI[1] + 230; top = int(y - im.height); keep = max(0, min(im.height, wl - top + 60))
            im = im.crop((0, 0, im.width, keep))
            if keep <= 0: continue
            img.alpha_composite(im, (int(x - im.width / 2), top)); continue
        img.alpha_composite(im, (int(x - im.width / 2), int(y - im.height)))
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    for fx in FX:
        if fx[0] == 'flyaxe':
            u = fx[1]; x = lerp(330, RIVER[0], u); y = lerp(1250, RIVER[1], u) - 380 * math.sin(u * math.pi)
            ax = spr('iron', 150).rotate(-720 * u, resample=Image.BICUBIC, expand=True); ov.alpha_composite(ax, (int(x - ax.width / 2), int(y - ax.height / 2)))
        if fx[0] == 'splash':
            u = fx[1]
            for j in range(14):
                ang = math.radians(-170 + j * 12); r = 300 * u; x = RIVER[0] + math.cos(ang) * r; y = RIVER[1] + math.sin(ang) * r * 1.2 + 600 * u * u
                d.ellipse((x - 16, y - 22, x + 16, y + 16), fill=(170, 220, 255, int(255 * max(0, 1 - u / 1.0))))
            for j in range(3):
                rr = 80 + 260 * u + j * 50; d.ellipse((RIVER[0] - rr, RIVER[1] - rr * .25, RIVER[0] + rr, RIVER[1] + rr * .25), outline=(255, 255, 255, int(220 * max(0, 1 - u))), width=6)
        if fx[0] == 'tears':
            for j in range(2):
                v = (tt * 1.3 + j * .5) % 1; x = 400 + (-60 if j else 60); y = 1500 + 120 * v
                d.ellipse((x - 10, y - 14, x + 10, y + 10), fill=(140, 200, 255, int(230 * (1 - v))))
        if fx[0] == 'sparkle':
            for j in range(10):
                ph = (tt * 1.3 + j / 10) % 1; star(d, 560 + 380 * math.cos(j * 2.4), 1300 + 300 * math.sin(j * 1.7), 30 * math.sin(ph * math.pi), (255, 240, 150, 240))
    axe = axe_float(tt)
    if axe:
        t0 = s_('l3') + 1.2 if axe == 'gold' else s_('l6'); a = min(1, (tt - t0) / .35); x, y = 300, 900 + 18 * math.sin(tt * 2.5)
        for i in range(10, 0, -1): r = 26 * i; d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 240, 160, int(a * 8 * (11 - i))))
        im = spr(axe, 170).rotate(30 + 6 * math.sin(tt * 2), resample=Image.BICUBIC, expand=True)
        if a < 1: im = im.copy(); im.putalpha(im.getchannel('A').point(lambda v: int(v * a)))
        ov.alpha_composite(im, (int(x - im.width / 2), int(y - im.height / 2)))
        for j in range(4):
            ph = (tt * 1.5 + j / 4) % 1; star(d, x + 120 * math.cos(j * 1.6), y + 90 * math.sin(j * 2.1), 22 * math.sin(ph * math.pi), (255, 255, 255, int(230 * a)))
    for fx in FX:
        if fx[0] == 'think':
            a = min(1, fx[1] / .3); bx, by = 840, 1080
            for k, (dx, dy, r) in enumerate(((-90, 150, 16), (-60, 110, 24))): d.ellipse((bx + dx - r, by + dy - r, bx + dx + r, by + dy + r), fill=(255, 255, 255, int(240 * a)), outline=(70, 50, 40, int(255 * a)), width=3)
            d.ellipse((bx - 150, by - 110, bx + 150, by + 90), fill=(255, 255, 255, int(240 * a)), outline=(70, 50, 40, int(255 * a)), width=5)
            im = spr('iron', 120).rotate(25, resample=Image.BICUBIC, expand=True); ov.alpha_composite(im, (int(bx - im.width / 2), int(by - 10 - im.height / 2)))
        if fx[0] == 'three':
            pass
    if tt >= s_('l8') + .2:                                    # all three axes in Ramu's hands -> joy sprite already holds 2; float the third above
        u = ease((tt - s_('l8') - .2) / .6)
        for k, n in enumerate(('gold', 'silver', 'iron')):
            x = lerp(300, 800 + 130 * (k - 1), u); y = lerp(900, 1320, u)
            fa = 1 - ease((tt - s_('l8') - .8) / .4)
            if fa <= 0: continue
            im = spr(n, 150).rotate(30 - 10 * k, resample=Image.BICUBIC, expand=True)
            if fa < 1: im = im.copy(); im.putalpha(im.getchannel('A').point(lambda v: int(v * fa)))
            ov.alpha_composite(im, (int(x - im.width / 2), int(y - im.height / 2)))
    img.alpha_composite(ov)

def ui(out, FX, tt, lid, who):
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov); top = 90
    for fx in FX:
        if fx[0] == 'hook':
            a = min(1, (s_('l1') + 3.6 - tt) / .3); sc = 1 + .08 * max(0, math.sin(tt * 5)) * (tt < 2)
            card(d, (70, 70, W - 70, 270), a, (255, 236, 150), 36)
            d.text((W / 2, 170), 'నదిలో పడిన గొడ్డలి!', font=F_T(int(92 * sc)), fill=(150, 40, 20, int(255 * a)), anchor='mm')
            top = 310
        if fx[0] == 'moral':
            a = min(1, fx[1] / .3); sc = 1 + .25 * max(0, 1 - fx[1] / .25); y = 1150
            card(d, (60, y - 110, W - 60, y + 110), a, (230, 250, 215), 36)
            d.text((W / 2, y - 30), 'నిజం చెబితే మంచే జరుగుతుంది!', font=F_T(int(66 * sc)), fill=(40, 90, 40, int(255 * a)), anchor='mm')
            d.text((W / 2, y + 55), 'Tell the truth!', font=F_B(int(46 * sc)), fill=(40, 90, 40, int(255 * a)), anchor='mm')
    if lid and lid != 'l9':
        who_, te, en = LINE[lid]; a = min(1, (tt - s_(lid) + .1) / .2, (e_(lid) + .1 - tt) / .2)
        if a > 0:
            def wrap(txt, f, mw):
                L, cur = [], ''
                for wd in txt.split():
                    if d.textlength(cur + ' ' + wd, font=f) > mw and cur: L.append(cur); cur = wd
                    else: cur = (cur + ' ' + wd).strip()
                return L + [cur]
            ft, fe = F_T(56), F_B(36); tl, el = wrap(te, ft, 900), wrap(en, fe, 900)
            bh = 70 * len(tl) + 46 * len(el) + 50; by = top + 30; bx0, bx1 = 50, W - 50
            card(d, (bx0, by, bx1, by + bh), a)
            nm, col = NAME[who_]; nw = d.textlength(nm, font=F_B(30)) + 44
            d.rounded_rectangle((bx0 + 40, by - 26, bx0 + 40 + nw, by + 24), 24, fill=col + (int(255 * a),)); d.text((bx0 + 62, by - 21), nm, font=F_B(30), fill=(255, 255, 255, int(255 * a)))
            y = by + 30
            for l in tl: d.text((W / 2, y), l, font=ft, fill=(45, 35, 30, int(255 * a)), anchor='mt'); y += 70
            for l in el: d.text((W / 2, y), l, font=fe, fill=(90, 80, 70, int(255 * a)), anchor='mt'); y += 46
    out.alpha_composite(ov)

# ------------------------------------------------------------------ art
BGS = {}
def bg(name):
    if name not in BGS:
        b = Image.open(f'art/bg_{name}.png').convert('RGBA'); s = max(W / b.width, H / b.height) * 1.03
        BGS[name] = b.resize((int(b.width * s), int(b.height * s)), Image.LANCZOS)
    return BGS[name]
NAMES = {'r_chop': 'rr0', 'r_cry': 'rr1', 'r_no': 'rr2', 'r_joy': 'rr3', 'devi': 'rr4', 'gold': 'rr5', 'silver': 'axe_silver', 'iron': 'axe_iron'}
@lru_cache(None)
def raw(n): return Image.open(f'art/{NAMES[n]}.png').convert('RGBA')
@lru_cache(256)
def spr(n, h, flip=False):
    im = raw(n); im = im.resize((max(1, int(im.width * h / im.height)), int(h)), Image.LANCZOS)
    return im.transpose(Image.FLIP_LEFT_RIGHT) if flip else im
BOLD = next(f for f in ('C:/Windows/Fonts/segoeuib.ttf', '/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf') if os.path.exists(f))
F_B = lambda n: ImageFont.truetype(BOLD, n)
TEF = '../story01/fonts/Mallanna-Regular.ttf'
F_T = lambda n: ImageFont.truetype(TEF, n, layout_engine=ImageFont.Layout.RAQM)
NAME = {'a': ('Ammamma', (190, 70, 140)), 'r': ('Ramu', (200, 90, 30)), 'g': ('Nadi Devata', (40, 110, 190)), 'm': ('Munnu', (40, 100, 200))}
def ease(x): x = min(1, max(0, x)); return x * x * (3 - 2 * x)
def lerp(a, b, x): return a + (b - a) * x
def card(d, box, a=1, fill=(255, 252, 240), r=30):
    x0, y0, x1, y1 = box
    d.rounded_rectangle((x0 + 6, y0 + 8, x1 + 6, y1 + 8), r, fill=(0, 0, 0, int(70 * a)))
    d.rounded_rectangle(box, r, fill=fill + (int(240 * a),), outline=(70, 50, 40, int(255 * a)), width=5)
def star(d, x, y, r, col):
    d.polygon([(x, y - r), (x + r * .3, y - r * .3), (x + r, y), (x + r * .3, y + r * .3), (x, y + r), (x - r * .3, y + r * .3), (x - r, y), (x - r * .3, y - r * .3)], fill=col)

_CAM = None
def cam_path():
    global _CAM
    if _CAM is not None: return _CAM
    n = int(TOTAL * FPS) + 2; out = np.zeros((n, 3)); cur = None; prev = None
    for i in range(n):
        tt = i / FPS; tg = np.array(scene(tt)[3], float); sh = shot(tt)
        if cur is None or sh != prev: cur = tg.copy()
        else: cur += (tg - cur) * (1 - math.exp(-1 / FPS / .6))
        prev = sh; out[i] = cur
    _CAM = out; return out

def frame(i):
    tt = i / FPS; b, A, FX, _ = scene(tt); lid, who = speaker(tt)
    B = bg(b); img = Image.new('RGBA', (W, H)); img.paste(B, (-(B.width - W) // 2, -(B.height - H) // 2))
    world(img, A, FX, tt, lid, who)
    cx, cy, s = cam_path()[i]; vw, vh = W / s, H / s; x0, y0 = max(0, min(W - vw, cx - vw / 2)), max(0, min(H - vh, cy - vh / 2))
    out = img.crop((int(x0), int(y0), int(x0 + vw), int(y0 + vh))).resize((W, H), Image.BICUBIC)
    ui(out, FX, tt, lid, who)
    for c in CUTS:
        dd = abs(tt - c)
        if dd < .1: out = Image.blend(out, Image.new('RGBA', (W, H), (255, 250, 235, 255)), .5 * (1 - dd / .1))
    return out.convert('RGB')

NAMEOUT = 'bangaru-goddali-9x16'
def render_part(args):
    k, parts = args; os.makedirs(f'parts{O}', exist_ok=True)
    if O == 'L': return None
    N = int(TOTAL * FPS); a, b = N * k // parts, N * (k + 1) // parts; cam_path(); out = f'parts{O}/p{k:02d}.mp4'
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    for i in range(a, b): p.stdin.write(frame(i).tobytes())
    p.stdin.close(); p.wait(); return out
def assemble(n):
    if O == 'L': print('L skipped (Short only)'); return
    open(f'parts{O}/list.txt', 'w').write(''.join(f"file 'p{k:02d}.mp4'\n" for k in range(n)))
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', f'parts{O}/list.txt', '-i', 'mix.wav',
                    '-c:v', 'libx264', '-crf', '22', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-af', 'loudnorm=I=-14:TP=-1.5',
                    '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', NAMEOUT + '.mp4'], check=True)
    print('done', NAMEOUT)

if __name__ == '__main__':
    cmd = sys.argv[2]
    if cmd == 'audio': audio()
    elif cmd == 'cues': print({k: [round(a, 1), round(b, 1)] for k, (a, b) in C.items()}, round(TOTAL, 1))
    elif cmd == 'still':
        os.makedirs('stills', exist_ok=True)
        for v in sys.argv[3:]: frame(int(float(v) * FPS)).save(f'stills/P_{v}.jpg', quality=85)
    elif cmd == 'part': print(render_part((int(sys.argv[3]), int(sys.argv[4]))))
    elif cmd == 'assemble': assemble(int(sys.argv[3]))

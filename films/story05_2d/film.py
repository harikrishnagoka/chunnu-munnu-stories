"""Chunnu Munnu Kathalu 30 s Short — Why we fly kites on Sankranti. 9:16 only (L mode is a no-op for the shared workflow).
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
CUTS = [s_('l2'), s_('l4')]
def shot(tt): return 'roof1' if tt < CUTS[0] else 'field' if tt < CUTS[1] else 'roof2'

# ------------------------------------------------------------------ audio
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
    prog = [[62, 66, 69, 74], [59, 62, 66, 71], [55, 59, 62, 67], [57, 61, 64, 69]]
    x, j = 0.0, 0
    while x < TOTAL - .5:                                   # bright festival lilt
        ch = prog[(j // 8) % 4]; note(x, hz(ch[[0, 1, 2, 3, 2, 1, 0, 2][j % 8]]), 1.0, .045)
        if j % 4 == 0: note(x, hz(ch[0] - 12), 1.4, .035, 'sine')
        x += .28; j += 1
    rng = np.random.default_rng(3)
    def whoosh(at, dur, amp):
        m = int(dur * SR); z = np.convolve(rng.standard_normal(m), np.ones(30) / 30, 'same'); k = np.arange(m) / SR
        put(int(at * SR), (z / (np.abs(z).max() + 1e-9) * amp * np.sin(np.pi * k / dur)).astype(np.float32))
    whoosh(0, 1.2, .1)
    for c in CUTS: whoosh(c - .2, .6, .12)
    for j2, f in enumerate((1318.5, 1568, 2093)): note(s_('l2') + .3 + j2 * .1, f, .9, .08, 'sine')
    whoosh(s_('l5') + .2, 1.6, .1)
    for k in range(10): note(s_('l7') + k * .15, hz(74 + [0, 4, 7, 12][k % 4]), .4, .05, 'sine')
    fade = np.minimum(1, np.minimum(tt / .15, (TOTAL - tt) / .6)); out *= fade
    with wave.open('mix.wav', 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(out, -1, 1) * 32767).astype(np.int16).tobytes())
    print('audio', round(TOTAL, 2))

# ------------------------------------------------------------------ art
BGS = {}
def bg(name):
    if name not in BGS:
        b = Image.open(f'art/bg_{name}.png').convert('RGBA'); s = max(W / b.width, H / b.height) * 1.03
        BGS[name] = b.resize((int(b.width * s), int(b.height * s)), Image.LANCZOS)
    return BGS[name]
NAMES = {'ch_reel': 'ss0', 'mu_point': 'ss1', 'am_point': 'ss2', 'mu_jump': 'ss3', 'kite': 'ss4', 'sun': 'ss5'}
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
NAME = {'a': ('Ammamma', (190, 70, 140)), 'c': ('Chunnu', (215, 150, 0)), 'm': ('Munnu', (40, 100, 200))}
def ease(x): x = min(1, max(0, x)); return x * x * (3 - 2 * x)
def lerp(a, b, x): return a + (b - a) * x
def card(d, box, a=1, fill=(255, 252, 240), r=30):
    x0, y0, x1, y1 = box
    d.rounded_rectangle((x0 + 6, y0 + 8, x1 + 6, y1 + 8), r, fill=(0, 0, 0, int(70 * a)))
    d.rounded_rectangle(box, r, fill=fill + (int(240 * a),), outline=(70, 50, 40, int(255 * a)), width=5)
def star(d, x, y, r, col):
    d.polygon([(x, y - r), (x + r * .3, y - r * .3), (x + r, y), (x + r * .3, y + r * .3), (x, y + r), (x - r * .3, y + r * .3), (x - r, y), (x - r * .3, y - r * .3)], fill=col)

# ------------------------------------------------------------------ scene: actors (name, x, bottom y, h, who) + fx list + camera
def kite_pos(tt):
    if tt < s_('l5') + .2: return 640 + 60 * math.sin(tt * .9), 830 + 40 * math.sin(tt * 1.7), 280
    u = ease((tt - s_('l5') - .2) / 3.0); return lerp(640, 330, u) + 30 * math.sin(tt * 1.3), lerp(830, 640, u) + 20 * math.sin(tt * 2), lerp(280, 220, u)
def scene(tt):
    sh = shot(tt); A, FX = [], []; lid, who = speaker(tt); cam = (W / 2, H / 2, 1.0)
    if sh == 'roof1':
        A += [('ch_reel', 330, 1790, 560, 'c'), ('mu_point', 780, 1800, 480, 'm')]
        FX += [('kite', tt), ('hook', tt)]
        cam = (W / 2, 800, 1.18) if tt < 1.2 else (W / 2, H / 2, 1.0)
        return 'roof', A, FX, cam
    if sh == 'field':
        u = ease((tt - s_('l2')) / 3.5); sx, sy = lerp(560, 760, u), lerp(1000, 470, u)
        A.append(('sun', sx, sy + 140, 280, None))
        if tt < s_('l3'): FX.append(('north', tt - s_('l2')))
        else: FX.append(('harvest', tt - s_('l3')))
        cam = (W / 2, H / 2, 1.0) if tt < s_('l3') else (420, 1250, 1.25)
        return 'field', A, FX, cam
    jump = tt >= s_('l7') - .1
    A += [('am_point', 230, 1810, 600, 'a'), ('ch_reel', 560, 1800, 540, 'c'),
          ('mu_jump' if jump else 'mu_point', 870, 1810 - (abs(math.sin(tt * 7)) * 60 if jump else 0), 470, 'm')]
    FX.append(('kite', tt)); FX.append(('sunglow', tt))
    if s_('l4') + 1.0 <= tt < s_('l5'): FX.append(('badge', 'చలికాలం ఎండ మంచిది!', 'Winter sun is good for us', tt - s_('l4') - 1.0))
    if s_('l5') + 1.5 <= tt < s_('l7'): FX.append(('hearts', tt - s_('l5') - 1.5))
    if tt >= s_('l7'): FX.append(('confetti', tt - s_('l7'))); FX.append(('happy', tt - s_('l7')))
    cam = (W / 2, H / 2, 1.0)
    return 'roof', A, FX, cam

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

def world(img, A, FX, tt, lid, who):
    d = ImageDraw.Draw(img)
    for fx in FX:
        if fx[0] == 'sunglow':
            ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); g = ImageDraw.Draw(ov); cx, cy = 230, 260
            for i in range(12, 0, -1): r = 60 * i; g.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(255, 220, 120, int(9 * (13 - i))))
            img.alpha_composite(ov)
        if fx[0] == 'kite':
            kx, ky, kh = kite_pos(tt); hx, hy = (420, 1790 - 560 * .62) if shot(tt) == 'roof1' else (650, 1800 - 540 * .62)
            d.line([(hx, hy), ((hx + kx) / 2 + 60, (hy + ky + kh) / 2 + 80), (kx, ky + kh * .45)], fill=(255, 255, 255, 220), width=3, joint='curve')
            k = spr('kite', int(kh)).rotate(8 * math.sin(tt * 2.3), resample=Image.BICUBIC, expand=True)
            img.alpha_composite(k, (int(kx - k.width / 2), int(ky - k.height / 2)))
    for n, x, y, h, w_ in A:
        im = spr(n, int(h))
        if w_ and w_ == who and lid:
            sq = 1 + min(.05, env(lid, tt) * .45) * abs(math.sin(tt * 17)); im = im.resize((im.width, int(im.height * sq)), Image.BICUBIC)
        if n == 'sun': im = im.rotate(6 * math.sin(tt * 1.5), resample=Image.BICUBIC, expand=True)
        img.alpha_composite(im, (int(x - im.width / 2), int(y - im.height)))
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    for fx in FX:
        if fx[0] == 'harvest':
            for j in range(8):
                ph = (tt * 1.1 + j / 8) % 1; star(d, 200 + 70 * j % 520, 1180 + 90 * ((j * 37) % 5), 26 * math.sin(ph * math.pi), (255, 255, 220, 230))
        if fx[0] == 'hearts':
            kx, ky, kh = kite_pos(tt)
            for j in range(4):
                v = (fx[1] * .6 + j / 4) % 1; x = kx - 60 + 40 * j; y = ky - 120 * v; r = 22; c = (240, 80, 120, int(230 * math.sin(v * math.pi)))
                d.ellipse((x - r, y - r, x, y), fill=c); d.ellipse((x, y - r, x + r, y), fill=c); d.polygon([(x - r, y - r / 2), (x + r, y - r / 2), (x, y + r)], fill=c)
        if fx[0] == 'confetti':
            rr = np.random.default_rng(1)
            for j in range(70):
                x = (rr.uniform(0, W) + 40 * math.sin(tt * 2 + j)) % W; y = (rr.uniform(-H, 0) + fx[1] * (500 + 300 * rr.uniform())) % (H + 100) - 50
                d.rectangle((x, y, x + 14, y + 22), fill=[(240, 80, 90), (255, 200, 40), (80, 180, 240), (120, 210, 100), (200, 120, 230)][j % 5] + (230,))
    img.alpha_composite(ov)

def ui(out, FX, tt, lid, who):
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov); top = 300 if shot(tt) == 'field' else 90
    for fx in FX:
        if fx[0] == 'hook':                                    # frame-1 hook title
            a = 1 if tt < s_('l2') - .3 else max(0, (s_('l2') - tt) / .3); sc = 1 + .06 * math.sin(tt * 4)
            card(d, (60, 70, W - 60, 300), a, (255, 236, 150), 36)
            d.text((W / 2, 140), 'సంక్రాంతికి గాలిపటాలు', font=F_T(int(84 * sc)), fill=(150, 50, 20, int(255 * a)), anchor='mm')
            d.text((W / 2, 238), 'ఎందుకు ఎగరేస్తాం?', font=F_T(int(84 * sc)), fill=(150, 50, 20, int(255 * a)), anchor='mm')
            top = 340
        if fx[0] == 'north':
            a = min(1, fx[1] / .4); x0, y0 = 880, 1050
            d.line((x0, y0, x0, y0 - 300), fill=(255, 255, 255, int(255 * a)), width=14); d.polygon([(x0 - 40, y0 - 290), (x0 + 40, y0 - 290), (x0, y0 - 360)], fill=(255, 255, 255, int(255 * a)))
            d.text((x0, y0 + 50), 'ఉత్తరం', font=F_T(60), fill=(255, 255, 255, int(255 * a)), anchor='mm', stroke_width=6, stroke_fill=(120, 60, 20, int(255 * a)))
            d.text((x0, y0 + 115), 'North', font=F_B(40), fill=(255, 255, 255, int(255 * a)), anchor='mm', stroke_width=5, stroke_fill=(120, 60, 20, int(255 * a)))
            if fx[1] > 2.2:
                b = min(1, (fx[1] - 2.2) / .3); card(d, (240, 1480, 840, 1660), b, (255, 236, 150)); d.text((W / 2, 1540), 'ఉత్తరాయణం', font=F_T(64), fill=(120, 50, 20, int(255 * b)), anchor='mm'); d.text((W / 2, 1615), 'Uttarayanam', font=F_B(40), fill=(90, 60, 40, int(255 * b)), anchor='mm')
        if fx[0] == 'harvest':
            a = min(1, fx[1] / .3); card(d, (240, 1520, 840, 1700), a, (230, 250, 215)); d.text((W / 2, 1580), 'పంట ఇంటికి!', font=F_T(64), fill=(40, 90, 40, int(255 * a)), anchor='mm'); d.text((W / 2, 1655), 'Harvest home!', font=F_B(40), fill=(40, 90, 40, int(255 * a)), anchor='mm')
        if fx[0] == 'badge':
            a = min(1, fx[3] / .3); card(d, (110, 1030, 970, 1195), a, (255, 236, 150))
            d.text((W / 2, 1080), fx[1], font=F_T(56), fill=(120, 50, 20, int(255 * a)), anchor='mm'); d.text((W / 2, 1150), fx[2], font=F_B(38), fill=(90, 60, 40, int(255 * a)), anchor='mm')
        if fx[0] == 'happy':
            a = min(1, fx[1] / .3); sc = 1 + .3 * max(0, 1 - fx[1] / .25)
            d.text((W / 2, 1060), 'హ్యాపీ సంక్రాంతి!', font=F_T(int(110 * sc)), fill=(255, 225, 60, int(255 * a)), anchor='mm', stroke_width=10, stroke_fill=(140, 40, 20, int(255 * a)))
    if lid:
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

NAMEOUT = 'sankranti-galipatalu-9x16'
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

"""python qc_remake.py <slug> <folder> long|short : size, length, black, frozen, silent, loudness + contact sheet from the real mp4"""
import sys, subprocess, re, json, base64
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
H = Path(__file__).parent; sys.stdout.reconfigure(encoding='utf-8'); slug, D, mode = sys.argv[1], Path(sys.argv[2]), sys.argv[3]; f = D / f'{slug}-2d-{mode}.mp4'
run = lambda *a: subprocess.run(a, capture_output=True, text=True, encoding='utf-8', errors='replace')
T = json.loads((H / 'work' / f'r_{slug}' / f'{mode}.json').read_text(encoding='utf-8'))['tl']; dur = T['dur']
def tech():
    p = json.loads(run('ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', str(f)).stdout); v = next(s for s in p['streams'] if s['codec_type'] == 'video'); a = [s for s in p['streams'] if s['codec_type'] == 'audio']
    e = run('ffmpeg', '-hide_banner', '-threads', '2', '-i', str(f), '-vf', 'fps=6,scale=160:-2,blackdetect=d=0.3:pix_th=0.06,freezedetect=n=-60dB:d=2.5', '-af', 'silencedetect=n=-50dB:d=1.5,ebur128=peak=true', '-f', 'null', '-').stderr
    fr = int(v.get('nb_frames') or 0); bad = []
    if (v['width'], v['height']) != ((1920, 1080) if mode == 'long' else (1080, 1920)): bad.append('size')
    if not a: bad.append('no sound')
    if abs(fr / 24 - dur) > .3: bad.append(f'frames {fr / 24:.1f} vs {dur}')
    for k in ('black_start', 'freeze_start', 'silence_start'):
        x = [q for q in re.findall(k + r'[:=] ?([-\d.]+)', e) if float(q) < dur - 1.5]
        if x: bad.append(f'{k} {x}')
    I = re.findall(r'I:\s+(-?[\d.]+) LUFS', e)[-1]; pk = re.findall(r'Peak:\s+(-?[\d.]+)', e)[-1]
    if not -16 < float(I) < -12.5: bad.append('loudness')
    return f"{f.name} {v['width']}x{v['height']} {fr / 24:.1f}s {int(p['format']['size']) / 1e6:.1f}MB {I} LUFS peak {pk} {'PROBLEM ' + '; '.join(bad) if bad else 'ok'}"
def sheet():
    c, w = (6, 320) if mode == 'long' else (8, 200); n = 48 if mode == 'long' else 24; run('ffmpeg', '-y', '-v', 'error', '-threads', '2', '-i', str(f), '-vf', f'fps={n / dur},scale={w}:-2,tile={c}x{n // c}', '-frames:v', '1', '-q:v', '3', str(D / f'{slug}-{mode}-sheet.jpg')); return 'sheet done'
with ThreadPoolExecutor(2) as ex:
    for r in ex.map(lambda g: g(), [tech, sheet]): print(r)

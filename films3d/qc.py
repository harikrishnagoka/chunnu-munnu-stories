"""python qc.py <folder with films> <slug> : checks one story's finished files and prints one line per file"""
import sys, subprocess, re, json
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import build
sys.stdout.reconfigure(encoding='utf-8'); D = Path(sys.argv[1]); slug = sys.argv[2]
def run(*a): return subprocess.run(a, capture_output=True, text=True, encoding='utf-8', errors='replace')
def check(f, mode):
    if not f.exists(): return f'{f.name} MISSING'
    p = json.loads(run('ffprobe', '-v', 'error', '-show_entries', 'stream=codec_name,codec_type,width,height,nb_frames,r_frame_rate:format=duration,size', '-of', 'json', str(f)).stdout); v = next(s for s in p['streams'] if s['codec_type'] == 'video'); a = next((s for s in p['streams'] if s['codec_type'] == 'audio'), None); dur = float(p['format']['duration']); size = int(p['format']['size'])
    e = run('ffmpeg', '-hide_banner', '-threads', '2', '-i', str(f), '-vf', 'fps=6,scale=160:-2,blackdetect=d=0.3:pix_th=0.06,freezedetect=n=-60dB:d=2.5', '-af', 'silencedetect=n=-50dB:d=1.5,ebur128=peak=true', '-f', 'null', '-').stderr
    bad = []; want = (1920, 1080) if mode == 'long' else (1080, 1920)
    if (v['width'], v['height']) != want: bad.append(f"size {v['width']}x{v['height']}")
    if not a: bad.append('NO SOUND')
    fr = int(v.get('nb_frames') or 0)
    if abs(fr / 24 - dur) > .3: bad.append(f'frames {fr} vs {dur:.1f}s')
    black = re.findall(r'black_start:([\d.]+) black_end:([\d.]+)', e); fz = re.findall(r'freeze_start: ([\d.]+)', e); si = re.findall(r'silence_start: ([-\d.]+)', e); I = re.findall(r'I:\s+(-?[\d.]+) LUFS', e); pk = re.findall(r'Peak:\s+(-?[\d.]+) dBFS', e)
    if [b for b in black if not (mode == 'long' and float(b[1]) > dur - 1)]: bad.append(f'black {black}')
    if [x for x in fz if float(x) < dur - 5]: bad.append(f'frozen {fz}')
    if [x for x in si if float(x) < dur - 3]: bad.append(f'silent {si}')
    if I and not -16 < float(I[-1]) < -12.5: bad.append('loudness')
    if (mode == 'short' or 'small' in f.name) and size > 9.95e6: bad.append('over 10 MB')
    if mode == 'short' and dur > 175: bad.append('too long for a Short')
    return f"{f.name:22} {v['codec_name']} {dur:6.1f}s {size/1e6:5.1f}MB {I[-1] if I else '?'} LUFS peak {pk[-1] if pk else '?'}  {'PROBLEM ' + '; '.join(bad) if bad else 'ok'}"
def ear(mode):
    if not (D / f"{slug}-{mode}.mp4").exists(): return ""
    r = run(sys.executable, str(build.H / "earcheck.py"), slug, mode, str(D / f"{slug}-{mode}.mp4")); return (r.stdout + r.stderr[-300:]).strip()
with ThreadPoolExecutor(4) as ex:
    J = [ex.submit(check, D / f'{slug}-long.mp4', 'long'), ex.submit(check, D / f'{slug}-small.mp4', 'long'), ex.submit(check, D / f'{slug}-short.mp4', 'short'), ex.submit(ear, 'long'), ex.submit(ear, 'short')]
    for j in J: print(j.result())

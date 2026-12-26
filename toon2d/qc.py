"""python qc.py kites <folder> long|short : checks a finished film, writes a contact sheet from the real mp4, and compares what is heard with the script"""
import sys, subprocess, re, json, base64
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
H = Path(__file__).parent; sys.stdout.reconfigure(encoding='utf-8'); slug, D, mode = sys.argv[1], Path(sys.argv[2]), sys.argv[3]; f = D / f'{slug}-{mode}.mp4'
run = lambda *a: subprocess.run(a, capture_output=True, text=True, encoding='utf-8', errors='replace')
T = json.loads((H / 'work' / slug / f'{mode}.json').read_text(encoding='utf-8')); dur = T['dur']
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
def ear():
    sys.path.insert(0, str(H.parent / 'films3d')); import voice
    want = ' '.join(b['te'] for b in T['beats'] if b['te']); a = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(f), '-ac', '1', '-ar', '16000', '-b:a', '48k', '-f', 'mp3', '-'], capture_output=True).stdout
    ask = 'Write down all the Telugu speech in this funny cartoon sound track, in Telugu script, in order, words only. Then on a last line starting with NOTE: say in English if any speech is hard to hear under the music, robotic, cut off or wrongly spoken, and at what time. If all is clear say NOTE: clear.'
    for m in voice.HEAR:
        try:
            r = voice.post(m, {'contents': [{'parts': [{'text': ask}, {'inlineData': {'mimeType': 'audio/mp3', 'data': base64.b64encode(a).decode()}}]}], 'generationConfig': {'temperature': 0}}, 90); t = ''.join(x.get('text', '') for x in r)
            n = t.rfind('NOTE:'); return f'{mode} heard/script match {voice.sim(want, t[:n] if n > 0 else t):.2f} | {t[n:].strip()[:600]}'
        except Exception as e: err = repr(e)[:160]
    return 'EAR FAILED ' + err
with ThreadPoolExecutor(2) as ex:
    for r in ex.map(lambda g: g(), [tech, sheet, ear]): print(r)

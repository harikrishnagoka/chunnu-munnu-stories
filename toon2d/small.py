"""A copy under 10 MB for uploading through the browser, scored against the full-size film."""
import subprocess, sys
from pathlib import Path
src = next(Path(sys.argv[1]).rglob(f'*-{sys.argv[3]}.mp4')); o = Path(sys.argv[2]); o.mkdir(exist_ok=True); sm = o / f'{src.stem}-small.mp4'
dur = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(src)])); br = min(int(9.4e6 * 8 / dur - 100e3), 3_000_000)
for ps in (1, 2):
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', str(src), '-c:v', 'libsvtav1', '-preset', '4', '-b:v', str(br), '-svtav1-params', 'tune=0:enable-overlays=1', '-g', '240', '-pix_fmt', 'yuv420p10le', '-pass', str(ps), '-passlogfile', str(o.parent / 'av1'), *(['-an', '-f', 'null', '-'] if ps == 1 else ['-c:a', 'aac', '-b:a', '96k', '-movflags', '+faststart', str(sm)])], check=True)
q = subprocess.run(['ffmpeg', '-hide_banner', '-i', str(sm), '-i', str(src), '-lavfi', '[0:v]format=yuv420p[a];[1:v]format=yuv420p[b];[a][b]ssim', '-f', 'null', '-'], capture_output=True, text=True).stderr
print('SMALL', src.name, sm.stat().st_size, 'bytes', br, 'bit/s', [l[-110:] for l in q.splitlines() if 'SSIM' in l]); assert sm.stat().st_size < 10_000_000

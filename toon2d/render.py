"""python render.py stills <slug> <mode> [t,t,..] | part <slug> <mode> <k> <n> | join <slug> <mode> <n> | thumb <slug>"""
import json, subprocess, sys, time
from pathlib import Path
from playwright.sync_api import sync_playwright
H = Path(__file__).resolve().parent; SIZE = dict(long=(1920, 1080), short=(1080, 1920))
def main():
    cmd, slug = sys.argv[1:3]; mode = sys.argv[3] if len(sys.argv) > 3 else 'long'; w, h = SIZE.get(mode, SIZE['long']); d = H / 'work' / slug
    if cmd == 'join':
        N = int(sys.argv[4]); T = json.loads((d / f'{mode}.json').read_text(encoding='utf-8')); (d / 'list.txt').write_text(''.join(f"file '{mode}_{k:02d}.mp4'\n" for k in range(N))); o = H / 'dist' / f'{slug}-{mode}.mp4'; o.parent.mkdir(exist_ok=True)
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', str(d / 'list.txt'), '-i', str(d / f'{mode}.wav'), '-c:v', 'libx264', '-preset', 'slow', '-crf', '18', '-tune', 'animation', '-pix_fmt', 'yuv420p', '-r', '24', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '48000', '-c:a', 'aac', '-b:a', '192k', '-t', str(T['dur']), '-movflags', '+faststart', str(o)], check=True); print(o, o.stat().st_size); return
    with sync_playwright() as p:
        b = p.chromium.launch(); g = b.new_page(viewport=dict(width=w, height=h)); err = []; g.on('pageerror', lambda e: err.append(str(e))); g.goto((H / 'engine/scene.html').as_uri()); g.evaluate('document.fonts.ready.then(()=>1)')
        if cmd == 'thumb': g.evaluate('document.getElementById("s").innerHTML=LOOKS.thumb()'); g.wait_for_timeout(300); (H / 'dist').mkdir(exist_ok=True); g.screenshot(path=str(H / 'dist' / f'{slug}-thumb.jpg'), type='jpeg', quality=93); return
        T = json.loads((d / f'{mode}.json').read_text(encoding='utf-8')); g.evaluate('([t,m])=>{window.MODE=m;boot(t,FILM)}', [T, mode]); F = 't=>{document.getElementById("s").innerHTML=draw(t)}'
        def shot(t, q=95): g.evaluate(F, t); return g.screenshot(type='jpeg', quality=q)
        if cmd == 'stills':
            import io; from PIL import Image, ImageDraw
            ts = [float(x) for x in sys.argv[4].split(',')] if len(sys.argv) > 4 else [x for q in T['beats'] for L in [q['t1'] - q['t0']] for x in ([q['t0'] + L * .3, q['t0'] + L * .9] if L > 2 else [q['t0'] + L * .6])]
            o = H / 'stills'; o.mkdir(exist_ok=True); [f.unlink() for f in o.glob(f'{mode}_*.jpg')]; c, r, tw, th = (4, 6, 480, 270) if mode == 'long' else (8, 2, 270, 480); im = None; t0 = time.time()
            for i, t in enumerate(ts):
                k = i % (c * r)
                if not k: im = Image.new('RGB', (c * tw, r * th))
                try: a = Image.open(io.BytesIO(shot(t, 88))).resize((tw, th))
                except Exception as e: print('T', t, str(e)[:300]); continue
                ImageDraw.Draw(a).text((5, 4), f'{t:.1f}', fill='red'); im.paste(a, (k % c * tw, k // c * th)); im.save(o / f'{mode}_{i // (c * r):02d}.jpg', quality=88)
            print(len(ts), 'stills', round((time.time() - t0) / len(ts), 2), 's each', err[:4]); return
        k, N = int(sys.argv[4]), int(sys.argv[5]); n = round(T['dur'] * 24); a, z = n * k // N, n * (k + 1) // N; t0 = time.time()
        f = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'image2pipe', '-framerate', '24', '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '12', '-vf', 'scale=in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-r', '24', str(d / f'{mode}_{k:02d}.mp4')], stdin=subprocess.PIPE)
        for i in range(a, z): f.stdin.write(shot(i / 24))
        f.stdin.close(); f.wait(); print(k, z - a, 'frames', round((time.time() - t0) / (z - a), 3), 's/frame', err[:3])
        if err or f.returncode: sys.exit(1)
if __name__ == '__main__': sys.stdout.reconfigure(encoding='utf-8'); main()

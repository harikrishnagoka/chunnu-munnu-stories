"""The 3D magic-object stories redrawn in 2D. python remake.py kit | time <slug> | stills <slug> <mode> [t,..] [cols] | part <slug> <mode> <k> <n> | join <slug> <mode> <n> | thumb <slug>
Words, voices, timing and sound come from ../films3d (build.py). Work goes to work/r_<slug>/, films to dist/."""
import io, json, subprocess, sys, time
from pathlib import Path
H = Path(__file__).resolve().parent; F3 = H.parent / 'films3d'; SIZE = dict(long=(1920, 1080), short=(1080, 1920))
def timing(slug, snd=False):
    sys.path.insert(0, str(F3)); import build as b, numpy as np, dsl
    d = H / 'work' / f'r_{slug}'; d.mkdir(parents=True, exist_ok=True)
    for mode in ('long', 'short'):
        S, T, v, m = b.timeline(slug, mode); (d / f'{mode}.json').write_text(json.dumps(dict(story=dict(te=S['te'], en=S['en'], moral=S['moral'], hook=S.get('hook'), cast=S['cast']), tl=T, thumb=S['thumb']), ensure_ascii=False), encoding='utf-8')
        print(slug, mode, T['dur'], 's', f"DRAFT {T['draft']}" if T['draft'] else 'all voices')
        if snd: a = b.mix(S, T, v, m); subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', '48000', '-ac', '1', '-i', '-', str(d / f'{mode}.wav')], input=a.astype(np.float32).tobytes(), check=True)
def main():
    a = sys.argv[1:]; cmd = a[0]
    if cmd in ('time', 'sound'): [timing(s, cmd == 'sound') for s in a[1:]]; return
    if cmd == 'join':
        slug, mode, N = a[1], a[2], int(a[3]); d = H / 'work' / f'r_{slug}'; T = json.loads((d / f'{mode}.json').read_text(encoding='utf-8'))['tl']; (d / 'list.txt').write_text(''.join(f"file '{mode}_{k:02d}.mp4'\n" for k in range(N))); o = H / 'dist' / f'{slug}-2d-{mode}.mp4'; o.parent.mkdir(exist_ok=True)
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', str(d / 'list.txt'), '-i', str(d / f'{mode}.wav'), '-c:v', 'libx264', '-preset', 'slow', '-crf', '18', '-tune', 'animation', '-pix_fmt', 'yuv420p', '-r', '24', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '48000', '-c:a', 'aac', '-b:a', '192k', '-t', str(T['dur']), '-movflags', '+faststart', str(o)], check=True); print(o, o.stat().st_size); return
    from playwright.sync_api import sync_playwright
    slug = a[1] if len(a) > 1 else ''; mode = a[2] if len(a) > 2 else 'long'; w, h = SIZE.get(mode, SIZE['long']); d = H / 'work' / f'r_{slug}'
    with sync_playwright() as p:
        b = p.chromium.launch(); g = b.new_page(viewport=dict(width=w, height=h)); err = []; g.on('pageerror', lambda e: err.append(str(e)[:300])); g.goto((H / 'engine/remake.html').as_uri()); g.evaluate('document.fonts.ready.then(()=>1)'); g.wait_for_timeout(200)
        o = H / 'stills'; o.mkdir(exist_ok=True)
        if cmd == 'kit':
            for k in ('cast', 'zoo', 'props'): g.evaluate('k=>{document.getElementById("s").innerHTML=kitSheet(k)}', k); g.screenshot(path=str(o / f'kit_{k}.jpg'), type='jpeg', quality=88)
            print(err); return
        if cmd == 'thumb':
            J = json.loads((d / 'long.json').read_text(encoding='utf-8')); g.evaluate('o=>{window.THUMB=1;document.getElementById("s").innerHTML=thumbR(o)}', J)
            from PIL import Image
            f = H / 'dist' / f'{slug}-2d-thumb.jpg'; f.parent.mkdir(exist_ok=True); Image.open(io.BytesIO(g.screenshot())).convert('RGB').resize((1280, 720), Image.LANCZOS).save(f, quality=92); print(f, err[:3]); return
        J = json.loads((d / f'{mode}.json').read_text(encoding='utf-8')); T = J['tl']; g.evaluate('([o,m])=>bootR(o,m)', [J, mode])
        def shot(t, q=95): g.evaluate('t=>{document.getElementById("s").innerHTML=drawR(t)}', t); return g.screenshot(type='jpeg', quality=q)
        if cmd == 'stills':
            from PIL import Image, ImageDraw
            ts = [float(x) for x in a[3].split(',')] if len(a) > 3 else [q['t0'] + (q['t1'] - q['t0']) * .72 for q in T['beats']]
            c, tw = (5, 480) if mode == 'long' else (9, 240); th = tw * h // w; im = Image.new('RGB', (c * tw, -(-len(ts) // c) * th)); t0 = time.time()
            for i, t in enumerate(ts):
                try: x = Image.open(io.BytesIO(shot(t, 88))).resize((tw, th))
                except Exception as e: print('T', t, str(e)[:260]); continue
                ImageDraw.Draw(x).text((5, 4), f'{t:.1f}', fill='red'); im.paste(x, (i % c * tw, i // c * th))
            im.save(o / f'r_{slug}_{mode}.jpg', quality=86); print(slug, mode, len(ts), 'stills', round((time.time() - t0) / len(ts), 2), 's each', err[:3]); return
        k, N = int(a[3]), int(a[4]); m = round(T['dur'] * 24); x, z = m * k // N, m * (k + 1) // N; t0 = time.time()
        f = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'image2pipe', '-framerate', '24', '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '12', '-vf', 'scale=in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-r', '24', str(d / f'{mode}_{k:02d}.mp4')], stdin=subprocess.PIPE)
        for i in range(x, z): f.stdin.write(shot(i / 24))
        f.stdin.close(); f.wait(); print(k, z - x, 'frames', round((time.time() - t0) / (z - x), 3), 's/frame', err[:3])
        if err or f.returncode: sys.exit(1)
if __name__ == '__main__': sys.stdout.reconfigure(encoding='utf-8'); main()

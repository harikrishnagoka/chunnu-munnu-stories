"""python render.py part <slug> <mode> <k> <n> | stills <slug> <mode> <every s> | thumb <slug> | join <slug> <mode> <n>"""
import base64, json, os, subprocess, sys, time
from pathlib import Path
import build
H = Path(__file__).resolve().parent
ARGS = ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--allow-file-access-from-files', '--disable-dev-shm-usage']
def page(p, w, h, ow, oh):
    kw = {'channel': 'chrome'} if os.environ.get('GITHUB_ACTIONS') else {}
    b = p.chromium.launch(args=ARGS, **kw); pg = b.new_page(viewport={'width': 640, 'height': 360}); err = []
    pg.on('console', lambda m: err.append(m.text) if m.type == 'error' else None); pg.on('pageerror', lambda e: err.append(str(e)))
    pg.goto((H / 'engine' / 'scene.html').as_uri() + f'?w={w}&h={h}&ow={ow}&oh={oh}'); pg.wait_for_function('window.THREE_OK===true', timeout=120000); return b, pg, err
SIZE = {'long': (1280, 720, 1920, 1080), 'short': (864, 1536, 1080, 1920)}
def data(slug, mode): return json.loads((H / 'work' / slug / f'{mode}.json').read_text(encoding='utf-8'))
def frame(pg, t): return base64.b64decode(pg.evaluate('t=>window.draw(t)', t).split(',')[1])
def small(slug):
    """a second copy under 10 MB, for uploading through the browser; scored against the big one"""
    out = H / 'dist' / f'{slug}-long.mp4'; d = H / 'work' / slug; T = data(slug, 'long')['tl']
    sm = out.with_name(f'{slug}-small.mp4'); br = int(9.45e6 * 8 / T['dur'] - 100e3); log = str(d / 'av1')
    for ps in (1, 2): subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', str(out), '-c:v', 'libsvtav1', '-preset', '4', '-b:v', str(br), '-svtav1-params', 'tune=0:enable-overlays=1', '-g', '240', '-pix_fmt', 'yuv420p10le', '-pass', str(ps), '-passlogfile', log, *(['-an', '-f', 'null', '-'] if ps == 1 else ['-c:a', 'aac', '-b:a', '96k', '-movflags', '+faststart', str(sm)])], check=True)
    q = subprocess.run(['ffmpeg', '-hide_banner', '-i', str(sm), '-i', str(out), '-lavfi', '[0:v]format=yuv420p[a];[1:v]format=yuv420p[b];[a][b]libvmaf=n_threads=4:n_subsample=4', '-f', 'null', '-'], capture_output=True, text=True).stderr
    if 'VMAF score' not in q: q = subprocess.run(['ffmpeg', '-hide_banner', '-i', str(sm), '-i', str(out), '-lavfi', '[0:v]format=yuv420p[a];[1:v]format=yuv420p[b];[a][b]ssim', '-f', 'null', '-'], capture_output=True, text=True).stderr
    print('SMALL', slug, sm.stat().st_size, br, [l[-120:] for l in q.splitlines() if 'VMAF score' in l or 'SSIM' in l])

def main():
    if sys.argv[1] == 'small': return small(sys.argv[2])
    from playwright.sync_api import sync_playwright
    cmd, slug = sys.argv[1:3]; mode = sys.argv[3] if len(sys.argv) > 3 else 'long'
    if cmd == 'join':
        n = int(sys.argv[4]); d = H / 'work' / slug; (d / 'list.txt').write_text(''.join(f"file '{mode}_{k:02d}.mp4'\n" for k in range(n))); out = H / 'dist' / f'{slug}-{mode}.mp4'; out.parent.mkdir(exist_ok=True); T = data(slug, mode)['tl']
        cap = [] if mode == 'long' else ['-maxrate', f"{int(8.6e6 * 8 / T['dur'] - 128e3)}", '-bufsize', f"{int(2 * 8.6e6 * 8 / T['dur'])}"]
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', str(d / 'list.txt'), '-i', str(d / f'{mode}.wav'), '-c:v', 'libx264', '-preset', 'slow', '-crf', '19' if mode == 'long' else '21', *cap, '-pix_fmt', 'yuv420p', '-r', '24', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '48000', '-c:a', 'aac', '-b:a', '160k', '-t', str(T['dur']), '-movflags', '+faststart', str(out)], check=True); print(out, out.stat().st_size)
        return
    with sync_playwright() as p:
        if cmd == 'thumb':
            S = build.load(slug); th = S['thumb']; tl = dict(slug=slug, mode='thumb', fps=24, dur=9, thumb=dict(te=th['text'], x=th.get('x', .5), y=th.get('y', .82), px=th.get('px', 190), rot=th.get('rot', -.03), stroke=th.get('stroke')), beats=[dict(id='t', i=0, n=0, kind='pause', shot=0, who='', te='', t0=0, t1=9, b0=0, b1=9, cam=th.get('cam'), view=th.get('view'), env=None)], shots=[dict(set=th['set'], tod=th.get('tod'), at=th['at'], props=th.get('props', {}), events=[[0, 9 if e[0] == 'fx' else 0, *e] for e in th.get('do', [])])])
            b, pg, err = page(p, 1920, 1080, 1280, 720); pg.evaluate('([s,t])=>window.boot(s,t)', [dict(te=S['te'], en=S['en'], moral='', cast=S['cast']), tl]); (H / 'dist').mkdir(exist_ok=True); (H / 'dist' / f'{slug}-thumb.jpg').write_bytes(frame(pg, th.get('t', 1.6))); print(err[:3]); return
        D = data(slug, mode); w, h, ow, oh = SIZE[mode]
        if cmd == 'stills':
            ow, oh = (640, 360) if mode == 'long' else (360, 640); b, pg, err = page(p, w, h, ow, oh); pg.evaluate('([s,t])=>window.boot(s,t)', [D['story'], D['tl']]); o = H / 'stills' / f'{slug}-{mode}'; o.mkdir(parents=True, exist_ok=True); t0 = time.time(); ts = []
            for q in D['tl']['beats']:
                L = q['b1'] - q['b0']; ts += [q['b0'] + L * .3, q['b0'] + L * .8] if L > 2.6 else [q['b0'] + L * .6]
            for i, t in enumerate(ts): (o / f'{i:03d}.jpg').write_bytes(frame(pg, t))
            print(slug, mode, len(ts), 'stills', round((time.time() - t0) / len(ts), 2), 's each', 'ERRORS' if err else '', err[:4]); return
        if cmd == 'shot':
            q = float(os.environ.get('Q', '1')); b, pg, err = page(p, int(w * q), int(h * q), int(w * q), int(h * q)); pg.evaluate('([s,t])=>window.boot(s,t)', [D['story'], D['tl']]); o = Path(sys.argv[5]); o.mkdir(parents=True, exist_ok=True)
            for t in sys.argv[4].split(','): (o / f'{slug}-{mode}-{float(t):06.2f}.jpg').write_bytes(frame(pg, float(t)))
            print(err[:4]); return
        k, n = int(sys.argv[4]), int(sys.argv[5]); N = round(D['tl']['dur'] * 24); a, z = N * k // n, N * (k + 1) // n; b, pg, err = page(p, w, h, ow, oh); pg.evaluate('([s,t])=>window.boot(s,t)', [D['story'], D['tl']])
        f = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'image2pipe', '-framerate', '24', '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '14', '-vf', 'scale=in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuv420p', '-r', '24', str(H / 'work' / slug / f'{mode}_{k:02d}.mp4')], stdin=subprocess.PIPE); t0 = time.time()
        for i in range(a, z): f.stdin.write(frame(pg, i / 24))
        f.stdin.close(); f.wait(); print(slug, mode, k, z - a, 'frames', round((time.time() - t0) / max(1, z - a), 3), 's/frame', err[:4])
        if err or f.returncode: sys.exit(1)
if __name__ == '__main__': sys.stdout.reconfigure(encoding='utf-8'); main()

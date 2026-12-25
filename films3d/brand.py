"""python brand.py <out dir> : channel banner (2560x1440, safe middle 1546x423) and profile picture (1024x1024)"""
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright
import render
CAST = dict(c='chunnu', m='munnu', k='chinni', d='dog', a='ammamma')
def still(p, out, w, h, view, at, props, thumb, set_='village', t=1.6, ev=()):
    tl = dict(slug='brand', mode='thumb', fps=24, dur=9, thumb=thumb, beats=[dict(id='t', i=0, n=0, kind='pause', shot=0, who='', te='', t0=0, t1=9, b0=0, b1=9, cam=None, view=view, env=None)], shots=[dict(set=set_, tod='day', at=at, props=props, events=[[0, 9 if e[0] == 'fx' else 0, *e] for e in ev])])
    b, pg, err = render.page(p, w, h, w, h); pg.evaluate('([s,t])=>window.boot(s,t)', [dict(te='', en='', moral='', cast={k: CAST[k] for k in at}), tl]); Path(out).write_bytes(render.frame(pg, t)); print(out, err[:3]); b.close()
if __name__ == '__main__':
    o = Path(sys.argv[1]); o.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        if 'banner' in sys.argv: still(p, o / 'banner_raw.jpg', 2560, 1440, [[0, 1.3, 9.8], [0, .74, 0]], dict(c=[-2.62, .3, '>f', 'cheer', 'laugh'], m=[-1.9, .45, 'f', 'cheer', 'laugh'], k=[2.02, .4, 'f', 'cheer', 'laugh'], d=[2.72, .5, '<f', 'idle', 'happy']), {}, dict(te='చున్ను మున్ను|3D కథలు', x=.5, y=.497, px=86, rot=-.02), ev=[['fx', 'sparkle', [0, 1.9, 0]]])
        if 'avatar' in sys.argv: still(p, o / 'avatar_raw.jpg', 1024, 1024, [[0, 1.02, 2.75], [0, .93, 0]], dict(c=[-.29, .0, 'f', 'idle', 'laugh'], m=[.31, .14, 'f', 'idle', 'laugh']), {}, dict(te=''))

"""python jump.py <slug> <mode>: largest camera move between two frames of the same shot piece (stage pixels, zoom)."""
import json, sys
from pathlib import Path
from playwright.sync_api import sync_playwright
H = Path(__file__).resolve().parent
with sync_playwright() as p:
    g = p.chromium.launch().new_page(); g.goto((H / 'engine/remake.html').as_uri())
    for a in sys.argv[1:]:
        s, m = a.split(':'); J = json.loads((H / f'work/r_{s}/{m}.json').read_text(encoding='utf-8'))
        print(a, g.evaluate('''([o,m])=>{bootR(o,m);let w=[0,0,0,0],P=null,err=0;for(let i=0;i<RT.dur*24;i++){const t=i/24;memo=new Map();const b=beatAt(t),sh=RT.shots[b.shot],sp=autoCam(b,sh),N=sp.length,u=clp((t-b.b0)/(b.b1-b.b0),0,.99999),ci=Math.floor(u*N);window.ENDCARD=b.kind==='end';const c=glide(sh,sp[ci],b,ci,N,u*N-ci),k=b.b0+'/'+ci;if(c.some(x=>typeof x==='number'&&!isFinite(x)))err++;if(P&&P[0]===k){const d=Math.hypot(c[0]-P[1][0],c[1]-P[1][1]);if(d>w[0])w=[Math.round(d),+(c[2]/P[1][2]).toFixed(3),+t.toFixed(1),err]}P=[k,c]}return w}''', [J, m]))

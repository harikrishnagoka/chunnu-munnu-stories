"""Reads a story text file (stories/*.txt) into the dict used by build.py, and checks it. python dsl.py <slug...>
 @ slug | Telugu title | English title | hook | moral          cast c chunnu, m munnu
 thumb set=village tod=day text=.. | at c 0 0 f cheer laugh; ... | pr pot pot 0,0,0 s=1.5 ; .. | do fx coins 0,1,0 ; .. | px=170 y=.86 t=1.6 view=x,y,z>x,y,z
 # hut tod=insidenight mood=magic      a new shot          at id x z face [pose] [emo] [y] ; ...      pr id kind x,y,z s=1.5 hide on=c ; ...
 who: line {s cam=m:c/w look=pot hold=.5 | who verb arg @delay ~dur ^arc ; ...}       title {..}   end {..}   - {dur=1.2 | ..} (no words)"""
import re, sys
from pathlib import Path
H = Path(__file__).resolve().parent
SETS = 'village forest river field market hut palace sky school'.split(); TODS = 'day evening night rain inside insidenight magic'.split(); MOODS = 'day happy sad night sneak magic grand'.split()
POSES = 'idle cheer cry point pointL up lookup lookdown wave hold carry give shock scared think angry akimbo pray bow sit floor sleep fall work stir laugh dance flute pull fly hang frozen'.split(); EMOS = 'happy laugh sad angry shock neutral sly scared'.split()
CAST = 'chunnu munnu chinni ramu ammamma amma nanna trader thief sage king thatha poor teacher devi guard cook cow calf goat dog cat donkey elephant lion monkey parrot crow hen duck sparrow owl'.split()
PROPS = 'pot bigpot coin coins sack lamp flute mirror seedpot plant seed chalk bell stand blanket quilt kite mango basket mangoes boat ladle key clock shoes laddus plate roti book chest ladder axe stick broom cot stove fire magictree goldtree treeface stone sunface moon grow bitter bundle firewood box goldchest silverchest oldbox payasam'.split()
FACES = '> < f b >> << >f <f'.split(); CV = 'at hide show walk run slide fly pose emo face cry size freeze spin shut roll jump y'.split(); PV = 'at to on off hide show size glow float spin ry rz shake'.split(); FX = 'flash shake sparkle burst smoke coins mangoes hearts notes zzz bang ask petals leaves snow rainmud rainmango raincoins swirl rain bees'.split()
num = lambda s: float(s) if re.fullmatch(r'-?\d*\.?\d+', s) else s
def arg(s): return tuple(num(x) for x in s.split(',')) if ',' in s else num(s)
def acts(s):
    out = []
    for a in filter(None, (x.strip() for x in s.split(';'))):
        w = a.split(); dl, du, arc, r = 0, None, None, []
        for x in w[2:]:
            if x[0] == '@' and len(x) > 1: dl = x[1:] if x[-1] in '%d' else float(x[1:])
            elif x[0] == '~': du = float(x[1:])
            elif x[0] == '^': arc = float(x[1:])
            else: r.append(x)
        v = arg(r[0]) if r else {'cry': 1, 'glow': 1, 'float': 1, 'freeze': 1, 'shut': 1, 'shake': 1, 'spin': 1, 'jump': .4}.get(w[1]); e = [w[0], w[1], v, dl, du]; out.append(tuple(e + ([arc] if arc is not None else [])))
    return out
def ats(s):
    d = {}
    for a in filter(None, (x.strip() for x in s.split(';'))):
        w = a.split(); v = [float(w[1]), float(w[2]), w[3] if len(w) > 3 else 'f'] + w[4:6]
        if len(w) > 6: v.append(float(w[6]))
        d[w[0]] = tuple(v)
    return d
def prs(s):
    d = {}
    for a in filter(None, (x.strip() for x in s.split(';'))):
        w = a.split(); o = {}
        for x in w[3:]: k, _, v = x.partition('='); o[k] = num(v) if v else 1
        d[w[0]] = (w[1], tuple(float(x) for x in w[2].split(',')), o)
    return d
def view(s): return tuple(tuple(float(x) for x in p.split(',')) for p in s.split('>'))
def opts(s):
    a, _, b = s.partition('|'); o = {}
    for x in re.findall(r'\S+?="[^"]*"|\S+', a):
        k, _, v = x.partition('='); v = v.strip('"'); o[k] = 1 if not v else v.split('/') if k == 'cam' else view(v) if k == 'view' else v if k in ('look', 'say', 'voice') else float(v)
    if b.strip(): o['do'] = acts(b)
    return o
def parse(f):
    S = dict(shots=[], cast={}); sh = None; txt = Path(f).read_text(encoding='utf-8')
    for ln in txt.splitlines():
        ln = ln.strip()
        if not ln or ln.startswith('//'): continue
        if ln[0] == '@': S.update(zip(('slug', 'te', 'en', 'hook', 'moral'), (x.strip() for x in ln[1:].split('|'))))
        elif ln.startswith('cast '): S['cast'] = dict(x.split() for x in ln[5:].split(','))
        elif ln.startswith('voices '): S['voices'] = dict(x.split() for x in ln[7:].split(','))
        elif ln.startswith('thumb '):
            p = [x.strip() for x in ln[6:].split('||')]; t = dict(x.partition('=')[::2] for x in re.findall(r'\w+=(?:"[^"]*"|\S+)', p[0])); T = {k: v.strip('"') for k, v in t.items()}
            for k in ('px', 'y', 'x', 't', 'rot'):
                if k in T: T[k] = float(T[k])
            if 'view' in T: T['view'] = view(T['view'])
            for q in p[1:]:
                if q.startswith('at '): T['at'] = ats(q[3:])
                if q.startswith('pr '): T['props'] = prs(q[3:])
                if q.startswith('do '): T['do'] = [x[:3] for x in acts(q[3:])]
            S['thumb'] = T
        elif ln[0] == '#': w = ln[1:].split(); sh = dict(set=w[0], at={}, props={}, L=[]); sh.update({k: (float(v) if k == 'tail' else v or 1) for k, _, v in (x.partition('=') for x in w[1:])}); S['shots'].append(sh)
        elif ln.startswith('at '): sh['at'].update(ats(ln[3:]))
        elif ln.startswith('pr '): sh['props'].update(prs(ln[3:]))
        else:
            m = re.match(r'^(title|end|-|\w+:)\s*(.*?)\s*(?:\{(.*)\})?$', ln); assert m, ln; w = m[1].rstrip(':'); sh['L'].append(('' if w == '-' else w, '' if w in ('title', 'end', '-') else m[2], opts(m[3] or '')))
    return S
def check(S):
    E = []; bad = lambda c, *m: None if c else E.append(' '.join(map(str, m)))
    for i in S['cast'].values(): bad(i in CAST, 'cast', i)
    shots = S['shots'] + [dict(S['thumb'], L=[('', '', dict(do=[tuple(list(e) + [0, 0]) for e in S['thumb'].get('do', [])]))])]
    for n, sh in enumerate(shots):
        bad(sh['set'] in SETS, n, 'set', sh['set']); bad(sh.get('tod') in TODS + [None], n, 'tod', sh.get('tod')); bad(sh.get('mood') in MOODS + [None], n, 'mood'); at, pr = dict(sh.get('at', {})), sh.get('props', {}); vis = {k for k in at}
        for k, v in at.items(): bad(k in S['cast'], n, 'who', k); bad(v[2] in FACES or v[2] in at or v[2] in pr, n, 'face', v); bad(len(v) < 4 or v[3] in POSES, n, 'pose', v); bad(len(v) < 5 or v[4] in EMOS, n, 'emo', v)
        for k, v in pr.items(): bad(v[0] in PROPS, n, 'prop', v[0]); bad(k not in S['cast'], n, 'prop id clashes', k); bad('on' not in v[2] or str(v[2]['on']).split(':')[0] in S['cast'], n, 'on', v)
        for l in sh['L']:
            w, te, o = l; bad(w in ('', 'n', 'title', 'end') or w in S['cast'], n, 'speaker', w); bad(w in ('', 'n', 'title', 'end') or w in at or any(e[0] == w and e[1] == 'at' for q in sh['L'] for e in q[2].get('do', [])) or o.get('off'), n, 'speaker not in shot', w, te[:30]); bad(not te or len(te.split()) > 1, n, 'one-word line', te)
            for c in (o.get('cam') or []):
                k, _, a = c.partition(':'); bad(k in 'eWwvVmclhtop', n, 'cam', c); ids = a.split(',') if a else []
                if k == 'p': bad(ids[0] in pr, n, 'cam prop', c)
                else: bad(all(x in at or any(e[0] == x and e[1] == 'at' for q in sh['L'] for e in q[2].get('do', [])) for x in ids) and (k not in 'mclhto' or ids), n, 'cam id', c)
            for e in o.get('do', []):
                if e[0] == 'fx': bad(e[1] in FX, n, 'fx', e); bad(e[1] in 'flash shake petals leaves snow rainmud rainmango raincoins rain'.split() or isinstance(e[2], tuple) or e[2] in at or e[2] in pr or e[2] in S['cast'], n, 'fx place', e)
                elif e[0] in pr: bad(e[1] in PV, n, 'prop verb', e); bad(e[1] not in ('at', 'to') or isinstance(e[2], tuple) and len(e[2]) == 3, n, 'needs x,y,z', e)
                elif e[0] in S['cast']:
                    bad(e[1] in CV, n, 'verb', e); bad(e[1] != 'pose' or e[2] in POSES, n, 'pose', e); bad(e[1] != 'emo' or e[2] in EMOS, n, 'emo', e); bad(e[1] not in ('at', 'walk', 'run', 'slide', 'fly') or isinstance(e[2], tuple), n, 'needs x,z', e); bad(e[1] != 'fly' or len(e[2]) >= 3, n, 'fly x,y,z', e); bad(e[0] in at or any(x[0] == e[0] and x[1] == 'at' for q in sh['L'] for x in q[2].get('do', [])), n, 'not placed', e)
                else: E.append(f'{n} unknown id {e}')
    ln = [l for sh in S['shots'] for l in sh['L'] if l[1]]; st = [l for l in ln if l[2].get('s')]; return E, len(ln), sum(len(l[1]) for l in ln), len(st), sum(len(l[1]) for l in st), max(len(l[1]) for l in ln)
if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    for s in sys.argv[1:] or sorted(p.stem.split('_', 1)[1] for p in (H / 'stories').glob('*.txt')):
        E, n, c, sn, sc, mx = check(parse(next((H / 'stories').glob(f'*_{s}.txt')))); print(s, f'{n} lines ~{c * .075 + n * .4:.0f}s | short {sn} lines ~{sc * .075 + sn * .4:.0f}s | longest {mx}', 'OK' if not E else ''); [print('   !', e) for e in E]

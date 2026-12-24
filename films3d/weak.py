"""python weak.py [slug...] : lines whose heard words differ from the script after ignoring spelling-only differences (long/short vowels, aspirates, అయి/ఐ)"""
import sys, json, re, difflib
from pathlib import Path
import build
sys.stdout.reconfigure(encoding='utf-8')
M = str.maketrans({'ఛ':'చ','థ':'త','ధ':'ద','ఢ':'డ','ఠ':'ట','భ':'బ','ఖ':'క','ఘ':'గ','ఫ':'ప','శ':'స','ష':'స','ణ':'న','ళ':'ల','ఝ':'జ','ఱ':'ర','ా':None,'ీ':'ి','ూ':'ు','ే':'ె','ో':'ొ','ఆ':'అ','ఈ':'ఇ','ఊ':'ఉ','ఏ':'ఎ','ఓ':'ఒ','ం':'న','్':None,'ై':'ి','ౌ':'ు'})
def ph(s): return re.sub(r'[^\u0C00-\u0C7F]+', '', s.replace('అయి', 'ఐ').replace('ఎని', 'ఎని')).translate(M)
def psim(a, b): return difflib.SequenceMatcher(None, ph(a), ph(b), autojunk=False).ratio()
if __name__ == '__main__':
    for s in sys.argv[1:] or [p.name for p in sorted((build.H / 'voice').iterdir())]:
        for x in json.loads((build.H / 'voice' / s / 'check.json').read_text(encoding='utf-8')):
            w, g = ph(x['want']), ph(x['got']); r = psim(x['want'], x['got']); tail = difflib.SequenceMatcher(None, w, g, autojunk=False).get_opcodes(); miss = max([j2 - j1 + i2 - i1 for t, i1, i2, j1, j2 in tail if t != 'equal'] or [0])
            if r < .88 or miss > 5: print(s, x['id'], round(r, 2), miss, '|', x['want'], '|', x['got'], '|', x['voice'])

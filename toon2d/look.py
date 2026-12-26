"""python look.py [names]  -> look/<name>.jpg key frames"""
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright
H = Path(__file__).resolve().parent
with sync_playwright() as p:
    b = p.chromium.launch(); g = b.new_page(viewport={'width': 1920, 'height': 1080}); g.on('pageerror', lambda e: print('ERR', e)); g.goto((H / 'engine/scene.html').as_uri()); g.evaluate('document.fonts.ready')
    for k in sys.argv[1:] or g.evaluate('Object.keys(LOOKS)'):
        g.evaluate('k=>{document.getElementById("s").innerHTML=LOOKS[k]()}', k); g.wait_for_timeout(200); g.screenshot(path=str(H / 'look' / f'{k}.jpg'), type='jpeg', quality=92); print(k)

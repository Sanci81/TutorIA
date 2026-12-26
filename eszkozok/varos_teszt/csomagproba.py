# a KITETT, tömörített csomag betöltése úgy, ahogy az igazi oldal csinálja (HU gép + ES telefon): CSOMAG=1 python3 csomagproba.py
import os; os.environ['CSOMAG'] = '1'
import stub, time
from playwright.sync_api import sync_playwright
stub.indit(8996)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    for c, w, h, m in (('HU', 1100, 620, False), ('ES', 390, 780, True)):
        cx = b.new_context(viewport={'width': w, 'height': h}, is_mobile=m, has_touch=m); pg = cx.new_page(); e = []; ke = []; pg.on('pageerror', lambda x: e.append(str(x)[:400])); pg.on('console', lambda q: e.append(q.text[:300]) if q.type in ('error', 'warning') and 'egyenk' in q.text else None); pg.on('request', lambda r: ke.append(r.url.split('/')[-1]))
        t = time.time(); pg.goto(f'http://127.0.0.1:8996/varos-uj?c={c}&g=4'); pg.wait_for_function('window.READY===true', timeout=150000); print(c, round(time.time() - t, 1), 's', 'csomag:', any('csomag.bin' in k for k in ke), 'külön modul:', sum(k.split('?')[0].endswith('.js') for k in ke), 'változat', pg.evaluate('window.VAROS_V'), 'hibák', e)
        cx.close()
    b.close()

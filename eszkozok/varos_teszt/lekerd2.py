# egy kifejezés kiértékelése a kész városban: python3 lekerd2.py "js" [oldal]
import sys, json
from playwright.sync_api import sync_playwright
import stub
srv = stub.indit(8955)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    pg = b.new_page(viewport={'width': 640, 'height': 360}); pg.on('pageerror', lambda x: print('HIBA', str(x)[:300])); pg.add_init_script('window.FIX=1;'); pg.goto('http://127.0.0.1:8955/' + (sys.argv[2] if len(sys.argv) > 2 else 'varos-uj?c=HU&g=4')); pg.wait_for_function('window.READY===true', timeout=200000)
    print(json.dumps(pg.evaluate(sys.argv[1]), ensure_ascii=False)); b.close()

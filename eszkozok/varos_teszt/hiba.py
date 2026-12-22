import sys, stub
from playwright.sync_api import sync_playwright
srv = stub.indit(8841)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    pg = b.new_page(viewport={'width': 640, 'height': 360}); pg.on('pageerror', lambda x: print('HIBA', str(x)[:900], (x.stack or '')[:900])); pg.on('console', lambda m: print('KONZOL', m.text[:900]) if m.type == 'error' and '404' not in m.text else None); pg.add_init_script('window.FIX=1;'); pg.goto('http://127.0.0.1:8841/' + (sys.argv[1] if len(sys.argv) > 1 else 'varos-uj?c=HU&g=4'))
    try: pg.wait_for_function('window.READY===true', timeout=60000); print('KÉSZ')
    except Exception: print('nem lett kész')
    b.close()

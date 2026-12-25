# melyik modul mennyi időt visz el induláskor: python3 modulido.py  (telefonos nézet, WEB/SABLON környezeti változóval másik változat is mérhető)
import os, json
from playwright.sync_api import sync_playwright
import stub
PORT = int(os.environ.get('PORT', 8995)); srv = stub.indit(PORT)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    cx = b.new_context(viewport={'width': 393, 'height': 780}, device_scale_factor=2, is_mobile=True, has_touch=True); pg = cx.new_page()
    pg.add_init_script("""window._M={};const a=[];const P=a.push.bind(a);a.push=f=>{const n=((new Error()).stack.match(/uj\\/(\\w+)\\.js/)||[])[1]||(document.currentScript&&document.currentScript.dataset.n)||('m'+a.length);return P(function(V){const t=performance.now();const r=f(V);_M[n+a.indexOf(f)]=Math.round(performance.now()-t);return r;})};window.VAROS_MODULOK=a;""")
    pg.goto(f'http://127.0.0.1:{PORT}/varos-uj?c=HU&g=4', wait_until='commit'); pg.wait_for_function('window.READY===true', timeout=400000)
    M = pg.evaluate('_M'); print(sum(M.values()), sorted(M.items(), key=lambda x: -x[1])[:14], round(pg.evaluate('performance.now()'))); b.close()

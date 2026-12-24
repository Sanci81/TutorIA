# a kísérőválasztó képe: python3 kivel.py ki.jpg [oldal] [w h]
import sys, time
from playwright.sync_api import sync_playwright
import stub
stub.indit(8899); OLD = sys.argv[2] if len(sys.argv) > 2 else 'varos-uj?c=HU&g=4'; W, H = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (1280, 720)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    pg = b.new_page(viewport={'width': W, 'height': H}); e = []; pg.on('pageerror', lambda x: e.append('HIBA ' + str(x)[:900])); pg.on('console', lambda m: e.append(m.text[:900]) if m.type == 'error' and '404' not in m.text and 'FAILED' not in m.text else None)
    pg.add_init_script('window.FIX=1;window.KISVAL=1;' + ('window.FIXM=1;' if W != 1280 else '') + 'localStorage.setItem("varosuj_kinezet_1", JSON.stringify({fajta:"fiu",felso:"#e85048",haj:"#5d3a20",bor:"#f0c6a0"}));')
    pg.goto('http://127.0.0.1:8899/' + OLD); pg.wait_for_function('window.READY===true', timeout=200000)
    pg.evaluate("()=>{VAROS.bevezeto(true).catch(e=>{window._bhiba=String(e&&e.stack||e)})}"); time.sleep(.6)
    print(pg.evaluate("()=>{const V=VAROS;const R=V.renderer.render.bind(V.renderer);V.renderer.render=()=>{};for(let i=0;i<14;i++)V.helyette(.05,1000+i*50);V.renderer.render=R;V.renderer.shadowMap.autoUpdate=true;V.helyette(.02,2000);V.helyette(.02,2030);return [window._bhiba||'',[...document.querySelectorAll('.vj-kart')].map(b=>{const r=b.getBoundingClientRect();return [b.textContent,Math.round(r.left),Math.round(r.top),Math.round(r.right),Math.round(r.bottom)]})]}"), e[:4])
    pg.screenshot(path=sys.argv[1], type='jpeg', quality=90); b.close()

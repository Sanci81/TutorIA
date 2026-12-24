import sys, time, json
from playwright.sync_api import sync_playwright
import stub
stub.indit(8898)
JS = open(sys.argv[1]).read()
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    pg = b.new_page(viewport={'width': 800, 'height': 600}); e = []; pg.on('pageerror', lambda x: e.append('HIBA ' + str(x)[:900])); pg.on('console', lambda m: print('LOG', m.text[:600]) if 'DBG' in m.text else None)
    pg.add_init_script("""(()=>{const o=HTMLCanvasElement.prototype.getContext;HTMLCanvasElement.prototype.getContext=function(...a){const g=o.apply(this,a);if(a[0]==='webgl2')window.__gl=g;return g}})()""")
    pg.goto('http://127.0.0.1:8898/uj/varos3d.html'); pg.wait_for_function('window.READY===true', timeout=200000)
    pg.evaluate("""()=>{const V=window.VAROS; window.setIdo(11); window.walkMode&&window.walkMode(); V.jatek.zar&&V.jatek.zar(); V.jatek.tedd(V.homeB.node); document.querySelectorAll('.vj,.vj-lent,.vj-fent,.bal').forEach(q=>q.style.visibility='hidden'); window.__f=()=>{const q=V.fig.position,yy=V.fig.rotation.y+.5; V.camera.position.set(q.x+Math.sin(yy)*2.6,q.y+1.35,q.z+Math.cos(yy)*2.6); V.camera.lookAt(q.x,q.y+1.0,q.z); V.camera.near=.05; V.camera.updateProjectionMatrix(); V.camera.updateMatrixWorld();}; V.szemKam=window.__f;}""")
    time.sleep(8); print(json.dumps(pg.evaluate(JS))[:3000]); time.sleep(2); pg.screenshot(path='/tmp/sz/elo.jpg', type='jpeg', quality=88, timeout=120000); print(e[:3]); b.close()

# élő (nem FIX) kép ugyanabból a szögből, mint a gépén: python3 elo.py ki.jpg [js]
import sys, time
from playwright.sync_api import sync_playwright
import stub
stub.indit(8897)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    pg = b.new_page(viewport={'width': 800, 'height': 600}); e = []; pg.on('pageerror', lambda x: e.append('HIBA ' + str(x)[:900]))
    pg.goto('http://127.0.0.1:8897/uj/varos3d.html'); pg.wait_for_function('window.READY===true', timeout=200000)
    pg.evaluate("""()=>{const V=window.VAROS; window.setIdo(11); window.walkMode&&window.walkMode(); V.jatek.zar&&V.jatek.zar(); V.jatek.tedd(V.homeB.node); document.querySelectorAll('.vj,.vj-lent,.vj-fent,.bal').forEach(q=>q.style.visibility='hidden'); window.__f=()=>{const q=V.fig.position,yy=V.fig.rotation.y+.5; V.camera.position.set(q.x+Math.sin(yy)*2.6,q.y+1.35,q.z+Math.cos(yy)*2.6); V.camera.lookAt(q.x,q.y+1.0,q.z); V.camera.near=.05; V.camera.updateProjectionMatrix(); V.camera.updateMatrixWorld();}; V.szemKam=window.__f;}""")
    time.sleep(12); pg.screenshot(path=sys.argv[1], type='jpeg', quality=88, timeout=120000); print(pg.evaluate('VAROS.minoseg()'), e[:3]); b.close()

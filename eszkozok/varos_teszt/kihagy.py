import sys, time
from playwright.sync_api import sync_playwright
import stub
srv = stub.indit(8794)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    pg = b.new_page(viewport={'width': 640, 'height': 360}); e = []; pg.on('pageerror', lambda x: e.append('HIBA ' + str(x)[:900])); pg.on('console', lambda m: e.append(m.text[:500]) if m.type == 'error' and '404' not in m.text else None)
    pg.goto('http://127.0.0.1:8794/varos-uj?c=ES&g=2'); pg.wait_for_function('window.READY===true', timeout=150000); time.sleep(2); pg.screenshot(path='/tmp/sz/kh_0.jpg', type='jpeg', quality=85)
    pg.evaluate("[...document.querySelectorAll('.vj-p button')].filter(b=>/Listo/.test(b.textContent))[0].click()"); time.sleep(5); pg.screenshot(path='/tmp/sz/kh_1.jpg', type='jpeg', quality=85)
    pg.evaluate("[...document.querySelectorAll('button')].find(b=>/Saltar/.test(b.textContent)).click()"); time.sleep(6); print(pg.evaluate("[(document.querySelector('.vj-p h2')||{}).textContent,VAROS.bevezetoMegy,VAROS.utazik,VAROS.belso.aktiv,VAROS.figP.map(Math.round)]")); pg.screenshot(path='/tmp/sz/kh_2.jpg', type='jpeg', quality=85)
    pg.evaluate("[...document.querySelectorAll('.vj-p button')].find(b=>/Primero miro/.test(b.textContent)).click()"); time.sleep(4); pg.screenshot(path='/tmp/sz/kh_3.jpg', type='jpeg', quality=85)
    pg.reload(); pg.wait_for_function('window.READY===true', timeout=150000); time.sleep(4); print('másodszor:', pg.evaluate("[VAROS.bevezetoMegy,(document.querySelector('.vj-p h2')||{}).textContent]")); print('hibák', e[:5]); b.close()

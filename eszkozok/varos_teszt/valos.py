# valódi futás (FIX nélkül): python3 valos.py oldal mp [w h]
import sys, time, json
from playwright.sync_api import sync_playwright
import stub
srv = stub.indit(8793); OLD = sys.argv[1]; MP = float(sys.argv[2]); W = int(sys.argv[3]) if len(sys.argv) > 3 else 480; MA = int(sys.argv[4]) if len(sys.argv) > 4 else 270
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    pg = b.new_page(viewport={'width': W, 'height': MA}); e = []; pg.on('pageerror', lambda x: e.append('HIBA ' + str(x)[:900])); pg.on('console', lambda m: e.append(m.text[:500]) if m.type == 'error' and '404' not in m.text else None)
    t0 = time.time(); pg.goto('http://127.0.0.1:8793/' + OLD); pg.wait_for_function('window.READY===true', timeout=150000); print('kész', round(time.time() - t0, 1)); time.sleep(2.5)
    print('panel:', pg.evaluate("(document.querySelector('.vj-p h2')||{}).textContent"), 'bevezető:', pg.evaluate("VAROS.bevezetoMegy")); pg.screenshot(path='/tmp/sz/va_0.jpg', type='jpeg', quality=85)
    pg.evaluate("[...document.querySelectorAll('.vj-p button')].filter(b=>/Kész|Listo/.test(b.textContent))[0].click()")
    time.sleep(1.5); print('kísérő:', pg.evaluate("[...document.querySelectorAll('.vj-p .vj-kart')].map(x=>x.textContent)")); pg.screenshot(path='/tmp/sz/va_kis.jpg', type='jpeg', quality=85); pg.evaluate("(document.querySelectorAll('.vj-p .vj-kart')[1]||{click(){}}).click()")
    t0 = time.time(); k = 1; ut = None
    while time.time() - t0 < MP:
        time.sleep(2.5); len(sys.argv) > 5 and pg.evaluate("[...document.querySelectorAll('button')].filter(b=>/Tovább|Siguiente/.test(b.textContent)&&!VAROS.belso.aktiv).forEach(b=>b.click())"); h = pg.evaluate("[VAROS.bevHol, VAROS.bevezetoMegy, VAROS.utazik, !!VAROS.belso.aktiv, (document.querySelector('.vj-p h2')||{}).textContent, VAROS.minoseg&&VAROS.minoseg()]"); 
        if (h[0] or [0])[0] != ut or h[4]: print(round(time.time() - t0), h); ut = (h[0] or [0])[0]
        if h[3] and pg.evaluate("(window._kl||0)<4"):
            pg.screenshot(path='/tmp/sz/va_1.jpg', type='jpeg', quality=85); pg.evaluate("window._kl=(window._kl||0)+1"); print('poggyász: a „Tovább” gomb'); pg.evaluate("[...document.querySelectorAll('button')].find(b=>/Tovább|Siguiente/.test(b.textContent)).click()")
        if h[4] and ('haza' in h[4] or 'casa?' in h[4]): pg.evaluate("[...document.querySelectorAll('.vj-p button')].find(b=>/taxi/i.test(b.textContent)).click()")
        if h[4] and ('itthon' in h[4] or 'en casa' in h[4] or 'Otthon' in h[4]): pg.screenshot(path='/tmp/sz/va_2.jpg', type='jpeg', quality=85); break
        if len(sys.argv) > 5 and h[2] : pg.evaluate("[...document.querySelectorAll('button')].filter(b=>/Ugrás|Ir directo/.test(b.textContent)).forEach(b=>b.click())")
    print('hibák:', e[:6]); b.close()

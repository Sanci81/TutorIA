# a házak és fák helyét előre kiszámoljuk (a telefonon ez több másodperc volna) → web/uj/elore_adat.js
import json
from playwright.sync_api import sync_playwright
import stub
srv = stub.indit(8801)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    pg = b.new_page(); e = []; pg.on('pageerror', lambda x: e.append(str(x)[:300])); pg.add_init_script('window.FIX=1;window.ELORE_NE=1;'); pg.goto('http://127.0.0.1:8801/varos-uj?c=HU&g=4', timeout=180000); pg.wait_for_function('window.READY===true', timeout=180000)
    r = pg.evaluate("()=>{const o=VAROS.elore,k=['ovaros','part','csaladi','lakas'],r=x=>Math.round(x*1000)/1000;return {mag1:o.mag1,mag2:o.mag2,hazak:o.hazak.map(h=>[h.x,h.z,h.w,h.d,h.h,h.r,h.rot].map(r).concat([k.indexOf(h.k),h.flat?1:0])),fak:o.fak.map(p=>p.map(r))}}")
    b.close()
print(len(r['hazak']), 'ház,', len(r['fak']), 'fa', r['mag1'], r['mag2'], e)
open('/tmp/sz/web/uj/elore_adat.js', 'w').write('/* TutorIA Island – a házak és a fák előre kiszámolt helye (eszkozok/varos_teszt/elore.py készíti; ha az úthálózat változik, újra kell futtatni). */\nwindow.ELORE = ' + json.dumps(r, separators=(',', ':')) + ';\nTERV.FELULET = FELULET; window.TERV = TERV;\n')

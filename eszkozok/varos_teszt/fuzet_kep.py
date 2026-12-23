# a Füzetem képei egyszerű és rendes módban, és amit felolvas: python3 fuzet_kep.py
import io
from playwright.sync_api import sync_playwright
from PIL import Image
import stub
srv = stub.indit(8883); ki = []
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    for C, g, W, H in (('HU', 1, 380, 760), ('ES', 2, 380, 760), ('HU', 5, 380, 760), ('ES', 5, 1000, 760)):
        cx = b.new_context(viewport={'width': W, 'height': H}); pg = cx.new_page(); e = []; pg.on('pageerror', lambda x: e.append(str(x)[:300])); pg.add_init_script('window.FIX=1;window.FIXM=1;window.MOBTESZT=1;'); pg.goto(f'http://127.0.0.1:8883/varos-uj?c={C}&g={g}'); pg.wait_for_function('window.READY===true', timeout=200000)
        r = pg.evaluate("""async()=>{const W=VAROS.jatek,J=JATEK;W.zar();const id=Object.keys(J.FEL).filter(i=>W.targyak(i).length);W.A.pecset={};W.A.pecset[id[1]]=W.targyak(id[1]).slice(0,1).map(x=>x.m||x);W.A.pecset[id[4]]=W.targyak(id[4]).map(x=>x.m||x);window.HANGNAPLO=new Set();W.fuzet();await new Promise(r=>setTimeout(r,200));const a=[...HANGNAPLO];const l=document.querySelector('.vj-lapoz .vj-b');HANGNAPLO.clear();if(l&&a.length){l.click();await new Promise(r=>setTimeout(r,200));}const c=[...HANGNAPLO];if(l&&c.length)for(let i=0;i<5&&!document.querySelector('.vj-csill .v');i++)l.click();return [a,c,id.length]}""")
        print(C, g, e, r[2]); print('  1. lap:', r[0]); print('  2. lap:', r[1]); ki.append(Image.open(io.BytesIO(pg.screenshot(type='jpeg', quality=88, timeout=120000)))); cx.close()
    b.close()
c = Image.new('RGB', (sum(k.width for k in ki), 760)); x = 0
for k in ki: c.paste(k, (x, 0)); x += k.width
c.save('/tmp/sz/kk.jpg', quality=88)

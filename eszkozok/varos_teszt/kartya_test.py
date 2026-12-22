import sys, json, io, time
from playwright.sync_api import sync_playwright
from PIL import Image
import stub
srv = stub.indit(8841); ki = []
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    for C, W, H in (('HU', 900, 560), ('ES', 390, 780)):
        cx = b.new_context(viewport={'width': W, 'height': H}); pg = cx.new_page(); e = []; pg.on('pageerror', lambda x: e.append(str(x)[:300])); pg.add_init_script('window.FIX=1;'); pg.goto(f'http://127.0.0.1:8841/varos-uj?c={C}&g=4'); pg.wait_for_function('window.READY===true', timeout=200000)
        pg.evaluate("()=>{const V=VAROS;window.setIdo(11.5);V.jatek.zar();V.kovet||window.walkMode();}")
        for kor in range(4):
            r = pg.evaluate("""async()=>{const V=VAROS,J=V.jatek,id='labor',b=J.EPID[id];if(V.belso.aktiv)await J.kilep();J.tedd(b.node);await V.belso.nyit(id,b);J.zar();V.belso.kep(.05,2000);V.belso.kep(.05,2050);const e=JATEK.FEL[id].find(x=>x.m==='naprendszer'),q=V.belso.terem.pont.find(p=>p.e===e);const kesz=q.kesz;J.targy(id,e);return kesz}"""); time.sleep(.3)
            t = pg.evaluate("()=>[document.querySelector('.vj-p').innerText.replace(/\\n+/g,' | ')]"); print(C, kor, 'kész volt:', r, t); ki.append(Image.open(io.BytesIO(pg.screenshot(type='jpeg', quality=85, timeout=120000))))
            pg.evaluate("()=>{const L=JATEK.FEL.labor.find(x=>x.m==='naprendszer'),I=JATEK.L==='es'?1:0,K=VAROS.jatek.lapok('labor',L);const bt=[...document.querySelectorAll('.vj-p button')].find(b=>K.some(q=>q.k[I][1][q.k[I][2]]===b.textContent.trim()));bt.click()}"); time.sleep(.2); print('   üzenet:', pg.evaluate("()=>[...document.querySelectorAll('.vj-t,.vj-toast')].map(x=>x.textContent).join('/')"), pg.evaluate("JSON.stringify(VAROS.jatek.A.lap)"))
        print(e); cx.close()
    b.close()
h = 420; r = [i.resize((round(i.width * h / i.height), h)) for i in ki]; sor = [r[:4], r[4:]]; W = max(sum(i.width for i in s) for s in sor); c = Image.new('RGB', (W, h * 2), '#fff')
for y, s in enumerate(sor):
    x = 0
    for i in s: c.paste(i, (x, y * h)); x += i.width
c.save('/tmp/sz/kk.jpg', quality=86)

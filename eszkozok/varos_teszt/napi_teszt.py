# napi kis érme és az „előbb tanulás, aztán játék” kapu próbája: python3 napi_teszt.py
import io
from playwright.sync_api import sync_playwright
from PIL import Image
import stub
srv = stub.indit(8884); ki = []
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    for C, g in (('HU', 4), ('ES', 3)):
        stub.ALL['perc'] = 0; stub.ALL['erme'] = 60
        pg = b.new_context(viewport={'width': 390, 'height': 760}).new_page(); e = []; pg.on('pageerror', lambda x: e.append(str(x)[:300])); pg.add_init_script('window.FIX=1;window.FIXM=1;window.MOBTESZT=1;'); pg.goto(f'http://127.0.0.1:8884/varos-uj?c={C}&g={g}'); pg.wait_for_function('window.READY===true', timeout=200000)
        kep = lambda: ki.append(Image.open(io.BytesIO(pg.screenshot(type='jpeg', quality=86, timeout=120000))))
        W = "const W=VAROS.jatek,A=W.A,al=ms=>new Promise(r=>setTimeout(r,ms));"
        r = [pg.evaluate("async()=>{" + W + "W.zar();for(const k in A.lista)A.lista[k]=1;A.felfK=true;W.pecset('var','proba');await al(300);return [W.erme,W.perc,(document.querySelector('.vj-to')||{}).textContent,JSON.stringify(A.napiK)]}")]; kep()
        r.append(pg.evaluate("async()=>{" + W + "const e=JATEK.FEL.stadion.find(x=>x.akcio);const V=VAROS,b=W.EPID.stadion;W.tedd(b.node);await V.belso.nyit('stadion',b);W.zar();const n=[];for(let i=0;i<2;i++){W.targy('stadion',e);await al(60);[...document.querySelectorAll('.vj-p .vj-b')][0].click();await al(200);n.push((document.querySelector('.vj-p')||{}).innerText);if(!i)W.zar();}return n}")); kep()
        stub.ALL['perc'] = 12
        r.append(pg.evaluate("async()=>{" + W + "W.zar();await W.allapot();await al(600);const x=[W.erme,W.perc,(document.querySelector('.vj-to')||{}).textContent];await W.allapot();await al(300);x.push(W.erme);const e=JATEK.FEL.stadion.find(x=>x.akcio);W.targy('stadion',e);await al(60);[...document.querySelectorAll('.vj-p .vj-b')][0].click();await al(200);x.push((document.querySelector('.vj-p')||{}).innerText.slice(0,40));return x}"))
        r.append(pg.evaluate("async()=>{" + W + "const e=JATEK.FEL.stadion.find(x=>x.akcio),o=[];for(let i=0;i<4;i++){W.zar();[...document.querySelectorAll('button')].filter(b=>/Kilépek|Salir/.test(b.textContent)).forEach(b=>b.click());await al(80);W.targy('stadion',e);await al(60);[...document.querySelectorAll('.vj-p .vj-b')][0].click();await al(200);o.push((document.querySelector('.vj-p')||{}).innerText.replace(/\\n/g,' ').slice(0,95));o.push(A.jatszott)}return o}"))
        pg.evaluate("()=>{VAROS.jatek.zar();[...document.querySelectorAll('.vj-lent .vj-g')].find(b=>/Feladataim|tareas/i.test(b.textContent)).click()}"); pg.wait_for_timeout(200); kep()
        for x in r: print(C, x)
        print('hibák', e)
    b.close()
c = Image.new('RGB', (390 * len(ki), 760)); [c.paste(k, (i * 390, 0)) for i, k in enumerate(ki)]; c.save('/tmp/sz/kk.jpg', quality=85)

# lecke utáni ablak képe: python3 utkep.py ki.jpg   (HU gép n=1, HU telefon n=1, ES telefon n=1, ES telefon n=3)
import sys, io, stub
from PIL import Image
from playwright.sync_api import sync_playwright
stub.indit(8993); im = []; e = []
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    for c, w, h, n in (('HU', 900, 780, 1), ('HU', 390, 780, 1), ('ES', 390, 780, 1), ('ES', 390, 780, 3)):
        pg = b.new_page(viewport={'width': w, 'height': h}); pg.on('pageerror', lambda x: e.append(str(x)[:400]))
        pg.add_init_script("window.FIX=1;for(let i=0;i<40;i++)localStorage.setItem('varosuj_kinezet_'+i,JSON.stringify({fajta:'lany',felso:'#f2a22c',haj:'#5d3a20',bor:'#e8b78c'}))"); pg.goto(f'http://127.0.0.1:8993/varos-uj?c={c}&g=4'); pg.wait_for_function('window.READY===true', timeout=90000)
        r = pg.evaluate("n=>{const J=VAROS.jatek,T=J.TARGYAK;J.A.leckeN=n-1;J.utana(T[1]||T[0],10,12);return [T.map(x=>x.v+':'+x.n).join(' | '),J.A.leckeN,[...document.querySelectorAll('.vj-p button,.vj-panel button,button')].filter(x=>x.offsetParent&&/▶️|📚|🎈/.test(x.textContent)).map(x=>x.textContent)]}", n); print(c, w, n, r)
        pg.wait_for_timeout(600); im.append(Image.open(io.BytesIO(pg.screenshot())).convert('RGB'))
        # gombok: a következő lecke tényleg elindul-e, a másik tantárgy lista nyílik-e
        if w == 390 and n == 1:
            pg.evaluate("()=>[...document.querySelectorAll('button')].find(x=>x.offsetParent&&x.textContent.includes('📚')).click()"); pg.wait_for_timeout(500); im.append(Image.open(io.BytesIO(pg.screenshot())).convert('RGB'))
        pg.close()
    b.close()
print('hibák', e); H = max(i.height for i in im); c = Image.new('RGB', (sum(i.width for i in im) + 10 * len(im), H), '#fff'); x = 0
for i in im: c.paste(i, (x, 0)); x += i.width + 10
c.save(sys.argv[1], quality=88); print(c.size)

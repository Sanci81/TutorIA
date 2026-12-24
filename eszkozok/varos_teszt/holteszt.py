# „Hol vagyok?” jelző: közel, messze, szélen, visszatérés (gép + telefon), HU + ES
import io, os, sys
from playwright.sync_api import sync_playwright
from PIL import Image
import stub
srv = stub.indit(8793); im = []
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    for c, w, h in (('HU', 1280, 720), ('ES', 390, 844)):
        pg = b.new_page(viewport={'width': w, 'height': h}); e = []; pg.on('pageerror', lambda x: e.append(str(x)[:300]))
        pg.add_init_script('window.FIX=1;' + ('window.FIXM=1;' if w < h else '') + 'localStorage.setItem("varosuj_kinezet_1", JSON.stringify({fajta:"fiu",felso:"#e85048",haj:"#5d3a20",bor:"#f0c6a0"}));')
        pg.goto(f'http://127.0.0.1:8793/varos-uj?c={c}&g=4'); pg.wait_for_function('window.READY===true', timeout=150000); pg.evaluate('setIdo(14); WARM(10)')
        def kep(js):
            r = pg.evaluate("js=>{eval(js); for(let i=0;i<90;i++){const R=VAROS.renderer.render; if(i<88)VAROS.renderer.render=()=>{}; LEPKOCKA(.05,1000+i*50); VAROS.renderer.render=R;} const q=VAROS.holJel(), g=document.querySelector('.hv-g'); return [q, g.style.display, g.textContent, VAROS.kovet, VAROS.wc.dist]}", js); im.append(Image.open(io.BytesIO(pg.screenshot())).convert('RGB')); print(c, js[:40], r)
        kep('1'); kep('VAROS.wc.want=34'); kep("setView('sziget')"); kep("setView('part')"); pg.click('.hv-g'); kep('1'); print('hibák', e); pg.close()
    b.close()
W = 640; k = [x.resize((W, round(W * x.height / x.width))) if x.width > x.height else x.resize((256, 554)) for x in im]
c = Image.new('RGB', (1920, 360 * 2 + 554)); [c.paste(q, ((i % 3) * 640, (i // 3) * 360)) for i, q in enumerate(k[:5])]; [c.paste(q, (i * 270, 720)) for i, q in enumerate(k[5:])]; c.save('/tmp/sz/kk.jpg', quality=85)

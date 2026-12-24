# esti lefekvés képei: python3 estekep.py [oldal]
import sys, time, io
from playwright.sync_api import sync_playwright
from PIL import Image
import stub
stub.indit(8823); OLD = sys.argv[1] if len(sys.argv) > 1 else 'varos-uj?c=HU&g=4'; im = []
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    pg = b.new_page(viewport={'width': 1280, 'height': 720}); e = []; pg.on('pageerror', lambda x: e.append('HIBA ' + str(x)[:900])); pg.on('console', lambda m: e.append(m.text[:900]) if m.type == 'error' and '404' not in m.text and 'FAILED' not in m.text else None); pg.add_init_script('window.FIX=1;'); pg.goto('http://127.0.0.1:8823/' + OLD); pg.wait_for_function('window.READY===true', timeout=200000)
    KEP = "()=>{const V=VAROS;const R=V.renderer.render.bind(V.renderer);V.renderer.render=()=>{};for(let i=0;i<12;i++)V.belso.kep(.05,1000+i*50);V.renderer.render=R;V.renderer.shadowMap.autoUpdate=true;V.belso.kep(.02,2000);V.belso.kep(.02,2030);}"
    print(pg.evaluate("()=>{setIdo(22.5);return [VAROS.este.keso(),VAROS.este.ajanl()]}")); time.sleep(.3); im.append(Image.open(io.BytesIO(pg.screenshot())))
    pg.evaluate("()=>{window._a=VAROS.este.alvas()}")
    for i in range(80):
        time.sleep(.15); pg.evaluate("()=>{const V=VAROS;if(V.belso.aktiv){const R=V.renderer.render;V.renderer.render=()=>{};for(let i=0;i<4;i++)V.belso.kep(.05,1000+i*50);V.renderer.render=R}}")
        if pg.evaluate("!!document.querySelector('.vj-p')&&/éjszak|noches/.test(document.querySelector('.vj-p').textContent)"): break
    pg.evaluate(KEP); time.sleep(2.2); im.append(Image.open(io.BytesIO(pg.screenshot()))); pg.evaluate("()=>VAROS.este.felkel()"); time.sleep(.8); pg.evaluate(KEP); im.append(Image.open(io.BytesIO(pg.screenshot())))
    pg.evaluate("()=>{VAROS.este.erkezes()}"); time.sleep(.2); im.append(Image.open(io.BytesIO(pg.screenshot()))); print(e[:5]); b.close()
c = Image.new('RGB', (1600, 900)); [c.paste(k.convert('RGB').resize((800, 450)), ((i % 2) * 800, (i // 2) * 450)) for i, k in enumerate(im)]; c.save('/tmp/sz/kk.jpg', quality=90)

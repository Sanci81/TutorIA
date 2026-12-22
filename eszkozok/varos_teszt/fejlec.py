import io
from playwright.sync_api import sync_playwright
from PIL import Image
import stub
srv = stub.indit(8842); ki = []
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    for C, W, H, G in (('ES', 390, 780, 4), ('HU', 360, 640, 1), ('ES', 780, 360, 4)):
        cx = b.new_context(viewport={'width': W, 'height': H}, is_mobile=W < 800, has_touch=W < 800); pg = cx.new_page(); e = []; pg.on('pageerror', lambda x: e.append(str(x)[:300])); pg.add_init_script('window.FIX=1;window.FIXM=1;window.MOBTESZT=1;'); pg.goto(f'http://127.0.0.1:8842/varos-uj?c={C}&g={G}'); pg.wait_for_function('window.READY===true', timeout=200000)
        pg.evaluate("()=>{const V=VAROS;window.setIdo(11.5);V.jatek.zar();V.kovet||window.walkMode();const R=V.renderer.render.bind(V.renderer);V.renderer.render=()=>{};for(let i=0;i<70;i++)LEPKOCKA(.05,1000+i*50);V.renderer.render=R;V.renderer.shadowMap.autoUpdate=true;LEPKOCKA(.02,6000);LEPKOCKA(.02,6020)}"); ki.append(Image.open(io.BytesIO(pg.screenshot(type='jpeg', quality=88, timeout=120000)))); print(C, W, H, e, pg.evaluate("()=>[...document.querySelectorAll('.vj-fent>*,.vj-bal>*,.bal>*')].map(x=>{const r=x.getBoundingClientRect();return [x.textContent.slice(0,18),Math.round(r.left),Math.round(r.top),Math.round(r.right),Math.round(r.bottom)].join(' ')})")); cx.close()
    b.close()
h = 560; r = [i.resize((round(i.width * h / i.height), h)) for i in ki]; c = Image.new('RGB', (sum(i.width for i in r), h), '#fff'); x = 0
for i in r: c.paste(i, (x, 0)); x += i.width
c.save('/tmp/sz/kk.jpg', quality=88)

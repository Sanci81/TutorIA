# valódi mobil-lefutás érintéssel: betöltés → figura → Kész → repülő; képek: mf_*.jpg   python3 mobfut.py w h [c] [lassítás]
import sys, time, io
from playwright.sync_api import sync_playwright
from PIL import Image
import stub
W, H = int(sys.argv[1]), int(sys.argv[2]); C = sys.argv[3] if len(sys.argv) > 3 else 'HU'; R = float(sys.argv[4]) if len(sys.argv) > 4 else 1; srv = stub.indit(8803); ki = []
import os; os.environ['CSOMAG'] = '1'
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    cx = b.new_context(viewport={'width': W, 'height': H}, device_scale_factor=1, is_mobile=True, has_touch=True, user_agent='Mozilla/5.0 (Linux; Android 13; Pixel 7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Mobile Safari/537.36'); pg = cx.new_page(); e = []; pg.on('pageerror', lambda x: e.append(str(x)[:400])); pg.on('console', lambda m: e.append(m.type + ' ' + m.text[:300]) if m.type in ('error', 'warning') and '404' not in m.text and 'GPU stall' not in m.text else None)
    cd = cx.new_cdp_session(pg); cd.send('Emulation.setCPUThrottlingRate', {'rate': R}); pg.add_init_script('window.MOBTESZT=1;')
    def kep(n):
        d = pg.screenshot(type='jpeg', quality=85, timeout=180000); open(f'/tmp/sz/mf_{n}.jpg', 'wb').write(d); ki.append(Image.open(io.BytesIO(d)))
    t = time.time(); pg.goto(f'http://127.0.0.1:8803/varos-uj?c={C}&g=4', timeout=180000); time.sleep(.6); kep('toltes'); pg.wait_for_function('window.READY===true', timeout=240000); print('READY', round(time.time() - t, 1)); pg.wait_for_selector('.vj-p', timeout=60000); time.sleep(1.5); kep('figura')
    q = pg.evaluate("()=>{const b=[...document.querySelectorAll('.vj-p button')].find(b=>/Kész|Listo/.test(b.textContent)),r=b.getBoundingClientRect(),x=r.left+r.width/2,y=r.top+r.height/2,f=document.elementFromPoint(x,y);return {x,y,h:innerHeight,ok:f===b||b.contains(f)}}"); print('Kész gomb:', q)
    pg.evaluate("()=>{window._t0=0;addEventListener('click',()=>{window._t0=performance.now()},true);new MutationObserver(()=>{if(_t0&&!window._t1&&document.querySelector('.vj-varj'))window._t1=performance.now()-_t0}).observe(document.body,{subtree:true,childList:true})}")
    pg.touchscreen.tap(q['x'], q['y']); t = time.time(); kep('kesz1'); pg.wait_for_function('window.VAROS&&VAROS.bevHol&&VAROS.bevHol[1]>.02', timeout=240000); print('gomb válasza', pg.evaluate('window._t1'), 'ms; első jelenet', round(time.time() - t, 1), 's'); time.sleep(1); kep('repulo'); print(e[:5]); b.close()
w = 380; im = [k.resize((w, round(w * k.height / k.width))) for k in ki]; h = max(i.height for i in im); c = Image.new('RGB', (w * len(im), h))
for i, k in enumerate(im): c.paste(k, (i * w, 0))
c.save('/tmp/sz/kk.jpg', quality=87)

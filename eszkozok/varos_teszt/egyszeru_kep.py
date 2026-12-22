import io, time
from playwright.sync_api import sync_playwright
from PIL import Image
import stub
srv = stub.indit(8881); ki = []
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    for C, g, W, H in (('HU', 1, 360, 700), ('ES', 2, 360, 700)):
        cx = b.new_context(viewport={'width': W, 'height': H}, is_mobile=True, has_touch=True, device_scale_factor=1); pg = cx.new_page(); e = []; pg.on('pageerror', lambda x: e.append(str(x)[:300])); pg.add_init_script('window.FIX=1;window.FIXM=1;window.MOBTESZT=1;'); pg.goto(f'http://127.0.0.1:8881/varos-uj?c={C}&g={g}'); pg.wait_for_function('window.READY===true', timeout=200000)
        pg.evaluate("async()=>{const V=VAROS,J=V.jatek;window.setIdo(11.5);J.zar();V.kovet||window.walkMode();const b=J.EPID.muzeum;J.tedd(b.node);await V.belso.nyit('muzeum',b);J.zar();for(let i=0;i<8;i++)V.belso.kep(.05,2000+i*50);}")
        for js in ("J.targy('muzeum',JATEK.FEL.muzeum[0])", "J.A.lap['muzeum/trex']={n:1,nap:''};J.targy('muzeum',JATEK.FEL.muzeum[0])", "J.beszel(J.EPID.konyvtar,'konyvtar',false)", "J.bolt(J.EPID.pekseg,'pekseg')"):
            pg.evaluate("async()=>{const V=VAROS,J=V.jatek;" + js + ";await new Promise(r=>setTimeout(r,90));V.belso.kep(.02,9000)}"); ki.append(Image.open(io.BytesIO(pg.screenshot(type='jpeg', quality=88, timeout=120000))))
        print(C, e); cx.close()
    b.close()
c = Image.new('RGB', (360 * 8, 700)); [c.paste(k.resize((360, 700)), (i * 360, 0)) for i, k in enumerate(ki)]; c.resize((2304, 560)).save('/tmp/sz/kk.jpg', quality=88)

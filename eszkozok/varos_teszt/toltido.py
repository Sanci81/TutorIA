# betöltési idő lassított mobilon, profilozás nélkül: python3 toltido.py [lassítás]
import sys, time, os
os.environ['CSOMAG'] = '1'
from playwright.sync_api import sync_playwright
import stub
R = float(sys.argv[1]) if len(sys.argv) > 1 else 4; srv = stub.indit(8797)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    for i in range(2):
        cx = b.new_context(viewport={'width': 393, 'height': 780}, device_scale_factor=1, is_mobile=True, has_touch=True); pg = cx.new_page(); cd = cx.new_cdp_session(pg); pg.add_init_script('window.MOBTESZT=1;const _t=setInterval(()=>{if(window.READY){window._kesz=performance.now();clearInterval(_t)}},20)'); cd.send('Emulation.setCPUThrottlingRate', {'rate': R}); pg.goto('http://127.0.0.1:8797/varos-uj?c=HU&g=4', timeout=180000); pg.wait_for_function('window._kesz>0', timeout=240000); print('kész', round(pg.evaluate('_kesz') / 1000, 1), 's'); cx.close()
    b.close()

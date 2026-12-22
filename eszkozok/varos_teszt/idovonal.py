# betöltési idővonal (haladás → ms) lassított mobilon
import sys, os
os.environ['CSOMAG'] = '1'
from playwright.sync_api import sync_playwright
import stub
R = float(sys.argv[1]) if len(sys.argv) > 1 else 4; srv = stub.indit(8796)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    cx = b.new_context(viewport={'width': 393, 'height': 780}, device_scale_factor=1, is_mobile=True, has_touch=True); pg = cx.new_page(); cd = cx.new_cdp_session(pg)
    pg.add_init_script("window.MOBTESZT=1;window._L=[];let _T=null;Object.defineProperty(window,'TOLTES',{get:()=>(p=>{_L.push([+(+p).toFixed(3),Math.round(performance.now())]);_T&&_T(p)}),set:f=>{_T=f}});{const M=[];M.push=function(f){const nev=((new Error()).stack.split('\\n')[2]||'').trim().slice(-60);return Array.prototype.push.call(this,async function(V){const a=performance.now();const r=await f(V);_L.push([nev,Math.round(performance.now()),Math.round(performance.now()-a)]);return r})};window.VAROS_MODULOK=M}const _t=setInterval(()=>{if(window.READY){window._kesz=performance.now();clearInterval(_t)}},20)")
    cd.send('Emulation.setCPUThrottlingRate', {'rate': R}); pg.goto('http://127.0.0.1:8796/varos-uj?c=HU&g=4', timeout=180000); pg.wait_for_function('window._kesz>0', timeout=240000); L = pg.evaluate('_L'); e = 0
    for x in L:
        print(str(x[0])[-44:].ljust(46), x[1], '+' + str(x[1] - e)); e = x[1]
    print('READY', round(pg.evaluate('_kesz'))); b.close()

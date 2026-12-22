# betöltés processzoridejének bontása lassított mobilon: python3 toltmer.py [lassítás] [hány sor]
import json, sys, time
from playwright.sync_api import sync_playwright
import stub
R = float(sys.argv[1]) if len(sys.argv) > 1 else 4; N = int(sys.argv[2]) if len(sys.argv) > 2 else 45; srv = stub.indit(8798)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    cx = b.new_context(viewport={'width': 393, 'height': 780}, device_scale_factor=1, is_mobile=True, has_touch=True); pg = cx.new_page(); e = []; pg.on('pageerror', lambda x: e.append(str(x)[:300])); cd = cx.new_cdp_session(pg)
    pg.add_init_script("window.MOBTESZT=1;{const M=[],T=window._MT=[];M.push=function(f){const nev=((new Error()).stack.split('\\n')[2]||'').split('/').pop().split('?')[0].split(':')[0];return Array.prototype.push.call(this,async function(V){const a=performance.now();const r=await f(V);T.push([nev,Math.round(performance.now()-a)]);return r})};window.VAROS_MODULOK=M}")
    cd.send('Emulation.setCPUThrottlingRate', {'rate': R}); cd.send('Profiler.enable'); cd.send('Profiler.setSamplingInterval', {'interval': 2000}); cd.send('Profiler.start')
    t = time.time(); pg.goto('http://127.0.0.1:8798/varos-uj?c=HU&g=4', timeout=180000); pg.wait_for_function('window.READY===true', timeout=240000); print('READY', round(time.time() - t, 1), 's (valós)')
    pr = cd.send('Profiler.stop')['profile']; print('modulok ms:', ', '.join(f'{a} {b}' for a, b in sorted(pg.evaluate('_MT'), key=lambda x: -x[1])))
    nd = {n['id']: n for n in pr['nodes']}; szul = {}; ossz = {}; sajat = {}; dt = pr['timeDeltas']
    for n in pr['nodes']:
        for c in n.get('children', []): szul[c] = n['id']
    kul = lambda f: (f['functionName'] or '(névtelen)') + ' ' + f['url'].split('/')[-1].split('?')[0] + ':' + str(f['lineNumber'] + 1) + ':' + str(f['columnNumber'])
    for i, s in enumerate(pr['samples']):
        volt = set(); q = s; k = kul(nd[s]['callFrame']); sajat[k] = sajat.get(k, 0) + dt[i]
        while q:
            k = kul(nd[q]['callFrame'])
            if k not in volt: volt.add(k); ossz[k] = ossz.get(k, 0) + dt[i]
            q = szul.get(q)
    print('ÖSSZES'); [print('  ', round(v / 1000), k) for k, v in sorted(ossz.items(), key=lambda x: -x[1])[:N]]; print('SAJÁT'); [print('  ', round(v / 1000), k) for k, v in sorted(sajat.items(), key=lambda x: -x[1])[:22]]; print(e[:3]); b.close()

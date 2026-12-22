# képkockánkénti processzoridő lassított mobilon, rajzolás nélkül: python3 kocka.py [lassítás] [js előtte] [másodperc]
import json, sys, time
from playwright.sync_api import sync_playwright
import stub
R = float(sys.argv[1]) if len(sys.argv) > 1 else 4; EL = sys.argv[2] if len(sys.argv) > 2 else ''; S = float(sys.argv[3]) if len(sys.argv) > 3 else 6; srv = stub.indit(8802)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    cx = b.new_context(viewport={'width': 393, 'height': 780}, device_scale_factor=1, is_mobile=True, has_touch=True); pg = cx.new_page(); e = []; pg.on('pageerror', lambda x: e.append(str(x)[:300])); cd = cx.new_cdp_session(pg)
    pg.add_init_script("window.FIX=1;window.FIXM=1;window.MOBTESZT=1;{const P=WebGL2RenderingContext.prototype;window._dc=0;for(const k of ['drawElements','drawArrays','drawElementsInstanced','drawArraysInstanced','drawRangeElements']){const o=P[k];P[k]=function(){window._dc++;if(window._NEMRAJZ)return;return o.apply(this,arguments)}}}")
    pg.goto('http://127.0.0.1:8802/varos-uj?c=HU&g=4&f=lany', timeout=180000); pg.wait_for_function('window.READY===true', timeout=180000)
    pg.evaluate("()=>{window._NEMRAJZ=1;document.querySelectorAll('.vj-p').forEach(x=>x.remove());window.walkMode();}"); 
    if EL: print(pg.evaluate('(async()=>{' + EL + '})()'))
    pg.evaluate("()=>{for(let i=0;i<40;i++)window.LEPKOCKA(1/30,performance.now())}"); cd.send('Emulation.setCPUThrottlingRate', {'rate': R}); cd.send('Profiler.enable'); cd.send('Profiler.setSamplingInterval', {'interval': 1000}); cd.send('Profiler.start')
    r = pg.evaluate("(S)=>{const t0=performance.now();let n=0,m=0;const d0=_dc;while(performance.now()-t0<S*1000){const a=performance.now();window.LEPKOCKA(1/30,a);m=Math.max(m,performance.now()-a);n++}return {ms:(performance.now()-t0)/n,max:m,rajzhivas:(_dc-d0)/n,n,tri:VAROS.renderer.info.render.triangles,prog:VAROS.renderer.info.programs.length,geo:VAROS.renderer.info.memory}}", S)
    pr = cd.send('Profiler.stop')['profile']; print(json.dumps(r)); nd = {n['id']: n for n in pr['nodes']}; se = {}; dt = pr['timeDeltas']; os_ = {}; szul = {}
    for n in pr['nodes']:
        for c in n.get('children', []): szul[c] = n['id']
    for i, s in enumerate(pr['samples']):
        f = nd[s]['callFrame']; g = lambda f: (f['functionName'] or '(névtelen)') + ' ' + f['url'].split('/')[-1].split('?')[0] + ':' + str(f['lineNumber'] + 1) + ':' + str(f['columnNumber']); se[g(f)] = se.get(g(f), 0) + dt[i]; volt = set(); q = s
        while q:
            k = g(nd[q]['callFrame'])
            if k not in volt: volt.add(k); os_[k] = os_.get(k, 0) + dt[i]
            q = szul.get(q)
    N = r['n']; print('SAJÁT ms/kocka:'); [print('  ', round(v / 1000 / N, 2), k) for k, v in sorted(se.items(), key=lambda x: -x[1])[:16]]; print('ÖSSZES ms/kocka:'); [print('  ', round(v / 1000 / N, 2), k) for k, v in sorted(os_.items(), key=lambda x: -x[1])[:34]]; print(e[:3]); b.close()

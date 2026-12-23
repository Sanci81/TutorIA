# mobilos terhelés több helyen: háromszög, rajzhívás, processzoridő (4× lassítva, rajzolás nélkül)   python3 mobmer.py [lassítás]
import json, sys
from playwright.sync_api import sync_playwright
import stub
R = float(sys.argv[1]) if len(sys.argv) > 1 else 4; srv = stub.indit(8804)
H = [['otthon', 875, 545], ['kereszt', 700, 395], ['óváros', 345, 235], ['strand', 175, 452], ['könyvtár', 415, 450], ['buszpálya', 569, 415], ['körforg', 330, 468], ['hiper', 714, 690], ['park', 470, 219], ['állatkert', 0, 'allatkert'], ['stadion', 0, 'stadion'], ['mozi', 0, 'mozi']]
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    cx = b.new_context(viewport={'width': 393, 'height': 780}, device_scale_factor=1, is_mobile=True, has_touch=True); pg = cx.new_page(); e = []; pg.on('pageerror', lambda x: e.append(str(x)[:300])); cd = cx.new_cdp_session(pg)
    pg.add_init_script("window.FIX=1;window.FIXM=1;window.MOBTESZT=1;{const P=WebGL2RenderingContext.prototype;for(const k of ['drawElements','drawArrays','drawElementsInstanced','drawArraysInstanced','drawRangeElements']){const o=P[k];P[k]=function(){if(window._NEMRAJZ)return;return o.apply(this,arguments)}}}")
    pg.goto('http://127.0.0.1:8804/varos-uj?c=HU&g=4&f=lany', timeout=180000); pg.wait_for_function('window.READY===true', timeout=180000)
    pg.evaluate("()=>{window._NEMRAJZ=1;document.querySelectorAll('.vj-p').forEach(x=>x.remove());window.setIdo(11.5);window.walkMode();}")
    for n, x, z in H:
        pg.evaluate("([x,z])=>{const V=VAROS;let b=0,bd=1e9;if(typeof z==='string'){const q=V.jatek.EPID[z];V.jatek.tedd(q.node);V.lodFriss&&V.lodFriss();V.nagyFriss&&V.nagyFriss();for(let i=0;i<30;i++)window.LEPKOCKA(1/30,performance.now());return}V.G.walk.nodes.forEach((n,i)=>{const d=Math.hypot(n[0]-x,n[1]-z);if(d<bd){bd=d;b=i;}});V.jatek.tedd(b);V.lodFriss&&V.lodFriss();V.nagyFriss&&V.nagyFriss();for(let i=0;i<30;i++)window.LEPKOCKA(1/30,performance.now())}", [x, z])
        cd.send('Emulation.setCPUThrottlingRate', {'rate': R})
        r = pg.evaluate("()=>{const L=[];for(let i=0;i<60;i++){const a=performance.now();window.LEPKOCKA(1/30,a);L.push(performance.now()-a)}L.sort((a,b)=>a-b);const t=VAROS.renderer.info.render;return [L[30].toFixed(1),L[56].toFixed(1),t.triangles,t.calls]}"); cd.send('Emulation.setCPUThrottlingRate', {'rate': 1})
        print(n.ljust(10), 'ms közép/95%:', r[0], r[1], ' háromszög:', r[2], ' hívás:', r[3], e[:2])
    for t in ('allatkert', 'stadion', 'mozi', 'otthon', 'repter'):
        r = pg.evaluate("async t=>{const V=VAROS,b=t==='otthon'?V.homeB:V.jatek.EPID[t]||{nev:'Repülőtér',p:[0,0],rot:0,node:V.homeB.node};await V.belso.nyit(t,b);V.jatek.zar();const L=[];for(let i=0;i<30;i++){const a=performance.now();V.belso.kep(1/30,a);L.push(performance.now()-a)}L.sort((a,b)=>a-b);const q=V.renderer.info.render;const r=[L[15].toFixed(1),q.triangles,q.calls];V.belso.zar();return r}", t); print('belül', t.ljust(10), 'ms (lassítás nélkül):', r[0], ' háromszög:', r[1], ' hívás:', r[2], e[:2])
    b.close()

# buszra szállás képekben: python3 buszfel.py [oldal] honnan hová
import sys, base64, io
from playwright.sync_api import sync_playwright
from PIL import Image
import stub
srv = stub.indit(8816); OLD = sys.argv[1] if len(sys.argv) > 1 else 'varos-uj?c=HU&g=4'; TOL = sys.argv[2] if len(sys.argv) > 2 else 'otthon'; IG = sys.argv[3] if len(sys.argv) > 3 else 'konyvtar'; ki = []
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    pg = b.new_page(viewport={'width': 1000, 'height': 580}); e = []; pg.on('pageerror', lambda x: e.append('HIBA ' + str(x)[:900])); pg.add_init_script('window.FIX=1;'); pg.goto('http://127.0.0.1:8816/' + OLD); pg.wait_for_function('window.READY===true', timeout=200000)
    print('hibák', e[:3])
    pg.evaluate("""async ([t,i])=>{const V=VAROS,Q=V.jatek;Q.zar();window.setIdo(11.5);V.kovet||window.walkMode();const a=t==='otthon'?V.homeB:Q.EPID[t],b=i==='otthon'?V.homeB:Q.EPID[i];Q.tedd(a.node);const R=V.renderer.render.bind(V.renderer);window._R=R;V.renderer.render=()=>{};await V.utazas('busz',b,Q.tedd);window._o=0;}""", [TOL, IG])
    # lép, amíg a busz meg nem jön, közben fényképez
    def lep(n, dt=.05): return pg.evaluate("""([n,dt])=>{const V=VAROS;let o=window._now||2000;for(let i=0;i<n;i++){o+=dt*1000;LEPKOCKA(dt,o);}window._now=o;return [V.rejtJarmu===undefined?-1:V.rejtJarmu,V.ules&&V.ules.klip,V.figP.map(x=>+x.toFixed(1)),V.buszVege?1:0]}""", [n, dt])
    def kep(nev):
        d = pg.evaluate("""()=>{const V=VAROS;V.renderer.render=window._R;V.renderer.shadowMap.autoUpdate=true;let o=(window._now||2000);LEPKOCKA(.02,o+20);LEPKOCKA(.02,o+40);window._now=o+40;const d=document.getElementById('c').toDataURL('image/jpeg',.92);V.renderer.render=()=>{};return d}"""); ki.append(Image.open(io.BytesIO(base64.b64decode(d.split(',')[1])))); print(nev, len(ki), e[:2])
    print(lep(20)); kep('vár')
    for i in range(400):
        r = lep(10, .05)
        if r[0] >= 0: break
    print(i, r); kep('megjött')
    for k in range(9): print(lep(20)); kep(str(k))
    b.close()
w = 660; r = [i.resize((w, round(w * i.height / i.width))) for i in ki]; h = r[0].height; c = Image.new('RGB', (w * 3, h * ((len(r) + 2) // 3)))
for i, k in enumerate(r): c.paste(k, ((i % 3) * w, (i // 3) * h))
c.save('/tmp/sz/kk.jpg', quality=88)

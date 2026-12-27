# belső képek a helyszínről: python3 bent.py otthon '[["név",[kam]|null,[cél]|null,"js",lépés],…]' [oldal] [w h]   (env: MOBIL=1, KI, PORT, ORA)
import sys, json, base64, io, os
from playwright.sync_api import sync_playwright
from PIL import Image
import stub
PORT = int(os.environ.get('PORT', 8825)); srv = stub.indit(PORT); ki = []
ID = sys.argv[1]; import re; L = json.loads(re.sub(r'(?<=[\[,\s])(-?)\.(\d)', r'\g<1>0.\2', sys.argv[2])); OLD = sys.argv[3] if len(sys.argv) > 3 else 'varos-uj?c=HU&g=4'; W, H = (int(sys.argv[4]), int(sys.argv[5])) if len(sys.argv) > 5 else (1100, 620)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    MOB = os.environ.get('MOBIL')
    pg = b.new_context(viewport={'width': W, 'height': H}, device_scale_factor=2, is_mobile=True, has_touch=True).new_page() if MOB else b.new_page(viewport={'width': W, 'height': H}); e = []; pg.on('pageerror', lambda x: e.append('HIBA ' + str(x)[:900])); pg.on('console', lambda m: e.append(m.text[:1200]) if m.type == 'error' and '404' not in m.text else None); pg.add_init_script('window.FIX=1;' + ('window.MOBTESZT=1;' if MOB else '')); pg.goto(f'http://127.0.0.1:{PORT}/' + OLD); pg.wait_for_function('window.READY===true', timeout=200000)
    r = pg.evaluate("""async ([id,o])=>{const V=VAROS,J=V.jatek;window.setIdo(o);J.zar&&J.zar();window.walkMode&&window.walkMode();const b=J.EPID[id]||J.EPID.var;J.tedd(b.node===undefined?b.kapu:b.node);const R=V.renderer.render.bind(V.renderer);V.renderer.render=()=>{};for(let i=0;i<6;i++)LEPKOCKA(.05,1000+i*50);V.renderer.render=R;V.renderer.shadowMap.autoUpdate=true;V.lodFriss&&V.lodFriss();V.nagyFriss&&V.nagyFriss();LEPKOCKA(.03,1400);LEPKOCKA(.03,1450);const t0=performance.now();await V.belso.nyit(id,b);window.BLEP=n=>{const R=V.renderer.render.bind(V.renderer);V.renderer.render=()=>{};for(let i=0;i<n-2;i++)V.belso.kep(.05,2000+i*50);V.renderer.render=R;V.belso.kep(.02,9000);V.belso.kep(.02,9020);};return Math.round(performance.now()-t0)}""", [ID, float(os.environ.get('ORA', 11.5))])
    print('belépés', r, 'ms; hibák', e[:4])
    for q in L:
        n, kam, cel = q[:3]; js = q[3] if len(q) > 3 else ''; lep = q[4] if len(q) > 4 else 12
        try: r = pg.evaluate("""async ([k,c,js,n])=>{const K=VAROS.belso.K;let ki=null;K.nezet=k?[k,c]:null;if(js)ki=await eval('(async()=>{'+js+'})()');BLEP(n);const t=VAROS.renderer.info.render;return [document.getElementById('c').toDataURL('image/jpeg',.92),t.triangles,t.calls,ki,[K.p[0].toFixed(2),K.p[1].toFixed(2),(K.y||0).toFixed(2)]]}""", [kam, cel, js, lep])
        except Exception as x: print(n, 'HIBA', str(x)[:600]); continue
        im = Image.open(io.BytesIO(base64.b64decode(r[0].split(',')[1]))).convert('RGB'); ki.append(im); im.save(f'/tmp/sz/ki_{n}.jpg', quality=90); print(n, r[1:], e[:3]); e.clear()
    b.close()
w = 800; r = [i.resize((w, round(w * i.height / i.width))) for i in ki]; h = r[0].height; c = Image.new('RGB', (w * (2 if len(r) > 1 else 1), h * ((len(r) + 1) // 2)))
for i, k in enumerate(r): c.paste(k, ((i % 2) * w, (i // 2) * h))
c.save(os.environ.get('KI', '/tmp/sz/kk.jpg'), quality=88)

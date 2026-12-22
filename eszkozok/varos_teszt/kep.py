# python3 kep.py '[["nev","js (await is lehet)",{nézet}|"oldal"|null], ...]' [oldal] [szélesség] [magasság]
import os, base64, sys, json, threading, functools, http.server, time
from playwright.sync_api import sync_playwright
from PIL import Image
import io
OLD = sys.argv[2] if len(sys.argv) > 2 else 'uj/varos3d.html'; SZ = int(sys.argv[3]) if len(sys.argv) > 3 else 1280; MA = int(sys.argv[4]) if len(sys.argv) > 4 else 720
import stub
srv = stub.indit(8790)
lep = json.loads(sys.argv[1]); ki = []
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    MOB = os.environ.get('MOBIL')
    pg = b.new_context(viewport={'width': SZ, 'height': MA}, device_scale_factor=float(os.environ.get('DPR', '2')), is_mobile=True, has_touch=True).new_page() if MOB else b.new_page(viewport={'width': SZ, 'height': MA}); MOB and pg.add_init_script('window.MOBTESZT=1;window.FIXM=1;')
    if os.environ.get('INIT'): pg.add_init_script(os.environ['INIT'])
    e = []; pg.on('pageerror', lambda x: e.append('HIBA ' + str(x)[:600])); pg.on('console', lambda m: e.append(m.text[:500]) if m.type == 'error' and '404' not in m.text else None)
    pg.add_init_script('window.FIX=1; window.BE=async(id,n)=>{const J=VAROS.jatek;J.zar();await VAROS.belso.nyit(id,J.EPID[id]);const K=VAROS.belso.K;K.p=(VAROS.belso.terem.D.be||[0,1]).slice();VAROS.belso.menj(K.p[0]+.01,K.p[1]);if(K.ut)K.p=K.ut[K.ut.length-1].slice();K.ut=null;K.yaw=Math.PI;for(let i=0;i<(n||8);i++)VAROS.belso.kep(.05,1000+i*50);return VAROS.renderer.info.render.triangles}'); t = time.time(); pg.goto('http://127.0.0.1:8790/' + OLD)
    try: pg.wait_for_function('window.READY===true', timeout=150000)
    except Exception as x: print('NEM TÖLTÖTT BE', str(x)[:200])
    print('betöltés', round(time.time() - t, 1), 's', e[:6]); pg.evaluate('window.WARM && WARM(120)')
    for nev, js, v in lep:
        try:
            if js: r = pg.evaluate('(async()=>{' + js + '})()'); r is not None and print(nev, json.dumps(r, ensure_ascii=False)[:1500])
            if v is None: continue
            if v == 'oldal': d = pg.screenshot(type='jpeg', quality=88, timeout=120000)
            elif v == 'vaszon': d = base64.b64decode(pg.evaluate("document.getElementById('c').toDataURL('image/jpeg',.9)").split(',')[1])
            else: d = base64.b64decode(pg.evaluate('v=>SHOT(v, v.lep||2)', v).split(',')[1])
            open(f'/tmp/sz/ki_{nev}.jpg', 'wb').write(d); ki.append((nev, Image.open(io.BytesIO(d))))
        except Exception as x: print(nev, 'HIBA', str(x)[:700])
    if e: print('hibák:', e[:8])
    b.close()
if ki:
    n = len(ki); o = 1 if n == 1 else 2; w = 1500 if n == 1 else 800; im = [k.resize((w, round(w * k.height / k.width))) for _, k in ki]; h = max(i.height for i in im); c = Image.new('RGB', (w * o, h * ((n + o - 1) // o)))
    for i, k in enumerate(im): c.paste(k, ((i % o) * w, (i // o) * h))
    c.save('/tmp/sz/kk.jpg', quality=87)

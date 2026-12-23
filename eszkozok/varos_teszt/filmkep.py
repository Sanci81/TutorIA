# filmkockák: python3 filmkep.py naprendszer[:0,3] [u1,u2] ; KI=…
import sys, json, base64, io, os
from playwright.sync_api import sync_playwright
from PIL import Image
import stub
PORT = int(os.environ.get('PORT', 8841)); srv = stub.indit(PORT); U = [float(x) for x in (sys.argv[2] if len(sys.argv) > 2 else '.25,.85').split(',')]
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    pg = b.new_page(viewport={'width': 960, 'height': 440}); e = []; pg.on('pageerror', lambda x: e.append('HIBA ' + str(x)[:900])); pg.on('console', lambda m: e.append(m.text[:1200]) if m.type == 'error' and '404' not in m.text else None); pg.add_init_script('window.FIX=1;' + ('window.MOBTESZT=1;' if os.environ.get('MOBIL') else '')); pg.goto(f'http://127.0.0.1:{PORT}/varos-uj?c=HU&g=4'); pg.wait_for_function('window.READY===true', timeout=200000)
    for a in sys.argv[1].split('+'):
        n, _, j = a.partition(':'); ki = []
        t = pg.evaluate("id=>{const t=performance.now();window.P=VAROS.vetito(id);return [Math.round(performance.now()-t),P.db]}", n); L = [int(x) for x in j.split(',')] if j else range(t[1]); print(n, 'épül', t[0], 'ms, jelenet', t[1], e[:3])
        for i in L:
            for u in U:
                r = pg.evaluate("""([i,u])=>{const R=VAROS.renderer;P.ugor(i,0);for(let k=0;k<4;k++)P.lep(.05,1);P.ugor(i,u);P.lep(.03,1);P.lep(.03,1);P.lep(.03,1);R.shadowMap.autoUpdate=true;R.setRenderTarget(null);R.render(P.S.sc,P.S.kam);return [document.getElementById('c').toDataURL('image/jpeg',.92),R.info.render.triangles,R.info.render.calls]}""", [i, u]); im = Image.open(io.BytesIO(base64.b64decode(r[0].split(',')[1]))).convert('RGB'); ki.append(im); print(i, u, r[1:], e[:2]); e.clear()
        w = 640; h = round(w * 440 / 960); c = Image.new('RGB', (w * 3, h * ((len(ki) + 2) // 3)))
        for q, k in enumerate(ki): c.paste(k.resize((w, h)), ((q % 3) * w, (q // 3) * h)); k.save(f'/tmp/sz2/film_{n}_{L[q // len(U)]}_{q % len(U)}.jpg', quality=90)
        c.save(f'/tmp/sz2/film_{n}.jpg', quality=86)
    b.close()

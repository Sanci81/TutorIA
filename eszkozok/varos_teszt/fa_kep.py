# a távoli fák képe: python3 fa_kep.py → web/uj/fa_adat.js  (4 × 3 csempe, a V.FAKEPEK sorrendjében)
import json, base64, io, numpy as np
from playwright.sync_api import sync_playwright
from PIL import Image, ImageFilter
import stub
stub.indit(8822); T = 256; NAGY = 1024
JS = """async ([tip,mg,m,bg,N])=>{const V=VAROS,T=V.THREE,R=V.renderer;R.setPixelRatio(1);R.setSize(N,N,false);R.toneMapping=T.NoToneMapping;const sc=new T.Scene();sc.background=new T.Color(bg);sc.add(new T.HemisphereLight('#ffffff','#8f9a78',1.45));const l=new T.DirectionalLight('#fffaf0',2.35);l.position.set(-4,11,8);l.castShadow=true;l.shadow.mapSize.set(2048,2048);Object.assign(l.shadow.camera,{left:-6,right:6,top:8,bottom:-6,near:.5,far:30});l.shadow.normalBias=.03;l.shadow.radius=4;sc.add(l);const g=new T.Mesh(V.faG(tip,mg,1.25),V.faAnyag());g.castShadow=g.receiveShadow=true;sc.add(g);const cam=new T.OrthographicCamera(-m/2,m/2,.94*m,-.06*m,.1,60);cam.position.set(0,2.2,20);cam.lookAt(0,0,0);R.render(sc,cam);return R.domElement.toDataURL('image/png')}"""
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    pg = b.new_page(viewport={'width': 1100, 'height': 1100}); e = []; pg.on('pageerror', lambda x: e.append(str(x)[:600])); pg.on('console', lambda m: e.append(m.text[:900]) if m.type == 'error' and '404' not in m.text else None); pg.add_init_script('window.FIX=1;'); pg.goto('http://127.0.0.1:8822/varos-uj?c=HU&g=4'); pg.wait_for_function('window.READY===true', timeout=150000)
    L = pg.evaluate('VAROS.FAKEPEK'); AT = np.zeros((T * 3, T * 4, 4), np.uint8)
    for i, (tip, mg, m) in enumerate(L):
        A = [np.asarray(Image.open(io.BytesIO(base64.b64decode(pg.evaluate(JS, [tip, mg, m, bg, NAGY]).split(',')[1]))).convert('RGB')).astype(np.float32) / 255 for bg in ('#000000', '#ffffff')]
        a = np.clip(1 - (A[1] - A[0]).mean(-1), 0, 1); c = A[0]; k = NAGY // T; f = lambda x: x.reshape(T, k, T, k, -1).mean((1, 3)); a2 = f(a[..., None]); c2 = f(c) / np.maximum(a2, 1e-3)  # előre szorzott szín visszaosztva
        # a szín kiterjesztése az átlátszó részre, hogy a szélek ne sötétedjenek
        w = (a2 > .25).astype(np.float32); s = c2 * w; q = w.copy(); kit = c2 * w
        for _ in range(24):
            s2 = s.copy(); q2 = q.copy()
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)): s2 += np.roll(s, (dy, dx), (0, 1)); q2 += np.roll(q, (dy, dx), (0, 1))
            uj = np.where(q > 0, s / np.maximum(q, 1e-6), s2 / np.maximum(q2, 1e-6)); q = (q2 > 0).astype(np.float32); s = uj * q
        a3 = np.clip(a2 * 1.25, 0, 1); o = np.concatenate([np.clip(s, 0, 1), a3], -1); y, x = (i // 4) * T, (i % 4) * T; AT[y:y + T, x:x + T] = np.round(o * 255); print(tip, mg, 'lefedés', round(float(a2.mean()), 3), 'szín', np.round((s * a3).sum((0, 1)) / a3.sum(), 2))
    print(e[:3]); b.close()
im = Image.fromarray(AT); f = io.BytesIO(); im.save(f, 'WEBP', quality=82, method=6, alpha_quality=80, exact=True); d = f.getvalue(); open('/tmp/sz/web/uj/fa_adat.js', 'w').write("/* TutorIA Island – a távoli fák képei (a saját 3D fáinkról készült felvétel; készíti: eszkozok/varos_teszt/fa_kep.py) */\nwindow.FA_KEP = 'data:image/webp;base64," + base64.b64encode(d).decode() + "';\n"); print('KB', len(d) // 1024)
bg = Image.new('RGBA', im.size, (120, 170, 220, 255)); bg.alpha_composite(im); bg.convert('RGB').save('/tmp/sz/kk.jpg', quality=92)

# a bevezető megállított képei: python3 bevfilm.py "1:.5,2:.8,…" [mod] [oldal] [w] [h]
import base64, sys, json, time, io
from playwright.sync_api import sync_playwright
from PIL import Image
import stub, os
PORT = int(os.environ.get('PORT', 8791)); KI = os.environ.get('KI', '/tmp/sz/kk.jpg'); srv = stub.indit(PORT); P = [(int(a), float(b)) for a, b in (x.split(':') for x in sys.argv[1].split(','))]; mod = sys.argv[2] if len(sys.argv) > 2 else 'taxi'; OLD = sys.argv[3] if len(sys.argv) > 3 else 'varos-uj?c=HU&g=4'; W = int(sys.argv[4]) if len(sys.argv) > 4 else 1280; MA = int(sys.argv[5]) if len(sys.argv) > 5 else 720
ki = []
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    pg = b.new_page(viewport={'width': W, 'height': MA}); e = []; pg.on('pageerror', lambda x: e.append('HIBA ' + str(x)[:900])); pg.on('console', lambda m: e.append(m.text[:900]) if m.type == 'error' and '404' not in m.text else None)
    pg.add_init_script(('window.FIXM=1;' if W < MA or W != 1280 else '') + 'window.FIX=1; window.KISERO="%s"; localStorage.setItem("varosuj_kinezet_1", JSON.stringify({fajta:"fiu",felso:"#3a9ad9",haj:"#1c1410",bor:"#c98d5e",kisero:"%s"})); localStorage.setItem("varosuj_kinezet_0", localStorage.getItem("varosuj_kinezet_1"));' % ((os.environ.get("KISERO","nagyi"),)*2))
    pg.goto(f'http://127.0.0.1:{PORT}/' + OLD); pg.wait_for_function('window.READY===true', timeout=150000); pg.evaluate('window.WARM && WARM(60)')
    pg.evaluate("""mod=>{window._bevMod=mod;window._bp=VAROS.bevezeto(true).then(()=>{window._bkesz=1}).catch(e=>{window._bhiba=String(e&&e.stack||e)});
      window.UGRIK=async n=>{const V=VAROS;for(let i=0;i<4000;i++){const h=V.bevHol||[0,0];if(h[0]>=n)return;if(V._bevRes&&V.belso.aktiv&&!window._bk){window._bk=1;V._bevRes();}const R=V.renderer.render;V.renderer.render=()=>{};if(V.helyette)V.helyette(.5,1000+i*50);V.renderer.render=R;await new Promise(r=>setTimeout(r,1));}};window.ODA=async(n,u)=>{const V=VAROS;const t0=performance.now();const kep=()=>new Promise(r=>setTimeout(r,0));let L=null;const R=V.renderer.render.bind(V.renderer);
        for(let i=0;i<20000;i++){ if(window._bhiba)return 'HIBA '+window._bhiba; if(window._bkesz)return 'KÉSZ'; const h=V.bevHol||[0,0]; if(h[0]>n||(h[0]===n&&h[1]>=u))return JSON.stringify(h); if(performance.now()-t0>150000)return 'IDŐ '+JSON.stringify(h);
          if(V._bevRes&&V.belso.aktiv&&!window._bk){ if(n===100){for(let k=0;k<30;k++)V.belso.kep(.05,1000+k*50);return 'poggyász'} window._bk=1; V._bevRes(); }
          const kozel=h[0]===n&&u-h[1]<.06; V.renderer.render=(h[0]===n&&u-h[1]<.12)?R:()=>{}; if(V.helyette)V.helyette(kozel?.03:.1,1000+i*50); V.renderer.render=R; await kep(); } return 'vége'}; }""", mod)
    if P[0][0] > 1 and P[0][0] != 100: pg.evaluate('n=>UGRIK(n)', P[0][0])
    for n, u in P:
        t = time.time(); r = pg.evaluate('a=>ODA(a[0],a[1])', [n, u]); print(n, u, r, round(time.time() - t, 1), 's'); d = base64.b64decode(pg.evaluate("(()=>{const V=VAROS;V.helyette&&V.helyette(.001,5000);return document.getElementById('c').toDataURL('image/jpeg',.9)})()").split(',')[1]) if n != 100 else pg.screenshot(type='jpeg', quality=88); ki.append(Image.open(io.BytesIO(d))); 
        if e: print('hibák:', e[:5]); e.clear()
    b.close()
o, w = (2, 800) if W > MA else (5, 320); im = [k.resize((w, round(w * k.height / k.width))) for k in ki]; h = max(i.height for i in im); c = Image.new('RGB', (w * o, h * ((len(im) + o - 1) // o)))
for i, k in enumerate(im): c.paste(k, ((i % o) * w, (i // o) * h))
c.save(KI, quality=87)

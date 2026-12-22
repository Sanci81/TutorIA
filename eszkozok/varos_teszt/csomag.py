# a poggyászos jelenet virtuális órával: python3 csomag.py [oldal] [w h]
import sys, json, time, io, base64
from playwright.sync_api import sync_playwright
from PIL import Image
import stub
srv = stub.indit(8794); OLD = sys.argv[1] if len(sys.argv) > 1 else 'uj/varos3d.html'; W = int(sys.argv[2]) if len(sys.argv) > 2 else 1280; MA = int(sys.argv[3]) if len(sys.argv) > 3 else 720; ki = []
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    pg = b.new_page(viewport={'width': W, 'height': MA}); e = []; pg.on('pageerror', lambda x: e.append('HIBA ' + str(x)[:900])); pg.on('console', lambda m: e.append(m.text[:900]) if m.type == 'error' and '404' not in m.text else None)
    pg.add_init_script('window.FIX=1; localStorage.setItem("varosuj_kinezet_1", JSON.stringify({fajta:"fiu",felso:"#e85048",haj:"#5d3a20",bor:"#f0c6a0"})); localStorage.setItem("varosuj_kinezet_0", localStorage.getItem("varosuj_kinezet_1")); { const r=performance.now.bind(performance); window.__vt=null; performance.now=()=>window.__vt===null?r():window.__vt; }')
    pg.goto('http://127.0.0.1:8794/' + OLD); pg.wait_for_function('window.READY===true', timeout=150000); pg.evaluate('window.WARM && WARM(40)')
    pg.evaluate("""()=>{ window.FIX=0; const V=VAROS; window._bp=V.bevezeto(true).then(()=>{window._bkesz=1}).catch(e=>{window._bhiba=String(e&&e.stack||e)});
      window.HALL=async()=>{const R=V.renderer.render;for(let i=0;i<6000&&!V.belso.aktiv&&!window._bhiba;i++){V.renderer.render=()=>{};if(V.helyette)V.helyette(.5,1000+i*50);V.renderer.render=R;await new Promise(r=>setTimeout(r,1));}window.__vt=100000;return window._bhiba||'terem'};
      window.LEPJ=async mp=>{const R=V.renderer.render.bind(V.renderer),n=Math.round(mp/.05);for(let i=0;i<n;i++){window.__vt+=50;V.renderer.render=i<n-1?()=>{}:R;if(V.belso.aktiv)V.belso.kep(.05,window.__vt);if(i%3===0)await new Promise(r=>setTimeout(r,2));}V.renderer.render=R;await new Promise(r=>setTimeout(r,90));return window._bhiba||[V.belso.K.p.map(x=>+x.toFixed(2)),V.belso.K.klip,!!V.belso.K.nezet]}; }""")
    print(pg.evaluate('HALL()')); time.sleep(.7)
    def kep(n): ki.append((n, Image.open(io.BytesIO(pg.screenshot(type='jpeg', quality=88, timeout=120000)))))
    for mp, nev in ((3.3, "felrak"), (2.6, "keres")): print(nev, pg.evaluate('m=>LEPJ(m)', mp)); kep(nev)
    pg.evaluate("[...document.querySelectorAll('button')].find(b=>/Tovább|Siguiente/.test(b.textContent)).click()")
    for mp, nev in ((4.0, "megy"), (4.0, "var"), (4.0, "var2"), (2.0, "var3"), (2.0, "var4"), (14, "kijarat")): print(nev, pg.evaluate('m=>LEPJ(m)', mp)); kep(nev)
    print('hibák:', e[:6]); b.close()
o = 2; w = 800; im = [k.resize((w, round(w * k.height / k.width))) for _, k in ki]; h = max(i.height for i in im); c = Image.new('RGB', (w * o, h * ((len(im) + 1) // 2)))
for i, k in enumerate(im): c.paste(k, ((i % o) * w, (i // o) * h))
c.save('/tmp/sz/kk.jpg', quality=86)

# a poggyászcsarnok valódi lefolyása: python3 csarnok.py [kisero]
import base64, sys, json, time, io, os
from playwright.sync_api import sync_playwright
from PIL import Image
import stub
PORT = int(os.environ.get('PORT', 8791)); srv = stub.indit(PORT)
import re
OLD = 'varos-uj?c=HU&g=4'
print(OLD)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    pg = b.new_page(viewport={'width': 1280, 'height': 720}); e = []; pg.on('pageerror', lambda x: e.append('HIBA ' + str(x)[:900]))
    pg.add_init_script('window.FIX=1; window.VARJ5=900; localStorage.setItem("varosuj_kinezet_1", JSON.stringify({fajta:"fiu",felso:"#e85048",haj:"#5d3a20",bor:"#f0c6a0",kisero:"%s"}));' % (sys.argv[1] if len(sys.argv) > 1 else 'apa'))
    pg.goto(f'http://127.0.0.1:{PORT}/' + OLD); pg.wait_for_function('window.READY===true', timeout=150000); pg.evaluate('window.WARM && WARM(60)')
    pg.evaluate("""()=>{window._bevMod='taxi';VAROS.bevezeto(true).catch(e=>{window._bhiba=String(e&&e.stack||e)});
      window.UGRIK=async ()=>{const V=VAROS,R=V.renderer.render;for(let i=0;i<9000;i++){ if(V.belso.aktiv){return 'bent '+i} if(window._bhiba)return window._bhiba; V.renderer.render=()=>{}; if(V.helyette)V.helyette(.1,1000+i*50); V.renderer.render=R; await new Promise(r=>setTimeout(r,0)); } return 'vége'};
      window.LEP=async n=>{const V=VAROS;const R=V.renderer.render;for(let i=0;i<n;i++){window._it=(window._it||0)+1;if(!window._pn){window._pn=performance.now();performance.now=()=>window._pn+window._it*50;}V.renderer.render=i<n-1?()=>{}:R;V.belso.kep(.05,1000+window._it*50);V.renderer.render=R;await new Promise(r=>setTimeout(r,50));}
        const k=V.belso.aktiv; return JSON.stringify({p:V.belso.K&&V.belso.K.p, f:(document.querySelector('.felirat,#felirat')||{}).textContent})}; }""")
    print(pg.evaluate('UGRIK()')); im = []; pg.evaluate('LEP(60)'); pg.evaluate('window.FIX=0'); pg.get_by_text('Tovább').click()
    for _ in range(int(os.environ.get('KI', 0))): pg.evaluate('LEP(25)')
    if os.environ.get('LEV'):
        for _ in range(400):
            pg.evaluate('LEP(2)')
            if pg.evaluate('!!VAROS._atm'): break
    for k in range(int(os.environ.get('N', 10))):
        t = time.time(); r = pg.evaluate('LEP(%s)' % os.environ.get('L', '28')); im.append(Image.open(io.BytesIO(pg.screenshot()))); print(k, r, round(time.time() - t, 1), e[:3]); e.clear()
        if pg.evaluate('!VAROS.belso.aktiv'): break
    b.close()
c = Image.new('RGB', (1600, 450 * ((len(im) + 1) // 2)))
for i, k in enumerate(im): c.paste(k.convert('RGB').resize((800, 450)), ((i % 2) * 800, (i // 2) * 450))
c.save('/tmp/sz/kk.jpg', quality=85)

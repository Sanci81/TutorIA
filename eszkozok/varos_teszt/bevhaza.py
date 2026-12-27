# a bevezető teljes végigjátszása rajzolás nélkül, a végén képernyőkép: python3 bevvege.py taxi|busz oldal [w h]
import sys, json, time, io
from playwright.sync_api import sync_playwright
import stub
srv = stub.indit(8794); mod = sys.argv[1]; OLD = sys.argv[2]; W = int(sys.argv[3]) if len(sys.argv) > 3 else 1280; MA = int(sys.argv[4]) if len(sys.argv) > 4 else 720; KEP = sys.argv[5] if len(sys.argv) > 5 else 'bv'
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    pg = b.new_page(viewport={'width': W, 'height': MA}); e = []; pg.on('pageerror', lambda x: e.append('HIBA ' + str(x)[:900])); pg.on('console', lambda m: e.append(m.text[:900]) if m.type == 'error' and '404' not in m.text else None)
    pg.add_init_script('window.FIX=1; window._bevTeljes=1;window.HAZABE=1;window.AJTOPROBA=1;')
    pg.goto('http://127.0.0.1:8794/' + OLD); pg.wait_for_function('window.READY===true', timeout=150000); pg.evaluate('window.WARM && WARM(60)')
    pg.evaluate("""mod=>{window._bevMod=mod;window._bp=VAROS.bevezeto(false).then(()=>{window._bkesz=1}).catch(e=>{window._bhiba=String(e&&e.stack||e)})}""", mod)
    time.sleep(.5); pg.screenshot(path='/tmp/sz/%s_0.jpg' % KEP, type='jpeg', quality=85)   # „Ki vagyok?”
    print('választó:', pg.evaluate("[...document.querySelectorAll('.vj-p button')].map(b=>b.textContent).slice(0,30)"))
    pg.evaluate("[...document.querySelectorAll('.vj-p button')].filter(b=>/Lány|Chica/.test(b.textContent))[0].click()"); time.sleep(.2); pg.evaluate("[...document.querySelectorAll('.vj-p button')].filter(b=>/Kész|Listo/.test(b.textContent))[0].click()")
    r = pg.evaluate("""async()=>{const V=VAROS,t0=performance.now(),R=V.renderer.render.bind(V.renderer),L=[];let ut=0,h0=0,i=0,varos=0;V.renderer.render=()=>{};const wait=()=>new Promise(r=>setTimeout(r,0));
      while(!window._bkesz&&!window._bhiba&&performance.now()-t0<400000){i++;const h=V.bevHol||[0,0];if(h[0]!==h0){h0=h[0];L.push(h0)}if(V._bevRes&&V.belso.aktiv&&!window._bk){window._bk=1;L.push('poggyász: '+(document.querySelector('.vj[style*=bottom]')||{}).textContent);V._bevRes()}
        if(V.helyette)V.helyette(.1,1000+i*50);else{varos+=.1;for(let k=0;k<3;k++)V.F.step(.1);V.updatePlayer(.1);V.updateDyn();V.lepes.forEach(f=>f(.1,performance.now()));V.applyCam(.1)}await wait()}
      V.renderer.render=R;return {jelenetek:L,hiba:window._bhiba||null,kesz:!!window._bkesz,varosban:Math.round(varos),hol:V.figP.map(Math.round),otthon:V.G.walk.nodes[V.homeB.node].map(Math.round)}}""")
    print(json.dumps(r, ensure_ascii=False)); time.sleep(.6)
    pg.evaluate("()=>{const V=VAROS;V.belso.aktiv?[1,2,3,4,5,6].forEach(i=>V.belso.kep(.1,90000+i*100)):SHOT({follow:1},3)}"); pg.screenshot(path='/tmp/sz/%s_1.jpg' % KEP, type='jpeg', quality=85); print('bev jelző:', pg.evaluate("VAROS.jatek.A.bev"), pg.evaluate("JSON.stringify([VAROS.belso.aktiv,(VAROS.belso.terem||{}).id,VAROS.belso.K.p,VAROS.belso.K.foglalt,(document.querySelector('.vj-p')||{}).innerText])"), 'hibák:', e[:5]); b.close()

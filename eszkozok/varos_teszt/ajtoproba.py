# AJTÓPRÓBA: minden épületnél megnézi, hogy a gyerek a nyitott ajtón át megy-e be és jön-e ki: python3 ajtoproba.py [épületek vesszővel | mind] [oldal] ; kép: /tmp/sz/kk.jpg
import sys, json, base64, io, os
from playwright.sync_api import sync_playwright
from PIL import Image
import stub
PORT = int(os.environ.get('PORT', 8835)); srv = stub.indit(PORT); W = sys.argv[1] if len(sys.argv) > 1 else 'mind'; OLD = sys.argv[2] if len(sys.argv) > 2 else 'varos-uj?c=HU&g=4'
JS = """async ([id,kep])=>{const V=VAROS,o=V.AJTOLISTA.find(o=>o.id===id),b=o.b;V.jatek.tedd(b.node);V.ules=null;V.friss();const R=V.renderer.render.bind(V.renderer);const nema=()=>{};let T=(window._T||5000);const lep=(n,r)=>{for(let i=0;i<n;i++){V.renderer.render=(r&&i===n-1)?R:nema;T+=50;LEPKOCKA(.05,T)}V.renderer.render=R};V.renderer.shadowMap.autoUpdate=true;
 V.lodFriss&&V.lodFriss();V.nagyFriss&&V.nagyFriss();if(id==='allatkert'&&V.zooBetolt)await V.zooBetolt();lep(12);
 const hol=()=>{const g=o.g,X=V.figP[0]-g.position.x,Z=V.figP[1]-g.position.z,c=Math.cos(o.rot),s=Math.sin(o.rot);return [X*c-Z*s,X*s+Z*c]};
 const el=hol();const ut=[],kepek=[];const megy=async(p,irany)=>{let kesz=0;p.then(()=>{kesz=1});let atm=null,n=0,e0=hol();while(!kesz&&n<420){lep(1);n++;const h=hol();if((e0[1]-o.zp)*(h[1]-o.zp)<=0&&!atm&&e0[1]!==h[1]){atm=[+h[0].toFixed(2),+o.ny.toFixed(2),+(V.figY||0).toFixed(2)];if(kep){V.renderer.render=R;T+=1;LEPKOCKA(.001,T);kepek.push(document.getElementById('c').toDataURL('image/jpeg',.85))}}e0=h;if(n%8===0)await 0;await Promise.resolve()}return [atm,n]};
 const be=await megy(V.ajtonBe(b),1);V.ajtonBentVan(o);lep(2);const kip=V.ajtonKiAll(b);lep(1);const ki=await megy(kip,-1);const v=hol();window._T=T;return {id,el:el.map(x=>+x.toFixed(1)),ajto:[o.a.x,o.a.w,+o.zp.toFixed(2),o.a.t],be,ki,veg:v.map(x=>+x.toFixed(1)),kepek}}"""
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist']); pg = b.new_page(viewport={'width': 800, 'height': 450}); pg.on('pageerror', lambda e: print('HIBA', str(e)[:300])); pg.add_init_script('window.FIX=1;window.AJTOPROBA=1;'); pg.goto(f'http://127.0.0.1:{PORT}/' + OLD); pg.wait_for_function('window.READY===true', timeout=200000); pg.evaluate("()=>{window.setIdo(11.5);window.walkMode();document.querySelectorAll('.vj-lent,.vj-fent,.bal,.vj').forEach(q=>q.style.visibility='hidden')}")
    ids = pg.evaluate("()=>VAROS.AJTOLISTA.map(o=>o.id)") if W == 'mind' else W.split(','); K = []; rossz = 0
    for i in ids:
        r = pg.evaluate(JS, [i, os.environ.get('KEP', '1') == '1']); K += [Image.open(io.BytesIO(base64.b64decode(x.split(',')[1]))).resize((400, 225)) for x in r.pop('kepek')]
        def jo(m): return m and m[0] and abs(m[0][0] - r['ajto'][0]) < r['ajto'][1] / 2 - .15 and (r['ajto'][3] == 'nyitott' or m[0][1] > .5)
        ok = jo(r['be']) and jo(r['ki']); rossz += not ok; print('JÓ   ' if ok else 'ROSSZ', r)
    b.close(); print('AJTÓK:', len(ids), 'rossz:', rossz)
    if K:
        n = 4; M = Image.new('RGB', (n * 400, 225 * ((len(K) + n - 1) // n))); [M.paste(k, (i % n * 400, i // n * 225)) for i, k in enumerate(K)]; M.save(os.environ.get('KI', '/tmp/sz/kk.jpg'), quality=86)

# minden évfolyam minden tantárgya elindul-e a városból (HU 1–8, ES 1–6): python3 ora_proba.py
import json, sys, time
from playwright.sync_api import sync_playwright
import stub
srv = stub.indit(8861); T = json.load(open('/tmp/sz/targyak.json')); csak = sys.argv[1:] or list(T); rossz = []
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    for k in csak:
        C, g = k[:2], int(k[2:]); cfg = {'be': True, 'childId': 1, 'curr': C, 'grade': g, 'figura': 'fiu', 'egyszeru': g <= 2, 'csakHang': g == 1, 'subjects': T[k], 'chatBase': '/children/1/chat', 'allapot': '/children/1/varos-uj/allapot', 'vasarlas': '/children/1/varos-uj/vasarlas', 'kartyabolt': '/k', 'album': '/a', 'arak': {}, 'erme': 50, 'perc': 3}
        pg = b.new_page(viewport={'width': 900, 'height': 560}); e = []; pg.on('pageerror', lambda x: e.append(str(x)[:300])); url = []
        pg.route('**/children/1/chat*', lambda r: (url.append(r.request.url), r.fulfill(status=200, content_type='text/html', body='<h1>ÓRA</h1>'))[1]); pg.route('**/children/1/varos-uj/allapot', lambda r: r.fulfill(status=200, content_type='application/json', body='{"ok":true,"erme":52,"perc":9}'))
        pg.add_init_script('window.FIX=1;Object.defineProperty(window,"VAROS_CFG",{get:()=>_VC,set(){}});const _VC=' + json.dumps(cfg)); pg.goto(f'http://127.0.0.1:8861/varos-uj?c={C}&g={g}'); pg.wait_for_function('window.READY===true', timeout=200000)
        r = pg.evaluate("""async()=>{const V=VAROS,W=V.jatek,o=[];const al=ms=>new Promise(r=>setTimeout(r,ms));window.setIdo(11.5);W.zar();V.kovet||window.walkMode();for(const tg of W.TARGYAK){const hol=tg.b.filter(x=>W.EPID[x]);const nyv=V.nyitva?hol.filter(x=>{const n=V.nyitva(x);return !n||n[0]||W.orak(x).length}):hol;const b=W.EPID[hol[0]];
          // a valódi úton: megszólítjuk a tanítót, és a gombokra kattintunk
          let ok='';if(b){V.celOra=tg;W.beszel(b,hol[0],false);await al(60);if(V.egyszeru){const k=document.querySelector('.vj-nagyb');k&&k.click();await al(60);if(tg.ny){const n=document.querySelector('.vj-kart');n&&n.click();await al(30)}}else{const sor=[...document.querySelectorAll('.vj-p .vj-t')].find(x=>x.textContent.includes(tg.n));if(!sor){ok='nincs sor: '+[...document.querySelectorAll('.vj-p .vj-t span')].map(x=>x.textContent)}else{let k=[...sor.querySelectorAll('button')][0];k&&k.click();await al(30);if(tg.ny){k=[...sor.querySelectorAll('button')][0];k&&k.click();await al(30)}}}}
          const f=document.querySelector('.vj-ora iframe'),u=f?f.getAttribute('src'):null;o.push([tg.v,tg.n,hol,u,ok]);if(window._oraVege){await window._oraVege();window._oraVege=null}W.zar();}return [o,V.egyszeru,JATEK.L]}""")
        db = 0
        for v, n, hol, u, ok in r[0]:
            jo = u and u.startswith('/children/1/chat?subject=' + v) and 'mode=voice' in u; db += bool(jo)
            if not jo or not hol: rossz.append((k, v, n, hol, u, ok))
        print(k, 'nyelv', r[2], 'egyszerű' if r[1] else '', f'{db}/{len(T[k])} óra elindul', 'pl.', r[0][-1][3], e[:2]); pg.close()
    b.close()
print('HIBÁS:', rossz)

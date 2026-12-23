# minden belső tér, a gyerek három helyen (elöl balra, középen, elöl jobbra), kamera a saját szabálya szerint: python3 korbe.py id,id|mind [oldal]
import sys, json, base64, io, os
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw
import stub
PORT = int(os.environ.get('PORT', 8831)); srv = stub.indit(PORT); OLD = sys.argv[2] if len(sys.argv) > 2 else 'varos-uj?c=HU&g=4'; KI = os.environ.get('KI', '/tmp/sz2/korbe')
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    pg = b.new_page(viewport={'width': 520, 'height': 300}); e = []; pg.on('pageerror', lambda x: e.append('HIBA ' + str(x)[:300])); pg.add_init_script('window.FIX=1;'); pg.goto(f'http://127.0.0.1:{PORT}/' + OLD); pg.wait_for_function('window.READY===true', timeout=200000)
    ids = [] if sys.argv[1] == 'mind' else sys.argv[1].split(',')
    if not ids: ids = pg.evaluate("()=>Object.keys(VAROS.jatek.EPID)")
    print(len(ids), ids); lap = []
    for ID in ids:
        try:
            r = pg.evaluate("""async (id)=>{const V=VAROS,J=V.jatek,ki=[];J.zar&&J.zar();const b=J.EPID[id];if(!b)return 'nincs épület';J.tedd(b.node===undefined?b.kapu:b.node);const R0=V.renderer.render.bind(V.renderer);await V.belso.nyit(id,b);const R=V.belso.R||null,K=V.belso.K;const w=V.belso.terem?[V.belso.terem.w,V.belso.terem.d]:null;const el=[[-.36,.40],[0,.1],[.36,.40]];const M=w||[10,8];const kor=n=>{V.renderer.render=()=>{};for(let i=0;i<n;i++)V.belso.kep(.05,2000+i*50);V.renderer.render=R0;V.belso.kep(.02,9000);V.belso.kep(.02,9020);};
              for(const [a,c] of el){K.ut=null;K.p=[a*M[0],c*M[1]];K.cy=a<0?-.7:a>0?.7:0;K.nezet=null;kor(30);ki.push(document.getElementById('c').toDataURL('image/jpeg',.85));}
              K.p=[0,.1*M[1]];K.cy=Math.PI;kor(30);ki.push(document.getElementById('c').toDataURL('image/jpeg',.85));
              V.belso.zar();return [ki,M];}""", ID)
        except Exception as x: print(ID, 'HIBA', str(x)[:300]); continue
        if isinstance(r, str): print(ID, r); continue
        im = Image.new('RGB', (520 * 4, 300)); [im.paste(Image.open(io.BytesIO(base64.b64decode(k.split(',')[1]))), (i * 520, 0)) for i, k in enumerate(r[0])]; ImageDraw.Draw(im).text((8, 4), ID + ' ' + str(r[1]), fill='red'); lap.append(im); print(ID, r[1], e[:2]); e.clear()
    b.close()
N = 7
for k in range(0, len(lap), N):
    s = lap[k:k + N]; o = Image.new('RGB', (2080, 300 * len(s))); [o.paste(x, (0, 300 * i)) for i, x in enumerate(s)]; o = o.resize((1600, round(1600 * o.height / 2080))); o.save(f'{KI}_{k // N}.jpg', quality=85)

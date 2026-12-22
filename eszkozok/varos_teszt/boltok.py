# termek körbenézve + vásárlás: python3 boltok.py '{"pekseg":["csiga"],"bank":null}' [oldal]  -> kk.jpg (soronként: belépve | körben | átadás)
import sys, json, base64, io, os, time
from playwright.sync_api import sync_playwright
from PIL import Image
import stub
PORT = int(os.environ.get('PORT', 8827)); srv = stub.indit(PORT); ki = []
L = json.loads(sys.argv[1]); OLD = sys.argv[2] if len(sys.argv) > 2 else 'varos-uj?c=HU&g=4'
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    pg = b.new_page(viewport={'width': 1000, 'height': 560}); e = []; pg.on('pageerror', lambda x: e.append('HIBA ' + str(x)[:900])); pg.add_init_script('window.FIX=1;'); pg.goto(f'http://127.0.0.1:{PORT}/' + OLD); pg.wait_for_function('window.READY===true', timeout=200000)
    pg.evaluate("()=>{const V=VAROS;window.setIdo(11.5);V.jatek.zar();V.kovet||window.walkMode();window.BLEP=n=>{const R=V.renderer.render.bind(V.renderer);V.renderer.render=()=>{};for(let i=0;i<n-2;i++)V.belso.kep(.05,2000+i*50);V.renderer.render=R;V.belso.kep(.02,9000);V.belso.kep(.02,9020);}}")
    def foto(js, n):
        r = pg.evaluate("""async ([js,n])=>{if(js)await eval('(async()=>{'+js+'})()');BLEP(n);const t=VAROS.renderer.info.render;return [document.getElementById('c').toDataURL('image/jpeg',.9),t.triangles,t.calls]}""", [js, n]); ki.append(Image.open(io.BytesIO(base64.b64decode(r[0].split(',')[1]))).convert('RGB')); return r[1:]
    for ID, aru in L.items():
        t = time.time()
        try:
            r = pg.evaluate("""async id=>{const V=VAROS,J=V.jatek,b=id==='otthon'?V.homeB:J.EPID[id];if(V.belso.aktiv)await J.kilep();J.tedd(b.node===undefined?b.kapu:b.node);const R=V.renderer.render.bind(V.renderer);V.renderer.render=()=>{};for(let i=0;i<6;i++)LEPKOCKA(.05,1000+i*50);V.renderer.render=R;V.renderer.shadowMap.autoUpdate=true;V.lodFriss&&V.lodFriss();V.nagyFriss&&V.nagyFriss();LEPKOCKA(.03,1400);LEPKOCKA(.03,1450);await V.belso.nyit(id,b);J.zar&&J.zar();return V.belso.terem.arus?1:0}""", ID)
            a = foto('', 40); c = foto("const K=VAROS.belso.K,R=VAROS.belso.terem;K.nezet=[[R.w*.40,Math.min(R.D?R.D.bel||3:3,3.4),R.d*.44],[-R.w*.16,.9,-R.d*.16]]", 20); v = None
            if aru: v = foto("window.VASART=1;VAROS.belso.K.nezet=null;VAROS.vasarlas(%s,[],'%s',()=>{});for(let i=0;i<500&&VAROS.belso.K.klip!=='ad';i++)VAROS.belso.kep(.05,3000+i*50)" % (json.dumps([[q, 1] for q in aru]), ID), int(os.environ.get("LEP", 132)))
            else: v = foto("const K=VAROS.belso.K,R=VAROS.belso.terem;K.nezet=[[-R.w*.40,Math.min(3,3.4),R.d*.44],[R.w*.16,.9,-R.d*.16]]", 20)
            print(ID, r, a, c, v, e[:3], round(time.time() - t)); e.clear()
        except Exception as x: print(ID, 'HIBA', str(x)[:500], e[:3])
    b.close()
w = 660; r = [i.resize((w, round(w * i.height / i.width))) for i in ki]; h = r[0].height; c = Image.new('RGB', (w * 3, h * ((len(r) + 2) // 3)))
for i, k in enumerate(r): c.paste(k, ((i % 3) * w, (i // 3) * h))
c.save(os.environ.get('KI', '/tmp/sz/kk.jpg'), quality=86)

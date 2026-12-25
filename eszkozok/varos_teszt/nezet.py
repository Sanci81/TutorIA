# utcaszintű képek tetszőleges pontról: python3 nezet.py '[[x,z,szemmagasság,célx,cély,célz,óra,"js"],…]' ki.jpg [oldal] [w h]
import sys, os, json, base64, io
from playwright.sync_api import sync_playwright
from PIL import Image
import stub
import re; P = json.loads(re.sub(r'(?<=[\[,])(-?)\.(\d)', r'\g<1>0.\2', sys.argv[1])); KI = sys.argv[2]; OLD = sys.argv[3] if len(sys.argv) > 3 else 'varos-uj?c=HU&g=4'; W = int(sys.argv[4]) if len(sys.argv) > 4 else 1000; H = int(sys.argv[5]) if len(sys.argv) > 5 else 560; PORT = int(os.environ.get('PORT', 8977)); srv = stub.indit(PORT); im = []
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    pg = b.new_page(viewport={'width': W, 'height': H}); e = []; pg.on('pageerror', lambda x: e.append(str(x)[:300])); pg.on('console', lambda m: e.append(m.text[:500]) if m.type == 'error' and '404' not in m.text else None); pg.add_init_script('window.FIX=1;'); pg.goto(f'http://127.0.0.1:{PORT}/' + OLD); pg.wait_for_function('window.READY===true', timeout=200000)
    pg.evaluate("()=>{document.querySelectorAll('.vj-lent,.vj-fent,.bal,.vj,.rj').forEach(q=>q.style.visibility='hidden')}")
    for x, z, m, cx, cy, cz, o, js in [tuple(q) + (None,) * (8 - len(q)) for q in P]:
        d = pg.evaluate("""async ([x,z,m,cx,cy,cz,o,js])=>{const V=VAROS;window.setIdo(o||11);window.walkMode&&window.walkMode();{let b=0,bd=1e9;V.G.walk.nodes.forEach((n,i)=>{const d=Math.hypot(n[0]-x,n[1]-z);if(d<bd){bd=d;b=i;}});V.jatek.tedd(b);}if(js)await eval('(async()=>{'+js+'})()');V.ules={x,z,y:.24,yaw:0,klip:'all',f(){}};V.figP[0]=x;V.figP[1]=z;V.lodFriss&&V.lodFriss();V.nagyFriss&&V.nagyFriss();const R=V.renderer.render.bind(V.renderer);V.renderer.render=()=>{};for(let i=0;i<8;i++)LEPKOCKA(.05,1000+i*50);if(V.fig)V.fig.visible=false;V.szemKam=()=>{V.camera.position.set(x,m,z);V.camera.lookAt(cx,cy,cz);V.camera.updateMatrixWorld();};V.renderer.render=R;V.renderer.shadowMap.autoUpdate=true;LEPKOCKA(.03,1400);LEPKOCKA(.03,1450);V.szemKam=null;V.ules=null;return document.getElementById('c').toDataURL('image/jpeg',.9)}""", [x, z, m, cx, cy, cz, o, js])
        im.append(Image.open(io.BytesIO(base64.b64decode(d.split(',')[1]))))
    print(e[:4]); b.close()
o = 1 if len(im) < 2 else 2; c = Image.new('RGB', (W * o, H * ((len(im) + o - 1) // o)))
for i, x in enumerate(im): c.paste(x, (i % o * W, i // o * H))
c.save(KI, quality=88)

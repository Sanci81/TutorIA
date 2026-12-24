# fák közelről: python3 fakep.py ki.jpg
import sys, json, base64, io
from playwright.sync_api import sync_playwright
from PIL import Image
import stub
stub.indit(8821); ki = []
JS = """async ([tip,D,y,W,H])=>{const V=VAROS,T=V.THREE,R=V.renderer;R.setPixelRatio(1);R.setSize(W,H,false);const sc=new T.Scene();sc.background=new T.Color('#a9d4f2');sc.add(new T.HemisphereLight('#eaf6ff','#8a9a6a',1.15));const l=new T.DirectionalLight('#fff4e0',2.2);l.position.set(6,11,7);l.castShadow=true;l.shadow.mapSize.set(2048,2048);Object.assign(l.shadow.camera,{left:-9,right:9,top:11,bottom:-9,near:.5,far:40});l.shadow.normalBias=.04;sc.add(l);const fl=new T.Mesh(new T.CircleGeometry(60,40),new T.MeshStandardMaterial({color:'#5f8f3c'}));fl.rotation.x=-Math.PI/2;fl.receiveShadow=true;sc.add(fl);const g=await eval(tip);sc.add(g);const cam=new T.PerspectiveCamera(34,W/H,.05,400);cam.position.set(D*.6,y,D*.8);cam.lookAt(0,y,0);R.render(sc,cam);return [R.domElement.toDataURL('image/jpeg',.92),R.info.render.triangles]}"""
L = json.loads(sys.argv[2]) if len(sys.argv) > 2 else []
W, H = 640, 560
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    pg = b.new_page(viewport={'width': 900, 'height': 600}); e = []; pg.on('pageerror', lambda x: e.append(str(x)[:600])); pg.on('console', lambda m: e.append(m.text[:900]) if m.type == 'error' and '404' not in m.text else None); pg.add_init_script('window.FIX=1;'); pg.goto('http://127.0.0.1:8821/varos-uj?c=HU&g=4'); pg.wait_for_function('window.READY===true', timeout=150000)
    for t in L: d = pg.evaluate(JS, [t[0], t[1], t[2], W, H]); print(t[0][:60], d[1]); ki.append(Image.open(io.BytesIO(base64.b64decode(d[0].split(',')[1]))))
    print(e[:4]); b.close()
o = 3; c = Image.new('RGB', (W * o, H * ((len(ki) + o - 1) // o)))
for i, k in enumerate(ki): c.paste(k, ((i % o) * W, (i // o) * H))
c.save(sys.argv[1], quality=88)

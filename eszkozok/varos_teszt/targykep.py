# egy tárgy körbefotózva: python3 targykep.py '[["tuzoltoauto",[6,2.6,7],[0,1.4,0]],…]' ; ruha: ["ruha:ferfi",[kam],[cél],"klip"]
import sys, json, base64, io, os
from playwright.sync_api import sync_playwright
from PIL import Image
import stub
PORT=int(os.environ.get('PORT',8835)); srv = stub.indit(PORT); ki = []; L = json.loads(sys.argv[1]); W, H = 900, 560
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    pg = b.new_page(viewport={'width': 640, 'height': 480}); e = []; pg.on('pageerror', lambda x: e.append(str(x)[:700])); pg.on('console', lambda m: e.append(m.text[:700]) if m.type == 'error' and '404' not in m.text else None); pg.add_init_script('window.FIX=1;'); pg.goto(f'http://127.0.0.1:{PORT}/varos-uj?c=HU&g=4'); pg.wait_for_function('window.READY===true', timeout=150000)
    for it in L:
        d = pg.evaluate("""([n,c,l,klip,W,H])=>{const V=VAROS,T=V.THREE,R=V.renderer,sc=new T.Scene();sc.background=new T.Color('#dfe6ea');sc.add(new T.HemisphereLight('#fff6e6','#a08c74',1.05));const s=new T.DirectionalLight('#fff2dc',1.7);s.position.set(5,9,7);s.castShadow=true;s.shadow.mapSize.set(2048,2048);Object.assign(s.shadow.camera,{left:-6,right:6,top:6,bottom:-6,near:.5,far:30});s.shadow.normalBias=.03;sc.add(s);const f=new T.Mesh(new T.PlaneGeometry(30,30),new T.MeshStandardMaterial({color:'#a9adb0'}));f.rotation.x=-Math.PI/2;f.receiveShadow=true;sc.add(f);const X={sc,mozgo(){},akad:[],elol:[],npc:[]},E=V.Epito(sc,X);let en=null;
          if(n.startsWith('ruha:')){n.split(':')[1].split(',').forEach((q,i)=>{const e=V.EM.Egy({fajta:q,mag:1,felso:'#27374f',also:'#2b2f38',haj:'#5d3a20',minta:0});e.g.position.x=i*1.1;e.g.rotation.y=.3;sc.add(e.g);const r=BELSO.UJ.tuzruha(e);r.mutat(true);e.t=.3+i*.2;e.lep(0,klip||'all');e.lep(1,klip||'all',0);});}else BELSO.TARGY[n](E,X);E.kesz();const cam=new T.PerspectiveCamera(38,W/H,.05,80);cam.position.set(...c);cam.lookAt(...l);R.setPixelRatio(1);R.setSize(W,H,false);R.render(sc,cam);return [R.domElement.toDataURL('image/jpeg',.92),R.info.render.triangles]}""", [it[0], it[1], it[2], it[3] if len(it) > 3 else '', W, H]); print(it[0], d[1], e[:3]); ki.append(Image.open(io.BytesIO(base64.b64decode(d[0].split(',')[1]))))
    b.close()
w = 800; r = [i.resize((w, round(w * i.height / i.width))) for i in ki]; h = r[0].height; c = Image.new('RGB', (w * (2 if len(r) > 1 else 1), h * ((len(r) + 1) // 2)))
for i, k in enumerate(r): c.paste(k, ((i % 2) * w, (i // 2) * h))
c.save('/tmp/sz/kk.jpg', quality=90)

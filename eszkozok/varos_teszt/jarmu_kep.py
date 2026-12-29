# járművek képei: python3 jarmu_kep.py '[["js kifejezés → THREE csoport",[kamera x,y,z,tx,ty,tz,fov]],…]' ; külön: "TAXIBENT:merre"
import sys, json, base64, io
from playwright.sync_api import sync_playwright
from PIL import Image
import stub
srv = stub.indit(8807); ki = []
L = json.loads(sys.argv[1]); W, H = 800, 460
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    pg = b.new_page(viewport={'width': 900, 'height': 520}); e = []; pg.on('pageerror', lambda x: e.append(str(x)[:600])); pg.on('console', lambda m: e.append(m.text[:900]) if m.type == 'error' and '404' not in m.text else None); pg.add_init_script('window.FIX=1;'); pg.goto('http://127.0.0.1:8807/varos-uj?c=HU&g=4'); pg.wait_for_function('window.READY===true', timeout=150000)
    for js, k in L:
        d = pg.evaluate("""async ([js,k,W,H])=>{const V=VAROS,T=V.THREE,R=V.renderer;R.setPixelRatio(1);R.setSize(W,H,false);if(js.startsWith('TAXIBENT')){const B=V.taxiBent();B.uj();const n=+js.split(':')[1]||0;for(let i=0;i<40;i++)B.lep(.1,1000,.1,300,k[0],k[1],n);R.render(V.scene,V.camera);B.rajz();return R.domElement.toDataURL('image/jpeg',.92);}
          const sc=new T.Scene();sc.background=new T.Color('#cfe3ee');sc.add(new T.HemisphereLight('#fff','#7d7a5c',1.05));const l=new T.DirectionalLight('#fff2da',3.3);l.position.set(5,9,7);l.castShadow=true;l.shadow.mapSize.set(2048,2048);Object.assign(l.shadow.camera,{left:-8,right:8,top:8,bottom:-8,near:.5,far:30});sc.add(l);const fl=new T.Mesh(new T.PlaneGeometry(60,60),new T.MeshStandardMaterial({color:'#7f9a55'}));fl.rotation.x=-Math.PI/2;fl.receiveShadow=true;sc.add(fl);const g=await eval('(async()=>{'+js+'})()');sc.add(g);const cam=new T.PerspectiveCamera(k[6]||40,W/H,.05,200);cam.position.set(k[0],k[1],k[2]);cam.lookAt(k[3],k[4],k[5]);R.render(sc,cam);R.render(sc,cam);const tr=R.info.render.triangles;console.log('tri '+tr);return R.domElement.toDataURL('image/jpeg',.92)}""", [js, k, W, H]); ki.append(Image.open(io.BytesIO(base64.b64decode(d.split(',')[1]))))
    print(e[:4]); b.close()
c = Image.new('RGB', (W * 2, H * ((len(ki) + 1) // 2)))
for i, k in enumerate(ki): c.paste(k, ((i % 2) * W, (i // 2) * H))
c.save('/tmp/sz/kk.jpg', quality=88)

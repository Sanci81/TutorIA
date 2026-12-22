# mozgásklipek képkockasora: python3 klipkep.py '[["ferfi","emel",8,[3.2,1.4,2.2]],...]'
import sys, json, base64, io
from playwright.sync_api import sync_playwright
from PIL import Image
import stub
srv = stub.indit(8806); ki = []
L = json.loads(sys.argv[1]); W, H = 260, 330
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    pg = b.new_page(viewport={'width': 640, 'height': 480}); e = []; pg.on('pageerror', lambda x: e.append(str(x)[:400])); pg.add_init_script('window.FIX=1;'); pg.goto('http://127.0.0.1:8806/varos-uj?c=HU&g=4'); pg.wait_for_function('window.READY===true', timeout=150000)
    for it in L:
        for i in range(it[2]):
            d = pg.evaluate("""([f,klip,n,c,kieg,i,W,H])=>{const V=VAROS,T=V.THREE,R=V.renderer,gy=f==='lany'||f==='fiu',mag=gy?.76:1,sc=new T.Scene();sc.background=new T.Color('#cfe3ee');sc.add(new T.HemisphereLight('#fff','#b9a78c',1.8));const l=new T.DirectionalLight('#fff2da',2.2);l.position.set(-2,4,1);l.castShadow=true;l.shadow.mapSize.set(1024,1024);Object.assign(l.shadow.camera,{left:-2,right:2,top:2.4,bottom:-2,near:.5,far:9});sc.add(l);const fl=new T.Mesh(new T.PlaneGeometry(9,9),new T.MeshStandardMaterial({color:'#d9cdb4'}));fl.rotation.x=-Math.PI/2;fl.receiveShadow=true;sc.add(fl);const E=V.Epito(sc,null);
              const t=i/n,e=V.EM.Egy(Object.assign({fajta:f,mag,felso:'#e8505f',also:'#35558f',haj:'#6a4224'},{}));const g=e.g;sc.add(g);
              if(kieg==='fel'||kieg==='le'){const r=V.EM.LEPCSO.run,h=V.EM.LEPCSO.rise,u=2+t*2;for(let k=0;k<6;k++){const y=kieg==='fel'?(k+1)*h:(6-k-1)*h;E.k(1.0,Math.max(y,.01),r,k%2?'#c9b48c':'#b79f74',0,0,(k+.5)*r-u*r,0,0);}g.position.y=kieg==='fel'?h*(u+.5):6*h-h*(u+.5);fl.position.y=kieg==='fel'?0:-.001;e.t=V.EM.lepcsoT(u,kieg==='le');}else e.t=t;
              const t0=e.t;e.lep(0,klip);e.lep(1,klip,0);e.t=t0;e.lep(0,klip,0);
              if(kieg==='bor'){const b=REPTER.borond(V,'#2f6fd1','#ffffff',klip==='emel'?1.12:1);sc.add(b.g);const a=V.EM.EMELUT(t,klip),m=klip==='emel'?1.12:1,dl=a.dol*Math.PI/2,ir=klip==='emel'?Math.atan2(a.p[0],a.p[2]+.22):0;const q=new T.Object3D();b.g.rotation.set(Math.PI/2-dl,ir+Math.PI,0,'YXZ');b.g.updateMatrixWorld();const v=new T.Vector3(0,.33*m,0).applyEuler(b.g.rotation);b.g.position.set(a.p[0]-v.x,a.p[1]-v.y,a.p[2]-v.z);E.k(.8,.42,.6,'#8d969d',.75,0,.35,0,.02);E.k(.9,.62,.7,'#555',-.75,0,.45,0,.02);}
              if(kieg==='gitar'){const q=V.gitarEpit();sc.add(q);E.h(.19,.19,.05,'#8a5a34',0,.42,0,18);}if(kieg==='konyv'){const k=new T.Group(),L=V.Epito(k,null);L.k(.03,.24,.19,'#c8313a',0,-.10,.02,0,.004);L.kesz();sc.remove(k);e.kezbe(k,'J');e.lep(0,klip,0);}
              if(kieg==='bogre'){const k=new T.Group(),L=V.Epito(k,null);L.h(.04,.034,.10,'#fff',0,0,0,18,0,-Math.PI/2);L.kesz();e.kezbe(k,'J');e.lep(0,klip,0);}
              if(klip==='ir'||klip==='gepel')E.k(1.1,.02,.6,'#c98f55',0,(gy?.545:.70),.52,0,0);if(klip==='ul'||klip==='olvas'||klip==='gepel'||klip==='ir')E.k(.5,.44,.45,'#9a7a4e',0,0,-.05,0,.02);E.kesz();
              const cy=(kieg==='fel'||kieg==='le')?g.position.y:0,cam=new T.PerspectiveCamera(30,W/H,.05,50);cam.position.set(c[0],c[1]+cy,c[2]);cam.lookAt(c[3]||0,(c[4]||.88*mag)+cy,c[5]||.1);R.setPixelRatio(1);R.setSize(W,H,false);R.render(sc,cam);const o=R.domElement.toDataURL('image/jpeg',.9);e.torol();return o}""", [it[0], it[1], it[2], it[3], it[4] if len(it) > 4 else '', i, W, H]); ki.append((L.index(it), i, Image.open(io.BytesIO(base64.b64decode(d.split(',')[1])))))
    print(e[:3]); b.close()
c = Image.new('RGB', (W * max(it[2] for it in L), H * len(L)))
for r, i, k in ki: c.paste(k, (i * W, r * H))
c.save('/tmp/sz/kk.jpg', quality=88); print(c.size)

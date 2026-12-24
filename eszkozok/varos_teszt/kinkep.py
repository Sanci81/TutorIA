# kinti képek épülethez vagy ponthoz képest: python3 kinkep.py '[["név|null",[figura x,z],[kam],[cél],óra,"js"],…]' ki.jpg   (név nélkül világkoordináta)
import sys, json, base64, io, os
from playwright.sync_api import sync_playwright
from PIL import Image
import stub
PORT=int(os.environ.get('PORT',8981)); stub.indit(PORT); L=json.loads(sys.argv[1]); ki=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=b.new_page(viewport={'width':1000,'height':562}); pg.on('pageerror',lambda x:print('HIBA',str(x)[:300])); pg.add_init_script('window.FIX=1;'); pg.goto(f'http://127.0.0.1:{PORT}/'+os.environ.get('OLD','varos-uj?c=HU&g=4')); pg.wait_for_function('window.READY===true',timeout=200000)
    pg.evaluate("()=>{document.querySelectorAll('.vj-lent,.vj-fent,.bal,.vj').forEach(q=>q.style.visibility='hidden')}")
    for q in L:
        n,f,k,c,o=q[:5]; js=q[5] if len(q)>5 else ''
        d=pg.evaluate("""async ([nev,f,k,c,o,js])=>{const V=VAROS;window.setIdo(o);window.walkMode&&window.walkMode();const g=nev?V.landmarkGroups.find(g=>g.userData.b.nev===nev||(JATEK.EP[g.userData.b.nev]||[])[0]===nev):null,C=g?Math.cos(g.rotation.y):1,S=g?Math.sin(g.rotation.y):0,X=g?g.position.x:0,Z=g?g.position.z:0,w=(x,z)=>[X+x*C+z*S,Z-x*S+z*C];const [fx,fz]=w(...f);{let b=0,bd=1e9;V.G.walk.nodes.forEach((n,i)=>{const d=Math.hypot(n[0]-fx,n[1]-fz);if(d<bd){bd=d;b=i;}});V.jatek.tedd(b);}V.ules={x:fx,z:fz,y:V.alapY(fx,fz),yaw:g?g.rotation.y:0,klip:'all',f(){}};V.figP[0]=fx;V.figP[1]=fz;V.lodFriss&&V.lodFriss();V.nagyFriss&&V.nagyFriss();const R=V.renderer.render.bind(V.renderer);V.renderer.render=()=>{};for(let i=0;i<8;i++)LEPKOCKA(.05,1000+i*50);const a=w(k[0],k[2]),t=w(c[0],c[2]);V.szemKam=()=>{V.camera.position.set(a[0],k[1],a[1]);V.camera.lookAt(t[0],c[1],t[1]);V.camera.updateMatrixWorld();};V.renderer.render=R;V.renderer.shadowMap.autoUpdate=true;if(js)await eval(js);LEPKOCKA(.03,1400);if(js)await eval(js);LEPKOCKA(.03,1450);V.szemKam=null;V.ules=null;return document.getElementById('c').toDataURL('image/jpeg',.88)}""",[n,f,k,c,o,js]); ki.append(Image.open(io.BytesIO(base64.b64decode(d.split(',')[1]))).convert('RGB').resize((800,450)))
    b.close()
c=Image.new('RGB',(1600 if len(ki)>1 else 800,450*((len(ki)+1)//2))); [c.paste(k,((i%2)*800,(i//2)*450)) for i,k in enumerate(ki)]; c.save(sys.argv[2],quality=86)

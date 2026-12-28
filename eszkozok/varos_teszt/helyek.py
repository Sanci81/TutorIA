# helyek.py ki.jpg "x,z;x,z" [óra] : felülről-ferdén közelkép + le van-e fedve akadályként
import sys,os,base64,io; sys.path.insert(0,'/tmp/sz')
from playwright.sync_api import sync_playwright
from PIL import Image
import stub
PORT=9700+os.getpid()%90; stub.indit(PORT)
P=[[float(a) for a in q.split(',')] for q in sys.argv[2].split(';')]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=b.new_page(viewport={'width':800,'height':560}); e=[]; pg.on('pageerror',lambda x:e.append(str(x)[:400])); pg.add_init_script('window.FIX=1;'); pg.goto(f'http://127.0.0.1:{PORT}/varos-uj?c=HU&g=4'); pg.wait_for_function('window.READY===true',timeout=300000)
    r=pg.evaluate("""async([ora,F])=>{const V=VAROS,R=V.renderer;V.jatek.zar();window.setIdo(ora);const K=[],c=V.camera;R.setPixelRatio(1);for(const f of F){V.figP[0]=f[0]+30;V.figP[1]=f[1];const rr=R.render.bind(R);R.render=()=>{};for(let i=0;i<8;i++){V.marad=[f[0]+30,f[1]];window.LEPKOCKA(.05,1000+i*50)}R.render=rr;c.position.set(f[0]+3.2,4.2,f[1]+4.2);c.fov=50;c.near=.1;c.aspect=800/560;c.updateProjectionMatrix();c.lookAt(f[0],.5,f[1]);c.updateMatrixWorld();R.shadowMap.needsUpdate=true;R.render(V.scene,c);K.push([R.domElement.toDataURL('image/jpeg',.85),V.torzsek.kozel(f[0],f[1],.5)])}return [K,V.akadalyDb]}""",[float(sys.argv[3]) if len(sys.argv)>3 else 11,P]); print('LOD akadály',r[1],'| lefedve:',[k[1] for k in r[0]],e[:3]); b.close()
im=[Image.open(io.BytesIO(base64.b64decode(x[0].split(',')[1]))).resize((480,336)) for x in r[0]]
c=Image.new('RGB',(1920,336*((len(im)+3)//4)))
for i,x in enumerate(im): c.paste(x,(i%4*480,i//4*336))
c.save(sys.argv[1],quality=88)

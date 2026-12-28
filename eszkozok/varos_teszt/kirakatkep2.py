# kirakatkep.py ki.jpg óra "2,1,4": a megadott fajtájú boltok kirakata közelről
import sys,os,base64,io; sys.path.insert(0,'/tmp/sz')
from playwright.sync_api import sync_playwright
from PIL import Image
import stub
PORT=9700+os.getpid()%90; stub.indit(PORT)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=b.new_page(viewport={'width':800,'height':560}); e=[]; pg.on('pageerror',lambda x:e.append(str(x)[:400])); pg.add_init_script('window.FIX=1;'); pg.goto(f'http://127.0.0.1:{PORT}/varos-uj?c=HU&g=4'); pg.wait_for_function('window.READY===true',timeout=300000)
    r=pg.evaluate("""async([ora,F])=>{const V=VAROS,R=V.renderer;V.jatek.zar();window.setIdo(ora);const K=[],c=V.camera;R.setPixelRatio(1);for(const f of F){const q=V.kirakatHely.find(q=>q.m===f);if(!q)continue;V.figP[0]=q.x+Math.sin(q.rot)*3;V.figP[1]=q.z+Math.cos(q.rot)*3;V.marad=V.figP.slice();const rr=R.render.bind(R);R.render=()=>{};for(let i=0;i<8;i++){V.marad=V.figP.slice();window.LEPKOCKA(.05,1000+i*50)}R.render=rr;V.fig.visible=false;const s=Math.sin(q.rot),k=Math.cos(q.rot);c.position.set(q.x+s*4.6+k*3.4,1.7,q.z+k*4.6-s*3.4);c.fov=52;c.near=.1;c.aspect=800/560;c.updateProjectionMatrix();c.lookAt(q.x+k*.5,1.5,q.z-s*.5);c.updateMatrixWorld();R.shadowMap.needsUpdate=true;R.render(V.scene,c);K.push(R.domElement.toDataURL('image/jpeg',.9))}return K}""",[float(sys.argv[2]),[int(x) for x in sys.argv[3].split(',')]]); print(len(r),e[:3]); b.close()
im=[Image.open(io.BytesIO(base64.b64decode(x.split(',')[1]))).resize((640,448)) for x in r]
c=Image.new('RGB',(1920,448*((len(im)+2)//3)))
for i,x in enumerate(im): c.paste(x,(i%3*640,i//3*448))
c.save(sys.argv[1],quality=90)

import sys,os,base64,io; sys.path.insert(0,'/tmp/sz')
from playwright.sync_api import sync_playwright
from PIL import Image
import stub
PORT=9600+os.getpid()%90; stub.indit(PORT); im=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=b.new_page(viewport={'width':640,'height':480}); e=[]; pg.on('pageerror',lambda x:e.append(str(x)[:400])); pg.add_init_script('window.FIX=1;'); pg.goto(f'http://127.0.0.1:{PORT}/varos-uj?c=HU&g=4'); pg.wait_for_function('window.READY===true',timeout=300000)
    r=pg.evaluate("""async()=>{const V=VAROS,J=V.jatek;window.setIdo(12);J.zar&&J.zar();window.walkMode&&window.walkMode();V.kovet=true;const b=J.EPID.bodek||J.EPID.strand;J.tedd(b.node);const KE=[],LOG=[];const R=V.renderer,rr=R.render.bind(R);R.render=()=>{};let kesz=0;V.eves(['fagyi'],b,'bodek',()=>{kesz=1});let el='',t=0;for(let i=0;i<900;i++){t+=.05;window.LEPKOCKA(.05,1000+t*1000);const u=V.ules,s=(u?u.klip:'-')+(kesz?'/KESZ':'');if(s!==el){LOG.push(t.toFixed(1)+':'+s);el=s}if(u&&u.klip==='fagyizik'&&[505,515,530,560,640,800].includes(i)||i===870){const g=V.fig.position,c=V.camera,a=V.fig.rotation.y+.9;R.setPixelRatio(1);R.setSize(640,480,false);const p0=c.position.clone(),f0=c.fov;c.fov=30;c.aspect=4/3;c.updateProjectionMatrix();c.position.set(g.x+Math.sin(a)*2.6,g.y+1.15,g.z+Math.cos(a)*2.6);c.lookAt(g.x,g.y+.72,g.z);c.updateMatrixWorld(true);rr(V.scene,c);KE.push(R.domElement.toDataURL('image/jpeg',.9));c.position.copy(p0);c.fov=f0;c.updateProjectionMatrix()}}return [LOG,KE,[V.figP[0],V.figP[1]]]}""")
    print(r[0],r[2],e[:2]); im=[Image.open(io.BytesIO(base64.b64decode(x.split(',')[1]))) for x in r[1]]; b.close()
c=Image.new('RGB',(1280,480*((len(im)+1)//2)))
for i,x in enumerate(im): c.paste(x,(i%2*640,i//2*480))
c.save(sys.argv[1],quality=88)

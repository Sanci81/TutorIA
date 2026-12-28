# boltkep.py ki.jpg óra "fajták" [HU|ES] [oldal,táv,mag]  : boltok az ajtó előtt állva, élő emberekkel
import sys,os,base64,io; sys.path.insert(0,'/tmp/sz')
from playwright.sync_api import sync_playwright
from PIL import Image
import stub
PORT=9700+os.getpid()%90; stub.indit(PORT); NY=sys.argv[4] if len(sys.argv)>4 else 'HU'; K=[float(q) for q in (sys.argv[5] if len(sys.argv)>5 else '-.9,2.3,1.6').split(',')]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=b.new_page(viewport={'width':900,'height':600}); e=[]; pg.on('pageerror',lambda x:e.append(str(x)[:400])); pg.on('console',lambda m:e.append(m.text[:900]) if m.type in('error','warning') and 'ERR_' not in m.text and '404' not in m.text else None); pg.add_init_script('window.FIX=1;'); pg.goto(f'http://127.0.0.1:{PORT}/varos-uj?c={NY}&g=4')
    try: pg.wait_for_function('window.READY===true',timeout=300000)
    except Exception: print('NEM READY',e[:4]); raise SystemExit
    pg.set_default_timeout(500000)
    r=pg.evaluate("""async([ora,F,K0,N])=>{const V=VAROS,R=V.renderer;V.jatek.zar();window.setIdo(ora);const K=[],c=V.camera;R.setPixelRatio(1);let inf='';for(const f of F){const q=V.kirakatHely.find(q=>q.m===f);if(!q)continue;const s=Math.sin(q.rot),k=Math.cos(q.rot);V.figP[0]=q.x+s*3;V.figP[1]=q.z+k*3;const rr=R.render.bind(R);R.render=()=>{};for(let i=0;i<16;i++){V.marad=V.figP.slice();window.LEPKOCKA(.05,1000+i*50)}for(let i=0;i<N;i++){c.position.set(q.x+s*3,1.6,q.z+k*3);V.boltNep.lep(.05)}R.render=rr;V.fig.visible=false;const X=K0[0],D=K0[1];c.position.set(q.x+s*D+k*X,(q.y||0)+K0[2],q.z+k*D-s*X);c.fov=58;c.near=.1;c.aspect=1.5;c.updateProjectionMatrix();const cx=K0[3]===undefined?-.1:K0[3];c.lookAt(q.x+k*cx-s*2.4,(q.y||0)+1.25,q.z-s*cx-k*2.4);c.updateMatrixWorld();R.shadowMap.needsUpdate=true;R.render(V.scene,c);K.push(R.domElement.toDataURL('image/jpeg',.92));const b=V.boltNep.find(b=>b.h===q);inf+=f+':'+(b?b.F.length+'fő '+b.L.length+'pont '+(b.es>=0?'e':'-'):'nincs')+' tri '+V.boltBelso.GEO[f].index.count/3+' | '}return [K,inf]}""",[float(sys.argv[2]),[int(x) for x in sys.argv[3].split(',')],K,int(os.environ.get('N',160))]); print(r[1],e[:5]); b.close()
im=[Image.open(io.BytesIO(base64.b64decode(x.split(',')[1]))) for x in r[0]]; n=2 if len(im)<9 else 3; w=960 if n==2 else 700; h=w*2//3
c=Image.new('RGB',(w*n,h*((len(im)+n-1)//n)))
for i,x in enumerate(im): c.paste(x.resize((w,h)),(i%n*w,i//n*h))
c.save(sys.argv[1],quality=90)

# bk2.py ki.jpg taxi|busz óra "17:.1:cam,..." [oldal]  cam: - (saját) | gy (gyerek közelről) | sz (szülő/kocsi)   dx,dy,dz helyett irányfok
import sys,io,base64,os,time; sys.path.insert(0,'/tmp/sz')
from playwright.sync_api import sync_playwright
from PIL import Image
import stub
PORT=9100+os.getpid()%90; stub.indit(PORT); KI,mod,ora=sys.argv[1:4]; T=[a.split(':') for a in sys.argv[4].split(',')]; OLD=sys.argv[5] if len(sys.argv)>5 else 'varos-uj?c=HU&g=4'; ki=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=b.new_page(viewport={'width':760,'height':480}); e=[]; pg.on('pageerror',lambda x:e.append(str(x)[:500]))
    pg.add_init_script('window.FIX=1;window._bevTeljes=1;window.VARJ5=1;window.BEVIDO=%s;'%ora); pg.goto(f'http://127.0.0.1:{PORT}/{OLD}'); pg.wait_for_function('window.READY===true',timeout=150000)
    pg.evaluate("mod=>{window._bevMod=mod;VAROS.bevezeto(false).then(()=>{window._bkesz=1}).catch(e=>{window._bhiba=String(e&&e.stack||e)})}",mod); time.sleep(.5)
    pg.evaluate("[...document.querySelectorAll('.vj-p button')].filter(b=>/Kész|Listo/.test(b.textContent))[0].click()")
    pg.evaluate("""()=>{const V=VAROS,R=V.renderer.render.bind(V.renderer);window.MEGY=async(js,u,cam)=>{const w=()=>new Promise(r=>setTimeout(r,0));V.renderer.render=()=>{};let i=0;const t0=performance.now();while(performance.now()-t0<400000&&!window._bhiba){const h=V.bevHol||[0,0];if(h[0]>js||h[0]===js&&h[1]>=u)break;
      if(V._bevRes&&V.belso.aktiv){const f=V._bevRes;V._bevRes=null;f()} const d=h[0]<js?.2:.04; V.helyette?V.helyette(d,1000+i*50):0;i++;if(i%6===0||!V.helyette)await w();}
      V.renderer.render=R;V.renderer.shadowMap.needsUpdate=true;V.helyette&&V.helyette(.001,9e4);
      if(cam!=='-'){const [ir,tav,mag]=cam.split('/').map(Number),f=V.fig.position,a=ir*Math.PI/180,c=V.camera;c.position.set(f.x+Math.sin(a)*tav,f.y+mag,f.z+Math.cos(a)*tav);c.fov=40;c.near=.1;c.updateProjectionMatrix();c.lookAt(f.x,f.y+.5,f.z);R(V.scene,c)}
      return [V.bevHol,window._bhiba,document.getElementById('c').toDataURL('image/jpeg',.9),Math.round((performance.now()-t0)/1000)]}}""")
    for a in T:
        r=pg.evaluate("([a,u,c])=>MEGY(a,u,c)",[int(a[0]),float(a[1]),a[2] if len(a)>2 else '-']); print(a,r[0],r[1],r[3],e[:2],flush=True); ki.append(Image.open(io.BytesIO(base64.b64decode(r[2].split(',')[1]))).convert('RGB'))
    b.close()
w,h=475,300; o=4; c=Image.new('RGB',(w*o,h*((len(ki)+o-1)//o)))
for i,k in enumerate(ki): c.paste(k.resize((w,h)),((i%o)*w,(i//o)*h))
c.save(KI,quality=88)

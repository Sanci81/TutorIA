# taxi_t.py ki.jpg "kif:cam,…" – kif: q kifejezés (gB+1), cam: 'ir/tav/mag[/k|s]' (a gyerek vagy k = szülő körül) vagy '-'
import sys,io,base64,os,time; sys.path.insert(0,'/tmp/sz')
from playwright.sync_api import sync_playwright
from PIL import Image
import stub
PORT=9100+os.getpid()%90; stub.indit(PORT); KI=sys.argv[1]; T=[a.split(':') for a in sys.argv[2].split(',')]; C=sys.argv[3] if len(sys.argv)>3 else 'HU'; ki=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=b.new_page(viewport={'width':760,'height':480}); e=[]; pg.on('pageerror',lambda x:e.append(str(x)[:500]))
    pg.add_init_script('window.FIX=1;window._bevTeljes=1;window.VARJ5=1;window.BEVIDO=11;'); pg.goto(f'http://127.0.0.1:{PORT}/varos-uj?c={C}&g=4'); pg.wait_for_function('window.READY===true',timeout=150000)
    pg.evaluate("()=>{window._bevMod='taxi';window.TAXI_ALL=1;VAROS.bevezeto(false).then(()=>{window._bkesz=1}).catch(e=>{window._bhiba=String(e&&e.stack||e)})}"); time.sleep(.5)
    pg.evaluate("[...document.querySelectorAll('.vj-p button')].filter(b=>/Kész|Listo/.test(b.textContent))[0].click()")
    r=pg.evaluate("""async()=>{const V=VAROS;window.RR=V.renderer.render.bind(V.renderer);V.renderer.render=()=>{};let i=0;const t0=performance.now();while(!V._taxiIdo&&!window._bhiba&&performance.now()-t0<300000){if(V._bevRes&&V.belso.aktiv){const f=V._bevRes;V._bevRes=null;f()}V.helyette&&V.helyette(.2,1000+i*50);i++;if(i%6===0||!V.helyette)await new Promise(r=>setTimeout(r,0))}for(let k=0;k<20;k++)await new Promise(r=>setTimeout(r,5));V.helyette=()=>{};window.Q9=0;return [V._taxiIdo,V._jel&&V._jel[0],V._jel&&V._jel[2],window._bhiba]}"""); print(r,e[:2],flush=True)
    for k,cam in T:
        r=pg.evaluate("""([k,cam])=>{const V=VAROS,I=V._taxiIdo,q=Function(...Object.keys(I),'return '+k)(...Object.values(I)),f=V._jel[1],T=V._jel[2];while(window.Q9<q){window.Q9=Math.min(q,window.Q9+.04);f(window.Q9/T,window.Q9,.04,window.Q9*1000)}V.renderer.shadowMap.needsUpdate=true;const c=V.camera;if(cam!=='-'){const [ir,tav,mag]=cam.split('/').map(Number),p=V.fig.position,a=ir*Math.PI/180;c.position.set(p.x+Math.sin(a)*tav,p.y+mag,p.z+Math.cos(a)*tav);c.fov=40;c.near=.05;c.updateProjectionMatrix();c.lookAt(p.x,p.y+.55,p.z)}c.updateMatrixWorld();window.RR(V.scene,c);window.RR(V.scene,c);return [q,document.getElementById('c').toDataURL('image/jpeg',.9)]}""",[k,cam]); print(k,round(r[0],2),e[:2]); ki.append(Image.open(io.BytesIO(base64.b64decode(r[1].split(',')[1]))).convert('RGB'))
    b.close()
w,h=608,384; o=3; c=Image.new('RGB',(w*o,h*((len(ki)+o-1)//o)))
for i,k in enumerate(ki): c.paste(k.resize((w,h)),((i%o)*w,(i//o)*h))
c.save(KI,quality=88)

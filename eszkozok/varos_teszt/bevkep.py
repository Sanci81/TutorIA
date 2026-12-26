# bevkep.py ki.jpg taxi|busz óra "5:.1,5:.3,9:.5"  jelenet:u ; p:mp = a poggyászteremben mp-cel a koppintás után
import sys,json,io,base64,os,time; sys.path.insert(0,'/tmp/sz')
from playwright.sync_api import sync_playwright
from PIL import Image
import stub
PORT=9100+os.getpid()%90; stub.indit(PORT); KI,mod,ora=sys.argv[1:4]; T=[(a.split(':')[0],float(a.split(':')[1])) for a in sys.argv[4].split(',')]; ki=[]; OLD=sys.argv[5] if len(sys.argv)>5 else 'varos-uj?c=HU&g=4'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=b.new_page(viewport={'width':760,'height':480}); e=[]; pg.on('pageerror',lambda x:e.append(str(x)[:500]))
    pg.add_init_script('window.FIX=1;window._bevTeljes=1;window.VARJ5=1e9;window.BEVIDO=%s;'%ora); pg.goto(f'http://127.0.0.1:{PORT}/{OLD}'); pg.wait_for_function('window.READY===true',timeout=150000)
    pg.evaluate("mod=>{window._bevMod=mod;VAROS.bevezeto(false).then(()=>{window._bkesz=1}).catch(e=>{window._bhiba=String(e&&e.stack||e)})}",mod); time.sleep(.5)
    pg.evaluate("[...document.querySelectorAll('.vj-p button')].filter(b=>/Kész|Listo/.test(b.textContent))[0].click()")
    pg.evaluate("""()=>{const V=VAROS,R=V.renderer.render.bind(V.renderer);window.MEGY=async(js,u,p)=>{const w=()=>new Promise(r=>setTimeout(r,0));V.renderer.render=()=>{};let i=0;const t0=performance.now();while(performance.now()-t0<150000&&!window._bhiba){const h=V.bevHol||[0,0];
      if(p!==null){if(V._bevRes&&V.belso.aktiv){if(!window._pk){window._pk=1;window._pt=0;V._bevRes=V._bevRes;[...Array(1)];const f=V._bevRes;V._bevRes=null;window._fv=f;window._pm=1}window._pt=(window._pt||0);break}}else if(h[0]>js||h[0]===js&&h[1]>=u)break;
      if(p===null&&V._bevRes&&V.belso.aktiv){const f=V._bevRes;V._bevRes=null;window.VARJ5=1;f()} V.helyette?V.helyette(.05,1000+i*50):0;i++;if(i%6===0||!V.helyette)await w();}
      V.renderer.render=R;R.shadow=1;V.renderer.shadowMap.needsUpdate=true;V.helyette&&V.helyette(.001,9e4);return [V.bevHol,window._bhiba,document.getElementById('c').toDataURL('image/jpeg',.9)]}}""")
    for a,u in T:
        r=pg.evaluate("([a,u])=>MEGY(a,u,null)",[int(a),u]); print(a,u,r[0],r[1],e[:2],flush=True); ki.append(Image.open(io.BytesIO(base64.b64decode(r[2].split(',')[1]))).convert('RGB'))
    b.close()
w,h=475,300; o=4; c=Image.new('RGB',(w*o,h*((len(ki)+o-1)//o)))
for i,k in enumerate(ki): c.paste(k.resize((w,h)),((i%o)*w,(i//o)*h))
c.save(KI,quality=88)

# a bőrönd levétele a szalagról: python3 lev.py ki.jpg anyu|apa|nagyi n lépés [ir/tav/mag]
import base64,sys,time,io,os; sys.path.insert(0,'/tmp/sz')
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw
import stub
PORT=8700+os.getpid()%90; stub.indit(PORT); KI,KK,N,L=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); KAM=sys.argv[5] if len(sys.argv)>5 else ''
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=b.new_page(viewport={'width':760,'height':480}); e=[]; pg.on('pageerror',lambda x:e.append(str(x)[:600]))
    pg.add_init_script('window.FIX=1;window.VARJ5=900;localStorage.setItem("varosuj_kinezet_1",JSON.stringify({fajta:"fiu",felso:"#e85048",haj:"#5d3a20",bor:"#f0c6a0",kisero:"%s"}));'%KK); pg.goto(f'http://127.0.0.1:{PORT}/varos-uj?c=HU&g=4'); pg.wait_for_function('window.READY===true',timeout=200000)
    pg.evaluate("""()=>{window._bevMod='taxi';VAROS.bevezeto(true).catch(e=>{window._bhiba=String(e&&e.stack||e)})}""")
    r=pg.evaluate("""async([N,L,kam])=>{const V=VAROS,R=V.renderer.render.bind(V.renderer),w=ms=>new Promise(r=>setTimeout(r,ms||0));V.renderer.render=()=>{};for(let i=0;i<9000&&!V.belso.aktiv&&!window._bhiba;i++){V.helyette&&V.helyette(.1,1000+i*50);await w()}
      let it=0;const p0=performance.now();performance.now=()=>p0+it*40;const lep=async n=>{for(let i=0;i<n;i++){it++;V.belso.kep(.04,1000+it*40);if(it%2===0)await w(1)}};await lep(60);window.FIX=0;[...document.querySelectorAll('button')].find(b=>/Tovább/.test(b.textContent)).click();let g=0;while(!V._atm&&g++<6000)await lep(1);const K=[],LOG=[];const T3=V.THREE,en=V.belso.terem.bor.find(q=>q.viszi);window._kE=V.belso.terem.npc.filter(e=>e.klipA==='levesz')[0];const gy=V.belso.K,kE=window._kE;let P0=null,min=9;
      for(let i=0;i<N;i++){await lep(1);const w=en.g,p=kE.g.position,a=[p.x,p.z,w.position.x,w.position.z,gy.p[0],gy.p[1]];let d=9;for(const t of [.1,.5,.9,1.05]){const q=new T3.Vector3(0,t,0).applyQuaternion(w.quaternion).add(w.position);if(q.y<1.3)d=Math.min(d,Math.hypot(q.x-a[4],q.z-a[5]))}const dp=Math.hypot(a[0]-a[4],a[1]-a[5]);let u='';if(P0){if(Math.hypot(a[0]-P0[0],a[1]-P0[1])>.2)u+=' SZÜLŐ UGRIK';if(Math.hypot(a[2]-P0[2],a[3]-P0[3])>.25)u+=' BŐRÖND UGRIK';if(Math.hypot(a[4]-P0[4],a[5]-P0[5])>.2)u+=' GYEREK UGRIK'}P0=a;const lat=kE.g.visible;if(u||d<.45||dp<.5||!lat||i%40===0)LOG.push([i,V._atm.k.toFixed(2),'b-gy '+d.toFixed(2),'sz-gy '+dp.toFixed(2),lat?'':'NEM LÁTSZIK',u,a.map(x=>+x.toFixed(1)).join(' ')].join(' | '))}
      return [LOG,g,window._bhiba]}""",[N,L,KAM]); print('\n'.join(r[0][:90])); print(r[1:],e[:3]); b.close(); raise SystemExit

o=4; c=Image.new('RGB',(475*o,300*((len(r[0])+o-1)//o)))
for i,(s,d) in enumerate(r[0]):
    x=Image.open(io.BytesIO(base64.b64decode(d.split(',')[1]))).convert('RGB').resize((475,300)); ImageDraw.Draw(x).text((6,6),f'{s:.2f}',fill=(255,0,0)); c.paste(x,((i%o)*475,(i//o)*300))
c.save(KI,quality=88)

# hazaérkezés képsora: python3 hazaer.py ki.jpg taxi|busz oldal
import sys,json,time,io,base64,os; sys.path.insert(0,'/tmp/sz')
from playwright.sync_api import sync_playwright
from PIL import Image
import stub
PORT=9000+os.getpid()%90; stub.indit(PORT); KI,mod,OLD=sys.argv[1:4]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=b.new_page(viewport={'width':760,'height':480}); e=[]; pg.on('pageerror',lambda x:e.append(str(x)[:500]))
    pg.add_init_script('window.FIX=1; window._bevTeljes=1;window.HAZABE=1;window.AJTOPROBA=1;window.BEVIDO=12;'); pg.goto(f'http://127.0.0.1:{PORT}/{OLD}'); pg.wait_for_function('window.READY===true',timeout=150000)
    pg.evaluate("""mod=>{window._bevMod=mod;VAROS.bevezeto(false).then(()=>{window._bkesz=1}).catch(e=>{window._bhiba=String(e&&e.stack||e)})}""",mod); time.sleep(.5)
    pg.evaluate("[...document.querySelectorAll('.vj-p button')].filter(b=>/Kész|Listo/.test(b.textContent))[0].click()")
    r=pg.evaluate("""async()=>{const V=VAROS,t0=performance.now(),R=V.renderer.render.bind(V.renderer),K=[],N=[];const w=()=>new Promise(r=>setTimeout(r,0));let i=0,ut=0,bent=0,fr=0,kint=0;const off=()=>{V.renderer.render=()=>{}},on=()=>{V.renderer.render=R;V.renderer.shadowMap.needsUpdate=true};off();const ho=()=>V.AJTOLISTA.find(o=>o.b===V.homeB);
      const kep=(sz)=>{K.push([sz,document.getElementById('c').toDataURL('image/jpeg',.85)])};
      while(!window._bhiba&&performance.now()-t0<500000){i++;const h=V.bevHol||[0,0];if(V._bevRes&&V.belso.aktiv&&!window._bk){window._bk=1;V._bevRes()}
        const B=V.belso.aktiv&&h[0]>=16;if(B){bent++;if(bent%6===1){on()}V.belso.kep(.05,1e5+i*50);if(bent%6===1){const S=V.belso.terem.ajtoSz;kep('bent '+(bent*.05).toFixed(1)+' ajtó '+(S?S.ny.toFixed(2)+'/'+S.cel:'-'));off()}if(bent>75)break;await w();await new Promise(r=>setTimeout(r,50));continue}
        const fig=V.ules&&V.ules.ajto||h[0]>=17&&h[1]>.0;
        if(V.helyette&&!(h[0]>=17)){V.helyette(.05,1000+i*50)}else{kint++;const mut=kint%14===0;const o=ho(),al=[o.cel,+o.ny.toFixed(2),!!o.kez];if(mut)on();if(V.helyette)V.helyette(.05,1000+i*50);else{for(let k=0;k<1;k++)V.F.step(.05);V.updatePlayer(.05);V.updateDyn();V.lepes.forEach(f=>f(.05,performance.now()));V.applyCam(.05);if(mut)LEPKOCKA(.001,performance.now())}if(mut){kep('kint '+(kint*.05).toFixed(1)+' ajtó '+al.join('/'));off()}}
        if(i%4===0||!V.helyette)await w()}
      return [K,window._bhiba,JSON.stringify(V.bevHol)]}""")
    print(r[1],r[2],e[:3]); b.close()
from PIL import ImageDraw
im=[]
for s,d in r[0]:
    x=Image.open(io.BytesIO(base64.b64decode(d.split(',')[1]))).convert('RGB').resize((475,300)); ImageDraw.Draw(x).text((6,6),s,fill=(255,0,0)); im.append(x); print(s)
o=4; im=im[-36:]; c=Image.new('RGB',(475*o,300*((len(im)+o-1)//o)))
for i,k in enumerate(im): c.paste(k,((i%o)*475,(i//o)*300))
c.save(KI,quality=85)

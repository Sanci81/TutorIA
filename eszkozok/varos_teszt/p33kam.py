# kamerabejárás: python3 p33kam.py ki.jpg "id,id" [HU] : minden teremben több hely x 6 irány, valódi járó kamerával
import os,sys,json,base64,io; sys.path.insert(0,'/tmp/sz')
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw
import stub,os
PORT=9200+os.getpid()%300; stub.indit(PORT); KI=sys.argv[1]; IDS=sys.argv[2].split(','); NY=(sys.argv[3] if len(sys.argv)>3 else 'HU'); NH=int(os.environ.get('NH','3')); ki=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=b.new_page(viewport={'width':int(os.environ.get('VW','760')),'height':int(os.environ.get('VH','420'))}); e=[]; pg.on('pageerror',lambda x:e.append(str(x)[:400])); pg.add_init_script('window.FIX=1;'); pg.goto(f'http://127.0.0.1:{PORT}/varos-uj?c={NY}&g=4'); pg.wait_for_function('window.READY===true',timeout=200000)
    pg.evaluate("()=>{const V=VAROS;window.setIdo(11);V.jatek.zar();V.kovet||window.walkMode();const R=V.renderer.render.bind(V.renderer);window.RR=R;window.BL=(n,d)=>{V.renderer.render=()=>{};for(let i=0;i<n;i++)V.belso.kep(d||.05,2000+i*50);V.renderer.render=R}}")
    for id in IDS:
        try:
            r=pg.evaluate("""async ([id,NH])=>{const V=VAROS,J=V.jatek;let sz=0;if(id.includes('@')){sz=+id.split('@')[1];id=id.split('@')[0]}const b=J.EPID[id]||V.homeB;if(V.belso.aktiv)V.belso.zar();J.tedd(b.node===undefined?b.kapu:b.node);await V.belso.nyit(id,b);J.zar&&J.zar();const T=V.belso.terem,K=V.belso.K,o=[];const t0=performance.now();BL(2);const ms=performance.now()-t0;if(sz){K.sz=1;K.y=T.lepcso.n*T.lepcso.m;T.szintLat&&T.szintLat(1,0)}
             const g=T.gk[sz],P=[];for(let j=0;j<T.nz;j++)for(let i=0;i<T.nx;i++)if(!g[j*T.nx+i])P.push([(i+.5)*.25-T.w/2,(j+.5)*.25-T.d/2]);let L=[[T.ajto[0],T.ajto[1]-2.5]];if(sz)L=[P[0]];while(L.length<NH){let bb=null,bd=-1;for(const p of P){const d=Math.min(...L.map(q=>Math.hypot(p[0]-q[0],p[1]-q[1])));if(d>bd){bd=d;bb=p}}L.push(bb)}
             for(const q of L)for(let k=0;k<6;k++){K.p=q.slice();K.ut=null;K.cy=k*Math.PI/3;K.tart=99;K.yaw=K.cy+Math.PI;if(k===0)V.belso.vagas();BL(14,.05);V.belso.kep(.001,5000);o.push([document.getElementById('c').toDataURL('image/jpeg',.8),+(K.kL||0).toFixed(2)])}return [o,ms]}""",[id,NH])
            print(id,round(r[1]),'ms',[x[1] for x in r[0]],e[:2],flush=True); e.clear()
            for u,l in r[0]:
                a=Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGB').resize((316,175) if not os.environ.get('VW') else (200,360)); ImageDraw.Draw(a).text((4,4),f'{id} {l}',fill=(255,0,0)); ki.append(a)
        except Exception as x: print(id,'HIBA',str(x)[:300],e[:2],flush=True)
    b.close()
c=Image.new('RGB',(6*(316 if not os.environ.get('VW') else 200),(175 if not os.environ.get('VW') else 360)*((len(ki)+5)//6)))
for i,a in enumerate(ki): c.paste(a,(i%6*(316 if not os.environ.get('VW') else 200),i//6*(175 if not os.environ.get('VW') else 360)))
c.save(KI,quality=85)

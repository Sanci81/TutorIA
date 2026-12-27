import sys,os,base64,io; sys.path.insert(0,'/tmp/sz')
from playwright.sync_api import sync_playwright
from PIL import Image
import stub
PORT=9700+os.getpid()%90; stub.indit(PORT)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=b.new_page(viewport={'width':900,'height':500}); e=[]; pg.on('pageerror',lambda x:e.append(str(x)[:400])); pg.add_init_script('window.FIX=1;'); pg.goto(f'http://127.0.0.1:{PORT}/varos-uj?c=HU&g=4'); pg.wait_for_function('window.READY===true',timeout=300000)
    r=pg.evaluate("""()=>{const V=VAROS,J=V.jatek,R=V.renderer;J.zar();window.walkMode();window.setIdo(12);const rr=R.render.bind(R);R.render=()=>{};let t=0;const lep=()=>{t+=.033;window.LEPKOCKA(.033,1000+t*1000)};const P=V.player,O={};
      // piros lámpa
      const cel=V.G.buildings.filter(b=>V.G.walk.comp[b.node]===V.G.walk.comp[P.at]).map(b=>b.node);let ci=0,ey=null,ed=0,fordul=0,var_=0,elm=0,ep=null,vt=0;
      for(let i=0;i<9000;i++){if(!P.path&&P.pending==null)V.F.goTo(P,cel[(ci++*7)%cel.length]);lep();if(P.var){vt+=.033;var_++;const y=V.fig.rotation.y;if(vt>1&&ey!==null){const d=y-ey;if(Math.abs(d)>.002&&ed*d<0)fordul++;if(Math.abs(d)>.002)ed=d;elm+=Math.hypot(V.figP[0]-ep[0],V.figP[1]-ep[1])}ey=y;ep=V.figP.slice()}else{ey=null;vt=0;ed=0}}
      O.zebra={var_,iranyvaltas:fordul,elmozd:+elm.toFixed(2)};
      // pad hátulról
      const pl=V.ulohelyek.filter(q=>!q.park).slice(0,40),B=[];for(const q of pl.filter((q,i)=>i%7==0)){const s=Math.sin(q.ry),c=Math.cos(q.ry);P.path=null;P.pending=null;V.figP[0]=q.x-s*1.3;V.figP[1]=q.z-c*1.3;V.marad=V.figP.slice();V.padraUl(q);let at=0,n=0;while(n++<900){lep();const dx=V.figP[0]-q.x,dz=V.figP[1]-q.z,a=dx*c-dz*s,w=dx*s+dz*c;if(V.ules&&V.ules.klip!=='ul'&&!V.ules.sajat&&Math.abs(w+.05)<.25&&Math.abs(a)<.6)at++;if(V.ules&&V.ules.klip==='ul')break}const ul=V.ules&&V.ules.klip;for(let i=0;i<30;i++)lep();V.padrolFel();n=0;while(V.ules&&n++<300)lep();const h=V.figP.slice();for(let i=0;i<60;i++)lep();B.push([at,ul,n,+Math.hypot(V.figP[0]-h[0],V.figP[1]-h[1]).toFixed(2)]);V.F.goTo(P,cel[3]);let mx=0,el=V.figP.slice();for(let i=0;i<120;i++){lep();mx=Math.max(mx,Math.hypot(V.figP[0]-el[0],V.figP[1]-el[1])/.033);el=V.figP.slice()}B[B.length-1].push(+mx.toFixed(1))}
      O.pad=B;
      const KE=[];for(const ora of [12,22]){P.path=null;window.setIdo(ora);window.setView('sziget');for(let i=0;i<25;i++)lep();rr(V.scene,V.camera);KE.push(R.domElement.toDataURL('image/jpeg',.9));O['c'+ora]=[...document.querySelectorAll('.hv-cim')].map(d=>d.style.display+d.style.transform+d.textContent)}
      return [JSON.stringify(O),KE]}"""); print(r[0],e[:3])
    pg.evaluate("()=>{VAROS.renderer.render=()=>{};document.getElementById('load')&&(document.getElementById('load').style.display='none')}")
    for i,k in enumerate(r[1]): open(f'/tmp/w/sz{i}.jpg','wb').write(base64.b64decode(k.split(',')[1]))
    b.close()

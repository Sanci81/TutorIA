# AUTOMATA HIBAKERESŐ AZ UTCÁRA: python3 utcakereso.py "c=HU&g=4" [óra,óra]
# minden kirajzolt ember, jármű és kihelyezett tárgy: átmegy-e valamin, lebeg/süllyed-e, egymásban vannak-e, csúszik-e (áll, de mozog; megy, de nem halad), ugrik-e, beragad-e
import sys, os, json, collections; sys.path.insert(0,'/tmp/sz')
from playwright.sync_api import sync_playwright
import stub
src=open('/tmp/sz/babu.py').read(); KOZOS=src[src.index('KOZOS = r"""')+12:src.index('"""',src.index('KOZOS = r"""')+12)]
V0=src[src.index('VAROS = r"""')+12:]; V0=V0[:V0.index('"""')]; RACS=V0[:V0.index(' const N=V.G.walk.nodes')].replace('async()=>{','async()=>{',1)+' window._S=S;window._G=G0;return 1}'
OLD=sys.argv[1] if len(sys.argv)>1 else 'c=HU&g=4'; ORAK=[float(x) for x in (sys.argv[2] if len(sys.argv)>2 else '8.5,13,18.5,21.5').split(',')]
FUT=r"""async([ora,mp])=>{const V=VAROS,F=V.F,S=window._S,G=window._G;V.jatek.zar();window.setIdo(ora);const ki={},add=(k,x,z,t)=>{const c=k+'|'+t;(ki[c]=ki[c]||{n:0,h:new Map()}).n++;const q=Math.round(x)+','+Math.round(z);ki[c].h.set(q,(ki[c].h.get(q)||0)+1)};
 V.renderer.render=()=>{};const C=[];V.G.buildings.forEach(b=>{const p=V.G.walk.nodes[b.node];if(!C.some(q=>Math.hypot(q[0]-p[0],q[1]-p[1])<70))C.push([p[0],p[1]])});for(let x=130;x<1150;x+=110)for(let z=60;z<820;z+=110)if(!C.some(q=>Math.hypot(q[0]-x,q[1]-z)<75))C.push([x,z]);
 const C2=V.G.buildings.map(b=>V.G.walk.nodes[b.node]);const UL=/^ul|iszik|eszik|csusz|hinta|fek|teker|bicall|usz|labd|aul|beul|korm|vezet|masz|csonak|horg|guggol|terdel/;let kep=0;const elo=new Map();const dt=.1,N=Math.round(mp/dt);let allo=new Map();
 const inR=(c,p)=>{let s=0;for(let i=0;i<4;i++){const a=c[i],b=c[(i+1)%4],k=(b[0]-a[0])*(p[1]-a[1])-(b[1]-a[1])*(p[0]-a[0]);if(k>0)s++;else if(k<0)s--}return Math.abs(s)===4};
 for(let n=0;n<N;n++){for(let k=0;k<2;k++)F.step(dt/2);V.updatePlayer(dt);const ido=n*dt+100;const c0=C[Math.floor(n/12)%C.length];V.camera.position.set(c0[0],6,c0[1]);V.camera.updateMatrixWorld(true);V.updateDyn();V.lepes.forEach(f=>f(dt,performance.now()));
  const E=[];F.peds.forEach(p=>{if(p.vis&&p.pos&&!p.player)E.push({kin:p.kin,x:(p.rp||p.pos)[0],y:p.py===undefined?null:p.py,z:(p.rp||p.pos)[1],kl:'jar',ped:p})});const db=E.length;let fi=0;V.embereket.forEach(f=>{fi++;const m=fi;try{f((kin,x,y,z,yaw,kl,ff,atm)=>{E.push({kin,x,y,z,kl:Array.isArray(kl)?kl[0]:kl,atm,m})},ido,c0[0],c0[1],130)}catch(e){add('HIBA',0,0,String(e).slice(0,80))}});
  const R=new Map(),ke=(x,z)=>Math.floor(x)+','+Math.floor(z);E.forEach(e=>{const q=ke(e.x,e.z);if(!R.has(q))R.set(q,[]);R.get(q).push(e)});
  const J=F.vehicles.filter(v=>v.p).map(v=>[v,F.corners(v),v.c||v.p]);
  E.forEach(e=>{const ul=UL.test(e.kl||''),nev=e.ped?'gyalogos':('modul'+e.m+' '+e.kl);const g=G.hol(e.x,e.z),pal=V.palloY&&V.palloY(e.x,e.z)||(e.y>.6&&e.y<.8),ajt=e.ped&&C2.some(q=>Math.abs(q[0]-e.x)<2&&Math.abs(q[1]-e.z)<2),ulve=/nevet|gitar|integet|beszel|hall/.test(e.kl||'')&&e.y-g<-.38&&e.y-g>-.62,viz=e.y<-.4;
   if(!ul&&e.y!==null&&(e.ped||n%3===0)){const zeb=e.ped&&e.ped.typ==='zebra';if(g>-50&&g<.9&&!zeb&&!pal&&!ajt&&!ulve&&!viz){const d=e.y-g;if(d>.12)(add('lebeg',e.x,e.z,nev+' '+(Math.round(d*20)*5)+'cm '+(d>.22&&e.ped?e.ped.typ+(e.ped.elo?' elo':'')+(e.ped.var?' var':'')+(e.ped.megy?' megy':' all'):'')));else if(d<-.12&&g<.6)add('süllyed',e.x,e.z,nev+' '+(Math.round(d*20)*5)+'cm')}
     const k=S.hol(e.x,e.z,.06);if(k&&!pal&&!ajt&&!ulve&&!(g>.4&&g<1.3&&Math.abs(e.y-g)<.2))add('tárgyban',e.x,e.z,nev+' ← '+S.nev[k])}
   for(let a=-1;a<=1;a++)for(let b=-1;b<=1;b++)(R.get((Math.floor(e.x)+a)+','+(Math.floor(e.z)+b))||[]).forEach(o=>{if(o===e||o.kin===e.kin)return;const d=Math.hypot(o.x-e.x,o.z-e.z);if(d<.3&&(e.y===null||o.y===null||Math.abs(o.y-e.y)<.8)&&!(UL.test(o.kl||'')&&ul&&d>.2))add('egymásban',e.x,e.z,[nev,o.ped?'gyalogos':'modul'+o.m+' '+o.kl].sort().join(' + '))});
   if(!(e.m&&/^ul|vezet/.test(e.kl)))for(const [v,c,p] of J)if(Math.abs(p[0]-e.x)<8&&Math.abs(p[1]-e.z)<8&&inR(c,[e.x,e.z])&&(e.y||0)<.7)add('járműben',e.x,e.z,nev+' ← '+v.kind+(v.parked?' (áll)':''));
   if(e.kin){const p=elo.get(e.kin);if(p&&p.n===n-1){const d=Math.hypot(e.x-p.x,e.z-p.z),v=d/dt;if(d>1.2&&!ul)add('ugrik',e.x,e.z,nev);else if(!e.ped&&!ul){const megy=e.kl==='jar'&&!(e.atm>.5);if(!megy&&v>.35&&!/jar|fut|tol|huz|visz|tan/.test(e.kl||''))add('csúszik',e.x,e.z,nev);if(megy&&v<.05&&p.v<.05)add('helyben jár',e.x,e.z,nev)}e.v=v}elo.set(e.kin,{x:e.x,z:e.z,n,v:e.v===undefined?9:e.v})}});
  J.forEach(([v,c,p],i)=>{for(let k=0;k<4;k++){const a=c[k],b=c[(k+1)%4];for(let t=0;t<1;t+=.25){const x=a[0]+(b[0]-a[0])*t,z=a[1]+(b[1]-a[1])*t,q=S.hol(x+(p[0]-x)*.06,z+(p[1]-z)*.06,.01);if(q&&G.hol(x,z)<.42&&V.vehObjs[F.vehicles.indexOf(v)]){add('jármű tárgyban',x,z,v.kind+(v.parked?' (áll)':'')+' ← '+S.nev[q])}}}
   if(n%5===0)for(let j=i+1;j<J.length;j++){const o=J[j];if(Math.hypot(o[2][0]-p[0],o[2][1]-p[1])>12)continue;if(c.some(q=>inR(o[1],q))||o[1].some(q=>inR(c,q)))add('jármű járműben',p[0],p[1],v.kind+(v.parked?' (áll)':'')+' + '+o[0].kind+(o[0].parked?' (áll)':''))}
   if(!v.parked){const w=v.waited||0;if(w>45&&n%50===0)add('jármű beragadt',p[0],p[1],v.kind+' '+(v._why||''))}})}
 return Object.entries(ki).map(([k,v])=>[k,v.n,[...v.h].sort((a,b)=>b[1]-a[1]).slice(0,4).map(q=>q[0])]).sort((a,b)=>b[1]-a[1])}"""
PORT=9400+os.getpid()%90; stub.indit(PORT)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--js-flags=--max-old-space-size=6000']); pg=b.new_page(viewport={'width':640,'height':400}); e=[]; pg.on('pageerror',lambda x:e.append(str(x)[:300])); pg.add_init_script('window.FIX=1;'); pg.set_default_timeout(900000); pg.goto(f'http://127.0.0.1:{PORT}/varos-uj?{OLD}'); pg.wait_for_function('window.READY===true',timeout=300000); pg.evaluate(KOZOS); pg.evaluate(RACS)
    for o in ORAK:
        r=pg.evaluate(FUT,[o,float(os.environ.get('MP','120'))]); print(f'== {o} óra: {len(r)} féle',flush=True)
        for x in r: print('  ',x[1],'×',x[0],x[2],flush=True)
    print('programhiba',e[:4]); b.close()

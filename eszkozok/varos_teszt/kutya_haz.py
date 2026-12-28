# robot: a kutya otthon – átmegy-e a gyereken, süllyed-e a lába; képek
import sys,os,base64,io,json; sys.path.insert(0,'/tmp/sz')
from playwright.sync_api import sync_playwright
from PIL import Image
import stub
PORT=9700+os.getpid()%90; stub.indit(PORT)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=b.new_page(viewport={'width':900,'height':560}); e=[]; pg.on('pageerror',lambda x:e.append(str(x)[:400])); pg.on('console',lambda m:e.append(m.text[:600]) if m.type=='error' and 'ERR_' not in m.text else None); pg.add_init_script('window.FIX=1;'); pg.goto(f'http://127.0.0.1:{PORT}/varos-uj?c={sys.argv[2]}&g=4'); pg.wait_for_function('window.READY===true',timeout=300000)
    pg.evaluate("()=>{const V=VAROS;V.jatek.zar();window.setIdo(16);V.jatek.belep(V.homeB)}"); pg.wait_for_function("VAROS.belso.aktiv",timeout=60000)
    r=pg.evaluate("""()=>{const V=VAROS,B=V.belso,K=B.K,T=B.terem,eb=T.eb,g=eb.g,S=eb.S,A=eb.A,R=V.renderer,rr=R.render.bind(R),TH=V.THREE,log=[],kep=[];if(!eb)return 'nincs eb';let now=performance.now();R.render=()=>{};const lep=()=>{now+=50;B.kep(.05,now)};let seged=7;const rn=()=>(seged=(seged*16807)%2147483647)/2147483647;const db={},atf=[];let minT=1e9,elozo='';
     const P=g.geometry.getAttribute('position').array,cs=g.geometry.getAttribute('cs').array,sl=g.geometry.getAttribute('sl').array,v=new TH.Vector3(),o=new TH.Vector3();const minY=()=>{const M=S.u.value;let m=9;for(let i=0;i<P.length/3;i+=3){o.set(0,0,0);for(let j=0;j<4;j++){const w=sl[i*4+j];if(!w)continue;v.set(P[i*3],P[i*3+1],P[i*3+2]).applyMatrix4(M[cs[i*4+j]]);o.addScaledVector(v,w)}m=Math.min(m,o.y)}return m*g.scale.x+g.position.y};
     const cam=B.kam,foto=(tx,tz,ty)=>{const a=g.rotation.y+1.15,q=g.position;let hx=q.x+Math.sin(a)*2.5,hz=q.z+Math.cos(a)*2.5;hx=Math.max(-T.w/2+.3,Math.min(T.w/2-.3,hx));hz=Math.max(-T.d/2+.3,Math.min(T.d/2-.3,hz));const kp=cam.position.clone(),kq=cam.quaternion.clone();cam.position.set(hx,1.15,hz);cam.lookAt(q.x,.42,q.z);cam.updateMatrixWorld();rr(T.sc,cam);kep.push(document.getElementById('c').toDataURL('image/jpeg',.9));cam.position.copy(kp);cam.quaternion.copy(kq)};
     let mY=9,mk={};for(let n=0;n<4200;n++){if(n%130===60){for(let q=0;q<20;q++){const x=(rn()-.5)*(T.w-1.4),z=(rn()-.5)*(T.d-1.4);if(B.uresE(x,z)){B.menj(x,z);break}}}lep();db[A.m]=(db[A.m]||0)+1;const s=Math.sin(g.rotation.y),c=Math.cos(g.rotation.y),dx=K.p[0]-g.position.x,dz=K.p[1]-g.position.z,h=Math.max(-.34,Math.min(.50,dx*s+dz*c)),t=Math.hypot(dx-s*h,dz-c*h);minT=Math.min(minT,t);if(t<.24)atf.push(n+' '+A.m+' '+t.toFixed(2)+(K.ut?' megy':' all'));if(n%40===0){const y=minY();if(y<mY)mY=y;const k=A.m;mk[k]=Math.min(mk[k]??9,+y.toFixed(3))}if(['ul','fek','setal','orul'].includes(A.m)&&A.m!==elozo&&kep.length<6&&A.t>(A.m==='fek'?1.6:1.0)&&!log.includes('k'+A.m)){elozo=A.m;log.push('k'+A.m);foto()}}
     return {db,minT,atf:atf.length,atfL:atf.slice(0,12),mk,kep,lejt:T.w+'x'+T.d}}""")
    if isinstance(r,str): print(r)
    else:
        K=r.pop('kep'); print(json.dumps(r,ensure_ascii=False)); im=[Image.open(io.BytesIO(base64.b64decode(x.split(',')[1]))) for x in K]; c=Image.new('RGB',(1800,560*((len(im)+1)//2)))
        for i,x in enumerate(im): c.paste(x,(i%2*900,i//2*560))
        c.save(sys.argv[1],quality=88)
    print(e[:4]); b.close()

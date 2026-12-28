# villog.py [HU|ES] [lépésköz] [óra] : villogáskereső – ugyanaz a kép 3 mm-rel odébb; ahol sok képpont nagyot változik, ott két lap egy síkban van
import sys,os,base64,io,json; sys.path.insert(0,'/tmp/sz')
from playwright.sync_api import sync_playwright
from PIL import Image; import numpy as np, cv2
import stub
PORT=9200+os.getpid()%300; stub.indit(PORT); NY=sys.argv[1] if len(sys.argv)>1 else 'HU'; MOD=sys.argv[2] if len(sys.argv)>2 else 'bolt'; ORA=float(sys.argv[3]) if len(sys.argv)>3 else 11.5
import time; t0=time.time()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=b.new_page(viewport={'width':640,'height':400}); e=[]; pg.on('pageerror',lambda x:e.append(str(x)[:300])); pg.set_default_timeout(500000); pg.add_init_script('window.FIX=1;'); pg.goto(f'http://127.0.0.1:{PORT}/varos-uj?c={NY}&g=4'); pg.wait_for_function('window.READY===true',timeout=300000)
    P=json.loads(pg.evaluate("""([mod,ora])=>{const V=VAROS;V.jatek.zar();window.setIdo(ora);V.renderer.setPixelRatio(1);V.renderer.setSize(640,400,false);const P=[];if(mod==='bolt'){const L=V.kirakatHely;for(let i=0;i<L.length;i+=4){const q=L[i],s=Math.sin(q.rot),k=Math.cos(q.rot);for(const [t,o] of [[9,3],[20,9],[34,14]])P.push([q.x+s*t+k*o,1.7,q.z+k*t-s*o,q.x,2.2,q.z,'bolt'+q.m+' '+t+'m'])}}else{V.landmarkGroups.forEach(g=>{const b=g.userData.b;if(!b)return;const st=V.STYLE[b.nev]||{d:20,w:20},s=Math.sin(g.rotation.y),k=Math.cos(g.rotation.y);for(const [t,o,y] of [[st.d/2+14,6,1.7],[st.d/2+45,25,14]])P.push([g.position.x+s*t+k*o,y,g.position.z+k*t-s*o,g.position.x,3,g.position.z,b.nev+' '+Math.round(t)+'m'])})}
      window.KEP2=async q=>{const c=V.camera,R=V.renderer,rr=R.render.bind(R);V.figP[0]=q[0];V.figP[1]=q[2];R.render=()=>{};for(let i=0;i<3;i++){V.marad=V.figP.slice();window.LEPKOCKA(.05,1000+i*50)}c.position.set(q[0],q[1],q[2]);V.lodFriss&&V.lodFriss();R.render=rr;V.fig.visible=false;const o=[];const dx=q[3]-q[0],dz=q[5]-q[2],l=Math.hypot(dx,dz);c.fov=52;c.near=.1;c.aspect=1.6;c.updateProjectionMatrix();R.shadowMap.autoUpdate=false;R.shadowMap.needsUpdate=true;for(const m of [0,.003]){c.position.set(q[0]-dz/l*m,q[1]+m*.5,q[2]+dx/l*m);c.lookAt(q[3],q[4],q[5]);c.updateMatrixWorld();R.render(V.scene,c);o.push(R.domElement.toDataURL('image/png').split(',')[1])}return o};return JSON.stringify(P)}""",[MOD,ORA])); print(len(P),'hely',flush=True); ki=[]
    for q in P:
        if time.time()-t0>560: print('idő'); break
        r=pg.evaluate("q=>KEP2(q)",q); a,c=[cv2.imdecode(np.frombuffer(base64.b64decode(x),np.uint8),1).astype(int) for x in r]; d=(np.abs(a-c).max(2)>28).astype(np.uint8); n=int(d.sum()); s=cv2.boxFilter(d.astype(np.float32),-1,(15,15)); m=float(s.max())
        if m>.12: y,x=np.unravel_index(s.argmax(),s.shape); print(q[6],'villog',n,'sűrűség %.2f'%m,'itt',x,y,[round(v,1) for v in q[:3]],flush=True); k=a.astype(np.uint8).copy(); k[d>0]=(0,0,255); cv2.circle(k,(int(x),int(y)),22,(0,255,255),2); ki.append((m,np.hstack([a.astype(np.uint8),k])))
    print('kész',e[:3]); b.close()
ki.sort(key=lambda x:-x[0]); 
if ki: cv2.imwrite(f'/tmp/w/rk/villog_{MOD}.jpg',np.vstack([k for _,k in ki[:6]]))

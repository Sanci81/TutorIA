# python3 dump.py ut|bent [id,id]   minden látható háló háromszögei világkoordinátában
import sys,os,base64,subprocess,json,collections; sys.path.insert(0,'/tmp/sz')
from playwright.sync_api import sync_playwright
import stub
PORT=9100+os.getpid()%300; stub.indit(PORT)
GY=r"""()=>{window.GYUJT=(gy,szur)=>{const V=VAROS,T=V.THREE,L=[];gy.updateMatrixWorld(true);const m=new T.Matrix4(),im=new T.Matrix4(),v=new T.Vector3();let g=0;const nev=[];
 const be=(geo,mx,mat,col,kie)=>{const P=geo.getAttribute('position'),C=geo.getAttribute('color'),I=geo.getIndex();if(!P)return;const n=I?I.count:P.count;const w=new Float32Array(P.count*3);for(let i=0;i<P.count;i++){v.fromBufferAttribute(P,i).applyMatrix4(mx);w[i*3]=v.x;w[i*3+1]=v.y;w[i*3+2]=v.z}
  const mats=[].concat(mat),dr=geo.drawRange,a0=Math.max(0,dr.start),a1=Math.min(n,dr.start+(dr.count===Infinity?n:dr.count));const o=new Float32Array(Math.floor((a1-a0)/3)*11);let k=0;for(let i=a0;i+2<a1;i+=3){for(let j=0;j<3;j++){const q=I?I.getX(i+j):i+j;o[k++]=w[q*3];o[k++]=w[q*3+1];o[k++]=w[q*3+2]}
   const q=I?I.getX(i):i,mt=mats[0],c=mt&&mt.color||{r:1,g:1,b:1};let r=c.r,gg=c.g,b=c.b;if(C&&mt&&mt.vertexColors){r*=C.getX(q);gg*=C.getY(q);b*=C.getZ(q)}if(mt&&mt.map)r=Math.max(0,r-.06*((mt.id%7)+1)/7);const s=x=>Math.max(0,Math.min(255,Math.round(Math.pow(Math.max(0,x),1/2.2)*255)));o[k++]=s(r)*65536+s(gg)*256+s(b);o[k++]=kie}L.push(o)};
 const lat=o=>{for(let q=o;q&&q!==gy.parent;q=q.parent)if(!q.visible)return false;return true};
 gy.traverse(o=>{if(!o.isMesh||o.isSkinnedMesh||!o.geometry||(szur?!szur(o):!lat(o)))return;const mt=[].concat(o.material)[0];if(!mt||mt.visible===false||mt.colorWrite===false)return;const id=nev.length;nev.push(o.name||(o.parent&&o.parent.name)||o.type);if(o.isInstancedMesh){for(let i=0;i<o.count;i++){o.getMatrixAt(i,im);if(im.elements[0]**2+im.elements[1]**2+im.elements[2]**2<1e-6)continue;m.multiplyMatrices(o.matrixWorld,im);be(o.geometry,m,mt,null,id)}}else if(!o.geometry.isInstancedBufferGeometry)be(o.geometry,o.matrixWorld,mt,null,id)});
 let n=0;L.forEach(a=>n+=a.length);const f=new Float32Array(n);n=0;L.forEach(a=>{f.set(a,n);n+=a.length});window.KIF=new Uint8Array(f.buffer);return [f.length/11,nev]};
 window.DARAB=(a,b)=>{const u=window.KIF.subarray(a,b);let s='';for(let i=0;i<u.length;i+=32768)s+=String.fromCharCode.apply(null,u.subarray(i,i+32768));return btoa(s)}}"""
def ki(pg,nev):
    N=pg.evaluate("()=>window.KIF.length"); f=open(f'/tmp/w/rk/{nev}.bin','wb'); D=24*1024*1024-(24*1024*1024)%3
    for a in range(0,N,D): f.write(base64.b64decode(pg.evaluate("([a,b])=>window.DARAB(a,b)",[a,min(N,a+D)])))
    f.close(); return N
def nez(nev,pad=0,vx=.03):
    r=subprocess.run(["timeout","120",'/tmp/w/rk/resz',f'/tmp/w/rk/{nev}.bin',str(pad),str(vx)],capture_output=True,text=True).stdout.split('\n'); l=[x for x in r if x.startswith('LEB')]; s=sorted([x for x in r if x.startswith('SIK')],key=lambda x:-float(x.split()[1])); return l,s
if __name__=='__main__':
    mod=sys.argv[1]; csak=sys.argv[2].split(',') if len(sys.argv)>2 else None; NY=os.environ.get('NY','HU')
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--js-flags=--max-old-space-size=6000']); pg=b.new_page(viewport={'width':320,'height':200}); e=[]; pg.on('pageerror',lambda x:e.append(str(x)[:300])); pg.add_init_script('window.FIX=1;'); pg.set_default_timeout(900000); pg.goto(f'http://127.0.0.1:{PORT}/varos-uj?c={NY}&g=4'); pg.wait_for_function('window.READY===true',timeout=300000); pg.evaluate(GY); pg.evaluate("()=>{const V=VAROS;window.setIdo(11.5);V.jatek.zar();V.kovet||window.walkMode();V.renderer.render=()=>{};}")
        def irj(nev,l,s,mx=14):
            print(f'== {nev}: lebeg {len(l)}, egy síkban {len(s)}',flush=True)
            for x in l[:mx]+s[:mx]: print('   ',x)
        if mod=='ut':
            N=pg.evaluate("()=>VAROS.landmarkGroups.map((g,i)=>g.userData.b?g.userData.b.nev:'?'+i)")
            for i,nv in enumerate(N):
                if csak and nv not in csak: continue
                pg.evaluate("i=>{const g=VAROS.landmarkGroups[i];const k=new VAROS.THREE.Matrix4();window.GYUJT(g,o=>{for(let q=o;q&&q!==g;q=q.parent)if(!q.visible&&!/belso|kozel/.test(q.name||''))return false;return true})}",i); ki(pg,'q'); l,s=nez('q',.35); irj(nv,l,s,6)
        elif mod=='lod':
            n=pg.evaluate("()=>{window.LK=[];VAROS.LODOK.forEach((L,i)=>L.K.forEach((k,m)=>{const x=L.lista.find(o=>o.m===m);if(x)window.LK.push([i,m,k,x])}));return window.LK.map(q=>q[0]+'/'+q[1]+' n='+VAROS.LODOK[q[0]].lista.filter(o=>o.m===q[1]).length+' '+q[2].length)}")
            for i,nv in enumerate(n):
                pg.evaluate("i=>{const T=VAROS.THREE,[a,m,k,x]=window.LK[i],g=new T.Group();const me=k[0]&&k[0].isObject3D?[k[0]]:[k[0]];me.forEach(o=>{if(o.isMesh)g.add(new T.Mesh(o.geometry,o.material));else if(o.geometry)g.add(new T.Mesh(o.geometry,o.material||new T.MeshBasicMaterial()))});window.GYUJT(g,()=>true)}",i); ki(pg,'q'); l,s=nez('q',.02); 
                if l or s: irj('LOD '+nv,l,s,6)
        elif mod=='kor':
            H=json.loads(pg.evaluate("()=>JSON.stringify((VAROS.BOLTOK||[]).map(b=>[b.x,b.z,b.nev||b.id]))")) if not csak else [[*map(float,c.split('/')),c] for c in csak]
            for x,z,nv in H:
                pg.evaluate("([x,z])=>{const V=VAROS;V.kovet||window.walkMode();V.lodFriss;window.setIdo(11.5);V.figP[0]=x;V.figP[1]=z;V.lodFriss&&V.lodFriss();V.nagyFriss&&V.nagyFriss();for(let i=0;i<3;i++){V.figP[0]=x;V.figP[1]=z;V.camera.position.set(x,4,z);V.lepes.forEach(f=>{try{f(.3,performance.now())}catch(e){}})}const B=new V.THREE.Box3(),c=new V.THREE.Vector3(),s=new V.THREE.Vector3();V.scene.updateMatrixWorld(true);const gep=new Set();V.vehObjs.forEach(o=>o&&o.traverse(q=>gep.add(q)));window.GYUJT(V.scene,o=>{for(let q=o;q;q=q.parent)if(!q.visible)return false;if(gep.has(o)||o.material.transparent)return false;return true})}",[x,z]); 
                import numpy as np; ki(pg,'q'); a=np.fromfile('/tmp/w/rk/q.bin',np.float32).reshape(-1,11); c=a[:,:9].reshape(-1,3,3).mean(1); a=a[(np.abs(c[:,0]-x)<45)&(np.abs(c[:,2]-z)<45)]; a[:,[0,3,6]]-=round(x); a[:,[2,5,8]]-=round(z); a.tofile('/tmp/w/rk/q.bin'); l,s=nez('q',.35); irj(f'hely {nv} ({len(a)})',l,s,10)
        elif mod=='jarmu':
            n=pg.evaluate("()=>VAROS.vehObjs.map((o,i)=>o?[i,VAROS.F.vehicles[i].kind,!!VAROS.F.vehicles[i].parked]:null).filter(Boolean)"); lat=set()
            for i,k,pk in n:
                r=pg.evaluate("i=>{const T=VAROS.THREE,o=VAROS.vehObjs[i],p=o.parent,g=new T.Group();const c=o.clone(true);c.position.set(0,0,0);c.rotation.set(0,0,0);g.add(c);const r=window.GYUJT(g,()=>true);return r[0]}",i)
                if (k,r) in lat: continue
                lat.add((k,r)); ki(pg,'q'); l,s=nez('q',.02); irj(f'jármű {i} {k} {r}',l,s,8)
        else:
            for id in pg.evaluate("Object.keys(window.BELSO.TEREM)"):
                if csak and id not in csak: continue
                r=pg.evaluate("""async id=>{const V=VAROS,J=V.jatek,b=J.EPID[id]||(id==='otthon'?V.homeB:null)||(/^var_/.test(id)?J.EPID.var:null);if(!b)return null;if(V.belso.aktiv)V.belso.zar();J.tedd(b.node===undefined?b.kapu:b.node);await V.belso.nyit(id,b);J.zar();for(let i=0;i<4;i++)V.belso.kep(.05,2000+i*50);const T=V.belso.terem,N=T.npc.map(n=>n.g).concat(V.belso.gyerek?[V.belso.gyerek.g]:[]);return window.GYUJT(T.sc,o=>{for(let q=o;q;q=q.parent){if(!q.visible||N.includes(q))return false}return true})}""",id)
                if not r: print(id,'nincs'); continue
                ki(pg,'q'); l,s=nez('q',.05); irj(id,l,s,8 if not csak else 40)
        print('hiba',e[:4]); b.close()

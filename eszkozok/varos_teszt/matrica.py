# átlátszó hátterű oldalképek a város modelljeiből (feladatok rajzaihoz)
import sys,json,io,base64; sys.path.insert(0,'/tmp/sz'); sys.path.insert(0,'/tmp/w')
import film_vesz as F, film4, stub, numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
F.W,F.H=900,600; stub.indit(8735)
KOZ='''()=>{window.MATT=(c,f,L,HH,w,h,box,el,yw)=>{const V=VAROS,T=V.THREE,R=V.renderer,up=new T.Vector3(0,1,0);const d0=new T.Vector3().crossVectors(up,f).normalize();const d=d0.clone().applyAxisAngle(up,yw||0);const cam=new T.OrthographicCamera(-L/2,L/2,HH-.12,-.12,.1,60);const e=el||0;cam.position.copy(c).addScaledVector(d,-25*Math.cos(e));cam.position.y=c.y+25*Math.sin(e);cam.up.set(0,1,0);cam.lookAt(c.x,c.y,c.z);cam.updateMatrixWorld();cam.updateProjectionMatrix();
 const s=V.scene,rejt=[];s.traverse(o=>{if(o.visible&&(o.isSprite||o.isPoints||o.isLine||(o.material&&(o.material.isShaderMaterial||o.name==='eg')))){rejt.push(o);o.visible=false;}});const bg=s.background,fg=s.fog,al=R.shadowMap.autoUpdate;s.fog=null;const sd=d0,P=(n,p)=>new T.Plane().setFromNormalAndCoplanarPoint(n,p);
 R.clippingPlanes=[P(f.clone(),c.clone().addScaledVector(f,-box[0])),P(f.clone().negate(),c.clone().addScaledVector(f,box[0])),P(sd.clone(),c.clone().addScaledVector(sd,-box[1])),P(sd.clone().negate(),c.clone().addScaledVector(sd,box[1])),P(up.clone(),new T.Vector3(0,c.y+(box[2]||.02),0))];
 const sz=new T.Vector2();R.getSize(sz);const pr=R.getPixelRatio();R.setPixelRatio(1);R.setSize(w,h,false);const ki=[];for(const q of ['#000000','#ffffff']){s.background=new T.Color(q);R.render(s,cam);ki.push(R.domElement.toDataURL('image/png'));}R.clippingPlanes=[];s.background=bg;s.fog=fg;rejt.forEach(o=>o.visible=true);R.setPixelRatio(pr);R.setSize(sz.x,sz.y,false);return ki;};}'''
def ossze(k):
    a,b=[np.asarray(Image.open(io.BytesIO(base64.b64decode(x.split(',')[1]))).convert('RGB')).astype(np.float32) for x in k]
    al=1-(b-a).mean(2)/255; al=np.clip(al,0,1); c=np.where(al[...,None]>.004,a/np.maximum(al[...,None],.004),0); return Image.fromarray(np.dstack([np.clip(c,0,255),al*255]).astype(np.uint8),'RGBA')
if __name__=='__main__':
    with sync_playwright() as p:
        F.J['q']=(4,11,None,film4.KZ+"window.REJT=1;const T=V.THREE;const F2=V.F;window.JV=k=>{const L=F2.vehicles.map((v,i)=>[v,i]).filter(q=>q[0].kind===k&&!q[0].taxi);return L;};","u=>window.KK||[0,60,0,1,0,1]")
        b,pg,e=F.lap(p,8735,'HU'); F.elo(pg,'q'); pg.evaluate(KOZ)
        print(pg.evaluate("()=>JSON.stringify(['auto','busz'].map(k=>JV(k).slice(0,12).map(q=>{const o=VAROS.vehObjs[q[1]];return [q[1],q[0].col,o&&o.position.x|0,o&&o.position.z|0,o&&o.visible,Object.keys(o||{}).length]})))"))
        def allj(js):
            pg.evaluate("js=>{const V=VAROS;"+js+"}",'')
            for i in range(3): F.kep(pg,.5,.02,9000+i*40)
        for nev,js in (('auto',"JV('auto')"),('busz',"JV('busz')")):
            n=pg.evaluate(js+'.length')
            for k in range(min(n,int(sys.argv[1]) if nev=='auto' else 2)):
                pg.evaluate("([js,k])=>{const q=eval(js)[k],o=VAROS.vehObjs[q[1]];window.OO=o;const p=o.position;kz2=0;window.KK=[p.x+9,3,p.z+9,p.x,1,p.z];}",[js,k])
                for i in range(2): F.kep(pg,.5,.001,9000+i*40)
                r=pg.evaluate("([L,H,w,h,bx])=>{const T=VAROS.THREE,o=OO,f=new T.Vector3(1,0,0).applyQuaternion(o.getWorldQuaternion(new T.Quaternion()));f.y=0;f.normalize();const c=o.getWorldPosition(new T.Vector3());return MATT(c,f,L,H,w,h,bx,.10,.16)}",[5.2,2.2,832,352,[2.6,1.02]] if nev=='auto' else [12.4,3.7,992,296,[6.1,1.9]])
                ossze(r).save(f'/tmp/w/p32/m_{nev}_{k}.png')
        pg.evaluate("()=>{const V=VAROS,b=V.biciklisek[0];window.BB=b;b.u=b.s.h*.35;b.v=4;const p=b.s.hol(b.u);window.KK=[p[0]+6,2,p[1]+6,p[0],1,p[1]];}")
        for i in range(3): F.kep(pg,.5,.03,9000+i*40)
        for k in range(7):
            F.kep(pg,.5,.001,9200+k*33)
            r=pg.evaluate("k=>{const V=VAROS,T=V.THREE,b=BB;return 0}",k)
            for i in range(4): F.kep(pg,.5,1.0/4.0/6*1.05/4*4.3,9300+k*200+i*40) if False else F.kep(pg,.5,.045,9300+k*200+i*40)
            pg.evaluate("()=>{const b=BB,p=b.p;window.KK=[p[0]+6,2,p[1]+6,p[0],1,p[1]]}")
            r=pg.evaluate("()=>{const V=VAROS,T=V.THREE,b=BB,o=b.g;window.FF=(window.FF||[]);FF.push(b.f);const f=new T.Vector3(0,0,1).applyQuaternion(o.getWorldQuaternion(new T.Quaternion()));f.y=0;f.normalize();const c=o.position.clone();return MATT(c,f,2.2,2.0,440,400,[1.2,.55],.06,.12)}")
            ossze(r).save(f'/tmp/w/p32/m_bic_{k}.png')
        print(pg.evaluate("FF"),e[:3]); b.close()

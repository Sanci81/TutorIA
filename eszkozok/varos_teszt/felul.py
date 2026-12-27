import sys,json,base64,io,os; sys.path.insert(0,'/tmp/sz')
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw
import stub
PORT=9500+os.getpid()%300; stub.indit(PORT); ki=[]; IDS=sys.argv[2].split(',') if len(sys.argv)>2 else None
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=b.new_page(viewport={'width':700,'height':600}); e=[]; pg.on('pageerror',lambda x:e.append(str(x)[:300])); pg.add_init_script('window.FIX=1;'); pg.goto(f'http://127.0.0.1:{PORT}/varos-uj?c=HU&g=4'); pg.wait_for_function('window.READY===true',timeout=200000)
    pg.evaluate("()=>{window.setIdo(11);VAROS.jatek.zar();VAROS.kovet||window.walkMode()}")
    ids=IDS or pg.evaluate("Object.keys(BELSO.TEREM)"); print(ids)
    for id in ids:
        try:
            r=pg.evaluate("""async id=>{const V=VAROS,J=V.jatek,b=J.EPID[id]||V.homeB;if(V.belso.aktiv)V.belso.zar();J.tedd(b.node===undefined?b.kapu:b.node);await V.belso.nyit(id,b);J.zar&&J.zar();V.belso.kep(.05,2000);const T=V.belso.terem,TH=V.THREE;const R=V.renderer,c=new TH.OrthographicCamera(-1,1,1,-1,.1,100),m=Math.max(T.w/700*600,T.d)/2+.4;c.left=-m*7/6;c.right=m*7/6;c.top=m;c.bottom=-m;c.position.set(0,(T.kint?30:(T.h||3)-.25),0);c.up.set(0,0,-1);c.lookAt(0,0,0);c.updateProjectionMatrix();R.render(T.sc,c);const G=T.gk[0];let s='';return [document.getElementById('c').toDataURL('image/jpeg',.85),m,T.w,T.d,T.kint?1:0,T.arus?[T.arus.e.g.position.x,T.arus.e.g.position.z,T.arus.x,T.arus.z]:0,T.pont.map(q=>[q.x,q.z,q.beszed?1:0]),T.nx,T.nz,Array.from(G),T.npc.map(e=>[e.g.position.x,e.g.position.z]),T.akad.map(a=>[a.x,a.z,a.w,a.d,a.rot,a.sz||0])]}""",id)
            a=Image.open(io.BytesIO(base64.b64decode(r[0].split(',')[1]))).convert('RGB').resize((700,600)); d=ImageDraw.Draw(a); m=r[1]; f=lambda x,z:(350+x/m*300,300+z/m*300)
            json.dump(r[2:],open(f'/tmp/w/felul_{id}.json','w'))
            for i,g in enumerate(r[9]):
                if g: x,z=f((i%r[7]+.5)*.25-r[2]/2,(i//r[7]+.5)*.25-r[3]/2); d.point((x,z),fill=(255,0,0))
            for q in r[6]: x,z=f(q[0],q[1]); d.ellipse([x-5,z-5,x+5,z+5],outline=(0,60,255) if q[2] else (0,180,0),width=3)
            step=1 if m<9 else 5
            for k in range(-40,41,step):
                x,z=f(k,0); d.text((x,2),str(k),fill=(200,0,200)); x,z=f(0,k); d.text((2,z),str(k),fill=(200,0,200))
            d.text((300,20),id,fill=(255,0,0)); ki.append(a)
        except Exception as x: print(id,'HIBA',str(x)[:200])
    print(e[:3]); b.close()
o=4; c=Image.new('RGB',(470*o,403*((len(ki)+o-1)//o)))
for i,a in enumerate(ki): c.paste(a.resize((470,403)),(i%o*470,i//o*403))
c.save(sys.argv[1],quality=86)

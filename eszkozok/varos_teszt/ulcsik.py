# python3 ulcsik.py ki.jpg id ülésindex  -> képsor leülés+felállás, talpcsúszás mérés
import sys,io,base64,json,os; sys.path.insert(0,'/tmp/sz')
from playwright.sync_api import sync_playwright
from PIL import Image
import stub
PORT=9300+os.getpid()%90; stub.indit(PORT); KI,ID,IX=sys.argv[1],sys.argv[2],int(sys.argv[3]); ims=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=b.new_page(viewport={'width':520,'height':520}); e=[]; pg.on('pageerror',lambda x:e.append(str(x)[:600])); pg.add_init_script('window.FIX=1;'); pg.goto(f'http://127.0.0.1:{PORT}/varos-uj?c=HU&g=4'); pg.wait_for_function('window.READY===true',timeout=300000)
    print(pg.evaluate("""async ([id,ix])=>{const V=VAROS,J=V.jatek;window.setIdo(12);J.zar&&J.zar();window.walkMode&&window.walkMode();const b=J.EPID[id];J.tedd(b.node===undefined?b.kapu:b.node);const R=V.renderer.render.bind(V.renderer);V.renderer.render=()=>{};for(let i=0;i<6;i++)LEPKOCKA(.05,1000+i*50);V.renderer.render=R;await V.belso.nyit(id,b);
      const B=V.belso,K=B.K,L=B.terem.ulo.filter(q=>B.ulJo?B.ulJo(q):1);window.Q0=L[ix%L.length];const q=Q0;window.TT=[];
      const off=()=>{V.renderer.render=()=>{}},on=()=>{V.renderer.render=R};window.LEP=(n)=>{off();for(let i=0;i<n;i++){B.kep(1/30,window.TK=(window.TK||2000)+33);const E=B.gyerek,o=E.hely('fejLabB',[0,0,0]);const f=c=>{const v=E.hely(c,[0.08*(c.endsWith('B')?1:-1),.05,.0]);v.applyAxisAngle(new V.THREE.Vector3(0,1,0),E.g.rotation.y).add(E.g.position);return v.toArray().map(x=>+x.toFixed(3))};const h=f('fej');TT.push([E.klip,+E.t.toFixed(2),f('fejLabB'),f('fejLabJ'),E.g.position.toArray().map(x=>+x.toFixed(3)),!!K.ulMod])}on()};
      B.leul(q);let n=0;while(!K.ulMod&&n++<600)LEP(1);const s=Math.sin(q.ry+1.25),c=Math.cos(q.ry+1.25);K.nezet=[[q.x+s*2.1,q.y+1.15,q.z+c*2.1],[q.x+.2*Math.sin(q.ry),q.y+.55,q.z+.2*Math.cos(q.ry)]];return [L.length,q.x,q.z,q.y,q.m,n,JSON.stringify(q.be||0)]}""",[ID,IX]))
    def kep():
        r=pg.evaluate("()=>{LEP(5);VAROS.belso.vagas();const n=TT.length;VAROS.belso.kep(.0001,TK);return document.getElementById('c').toDataURL('image/jpeg',.9)}"); ims.append(Image.open(io.BytesIO(base64.b64decode(r.split(',')[1]))).convert('RGB').resize((260,260)))
    for i in range(16): kep()
    pg.evaluate("()=>{LEP(20);VAROS.belso.felall()}")
    for i in range(12): kep()
    T=pg.evaluate("TT"); b.close(); print(e[:3])
for n in range(1,len(T)):
    a,c=T[n-1],T[n]
    if c[0]=='leul' and a[0]=='leul':
        d=[((c[k][0]-a[k][0])**2+(c[k][2]-a[k][2])**2)**.5 for k in (2,3)]
        if max(d)>.004: print('CSUSZ',n,c[1],d)
    j=((c[4][0]-a[4][0])**2+(c[4][2]-a[4][2])**2)**.5
    if a[0]!=c[0]: print(n,a[0],a[1],'->',c[0],c[1],'gyoker ugras %.3f'%j,'labB',a[2],c[2])
o=7; c=Image.new('RGB',(260*o,260*((len(ims)+o-1)//o)))
for i,x in enumerate(ims): c.paste(x,(i%o*260,i//o*260))
c.save(KI,quality=88)

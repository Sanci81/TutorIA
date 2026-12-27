# ajtónyíláson át látszó VALÓDI belső terek: egy kép minden épületről, a külső kamera helyéről fényképezve → web/uj/ajto_kep.js
import sys,json,base64,io,os; sys.path.insert(0,'/tmp/sz')
from playwright.sync_api import sync_playwright
from PIL import Image
import stub
PORT=9820; stub.indit(PORT); KI={}; N=320
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=b.new_page(viewport={'width':512,'height':512}); e=[]; pg.on('pageerror',lambda x:e.append(str(x)[:300])); pg.add_init_script('window.FIX=1;'); pg.goto(f'http://127.0.0.1:{PORT}/varos-uj?c=HU&g=4'); pg.wait_for_function('window.READY===true',timeout=200000)
    pg.evaluate("()=>{window.setIdo(11);VAROS.jatek.zar();VAROS.kovet||window.walkMode()}")
    ids=pg.evaluate("Object.keys(VAROS.AJTOK).filter(k=>!VAROS.AJTOK[k].nemvag&&BELSO.TEREM[k])")
    for id in ids:
        try:
            r=pg.evaluate("""async id=>{const V=VAROS,J=V.jatek,b=J.EPID[id]||V.homeB,A=V.AJTOK[id];if(V.belso.aktiv)V.belso.zar();J.tedd(b.node===undefined?b.kapu:b.node);await V.belso.nyit(id,b);J.zar&&J.zar();const T=V.belso.terem,TH=V.THREE,R=V.renderer;const RR=R.render;R.render=()=>{};for(let i=0;i<20;i++)V.belso.kep(.05,2000+i*50);R.render=RR;V.belso.gyerek.g.visible=false;T.pont.forEach(q=>{if(q.s.isSprite)q.s.visible=false});(T.elol||[]).forEach(m=>m.visible=false);
             const ax=T.ajto[0],zf=T.d/2,X=A.w/2+1.2,H=A.h+.25,c=new TH.PerspectiveCamera(50,1,.1,120);T.npc.forEach(e=>{if(e.g.position.z>zf-1.6&&Math.abs(e.g.position.x-ax)<1.2)e.g.visible=false});c.position.set(ax,2.6,zf+6.2);c.rotation.set(0,0,0);c.updateMatrixWorld();const n=6.2-.25,D=6.2+A.m,s=n/D;c.projectionMatrix.makePerspective(-X*s,X*s,(H-2.6)*s,(0-1.0-2.6)*s,n,140);c.projectionMatrixInverse.copy(c.projectionMatrix).invert();const o=new TH.Vector2();R.getSize(o);R.setPixelRatio(1);R.setSize(512,512,false);c.updateProjectionMatrix=()=>{};R.render(T.sc,c);const u=document.getElementById('c').toDataURL('image/png');R.setSize(o.x,o.y,false);return u}""",id)
            KI[id]=Image.open(io.BytesIO(base64.b64decode(r.split(',')[1]))).convert('RGB').resize((N,N),Image.LANCZOS)
        except Exception as x: print(id,'HIBA',str(x)[:200])
    print(len(KI),e[:2]); b.close()
o=6; L=Image.new('RGB',(N*o,N*((len(KI)+o-1)//o)))
for i,(k,v) in enumerate(KI.items()): L.paste(v,(i%o*N,i//o*N))
L.save('/tmp/w/ajtokep.jpg',quality=90); B=io.BytesIO(); L.save(B,'WEBP',quality=76,method=6)
open('/tmp/sz/web/uj/ajto_kep.js','w').write('/* Az ajtón át látszó belső terek (készíti: eszkozok/varos_teszt/ajtokep.py) */\nwindow.AJTOKEP = {o: %d, s: %d, ids: %s, u: "data:image/webp;base64,%s"};\n'%(o,(len(KI)+o-1)//o,json.dumps(list(KI)),base64.b64encode(B.getvalue()).decode())); print(L.size,len(B.getvalue()))

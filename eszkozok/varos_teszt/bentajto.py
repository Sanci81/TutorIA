import sys,json,base64,io,os; sys.path.insert(0,'/tmp/sz')
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw
import stub
PORT=9600+os.getpid()%90; stub.indit(PORT); KI=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=b.new_page(viewport={'width':420,'height':340}); e=[]; pg.on('pageerror',lambda x:e.append(str(x)[:300])); pg.add_init_script('window.FIX=1;'); pg.goto(f'http://127.0.0.1:{PORT}/varos-uj?c=HU&g=4'); pg.wait_for_function('window.READY===true',timeout=200000)
    pg.evaluate("()=>{window.setIdo(11);VAROS.jatek.zar();VAROS.kovet||window.walkMode()}")
    ids=sys.argv[2].split(',') if len(sys.argv)>2 else pg.evaluate("Object.keys(BELSO.TEREM)")
    for id in ids:
        try:
            r=pg.evaluate("""async id=>{const V=VAROS,J=V.jatek,b=J.EPID[id]||V.homeB;if(V.belso.aktiv)V.belso.zar();J.tedd(b.node===undefined?b.kapu:b.node);await V.belso.nyit(id,b);J.zar&&J.zar();const T=V.belso.terem,R=V.renderer,RR=R.render;R.render=()=>{};for(let i=0;i<10;i++)V.belso.kep(.05,2000+i*50);R.render=RR;V.belso.gyerek.g.visible=false;T.pont.forEach(q=>{if(q.s.isSprite)q.s.visible=false});const S=T.ajtoSz,a=T.ajto;if(!a)return null;T.npc.forEach(e=>{if(e.g.position.z>T.d/2-4.5&&Math.abs(e.g.position.x-a[0])<2)e.g.visible=false});if(S){S.ny=.9;S.cel=1;S.kesz=false;S.lep(1)}(T.elol||[]).forEach(m=>m.visible=true);
             const TH=V.THREE,c=new TH.PerspectiveCamera(52,420/340,.1,200);c.position.set(a[0]+1.1,1.9,T.d/2-3.6);c.lookAt(a[0],1.15,T.d/2);R.setSize(420,340,false);R.render(T.sc,c);return [document.getElementById('c').toDataURL('image/jpeg',.85),!!S]}""",id)
            if r: im=Image.open(io.BytesIO(base64.b64decode(r[0].split(',')[1]))).convert('RGB').resize((420,340)); ImageDraw.Draw(im).text((5,5),id+(' ajtó' if r[1] else ' -'),fill=(255,0,0)); KI.append(im)
        except Exception as x: print(id,'HIBA',str(x)[:200])
    print(len(KI),e[:2]); b.close()
o=5; c=Image.new('RGB',(420*o,340*((len(KI)+o-1)//o)))
for i,k in enumerate(KI): c.paste(k,(i%o*420,i//o*340))
c.thumbnail((1900,2600)); c.save(sys.argv[1],quality=86)

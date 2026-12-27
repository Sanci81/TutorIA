# vas.py ki.jpg '{"pekseg":["csiga"]}' 1,2,3,..  [oldal]   — vásárlási jelenet kockái; üres időlistával csak a pult mérése
import sys, json, base64, io, os; sys.path.insert(0,'/tmp/sz')
from playwright.sync_api import sync_playwright
from PIL import Image
import stub
PORT=8900+os.getpid()%90; stub.indit(PORT); ki=[]; L=json.loads(sys.argv[2]); T=[float(x) for x in sys.argv[3].split(',') if x]; OLD=sys.argv[4] if len(sys.argv)>4 else 'varos-uj?c=HU&g=4'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=b.new_page(viewport={'width':760,'height':560}); e=[]; pg.on('pageerror',lambda x:e.append('HIBA '+str(x)[:900])); pg.add_init_script('window.FIX=1;'); pg.goto(f'http://127.0.0.1:{PORT}/'+OLD); pg.wait_for_function('window.READY===true',timeout=200000)
    pg.evaluate("()=>{const V=VAROS;window.setIdo(11.5);V.jatek.zar();V.kovet||window.walkMode();window.VASART=1;window.BLEP=(n,d)=>{const R=V.renderer.render.bind(V.renderer);V.renderer.render=()=>{};for(let i=0;i<n;i++)V.belso.kep(d||.05,2000+i*50);V.renderer.render=R;};window.NAGY=()=>document.getElementById('c').toDataURL('image/jpeg',.9)}")
    for ID,aru in L.items():
        try:
            UJRA=ID.endswith('+'); ID=ID.rstrip('+')
            if not UJRA: pg.evaluate("""async id=>{const V=VAROS,J=V.jatek,b=J.EPID[id];if(V.belso.aktiv)await J.kilep();J.tedd(b.node===undefined?b.kapu:b.node);await V.belso.nyit(id,b);J.zar&&J.zar();BLEP(20)}""",ID)
            m=pg.evaluate("()=>{const R=VAROS.belso.terem,q=R.arus,S=q.e.g.position,tv=Math.hypot(S.x-q.x,S.z-q.z),t0=performance.now(),w=[(q.x-S.x)/tv,(q.z-S.z)/tv],m=VAROS.pultMeres(R,S,w,tv,(z,v)=>VAROS.belso.uresE(S.x+w[0]*(z[1]+.3)+w[1]*v,S.z+w[1]*(z[1]+.3)-w[0]*v));m.ms=Math.round(performance.now()-t0);m.tv=+tv.toFixed(2);const us=Math.max(0,m.u0-.25),uc=Math.min(tv+.15,m.u1+.24);m.res=+((uc-.46)-(us+.66)).toFixed(2);return JSON.stringify(m,(k,v)=>typeof v==='number'?+v.toFixed(2):v)}")
            print(ID,m,e[:3],flush=True)
            if T:
                pg.evaluate("""([a,id,esz])=>{VAROS.vasarMost=null;VAROS.vasarlas(a.map(x=>[x,1]),esz,id,()=>{window.VASKESZ=1})}""",[aru,ID,pg.evaluate("a=>a.filter(x=>JATEK.HELYBEN.includes(x))",aru)])
                for _ in range(60):
                    pg.evaluate("BLEP(12)"); pg.wait_for_timeout(60)
                    if pg.evaluate("!!VAROS.vasarMost"): break
                for t in T:
                    pg.evaluate("t=>{let i=0;while(VAROS.vasarMost&&VAROS.vasarMost().t<t-.02&&i++<900)BLEP(1,Math.min(.05,Math.max(.01,t-VAROS.vasarMost().t)));VAROS.belso.kep(.001,9000)}",t); ki.append(Image.open(io.BytesIO(base64.b64decode(pg.evaluate("NAGY()").split(',')[1]))).convert('RGB'))
                pg.evaluate("()=>{for(let i=0;i<200;i++)BLEP(1)}"); pg.wait_for_timeout(2500); pg.evaluate('BLEP(5)'); ki.append(Image.open(io.BytesIO(base64.b64decode(pg.evaluate("(VAROS.belso.K.cy=2.4,VAROS.belso.kep(.001,9000),VAROS.belso.kep(1,9000),NAGY())").split(',')[1]))).convert('RGB')); print('  vege',pg.evaluate("JSON.stringify(VAROS.vasarMost&&[VAROS.vasarMost().VEGE,VAROS.vasarMost().TA,VAROS.vasarMost().CS])"),e[:3],flush=True); e.clear()
        except Exception as x: print(ID,'HIBA',str(x)[:600],e[:3],flush=True)
    b.close()
if ki:
    w,h=620,457; o=3; c=Image.new('RGB',(w*o,h*((len(ki)+o-1)//o)))
    for i,k in enumerate(ki): c.paste(k.resize((w,h)),((i%o)*w,(i//o)*h))
    c.save(sys.argv[1],quality=88)

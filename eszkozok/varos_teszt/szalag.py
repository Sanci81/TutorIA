# a bőrönd levétele a szalagról: szalag.py ki.jpg mp,mp,...
import sys,io,base64,time; sys.path.insert(0,'/tmp/sz')
from playwright.sync_api import sync_playwright
from PIL import Image
import stub
stub.indit(9377); KI=sys.argv[1]; T=[float(x) for x in sys.argv[2].split(',')]; ki=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=b.new_page(viewport={'width':760,'height':520}); e=[]; pg.on('pageerror',lambda x:e.append(str(x)[:500]))
    pg.add_init_script('window.FIX=1;window._bevTeljes=1;window.VARJ5=1e9;window.BEVIDO=20.5;'); pg.goto('http://127.0.0.1:9377/varos-uj?c=HU&g=4'); pg.wait_for_function('window.READY===true',timeout=150000)
    pg.evaluate("()=>{VAROS.bevezeto(false).catch(e=>{window._bhiba=String(e&&e.stack||e)})}"); time.sleep(.5); pg.evaluate("[...document.querySelectorAll('.vj-p button')].filter(b=>/Kész|Listo/.test(b.textContent))[0].click()")
    pg.evaluate("""async()=>{const V=VAROS,R=V.renderer.render.bind(V.renderer);V.renderer.render=()=>{};let i=0;while(!(V._bevRes&&V.belso.aktiv)&&!window._bhiba){V.helyette&&V.helyette(.1,1000+i*50);if(++i%6==0||!V.helyette)await new Promise(r=>setTimeout(r,0))}V.renderer.render=R;[...document.querySelectorAll('button')].filter(b=>/Tovább/.test(b.textContent))[0].click()}""")
    t=0
    pg.evaluate("""async()=>{const V=VAROS,R=V.renderer.render.bind(V.renderer);V.renderer.render=()=>{};let i=0;window.FIX=0;let vt=performance.now();performance.now=()=>vt;window._elo=d=>{vt+=d*1000};const el=()=>V.belso.terem.npc.some(e=>e.klipA==='levesz');while(!el()&&i<1500){_elo(.04);V.belso.kep(.04,performance.now());if(++i%2==0)await new Promise(r=>setTimeout(r,0))}V.renderer.render=R;window._n=i}""")
    for x in T:
        r=pg.evaluate("""async d=>{const V=VAROS,R=V.renderer.render.bind(V.renderer);V.renderer.render=()=>{};for(let s=0;s<d;s+=.03)_elo(.03),V.belso.kep(.03,performance.now());V.renderer.render=R;V.belso.kep(.001,performance.now());return [window._n,window._bhiba,document.getElementById('c').toDataURL('image/jpeg',.9)]}""",x-t); t=x; print(x,r[0],r[1],e[:2]); ki.append(Image.open(io.BytesIO(base64.b64decode(r[2].split(',')[1]))).convert('RGB'))
    b.close()
c=Image.new('RGB',(475*4,325*((len(ki)+3)//4)))
for i,k in enumerate(ki): c.paste(k.resize((475,325)),((i%4)*475,(i//4)*325))
c.save(KI,quality=88)

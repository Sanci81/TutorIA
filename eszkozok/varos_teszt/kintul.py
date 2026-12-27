import sys,os,io,base64; sys.path.insert(0,'/tmp/sz')
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw
import stub
PORT=9400+os.getpid()%90; stub.indit(PORT); KI=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=b.new_page(viewport={'width':480,'height':360}); e=[]; pg.on('pageerror',lambda x:e.append(str(x)[:500])); pg.add_init_script('window.FIX=1;'); pg.goto(f'http://127.0.0.1:{PORT}/varos-uj?c=HU&g=4'); pg.wait_for_function('window.READY===true',timeout=300000)
    pg.evaluate("""()=>{window.setIdo(12);const V=VAROS;V.jatek.zar();V.kovet||window.walkMode();window.TT=1000;window.MENJ=(n,cx,cz,h)=>{const R=V.renderer.render;V.renderer.render=()=>{};for(let i=0;i<n;i++)LEPKOCKA(1/30,TT+=33);V.renderer.render=R;const f=V.figP;V.szemKam=()=>{V.camera.position.set(f[0]+cx,V.fig.position.y+h,f[1]+cz);V.camera.lookAt(f[0],V.fig.position.y+.6,f[1]);V.camera.updateMatrixWorld()};LEPKOCKA(.001,TT+=1);return [document.getElementById('c').toDataURL('image/jpeg',.85),V.gyerek.klip+' '+V.gyerek.t.toFixed(2),V.ules?1:0]}}""")
    def sor(n,k,cx,cz,h,nev):
        for i in range(n):
            r=pg.evaluate("a=>MENJ(...a)",[k,cx,cz,h]); im=Image.open(io.BytesIO(base64.b64decode(r[0].split(',')[1]))).convert('RGB').resize((320,240)); ImageDraw.Draw(im).text((4,4),f'{nev} {r[1]} {r[2]}',fill=(255,0,0)); KI.append(im)
    pg.evaluate("()=>{const V=VAROS,p=V.jatszoter;V.jatek.tedd(V.jatek.EPID.jatszoter?V.jatek.EPID.jatszoter.node:V.homeB.node);V.kintAkcio(null,'jatszoter');[...document.querySelectorAll('.vj-p button')].find(b=>/Hint/.test(b.textContent)).click()}")
    sor(10,14,2.6,1.6,1.3,'hinta'); 
    pg.evaluate("()=>{const V=VAROS;MENJ(200,2,2,1)}"); sor(3,22,2.6,1.6,1.3,'hinta-ki')
    print(e[:3]); pg.evaluate("()=>{const V=VAROS;V.ules=null;V.jatek.tedd(V.jatek.EPID.cukraszda.node);V.kintEszik(['limonade'],null,()=>{window._ev=1})}"); sor(12,12,1.7,1.7,1.5,'terasz'); pg.evaluate("()=>{MENJ(110,2,2,1)}"); sor(5,12,1.7,1.7,1.5,'terasz')
    print(e[:3]); b.close()
o=5; c=Image.new('RGB',(320*o,240*((len(KI)+o-1)//o)))
for i,k in enumerate(KI): c.paste(k,(i%o*320,i//o*240))
c.save(sys.argv[1],quality=86)

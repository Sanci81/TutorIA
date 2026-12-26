import sys, json, base64, io, os; sys.path.insert(0,'/tmp/sz')
from playwright.sync_api import sync_playwright
from PIL import Image
import stub
PORT=8990; stub.indit(PORT); ki=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=b.new_page(viewport={'width':760,'height':560}); e=[]; pg.on('pageerror',lambda x:e.append('HIBA '+str(x)[:600])); pg.goto(f'http://127.0.0.1:{PORT}/varos-uj?c=HU&g=4'); pg.wait_for_function('window.READY===true',timeout=200000)
    pg.evaluate("()=>{const V=VAROS;window.setIdo(11.5);V.jatek.zar();V.kovet||window.walkMode();window.NAGY=()=>document.getElementById('c').toDataURL('image/jpeg',.9);window.BLEP=(n,d)=>{for(let i=0;i<n;i++)V.belso.kep(d||.05,2000+i*50);}}")
    print(pg.evaluate("()=>JSON.stringify([Object.keys(VAROS).filter(k=>/eves|esz/i.test(k)),Object.keys(VAROS.jatek).filter(k=>/eves|esz/i.test(k)),JATEK.HELYBEN,['cukraszda','pekseg','kave','etterem','bufe'].map(k=>[k,JATEK.BOLT[k]])])"))
    for ID,mit in (('cukraszda',None),('etterem',None)):
        try:
            pg.evaluate("""async id=>{const V=VAROS,J=V.jatek,b=J.EPID[id]||V.homeB;if(V.belso.aktiv)await J.kilep();J.tedd(b.node===undefined?b.kapu:b.node);await V.belso.nyit(id,b);J.zar&&J.zar();BLEP(6);const m=(JATEK.BOLT[id]||['alma']).filter(a=>JATEK.HELYBEN.includes(a)).slice(id==='etterem'?4:0).slice(0,1);window.MIT=m.length?m:['alma'];(V.eves||J.eves)(window.MIT,b,id,()=>{})}""",ID)
            for k in range(4):
                pg.wait_for_timeout(500 if k else 1300); pg.evaluate("BLEP(12,.06)"); ki.append(Image.open(io.BytesIO(base64.b64decode(pg.evaluate("(VAROS.belso.kep(.001,9000),NAGY())").split(',')[1]))).convert('RGB'))
            print(ID,pg.evaluate("JSON.stringify([MIT,VAROS.belso.K.klip])"),e[:3]); e.clear(); pg.wait_for_timeout(5000)
        except Exception as x: print(ID,'HIBA',str(x)[:400],e[:2])
    b.close()
w,h=475,350; o=4; c=Image.new('RGB',(w*o,h*((len(ki)+o-1)//o)))
for i,k in enumerate(ki): c.paste(k.resize((w,h)),((i%o)*w,(i//o)*h))
c.save('/tmp/w/p32/ev.jpg',quality=88)

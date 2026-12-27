import sys, io; sys.path.insert(0,'/tmp/sz')
from playwright.sync_api import sync_playwright
from PIL import Image
import stub
stub.indit(8992); ki=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for q,mob,id in (('c=HU&g=4',0,'pekseg'),('c=ES&g=2',1,'cukraszda')):
        g=b.new_context(viewport={'width':412 if mob else 1100,'height':700},is_mobile=bool(mob),has_touch=bool(mob)).new_page(); e=[]; g.on('pageerror',lambda x:e.append(str(x)[:300])); g.goto('http://127.0.0.1:8992/varos-uj?'+q); g.wait_for_function('window.READY===true',timeout=200000)
        g.evaluate("async id=>{const V=VAROS,J=V.jatek,b=J.EPID[id];window.setIdo(11);J.zar();V.kovet||window.walkMode();J.tedd(b.node);await J.belep(b);}",id); g.wait_for_timeout(9000); ki.append(Image.open(io.BytesIO(g.screenshot(timeout=120000))).convert('RGB')); g.evaluate("VAROS.jatek.zar()"); g.wait_for_timeout(800); ki.append(Image.open(io.BytesIO(g.screenshot(timeout=120000))).convert('RGB'))
        print(q,g.evaluate("[...document.querySelectorAll('.vj-lent button')].map(x=>x.textContent)"),e[:3])
    b.close()
c=Image.new('RGB',(sum(k.width for k in ki)+30,700)); x=0
for k in ki: c.paste(k,(x,0)); x+=k.width+10
c.resize((c.width*2//3,466)).save('/tmp/w/b.jpg')

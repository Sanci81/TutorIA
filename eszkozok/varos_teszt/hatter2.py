import sys,json,io; sys.path.insert(0,'/tmp/sz'); sys.path.insert(0,'/tmp/w')
import film_vesz as F, film4, stub
from PIL import Image
from playwright.sync_api import sync_playwright
F.W,F.H=1280,392; stub.indit(8734); im=[]
KI=sys.argv[1]; S=json.load(open(sys.argv[2]))
with sync_playwright() as p:
    for s in S:
        F.J['q']=(4,s.get('ora',11),s.get('ep'),film4.KZ+s.get('js',''),s['kam']); b,pg,e=F.lap(p,8734,'HU')
        try:
            F.elo(pg,'q')
            for k,u in enumerate(s['u']):
                F.kep(pg,u,.03,9000+k*4000); x=Image.open(io.BytesIO(F.kep(pg,u,.03,9033+k*4000,.95))).convert('RGB'); im.append(x); x.save(f"/tmp/w/p32/h_{s['n']}_{k}.png")
            print(s['n'],pg.evaluate("window.INFO||''"),e[:2])
        except Exception as x: print(s['n'],'HIBA',str(x)[:300],e[:2])
        b.close()
w,h=940,288; c=Image.new('RGB',(w*2,h*((len(im)+1)//2)))
for i,x in enumerate(im): c.paste(x.resize((w,h)),(i%2*w,i//2*h))
c.save(KI,quality=88)

# feladat-hátterek a városból: oldalnézet az útra
import sys,json,io,base64; sys.path.insert(0,'/tmp/sz'); sys.path.insert(0,'/tmp/w')
import film_vesz as F, film4, stub
from PIL import Image
from playwright.sync_api import sync_playwright
F.W,F.H=1280,392; stub.indit(8733); im=[]
MOD=sys.argv[1]; KI=sys.argv[2]
JS={'ut':"window.REJT=1;window.FOV=30;const E=V.G.edges.map((e,i)=>({e,L:V.G.util.plLen(e.pl)})).filter(q=>q.L>50).sort((a,b)=>b.L-a.L).slice(0,14);window.CC=[];E.forEach(q=>{const p=V.G.util.pointAt(q.e.pl,q.L*.5),d=V.G.util.tangentAt(q.e.pl,q.L*.5);for(const s of [1,-1])CC.push([p,d,s,q.e.kind])});window.INFO=JSON.stringify(CC.map(c=>[c[3],Math.round(c[0][0]),Math.round(c[0][1])]));kz(CC[0][0][0],CC[0][0][1]);"}
with sync_playwright() as p:
    if MOD=='ut':
        F.J['q']=(4,11,None,film4.KZ+JS['ut'],"u=>{const c=CC[Math.min(CC.length-1,Math.floor(u*100))],p=c[0],d=c[1],s=c[2],D=11.5;return [p[0]-d[1]*s*D,3.3,p[1]+d[0]*s*D,p[0]+d[1]*s*20,2.2,p[1]-d[0]*s*20]}")
        b,pg,e=F.lap(p,8733,'HU'); F.elo(pg,'q'); print(pg.evaluate('INFO'))
        N=pg.evaluate('CC.length')
        for i in range(N):
            pg.evaluate("i=>{const c=CC[i][0];kz2=0;V.nagyFriss&&V.nagyFriss();}",i); F.kep(pg,(i+.5)/100,.03,9000+i*4000); x=Image.open(io.BytesIO(F.kep(pg,(i+.5)/100,.03,9033+i*4000))).convert('RGB'); im.append(x); x.save(f'/tmp/w/p32/h_{MOD}_{i}.png')
        print(e[:3]); b.close()
w,h=640,196; c=Image.new('RGB',(w*3,h*((len(im)+2)//3)))
for i,x in enumerate(im): c.paste(x.resize((w,h)),(i%3*w,i//3*h))
c.save(KI,quality=88)

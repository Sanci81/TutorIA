# a stadion focija: képsorozat  python3 foci_kep.py  → /tmp/sz2/foci.jpg
import base64, io, film_vesz as FV, stub
from PIL import Image
from playwright.sync_api import sync_playwright
FV.W, FV.H = 960, 600; im = []
with sync_playwright() as p:
    stub.indit(8977); b, pg, e = FV.lap(p, 8977); pg.set_viewport_size({'width': 960, 'height': 600})
    pg.evaluate("()=>{window.FOCI=1;window.setIdo(11);const V=VAROS;V.jatek.zar&&V.jatek.zar();document.querySelectorAll('.vj,.rj').forEach(q=>q.style.display='none')}")
    print(pg.evaluate("""async ()=>{const V=VAROS,b=V.jatek.EPID.stadion;V.jatek.tedd(b.node===undefined?b.kapu:b.node);await V.belso.nyit('stadion',b);return Object.keys(V.belso.terem.foci)}"""))
    r = pg.evaluate("""async ()=>{const V=VAROS,K=V.belso.K,F=V.belso.terem.foci,R=V.renderer.render.bind(V.renderer),ki=[],st=[];let n=0,go=0,mn=9,mv=0;V.renderer.render=()=>{};const N=F.G.concat([F.kap]);
     for(let i=0;i<1800;i++){if(i===700){K.p=[-3.2,3.2];K.yaw=-Math.PI/2}const el=N.map(g=>[g.p.x,g.p.z]);const nagy=i<700?i%50===49&&ki.length<8:i%60===0&&ki.length<16;if(nagy){V.renderer.render=R;K.nezet=i<700?[[-1,3.4,9.5],[-9,.3,-1]]:[[.6,2.4,5.4],[-8,.3,0]];V.belso.vagas()}V.belso.kep(1/30,1000+i*33.3);if(nagy){ki.push(document.getElementById('c').toDataURL('image/jpeg',.9));V.renderer.render=()=>{}}
      st.push(F.A);N.forEach((g,k)=>{mv=Math.max(mv,Math.hypot(g.p.x-el[k][0],g.p.z-el[k][1])*30);N.forEach((h,j)=>{if(j>k)mn=Math.min(mn,Math.hypot(g.p.x-h.p.x,g.p.z-h.p.z))})})}
     const c={};st.forEach(q=>c[q]=(c[q]||0)+1);let v=0;st.forEach((q,i)=>{if(q==='var'&&st[i-1]!=='var')v++});return [ki,c,v,mn,mv,[F.b.x,F.b.y,F.b.z],K.klip]}""")
    print(r[1:], e[-2:])
    for x in r[0]: im.append(Image.open(io.BytesIO(base64.b64decode(x.split(',')[1]))).convert('RGB').resize((640, 400)))
c = Image.new('RGB', (640 * 4, 400 * ((len(im) + 3) // 4)))
for i, x in enumerate(im): c.paste(x, (i % 4 * 640, i // 4 * 400))
c.save('/tmp/sz2/foci.jpg', quality=88)

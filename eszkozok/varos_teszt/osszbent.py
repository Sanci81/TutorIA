# minden belső tér egy képen: python3 osszbent.py mozi szinhaz …   → /tmp/sz2/ob.jpg (soronként 2 kép: rendes nézet, áttekintő)
import sys, base64, io, os, film_vesz as FV, stub
from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright
FV.W, FV.H = 960, 600; im = []; PORT = int(os.environ.get('PORT', 8978))
with sync_playwright() as p:
    stub.indit(PORT); b, pg, e = FV.lap(p, PORT); pg.set_viewport_size({'width': 960, 'height': 600}) 
    ids = sys.argv[1:] or pg.evaluate("()=>Object.keys(VAROS.jatek.EPID).filter(k=>VAROS.belso.van(k))"); print(len(ids), ids)
    pg.evaluate("()=>{window.setIdo(11);const V=VAROS;V.jatek.zar&&V.jatek.zar();document.querySelectorAll('.vj,.rj').forEach(q=>q.style.display='none')}")
    for n in ids:
        try:
            r = pg.evaluate("""async (id)=>{const V=VAROS,J=V.jatek,b=J.EPID[id];J.tedd(b.node===undefined?b.kapu:b.node);const R=V.renderer.render.bind(V.renderer);for(let i=0;i<2;i++)LEPKOCKA(.05,1000+i*50);await V.belso.nyit(id,b);V.renderer.render=()=>{};for(let i=0;i<40;i++)V.belso.kep(.05,2000+i*50);V.renderer.render=R;const K=V.belso.K;K.nezet=null;V.belso.vagas();V.belso.kep(.03,5000);V.belso.kep(.03,5030);const a=document.getElementById('c').toDataURL('image/jpeg',.9);const T=V.belso.terem;const bb=new V.THREE.Box3();T.sc.traverse(m=>{});const w=T.w||T.W||10,d=T.d||T.D||10;if(!(w<40)){}K.nezet=window.NEZ&&NEZ[id]||[[w*.42,3.2,d*.45],[-w*.2,.9,-d*.35]];V.belso.vagas();V.belso.kep(.03,5060);V.belso.kep(.03,5090);const c=document.getElementById('c').toDataURL('image/jpeg',.9);const i=V.renderer.info.render;K.nezet=null;V.belso.zar&&await V.belso.zar();V.belso.kilep&&!V.belso.zar&&await V.belso.kilep();return [a,c,Object.keys(T).slice(0,30).join(),w,d,i.triangles,i.calls]}""", n)
            print(n, r[2:], e[-1:]); 
            for k in (0, 1): q = Image.open(io.BytesIO(base64.b64decode(r[k].split(',')[1]))).convert('RGB').resize((800, 500)); ImageDraw.Draw(q).text((8, 8), n, fill='red'); im.append(q)
        except Exception as x: print(n, 'HIBA', str(x)[:300])
o = 4 if len(im) > 8 else 2; c = Image.new('RGB', (800 * o, 500 * ((len(im) + o - 1) // o)))
for i, x in enumerate(im): c.paste(x, (i % o * 800, i // o * 500))
c.save('/tmp/sz2/ob.jpg', quality=86); print(c.size)

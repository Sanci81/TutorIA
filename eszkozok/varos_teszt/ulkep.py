# bent: lépések futtatása és kép: python3 ulkep.py ki.jpg terem "js|kepkockak|kamera(opcionális kx,ky,kz,cx,cy,cz,fov)" …
import sys, base64, io, os, film_vesz as FV, stub
from PIL import Image
from playwright.sync_api import sync_playwright
W, H = int(os.environ.get('SZ', 900)), int(os.environ.get('MA', 560)); FV.W, FV.H = W, H; im = []; PORT = int(os.environ.get('PORT', 8984))
with sync_playwright() as p:
    stub.indit(PORT); b, pg, e = FV.lap(p, PORT, os.environ.get('C', 'HU')); pg.set_viewport_size({'width': W, 'height': H}); pg.evaluate("()=>{window.setIdo(11)}")
    pg.evaluate("""async id=>{const V=VAROS,J=V.jatek,b=J.EPID[id];J.tedd(b.node===undefined?b.kapu:b.node);const R=V.renderer.render.bind(V.renderer);window.RND=R;for(let i=0;i<2;i++)LEPKOCKA(.05,1000+i*50);await V.belso.nyit(id,b);V.renderer.render=()=>{};window.TT=2000;for(let i=0;i<20;i++)V.belso.kep(.05,TT+=50);}""", sys.argv[2])
    for a in sys.argv[3:]:
        js, n, *k = a.split('|'); q = [float(x) for x in k[0].split(',')] if k and k[0] else None
        r = pg.evaluate("""async ([js,n,q])=>{const V=VAROS,B=V.belso,K=B.K,T=B.terem;let ki='';try{ki=await eval('(async()=>{'+js+'})()')}catch(e){ki='HIBA '+e.message}V.renderer.render=()=>{};for(let i=0;i<n;i++)B.kep(.05,TT+=50);V.renderer.render=RND;if(q){const c=new V.THREE.PerspectiveCamera(q[6]||52,V.renderer.domElement.width/V.renderer.domElement.height,.05,200);c.position.set(q[0],q[1],q[2]);c.lookAt(q[3],q[4],q[5]);c.updateMatrixWorld();if(T.GE)T.GE.visible=q[2]<6;T.npc.forEach(e=>{if(e.g.position.y>2)e.g.visible=q[2]<6});RND(T.sc,c)}else B.kep(.02,TT+=20);const o=document.getElementById('c').toDataURL('image/jpeg',.9);return [o,JSON.stringify([ki,K.p.map(x=>+x.toFixed(2)),+(K.y||0).toFixed(2),K.sz,K.ulo?1:0,K.ulMod?1:0,!!K.ut,V.renderer.info.render.triangles,V.renderer.info.render.calls])]}""", [js, int(n), q])
        print(r[1]); im.append(Image.open(io.BytesIO(base64.b64decode(r[0].split(',')[1]))).convert('RGB').resize((W, H)))
    print(e[-3:]); b.close()
o = 2; c = Image.new('RGB', (W * o, H * ((len(im) + 1) // o)))
for i, x in enumerate(im): c.paste(x, (i % o * W, i // o * H))
c.save(sys.argv[1], quality=88)

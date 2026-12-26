# kinti pad: python3 padkep.py ki.jpg
import sys, base64, io, film_vesz as FV, stub
from PIL import Image
from playwright.sync_api import sync_playwright
W, H = 900, 560; FV.W, FV.H = W, H; im = []
with sync_playwright() as p:
    stub.indit(8986); b, pg, e = FV.lap(p, 8986); pg.set_viewport_size({'width': W, 'height': H}); pg.evaluate("()=>{window.setIdo(11);VAROS.jatek.zar();VAROS.kovet||walkMode()}")
    def l(js, n):
        r = pg.evaluate("""([js,n])=>{let ki=null;try{ki=eval(js)}catch(x){ki='HIBA '+x.message}const V=VAROS,R=V.renderer.render.bind(V.renderer);V.renderer.render=()=>{};window.TT=window.TT||1000;for(let i=0;i<n-1;i++)LEPKOCKA(.05,TT+=50);V.renderer.render=R;LEPKOCKA(.05,TT+=50);return [document.getElementById('c').toDataURL('image/jpeg',.9),JSON.stringify([ki,V.figP.map(q=>+q.toFixed(2)),!!V.ules,V.ules&&V.ules.klip,(document.querySelector('.vj-pad')||{}).textContent,(document.querySelector('.vj-padsav')||{}).textContent])]}""", [js, n]); print(r[1]); im.append(Image.open(io.BytesIO(base64.b64decode(r[0].split(',')[1]))).convert('RGB').resize((W, H)))
    l("""(()=>{const V=VAROS,N=V.G.walk.nodes;let q=null,bd=9;V.ulohelyek.forEach(u=>{if(u.park)return;N.forEach((n,i)=>{const d=Math.hypot(n[0]-u.x,n[1]-u.z);if(d<bd){bd=d;q=[i,u]}})});window.UU=q[1];V.jatek.tedd(q[0]);return [bd,q[0],q[1]]})()""", 14)
    l("document.querySelector('.vj-pad').click()", 30); l("1", 50); l("VAROS.wc.want=4.5;1", 40)
    l("""(()=>{const V=VAROS,c=V.camera;return 1})()""", 2); l("VAROS.padrolFel();1", 30)
    l("""(()=>{const V=VAROS,N=V.G.walk.nodes;let q=null,bd=9;V.ulohelyek.forEach(u=>{if(!u.park)return;N.forEach((n,i)=>{const d=Math.hypot(n[0]-u.x,n[1]-u.z);if(d<bd){bd=d;q=[i,u]}})});if(!q)return 'nincs park-pad';V.jatek.tedd(q[0]);return [bd,q[0],q[1]]})()""", 30); l("(document.querySelector('.vj-pad')||{click(){}}).click()", 90)
    pg.screenshot(path='/tmp/w/pad_ui.jpg', type='jpeg'); print(e[-3:]); b.close()
c = Image.new('RGB', (W * 2, H * ((len(im) + 1) // 2)))
for i, x in enumerate(im): c.paste(x, (i % 2 * W, i // 2 * H))
c.resize((W * 2 * 3 // 4, c.height * 3 // 4)).save(sys.argv[1], quality=88)

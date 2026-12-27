# az állatkert lakói közelről: python3 zookep.py [nevek] → /tmp/sz2/zoo.jpg
import base64, io, sys, film_vesz as FV, stub
from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright
im = []
with sync_playwright() as p:
    stub.indit(8975); b, pg, e = FV.lap(p, 8975); pg.set_viewport_size({'width': 640, 'height': 480}); pg.on('console', lambda m: print(m.text[:1500]) if 'ERROR' in m.text else None)
    import os; os.environ.get('KOZEL') and pg.evaluate('k=>{window.KOZEL=k}', [float(x) for x in os.environ['KOZEL'].split(',')])
    r = pg.evaluate("""async (ns)=>{window.MIND_LATSZIK=1;window.setIdo(11);const V=VAROS,T=V.THREE,B=V.belso;V.jatek.zar&&V.jatek.zar();const b=V.jatek.EPID.allatkert;await V.zooBetolt();V.jatek.tedd(b.node===undefined?b.kapu:b.node);await B.nyit('allatkert',b);for(let i=0;i<60;i++)B.kep(.05,1000+i*50);const A=window.ALLATOK,volt={},ki=[];const c=new T.PerspectiveCamera(30,4/3,.05,200);
      V.renderer.setPixelRatio(1);V.renderer.setSize(640,480,false);for(const a of A){if(volt[a.nev]||(ns.length&&!ns.includes(a.nev)))continue;volt[a.nev]=1;a.g.updateWorldMatrix(true,true);const q=new T.Box3().setFromObject(a.g),s=q.getSize(new T.Vector3()),m=q.getCenter(new T.Vector3()),d=Math.max(s.x,s.y,s.z)*1.5+.3,ir=new T.Vector3(0,0,1).applyQuaternion(a.g.getWorldQuaternion(new T.Quaternion())),ol=new T.Vector3(ir.z,0,-ir.x);const el=[];B.terem.sc.traverse(o=>{if(o.isSprite&&o.visible){o.visible=false;el.push(o)}});if(window.KOZEL){const [k,fy,ox,oy]=window.KOZEL;m.y=q.min.y+s.y*fy;m.addScaledVector(ir,s.y*ox);c.position.copy(m).addScaledVector(ir,d*k*.62).addScaledVector(ol,d*k*.85);c.position.y=m.y+d*k*oy;c.near=.05}else{c.position.copy(m).addScaledVector(ir,d*.62).addScaledVector(ol,d*.85);c.position.y=m.y+d*.22;c.near=.3}c.updateProjectionMatrix();c.lookAt(m);const vis=A.filter(x=>x!==a&&x.g.position.distanceTo(a.g.position)<6);V.renderer.render(B.terem.sc,c);el.forEach(o=>o.visible=true);ki.push([a.nev,document.getElementById('c').toDataURL('image/jpeg',.92)])}return [ki,Object.keys(volt),A.length]}""", sys.argv[1:])
    print(r[1:], e[-2:])
    for n, x in r[0]: q = Image.open(io.BytesIO(base64.b64decode(x.split(',')[1]))).convert('RGB'); ImageDraw.Draw(q).text((8, 8), n, fill='red'); im.append(q)
o = min(5, len(im)); c = Image.new('RGB', (640 * o, 480 * ((len(im) + o - 1) // o)))
for i, x in enumerate(im): c.paste(x, (i % o * 640, i // o * 480))
c.save('/tmp/sz2/zoo.jpg', quality=88); print(c.size)

# a „varosom” feladat parkképe a saját 3D városból: python3 park_kep.py [mentendő sorszám]
import sys, io; sys.path.insert(0, '/tmp/sz')
from playwright.sync_api import sync_playwright
import stub
from PIL import Image
stub.indit(8872); ki = []
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist']); pg = b.new_page(viewport={'width': 720, 'height': 700}); pg.add_init_script('window.FIX=1;'); pg.goto('http://127.0.0.1:8872/varos-uj?c=HU&g=4'); pg.wait_for_function('window.READY===true', timeout=250000)
    pg.evaluate("()=>{document.querySelectorAll('body > *:not(canvas)').forEach(q=>{if(q.id!=='c')q.style.visibility='hidden'})}")
    I = pg.evaluate("()=>{const V=VAROS,s=V.szokokut;return {s:s&&(s.position?[s.position.x,s.position.z]:JSON.stringify(s).slice(0,200)),p:JSON.stringify((V.parkok||[]).slice(0,6)).slice(0,900)}}"); print(I)
    import json
    pts = json.loads(sys.argv[1]) if len(sys.argv) > 1 else [[861, 497, 12, 14]]
    for q in pts:
        x, z, y, t = q[:4]; vx = q[4] if len(q) > 4 else 0
        pg.evaluate("""([x,z,y,t,vx])=>{const V=VAROS;setIdo(11.5);V.jatek.tedd(V.homeB.node);V.ules={x,z,rejt:1,y:.2,yaw:0,klip:'all',f(){}};V.figP[0]=x;V.figP[1]=z;V.lodFriss&&V.lodFriss();V.nagyFriss&&V.nagyFriss();const R=V.renderer.render.bind(V.renderer);V.renderer.render=()=>{};for(let i=0;i<20;i++)LEPKOCKA(.05,1000+i*50);V.szemKam=()=>{V.camera.position.set(x+vx,y,z+t);V.camera.lookAt(x,1,z);V.camera.updateMatrixWorld();};LEPKOCKA(.03,1300);V.lodFriss&&V.lodFriss();V.scene.traverse(o=>{if(o.isSprite)o.visible=false});V.renderer.render=R;V.renderer.shadowMap.autoUpdate=true;LEPKOCKA(.03,1400);LEPKOCKA(.03,1450);V.szemKam=null;V.ules=null}""", [x, z, y, t, vx]); k = Image.open(io.BytesIO(pg.screenshot())).convert('RGB').crop((0, 0, 720, 655)); ki.append(k)
    b.close()
if len(sys.argv) > 2: k = ki[int(sys.argv[2])]; k.resize((480, round(480 * k.height / k.width)), Image.LANCZOS).save('/mnt/user-data/outputs/TutorIA/static/terkep/v_park.webp', quality=84); print('mentve')
c = Image.new('RGB', (2160, 655 * ((len(ki) + 2) // 3))); [c.paste(k, ((i % 3) * 720, (i // 3) * 655)) for i, k in enumerate(ki)]; c.save('/tmp/sz/kk.jpg')

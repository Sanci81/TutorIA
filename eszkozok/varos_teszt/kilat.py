import sys, json, base64, io
from playwright.sync_api import sync_playwright
from PIL import Image
import stub
srv = stub.indit(8829); L = json.loads(sys.argv[2]); ki = []
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    pg = b.new_page(viewport={'width': 960, 'height': 540}); e = []; pg.on('pageerror', lambda x: e.append(str(x)[:300])); pg.add_init_script('window.FIX=1;'); pg.goto('http://127.0.0.1:8829/varos-uj?c=HU&g=4'); pg.wait_for_function('window.READY===true', timeout=200000)
    for q in L:
        d = pg.evaluate("""([id,q])=>{const V=VAROS,J=V.jatek,b=J.EPID[id];window.setIdo(11.5);J.zar();V.kovet||window.walkMode();J.tedd(b.node===undefined?b.kapu:b.node);V.lodFriss();V.nagyFriss();const R=V.renderer.render.bind(V.renderer);for(let i=0;i<3;i++)LEPKOCKA(.03,1000+i*30);const g=V.landmarkGroups.find(g=>g.userData.b===b);const t=window.BELSO.UJ.kilatas(g,...q);return [t.image.toDataURL('image/jpeg',.9),V.STYLE[b.nev].w,V.STYLE[b.nev].d,g.position.x,g.position.z,g.rotation.y]}""", [sys.argv[1], q]); print(q, d[1:]); ki.append(Image.open(io.BytesIO(base64.b64decode(d[0].split(',')[1]))))
    print(e[:3]); b.close()
w = 640; r = [i.resize((w, 360)) for i in ki]; c = Image.new('RGB', (w * 2, 360 * ((len(r) + 1) // 2)))
for i, k in enumerate(r): c.paste(k, ((i % 2) * w, (i // 2) * 360))
c.save('/tmp/sz/kk.jpg', quality=88)

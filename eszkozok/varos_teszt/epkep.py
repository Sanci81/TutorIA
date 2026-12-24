# épületképek az épület saját tengelyeiben (x: jobbra, z: kifelé a bejárattól): python3 epkep.py '[["hiper",[kx,ky,kz],[nx,ny,nz],óra,"js",ajtó 0..1],…]' [oldal] [w h]
import sys, json, base64, io, os
from playwright.sync_api import sync_playwright
from PIL import Image
import stub
PORT = int(os.environ.get('PORT', 8815)); srv = stub.indit(PORT); ki = []
import re; L = json.loads(re.sub(r'(?<=[\[,\s])(-?)\.(\d)', r'\g<1>0.\2', sys.argv[1])); OLD = sys.argv[2] if len(sys.argv) > 2 else 'varos-uj?c=HU&g=4'; W, H = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (1000, 580)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    pg = b.new_page(viewport={'width': W, 'height': H}); e = []; pg.on('pageerror', lambda x: e.append('HIBA ' + str(x)[:900])); pg.on('console', lambda m: e.append(m.text[:1200]) if m.type == 'error' and '404' not in m.text else None); pg.add_init_script('window.FIX=1;' + ('window.MOBTESZT=1;' if os.environ.get('MOBIL') else '')); pg.goto(f'http://127.0.0.1:{PORT}/' + OLD); pg.wait_for_function('window.READY===true', timeout=200000)
    print('hibák', e[:3]); print(pg.evaluate('()=>JSON.stringify([VAROS.bejaroAdat])')); pg.evaluate("()=>{document.querySelectorAll('.vj-lent,.vj-fent,.bal,.vj').forEach(q=>q.style.visibility='hidden')}")
    for q in L:
        n = q[0]; ora = q[3] if len(q) > 3 else 11.5; js = q[4] if len(q) > 4 else ''; ny = q[5] if len(q) > 5 else 0
        x, z, kam, cel = pg.evaluate("([id,k,c,ny])=>{const V=VAROS,g=V.landmarkGroups.find(g=>JATEK.EP[g.userData.b.nev]&&JATEK.EP[g.userData.b.nev][0]===id),a=g.rotation.y,cs=Math.cos(a),sn=Math.sin(a),w=p=>[g.position.x+p[0]*cs+p[2]*sn,p[1]+.2,g.position.z-p[0]*sn+p[2]*cs];const o=(V.AJTOLISTA||[]).find(o=>o.id===id);if(o){o.ny=o.cel=ny;o.kez=true}const K=w(k),C=w(c);return [C[0],C[2],K,C]}", [n, q[1], q[2], ny])
        d = pg.evaluate("""async ([x,z,k,c,o,js])=>{const V=VAROS,P=V.player;window.setIdo(o);window.walkMode&&window.walkMode();{let b=0,bd=1e9;V.G.walk.nodes.forEach((n,i)=>{const d=Math.hypot(n[0]-x,n[1]-z);if(d<bd){bd=d;b=i;}});V.jatek.tedd(b);}V.ules={x,z,rejt:1,y:.24,yaw:k?Math.atan2(c[0]-k[0],c[2]-k[2])+(window._ir||0):0,klip:'all',f(){}};V.figP[0]=x;V.figP[1]=z;V.lodFriss&&V.lodFriss();V.nagyFriss&&V.nagyFriss();if(js)await eval('(async()=>{'+js+'})()');const R=V.renderer.render.bind(V.renderer);V.renderer.render=()=>{};for(let i=0;i<__LEP__;i++)LEPKOCKA(.05,1000+i*50);if(k){V.szemKam=()=>{V.camera.position.set(...k);V.camera.lookAt(...c);V.camera.updateMatrixWorld();};LEPKOCKA(.03,1300);V.lodFriss&&V.lodFriss();}V.renderer.render=R;V.renderer.shadowMap.autoUpdate=true;LEPKOCKA(.03,1400);LEPKOCKA(.03,1450);const t=V.renderer.info.render;V.szemKam=null;V.ules=null;return [document.getElementById('c').toDataURL('image/jpeg',.92),t.triangles,t.calls]}""".replace("__LEP__", os.environ.get("LEP", "4")), [x, z, kam, cel, ora, js]); ki.append(Image.open(io.BytesIO(base64.b64decode(d[0].split(',')[1])))); print(n, d[1:], e[3:6] if len(e) > 3 else e[:2])
    b.close()
w = 800; r = [i.resize((w, round(w * i.height / i.width))) for i in ki]; h = r[0].height; c = Image.new('RGB', (w * (2 if len(r) > 1 else 1), h * ((len(r) + 1) // 2)))
for i, k in enumerate(r): c.paste(k, ((i % 2) * w, (i // 2) * h))
c.save(os.environ.get('KI', '/tmp/sz/kk.jpg'), quality=88)

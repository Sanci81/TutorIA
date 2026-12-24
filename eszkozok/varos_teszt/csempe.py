# az egész város végignézése felülről, csempékben: python3 csempe.py x0 x1 z0 z1 lépésx lépészz magasság [oldal]   → /tmp/sz2/lap/<x>_<z>.jpg
import sys, os, base64
from playwright.sync_api import sync_playwright
import stub
x0, x1, z0, z1, dx, dz, m = map(float, sys.argv[1:8]); OLD = sys.argv[8] if len(sys.argv) > 8 else 'varos-uj?c=HU&g=4'
PORT = int(os.environ.get('PORT', 8961)); srv = stub.indit(PORT)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    pg = b.new_page(viewport={'width': 1200, 'height': 800}); pg.add_init_script('window.FIX=1;'); pg.goto(f'http://127.0.0.1:{PORT}/' + OLD); pg.wait_for_function('window.READY===true', timeout=200000)
    pg.evaluate("()=>{document.querySelectorAll('.vj-lent,.vj-fent,.bal,.vj').forEach(q=>q.style.visibility='hidden')}")
    z = z0
    while z <= z1:
        x = x0
        while x <= x1:
            d = pg.evaluate("""async ([x,z,m])=>{const V=VAROS;window.setIdo(11);window.walkMode&&window.walkMode();{let b=0,bd=1e9;V.G.walk.nodes.forEach((n,i)=>{const d=Math.hypot(n[0]-x,n[1]-z);if(d<bd){bd=d;b=i;}});V.jatek.tedd(b);}V.ules={x,z,y:.24,yaw:0,klip:'all',f(){}};V.figP[0]=x;V.figP[1]=z;V.lodFriss&&V.lodFriss();V.nagyFriss&&V.nagyFriss();const R=V.renderer.render.bind(V.renderer);V.renderer.render=()=>{};for(let i=0;i<8;i++)LEPKOCKA(.05,1000+i*50);V.szemKam=()=>{V.camera.position.set(x,m,z+m*.42);V.camera.lookAt(x,0,z+4);V.camera.updateMatrixWorld();};V.renderer.render=R;V.renderer.shadowMap.autoUpdate=true;LEPKOCKA(.03,1400);LEPKOCKA(.03,1450);V.szemKam=null;V.ules=null;return document.getElementById('c').toDataURL('image/jpeg',.88)}""", [x, z, m])
            open(f'/tmp/sz2/lap/{int(x)}_{int(z)}.jpg', 'wb').write(base64.b64decode(d.split(',')[1])); x += dx
        z += dz
    b.close()

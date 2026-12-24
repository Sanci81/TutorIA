# gyerekarcok közelről, napon és árnyékban: python3 arckep.py [ki] [ember.js másik változata]
import sys, io; sys.path.insert(0, '/tmp/sz')
from playwright.sync_api import sync_playwright
import stub
from PIL import Image
stub.indit(8873); KI = sys.argv[1] if len(sys.argv) > 1 else '/tmp/sz/kk.jpg'; ALT = sys.argv[2] if len(sys.argv) > 2 else None
L = [('fiu', '#5d3a20', '#f0c6a0', '#e85048'), ('lany', '#c99a4a', '#f3cfb0', '#5aa7d8'), ('fiu', '#1c1410', '#8a5a3a', '#f2c02e'), ('lany', '#3a2416', '#d9a47a', '#8a5cc2')]; im = []
KEP = """([k,c,yd])=>{const V=VAROS,g=V.gitaros;setIdo(10.5);V.jatek.tedd(V.homeB.node);const a=g[2],w=p=>[g[0]+p[0]*Math.cos(a)+p[2]*Math.sin(a),p[1],g[1]-p[0]*Math.sin(a)+p[2]*Math.cos(a)];const f=w([2.4,0,2.2]);V.ules={x:f[0],z:f[2],y:.04,yaw:a+yd,klip:'all',f(){}};V.figP[0]=f[0];V.figP[1]=f[2];V.lodFriss&&V.lodFriss();const R=V.renderer.render.bind(V.renderer);V.renderer.render=()=>{};for(let i=0;i<14;i++)LEPKOCKA(.05,1000+i*50);V.szemKam=()=>{const q=V.fig.position,yy=V.fig.rotation.y+k,C=[q.x,q.y+c,q.z],K=[q.x+Math.sin(yy)*1.25,q.y+c+.05,q.z+Math.cos(yy)*1.25];V.fig.visible=true;V.camera.position.set(...K);V.camera.lookAt(...C);V.camera.near=.05;V.camera.fov=30;V.camera.updateProjectionMatrix();V.camera.updateMatrixWorld();};LEPKOCKA(.03,1300);V.renderer.render=R;V.renderer.shadowMap.autoUpdate=true;LEPKOCKA(.03,1400);LEPKOCKA(.03,1450);V.szemKam=null;}"""
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    for fa, haj, bor, fel in L:
        c = b.new_context(viewport={'width': 1280, 'height': 720}); pg = c.new_page(); e = []; pg.on('pageerror', lambda x: e.append(str(x)[:400])); pg.on('console', lambda m: e.append(m.text[:600]) if m.type == 'error' and '404' not in m.text and 'FAILED' not in m.text else None)
        if ALT: pg.route('**/ember.js*', lambda r: r.fulfill(path=ALT, content_type='text/javascript')); pg.route('**/csomag.bin*', lambda r: r.abort())
        pg.add_init_script('window.FIX=1;localStorage.setItem("varosuj_kinezet_1", JSON.stringify({fajta:"%s",felso:"%s",haj:"%s",bor:"%s"}));' % (fa, fel, haj, bor)); pg.goto('http://127.0.0.1:8873/varos-uj?c=HU&g=4'); pg.wait_for_function('window.READY===true', timeout=250000)
        pg.evaluate("document.querySelectorAll('body > *:not(canvas)').forEach(q=>{if(q.id!=='c')q.style.visibility='hidden'})"); y = pg.evaluate("VAROS.gyerek&&VAROS.gyerek.o?1.1*VAROS.gyerek.o.mag/ (VAROS.gyerek.o.mag||1):1.1")
        for k, n, yd in ((.12, 1.17, 2.0), (.75, 1.17, 2.0)): pg.evaluate(KEP, [k, n, yd]); im.append(Image.open(io.BytesIO(pg.screenshot())).convert('RGB').crop((280, 0, 1000, 720)).resize((480, 480), Image.LANCZOS))
        print(fa, haj, e[:2]); c.close()
    b.close()
c = Image.new('RGB', (1920, 960)); [c.paste(x, ((i // 2) * 480, (i % 2) * 480)) for i, x in enumerate(im)]; c.save(KI, quality=90)

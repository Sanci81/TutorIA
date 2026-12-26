# telefonos nézet: pad-gombok, tábla, boltcédula, lecke-gomb: python3 telpad.py ki.jpg HU|ES
import sys, io, stub
from PIL import Image
from playwright.sync_api import sync_playwright
C = sys.argv[2] if len(sys.argv) > 2 else 'ES'; stub.indit(8995); im = []; e = []
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    cx = b.new_context(viewport={'width': 390, 'height': 780}, is_mobile=True, has_touch=True, device_scale_factor=1, user_agent='Mozilla/5.0 (Linux; Android 13; Pixel 7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Mobile Safari/537.36'); pg = cx.new_page(); pg.on('pageerror', lambda x: e.append(str(x)[:400]))
    pg.add_init_script("window.FIX=1;window.FIXM=1;for(let i=0;i<40;i++)localStorage.setItem('varosuj_kinezet_'+i,JSON.stringify({fajta:'lany',felso:'#f2a22c',haj:'#5d3a20',bor:'#e8b78c'}))"); pg.goto(f'http://127.0.0.1:8995/varos-uj?c={C}&g=4'); pg.wait_for_function('window.READY===true', timeout=120000)
    pg.evaluate("()=>{window.setIdo(11);VAROS.jatek.zar();VAROS.kovet||walkMode()}")
    def l(js, n, kep=True):
        r = pg.evaluate("""([js,n])=>{let ki=null;try{ki=eval(js)}catch(x){ki='HIBA '+x.message}const V=VAROS,R=V.renderer.render.bind(V.renderer);V.renderer.render=()=>{};window.TT=window.TT||1000;for(let i=0;i<n-1;i++)LEPKOCKA(.05,TT+=50);V.renderer.render=R;LEPKOCKA(.05,TT+=50);return JSON.stringify([ki,V.mobil,[...document.querySelectorAll('.vj-pad,.vj-padsav button')].map(x=>x.textContent)])}""", [js, n]); print(r)
        if kep: im.append(Image.open(io.BytesIO(pg.screenshot())).convert('RGB'))
    l("""(()=>{const V=VAROS,N=V.G.walk.nodes;let q=null,bd=9;V.ulohelyek.forEach(u=>{if(u.park)return;N.forEach((n,i)=>{const d=Math.hypot(n[0]-u.x,n[1]-u.z);if(d<bd){bd=d;q=[i,u]}})});V.jatek.tedd(q[0]);return bd})()""", 14)
    l("document.querySelector('.vj-pad').click()", 90)
    l("[...document.querySelectorAll('.vj-padsav button')].find(x=>x.textContent.includes('📚')).click()", 8)
    l("(()=>{const J=VAROS.jatek;J.utana(J.TARGYAK[1],10,12);return 1})()", 4)
    l("[...document.querySelectorAll('button')].find(x=>x.offsetParent&&x.textContent.includes('▶️')).click()", 4)
    print(e[-3:]); b.close()
c = Image.new('RGB', (400 * len(im), 780), 'white')
for i, x in enumerate(im): c.paste(x, (i * 400, 0))
c.save(sys.argv[1], quality=88); print(c.size)

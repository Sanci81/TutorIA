# kinti kép tetszőleges kamerával: python3 kint.py ki.jpg "ora|figx,figz|kx,ky,kz,cx,cy,cz[|js]" …     (fig = hová álljon a gyerek a részletességhez)
import sys, base64, io, os, film_vesz as FV, stub
from PIL import Image
from playwright.sync_api import sync_playwright
W, H = int(os.environ.get('SZ', 960)), int(os.environ.get('MA', 600)); FV.W, FV.H = W, H; im = []; PORT = int(os.environ.get('PORT', 8987))
with sync_playwright() as p:
    stub.indit(PORT); b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist']); pg = b.new_page(viewport={'width': W, 'height': H}); e = []; pg.on('pageerror', lambda x: e.append(str(x)[:600])); pg.on('console', lambda m: e.append(m.text[:600]) if m.type == 'error' and '404' not in m.text else None)
    pg.add_init_script("window.FIX=1;window.IDOJARAS='%s';window.EVSZAK='%s';for(let i=0;i<40;i++)localStorage.setItem('varosuj_kinezet_'+i,JSON.stringify({fajta:'lany',felso:'#f2a22c',haj:'#5d3a20',bor:'#e8b78c'}))" % (os.environ.get('IDO', 'derult'), os.environ.get('EV', 'nyar'))); pg.goto(f'http://127.0.0.1:{PORT}/varos-uj?c={os.environ.get("C", "HU")}&g=4' + os.environ.get('Q', '')); pg.wait_for_function('window.READY===true', timeout=240000)
    alap = FV.J['ter'][3]
    for a in sys.argv[2:]:
        ora, fig, kam, *js = a.split('|'); fx, fz = fig.split(',')
        FV.J['q'] = (1, float(ora), None, alap.replace('kz(334,240)', f'kz({fx},{fz})'), f'u=>[{kam}]')
        pg.evaluate('()=>{VAROS.szemKam=null;window.REJT=0;VAROS.fig.visible=true}'); FV.elo(pg, 'q')
        if js and js[0]: print(pg.evaluate("s=>{try{return JSON.stringify(eval(s))}catch(e){return 'HIBA '+e.message}}", js[0]))
        im.append(Image.open(io.BytesIO([FV.kep(pg, .2, .033, 9000 + i * 33) for i in range(int(os.environ.get('N', 6)))][-1])).convert('RGB'))
    print(pg.evaluate('()=>JSON.stringify([VAROS.renderer.info.render.calls,VAROS.renderer.info.render.triangles,VAROS.szegelyDb,VAROS.labnyomDb,VAROS.kagyloDb])'), e[:4]); b.close()
o = int(os.environ.get('O', 2)); w, h = im[0].size; c = Image.new('RGB', (w * o, h * ((len(im) + o - 1) // o)))
for i, x in enumerate(im): c.paste(x, (i % o * w, i // o * h))
c.save(sys.argv[1], quality=88); print(c.size)

# időjárás-képek: python3 ido_kep.py ev:ido:ora …   (tel:ho:14  tel:eso:12 …)
import sys, base64, io, film_vesz as FV, stub
from PIL import Image
from playwright.sync_api import sync_playwright
FV.W, FV.H = 960, 600; N = len(sys.argv) - 1; im = []
HE = {'ter': (334, 240, "[331,2.6,250, 341,2.0,224]"), 'seta': None}
with sync_playwright() as p:
    stub.indit(8975); b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    for a in sys.argv[1:]:
        ev, ido, ora = a.split(':'); pg = b.new_page(viewport={'width': 960, 'height': 600}); e = []; pg.on('pageerror', lambda x: e.append(str(x)[:600])); pg.on('console', lambda m: e.append(m.text[:900]) if m.type == 'error' and '404' not in m.text else None)
        pg.add_init_script(f"window.FIX=1;window.IDOJARAS='{ido}';window.EVSZAK='{ev}';for(let i=0;i<40;i++)localStorage.setItem('varosuj_kinezet_'+i,JSON.stringify({{fajta:'lany',felso:'#f2a22c',haj:'#5d3a20',bor:'#e8b78c'}}))"); pg.goto('http://127.0.0.1:8975/varos-uj?c=HU&g=4'); pg.wait_for_function('window.READY===true', timeout=200000)
        for hely in __import__('os').environ.get('HELY','ter,seta').split(','):
            kj = {'fa': ('kz(334,240);window.REJT=1;', 'u=>[335.5,1.9,217.5, 341.2,3.5,206]'), 'park': (FV.J['ter'][3].replace('kz(334,240)', 'kz(560,300)'), 'u=>[0,0,0,0,0,0]')}.get(hely)
            if kj: FV.J[hely] = (1, 11, None, FV.J['ter'][3].split('kz(334')[0] + kj[0], kj[1])
            FV.J['q'] = (1, float(ora), None, FV.J[hely][3], FV.J[hely][4] if hely != 'seta' else FV.J['seta'][4].replace('2.9', '4.2'))
            pg.evaluate('()=>{VAROS.szemKam=null;window.REJT=0;VAROS.fig.visible=true}'); FV.elo(pg, 'q'); im.append(Image.open(io.BytesIO([FV.kep(pg, .2, .033, 9000 + i * 33) for i in range(8)][-1])))
        print(a, pg.evaluate('()=>JSON.stringify([V.idojaras,V.idoSzoveg(),V.renderer.info.render.calls])'), e[:3]); pg.close()
c = Image.new('RGB', (1920, 600 * len(im) // 2 if len(im) > 1 else 600))
for i, x in enumerate(im): c.paste(x.convert('RGB'), (i % 2 * 960, i // 2 * 600))
c.save('/tmp/sz2/ido.jpg', quality=88)

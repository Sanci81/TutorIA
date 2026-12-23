# TELEFON-PRÓBA: a valódi indulás telefonon (lassított processzor, valódi rajzolás), végig mérve, mennyit áll a kép és reagál-e a „Kész” gomb
# python3 telefon.py [oldal] [mod: rendes|asztali] [lassítás] ; asztali = a böngésző „Számítógépes webhely” módja (980 képpont széles oldal)
import sys, os, time, json
from playwright.sync_api import sync_playwright
import stub
OLD = sys.argv[1] if len(sys.argv) > 1 else 'varos-uj?c=HU&g=4'; MOD = sys.argv[2] if len(sys.argv) > 2 else 'rendes'; R = float(sys.argv[3]) if len(sys.argv) > 3 else 3; pass
PORT = int(os.environ.get('PORT', 8901)); srv = stub.indit(PORT); W, H = (980, 1950) if MOD == 'asztali' else (393, 780); T = os.environ.get('NEV', 'tel')
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    cx = b.new_context(viewport={'width': W, 'height': H}, device_scale_factor=2.75 if MOD != 'asztali' else 1.1, is_mobile=MOD != 'asztali', has_touch=True, screen={'width': 393, 'height': 873}); pg = cx.new_page(); e = []; pg.on('pageerror', lambda x: e.append('HIBA ' + str(x)[:300])); pg.on('console', lambda m: e.append(m.text[:300]) if m.type == 'error' and '404' not in m.text else None)
    pg.add_init_script("""window._L=[];try{new PerformanceObserver(l=>l.getEntries().forEach(x=>_L.push([Math.round(x.startTime),Math.round(x.duration)]))).observe({entryTypes:['longtask']})}catch(e){}window._K=[];(function f(t){_K.push(t);requestAnimationFrame(f)})(0);const _t=setInterval(()=>{if(window.READY&&!window._kesz){window._kesz=performance.now();clearInterval(_t)}},20)""")
    cd = cx.new_cdp_session(pg); cd.send('Emulation.setCPUThrottlingRate', {'rate': R}); pg.goto(f'http://127.0.0.1:{PORT}/' + OLD, wait_until='commit')
    def allapot(nev, ido):
        t0 = pg.evaluate('performance.now()'); time.sleep(ido)
        r = pg.evaluate("""t0=>{const K=_K.filter(t=>t>t0),D=K.slice(1).map((t,i)=>t-K[i]).sort((a,b)=>a-b),n=performance.now(),L=_L.filter(x=>x[0]>t0),c=document.getElementById('c');return {kep_mp:+(K.length/((n-t0)/1000)).toFixed(1),kozep_ms:Math.round(D[D.length>>1]||0),leghosszabb_ms:Math.round(D[D.length-1]||0),hosszu:L.length,hosszu_ossz:L.reduce((a,x)=>a+x[1],0),vaszon:c?c.width+'x'+c.height:'',szint:window.VAROS&&VAROS.minoseg?VAROS.minoseg():null,prog:window.VAROS&&VAROS.renderer?VAROS.renderer.info.programs.length:0,geo:window.VAROS&&VAROS.renderer?VAROS.renderer.info.memory.geometries:0,tex:window.VAROS&&VAROS.renderer?VAROS.renderer.info.memory.textures:0}}""", t0); print(nev.ljust(22), r, flush=True)
    pg.wait_for_function('window.READY===true', timeout=400000); print('kész', round(pg.evaluate('_kesz') / 1000, 1), 's; bemenet:', pg.evaluate("[innerWidth,innerHeight,devicePixelRatio,screen.width,VAROS.mobil]"), flush=True); print('hosszú feladatok betöltéskor:', pg.evaluate("[_L.length,_L.reduce((a,x)=>a+x[1],0),Math.max(0,..._L.map(x=>x[1]))]"))
    allapot('figura (első 5 mp)', 5); allapot('figura (utána)', 5); pg.screenshot(path=f'/tmp/sz2/{T}_figura.jpg', type='jpeg', quality=85, timeout=240000)
    def kopp(js, var_, nev, ido=60):
        t = time.time(); pg.evaluate("w=>{window._kv=null;window._vj=w}", var_); q = pg.evaluate(js + ".getBoundingClientRect().toJSON()"); pg.touchscreen.tap(q['x'] + q['width'] / 2, q['y'] + q['height'] / 2)
        pg.wait_for_function(var_, timeout=ido * 1000); print(nev.ljust(22), 'reagált', round(time.time() - t, 2), 's alatt', flush=True)
    kopp("[...document.querySelectorAll('.vj-p button')].find(b=>/Lány|Chica/.test(b.textContent))", "()=>/Lány|Chica/.test((document.querySelector('.vj-p .z')||{}).textContent||'')", 'koppintás: Lány')
    kopp("[...document.querySelectorAll('.vj-p button')].find(b=>/Kész|Listo/.test(b.textContent))", "()=>document.querySelectorAll('.vj-p .vj-kart').length===3", 'koppintás: Kész')
    pg.screenshot(path=f'/tmp/sz2/{T}_kisero.jpg', type='jpeg', quality=85, timeout=240000)
    kopp("document.querySelectorAll('.vj-p .vj-kart')[0]", "()=>!document.querySelector('.vj-p .vj-kart')", 'koppintás: Anya'); allapot('takaró, repülő', 12); allapot('repülő 2', 10); pg.screenshot(path=f'/tmp/sz2/{T}_repulo.jpg', type='jpeg', quality=85, timeout=240000)
    kopp("[...document.querySelectorAll('button')].find(b=>/Kihagyom|Saltar/.test(b.textContent))", "()=>!VAROS.bevezetoMegy", 'koppintás: Kihagyom', 120); allapot('város', 8); allapot('város 2', 10); allapot('város 3', 10); pg.screenshot(path=f'/tmp/sz2/{T}_varos.jpg', type='jpeg', quality=85, timeout=240000)
    print('hibák', e[:5]); b.close()

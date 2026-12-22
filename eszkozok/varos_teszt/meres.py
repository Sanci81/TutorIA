# teljesítmény: háromszög és rajzhívás a bevezető jeleneteiben: python3 meres.py taxi|busz
import json, time, sys
from playwright.sync_api import sync_playwright
import stub
srv = stub.indit(8795); mod = sys.argv[1] if len(sys.argv) > 1 else 'taxi'
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    pg = b.new_page(viewport={'width': 480, 'height': 270}); e = []; pg.on('pageerror', lambda x: e.append(str(x)[:300]))
    pg.add_init_script('window.FIX=1;window.FIXM=1;'); t = time.time(); pg.goto('http://127.0.0.1:8795/varos-uj?c=HU&g=4'); pg.wait_for_function('window.READY===true', timeout=150000); print('betöltés', round(time.time() - t, 1)); pg.evaluate('window.WARM && WARM(40)')
    pg.evaluate("localStorage.setItem('varosuj_kinezet_1','{\"fajta\":\"fiu\"}')")
    r = pg.evaluate("""async mod=>{window._bevMod=mod;const V=VAROS,out=[];const inf=V.renderer.info;const R=V.renderer.render.bind(V.renderer);let tri=0,call=0;window._bp=V.bevezeto(true).then(()=>{window._bk2=1});let i=0,ures=0;const volt={};const t0=performance.now();
      while(!window._bk2&&performance.now()-t0<250000&&ures<600){i++;const h=V.bevHol||[0,0];if(V._bevRes&&V.belso.aktiv&&!window._bk){V.renderer.render=(s,c)=>{R(s,c);tri+=inf.render.triangles;call+=inf.render.calls;};tri=call=0;V.belso.kep(.05,2000);out.push(['csarnok',Math.round(tri/1000)+'k',call]);window._bk=1;V._bevRes();}
        const mer=!volt[h[0]]&&h[0]&&h[1]>.5; V.renderer.render=(s,c)=>{if(mer){R(s,c);tri+=inf.render.triangles;call+=inf.render.calls;}}; if(V.helyette){ures=0;tri=call=0;V.helyette(.1,1000+i*50);if(mer){volt[h[0]]=1;out.push([h[0],Math.round(tri/1000)+'k',call]);}} else ures++; await new Promise(r=>setTimeout(r,ures?4:0));}
      V.renderer.render=R;return out}""", mod)
    print(r, e[:3]); b.close()

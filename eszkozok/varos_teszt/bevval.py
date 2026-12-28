# a bevezető FIX nélkül, a jelenetek közti átmenetek próbája (kézi léptetés, valódi várakozás)
import sys,os; sys.path.insert(0,'/tmp/sz')
from playwright.sync_api import sync_playwright
import stub
PORT=9200+os.getpid()%90; stub.indit(PORT); MOD=sys.argv[1] if len(sys.argv)>1 else 'taxi'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=b.new_page(viewport={'width':240,'height':140}); e=[]; pg.on('pageerror',lambda x:e.append(str(x)[:500])); pg.set_default_timeout(560000)
    pg.add_init_script('window.FIX=1;window.KISERO="anya";localStorage.setItem("varosuj_kinezet_1",JSON.stringify({fajta:"fiu",felso:"#3a9ad9",haj:"#1c1410",bor:"#c98d5e",kisero:"anya"}));'); pg.goto(f'http://127.0.0.1:{PORT}/varos-uj?c=HU&g=4'); pg.wait_for_function('window.READY===true',timeout=300000)
    r=pg.evaluate("""async mod=>{const V=VAROS,K=[];window._bevMod=mod;V.bevezeto(true).then(()=>{window._bkesz=1}).catch(x=>{window._bhiba=String(x&&x.stack||x)});const R=V.renderer.render;V.renderer.render=()=>{};const w=ms=>new Promise(r=>setTimeout(r,ms));let k=0,e0=-1,t0=0,T=performance.now();
      for(let i=0;i<60000&&!window._bkesz&&!window._bhiba&&performance.now()-T<500000;i++){const h=V.bevHol||[0,0];if(h[0]>0)window.FIX=0;if(h[0]!==e0){e0=h[0];t0=performance.now();K.push(h[0]+'@'+((performance.now()-T)/1000).toFixed(1))}
        const n=h[1]>.12&&h[1]<.6?.6:.05;if(V.belso.aktiv&&V._bevRes===undefined&&!k&&performance.now()-t0>0){k=1;}
        if(V.belso.aktiv){V.belso.kep(.1,1000+i*50);[...document.querySelectorAll('button')].filter(b=>/Tovább|Taxival|Megvárom/.test(b.textContent)&&(mod==='busz'?!/Taxival/.test(b.textContent):!/Megv/.test(b.textContent))).slice(-1).forEach(b=>{if(i%30===0)b.click()});}
        else if(V.helyette)V.helyette(n,1000+i*50);else window.LEPKOCKA(.05,1000+i*50);await w(4)}
      return [window._bhiba||(window._bkesz?'kész':'NEM KÉSZ'),K.join(' '),!!V.helyette,!!V.bevezetoMegy]}""",MOD); print(r,e[:3]); b.close()

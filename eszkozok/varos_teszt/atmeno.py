# út közbeni viselkedés: zebra (megáll, körbenéz, sétál), véletlen koppintás, belépés gomb – idősoros napló
import sys, json, time
from playwright.sync_api import sync_playwright
import stub
srv = stub.indit(8805)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    pg = b.new_page(viewport={'width': 1000, 'height': 600}); e = []; pg.on('pageerror', lambda x: e.append(str(x)[:400])); pg.add_init_script('window.FIX=1;'); pg.goto('http://127.0.0.1:8805/varos-uj?c=' + (sys.argv[1] if len(sys.argv) > 1 else 'HU') + '&g=4&f=lany'); pg.wait_for_function('window.READY===true', timeout=150000)
    print(pg.evaluate("""async()=>{const V=VAROS,J=V.jatek,P=V.player,R=V.renderer.render;V.renderer.render=()=>{};WARM(60);const L=[];const b=J.EPID.konyvtar;J.tedd(J.EPID.pekseg.node);J.setal(b);let t=0,all=null,zeb=0,zT=0,varT=0,max=0,kerd=0;const ker=()=>[...document.querySelectorAll('.vj-p .vj-bub')].map(x=>x.innerText).join('|');
      for(let i=0;i<30*260;i++){LEPKOCKA(1/30,1000+i*33);t+=1/30;const x=V.figP.slice();if(P.var){varT+=1/30;}else if(varT){L.push('zebra előtt várt '+varT.toFixed(1)+' mp');varT=0;}
        if(P.typ==='zebra'&&P.moving){if(!zT){zT=t;zeb=0;}zeb+=Math.hypot(x[0]-(all||x)[0],x[1]-(all||x)[1]);}else if(zT){L.push('átment '+(t-zT).toFixed(1)+' mp alatt, '+(zeb/(t-zT)).toFixed(2)+' m/s, mozdulat végig séta');zT=0;}
        all=x;if(!kerd&&t>6&&P.moving&&P.typ!=='zebra'){kerd=1;const e0=x.slice();const cv=document.getElementById('c'),r=cv.getBoundingClientRect();const pd=(tp,x,y)=>cv.dispatchEvent(new PointerEvent(tp,{clientX:x,clientY:y,button:0,bubbles:true}));pd('pointerdown',300,520);pd('pointerup',300,520);L.push('KÉRDÉS: '+ker());for(let k=0;k<60;k++)LEPKOCKA(1/30,k*33);L.push('közben elmozdult: '+Math.hypot(V.figP[0]-e0[0],V.figP[1]-e0[1]).toFixed(2)+' m');[...document.querySelectorAll('.vj-p button')].find(b=>/tovább|sigo/.test(b.textContent)).click();L.push('cél megmaradt: '+(V.cel===b)+', úton: '+!!P.path);}
        if(J.bent){L.push('bent: '+t.toFixed(0)+' mp után; gomb bent: '+!!document.querySelector('.vj-ajto'));break;}await 0;if(i%40===0)await new Promise(r=>setTimeout(r,8));}
      for(let k=0;k<30;k++){LEPKOCKA(1/30,k*33);await new Promise(r=>setTimeout(r,8));}L.push('ajtó gomb a teremben: '+!!document.querySelector('.vj-ajto')+', bent='+!!J.bent);V.renderer.render=R;return L.join('\\n')}""")); print(e[:4]); b.close()

# füstpróba: minden épületbe belép, mindent megnyom, vásárol, játszik; csak a hibákat írja ki: python3 mindenbe.py HU 4
import json, sys, time
from playwright.sync_api import sync_playwright
import stub
C, g = sys.argv[1], int(sys.argv[2]); import os; PORT = int(os.environ.get('PORT', 8871)); srv = stub.indit(PORT)
JS = r"""async()=>{const V=VAROS,W=V.jatek,J=JATEK,al=ms=>new Promise(r=>setTimeout(r,ms)),H=[],N=[];window.VASART=1;window.setIdo(11.5);W.zar();V.kovet||window.walkMode();V.renderer.render=()=>{};let o=1000;
const lep=(n,dt)=>{for(let i=0;i<n;i++){o+=dt*1000;try{LEPKOCKA(dt,o)}catch(e){H.push('kocka: '+String(e.stack||e).slice(0,300));break}}};
const nyom=async(max,tilt)=>{for(let k=0;k<max;k++){const b=[...document.querySelectorAll('.vj-p button:not(.vj-x):not(.vj-hang):not(:disabled)')].filter(b=>b.offsetParent&&!(tilt&&tilt.test(b.textContent)));if(!b.length)break;const x=b[Math.floor(Math.random()*b.length)];try{x.click()}catch(e){H.push('gomb '+x.textContent.slice(0,30)+': '+String(e.stack||e).slice(0,300))}await al(8);lep(6,.05)}};
window.addEventListener('unhandledrejection',e=>H.push('ígéret: '+String(e.reason&&e.reason.stack||e.reason).slice(0,300)));
for(const id in W.EPID){const b=W.EPID[id];if(!b||!V.belso.van(id))continue;try{W.tedd(b.node===undefined?b.kapu:b.node);lep(3,.05);await V.belso.nyit(id,b);W.zar();lep(20,.05);const R=V.belso.terem;const n=R.pont.length;let akc=0;
 for(const q of R.pont.slice()){if(V.belso.terem!==R)break;V.belso.odamegy(q);lep(260,.05);await al(15);await nyom(q.e&&q.e.akcio?14:3,/🚌|🚕|➜|Kilép|Salir|Kimegy|Vissza a városba|Volver/);lep(60,.05);W.zar();V.belso.K.foglalt=false;akc++}
 if(J.BOLT[id]&&V.belso.terem===R){W.bolt(b,id);await al(10);const plusz=[...document.querySelectorAll('.vj-p button')].filter(x=>x.offsetParent);for(const p of plusz.slice(0,3))p.click();await al(5);const f=[...document.querySelectorAll('.vj-p button')].find(x=>/Fizet|Pago|Pagar/.test(x.textContent));if(f&&!f.disabled){f.click();await al(30)}lep(500,.05);await al(20);lep(200,.05);await al(1000);await nyom(4,/➜/);W.zar()}
 if(V.belso.aktiv)await W.kilep();lep(5,.05);N.push(id+' '+n+'/'+akc)}catch(e){H.push(id+': '+String(e.stack||e).slice(0,400));try{if(V.belso.aktiv)V.belso.zar()}catch(x){}}}
return [N,H]}"""
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    pg = b.new_page(viewport={'width': 700, 'height': 460}); e = []; pg.on('pageerror', lambda x: e.append(str(x)[:400])); pg.on('console', lambda m: e.append(m.text[:400]) if m.type == 'error' and '404' not in m.text else None); pg.add_init_script('window.FIX=1;'); pg.goto(f'http://127.0.0.1:{PORT}/varos-uj?c={C}&g={g}'); pg.wait_for_function('window.READY===true', timeout=200000); t = time.time(); r = pg.evaluate(JS); print(len(r[0]), 'terem,', round(time.time() - t), 'mp:', ', '.join(r[0])); print('HIBÁK:', len(r[1])); [print('  ', x) for x in list(dict.fromkeys(r[1]))[:14]]; print('konzol', list(dict.fromkeys(e))[:8]); b.close()

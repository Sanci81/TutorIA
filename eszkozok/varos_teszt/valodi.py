# VALÓDI LEJÁTSZÁS: a FIX tesztmód NÉLKÜL, a rendes időzítőkkel, 30 kép/mp-es virtuális órával; ugyanazt látja, amit Sándor.
# python3 valodi.py ki_mappa tol ig lépés(mp) [HU|ES] [óra] [anya|apa|nagyi]
import sys,os,base64,json; sys.path.insert(0,'/tmp/sz')
from playwright.sync_api import sync_playwright
import stub
PORT=9400+os.getpid()%90; stub.indit(PORT); KI=sys.argv[1]; TOL,IG,LP=float(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]); NY=sys.argv[5] if len(sys.argv)>5 else 'HU'; ORA=float(sys.argv[6]) if len(sys.argv)>6 else 12; KIS=sys.argv[7] if len(sys.argv)>7 else 'apa'; os.makedirs(KI,exist_ok=True)
INIT="""(()=>{const P=performance.now.bind(performance),ST=window.setTimeout.bind(window),CT=window.clearTimeout.bind(window),SI=window.setInterval.bind(window),CI=window.clearInterval.bind(window),RA=window.requestAnimationFrame.bind(window);let v=0,T=0,Q=[],R=[],id=1e6;window.__ST=ST;
performance.now=()=>v?T:P();window.setTimeout=(f,ms,...a)=>{if(!v)return ST(f,ms,...a);Q.push({t:T+(+ms||0),f:()=>f(...a),id:++id});return id};window.setInterval=(f,ms,...a)=>{if(!v)return SI(f,ms,...a);Q.push({t:T+(+ms||1),f:()=>f(...a),id:++id,iv:+ms||1});return id};
window.clearTimeout=i=>{Q=Q.filter(q=>q.id!==i);CT(i)};window.clearInterval=i=>{Q=Q.filter(q=>q.id!==i);CI(i)};window.requestAnimationFrame=f=>{if(!v)return RA(t=>v?R.push(f):f(t));R.push(f);return 1};
window.VIRT=()=>{T=P();v=1};window.VLEP=ms=>{T+=ms;const L=Q.filter(q=>q.t<=T).sort((a,b)=>a.t-b.t);Q=Q.filter(q=>q.t>T||q.iv);for(const q of L){if(q.iv)q.t=T+q.iv;try{q.f()}catch(e){console.error(e)}}const r=R;R=[];for(const f of r)try{f(T)}catch(e){console.error(e)}};})();"""
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=b.new_page(viewport={'width':800,'height':450}); e=[]; pg.on('pageerror',lambda x:e.append(str(x)[:300])); pg.on('console',lambda m:e.append(m.text[:300]) if m.type=='error' and '404' not in m.text and 'ERR_' not in m.text else None); pg.set_default_timeout(590000)
    pg.add_init_script(INIT); pg.add_init_script('window.BUSZ='+('1' if len(sys.argv)>8 else '0')+';window.KISERO="%s";localStorage.setItem("varosuj_kinezet_1",JSON.stringify({fajta:"fiu",felso:"#e83a3a",haj:"#3a2418",bor:"#f0c6a0",kisero:"%s"}));localStorage.setItem("varosuj_szint","0");'%(KIS,KIS)); pg.goto(f'http://127.0.0.1:{PORT}/varos-uj?c={NY}&g=4'); pg.wait_for_function('window.READY===true',timeout=400000)
    pg.evaluate("""async o=>{setIdo(o);VIRT();const V=VAROS;if(!window.KAPU)V.gpuVar=()=>false;const R=V.renderer,rr=R.render.bind(R);window.RAJZ=false;R.render=(s,c)=>{if(window.RAJZ)rr(s,c)};window.NAPLO=[];V.jatek.kivagyok=r=>r();V.kivalaszto=async()=>window.KISERO;VAROS.bevezeto&&(window._bp=VAROS.bevezeto(false).catch(x=>console.error(x)))}""",ORA)
    r=pg.evaluate("""async([tol,ig,lp])=>{const V=VAROS,w=()=>new Promise(r=>__ST(r,0)),K=[];let t0=null,kov=tol,t=0,n=0,j0=-1;const L=[],DB=33.3;const nyom=()=>{const B=[...document.querySelectorAll('button')].filter(b=>b.offsetParent),k=B.find(b=>(window.BUSZ?/Megvárom a buszt|Espero el/:/Taxival megyek|Voy en taxi/).test(b.textContent))||B.find(b=>/Kész|Listo|Indul|Őt választom|Apa|Papá/.test(b.textContent)&&!/Tovább|Kihagy/.test(b.textContent));if(k&&t-(k._t||-9)>1.5){k._t=t;L.push([t.toFixed(1),'GOMB '+k.textContent.trim().slice(0,30)]);k.click()}};
     while(t<ig&&n<20000){if(n%3===0||V.belso.aktiv)await w();else await Promise.resolve();n++;t+=DB/1000;const kell=t>=kov;window.RAJZ=kell;VLEP(DB);
      const h=V.bevHol||[0,0];if(h[0]!==j0){j0=h[0];L.push([t.toFixed(1),'jelenet '+j0+' '+(V.belso.aktiv?'bent':'')])}
      if(n%15===0)nyom();
      if(V.belso.aktiv&&V.bevezetoMegy&&!window.BKL&&V._sajat){const g=V._sajat.g,p=g.position;if(g.visible&&p.z>-9.6&&(window._kt=(window._kt||0)+DB/1000)>1.5){const q=p.clone();q.y+=.1;q.project(V.belso.kam);if(q.z<1&&Math.abs(q.x)<.9&&Math.abs(q.y)<.9){window.BKL=1;L.push([t.toFixed(1),'KATT a bőröndre']);V.belsoTap(q)}}}
      if(kell){kov+=lp;const c=document.getElementById('c');K.push([t.toFixed(2),j0,c.toDataURL('image/jpeg',.8),(document.querySelector('.vj-fed.be,.fed.be')?1:0)]);}
      if(!V.bevezetoMegy&&t>5&&V.belso.aktiv===false&&j0>10)break}
     return [K,L]}""",[TOL,IG,LP])
    for x in r[1]: print(*x)
    json.dump([[k[0],k[1]] for k in r[0]],open(KI+'/lista.json','w'))
    for i,k in enumerate(r[0]): open(f'{KI}/k{i:03d}.jpg','wb').write(base64.b64decode(k[2].split(',')[1]))
    print(len(r[0]),'kép',e[:4]); b.close()

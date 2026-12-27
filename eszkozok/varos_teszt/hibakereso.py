# AUTOMATA HIBAKERESŐ a belső terekre: python3 hibakereso.py [HU|ES]
# minden épületben: elérhető-e az ajtótól minden tárgy, ember és szék; áll-e valaki bútorban vagy másik emberben; lebeg vagy süllyed-e valaki; van-e programhiba; lóg-e tárgy a levegőben
import sys,os,json; sys.path.insert(0,'/tmp/sz')
from playwright.sync_api import sync_playwright
import stub
NY=sys.argv[1] if len(sys.argv)>1 else 'HU'; PORT=9600+os.getpid()%300; stub.indit(PORT); ossz=0
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=b.new_page(viewport={'width':760,'height':420}); e=[]; pg.on('pageerror',lambda x:e.append(str(x)[:300])); pg.on('console',lambda m:e.append('konzol '+m.text[:200]) if m.type=='error' and '404' not in m.text and 'ERR_' not in m.text else None)
    pg.add_init_script('window.FIX=1;'); pg.goto(f'http://127.0.0.1:{PORT}/varos-uj?c={NY}&g=4'); pg.wait_for_function('window.READY===true',timeout=200000)
    pg.evaluate("()=>{const V=VAROS;window.setIdo(11);V.jatek.zar();V.kovet||window.walkMode();V.renderer.render=()=>{};}")
    ids=[i for i in pg.evaluate("Object.keys(window.BELSO.TEREM)") if len(sys.argv)<3 or i in sys.argv[2].split(',')]
    for id in ids:
        try:
            r=pg.evaluate("""async id=>{const V=VAROS,J=V.jatek,T3=V.THREE,b=J.EPID[id]||(id==='otthon'?V.homeB:null);if(!b)return ['nincs ilyen ház a városban'];if(V.belso.aktiv)V.belso.zar();J.tedd(b.node===undefined?b.kapu:b.node);await V.belso.nyit(id,b);J.zar();const T=V.belso.terem,K=V.belso.K,H=[];for(let i=0;i<30;i++)V.belso.kep(.05,2000+i*50);
              const RS=.25,nx=T.nx,nz=T.nz,ce=(x,z)=>[Math.floor((x+T.w/2)/RS),Math.floor((z+T.d/2)/RS)];
              const el=T.gk.map((g,k)=>{const R=new Uint8Array(nx*nz);let s=[];if(k===0)s=[ce(T.ajto[0],T.ajto[1]-2.5)];else{let m=0;for(let i=0;i<g.length;i++)if(!g[i]&&!R[i]){const L=[[i%nx,Math.floor(i/nx)]],q=new Set([i]);while(L.length){const [x,z]=L.pop();for(const [a,c] of [[1,0],[-1,0],[0,1],[0,-1]]){const X=x+a,Z=z+c,n=Z*nx+X;if(X>=0&&Z>=0&&X<nx&&Z<nz&&!g[n]&&!q.has(n)){q.add(n);L.push([X,Z])}}}if(q.size>m){m=q.size;R.fill(0);q.forEach(n=>R[n]=1)}}return R}
                R[s[0][1]*nx+s[0][0]]=1;while(s.length){const [x,z]=s.pop();for(const [a,c] of [[1,0],[-1,0],[0,1],[0,-1]]){const X=x+a,Z=z+c,n=Z*nx+X;if(X>=0&&Z>=0&&X<nx&&Z<nz&&!g[n]&&!R[n]){R[n]=1;s.push([X,Z])}}}return R});
              const kozel=(x,z,k,r)=>{const [i,j]=ce(x,z),n=Math.ceil(r/RS);for(let a=-n;a<=n;a++)for(let c=-n;c<=n;c++){const X=i+a,Z=j+c;if(X>=0&&Z>=0&&X<nx&&Z<nz&&el[k][Z*nx+X]&&Math.hypot(a,c)*RS<=r)return true}return false};
              const szabad=T.gk[0].reduce((a,x)=>a+(x?0:1),0),jart=el[0].reduce((a,x)=>a+x,0);if(jart<szabad*.55)H.push('bejárható rész csak '+Math.round(100*jart/szabad)+'%');
              (T.pont||[]).forEach(q=>{const x=q.x===undefined?q.nx:q.x,z=q.z===undefined?q.nz:q.z;if(!kozel(x,z,q.sz||0,.8))H.push('nem érhető el: '+(q.e||q.nev||q.tip||'pont')+' '+x.toFixed(1)+','+z.toFixed(1))});
              if(id==='allatkert')(window.ALLATOK||[]).forEach(A=>{const q=A.g.getWorldPosition(new T3.Vector3());if(kozel(q.x,q.z,0,.3))H.push('be lehet menni az állathoz: '+A.nev+' '+q.x.toFixed(1)+','+q.z.toFixed(1))});
              const N=T.npc.filter(n=>n.g&&n.g.visible);const P=new T3.Vector3();const hol=N.map(n=>{n.g.getWorldPosition(P);return [P.x,P.y,P.z,n.klipA||'']});
              for(let i=0;i<hol.length;i++){for(let j=i+1;j<hol.length;j++){const d=Math.hypot(hol[i][0]-hol[j][0],hol[i][2]-hol[j][2]);if(d<.36&&Math.abs(hol[i][1]-hol[j][1])<1)H.push('két ember egymásban '+hol[i].slice(0,3).map(v=>v.toFixed(1))+' '+hol[i][3]+'/'+hol[j][3])}
                const [x,y,z,kl]=hol[i];if(/ul|isz|esz|usz|bic|fek|olv/.test(kl))continue;for(const o of T.akad){if((o.sz||0)!==(y>2?1:0)||(o.w<=.56&&o.d<=.56&&Math.hypot(o.x-x,o.z-z)<.12))continue;const c=Math.cos(o.rot),s=Math.sin(o.rot),dx=x-o.x,dz=z-o.z,a=Math.abs(dx*c-dz*s)-o.w/2,d2=Math.abs(dx*s+dz*c)-o.d/2;if(a<-.1&&d2<-.1)H.push('ember bútorban '+x.toFixed(1)+','+z.toFixed(1)+' '+kl+' (bútor '+o.w.toFixed(1)+'x'+o.d.toFixed(1)+')')}}
              // lebegés: lefelé mért távolság a talptól
              const hal=[];T.sc.traverse(o=>{if(o.isMesh&&o.visible&&!o.isSkinnedMesh&&!(V.belso.gyerek&&(()=>{let q=o;while(q){if(q===V.belso.gyerek.g)return true;q=q.parent}return false})())&&!N.some(n=>{let q=o;while(q){if(q===n.g)return true;q=q.parent}return false}))hal.push(o)});const rc=new T3.Raycaster();rc.far=3;rc.camera=V.belso.kam;
              hol.forEach(([x,y,z,kl])=>{if(/ul|usz|bic|fek|isz|esz|olv|masz|cs/.test(kl))return;rc.set(new T3.Vector3(x,y+.5,z),new T3.Vector3(0,-1,0));const h=rc.intersectObjects(hal,false).filter(q=>q.object.material&&!q.object.material.transparent)[0];if(!h){H.push('nincs padló alatta '+x.toFixed(1)+','+z.toFixed(1)+' '+kl);return}const d=h.distance-.5;if(Math.abs(d)>.045)H.push((d>0?'lebeg ':'süllyed ')+(d*100).toFixed(0)+' cm '+x.toFixed(1)+','+z.toFixed(1)+' '+kl)});
              // a gyerek: ahova eljuthat, ott a padló magassága egyezzen a talpával; és ne legyen semmi a testében
              const mag={},lp=T.kint?8:2;for(let k=0;k<T.gk.length;k++){const y0=k?T.lepcso.n*T.lepcso.m:0;for(let j=0;j<nz;j+=lp)for(let i=0;i<nx;i+=lp){if(!el[k][j*nx+i])continue;const x=(i+.5)*RS-T.w/2,z=(j+.5)*RS-T.d/2;rc.set(new T3.Vector3(x,y0+1.0,z),new T3.Vector3(0,-1,0));rc.far=2;const h=rc.intersectObjects(hal,false).filter(q=>q.object.material&&!q.object.material.transparent)[0];const d=h?1-h.distance:-9;K.p=[x,z];K.ut=null;K.nez=null;V.belso.lepes?V.belso.lepes(.001):0;const m=V.belso.dobog?V.belso.dobog(x,z):0;if(Math.abs(d-(m||0))>.07){const kul=k+'/'+(d<-5?'nincs padló':(d*100).toFixed(0)+' cm');(mag[kul]=mag[kul]||[]).push(x.toFixed(1)+','+z.toFixed(1))}}}
              Object.entries(mag).forEach(([k,l])=>H.push('gyerek alatt/benne '+k+' ×'+l.length+' pl. '+l.slice(0,3).join(' | ')));
              return H}""",id)
        except Exception as x: r=['HIBA '+str(x)[:300]]
        r+=e; e.clear(); ossz+=len(r); print(('JÓ   ' if not r else 'BAJ  ')+id,r,flush=True)
    print('ÖSSZES TALÁLT:',ossz); b.close()

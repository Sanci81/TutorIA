# HIBAKERESŐ BÁBU: végigmegy a város MINDEN gyalogútján és minden belső téren, és kiírja, hol megy át valamin, hol lebeg vagy süllyed, hová nem jut el.
# python3 babu.py [varos|bent|mind] [oldal]      a talált helyek: /tmp/sz2/babu.json ; kép egy helyről: varoskep.py
# python3 babu.py ir      belső terek 6 változatban (HU 2,4,6,8, ES 3,6) → babu_adat.js: ahol mindegyikben belelógna valamibe, oda a gyerek nem léphet
# Amit NEM tud megítélni: szép-e, természetes-e a mozgás, érthető-e, unalmas-e. Azt embernek kell megnéznie.
import sys, os, json, time
from playwright.sync_api import sync_playwright
import stub
MIT = sys.argv[1] if len(sys.argv) > 1 else 'mind'; OLD = sys.argv[2] if len(sys.argv) > 2 else 'varos-uj?c=HU&g=4'
PORT = int(os.environ.get('PORT', 8931)); srv = stub.indit(PORT)
KOZOS = r"""
// háromszögek vízszintes szelete egy rácson: ami y0..y1 magasságban áll, az akadály (cellánként az első tárgy sorszáma)
window.SZELET=(X0,Z0,W,H,C,y0,y1)=>{const g=new Uint16Array(W*H),nev=[''];const jel=(x,z,id)=>{const i=Math.floor((x-X0)/C),j=Math.floor((z-Z0)/C);if(i>=0&&j>=0&&i<W&&j<H&&!g[j*W+i])g[j*W+i]=id};
 const vonal=(a,b,id)=>{const d=Math.hypot(b[0]-a[0],b[2]-a[2]),n=Math.max(1,Math.ceil(d/(C*.7)));for(let k=0;k<=n;k++)jel(a[0]+(b[0]-a[0])*k/n,a[2]+(b[2]-a[2])*k/n,id)};
 const har=(p,q,r,id)=>{const mn=Math.min(p[1],q[1],r[1]),mx=Math.max(p[1],q[1],r[1]);if(mx<y0||mn>y1)return;let P=[p,q,r];for(const [s,h] of [[1,y0],[-1,-y1]]){const K=[];for(let i=0;i<P.length;i++){const a=P[i],b=P[(i+1)%P.length],da=s*a[1]-h,db=s*b[1]-h;if(da>=0)K.push(a);if((da>=0)!==(db>=0)){const t=da/(da-db);K.push([a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,a[2]+(b[2]-a[2])*t])}}P=K;if(P.length<2)return}
  for(let i=0;i<P.length;i++)vonal(P[i],P[(i+1)%P.length],id);const w=Math.max(...P.map(a=>a[0]))-Math.min(...P.map(a=>a[0])),h=Math.max(...P.map(a=>a[2]))-Math.min(...P.map(a=>a[2]));if(w>C*2&&h>C*2&&P.length>2){for(let k=1;k<P.length-1;k++){const a=P[0],b=P[k],c=P[k+1],n=Math.ceil(Math.max(Math.hypot(b[0]-a[0],b[2]-a[2]),Math.hypot(c[0]-a[0],c[2]-a[2]))/(C*.8));if(n>400)continue;for(let i=0;i<=n;i++)for(let j=0;j<=n-i;j++)jel(a[0]+(b[0]-a[0])*i/n+(c[0]-a[0])*j/n,a[2]+(b[2]-a[2])*i/n+(c[2]-a[2])*j/n,id)}}};
 return {g,nev,W,H,C,X0,Z0,halo(geo,m,n){const p=geo.attributes.position;if(!p)return;const id=nev.push(n)-1,ix=geo.index,e=m.elements,T=i=>{const x=p.getX(i),y=p.getY(i),z=p.getZ(i);return[e[0]*x+e[4]*y+e[8]*z+e[12],e[1]*x+e[5]*y+e[9]*z+e[13],e[2]*x+e[6]*y+e[10]*z+e[14]]};const N=ix?ix.count:p.count;for(let i=0;i<N;i+=3){const a=ix?ix.getX(i):i,b=ix?ix.getX(i+1):i+1,c=ix?ix.getX(i+2):i+2;har(T(a),T(b),T(c),id)}},
  hol(x,z,r){for(let dx=-r;dx<=r+1e-6;dx+=C)for(let dz=-r;dz<=r+1e-6;dz+=C){if(dx*dx+dz*dz>r*r+1e-6)continue;const i=Math.floor((x+dx-X0)/C),j=Math.floor((z+dz-Z0)/C);if(i>=0&&j>=0&&i<W&&j<H&&g[j*W+i])return g[j*W+i]}return 0}}};
// a talaj magassága cellánként: a legmagasabb, felfelé néző felület plafon alatt
window.TALAJ=(X0,Z0,W,H,C,plafon)=>{const h=new Float32Array(W*H).fill(-99);return {h,halo(geo,m){const p=geo.attributes.position,ix=geo.index,e=m.elements,N=ix?ix.count:p.count,T=i=>{const x=p.getX(i),y=p.getY(i),z=p.getZ(i);return[e[0]*x+e[4]*y+e[8]*z+e[12],e[1]*x+e[5]*y+e[9]*z+e[13],e[2]*x+e[6]*y+e[10]*z+e[14]]};for(let q=0;q<N;q+=3){const a=T(ix?ix.getX(q):q),b=T(ix?ix.getX(q+1):q+1),c=T(ix?ix.getX(q+2):q+2);if(Math.min(a[1],b[1],c[1])>plafon)continue;const D=(b[2]-c[2])*(a[0]-c[0])+(c[0]-b[0])*(a[2]-c[2]);if(Math.abs(D)<1e-9)continue;const ux=b[0]-a[0],uy=b[1]-a[1],uz=b[2]-a[2],vx=c[0]-a[0],vy=c[1]-a[1],vz=c[2]-a[2],nx=uy*vz-uz*vy,ny=uz*vx-ux*vz,nz=ux*vy-uy*vx;if(Math.abs(ny)<.5*Math.hypot(nx,ny,nz))continue;
  const i0=Math.max(0,Math.floor((Math.min(a[0],b[0],c[0])-X0)/C)),i1=Math.min(W-1,Math.ceil((Math.max(a[0],b[0],c[0])-X0)/C)),j0=Math.max(0,Math.floor((Math.min(a[2],b[2],c[2])-Z0)/C)),j1=Math.min(H-1,Math.ceil((Math.max(a[2],b[2],c[2])-Z0)/C));for(let j=j0;j<=j1;j++)for(let i=i0;i<=i1;i++){const x=X0+(i+.5)*C,z=Z0+(j+.5)*C,l1=((b[2]-c[2])*(x-c[0])+(c[0]-b[0])*(z-c[2]))/D,l2=((c[2]-a[2])*(x-c[0])+(a[0]-c[0])*(z-c[2]))/D,l3=1-l1-l2;if(l1<-.001||l2<-.001||l3<-.001)continue;const y=l1*a[1]+l2*b[1]+l3*c[1];if(y<=plafon&&y>h[j*W+i])h[j*W+i]=y}}},
  hol(x,z){const i=Math.floor((x-X0)/C),j=Math.floor((z-Z0)/C);return i<0||j<0||i>=W||j>=H?-99:h[j*W+i]}}};
"""
VAROS = r"""async()=>{const V=VAROS,T=V.THREE,X0=60,Z0=0,C=.12,W=Math.ceil(1200/C),H=Math.ceil(860/C),S=SZELET(X0,Z0,W,H,C,.42,1.45),CT=.25,G0=TALAJ(X0,Z0,Math.ceil(1200/CT),Math.ceil(860/CT),CT,1.35);
 V.jatek.zar();window.setIdo(11.5);window.walkMode();V.EPUL.forEach(q=>{if(!q[1]){q[1]=q[3](0);q[1].updateMatrixWorld(true)}});V.scene.updateMatrixWorld(true);
 const lodM=new Set(V.LODOK.flatMap(l=>[...l.K.flat(),...l.K3])),kihagy=new Set([V.fig,V.marker,V.tenger,...V.vehObjs]),nevez=o=>{let p=o;while(p){if(p.userData&&p.userData.b)return p.userData.b.nev;p=p.parent}return o.name||(o.isInstancedMesh?'sok egyforma':'')+' '+((o.material&&o.material.color)?'#'+o.material.color.getHexString():'')};
 V.LODOK.forEach((L,k)=>L.lista.forEach(x=>{const g=L.K[x.m][0].geometry;if(!g||!g.attributes.position)return;S.halo(g,x.mx,'LOD'+k+(L===V.hazLod?' ház':'')+' m'+x.m);G0.halo(g,x.mx)}));
 const fenyes=o=>o.material&&(o.material.type==='MeshBasicMaterial'||(o.material.transparent&&o.material.opacity<.95)||o.material.visible===false);const bejar=o=>{if(o.isMesh&&fenyes(o)){o.children.forEach(bejar);return}if(kihagy.has(o)||lodM.has(o)||o.isSprite||o.isPoints||o.isLight)return;if(o.isInstancedMesh){if(o.geometry.attributes.an||o.geometry.isInstancedBufferGeometry)return;const m=new T.Matrix4();for(let i=0;i<o.count;i++){o.getMatrixAt(i,m);m.premultiply(o.matrixWorld);S.halo(o.geometry,m,nevez(o));G0.halo(o.geometry,m)}}else if(o.isMesh&&!o.geometry.isInstancedBufferGeometry&&!o.geometry.attributes.an&&o.renderOrder>-50){S.halo(o.geometry,o.matrixWorld,nevez(o));G0.halo(o.geometry,o.matrixWorld)}o.children.forEach(c=>{if(V.EPUL.some(q=>q[2]===c))return;bejar(c)})};V.scene.children.forEach(bejar);
 const N=V.G.walk.nodes,ki=[],mag=[];let m=0,hossz=0;const F=V.F,ut=(l)=>{const a=N[l.a],b=N[l.b],L=Math.hypot(b[0]-a[0],b[1]-a[1]),n=Math.max(1,Math.ceil(L/.35));hossz+=L;let e=0,h0=0;for(let i=0;i<=n;i++){const x=a[0]+(b[0]-a[0])*i/n,z=a[1]+(b[1]-a[1])*i/n;m++;const k=G0.hol(x,z)>.40?0:S.hol(x,z,.12);if(k&&!e){ki.push([+x.toFixed(2),+z.toFixed(2),l.type,S.nev[k]]);e=1}else if(!k)e=0;
   const y=G0.hol(x,z),kell=l.type==='zebra'?null:V.talajY({p:[x,z],typ:l.type});if(kell!==null&&y>-50){const d=kell-y;if(Math.abs(d)>.09&&!h0){mag.push([+x.toFixed(2),+z.toFixed(2),l.type,+d.toFixed(2),+y.toFixed(2)]);h0=1}else if(Math.abs(d)<=.09)h0=0}}};
 V.G.walk.links.forEach(ut);window._S=S;return {km:+(hossz/1000).toFixed(1),minta:m,ki,mag}}"""
BENT = r"""async()=>{const V=VAROS,W=V.jatek,B=V.belso,ki=[];W.zar();window.setIdo(11.5);window.walkMode();V.renderer.render=()=>{};
 const L=[...Object.keys(W.EPID).filter(id=>W.EPID[id]&&B.van(id)),'repter'];for(const id of [...new Set(L)]){const b=W.EPID[id]||{nev:'Repülőtér',p:[0,0],rot:0,node:V.homeB.node};try{await B.nyit(id,b);W.zar();for(let i=0;i<4;i++)B.kep(.05,1000+i*50);const R=B.terem,K=B.K,C=.05,w=R.w,d=R.d,emb=new Set();(R.npc||[]).forEach(e=>e.g.traverse(o=>emb.add(o)));B.gyerek.g.traverse(o=>emb.add(o));
   for(let sz=0;sz<(R.gk?R.gk.length:1);sz++){const L=R.lepcso;if(sz&&!L)continue;const Y=sz?L.n*L.m:0,S=SZELET(-w/2-1,-d/2-1,Math.ceil((w+2)/C),Math.ceil((d+2)/C),C,Y+.45,Y+1.25);R.sc.updateMatrixWorld(true);R.sc.traverse(o=>{if(!o.isMesh||emb.has(o)||o.isSprite||(o.geometry.attributes.an))return;if(o.material&&(o.material.side===V.THREE.BackSide||o.material.type==='MeshBasicMaterial'&&o.material.transparent))return;if(o.isInstancedMesh){const m=new V.THREE.Matrix4();for(let i=0;i<Math.min(o.count,4000);i++){o.getMatrixAt(i,m);m.premultiply(o.matrixWorld);S.halo(o.geometry,m,'sok')}}else S.halo(o.geometry,o.matrixWorld,(o.material&&o.material.color?'#'+o.material.color.getHexString():''))});
     const g=R.gk?R.gk[sz]:R.g,nx=R.nx,nz=R.nz||g.length/nx,cw=.25,cd=.25,H1=L?L.n*L.d:0,be=sz?[L.a[0]+L.ir[0]*(H1+.6),L.a[1]+L.ir[1]*(H1+.6)]:R.D.be||[R.ajto[0],R.ajto[1]-1.6],cel=(x,z)=>[Math.max(0,Math.min(nx-1,Math.floor((x+w/2)/cw))),Math.max(0,Math.min(nz-1,Math.floor((z+d/2)/cd)))];
     const jar=(G)=>{let s0=null,bd=1e9;const [a0,c0]=cel(be[0],be[1]);for(let j=0;j<nz;j++)for(let i=0;i<nx;i++)if(!G[j*nx+i]){const q=(i-a0)**2+(j-c0)**2;if(q<bd){bd=q;s0=[i,j]}}const v=new Uint8Array(nx*nz),sor=[s0];if(!s0)return v;v[s0[1]*nx+s0[0]]=1;while(sor.length){const [i,j]=sor.pop();for(const [a,c] of [[1,0],[-1,0],[0,1],[0,-1]]){const p=i+a,q=j+c;if(p<0||q<0||p>=nx||q>=nz||v[q*nx+p]||G[q*nx+p])continue;v[q*nx+p]=1;sor.push([p,q])}}return v};
     const P=R.pont.filter(q=>(q.sz||0)===sz).map(q=>[q.x,q.z,q.e&&q.e.m]);if(L)P.push(sz?[be[0],be[1],'lépcső']:[L.a[0]-L.ir[0]*.75,L.a[1]-L.ir[1]*.75,'lépcső']);const er=(v,q)=>{const [i,j]=cel(q[0],q[1]);for(let a=-2;a<=2;a++)for(let c=-2;c<=2;c++){const p=i+a,r=j+c;if(p>=0&&r>=0&&p<nx&&r<nz&&v[r*nx+p])return true}return false};
     const volt=jar(g),nem=P.filter(q=>!er(volt,q)),at=[],nevek={};for(let j=0;j<nz;j++)for(let i=0;i<nx;i++)if(volt[j*nx+i]){const x=-w/2+(i+.5)*cw,z=-d/2+(j+.5)*cd,k=S.hol(x,z,.04);if(k){at.push(j*nx+i);nevek[S.nev[k]]=(nevek[S.nev[k]]||0)+1}}
     const G2=g.slice(),mar=new Set(),jo=[],rossz=[];for(const c0 of at){if(mar.has(c0))continue;const cs=[c0];mar.add(c0);for(let q=0;q<cs.length;q++)for(const t of [1,-1,nx,-nx,nx+1,nx-1,-nx+1,-nx-1]){const n=cs[q]+t;if(!mar.has(n)&&at.includes(n)){mar.add(n);cs.push(n)}}cs.forEach(c=>G2[c]=1);const v2=jar(G2);if(P.some(q=>er(volt,q)&&!er(v2,q))){cs.forEach(c=>G2[c]=0);rossz.push(cs.map(c=>[+(-w/2+(c%nx+.5)*cw).toFixed(1),+(-d/2+(Math.floor(c/nx)+.5)*cd).toFixed(1)]).slice(0,3))}else jo.push(...cs)}
     ki.push({id,sz,nx,nz,jar:Math.round(100*volt.reduce((a,b)=>a+b,0)/(nx*nz)),at:at.length,jo:jo.sort((a,b)=>a-b),rossz,nem,nevek})}
   B.zar()}catch(e){ki.push([id,'HIBA',String(e.stack||e).slice(0,300)]);try{B.zar()}catch(x){}}}return ki}"""
def ir():
    S, D = {}, {}
    with sync_playwright() as p:
        for q in ['c=HU&g=2', 'c=HU&g=4', 'c=HU&g=6', 'c=HU&g=8', 'c=ES&g=3', 'c=ES&g=6']:
            b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--js-flags=--max-old-space-size=6000']); pg = b.new_page(viewport={'width': 640, 'height': 400}); pg.add_init_script('window.FIX=1;window.BABU_NE=1;'); pg.goto(f'http://127.0.0.1:{PORT}/varos-uj?' + q); pg.wait_for_function('window.READY===true', timeout=200000); pg.evaluate(KOZOS); pg.set_default_timeout(900000)
            for r in pg.evaluate(BENT):
                if isinstance(r, list): print('HIBA', q, r); continue
                k = (r['id'], r['sz']); D[k] = r['nx']; S.setdefault(k, []).append(set(r['jo']))
            b.close()
    o = {}
    for (i, z), L in S.items():
        m = sorted(set.intersection(*L))
        if m: o.setdefault(i, {})[z] = [D[(i, z)], m[0]] + [y - x for x, y in zip(m, m[1:])]
    ki = os.path.join(os.environ.get('WEB', '/tmp/sz/web'), 'uj', 'babu_adat.js')
    open(ki, 'w').write('/* A hibakereső bábu (eszkozok/varos_teszt/babu.py ir) mérte ki: ezeken a helyeken belelógna a gyerek egy növénybe vagy bútorba, ezért ide nem léphet. [rácsszélesség, első cella, különbségek…] */\nwindow.BABU_ZAR = ' + json.dumps(o, separators=(',', ':')) + ';\n'); print('babu_adat.js:', sum(len(v) - 1 for x in o.values() for v in x.values()), 'cella')
if MIT == 'ir': ir(); sys.exit()
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--js-flags=--max-old-space-size=6000'])
    pg = b.new_page(viewport={'width': 640, 'height': 400}); e = []; pg.on('pageerror', lambda x: e.append(str(x)[:300])); pg.add_init_script('window.FIX=1;'); pg.goto(f'http://127.0.0.1:{PORT}/' + OLD); pg.wait_for_function('window.READY===true', timeout=200000); pg.evaluate(KOZOS); R = {}; pg.set_default_timeout(900000)
    if MIT in ('varos', 'mind'):
        t = time.time(); r = pg.evaluate(VAROS); R['varos'] = r; print(f"VÁROS: {r['km']} km gyalogút, {r['minta']} mérés, {round(time.time() - t)} mp – tárgyon megy át: {len(r['ki'])}, magasság nem jó: {len(r['mag'])}")
        import collections
        print(collections.Counter((x[2], x[3]) for x in r['ki']).most_common(25)); print(collections.Counter((x[2], round(x[3], 1)) for x in r['mag']).most_common(14))
    if MIT in ('bent', 'mind'):
        t = time.time(); r = pg.evaluate(BENT); R['bent'] = r; print('BELSŐ TEREK', round(time.time() - t), 'mp'); [print('  ', x if isinstance(x, list) else (x['id'], x['sz'], f"járható {x['jar']}%", f"tárgyon át: {x['at']} cella", x['nevek'], 'ÚTBAN, de kell: ' + str(x['rossz']) if x['rossz'] else '', 'NEM ÉRHETŐ EL: ' + str(x['nem']) if x['nem'] else '')) for x in r]
    json.dump(R, open(os.environ.get('KI', '/tmp/sz2/babu.json'), 'w'), ensure_ascii=False); print('hibák', e[:3]); b.close()

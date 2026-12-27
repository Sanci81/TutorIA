try{global.PARKOK=require('vm').runInNewContext(require('fs').readFileSync('/tmp/sz/web/uj/park_adat.js','utf8')+';PARKOK');}catch(e){}
const T=require('/tmp/sz/terv.json'); T.FELULET=require('/tmp/sz/felulet_adat.js'); const G=require('/tmp/sz/web/uj/utgraf.js').build(T), F=require('/tmp/sz/web/uj/forgalom.js');
const lam=Object.values(G.walk?G.walk.links:G.W?G.W.links:{}).length; const DT=1/30;
let cel=0,jit=0,lass=0,n=0,maxC=0,kozel=0,maxV=0;
for(const seed of [3,8]){const f=F(G,T,{cars:140,peds:+(process.env.P||260),seed}); const pl=f.addPlayer(G.buildings[+(process.env.B||20)].node);
for(let i=0;i<220/DT;i++){f.step(DT); if(i<60/DT)continue; const Z=f.peds.filter(p=>p.vis&&!p.player&&p.pos&&p.zeb&&p.megy); let c=0,vv=0; f.peds.forEach(p=>{if(p.var)vv++;});
 Z.forEach(p=>{const l=p._l; if(l){const dx=p.pos[0]-l[0],dy=p.pos[1]-l[1],lat=dx*-p.h[1]+dy*p.h[0],el=dx*p.h[0]+dy*p.h[1]; n++; if(el<.35*p.v*DT)lass++; const s=Math.abs(lat)>.15*DT?Math.sign(lat):0; if(s&&p._s&&s!==p._s)jit++; if(s)p._s=s;} let k=0; Z.forEach(o=>{if(o!==p){const d=Math.hypot(o.pos[0]-p.pos[0],o.pos[1]-p.pos[1]); if(d<.38)kozel++; if(d<5)k++;}}); maxC=Math.max(maxC,k);}); f.peds.forEach(p=>{p._l=p.pos?p.pos.slice():null; if(!p.zeb)p._s=0;}); maxV=Math.max(maxV,vv);}}
console.log('zebran',n,'cammog %',(100*lass/n).toFixed(1),'oldal-valtas/fo-perc',(jit/(n*DT/60)).toFixed(1),'atfedes %',(100*kozel/n).toFixed(1),'csoport',maxC,'varok',maxV);

try{global.PARKOK=require('vm').runInNewContext(require('fs').readFileSync('/tmp/sz/web/uj/park_adat.js','utf8')+';PARKOK');}catch(e){} // a lakóparkok ösvényei is benne vannak a gyalogúthálózatban
const T=require('/tmp/sz/terv.json'); T.FELULET=require('/tmp/sz/felulet_adat.js'); const G=require('/tmp/sz/utgraf.js').build(T), F=require('/tmp/sz/forgalom.js');
const f=F(G,T,{cars:140,peds:140,seed:+(process.argv[2]||3)}); let hits=new Map();
const inside=(c,p)=>{for(let i=0;i<4;i++){const a=c[i],b=c[(i+1)%4];if((b[0]-a[0])*(p[1]-a[1])-(b[1]-a[1])*(p[0]-a[0])<0)return false;}return true;};
for(let i=0;i<9000;i++){f.step(.1); if(i%3)continue; f.vehicles.forEach(v=>{if(!v.p||v.parked)return; const c=f.corners(v); f.peds.forEach(p=>{if(!p.vis||!p.pos||Math.hypot(p.pos[0]-v.p[0],p.pos[1]-v.p[1])>8)return; let cc=c; if(!inside(cc,p.pos)) cc=c.slice().reverse(); if(inside(cc,p.pos)){const k=v.id+'-'+p.id; if(!hits.has(k)){const st=p.path&&p.path[p.k];hits.set(k,{t:i/10,v:v.id,k:v.kind,lt:G.lanes[v.lane].type,vv:+v.v.toFixed(1),p:p.p.map(Math.round),link:st?G.walk.links[st.link].type:'-',pt:+p.t.toFixed(2)});}}})});}
console.log('gyalogos-ütközés',hits.size,[...hits.values()].slice(0,5));

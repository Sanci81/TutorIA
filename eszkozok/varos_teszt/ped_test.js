const T=require('./terv.json'), G=require('../../static/varos/uj/utgraf.js').build(T), F=require('../../static/varos/uj/forgalom.js');
const f=F(G,T,{cars:140,peds:140,seed:+(process.argv[2]||3)}); let hits=new Map();
const inside=(c,p)=>{for(let i=0;i<4;i++){const a=c[i],b=c[(i+1)%4];if((b[0]-a[0])*(p[1]-a[1])-(b[1]-a[1])*(p[0]-a[0])<0)return false;}return true;};
for(let i=0;i<9000;i++){f.step(.1); if(i%3)continue; f.vehicles.forEach(v=>{if(!v.p||v.parked)return; const c=f.corners(v); f.peds.forEach(p=>{if(!p.vis||Math.hypot(p.p[0]-v.p[0],p.p[1]-v.p[1])>8)return; let cc=c; if(!inside(cc,p.p)) cc=c.slice().reverse(); if(inside(cc,p.p)){const k=v.id+'-'+p.id; if(!hits.has(k)){const st=p.path&&p.path[p.k];hits.set(k,{t:i/10,v:v.id,k:v.kind,lt:G.lanes[v.lane].type,vv:+v.v.toFixed(1),p:p.p.map(Math.round),link:st?G.walk.links[st.link].type:'-',pt:+p.t.toFixed(2)});}}})});}
console.log('gyalogos-ütközés',hits.size,[...hits.values()].slice(0,5));

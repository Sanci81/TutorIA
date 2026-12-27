try{global.PARKOK=require('vm').runInNewContext(require('fs').readFileSync('/tmp/sz/web/uj/park_adat.js','utf8')+';PARKOK');}catch(e){}
const T=require('/tmp/sz/terv.json'); T.FELULET=require('/tmp/sz/felulet_adat.js'); const G=require('/tmp/sz/web/uj/utgraf.js').build(T), F=require('/tmp/sz/web/uj/forgalom.js');
for(const be of [0,1]){const f=F(G,T,{cars:60,peds:140,seed:3});for(let i=0;i<600;i++)f.step(.05);
// akadályok: a járdaszakaszok közepén állnak
const N=G.walk.nodes,O=G.walk.links.filter(l=>l.type==='jarda').filter((l,i)=>i%6===0).map(l=>[(N[l.a][0]+N[l.b][0])/2,(N[l.a][1]+N[l.b][1])/2,.42]);
let min=[],m=new Map(),sp=0;for(let i=0;i<6000;i++){f.akadaly=be?O:null;f.step(.05);f.peds.forEach(p=>{if(p.player||!p.rp||!p.vis)return;const l=p._l;p._l=p.rp.slice();if(l)sp=Math.max(sp,Math.min(9,Math.hypot(p.rp[0]-l[0],p.rp[1]-l[1])/.05));O.forEach((o,k)=>{const d=Math.hypot(p.rp[0]-o[0],p.rp[1]-o[1]);if(d<1.6){const key=p.id+'_'+k+'_'+(i/400|0);m.set(key,Math.min(m.get(key)??9,d))}})})}
const v=[...m.values()];console.log(be?'kikerülés':'nélküle',v.length,'elhaladás; átmegy rajta (<.45):',v.filter(x=>x<.45).length,'<.6:',v.filter(x=>x<.6).length,'max m/s',sp.toFixed(1))}

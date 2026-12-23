try{global.PARKOK=require('vm').runInNewContext(require('fs').readFileSync('/tmp/sz/web/uj/park_adat.js','utf8')+';PARKOK');}catch(e){} // a lakóparkok ösvényei is benne vannak a gyalogúthálózatban
const T=require('/tmp/sz/terv.json'); T.FELULET=require('/tmp/sz/felulet_adat.js'); const G=require('/tmp/sz/utgraf.js').build(T), F=require('/tmp/sz/forgalom.js');
const sec=+(process.argv[2]||600), f=F(G,T,{cars:+(process.argv[3]||60),peds:+(process.env.PEDS||90),seed:+(process.argv[4]||7)});
console.log('parkolóhely',f.spots.length,'jármű',f.vehicles.length);
for(let i=0;i<sec*10;i++){f.step(0.1); if(i%5===0)f.checkCollisions();}
const st=f.stats; const uniq=new Map(); st.collisions.forEach(c=>{const k=c.a+'-'+c.b; if(!uniq.has(k))uniq.set(k,c)});
console.log('megérkezett',st.arrived,'buszmegálló',st.busStops,'zebra-megállás',st.zebraStops);
console.log('ÜTKÖZÉS',uniq.size); [...uniq.values()].slice(0,10).forEach(c=>console.log(' ',JSON.stringify(c)));
console.log('ELAKADT',st.stuck.length); st.stuck.slice(0,10).forEach(c=>console.log(' ',JSON.stringify(c)));
const mov=f.vehicles.filter(v=>!v.parked).length; console.log('mozgásban',mov);
